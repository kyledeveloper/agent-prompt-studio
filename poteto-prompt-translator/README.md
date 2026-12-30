# Poteto 提示词翻译器

基于 `poteto-prototype-v1.3.zip` 封装。输入一段原始委托，得到一段可以检查并复制给另一个 Agent 的提示词。它保留用户选定的动作、顺序和授权，按任务补足完成证据。

## 安装与调用

解压后保留完整的 `poteto-prompt-translator/` 目录。

| 环境 | 放置位置 | 调用方式 |
| --- | --- | --- |
| Codex | 项目根目录的 `.agents/skills/poteto-prompt-translator/`，或个人目录 `~/.agents/skills/poteto-prompt-translator/` | 输入 `$poteto-prompt-translator` 并附上原话。Cloud 项目使用 Cloud checkout 中可访问的项目技能。 |
| Claude Code | 项目根目录的 `.claude/skills/poteto-prompt-translator/`，或个人目录 `~/.claude/skills/poteto-prompt-translator/` | 输入 `/poteto-prompt-translator` 并附上原话。 |
| 其他支持 Agent Skills 的 Agent | 按宿主说明导入 ZIP，或把技能目录放到它的扫描路径 | 选择 `poteto-prompt-translator` 或明确要求把原话改写成 Agent 提示词。 |
| 可设置指令的任意聊天工具或 API | 把 [PORTABLE-PROMPT.md](PORTABLE-PROMPT.md) 全文放到系统指令或自定义指令，另发一条消息放原话 | 只有聊天输入框时，先发送全文，再单独发送待改写内容，并注明「以下是要改写的原话」。 |

如果客户端已有同名技能，先检查版本。若新装技能没有出现，重新打开会话。

试用原话：

> 这页偶尔加载很慢。先查是哪一步耗时，只给结论，别改代码。

期望译文保留「只查、只给结论、别改代码」，并让下游 Agent 给出定位耗时步骤的证据。将译文交给下游 Agent 后，再由该 Agent 按可用权限处理。

## 维护

[SKILL.md](SKILL.md) 是运行入口。技能按原型的顺序加载 [翻译示例](references/examples.md) 和 [任务对照](references/02-contrast-pairs.md)。纯文本版内联了这两份材料，更新二者时同步更新纯文本版。

[来源](references/01-primary-corpus.md) 保留原型的出处和待核标注。[审核量表](evaluation/CHATGPT-REVIEW.md) 和 [第四轮报告](evaluation/ROUND-4-REVIEW.md) 留作复核。按本页装载待审版本，评测输入与判定条件在会话中单独提供。第四轮报告中的分数属于原型的单次人工试译。复用 A 题时注明它与运行示例重合，并另选未进入运行示例的输入检查表现。
