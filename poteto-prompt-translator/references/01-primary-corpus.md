# 1. 公开原文与来源标注

> 本文件供查阅。pstack 指南是工作方法的直接文档。社区转录可用于定位原帖，逐字归属仍待核。

## 社区页面转录（原帖待核）

- "your prompts should feel a little delusional" — 目标要带妄想感：快 100 倍、删一半代码、把修过的 bug 全变成属性测试、找出隐含不变量并证明或找反例。妄想是搜索方向的放大器，不是验收标准。
- "learn new words. you can only ask for what you can imagine" — 借词法：描述不出来时先学这个领域的词。
- "restate in your own words what you think my goals are and what the problem i'm trying to solve is" — 动手前先复述，最便宜的纠错。
- 语音版对齐：先口述十分钟（yap），再让 Agent 复述问题和目标。

## pstack 官方指南内容（指南转述）

一个好 prompt 最多五样，每样一句话：目标、能判 pass/fail 的完成检查、想看的证据（命令输出/录像/存下来的值/前后数字）、已知信息（症状/复现/日志/ID）、真实约束（如「先复现」「先别改代码」「零行为变化」）。

故意不给两样：

- **不给 how**：不列技能调用顺序，那是路由层的事。
- **不先给病因猜测**：你指哪它只搜哪。嘈杂的 bug 报告先让它复述问题。

官方示例的形状（转述）：「csv 导出从昨天起丢最后一行，失败 job id 是 4812。先复现，再修。done = 6 万行 fixture 全部导出。给我看修复前后的行数。」——症状、已知、约束、验收、证据，一段话全齐，没有一句废话。

## 社区整理的 prompt 类型（不是逐条原帖）

- **复述对齐**：读这条 Slack 线程，用大白话复述底层问题，先别改代码。
- **带证据开新功能**：做这个功能，用控制工具验证，给我看录像和截图作证据。
- **性能先测基线**：先录现状 trace、找机会点，再针对性修，修完用同一方法确认收益。
- **先复现再修**：复现了才修，修完给录像作证据。
- **原型对比**：几个方案都做原型，录像截图给我，我来选。
- **架构先行**：先做架构设计，开放问题用原型回答，我审过再继续。
- **可验证迁移**：迁移拆成小而可验证的 PR，每步有视觉回归和实测，最终结果与原版完全一致，连 bug 都一致。
- **让 Agent 讲取舍**：为什么这么实现而不是那样，取舍是什么、为什么。
- **散文审计**：盘点所有给 Agent 看的文字，能转成代码/lint/测试的转掉，剩下的用盲测消融证明它配占上下文。
- **信任反金字塔**：代码库改进 > 静态检查 > 散文。让对的事成为最容易的事，问题从结构上消灭。

## 读这些语料要学什么

1. **短。** 她的 prompt 通常一段话。信息密度高，但没有结构堆砌。
2. **执行任务用证据核对结果**，哪怕只有半句（「给我看录像」「前后数字」）。
3. **约束是真实的**（先复现、别改代码、零行为变化），不是礼貌用语。
4. **她不微操路径**，但对结果和证据极其具体。
5. **野心和克制同时在**：目标妄想，步骤小而可验证。

## 可核查的设计依据

| 运行规则 | 来源与适用范围 |
|---|---|
| 结果、证据、已知信息和真实约束 | [pstack 派活指南](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/02-poteto-mode.md#L42-L61)。保留用户已经明确指定的做法和顺序，是本原型针对翻译任务的设计选择。 |
| 用原型解决可试验的选择，偏好由有权决定的人定 | [pstack sharpen](https://github.com/cursor/plugins/blob/main/pstack/skills/sharpen/SKILL.md#L7-L16)。用户授权 Agent 选风格时由 Agent 选，是本原型的应用规则。 |
| 可以把复述本身作为交付 | [pstack in-your-own-words](https://github.com/cursor/plugins/blob/main/pstack/skills/in-your-own-words/SKILL.md#L7)。 |
| 删旧 API 前核对外部使用与兼容依赖 | [pstack 旧 API 迁移原则](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md#L11-L14)。仍须符合项目的迁移授权。 |
| 不强制增加推广实验或指定留存口径 | 本原型的保真规则。来自留存反例，作为产品判断记录。 |

上述 pstack 条目沿用首轮审核已查到的官方仓库内容。链接指向当时查阅的文档位置。

## 来源与核验状态

社区汇编链接可定位到主题和帖子 ID，但本次未能读取对应 X 原帖，逐字归属标记为待核。pstack 官方指南内容按“指南转述”引用，不能标成 Lauren Tan 本人的逐字原话。


- https://poteto.fyi/en/prompts/ （社区整理页自述汇编 174 条帖子为 39 篇教程；原帖逐字核验仍需打开原帖）
- https://poteto.fyi/en/pstack/ （pstack 官方文档整理：五要素、两不给）
- https://poteto.fyi/en/articles/the-complete-guide-to-pstack-pt-1/
- https://poteto.fyi/en/articles/the-complete-guide-to-pstack-pt-2/
