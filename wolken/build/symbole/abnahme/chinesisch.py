"""Abnahme der chinesisch beschrifteten Icons für en.html: python3 chinesisch.py ZIEL PNG-ORDNER BESCHRIFTUNG.json DATEN.js
BESCHRIFTUNG.json: {Wort: ["TICKET → 门票", …]}; Wörter mit leerer Liste erscheinen unter „Unverändert“ mit dem heutigen Bild. Nutzt gesamt.html, baut also auf derselben Datenbank-Form auf (marken-zh/<Codepunkte>)."""
import sys, os, re, io, json, base64
from PIL import Image
hier = os.path.dirname(os.path.abspath(__file__)); ziel, png, T = sys.argv[1], sys.argv[2], json.load(open(sys.argv[3], encoding="utf-8")); os.makedirs(ziel, exist_ok=True); b = hier + "/../../../b/"
D = json.loads(open(sys.argv[4], encoding="utf-8").read()[8:-1]) if len(sys.argv) > 4 else sys.exit("daten.js von gesamt.py als viertes Argument angeben")
W, rest = [], []
def bild(k, zh):
    p = f"{png}/{zh}.png"
    if T[zh]: s = io.BytesIO(); Image.open(p).convert("RGBA").save(s, "WEBP", quality=82, method=6); s = s.getvalue()
    else: q = f"{b}en-s-{k}.webp"; s = open(q if os.path.exists(q) else f"{b}s-{k}.webp", "rb").read()
    return "data:image/webp;base64," + base64.b64encode(s).decode()
for x in D:
    w = []
    for c in x["w"]:
        for g in c["g"]:
            for k, zh, py, de in g["w"]:
                if zh in T: (w if T[zh] else rest).append([k, zh, py + (" · " + ", ".join(T[zh]) if T[zh] else ""), de])
    if w: W.append(dict(id="zh-" + x["id"], de=x["de"], g=[dict(de="", w=w)]))
W.append(dict(id="zh-rest", de="Unverändert geblieben", g=[dict(de="Einheiten, Codes, Buchstaben und Fremdsprachen", w=rest)]))
for c in W: open(f"{ziel}/b-{c['id']}.js", "w").write("bilder(" + json.dumps({k: bild(k, zh) for g in c["g"] for k, zh, *_ in g["w"]}) + ");")
open(ziel + "/daten.js", "w", encoding="utf-8").write("const D=" + json.dumps([dict(id="zh", de="Alle", w=W)], ensure_ascii=False, separators=(",", ":")) + ";")
h = open(hier + "/gesamt.html", encoding="utf-8").read(); n = sum(len(c["g"][0]["w"]) for c in W[:-1])
for a, c in ((r"<title>.*?</title>", "<title>Chinesische Beschriftung</title>"), (r'(<meta name="claude:search" content=")[^"]*', rf"\g<1>Abnahme von {n} Icons der Wortwolken-App mit chinesischer statt deutscher oder englischer Beschriftung, für die Fassung für Chinesen (en.html)."),
             (r"<h1>.*?</h1>", "<h1>Chinesische Beschriftung</h1>"), (r"(<h1>.*?</h1>\s*)<p>.*?</p>", rf"\1<p>{n} Icons mit chinesischem statt deutschem oder englischem Text, gedacht für die Fassung für Chinesen. Unter jedem Icon steht, was ersetzt wurde. Passt etwas nicht, tippe auf „Korrigieren“ oder öffne das Bild und schreib es dazu. Ganz unten stehen die Icons, die ich unverändert gelassen habe.</p>"),
             (r'<select id="ber"', '<select id="ber" hidden'), (r"LS='icons-gesamt'", "LS='icons-chinesisch'")):
    h, m = re.subn(a, c, h, count=1, flags=re.S); assert m, a
h = h.replace("groesse(merk(LS+'-gross')==='1')", "groesse(merk(LS+'-gross')!=='0')"); h = h.replace("von ${W.length} Wolken durch", "von ${W.length} Gruppen durch")
open(ziel + "/index.html", "w", encoding="utf-8").write(h); print(n, "geändert,", len(rest), "unverändert,", len(W), "Gruppen")
