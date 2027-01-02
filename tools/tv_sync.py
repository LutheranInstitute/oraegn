#!/usr/bin/env python3
"""æ TV · append a GÆMR channel for every game in juegos.json (tv: true) that canales.json doesn't carry yet.
Appends at the end so channel numbers never move. Dry run by default; --write saves canales.json in place.
Usage: python3 tv_sync.py juegos.json canales.json [--write]   · MIT © 2027 Yæl Méndez · #opensourceware"""
import json, sys
j, c = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])); ch = c["canales"]; have = " ".join(x.get("embed", "") + " " + x.get("pagina", "") for x in ch)
new = [{"grupo": "GÆMR", "emoji": g.get("emoji", "🎮"), "nombre": g.get("name", g["id"]), "que": g.get("es", ""), "embed": g["url"], "pagina": g["url"]}
       for g in j["juegos"] if g.get("tv") and g.get("url") and g["url"] not in have]
print(f"{len(ch)} canales · {len(new)} nuevos: " + ", ".join(n["nombre"] for n in new))
if "--write" in sys.argv and new: ch.extend(new); open(sys.argv[2], "w").write(json.dumps(c, indent=2, ensure_ascii=False) + "\n")
