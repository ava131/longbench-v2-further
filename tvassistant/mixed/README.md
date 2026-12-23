# LongBench v2 — mixed-length（2k…64k，共 65 条）

原 50 条（2k/4k/8k/16k/32k 各 10）保留，额外补 40k / 56k / 64k 各 5 条，共 **65 条**。

| bucket | target tokens | 条数 |
|---|---:|---:|
| `2k` | 2,048 | 10 |
| `4k` | 4,096 | 10 |
| `8k` | 8,192 | 10 |
| `16k` | 16,384 | 10 |
| `32k` | 32,768 | 10 |
| `40k` | 40,960 | 5 |
| `56k` | 57,344 | 5 |
| `64k` | 65,536 | 5 |
| **合计** | | **65** |

## 来源与选择

- 源：`longbenchv2_buckets/longbenchv2_136.jsonl`（Qwen3.8-27B `_tokens`）。
- 原 50 条：从 136 条中 `_tokens >= 32768` 的 84 条候选里，`random.Random(42).shuffle` 后取前 50 条，`_id` 互不重复。
- 新增 15 条：用原 50 条的 `_id` 作排除，在未使用候选中：
  - 64k 取 5 条 `_tokens >= 65536`；
  - 56k 取 5 条 `_tokens >= 57344`；
  - 40k 取 5 条 `_tokens >= 40960`；
  - 用 `random.Random(43)` 打乱候选顺序后选择；15 条 `_id` 互不重复。
- 全部 65 条 `_id` 唯一。

## 文件

- `mixed_length_v2.jsonl`：LongBench v2 字段（保留原 `question/choice_A-D/answer` 等），`context` 为截断后的文本；额外字段 `_tokens`（截断后 context token 数）、`bucket`、`target_tokens`。
- `mixed_length_gsm8k.jsonl`：`{"question": "<context>\n\n<原 question>", "answer": "<原答案字母>"}`。
- `mixed_length.manifest.json`：每条 `_id`、bucket、target token、截断后 token、原 context token。
- `verify.py`：校验脚本（tokenizer 路径可由 `QWEN38_TOKENIZER` 指定）。

## 截断

与之前一致：Qwen3.8-27B tokenizer 对原 `context` 编码，取前 `target_tokens` 个 token id，再 `decode`；`_tokens` 重新编码确认等于目标。原 50 条的顺序不变，新增的 15 条按 40k → 56k → 64k 追加在末尾。
