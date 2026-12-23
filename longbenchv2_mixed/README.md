# LongBench v2 — mixed-length（2k / 4k / 8k / 16k / 32k，各 10 条）

从 `longbenchv2_buckets/longbenchv2_136.jsonl` 的 `_tokens >= 32768` 候选中固定 seed=42 抽 50 条 `_id` 不重复的样本，按组分配目标长度并截断上下文。

| bucket | target tokens | 条数 |
|---|---:|---:|
| `2k` | 2,048 | 10 |
| `4k` | 4,096 | 10 |
| `8k` | 8,192 | 10 |
| `16k` | 16,384 | 10 |
| `32k` | 32,768 | 10 |
| **合计** | | **50** |

## 文件

- `mixed_length_v2.jsonl`：LongBench v2 字段（保留原 `question/choice_A-D/answer` 等），`context` 为截断后的文本；额外字段 `_tokens`（截断后 context token 数）、`bucket`（`2k` 等）、`target_tokens`。
- `mixed_length_gsm8k.jsonl`：`{"question": "<context>\n\n<原 question>", "answer": "<原答案字母>"}`，每条同样为 10 条/桶。
- `mixed_length.manifest.json`：每条 `_id`、bucket、原 context token 数、截断后 token 数。

## 截断方式

与之前一致：`tokenizers.Tokenizer`（Qwen3.8-27B）对原 `context` 编码，取前 `target_tokens` 个 token id，再 `decode`；输出 `_tokens` 已用同一 tokenizer 重新编码确认等于目标长度（2,048/4,096/8,192/16,384/32,768）。

选择：从 136 条中 `_tokens >= 32,768` 的 84 条候选里，用 `random.Random(42).shuffle` 后取前 50 条，`_id` 无重复。按 bucket 顺序（2k → 4k → 8k → 16k → 32k）排列。
