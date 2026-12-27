#!/usr/bin/env python3
"""Stammbaum-Symbole mit „ich“ für en.html umbeschriften: schreibt ../../b/en-s-*.webp mit „me“.

Aufruf: python3 englisch_ich.py SCHRIFT.otf 爷爷 奶奶 孙子:165,165,225,215 …     (Ausschnitt links,oben,rechts,unten, wenn „ich“ nicht ganz unten steht)
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "b")
for arg in sys.argv[2:]:
    wort, _, aus = arg.partition(":")
    name = "s-" + "-".join(f"{ord(c):04x}" for c in wort) + ".webp"
    bild = Image.open(os.path.join(B, name)).convert("RGBA")
    # Beschriftung = die gelben Punkte im Ausschnitt, ohne Angabe im untersten Streifen
    l, o, r, u = map(int, aus.split(",")) if aus else (0, int(bild.height * .9), bild.width, bild.height)
    unten = bild.crop((l, o, r, u))
    punkte = [(x, y) for y in range(unten.height) for x in range(unten.width) if (p := unten.getpixel((x, y)))[3] > 90 and p[2] < 130 and p[0] > 180 and p[1] > 150]
    if not punkte: sys.exit(f"{wort}: keine Beschriftung gefunden")
    x0, x1 = (f(p[0] for p in punkte) + l for f in (min, max))
    y0, y1 = (f(p[1] for p in punkte) + o for f in (min, max))
    bild.paste((0, 0, 0, 0), (x0 - 4, y0 - 3, x1 + 5, y1 + 4))
    schrift = ImageFont.truetype(sys.argv[1], round((y1 - y0) * 1.45))
    ImageDraw.Draw(bild).text(((x0 + x1) / 2, y1), "me", font=schrift, fill=(255, 214, 51, 255), anchor="ms")
    bild.save(os.path.join(B, "en-" + name), quality=90)
    print(wort, (x0, y0, x1, y1), bild.size)
