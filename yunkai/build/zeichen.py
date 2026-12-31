#!/usr/bin/env python3
"""Strichdaten für das eigene Sternbild: python3 zeichen.py ORDNER (entpacktes npm-Paket hanzi-writer-data, Arphic Public License).
Alle Zeichen der App und die 3755 häufigen aus GB2312, Mittellinien vereinfacht und als Text gepackt, nach ../zeichen.js.
Code je Punkt: x, y als Zeichen ab "#" (35), 0 bis 85, ohne Backslash; Striche getrennt durch Leerzeichen."""
import json, os, sys
APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
lvl1 = [bytes([a, b]).decode("gb2312", "ignore") for a in range(0xb0, 0xd8) for b in range(0xa1, 0xff)]
roh = open(APP + "/daten.js", encoding="utf-8").read(); alle = sorted({c for c in lvl1 if c} | {c for c in roh if "\u4e00" <= c <= "\u9fff"})
def rdp(p, e):
    if len(p) < 3: return p
    (ax, ay), (bx, by) = p[0], p[-1]; l = ((bx - ax) ** 2 + (by - ay) ** 2) ** .5 or 1
    d = [abs((bx - ax) * (ay - y) - (ax - x) * (by - ay)) / l for x, y in p[1:-1]]; m = max(d); i = d.index(m) + 1
    return rdp(p[:i + 1], e)[:-1] + rdp(p[i:], e) if m > e else [p[0], p[-1]]
def z(v): c = 35 + max(0, min(85, round(v / 12.05))); return chr(c + (c >= 92))
aus, fehlt = {}, []
for c in alle:
    f = f"{sys.argv[1]}/{c}.json"
    if not os.path.exists(f): fehlt.append(c); continue
    aus[c] = " ".join("".join(z(x) + z(900 - y) for x, y in rdp([tuple(q) for q in m], 9)) for m in json.load(open(f, encoding="utf-8"))["medians"])
open(APP + "/zeichen.js", "w", encoding="utf-8").write("// Erzeugt von build/zeichen.py. Strichdaten: Make Me a Hanzi / hanzi-writer-data, Arphic Public License (LIZENZ_STERNBILDER.txt)\nwindow.STRICHE=" + json.dumps(aus, ensure_ascii=False, separators=(",", ":")) + ";\n")
print(len(aus), "Zeichen,", os.path.getsize(APP + "/zeichen.js") // 1024, "KB, fehlt:", "".join(fehlt))
