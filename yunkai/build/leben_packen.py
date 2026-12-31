"""Packt die Bilder aus insel.py ORDNER --leben: je Stück ein Grundbild, ein Bogen mit den beweglichen Teilen, das Licht der Nacht und der Bewohner.
python3 leben_packen.py QUELLE ZIEL  ->  ZIEL/*.webp und ZIEL/leben.js (Maße, Punkte)"""
import sys, os, glob, json
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageFilter
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../wolken/build/symbole")]
from insel_leben import EBENEN, NACHT, WINKEN, LEUTE
from insel_stuecke import STUECKE, EIGEN
q, z = sys.argv[1:3]; os.makedirs(z, exist_ok=True)


def bogen(teile, name, guete, breite=512):
    """Beschnittene Teile reihenweise in ein Bild. Je Teil: Ort im Stück (x, y), Größe (b, h), Ort im Bogen (u, v)."""
    aus, x, y, reihe, setz = {}, 2, 2, 0, []
    for n, b in sorted(teile.items(), key=lambda t: -t[1].height if t[1].getbbox() is None else -(t[1].getbbox()[3] - t[1].getbbox()[1])):
        k = b.getbbox(); k = (max(0, k[0] - 1), max(0, k[1] - 1), min(b.width, k[2] + 1), min(b.height, k[3] + 1)); w, h = k[2] - k[0], k[3] - k[1]
        if x + w + 2 > breite: x, y, reihe = 2, y + reihe + 4, 0
        setz.append((b.crop(k), (x, y))); aus[n] = dict(x=k[0], y=k[1], b=w, h=h, u=x, v=y); x += w + 4; reihe = max(reihe, h)
    r = Image.new("RGBA", (breite, y + reihe + 2)); [r.paste(b, p) for b, p in setz]; r.save(f"{z}/{name}.webp", quality=guete, method=6, alpha_quality=90); return aus


def gluehen(b, staerke=1, weich=False):
    """Nachtlicht mit Schein um helle Stellen, zum Addieren. Auf Schwarz."""
    s = Image.new("RGB", b.size); s.paste(b.convert("RGB"), mask=b.getchannel("A")); a = np.asarray(s).astype(float); hell = Image.fromarray((np.clip(a - 95, 0, 255) * 1.35).clip(0, 255).astype("uint8"))
    for r, f in ((5, .55), (16, .6)): a = 255 - (255 - a) * (1 - f * np.asarray(hell.filter(ImageFilter.GaussianBlur(r))).astype(float) / 255)
    a = np.where(a.max(axis=2, keepdims=True) < 7, 0, a * staerke).clip(0, 255)
    if weich: a = np.where(a > 0, 205 * (1 - np.exp(-a / 165)), 0)  # helle Wände nicht ausbrennen
    return Image.fromarray(a.astype("uint8"))


lade = lambda n: Image.open(f"{q}/{n}.png").convert("RGBA")


def raster(bilder, name, sp, b, h, guete, modus="RGBA"):
    r = Image.new(modus, (sp * b, -(-len(bilder) // sp) * h)); [r.paste(k.resize((b, h), Image.LANCZOS), (i % sp * b, i // sp * h)) for i, k in enumerate(bilder)]; r.save(f"{z}/{name}.webp", quality=guete, method=6)


def stueck(id):
    lade(id + "_t").save(f"{z}/{id}.webp", quality=84, method=6); st = STUECKE.get(id, {}); l = [gluehen(lade(f"{id}_n{i:02d}"), .62 if id == "wohnung" else 1, id not in EBENEN) for i in range(NACHT.get(id, 1))]; l[0].save(f"{z}/{id}_n.webp", quality=70, method=6)
    n = [e for e in EBENEN[id] if e != "t"] if id in EBENEN else [e for e, _ in st.get("teile", []) if e != "weg"] + [e for e in EIGEN.get(id, []) if e != "erde"]; t = {e: lade(f"{id}_{e}") for e in n}
    if id == "wohnung":
        for i in range(3): p = lade(f"puff{i}_"); p = p.crop(p.getbbox()); t[f"puff{i}"] = p.resize((104, round(104 * p.height / p.width)), Image.LANCZOS)
    d = dict(p=json.load(open(f"{q}/{id}.json")), t=bogen(t, id + "_e", 88) if t else {}); S = st.get("S", "").split()
    if S:  # Nachtlicht der Teile, gleiche Anordnung wie im Bogen
        g = Image.open(f"{z}/{id}_e.webp"); r = Image.new("RGB", g.size)
        for e in S: m = d["t"][e]; r.paste(gluehen(lade(f"{id}_l_{e}"), 1, True).crop((m["x"], m["y"], m["x"] + m["b"], m["y"] + m["h"])), (m["u"], m["v"]))
        r.save(f"{z}/{id}_l.webp", quality=72, method=6); d["l"] = 1
    if len(l) > 1: raster(l, id + "_nt", 6, 96, 134, 72, "RGB")  # Lichtschein am Boden, weich, leben.js blendet zwischen den Bildern über
    if id == "weltkarte":
        e = [lade(f"{id}_erde{i:02d}") for i in range(60)]; k = [b.getbbox() for b in e]; k = (min(b[0] for b in k) - 1, min(b[1] for b in k) - 1, max(b[2] for b in k) + 1, max(b[3] for b in k) + 1); raster([b.crop(k) for b in e], id + "_b", 10, k[2] - k[0], k[3] - k[1], 80); d["b"] = [*k[:2], k[2] - k[0], k[3] - k[1]]
    return id, d


aus = dict(Pool(4).map(stueck, [*EBENEN, *STUECKE], 1))
for id in LEUTE: raster([lade(f"wer_{id}_{i:02d}") for i in range(WINKEN)], "wer_" + id, 6, 200, 231, 82)
dateien = sorted(os.path.basename(f)[:-5] for f in glob.glob(z + "/*.webp")); open(f"{z}/leben.js", "w").write("// Erzeugt von build/leben_packen.py\nwindow.LEBENDATEN=" + json.dumps(aus, separators=(",", ":")) + ";\nwindow.LEBENLISTE=" + json.dumps(dateien, separators=(",", ":")) + ";\n")
print(len(dateien), "Bilder", sum(os.path.getsize(f) for f in glob.glob(z + "/*.webp")) // 1024, "KB")
