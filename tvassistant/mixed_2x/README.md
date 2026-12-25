# LongBench v2 — mixed-length 2x（130 条）

把 `tvassistant/mixed/` 的 65 条完整顺序复制一遍：前 65 条完全相同，后 65 条是同样的 65 条。所有字段（包括 `_id`）都原样重复。

| bucket | target tokens | 条数 |
|---|---:|---:|
| `2k` | 2,048 | 20 |
| `4k` | 4,096 | 20 |
| `8k` | 8,192 | 20 |
| `16k` | 16,384 | 20 |
| `32k` | 32,768 | 20 |
| `40k` | 40,960 | 10 |
| `56k` | 57,344 | 10 |
| `64k` | 65,536 | 10 |
| **合计** | | **130** |

- `mixed_length_v2.jsonl` / `mixed_length_gsm8k.jsonl`：均为 130 行；
- `mixed_length.manifest.json`：130 条索引，index 0–64 与 65–129 内容相同；
- `verify.py`：校验两个半区完全一致、bucket 数量翻倍、token 数正确。
