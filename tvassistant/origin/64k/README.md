# TV Assistant 独立 64k 对话（162 条）

严格首句批次的独立 64k 对话，已去重。

| 文件 | 内容 |
|---|---|
| `gsm8k.jsonl` | gsm8k 格式，一行一条：`{"question": "<turns 字符串>", "answer": ""}` |
| `dialogues.json` | JSON 数组，每条 `{"id","query","tokens","json_tokens","turns"}` |
| `verify.py` | 校验首句、角色交替、紧挨重复、长度 |

| 项 | 值 |
|---|---:|
| 条数 | 162 |
| 明文 token | 64,329 – 66,000（中位 65,904） |
| JSON turns token | 67,973 – 85,532（中位 77,071） |

- 首句严格对齐 issue query；
- 以 user 开头、assistant 结尾，无连续同角色、无紧挨重复。
