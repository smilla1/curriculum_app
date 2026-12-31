#!/usr/bin/env python3
"""灯海 · Dēnghǎi: python3 build.py [--schrift NotoSerifSC.ttf]. Schreibt sw.js, mit --schrift auch den Schriftauszug (fonttools, brotli, skia-pathops).
Nach jeder Änderung an denghai/ oder yunkai/daten.js laufen lassen."""
import argparse, hashlib, json, os, subprocess, sys, tempfile
HIER = os.path.dirname(os.path.abspath(__file__)); APP = os.path.dirname(HIER)
ap = argparse.ArgumentParser(); ap.add_argument("--schrift"); a = ap.parse_args()
lies = lambda f, m="r": open(os.path.join(APP, f), m, **({} if "b" in m else {"encoding": "utf-8"})).read()
if a.schrift:
    cps = {ord(c) for f in ("../yunkai/daten.js", "app.js", "index.html") for c in lies(f) if ord(c) > 0x2000} | set(range(0x20, 0x7f)) | set(range(0xa0, 0x180)) | set(range(0x1cd, 0x1dd))
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(["pyftsubset", a.schrift, "--unicodes=" + ",".join(f"{c:x}" for c in cps), "--layout-features=kern", "--no-hinting", f"--output-file={t}/a.ttf"], check=True)
        sys.path.insert(0, os.path.join(APP, "../zeichen/build")); from schriften import verschmelze   # sonst dunkle Nähte auf dem iPhone
        for g in (400, 700):   # zwei feste Schnitte: in einer variablen Schrift lassen sich die Striche nicht verschmelzen
            subprocess.run(["fonttools", "varLib.instancer", f"{t}/a.ttf", f"wght={g}", "-o", f"{t}/b.ttf"], check=True)
            subprocess.run(["fonttools", "ttLib.woff2", "compress", "-o", f"{APP}/fonts/serif-{g}.woff2", f"{t}/b.ttf"], check=True); verschmelze(f"{APP}/fonts/serif-{g}.woff2")
d = ["index.html", "app.css", "app.js", "see.js", "klang.js", "../yunkai/daten.js", "../yunkai/sicherung.js", "manifest.json", "icon-180.png", "icon-192.png", "icon-512.png", "fonts/serif-400.woff2", "fonts/serif-700.woff2", "../yunkai/fonts/hand.woff2", "../yunkai/fonts/notiz.woff2"]
if all(os.path.exists(os.path.join(APP, x)) for x in d):
    tpl = lies("build/sw.tpl.js"); stand = hashlib.sha1(b"".join(lies(x, "rb") for x in d) + tpl.encode()).hexdigest()[:8]
    open(os.path.join(APP, "sw.js"), "w", encoding="utf-8").write(tpl.replace("{{STAND}}", stand).replace("{{DATEIEN}}", json.dumps(["./"] + d))); print("sw.js", stand)
