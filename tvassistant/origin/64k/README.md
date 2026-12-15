# TV Assistant 独立 64k 对话（162 条）

严格首句批次的独立 64k 对话，已去重，全部放在 **`dialogues.json`** 一个文件里。

| 项 | 值 |
|---|---:|
| 条数 | 162 |
| 来源 | 134 原有严格批 + 28 新补 |
| 明文 token | 64,329 – 66,000（中位 65,904） |
| JSON turns token | 67,973 – 85,532（中位 77,071） |

- `dialogues.json`：JSON 数组，每条 `{"id","query","tokens","json_tokens","turns":[{"content","role"}]}`；
- `verify.py`：校验首句、角色交替、紧挨重复、长度；
- `tokens` 为纯文本 `user:/assistant:` 口径，`json_tokens` 为 turns 字符串口径。
