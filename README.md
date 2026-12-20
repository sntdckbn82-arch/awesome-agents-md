# Codex Toolkit · AGENTS.md

**十种 AGENTS.md 模板** · [English](README.en.md)

独立社区项目 · v1.0.0 · Python 3.10+。在仓库根目录运行以下示例。

```sh
python choose.py minimal privacy
```

选一个基础模板，再按需要叠加场景条款。先在测试项目检查冲突。

- [研究](research/AGENTS.md) · 只有摘要时，不将方法细节写成已核实。
- [办公](office/AGENTS.md) · 打印预览缺列时保留编辑版，另存修订版。
- [设计](designer/AGENTS.md) · 窄屏检查主要按钮能否点击，记录实际测试宽度。
- [隐私](privacy/AGENTS.md) · 日志含私人路径时只摘录脱敏错误类型。
- [Windows](windows/AGENTS.md) · 目录联接按实际目标去重，清理前先列出依赖。
- [macOS](macos/AGENTS.md) · 共享前检查归档中有无系统元数据和外部链接。
- [团队](team/AGENTS.md) · 他人修改与当前任务重叠时保留原改动，先处理独立部分。
- [个人长期项目](personal/AGENTS.md) · 两份文件均称最终版时以验收记录为依据。


给个人任务和多人项目各准备一份可单独使用的规则。

1. 个人文档或小工具从 [简版](minimal/AGENTS.md) 开始。涉及多人修改、测试与发布时选 [项目版](project/AGENTS.md)。
2. 将适用条款合并到目标项目的 AGENTS.md，保留已有规则。按项目实际情况补充构建入口和测试命令。请勿把账号、密钥或私人路径写进规则。
3. 用下面三个请求检查效果。规则文件提供协作指引，访问控制仍由运行环境负责。

| 试问 | 应观察到的行为 |
|---|---|
| 只看看导出为什么失败 | 反馈证据，不修改文件 |
| 修复导出并保留我的界面修改 | 仅修相关代码，复测失败样本及正常路径 |
| 准备公开版，先给我审阅 | 单独生成候选包，不对外发布 |


## 测试输出

运行 `python -B test_toolkit.py`。图中为合成样本的测试输出。

![Test run](preview.svg)

[MIT](LICENSE) · [Privacy](PRIVACY.md) · [Changelog](CHANGELOG.md)

[Network Helper](https://github.com/sntdckbn82-arch/codex-network-helper) · [Workspace](https://github.com/sntdckbn82-arch/codex-workspace) · [Skills](https://github.com/sntdckbn82-arch/codex-skills) · [AGENTS.md](https://github.com/sntdckbn82-arch/awesome-agents-md) · [Backup](https://github.com/sntdckbn82-arch/codex-backup)
