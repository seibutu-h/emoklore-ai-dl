#!/usr/bin/env python3
"""エモクロア判定ダイス。使い方:
  python3 dice.py <個数> <判定値>   … 10面判定（1=クリティカル+1、0=エラー-1）
  python3 dice.py d6 / d3 / d10     … 単純ロール（運勢など）"""
import secrets, sys, json, datetime
LOG = "/home/hatch/workspace/trpg-emoklore/dice-log.jsonl"
def log(rec):
    with open(LOG, "a") as f: f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(json.dumps(rec, ensure_ascii=False))
if len(sys.argv) >= 2 and sys.argv[1].startswith("d"):
    sides = int(sys.argv[1][1:])
    log({"time": datetime.datetime.now().isoformat(), "roll": f"1D{sides}", "result": secrets.randbelow(sides) + 1})
else:
    n, th = int(sys.argv[1]), int(sys.argv[2])
    dice = [secrets.randbelow(10) for _ in range(n)]
    succ = sum(1 for d in dice if 1 <= d <= th)
    crit = sum(1 for d in dice if d == 1)
    err = sum(1 for d in dice if d == 0)
    log({"time": datetime.datetime.now().isoformat(), "n": n, "threshold": th, "dice": dice, "success": succ + crit - err})
