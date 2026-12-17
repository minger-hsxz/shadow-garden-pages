# 文库第 6/7 卷事件提取（195 / Qwen3.8）

**状态：已完成（2026-12-14）。** 结果在 `时间线/sources/event_extracts/`。  
**卷六／七展示**：均压成大事件 `vol6_summary.json`、`vol7_summary.json`；时间列写 `CC 16 · 开膛手杰克` / `CC 16 · 精灵国王位继承战`（不写卷第几）。不定时点的回忆／闲话不入表。细碎章回 json 仅作底稿。

## 输入

- 章节索引：`时间线/sources/tianchanzi_vol67_opus_index.json`
- 章节正文：天禅子 opus（临时目录抽取，**不入 git**）
- 脚本：`extract_events_on_195.py`（195：`/tmp/timeline_vol67`）

## 输出

每章一份 JSON → `sources/event_extracts/vol{N}_{id}.json`；再整理进 README，形式对齐 CC15、按章节分小节。
