# -*- coding: utf-8 -*-
"""Run on 195: chapter txt -> event JSON via local vLLM Qwen3.8-27B."""
from __future__ import annotations

import json
import os
import re
import time
import urllib.request
from pathlib import Path

ROOT = Path(os.environ.get("TL_ROOT", "/tmp/timeline_vol67"))
CH_DIR = ROOT / "chapters"
OUT_DIR = ROOT / "event_extracts"
VLLM = os.environ.get("VLLM_BASE", "http://127.0.0.1:8001/v1")
KEY = os.environ.get("VLLM_KEY", "195")
MODEL = os.environ.get("VLLM_MODEL", "Qwen3.8-27B")
METRICS = VLLM.replace("/v1", "/metrics")
MAX_CHARS = int(os.environ.get("MAX_CHARS", "14000"))

SYSTEM = (
    "你是《想要成为影之实力者》文库时间线助手。"
    "根据给定章节正文，只提取可核对的情节事件，输出严格 JSON（不要 markdown 围栏，不要思考过程）。"
    "口径对齐既有时间线：短句事件；bucket 只能是："
    "表世界：国家/社会 | 表世界：人物 | 暗影庭院 | 教团 | 其他。"
    "闪回/回忆写入 notes 或 bucket=其他并在 text 前加「（闪回）」。"
    "不要分析、玩梗、猜测动机定论。专名用：米德加尔、奥里亚那、三越、暗影庭院、"
    "迪亚波罗斯教团、十三之夜剑、开膛手杰克、克里斯蒂娜、阿尔法、贝塔、希德、暗影 等。"
    "JSON schema: "
    '{"volume":6或7,"chapter":"标题","opus":"id","era_guess":"CC??","events":'
    '[{"bucket":"...","text":"..."}],"notes":"..."}'
)


def metrics():
    raw = urllib.request.urlopen(METRICS, timeout=10).read().decode("utf-8", "replace")

    def g(name):
        m = re.search(r"^%s\{[^}]*\}\s+([0-9.eE+-]+)" % re.escape(name), raw, re.M)
        return float(m.group(1)) if m else 0.0

    return g("vllm:num_requests_running"), g("vllm:num_requests_waiting")


def wait_slot():
    while True:
        running, waiting = metrics()
        if waiting <= 0:
            return
        print("wait slot running=%s waiting=%s" % (running, waiting), flush=True)
        time.sleep(10)


def chat(user_text):
    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": "/no_think\n" + user_text},
        ],
        "temperature": 0.1,
        "max_tokens": 3500,
        "chat_template_kwargs": {"enable_thinking": False},
    }
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        VLLM.rstrip("/") + "/chat/completions",
        data=data,
        headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer %s" % KEY,
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=900) as resp:
        result = json.loads(resp.read().decode("utf-8"))
    msg = result["choices"][0]["message"]["content"]
    msg = re.sub(r"<think>.*?</think>", "", msg, flags=re.S).strip()
    return msg


def parse_json(text):
    text = text.strip()
    if text.startswith("```"):
        text = re.sub(r"^```(?:json)?\s*", "", text)
        text = re.sub(r"\s*```$", "", text)
    # find outermost object
    m = re.search(r"\{.*\}", text, flags=re.S)
    if not m:
        raise ValueError("no json object")
    return json.loads(m.group(0))


def chunk_body(body):
    if len(body) <= MAX_CHARS:
        return [body]
    parts = []
    start = 0
    while start < len(body):
        end = min(start + MAX_CHARS, len(body))
        if end < len(body):
            # break on paragraph
            cut = body.rfind("\n\n", start + MAX_CHARS // 2, end)
            if cut > start:
                end = cut
        parts.append(body[start:end])
        start = end
    return parts


def merge_events(base, extra):
    seen = set()
    out = []
    for e in (base.get("events") or []) + (extra.get("events") or []):
        key = (e.get("bucket"), e.get("text"))
        if key in seen:
            continue
        seen.add(key)
        out.append(e)
    base["events"] = out
    notes = []
    for n in (base.get("notes"), extra.get("notes")):
        if n and n not in notes:
            notes.append(n)
    if notes:
        base["notes"] = " | ".join(notes)
    return base


def extract_one(meta, body):
    parts = chunk_body(body)
    merged = None
    for i, part in enumerate(parts):
        user = (
            "volume=%s\nchapter=%s\nopus=%s\nchunk=%d/%d\n\n正文：\n%s"
            % (meta["volume"], meta["title"], meta["opus"], i + 1, len(parts), part)
        )
        wait_slot()
        print(
            "  chunk %d/%d (%d chars)" % (i + 1, len(parts), len(part)),
            flush=True,
        )
        raw = chat(user)
        obj = parse_json(raw)
        if merged is None:
            merged = obj
        else:
            merged = merge_events(merged, obj)
    merged["volume"] = int(meta["volume"])
    merged["chapter"] = meta["title"]
    merged["opus"] = str(meta["opus"])
    if "era_guess" not in merged:
        merged["era_guess"] = ""
    if "events" not in merged:
        merged["events"] = []
    return merged


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    files = sorted(CH_DIR.glob("*.txt"))
    print("chapters:", len(files), "root:", ROOT, flush=True)
    for i, path in enumerate(files, 1):
        out = OUT_DIR / ("%s.json" % path.stem)
        if out.exists() and out.stat().st_size > 40:
            print("[%d/%d] skip %s" % (i, len(files), path.name), flush=True)
            continue
        raw = path.read_text(encoding="utf-8")
        # header: VOLUME / ID / TITLE / OPUS / ===== / body
        meta = {"volume": 0, "id": path.stem, "title": path.stem, "opus": ""}
        body = raw
        if "=====" in raw:
            head, body = raw.split("=====", 1)
            for line in head.splitlines():
                if line.startswith("VOLUME:"):
                    meta["volume"] = int(line.split(":", 1)[1].strip())
                elif line.startswith("ID:"):
                    meta["id"] = line.split(":", 1)[1].strip()
                elif line.startswith("TITLE:"):
                    meta["title"] = line.split(":", 1)[1].strip()
                elif line.startswith("OPUS:"):
                    meta["opus"] = line.split(":", 1)[1].strip()
        body = body.strip()
        if meta["id"] in ("cover",) or "彩页" in meta["title"]:
            print("[%d/%d] skip cover %s" % (i, len(files), path.name), flush=True)
            continue
        if len(body) < 80:
            print("[%d/%d] too short %s" % (i, len(files), path.name), flush=True)
            continue
        print(
            "[%d/%d] extract %s (%d chars)" % (i, len(files), path.name, len(body)),
            flush=True,
        )
        t0 = time.time()
        try:
            obj = extract_one(meta, body)
        except Exception as e:
            print("  FAIL:", e, flush=True)
            time.sleep(3)
            continue
        out.write_text(
            json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        print(
            "  ok %.1fs events=%d -> %s"
            % (time.time() - t0, len(obj.get("events") or []), out.name),
            flush=True,
        )
    print("done", flush=True)


if __name__ == "__main__":
    main()
