"""Packt die Bilder aus insel.py ORDNER --leben: je Stück ein Grundbild, ein Bogen mit den beweglichen Teilen, das Licht der Nacht und der Bewohner.
python3 leben_packen.py QUELLE ZIEL  ->  ZIEL/*.webp und ZIEL/leben.js (Maße, Punkte)"""
import sys, os, glob, json
import numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../wolken/build/symbole"))
from insel_leben import EBENEN, NACHT, WINKEN
q, z = sys.argv[1:3]; os.makedirs(z, exist_ok=True); aus = {}


def bogen(teile, name, guete, breite=512):
    """Beschnittene Teile reihenweise in ein Bild. Je Teil: Ort im Stück (x, y), Größe (b, h), Ort im Bogen (u, v)."""
    aus, x, y, reihe, setz = {}, 2, 2, 0, []
    for n, b in sorted(teile.items(), key=lambda t: -t[1].height if t[1].getbbox() is None else -(t[1].getbbox()[3] - t[1].getbbox()[1])):
        k = b.getbbox(); k = (max(0, k[0] - 1), max(0, k[1] - 1), min(b.width, k[2] + 1), min(b.height, k[3] + 1)); w, h = k[2] - k[0], k[3] - k[1]
        if x + w + 2 > breite: x, y, reihe = 2, y + reihe + 4, 0
        setz.append((b.crop(k), (x, y))); aus[n] = dict(x=k[0], y=k[1], b=w, h=h, u=x, v=y); x += w + 4; reihe = max(reihe, h)
    r = Image.new("RGBA", (breite, y + reihe + 2)); [r.paste(b, p) for b, p in setz]; r.save(f"{z}/{name}.webp", quality=guete, method=6, alpha_quality=90); return aus


def gluehen(b, staerke=1):
    """Nachtlicht mit Schein um helle Stellen, zum Addieren. Auf Schwarz."""
    s = Image.new("RGB", b.size); s.paste(b.convert("RGB"), mask=b.getchannel("A")); a = np.asarray(s).astype(float); hell = Image.fromarray((np.clip(a - 95, 0, 255) * 1.35).clip(0, 255).astype("uint8"))
    for r, f in ((5, .55), (16, .6)): a = 255 - (255 - a) * (1 - f * np.asarray(hell.filter(ImageFilter.GaussianBlur(r))).astype(float) / 255)
    a = np.where(a.max(axis=2, keepdims=True) < 7, 0, a * staerke).clip(0, 255)
    return Image.fromarray(a.astype("uint8"))


lade = lambda n: Image.open(f"{q}/{n}.png").convert("RGBA")
for id, e in EBENEN.items():
    lade(id + "_t").save(f"{z}/{id}.webp", quality=86, method=6); l = [gluehen(lade(f"{id}_n{i:02d}"), .62 if id == "wohnung" else 1) for i in range(NACHT[id])]; l[0].save(f"{z}/{id}_n.webp", quality=74, method=6)
    t = {n: lade(f"{id}_{n}") for n in e if n != "t"}
    if id == "wohnung":
        for i in range(3): p = lade(f"puff{i}_"); p = p.crop(p.getbbox()); t[f"puff{i}"] = p.resize((104, round(104 * p.height / p.width)), Image.LANCZOS)
    aus[id] = dict(p=json.load(open(f"{q}/{id}.json")), t=bogen(t, id + "_e", 88) if t else {})
    if len(l) > 1:  # Lichtschein am Boden, weich, viertel Auflösung, leben.js blendet zwischen den Bildern über
        r = Image.new("RGB", (6 * 96, 6 * 134)); [r.paste(b.resize((96, 134), Image.LANCZOS), (i % 6 * 96, i // 6 * 134)) for i, b in enumerate(l)]; r.save(f"{z}/{id}_nt.webp", quality=72, method=6)
    r = Image.new("RGBA", (200 * 6, 231 * 4)); [r.paste(lade(f"{id}_wer{i:02d}").resize((200, 231), Image.LANCZOS), (i % 6 * 200, i // 6 * 231)) for i in range(WINKEN)]; r.save(f"{z}/{id}_wer.webp", quality=82, method=6)
open(f"{z}/leben.js", "w").write("// Erzeugt von build/leben_packen.py\nwindow.LEBENDATEN=" + json.dumps(aus, separators=(",", ":")) + ";\n")
for id in EBENEN: print(id, sum(os.path.getsize(p) for p in glob.glob(f"{z}/{id}*")) // 1024, "KB")
