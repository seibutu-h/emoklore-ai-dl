#!/usr/bin/env python3
"""戦闘マップを座標で管理する。例: python3 battle_map.py set C3 自分 / list"""
import json, sys
from pathlib import Path
STATE = Path(__file__).with_name("battle-map.json")
def load():
    return json.loads(STATE.read_text()) if STATE.exists() else {"size": [10,10], "cells": {}}
def save(d): STATE.write_text(json.dumps(d, ensure_ascii=False, indent=1))
d = load()
if len(sys.argv) >= 4 and sys.argv[1] == "set":
    d["cells"][sys.argv[2].upper()] = sys.argv[3]; save(d)
    print(f"{sys.argv[2].upper()} に {sys.argv[3]} を置いたよ")
elif len(sys.argv) >= 3 and sys.argv[1] == "move":
    # move <名前> <座標>
    for k,v in list(d["cells"].items()):
        if v == sys.argv[2]: del d["cells"][k]
    d["cells"][sys.argv[3].upper()] = sys.argv[2]; save(d)
    print(f"{sys.argv[2]} は {sys.argv[3].upper()} へ移動したよ")
else:
    for k in sorted(d["cells"]): print(f"{k}: {d['cells'][k]}")
