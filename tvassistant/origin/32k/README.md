# TV Assistant 独立 32k 对话（gsm8k 格式，162 条）

由 `tvassistant/origin/64k/dialogues.json` 按比例截断到约 32k（JSON turns 口径 32,768 tokens），再回退到 assistant 结尾。

| 项 | 值 |
|---|---:|
| 条数 | 162 |
| 来源 | 162 条独立 64k 对话 |
| JSON turns token | 32,454 – 32,768（中位 32,745） |
| 格式 | `{"question": "<turns 字符串>", "answer": ""}` |

- 每条 question 是 `[{"content":...,"role":...}]` 的字符串；
- 首句严格对齐 issue query；
- 以 user 开头、assistant 结尾，无连续同角色、无紧挨重复。
