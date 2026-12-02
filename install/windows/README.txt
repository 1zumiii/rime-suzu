Suzu 一键安装（Windows）

适用：64 位 Windows，小狼毫（Weasel）0.17。

步骤
1. 先安装小狼毫：https://github.com/rime/weasel/releases （已安装可跳过）。
2. 解压本压缩包，双击 install.bat。脚本会先列出将要执行的操作并询问是否继续，输入 y 确认；请求管理员权限时点击“是”。
   若仅需预览操作而不修改任何文件，在 PowerShell 中运行：powershell -File install.ps1 -DryRun
3. 等待脚本执行完成（首次编译词库约 1 到 2 分钟）。若提示未确认部署完成，右键点击任务栏托盘中的小狼毫图标并选择“重新部署”。
4. 在任意输入框中按 Ctrl+Shift 或 Win+空格 切换到小狼毫。

用法
- 测试输入：输入 zm、jingli 等拼音。候选后带 ◇ 表示 Suzu 参与了本次排序。
- 按 Ctrl+Shift+5 可在当前输入框临时开关 AI。

隐私
- 模型和推理均在本机运行，输入内容不会上传。
- 选词统计、语料记录、输入事件流等开发用功能默认关闭，脚本不会创建对应开关。
- AI 重排会读取光标前的文字作为上文，仅在内存中使用，不写入任何文件。

还原与卸载
- 安装前的用户目录备份在“用户目录.backup-时间”（默认位于 %APPDATA% 下，名为 Rime.backup-时间），改回原名即可还原。
- 仅关闭 AI：退出小狼毫算法服务，删除小狼毫安装目录中的 rime_llm.dll（脚本已将旧文件备份为 rime_llm.dll.bak-时间，若无旧文件则直接删除）。

问题反馈：https://github.com/1zumiii/rime-suzu/issues
