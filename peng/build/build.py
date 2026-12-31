#!/usr/bin/env python3
"""碰 · Pèng: python3 build.py [--schriften ORDNER]. Schreibt sw.js, mit --schriften auch die Schriftauszüge (fonttools, brotli, skia-pathops).
Nach jeder Änderung an peng/ oder yunkai/daten.js laufen lassen."""
import argparse, hashlib, json, os, subprocess, sys
HIER = os.path.dirname(os.path.abspath(__file__)); APP = os.path.dirname(HIER)
ap = argparse.ArgumentParser(); ap.add_argument("--schriften"); a = ap.parse_args()
lies = lambda f, m="r": open(os.path.join(APP, f), m, **({} if "b" in m else {"encoding": "utf-8"})).read()
if a.schriften:
    cps = {ord(c) for f in ("../yunkai/daten.js", "app.js", "index.html") for c in lies(f) if ord(c) > 0x2000} | set(range(0x20, 0x7f)) | set(range(0xa0, 0x180)) | set(range(0x1cd, 0x1dd))
    for g, n in ((400, "Normal"), (700, "Bold")):
        subprocess.run(["pyftsubset", os.path.join(a.schriften, f"SourceHanSansCN-{n}.otf"), "--unicodes=" + ",".join(f"{c:x}" for c in cps), "--flavor=woff2", "--layout-features=kern", "--no-hinting", "--desubroutinize", f"--output-file={APP}/fonts/shs-{g}.woff2"], check=True)
    sys.path.insert(0, os.path.join(APP, "../zeichen/build")); from schriften import verschmelze   # sonst dunkle Nähte auf dem iPhone
    for g in (400, 700): verschmelze(f"{APP}/fonts/shs-{g}.woff2")
d = ["index.html", "app.css", "app.js", "tropfen.js", "musik.js", "../yunkai/daten.js", "../yunkai/sicherung.js", "manifest.json", "icon-180.png", "icon-192.png", "icon-512.png", "fonts/shs-400.woff2", "fonts/shs-700.woff2", "../yunkai/fonts/hand.woff2", "../yunkai/fonts/notiz.woff2"]
tpl = lies("build/sw.tpl.js"); stand = hashlib.sha1(b"".join(lies(x, "rb") for x in d) + tpl.encode()).hexdigest()[:8]
open(os.path.join(APP, "sw.js"), "w", encoding="utf-8").write(tpl.replace("{{STAND}}", stand).replace("{{DATEIEN}}", json.dumps(["./"] + d))); print("sw.js", stand)
