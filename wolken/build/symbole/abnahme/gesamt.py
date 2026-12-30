"""Durchsicht aller Icons, wie sie in der App stehen: python3 gesamt.py ZIEL [PNG-ORDNER]
Schreibt index.html, daten.js und je Wolke b-<Wolke>.js mit den Bildern aus ../../../b. Bilder aus PNG-ORDNER (überarbeitete Fassungen, <Wort>.png) gehen vor. Kennung = Codepunkte des Worts, bleibt also über Fassungen gleich."""
import sys, os, re, json, glob, io, base64, html, shutil
from pypinyin import pinyin, Style
hier = os.path.dirname(os.path.abspath(__file__)); wurzel = hier + "/../../.."; ziel = sys.argv[1]; os.makedirs(ziel, exist_ok=True)
py = {}
for m in re.finditer(r'<li data-a[^>]*><(?:button|span) class="vz[^>]*>([^<]+)</(?:button|span)><span class="vm"><span class="py">((?:<span class="t\d">[^<]*</span>|[^<])*)</span>', open(wurzel + "/index.html", encoding="utf-8").read()):
    py.setdefault(m[1], html.unescape(re.sub(r"<[^>]+>", "", m[2])))
py |= {"可爱": "kě'ài", "骄傲": "jiāo'ào"}
neu = sys.argv[2] if len(sys.argv) > 2 else None
def webp(k, zh):
    p = f"{neu}/{zh}.png"
    if not neu or not os.path.exists(p): return open(f"{wurzel}/b/s-{k}.webp", "rb").read()
    from PIL import Image; s = io.BytesIO(); Image.open(p).convert("RGBA").save(s, "WEBP", quality=82, method=6); return s.getvalue()
D, n, ohne = [], 0, []
for f in sorted(glob.glob(hier + "/../../src/themen/*.txt")):
    for l in open(f, encoding="utf-8"):
        l = l.strip()
        if l.startswith("## "): i, _, d = [x.strip() for x in l[3:].split("|")]; D.append(dict(id=i, de=d, w=[]))
        elif l.startswith("# "): i, _, d = [x.strip() for x in l[2:].split("|")]; D[-1]["w"].append(dict(id=i, de=d, g=[]))
        elif l.startswith("=="): D[-1]["w"][-1]["g"].append(dict(de=l[2:].strip(), w=[]))
        elif " = " in l and l[0] not in ">#":
            a, d = l.split(" = ", 1); zh = re.split(r"[ |\[]", a)[0]; k = re.search(r"\[(.+?)\]", a); n += 1
            if zh not in py: ohne.append(zh)
            D[-1]["w"][-1]["g"][-1]["w"].append(["-".join(f"{ord(c):04x}" for c in zh), zh, py.get(zh) or (k[1] if k else "".join(x[0] for x in pinyin(zh, style=Style.TONE))), d.split("|")[0].strip()])
for b in D:
    for c in b["w"]:
        B = {w[0]: "data:image/webp;base64," + base64.b64encode(webp(w[0], w[1])).decode() for g in c["g"] for w in g["w"]}
        open(f"{ziel}/b-{c['id']}.js", "w").write(f"bilder({json.dumps(B)});")
open(ziel + "/daten.js", "w", encoding="utf-8").write("const D=" + json.dumps(D, ensure_ascii=False, separators=(",", ":")) + ";")
shutil.copy(hier + "/gesamt.html", ziel + "/index.html")
print(n, "Icons,", sum(len(b["w"]) for b in D), "Wolken; Pinyin nicht aus der App:", ohne)
