#!/usr/bin/env python3
"""suzu_settings.py 的自测：只用编造的配置与临时目录。用法：python3 -I tools/settings/test_suzu_settings.py"""
import http.client
import json
import os
import sys
import tempfile
import threading
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import suzu_settings as ss  # noqa: E402

CUSTOM = """patch:
  "engine/filters/@before 4": lua_filter@*recent_boost_filter
  recent_boost_filter:
    idx: 2             # 提升到第几个候选位置
    window_hours: 72
  llm_rerank:
    max_candidates: 10   # 注释里有冒号: 不影响
    unified:
      alpha: 0.05
      top_gate: 2.5
"""

BUILT = """__build_info:
  rime_version: 1.16.0
llm_rerank:
  badge: "◇"
  max_candidates: 10
  stage2: true
  unified:
    alpha: 0.05
    top_gate: 2.5
recent_boost_filter:
  idx: 2
  window_hours: 72
switches:
  - name: ascii_mode
    states: [中, Ａ]
"""


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.rime = ss.RimeDir(self.root, "rime_ice")

    def tearDown(self):
        self.tmp.cleanup()


class YamlTest(unittest.TestCase):
    def test_scalars(self):
        d = ss.yaml_scalars(BUILT)
        self.assertEqual(d["llm_rerank/unified/top_gate"], "2.5")
        self.assertEqual(d["llm_rerank/badge"], "◇")
        self.assertEqual(d["recent_boost_filter/idx"], "2")
        self.assertNotIn("switches/name", d)

    def test_quoted_keys_and_comments(self):
        d = ss.yaml_scalars('patch:\n  "llm_rerank/unified/top_gate": 3.0  # x\n  "a/b": "#不是注释"\n')
        self.assertEqual(d["patch/llm_rerank/unified/top_gate"], "3.0")
        self.assertEqual(d["patch/a/b"], "#不是注释")


class HookTest(Base):
    LEGACY = "\n  # Suzu 设置页的覆盖值（suzu_settings.yaml），文件不存在时不影响部署\n  __patch: suzu_settings:/patch?\n"

    def test_schema_in_repo_references_settings(self):
        # 嵌套在 custom.yaml 里的引用会整块替换 llm_rerank，必须由方案 __patch 链直接引用
        text = (ss.REPO / "rime_ice.schema.yaml").read_text(encoding="utf-8")
        chain = text.split("__patch:", 1)[1].split("\n\n", 1)[0]
        self.assertLess(chain.index("rime_ice.custom:/patch?"), chain.index("suzu_settings:/patch?"))

    def test_no_schema_in_dir_is_ok(self):
        self.assertEqual(self.rime.hook_state(), "ok")
        self.assertEqual(self.rime.ensure_hook(), "ok")
        self.assertFalse(self.rime.custom.exists())

    def test_old_schema_is_manual(self):
        self.rime.source_schema.write_text("__patch:\n  - rime_ice.custom:/patch?\n", encoding="utf-8")
        self.assertEqual(self.rime.hook_state(), "manual")
        with self.assertRaises(RuntimeError):
            self.rime.ensure_hook()
        self.rime.source_schema.write_text("__patch:\n  - rime_ice.custom:/patch?\n  - suzu_settings:/patch?\n", encoding="utf-8")
        self.assertEqual(self.rime.hook_state(), "ok")

    def test_remove_legacy_appended_hook(self):
        self.rime.custom.write_text(CUSTOM + self.LEGACY, encoding="utf-8")
        self.assertEqual(self.rime.ensure_hook(), "removed")
        self.assertEqual(self.rime.custom.read_text(encoding="utf-8"), CUSTOM)
        bak = self.root / "rime_ice.custom.yaml.bak-before-settings"
        self.assertIn("__patch: suzu_settings", bak.read_text(encoding="utf-8"))
        self.assertEqual(self.rime.ensure_hook(), "ok")

    def test_remove_legacy_created_file(self):
        self.rime.custom.write_text(ss.LEGACY_CREATED, encoding="utf-8")
        self.assertEqual(self.rime.ensure_hook(), "removed")
        self.assertFalse(self.rime.custom.exists())

    def test_keep_custom_without_hook(self):
        self.rime.custom.write_text(CUSTOM, encoding="utf-8")
        self.assertEqual(self.rime.ensure_hook(), "ok")
        self.assertEqual(self.rime.custom.read_text(encoding="utf-8"), CUSTOM)


class OverrideTest(Base):
    def test_roundtrip(self):
        vals = {"llm_rerank/unified/top_gate": 3.7, "llm_rerank/stage2": False, "recent_boost_filter/idx": 3}
        self.rime.write_overrides(vals)
        self.assertEqual(self.rime.overrides(), vals)

    def test_unknown_keys_ignored(self):
        self.rime.settings.write_text('patch:\n  "x/y": 1\n  "recent_boost_filter/idx": 4\n', encoding="utf-8")
        self.assertEqual(self.rime.overrides(), {"recent_boost_filter/idx": 4})

    def test_effective(self):
        (self.root / "build").mkdir()
        self.rime.built_schema.write_text(BUILT, encoding="utf-8")
        eff = self.rime.effective()
        self.assertEqual(eff["llm_rerank/unified/top_gate"], 2.5)
        self.assertIs(eff["llm_rerank/stage2"], True)
        self.assertEqual(eff["recent_boost_filter/window_hours"], 72)
        self.assertNotIn("llm_rerank/pair_gamma", eff)

    def test_check_value(self):
        f = ss.FIELD_BY_PATH
        self.assertEqual(ss.check_value(f["recent_boost_filter/idx"], 3.0), 3)
        for bad in (0, 10, 2.5, "3", True):
            with self.assertRaises(ValueError):
                ss.check_value(f["recent_boost_filter/idx"], bad)
        with self.assertRaises(ValueError):
            ss.check_value(f["llm_rerank/stage2"], 1)
        self.assertEqual(ss.check_value(f["llm_rerank/unified/alpha"], 0), 0.0)


class EmojiTest(Base):
    def test_roundtrip_and_normalize(self):
        n = self.rime.write_emoji([{"key": " Shang ", "emoji": "☝️"}, {"key": "尴尬", "emoji": " 😅   🙃 "},
                                   {"key": "xi'an", "emoji": "🏯"}])
        self.assertEqual(n, 3)
        text = (self.root / ss.EMOJI_FILE).read_text(encoding="utf-8")
        self.assertTrue(text.startswith("#"))
        self.assertIn("shang\t☝️\n", text)
        self.assertIn("尴尬\t😅 🙃\n", text)
        self.assertIn("xian\t🏯\n", text)
        self.assertEqual(self.rime.emoji_entries()[1], {"key": "尴尬", "emoji": "😅 🙃"})

    def test_reject_bad(self):
        for bad in ({"key": "", "emoji": "😅"}, {"key": "a", "emoji": " "}, {"key": "a\tb", "emoji": "😅"}):
            with self.assertRaises(ValueError):
                self.rime.write_emoji([bad])


class DeployLogTest(unittest.TestCase):
    def test_parse(self):
        lines = [
            "I20261117 22:46:07.575414 0x1 deployer.cc:119] starting work thread for 3 tasks.",
            "I20261117 22:46:07.989578 0x1 deployment_tasks.cc:247] finished updating schemas: 3 success, 0 failure.",
            "I20261117 22:46:07.991238 0x1 deployer.cc:97] 3 tasks ran: 3 success, 0 failure.",
        ]
        self.assertIsNone(ss.parse_deploy_log(lines[:2]))
        r = ss.parse_deploy_log(lines)
        self.assertEqual(r["failure"], 0)
        self.assertEqual(r["schemas"], {"success": 3, "failure": 0})


class CustomFrontendTest(Base):
    """--deploy-cmd / --log-dir：部署命令与日志目录来自命令行，不找鼠须管、小狼毫。"""

    def tearDown(self):
        ss.CUSTOM_DEPLOY = ss.CUSTOM_LOG_DIR = None
        super().tearDown()

    def test_deploy_with_custom_command(self):
        logs = self.root / "logs"
        logs.mkdir()
        (logs / "rime.old.INFO").write_text("I1 deployer.cc:97] 1 tasks ran: 0 success, 1 failure.\n", encoding="utf-8")
        os.utime(logs / "rime.old.INFO", (1, 1))   # 旧前端留下的日志，不该被读到
        fake = (
            "import pathlib, sys, time\n"
            "d = pathlib.Path(sys.argv[1])\n"
            "(d / 'rime.suzu.WARNING').write_text('E1 x.cc:1] bad thing\\n')\n"
            "time.sleep(0.2)\n"
            "(d / 'rime.suzu.INFO').write_text('I2 deployer.cc:97] 2 tasks ran: 2 success, 0 failure.\\n')\n"
        )
        ss.CUSTOM_DEPLOY = [sys.executable, "-I", "-c", fake, str(logs)]
        ss.CUSTOM_LOG_DIR = str(logs)
        (logs / "rime.suzu.INFO").write_text("", encoding="utf-8")
        self.assertEqual(ss.frontend_name(), "custom")
        self.assertEqual(ss.deploy_command(), ss.CUSTOM_DEPLOY)
        r = ss.deploy_and_wait(timeout=10)
        self.assertTrue(r["finished"])
        self.assertEqual(r["result"]["success"], 2)
        self.assertEqual(r["errors"], 1)

    def test_options_go_together(self):
        with self.assertRaises(SystemExit):
            ss.main(["--rime-dir", str(self.root), "--deploy-cmd", "true", "--no-browser"])


class HttpTest(Base):
    def setUp(self):
        super().setUp()
        self.rime.custom.write_text(CUSTOM, encoding="utf-8")
        app = ss.App(self.rime, 0)
        srv = ss.http.server.ThreadingHTTPServer(("127.0.0.1", 0), None)
        app.port = srv.server_address[1]
        srv.RequestHandlerClass = ss.make_handler(app)
        self.app, self.srv = app, srv
        threading.Thread(target=srv.serve_forever, daemon=True).start()

    def tearDown(self):
        self.srv.shutdown()
        self.srv.server_close()
        super().tearDown()

    def req(self, method, path, body=None, host=None, token=None):
        c = http.client.HTTPConnection("127.0.0.1", self.app.port, timeout=5)
        h = {"Host": host or f"127.0.0.1:{self.app.port}", "Content-Type": "application/json"}
        if token:
            h["X-Suzu-Token"] = token
        c.request(method, path, json.dumps(body) if body is not None else None, h)
        r = c.getresponse()
        data = r.read()
        c.close()
        return r.status, data

    def test_page_has_token(self):
        st, data = self.req("GET", "/")
        self.assertEqual(st, 200)
        self.assertIn(self.app.token.encode(), data)

    def test_host_guard(self):
        st, _ = self.req("GET", "/api/state", host="evil.example:80")
        self.assertEqual(st, 403)

    def test_token_guard(self):
        st, _ = self.req("POST", "/api/settings", {"overrides": {}})
        self.assertEqual(st, 403)
        self.assertFalse(self.rime.settings.exists())

    def test_save_settings(self):
        st, data = self.req("POST", "/api/settings", {"overrides": {"llm_rerank/unified/top_gate": 3}}, token=self.app.token)
        self.assertEqual(st, 200, data)
        out = json.loads(data)
        self.assertEqual(out["hook"], "ok")
        self.assertEqual(self.rime.overrides(), {"llm_rerank/unified/top_gate": 3.0})

    def test_reject_out_of_range(self):
        st, data = self.req("POST", "/api/settings", {"overrides": {"recent_boost_filter/idx": 99}}, token=self.app.token)
        self.assertEqual(st, 400)
        self.assertFalse(self.rime.settings.exists())

    def test_state(self):
        st, data = self.req("GET", "/api/state")
        self.assertEqual(st, 200)
        s = json.loads(data)
        self.assertEqual(s["status"]["hook"], "ok")
        self.assertTrue(any(p["name"] == "frost" for p in s["packs"]))


if __name__ == "__main__":
    unittest.main(verbosity=1)
