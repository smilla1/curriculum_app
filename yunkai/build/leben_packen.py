"""Packt die Bilder aus insel.py ORDNER --leben: je Stück ein Grundbild, ein Bogen mit dem bewegten Ausschnitt und das Licht der Nacht.
python3 leben_packen.py QUELLE ZIEL  ->  ZIEL/*.webp und ZIEL/leben.js (Maße, Takt)"""
import sys, os, glob, json, math
import numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../wolken/build/symbole"))
from insel_leben import LEBEN, LEUTE, WINKEN
q, z = sys.argv[1:3]; os.makedirs(z, exist_ok=True); aus = {}


def bogen(bilder, name, guete, mal=1, modus="RGBA"):
    """Nur der Ausschnitt, der sich ändert, alle Bilder in einem Raster."""
    a = np.stack([np.asarray(b).astype(int) for b in bilder]); h, w = a.shape[1:3]
    um = (np.abs(a - a[0]).max(axis=(0, 3)) > 5) if len(bilder) > 1 else np.zeros((h, w), bool)
    if not um.any(): return None
    y, x = np.where(um); g = round(1 / mal); x0, y0 = [max(0, int(v.min()) - 2) // g * g for v in (x, y)]; x1, y1 = min(w, -(-(int(x.max()) + 3) // g) * g), min(h, -(-(int(y.max()) + 3) // g) * g); b, t = x1 - x0, y1 - y0
    bw, bh = b // g, t // g; sp = max(1, min(len(bilder), round(math.sqrt(len(bilder) * bh / bw)))); r = Image.new(modus, (sp * bw, -(-len(bilder) // sp) * bh))
    for i, k in enumerate(bilder): r.paste(k.crop((x0, y0, x0 + bw * g, y0 + bh * g)).resize((bw, bh), Image.LANCZOS), (i % sp * bw, i // sp * bh))
    r.save(f"{z}/{name}.webp", quality=guete, method=6, alpha_quality=80); return dict(x=x0, y=y0, b=bw * g, h=bh * g, bw=bw, bh=bh, sp=sp, n=len(bilder))


def gluehen(b, staerke=1):
    """Nachtlicht mit Schein um helle Stellen, zum Addieren. Auf Schwarz, leben.js macht daraus Deckkraft (spart die Hälfte)."""
    s = Image.new("RGB", b.size); s.paste(b.convert("RGB"), mask=b.getchannel("A")); a = np.asarray(s).astype(float); hell = Image.fromarray((np.clip(a - 95, 0, 255) * 1.35).clip(0, 255).astype("uint8"))
    for r, f in ((5, .55), (16, .6)): a = 255 - (255 - a) * (1 - f * np.asarray(hell.filter(ImageFilter.GaussianBlur(r))).astype(float) / 255)
    a = np.where(a.max(axis=2, keepdims=True) < 7, 0, a * staerke).clip(0, 255)
    return Image.fromarray(a.astype("uint8"))


lade = lambda m: [Image.open(p).convert("RGBA") for p in sorted(glob.glob(f"{q}/{m}[0-9][0-9].png"))]
for id, (n, fps, m) in LEBEN.items():
    t, l = lade(id + "_t"), [gluehen(b, .62 if id == "wohnung" else 1) for b in lade(id + "_l")]; assert (len(t), len(l)) == (n, m), (id, len(t), len(l))
    t[0].save(f"{z}/{id}.webp", quality=86, method=6); l[0].save(f"{z}/{id}_n.webp", quality=74, method=6)
    aus[id] = dict(fps=fps, t=bogen(t, id + "_t", 58 if id == "spiele" else 78), n=bogen(l, id + "_nt", 62, .5, "RGB"))
f = [lade(id + "_n") for id in LEUTE]
for id, l in zip(LEUTE, f): # alle Figuren im selben Rahmen: 1,3 x 1,5 Einheiten
    r = Image.new("RGBA", (200 * 4, 231 * 2)); assert len(l) == WINKEN
    for i, b in enumerate(l): r.paste(b.resize((200, 231), Image.LANCZOS), (i % 4 * 200, i // 4 * 231))
    r.save(f"{z}/{id}_wer.webp", quality=84, method=6)
p = lade("puff_n")[0]; p.crop(p.getbbox()).resize((96, 72), Image.LANCZOS).filter(ImageFilter.GaussianBlur(3)).point(lambda v: min(255, int(v * 1.12))).save(f"{z}/puff.webp", quality=80)
open(f"{z}/leben.js", "w").write("// Erzeugt von build/leben_packen.py\nwindow.LEBENDATEN=" + json.dumps(aus, separators=(",", ":")) + ";\n")
for id in list(LEBEN) + ["puff"]: print(id, sum(os.path.getsize(p) for p in glob.glob(f"{z}/{id}*")) // 1024, "KB", aus.get(id))
