# rime-suzu

> [!IMPORTANT]
> **本仓库是 Suzu 的 Rime 输入方案与词库配置，主要开发工作现已集中于 [suzu-ime](https://github.com/1zumiii/suzu-ime)。**
>
> Android 与 macOS 用户请前往主仓库下载 Suzu 独立输入法，最新 AI 功能与性能优化优先在主仓库发布。Windows 原生客户端也将在主仓库推出。本仓库继续提供鼠须管与小狼毫的安装和兼容支持。
>
> **[前往 Suzu IME 主仓库](https://github.com/1zumiii/suzu-ime)** · **[下载客户端](https://github.com/1zumiii/suzu-ime/releases/latest)** · **[效果与性能评测](https://github.com/1zumiii/suzu-ime#效果与性能)**

基于 [雾凇拼音（rime-ice）](https://github.com/iDvel/rime-ice)，词库以“词库包”形式安装，支持雾凇与白霜自由切换。

---

## 方案功能

- **上下文重排与智能简拼**：接入本地小模型 [Suzu](https://github.com/1zumiii/Suzu) 按上文优化候选排序并补全简拼候选，统一融合 Rime 名次先验、模型分与个人习惯，关闭 AI 时上文权重为 0。
- **个人习惯**：支持本机个人词对记忆与最近用过的词优先提升，记录仅保存于本机。
- **语法模型、模糊音与误触容错**：配置万象语法模型，支持平翘舌与前后鼻音模糊音，相邻按键误触仅处理 4 个字母及以上的音节。
- **词库包机制**：支持雾凇与白霜词库包在线安装与切换，可叠加自定义补充词条。

注：AI 整句输入、中英混输、候选超时补刷及最新底层性能优化目前仅随 `suzu-ime` 发布。本仓库当前安装包为 `v0.4.0`（2026-11-27），适配最新推理核心的 `v0.5.0` 收官包整理中。

## 安装

| 平台 | 安装方式 |
|---|---|
| Android（arm64，Android 11+） | 前往 [suzu-ime 发布页](https://github.com/1zumiii/suzu-ime/releases/latest) 下载独立客户端 |
| macOS（Apple 芯片，macOS 15+） | 前往 [suzu-ime 发布页](https://github.com/1zumiii/suzu-ime/releases/latest) 下载 Suzu for macOS |
| macOS（鼠须管，Apple 芯片，macOS 13+） | 安装[鼠须管](https://github.com/rime/squirrel/releases)后，执行下方安装命令 |
| Windows（小狼毫 0.17） | 在 PowerShell 中执行下方安装命令 |

### 鼠须管与小狼毫

> [!NOTE]
> 以下一行安装命令当前拉取的是 `v0.4.0` 安装包，包含上下文重排与简拼生成等基础 AI 能力。如需体验最新整句输入、中英混输与性能优化，macOS 用户请直接使用 [Suzu for macOS](https://github.com/1zumiii/suzu-ime/releases/latest)。

macOS（鼠须管）：

```bash
curl -fsSL https://raw.githubusercontent.com/1zumiii/rime-suzu/main/install.sh | bash
```

Windows（小狼毫）：

```powershell
irm https://raw.githubusercontent.com/1zumiii/rime-suzu/main/install.ps1 | iex
```

安装包内含编译好的推理核心、配置、词库与默认模型 Suzu-UER12-PG100，无需 git 或自行编译。若希望缩短推理耗时，可在安装时改选轻量模型 Suzu-UER6-PG200，脚本会从 Hugging Face 另行下载并校验 SHA-256。已装过旧版的，重新运行同一条命令即可升级。

```bash
curl -fsSL https://raw.githubusercontent.com/1zumiii/rime-suzu/main/install.sh | bash -s -- macos --model PG200
```

```powershell
$env:SUZU_MODEL = 'PG200'; irm https://raw.githubusercontent.com/1zumiii/rime-suzu/main/install.ps1 | iex
```

可选模型见 [模型列表](https://github.com/1zumiii/suzu-ime/blob/main/models.json)，macOS 加 `--list-models` 也可列出。

- **使用**：桌面端默认开启 AI 重排，`Control+Shift+5` 在当前输入框临时切换。候选后带 `◇` 表示模型参与了这次排序。macOS 读取光标前文字需要辅助功能权限，请在“系统设置 → 隐私与安全性 → 辅助功能”中为鼠须管授权。
- **恢复**：安装前会自动将原用户目录备份到 `~/Library/Rime.backup-时间`（Windows 为用户目录名加 `.backup-时间`），改回原名即可恢复。安装会替换 `rime_ice.custom.yaml`，原有自定义设置保留在备份中。
- **隐私**：开发用的输入日志默认关闭。最近用过的词、词对等个人习惯以明文保存在本机用户目录，可随时删除，见 [其他功能](docs/features.md)。

若已有自己的 Rime 方案，仅需接入 AI 重排，见 [接入已有 Rime 方案](https://github.com/1zumiii/suzu-ime#接入已有-rime-方案)。鼠须管与小狼毫安装包见 [本仓库发布页](https://github.com/1zumiii/rime-suzu/releases/latest)。

## 从源码安装

开发者可从源码安装配置与词库包，并自行编译推理核心：

```bash
git clone https://github.com/1zumiii/rime-suzu.git
cd rime-suzu
tools/install-dev.sh                 # 安装配置和词库包（首次需要联网下载词库）
tools/install-dev.sh --pack frost    # 换用其他词库包，见 docs/dictionary-packs.md
```

下载 [Suzu-UER6-PG200](https://huggingface.co/IzumiThe3rd/Suzu-UER6-PG200) 或 [Suzu-UER12-PG100](https://huggingface.co/IzumiThe3rd/Suzu-UER12-PG100) 的 GGUF 权重和配套词表，分别保存为 `suzu.gguf` 和 `suzu.vocab.txt`。鼠须管用户可参照 [suzu-ime 的 macOS 说明](https://github.com/1zumiii/suzu-ime/blob/main/macos/README.md) 编译并安装推理核心 `rime_llm.so`，再重启输入法。Windows 安装步骤见 [安装文档](docs/install.md)。

## 文档

| 文档 | 内容 |
|---|---|
| [AI 重排](docs/ai-rerank.md) | 使用方法、上文与隐私、候选生成与统一排序、置信度门控 |
| [其他功能](docs/features.md) | 个人词对、最近使用优先、本机记录一览、选词统计、语法模型、模糊音 |
| [安装](docs/install.md) | macOS（鼠须管）与 Windows（小狼毫）的完整安装步骤 |
| [词库包](docs/dictionary-packs.md) | 安装与替换词库、新增词库包、本仓库的补充词条 |
| [设置页](docs/settings.md) | 鼠须管与小狼毫的网页设置，包括排序参数、候选映射、词库包切换及重新部署 |
| [维护说明](docs/maintenance.md) | 补丁与部署的注意事项、与雾凇上游的关系、自定义内容的位置 |
| [误触容错](docs/typo-tolerance.md) | 相邻按键误触的数据与取舍 |
| [效果与性能](https://github.com/1zumiii/suzu-ime#效果与性能) | 最新实际输入准确率、整句输入与各平台延迟（维护于 suzu-ime） |
| [模型与训练](https://github.com/1zumiii/Suzu) | 模型架构、训练方法与固定候选集评测（维护于 Suzu） |

## 项目说明

本仓库的方案文件与配置结构来自 [iDvel/rime-ice](https://github.com/iDvel/rime-ice) 的 `da1fbe6`（2026-10-05），此后独立维护，不再定期合并上游。上游重要的 Lua 或方案修复按需摘取。

仓库保留配置、Lua 脚本和传统桌面端部署脚本，不含词库。词库按在线名录登记的固定提交安装，离线时使用 `packs/packs.tsv`。个人改动放在独立文件中，包括 `*.custom.yaml` 补丁和 Lua 脚本。补充词条放在 `extras/extra.dict.yaml`，可叠加到任何词库包上。

## 致谢与许可

感谢 [iDvel/rime-ice](https://github.com/iDvel/rime-ice) 及其贡献者、[gaboolic/rime-frost](https://github.com/gaboolic/rime-frost)（白霜拼音词库，GPL-3.0）、[zhanghaozhecn/rime-llm-rerank](https://github.com/zhanghaozhecn/rime-llm-rerank)（AI 重排的原项目，署名许可，个人使用无限制）、[amzxyz/rime-wanxiang-data](https://github.com/amzxyz/rime-wanxiang-data)（万象语法模型，CC BY 4.0）、[llama.cpp](https://github.com/ggml-org/llama.cpp)，以及 Rime、librime-lua、librime-octagram 的作者。

本仓库沿用雾凇的 GPL-3.0 许可证，见 [LICENSE](LICENSE)。词库包、模型文件和语法模型各自遵循发布方的许可，来源与许可证登记在 `packs/packs.tsv`。
