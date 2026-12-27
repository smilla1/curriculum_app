"""Abnahmeseite bauen: python3 bauen.py 01_menschen PNG-ORDNER ZIEL [WORT,WORT RUNDE [FRÜHERE,WÖRTER RUNDE]]
Bilder liegen je Wolke gebündelt in bilderN.js, damit die Seite mit wenigen Dateien auskommt."""
import sys, os, re, json, glob, io, base64, html
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
from pypinyin import pinyin, Style
hier = os.path.dirname(os.path.abspath(__file__)); wurzel = hier + "/../../.."
datei, png, ziel = sys.argv[1:4]; key = datei.split("_")[1]
py = {}
for m in re.finditer(r'<li data-a.*?>([^<]+)</button><span class="vm"><span class="py">(.*?)</span></span>', open(wurzel + "/index.html").read()): py.setdefault(m[1], html.unescape(re.sub(r"<[^>]+>", "", re.sub(r'<span class="aus">.*', "", m[2]))))
py |= {"可爱": "kě'ài", "骄傲": "jiāo'ào"}
quelle = "".join(open(f).read() for f in glob.glob(hier + "/../w_*.py")); ab = set(re.findall(r'@w\("([^"]+)"[^)\n]*, 1\)', quelle))
ab |= set(re.findall(r"^#ABSTRAKT (.*)$", quelle, re.M) and " ".join(re.findall(r"^#ABSTRAKT (.*)$", quelle, re.M)).split())
W, n, titel = [], 0, ""
for l in open(f"{hier}/../../src/themen/{datei}.txt"):
    l = l.strip()
    if l.startswith("## "): titel = l.split("|")[-1].strip()
    elif l.startswith("# "): i, _, d = [x.strip() for x in l[2:].split("|")]; W.append(dict(id=i, de=d, g=[]))
    elif l.startswith("=="): W[-1]["g"].append(dict(de=l[2:].strip(), w=[]))
    elif " = " in l and l[0] not in ">#":
        a, d = l.split(" = ", 1); a = a.split("|")[0].strip(); zh = re.split(r"\s*\[", a)[0].strip(); f = re.search(r"\[(.+?)\]", a); n += 1
        W[-1]["g"][-1]["w"].append([f"{n:03d}", zh, py.get(zh) or (f[1] if f else "".join(x[0] for x in pinyin(zh, style=Style.TONE))), d.split("|")[0].strip(), int(zh in ab)])
if len(sys.argv) > 7:  # FRÜHERE-LISTE RUNDE: schon angenommene Überarbeitungen bleiben in ihrer Wolke, behalten aber ihre Kennung
    for c in W:
        for g in c["g"]: g["w"] = [[w[0] + "r" + sys.argv[7]] + w[1:] if w[1] in sys.argv[6].split(",") and w[1] not in sys.argv[4].split(",") else w for w in g["w"]]
if len(sys.argv) > 5:  # NEU-LISTE RUNDE: überarbeitete Wörter als eigene Gruppe nach oben, mit eigener Kennung
    neu, runde = set(sys.argv[4].split(",")), sys.argv[5]; oben = dict(id="neu" + runde, de="Überarbeitet", g=[])
    for c in W:
        x = [[w[0] + "r" + runde] + w[1:] for g in c["g"] for w in g["w"] if w[1] in neu]
        if x: oben["g"].append(dict(de=c["de"], w=x))
        for g in c["g"]: g["w"] = [w for w in g["w"] if w[1] not in neu]
        c["g"] = [g for g in c["g"] if g["w"]]
    W.insert(0, oben)
fehlt = [w[1] for c in W for g in c["g"] for w in g["w"] if not os.path.exists(f"{png}/{w[1]}.png")]
if fehlt: sys.exit("fehlt: " + " ".join(fehlt))
os.makedirs(ziel, exist_ok=True); s = ""
def web(w): b = io.BytesIO(); Image.open(f"{png}/{w[1]}.png").save(b, "webp", quality=86, method=4); return w[0], "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode()
for i, c in enumerate(W, 1):
    with ThreadPoolExecutor(4) as x: B = dict(x.map(web, [w for g in c["g"] for w in g["w"]]))
    open(f"{ziel}/bilder{i}.js", "w").write(f"bilder({json.dumps(B)});"); s += f'<script src="bilder{i}.js" async></script>\n'
t = open(hier + "/seite.html").read().replace("__TITEL__", titel).replace("__KEY__", key).replace("__DATEN__", json.dumps(W, ensure_ascii=False).replace("<", "\\u003c"))
for a, b in (("im.src=o.id+'.webp';", ""), (";im.loading='lazy'", ""), ("K[o.id]={k,m,n}", "K[o.id]={k,m,n,im}"), ("$('di').src=o.id+'.webp'", "$('di').src=B[o.id]||''"), ("zeig();\n(async", "zeig();\nfunction bilder(b){for(const i in b){B[i]=b[i];K[i].im.src=b[i]}}\n(async"), ("const LS=", "const B={},LS="), ("</script>\n</body>", "</script>\n" + s + "</body>")):
    assert a in t, a; t = t.replace(a, b)
open(ziel + "/index.html", "w").write(t); print(titel, n, "Wörter", len(ab), [c["id"] for c in W])
