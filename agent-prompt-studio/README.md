# Agent Prompt Studio

把原始委托改写成可以交给下游 Agent 的提示词。人格决定表达方式、决策侧重点和完成证据。本版内置 **Poteto（土豆姐）**，沿用原型 v1.3 的改写方法、样例、对照和审核资料。

## 安装

解压后保留完整的 `agent-prompt-studio/` 目录。新版入口名为 `agent-prompt-studio`。从旧版迁移时，用下列新入口调用。如果本地同时装有旧版，移除旧版技能即可避免重复触发。

| 宿主 | 项目安装目录 | 调用 |
| --- | --- | --- |
| Codex | `.agents/skills/agent-prompt-studio/` | `$agent-prompt-studio` |
| Claude Code | `.claude/skills/agent-prompt-studio/` | `/agent-prompt-studio` |
| 其他 Agent Skills 宿主 | 按宿主说明导入 ZIP 或将目录放在其技能扫描路径 | 选择 `agent-prompt-studio` |

Codex 个人安装可用 `~/.agents/skills/`。Claude Code 个人安装可用 `~/.claude/skills/`。技能运行只需宿主能读取 Markdown 和 JSON。

## 选人格

在调用后加 `persona=poteto`，再贴待改写的原话。自然语言也可以，例如「用土豆姐的方式帮我改成 Agent 提示词」。默认使用索引里的 Poteto。发送「列出可用人格」可查看当前清单。

```text
$agent-prompt-studio persona=poteto
原话：这页偶尔加载很慢。先查是哪一步耗时，只给结论，别改代码。
```

没有 Skills 加载器的工具可以把 ZIP 内的 `PORTABLE-PROMPT.md` 全文当作系统指令，再单独发送原话。这是固定为默认人格的纯文本快照。更换人格后，从技能目录重新导出对应版本。导出工具只需 Python 3 标准库。

```sh
python3 scripts/export_prompt.py --persona poteto > PORTABLE-PROMPT.md
```

## 新增人格

1. 选一个稳定的英文 ID，由小写字母、数字和连字符组成。创建 `personas/<id>/PROFILE.md`，参考 [Poteto 人格](personas/poteto/PROFILE.md) 写明具体的决策方法、证据偏好和表达方式。
2. 在 [catalog.json](personas/catalog.json) 的 `personas` 数组新增一项，填写 `id`、`name`、`aliases` 和 `summary`。名称和别名在不同人格之间必须唯一，英文不区分大小写。只有要更换默认人格时才改 `default`。
3. 按需在该人格目录下添加 `references/examples.md` 与 `references/02-contrast-pairs.md`。审核资料放到人格自己的 `evaluation/`。保持示例中的事实仅限示例本身。
4. 用新 ID 调用技能，或运行 `python3 scripts/export_prompt.py --persona <id>` 检查索引、人格文件和导出结果。对照同一条原话，检查不同人格保留相同的任务和授权，并分别体现其方法。新增人格无需修改 `SKILL.md` 或导出工具。

[通用规则](references/rewrite-rules.md) 管任务保真、授权、引用和敏感值。[Poteto 来源](personas/poteto/references/01-primary-corpus.md) 与 [第四轮报告](personas/poteto/evaluation/ROUND-4-REVIEW.md) 保留原型的出处和评测边界。报告分数来自原型的单次人工试译。
