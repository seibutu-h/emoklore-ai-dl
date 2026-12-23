#!/usr/bin/env python3
"""エモクロア判定ダイス。使い方:
  python3 dice.py <個数> <判定値> [--label 名前] [--need 必要成功数]
  python3 dice.py d6 / d3 / d10     … 単純ロール（運勢など）
ログ保存先: 環境変数 EMOKLORE_DICE_LOG、なければスクリプトと同じフォルダの dice-log.jsonl"""
import argparse, secrets, sys, json, datetime, os
from pathlib import Path

LOG = Path(os.environ.get("EMOKLORE_DICE_LOG") or Path(__file__).resolve().parent / "dice-log.jsonl")

def log(rec):
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(json.dumps(rec, ensure_ascii=False))

def main(argv=None):
    p = argparse.ArgumentParser(description="エモクロア判定ダイス")
    p.add_argument("args", nargs="+", help="<個数> <判定値>、または d6 など")
    p.add_argument("--label", default=None, help="判定の名前（例: 共鳴判定、探索）")
    p.add_argument("--need", type=int, default=None, help="必要成功数")
    a = p.parse_args(argv)
    now = datetime.datetime.now().astimezone().isoformat()
    if len(a.args) == 1 and a.args[0].startswith("d"):
        try:
            sides = int(a.args[0][1:])
            if sides < 2: raise ValueError
        except ValueError:
            p.error("単純ロールは d6 のように2以上の面数で指定してください")
        log({"time": now, "label": a.label, "roll": f"1D{sides}", "result": secrets.randbelow(sides) + 1})
        return
    if len(a.args) != 2:
        p.error("判定は <個数> <判定値> の2つで指定してください（例: dice.py 3 7 --label 探索 --need 1）")
    try:
        n, th = int(a.args[0]), int(a.args[1])
        if n < 1 or not (0 <= th <= 9): raise ValueError
    except ValueError:
        p.error("個数は1以上、判定値は0〜9の整数で指定してください")
    dice = [secrets.randbelow(10) for _ in range(n)]
    crit = sum(1 for d in dice if d == 1)
    err = sum(1 for d in dice if d == 0)
    success = sum(1 for d in dice if 1 <= d <= th) + crit - err
    rec = {"time": now, "label": a.label, "n": n, "threshold": th, "dice": dice,
           "crit": crit, "error": err, "success": success, "need": a.need}
    if a.need is not None:
        rec["achieved"] = success >= a.need
    log(rec)

if __name__ == "__main__":
    main()
