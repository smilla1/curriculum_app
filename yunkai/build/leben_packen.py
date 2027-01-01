"""Packt die Bilder aus insel.py ORDNER --leben: je Stück ein Grundbild, ein Bogen mit den beweglichen Teilen, das Licht der Nacht und der Bewohner.
python3 leben_packen.py QUELLE ZIEL  ->  ZIEL/*.webp und ZIEL/leben.js (Maße, Punkte)"""
import sys, os, glob, json, math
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
    lade(id + "_t").save(f"{z}/{id}.webp", quality=84, method=6); st = STUECKE.get(id, {}); l = [gluehen(lade(f"{id}_n{i:02d}"), .5 if id == "wohnung" else 1, id not in EBENEN) for i in range(NACHT.get(id, 1))]; l[0].save(f"{z}/{id}_n.webp", quality=70, method=6)
    n = [e for e in EBENEN[id] if e != "t"] if id in EBENEN else [e for e, _ in st.get("teile", []) if e not in ("weg", *st.get("netze", "").split())] + [e for e in EIGEN.get(id, []) if e not in st.get("netze", "").split()]; t = {e: lade(f"{id}_{e}") for e in n}
    if id == "wohnung":
        for i in range(3): p = lade(f"puff{i}_"); p = p.crop(p.getbbox()); t[f"puff{i}"] = p.resize((104, round(104 * p.height / p.width)), Image.LANCZOS)
    d = dict(p=json.load(open(f"{q}/{id}.json")), t=bogen(t, id + "_e", 88) if t else {}); S = [e for e in st.get("S", "").split() if e in d["t"]]
    if S:  # Nachtlicht der Teile, gleiche Anordnung wie im Bogen
        g = Image.open(f"{z}/{id}_e.webp"); r = Image.new("RGB", g.size)
        for e in S: m = d["t"][e]; k = gluehen(lade(f"{id}_l_{e}"), 1, True); k = Image.composite(k, Image.new("RGB", k.size), lade(f"{id}_l_{e}").getchannel("A")) if st.get("randlos") else k; r.paste(k.crop((m["x"], m["y"], m["x"] + m["b"], m["y"] + m["h"])), (m["u"], m["v"]))
        r.save(f"{z}/{id}_l.webp", quality=72, method=6); d["l"] = 1
    if len(l) > 1: raster(l, id + "_nt", 6, 96, 134, 72, "RGB")  # Lichtschein am Boden, weich, leben.js blendet zwischen den Bildern über
    return id, d


aus = dict(Pool(4).map(stueck, [*EBENEN, *STUECKE], 1))
for id in LEUTE: raster([lade(f"wer_{id}_{i:02d}") for i in range(WINKEN)], "wer_" + id, 6, 200, 231, 82)


def netze():
    """Alle 3D-Netze in eine Datei, 12 Byte je Punkt: Ort (3 × int16, 1/8192 Motivmaß), Kugelbild, Gewicht, Normale (3 × int8), Verdeckung; danach die Dreiecke (uint16).
    Kugelbilder: je Material Tag und Nacht nebeneinander. P bildet Motivmaß auf Bildpunkte des Stücks ab, dritte Zeile Tiefe."""
    punkte, ecken, bilder, np_, ne = [], [], [], 0, 0; si, co, k = math.sin(math.radians(40)), math.cos(math.radians(40)), 535 / 4.6
    for id, st in STUECKE.items():
        if "netze" not in st: continue
        N = json.load(open(f"{q}/{id}_netz.json")); A = np.array(N["A"]); x, y, h = A; P = np.array([x * k, -(y * si + h * co) * k, (y * co - h * si) * k]); P[0, 3] += 192; P[1, 3] += 267.5 + .42 * co * k; g = {}; ab = len(bilder) // 2
        for i in range(len(N["mats"])): bilder += [kugel(f"{id}_kt{i:02d}"), kugel(f"{id}_kn{i:02d}", True)]
        for n, m in N["netze"].items():
            v = np.zeros(len(m["p"]), dtype=[("p", "<i2", 3), ("m", "u1"), ("w", "u1"), ("n", "i1", 3), ("a", "u1")]); v["p"] = np.round(np.array(m["p"]) * 8192).clip(-32767, 32767); v["m"] = np.array(m["m"]) + ab; v["w"] = np.array(m["w"]) * 255; v["n"] = np.array(m["n"]) * 127; v["a"] = np.array(m["a"]) * 255
            punkte.append(v.tobytes()); ecken.append(np.array(m["i"], "<u2").tobytes()); g[n] = [ne, len(m["i"]), np_]; np_ += len(v); ne += len(m["i"])
        aus[id]["P"] = P.round(3).flatten().tolist(); aus[id]["g"] = g
    raster(bilder, "netze", 16, 64, 64, 90, "RGB"); open(f"{z}/netze.bin", "wb").write(b"".join(punkte + ecken)); return [np_ * 12, ne, len(bilder)]


def kugel(n, nacht=False):
    b = lade(n); a = np.asarray(b).astype(float)
    if nacht: a[..., :3] = 205 * (1 - np.exp(-a[..., :3] / 165))
    y, x = np.mgrid[:b.height, :b.width]; m = (b.width - 1) / 2; r = np.hypot(x - m, y - m); f = np.minimum(1, m * .95 / np.maximum(r, 1)); return Image.fromarray(a[(m + (y - m) * f).round().astype(int), (m + (x - m) * f).round().astype(int), :3].clip(0, 255).astype("uint8"))  # Rand nach außen verlängert


NETZE = netze()
dateien = sorted(os.path.basename(f)[:-5] for f in glob.glob(z + "/*.webp")) + ["netze.bin"]; open(f"{z}/leben.js", "w").write("// Erzeugt von build/leben_packen.py\nwindow.LEBENDATEN=" + json.dumps(aus, separators=(",", ":")) + ";\nwindow.NETZE=" + json.dumps(NETZE) + ";\nwindow.LEBENLISTE=" + json.dumps(dateien, separators=(",", ":")) + ";\n")
print(len(dateien), "Bilder", sum(os.path.getsize(f) for f in glob.glob(z + "/*.*")) // 1024, "KB")
