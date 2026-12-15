# TV Assistant 独立 64k 对话（162 条）

来自严格首句批次的独立 64k 对话，已去重。

| 项 | 值 |
|---|---:|
| 条数 | 162 |
| 来源 | 134 原有严格批 + 28 新补 |
| 每条形如 | `dialogues/000.json` … `161.json` |
| 明文 token | 64,329 – 66,000（中位 65,904） |
| JSON turns token | 67,973 – 85,532（中位 77,071） |

- 格式：`{"id","query","tokens","json_tokens","turns":[{"content","role"}]}`；
- `tokens` 为纯文本 `user:/assistant:` 口径，`json_tokens` 为 turns 字符串口径；
- 校验：`verify.py`（首句严格对齐、角色交替、无紧挨重复、以 assistant 结尾）；
- 每条 64k 左右，独立无重复。
