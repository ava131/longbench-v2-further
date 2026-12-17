# TV Assistant 独立 64k 对话（162 条）

由同一批 162 条独立对话按 **JSON turns 口径**截到 ≤65,536 tokens（Qwen tokenizer），保留完整轮次并以 assistant 结尾。

| 文件 | 内容 |
|---|---|
| `gsm8k.jsonl` | 162 行：`{"question": "<turns 字符串>", "answer": ""}` |
| `dialogues.json` | 162 条 `{"id","query","tokens","json_tokens","turns"}` |
| `index.jsonl` | 索引 |
| `verify.py` | 校验脚本 |

| 项 | 值 |
|---|---:|
| 条数 | 162 |
| JSON turns token | 65,406 – 65,536（中位 65,513） |
| 纯文本 token | 50,828 – 63,469（中位 56,051） |

- 首句严格对齐 issue query；
- 以 user 开头、assistant 结尾，无连续同角色、无紧挨重复。
