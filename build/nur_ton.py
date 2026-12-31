#!/usr/bin/env python3
"""Ton einer fertigen App neu aufnehmen (Azure), ohne die Seiten neu zu bauen.

    python3 nur_ton.py wolken|zeichen CACHE-ORDNER

Sammelt alle Clips wie der jeweilige Build, nimmt fehlende in den Cache auf, setzt a/*.mp3 neu zusammen, tauscht nur die
Zeitangaben (window.AUDIO) in den Seiten und ruft offline.py auf. Vorher prüfen, dass Texte und Seiten zusammenpassen.
"""
import asyncio, json, os, re, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__)); APP, CACHE = sys.argv[1:3]
ZIEL = os.path.abspath(os.path.join(HERE, "..", APP))
sys.path[:0] = [os.path.join(HERE, "..", "wolken", "build"), os.path.join(HERE, "..", "zeichen", "build")]
import build_zeichen as Z
from offline import offline
AUDIO = re.compile(r"window\.AUDIO = (\{.*?\});")

if APP == "wolken":
    import build_wolken as W
    b = W.lade(); bild = W.bilder(b)
    W.seite(b, bild); W.seite_en(b, bild); W.seite_us(b, bild)
    seiten = ["index.html", "en.html", "english.html"]
else:
    t = Z.lade(); Z.lesungen(t); Z.seite(t); seiten = ["index.html"]
html = {s: open(os.path.join(ZIEL, s), encoding="utf-8").read() for s in seiten}
alt = {s: json.loads(AUDIO.search(h)[1]) for s, h in html.items()}
for s, o in alt.items():
    falsch = [z for z in o if len(o[z]) != len(Z.CLIPS.pro.get(z, []))]
    if falsch: sys.exit(f"{s}: Clips passen nicht zur Seite: {falsch}")

os.makedirs(CACHE, exist_ok=True); Z.CACHE, Z.DIST = CACHE, ZIEL
alle = sorted({x for l in Z.CLIPS.pro.values() for x in l})
asyncio.run(Z.tts_alle(alle))
pfade = sorted({Z.cache_pfad(x) for x in alle})
with ThreadPoolExecutor() as pool: roh = dict(zip(pfade, pool.map(Z.pcm, pfade)))
Z.pcm = roh.__getitem__
# Sprites parallel bauen: je Datei ein eigener Aufruf
gesamt = Z.CLIPS.pro
def teil(z):
    import subprocess, numpy as np
    stille, stuecke, pos, o = np.zeros(int(Z.SR * Z.PAUSE), dtype=np.int16), [], 0, []
    for t in gesamt[z]:
        x = roh[Z.cache_pfad(t)]; o.append([round(pos / Z.SR, 3), round(len(x) / Z.SR, 3)]); stuecke += [x, stille]; pos += len(x) + len(stille)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "s16le", "-ar", str(Z.SR), "-ac", "1", "-i", "-", "-c:a", "libmp3lame", "-b:a", "48k",
                    os.path.join(ZIEL, "a", z + ".mp3")], input=np.concatenate(stuecke).tobytes(), check=True)
    return z, o
with ThreadPoolExecutor() as pool: offs = dict(pool.map(teil, gesamt))
for s, h in html.items():
    neu = json.dumps({z: offs[z] for z in alt[s]}, separators=(",", ":"))
    open(os.path.join(ZIEL, s), "w", encoding="utf-8").write(AUDIO.sub(lambda m: f"window.AUDIO = {neu};", h, count=1))
offline(ZIEL)
print(len(alle), "Clips,", len(offs), "Dateien")
