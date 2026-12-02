Suzu 一键安装（macOS）

适用：Apple 芯片（M1 及以上）Mac，macOS 13 及以上，鼠须管（Squirrel）。

步骤
1. 先安装鼠须管：https://github.com/rime/squirrel/releases （已安装可跳过；若已安装 Homebrew，脚本会询问是否自动安装）。
2. 解压本压缩包，双击 install.command。脚本会先列出将要执行的操作并询问是否继续，输入 y 确认（加参数 --yes 可跳过询问）。
   若提示“无法验证开发者”，右键点击 install.command 选择“打开”，或在终端进入解压后的目录并运行 bash install.command。
3. 等待脚本执行完成（首次编译词库约 1 到 2 分钟）。
4. 在“系统设置 → 键盘 → 输入法 → 编辑 → 加号 → 中文 → 鼠须管”中添加输入法，添加后可用 Control+空格 切换。

用法
- 测试输入：输入 zm、jingli 等拼音。候选后带 ◇ 表示 Suzu 参与了本次排序。
- 按 Control+Shift+5 可在当前输入框临时开关 AI。
- 安装时会询问是否下载万象语法模型（约 400 MB），安装后可提升整句候选效果，不安装也可正常使用。加 --with-gram 直接下载，加 --no-gram 跳过下载与询问。

隐私
- 模型和推理均在本地 Mac 运行，输入内容不会上传。
- 选词统计、语料记录、输入事件流等开发用功能默认关闭，脚本不会创建对应开关。

还原与卸载
- 安装前的配置备份在 ~/Library/Rime.backup-时间，将其重命名为 ~/Library/Rime 即可还原。
- 仅关闭 AI：删除 ~/Library/Rime/lua/rime_llm.so，然后重新部署。

问题反馈：https://github.com/1zumiii/rime-suzu/issues
