<h1 align="center">rime-suzu</h1>

<p align="center">
  集成本地 AI 模型的 Rime 拼音方案，支持上下文候选重排和简拼候选补全。macOS 推荐使用独立输入法 Suzu for macOS，也可继续使用鼠须管。Windows 支持小狼毫，Android 提供基于 Trime 开发的 Suzu 输入法。<br>
  方案基于 <a href="https://github.com/iDvel/rime-ice">雾凇拼音（rime-ice）</a>，词库以“词库包”的形式安装，支持雾凇和白霜，可随时切换。
</p>

<p align="center">
  <img src="llm-android/docs/preview.png" alt="Android（同文输入法 Trime）预览：GBoard 风格键盘、选错修正提示、光标换词、AI 重排的简拼候选" width="900"><br>
  <sub>Android（Trime）预览：GBoard 风格布局。左：打完后面的字，工具栏提示把选错的“背”改成“被”。中：光标点到“心”上，候选栏按整句分数列出同音字。右：简拼 <code>thyl</code> 按上文排出“太好用了”，<code>◇</code> 表示模型参与了这次排序。</sub>
</p>

---

## 安装

| 平台 | 安装方式 |
|---|---|
| macOS（推荐，Apple 芯片，macOS 15 及以上） | 从 [发布页](https://github.com/1zumiii/suzu-ime/releases/latest) 下载 Suzu for macOS，安装方法见下文 |
| macOS（鼠须管，Apple 芯片，macOS 13 及以上） | 安装[鼠须管](https://github.com/rime/squirrel/releases)后，执行下方安装命令 |
| Windows（小狼毫 0.17） | 在 PowerShell 中执行下方安装命令 |
| Android（arm64，Android 11 及以上） | 从 [发布页](https://github.com/1zumiii/suzu-ime/releases/latest) 下载 APK，启用步骤见 [suzu-ime](https://github.com/1zumiii/suzu-ime#android) |

### macOS 原生输入法（推荐）

Suzu for macOS 是基于 macOS 原生输入法框架开发的独立输入法，专为本地 AI 推理设计，内置本方案、白霜词库、本地推理核心及设置应用，无需安装鼠须管。目前处于预览阶段。

1. 从 [发布页](https://github.com/1zumiii/suzu-ime/releases/latest) 下载并安装 `suzu-macos-*.pkg`。
2. 在“系统设置 → 键盘 → 输入法”中添加 Suzu。
3. 打开 Suzu 设置，按首次使用引导完成授权并下载模型。

安装包尚未经过 Apple 公证，首次安装时需要手动放行，具体步骤见[发布说明](https://github.com/1zumiii/suzu-ime/releases/latest)。

已使用鼠须管的用户，可在 Suzu 设置的“迁移”页面导入用户词库、输入习惯及模型文件。

### 鼠须管与小狼毫

macOS（鼠须管）：

```bash
curl -fsSL https://raw.githubusercontent.com/1zumiii/rime-suzu/main/install.sh | bash
```

Windows：

```powershell
irm https://raw.githubusercontent.com/1zumiii/rime-suzu/main/install.ps1 | iex
```

安装包包含编译好的推理核心、模型、配置和词库，无需 git 或自行编译。脚本先列出要做的事并请求确认，再下载、核对 sha256、备份并安装。已装过旧版的，重新运行同一条命令即可升级。

桌面安装包自带 Suzu-UER12-PG100。希望缩短推理耗时，可以在安装时选择 Suzu-UER6-PG200。安装脚本会从 Hugging Face 下载所选模型，校验 SHA-256，并设置对应的首位门控。

```bash
curl -fsSL https://raw.githubusercontent.com/1zumiii/rime-suzu/main/install.sh | bash -s -- macos --model PG200
```

```powershell
$env:SUZU_MODEL = 'PG200'; irm https://raw.githubusercontent.com/1zumiii/rime-suzu/main/install.ps1 | iex
```

可选的模型见 [模型列表](https://github.com/1zumiii/suzu-ime/blob/main/models.json)，macOS 加 `--list-models` 也可列出。

- 恢复：安装前的用户目录备份在 `~/Library/Rime.backup-时间`（Windows 为用户目录名加 `.backup-时间`），改回原名即可恢复。`rime_ice.custom.yaml` 会换成本项目的版本，原配置中修改过的设置保存在备份目录中。
- 使用：桌面端默认开启 AI 重排，`Control+Shift+5` 在当前输入框临时切换。候选后带 `◇` 表示模型参与了这次排序。在 macOS 上读取光标前的文字需要辅助功能权限，请在“系统设置 → 隐私与安全性 → 辅助功能”中为 Suzu 或鼠须管授权。Suzu 也可通过首次使用引导完成授权。
- 隐私：开发用的输入日志默认关闭。最近用过的词、词对等个人习惯以明文保存在本机用户目录，可随时删除，见 [其他功能](docs/features.md)。

若已有自己的 Rime 方案，仅需接入 AI 重排，见 [接入已有 Rime 方案](https://github.com/1zumiii/suzu-ime#接入已有-rime-方案)。版本与下载文件见 [发布页](https://github.com/1zumiii/rime-suzu/releases/latest)。

## 效果

当前提供两款模型：[Suzu-UER12-PG100](https://huggingface.co/IzumiThe3rd/Suzu-UER12-PG100)（高精度模型，简拼与短词单次打分更强，适合算力充裕的桌面端及主流移动设备）和 [Suzu-UER6-PG200](https://huggingface.co/IzumiThe3rd/Suzu-UER6-PG200)（轻量模型，内存占用更低、长句实时搜索表现更强，适合移动端及看重长句流畅度的用户）。以下评测在 Suzu IME 1.1.0（macOS 预览版）中逐键输入，题目逐题配对。

长句整句输入（全拼）：

| 题集 | 题数 | 关闭 AI | PG200 | PG100 |
|---|---:|---:|---:|---:|
| 聊天长句（Neutral v4） | 203 | 61.1% | **83.7%** | 75.9% |
| 困难长句（Neutral v5） | 593 | 27.7% | **61.6%** | 53.8% |

在相同实时计算预算下，PG200 能够更充分地完成整句搜索；在简拼与短词单次打分场景中，PG100 仍保持更高的准确率。

两字母简拼（知乎、天涯和清华树洞，按帖子划分的验证集）：

| 设置 | 题数 | 首选 | 改动首位 | 其中改错 |
|---|---:|---:|---:|---:|
| 不用模型分（Rime 原始排序） | 1,196 | 28.5% | | |
| Suzu-UER6-KD500（上一版） | 1,196 | 49.9% | 427 | 3 |
| Suzu-UER6-PG200（轻量模型） | 1,196 | **53.9%** | 540 | 7 |
| Suzu-UER12-PG100（高精度模型） | 1,196 | **56.0%** | 562 | 8 |

“改错”指原本正确的首选被模型换掉。在 1,293 道全拼同音词题上，PG200 为 93.43%，PG100 为 93.50%，上一版 KD500 为 92.81%。

推理在本机运行，输入内容不出设备。推理核心在输入间隙异步预解码上文并复用 KV 缓存，按键时只需为候选打分。PG200 权重约 52.8 MB（手机上常驻内存约 159 MB），PG100 权重约 98.2 MB（约 297 MB）。Android 端会按芯片指令集自动推荐合适模型，也可以在设置中随时切换。各平台的详细延迟与压测数据见 [suzu-ime 技术报告](https://github.com/1zumiii/suzu-ime/blob/main/docs/technical-report.md)。

## 功能

- AI 重排：本地小模型 [Suzu](https://github.com/1zumiii/Suzu) 按上文为候选打分，调整顺序。四字及以上的输入另有第二阶段。
- 候选生成：简拼和混合输入时，从词典中按上文筛选 Rime 未给出的词，补充到候选窗。
- 统一排序：总分 = Rime 名次先验 + 上文权重 × 模型分 + 个人习惯，关闭 AI 时上文权重为 0。
- 个人词对与最近使用优先：同样的搭配再次出现时优先，最近上屏过的词提升到第 2 位。记录只保存在本机。
- 语法模型、模糊音与误触容错：配置万象语法模型，开启平翘舌与前后鼻音模糊音。相邻按键误触仅处理 4 个字母及以上的音节。
- 选错修正（Android）：停顿后检查句中刚选过的词。换成同页的同音候选后整句更通顺时，工具栏提示“A → B”，点按才替换。光标点到文字上时，候选栏列出可替换的同音候选，点选后只替换对应片段。
- Android 手机端：改版 Trime 采用 GBoard 风格布局。推理默认在应用自己的独立进程中运行，随输入法启动，也可改用 Shizuku 启动的守护进程 `rimellmd`。工具栏提供 AI 状态徽标，“设置 → AI 与输入辅助”可单独开关各项功能。

## 平台

| 平台 | 前端 |
|---|---|
| macOS | Suzu for macOS（推荐）或鼠须管 |
| Windows | 小狼毫 0.17 |
| Android | Suzu IME Android（基于 Trime） |

AI 重排的推理核心、守护进程和改版 Trime 的源码位于 [suzu-ime](https://github.com/1zumiii/suzu-ime) 仓库，本仓库只保留配置和同步的 Lua 脚本。没有模型文件时不重排，输入不受影响。

## 从源码安装

开发者可从源码安装，并自行编译推理核心：

```bash
git clone https://github.com/1zumiii/rime-suzu.git
cd rime-suzu
tools/install-dev.sh                 # 安装配置和词库包（首次需要联网下载词库）
tools/install-dev.sh --pack frost    # 换用其他词库包，见 docs/dictionary-packs.md
```

下载 [Suzu-UER6-PG200](https://huggingface.co/IzumiThe3rd/Suzu-UER6-PG200) 或 [Suzu-UER12-PG100](https://huggingface.co/IzumiThe3rd/Suzu-UER12-PG100) 的 GGUF 权重和配套词表，分别保存为 `suzu.gguf` 和 `suzu.vocab.txt`。鼠须管用户可参照 [suzu-ime 的 macOS 说明](https://github.com/1zumiii/suzu-ime/blob/main/macos/README.md) 编译并安装推理核心 `rime_llm.so`，再重启输入法。Suzu for macOS 已内置推理核心，无需单独安装，从源码构建的方法也见该文档。Windows 与 Android 的步骤见 [安装](docs/install.md)。

## 文档

| 文档 | 内容 |
|---|---|
| [AI 重排](docs/ai-rerank.md) | 模型与性能、使用方法、上文与隐私、候选生成与统一排序、置信度门控 |
| [Android](docs/android.md) | 改版 Trime、AI 服务、配置更新、功能状态页、手机端设置 |
| [其他功能](docs/features.md) | 个人词对、最近使用优先、本机记录一览、选词统计、语法模型、模糊音、小改动 |
| [安装](docs/install.md) | macOS、Windows、Android 的完整安装步骤 |
| [词库包](docs/dictionary-packs.md) | 词库不放在仓库里：安装与替换词库、新增词库包、本仓库的补充词条 |
| [设置页](docs/settings.md) | 鼠须管与小狼毫的网页设置，包括排序参数、候选映射、词库包切换及重新部署。Suzu for macOS 提供独立设置应用 |
| [维护说明](docs/maintenance.md) | 补丁与部署的注意事项、与雾凇上游的关系、自定义内容的位置 |
| [误触容错](docs/typo-tolerance.md) | 相邻按键误触的数据与取舍 |

## 项目说明

本仓库的方案文件与配置结构来自 [iDvel/rime-ice](https://github.com/iDvel/rime-ice) 的 `da1fbe6`（2026-10-05），此后独立维护，不再定期合并上游。上游重要的 Lua 或方案修复按需摘取。

仓库保留配置、Lua 脚本和各端部署脚本，不含词库。词库按在线名录登记的固定提交安装，离线时使用 `packs/packs.tsv`。当前支持雾凇和白霜，安装和更换方法见 [词库包](docs/dictionary-packs.md)。个人改动放在独立文件中，包括 `*.custom.yaml` 补丁和 Lua 脚本。补充词条放在 `extras/extra.dict.yaml`，可叠加到任何词库包上。

## 致谢与许可

感谢 [iDvel/rime-ice](https://github.com/iDvel/rime-ice) 及其贡献者、[gaboolic/rime-frost](https://github.com/gaboolic/rime-frost)（白霜拼音词库，GPL-3.0，词库包之一）、[zhanghaozhecn/rime-llm-rerank](https://github.com/zhanghaozhecn/rime-llm-rerank)（AI 重排的原项目，署名许可，个人使用无限制）、[amzxyz/rime-wanxiang-data](https://github.com/amzxyz/rime-wanxiang-data)（万象语法模型，CC BY 4.0）、[llama.cpp](https://github.com/ggml-org/llama.cpp)、[osfans/trime](https://github.com/osfans/trime)（同文输入法，GPL-3.0）及同文风主题作者暖暖、[Shizuku](https://github.com/RikkaApps/Shizuku)，以及 Rime、librime-lua、librime-octagram 的作者。

本仓库沿用雾凇的 GPL-3.0 许可证，见 [LICENSE](LICENSE)。词库包、模型文件和语法模型各自遵循发布方的许可，来源与许可证登记在 `packs/packs.tsv`。
