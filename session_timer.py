#!/usr/bin/env python3
"""セッション開始時刻を記録し、経過時間を返す。AIの時間感覚に頼らないための道具。"""
import json, sys
from datetime import datetime, timezone
from pathlib import Path
STATE = Path(__file__).with_name("timer-state.json")
def now(): return datetime.now(timezone.utc)
if len(sys.argv) > 1 and sys.argv[1] == "start":
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 30
    STATE.write_text(json.dumps({"start": now().isoformat(), "limit_min": limit}))
    print(f"開始を記録したよ。目安は{limit}分だね")
else:
    if not STATE.exists():
        print("開始が記録されてないよ"); sys.exit(0)
    d = json.loads(STATE.read_text())
    start = datetime.fromisoformat(d["start"])
    elapsed = (now() - start).total_seconds() / 60
    print(json.dumps({"elapsed_min": round(elapsed,1), "limit_min": d["limit_min"], "over": elapsed >= d["limit_min"]}, ensure_ascii=False))
