"""Abgenommene Symbole in die App übernehmen: python3 einbauen.py PNG-ORDNER WOLKE [WOLKE …]
Schreibt ../../b/s-<Codepunkte des Worts>.webp und trägt in ../src/bilder.txt „Wort=3d“ (nur Bild) bzw. „Wort~3d“ (mit deutschem Wort) ein."""
import sys, os, re, glob, importlib
hier = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, hier)
from PIL import Image
import teile, leute
for f in sorted(glob.glob(hier + "/w_*.py")): importlib.import_module(os.path.basename(f)[:-3])
png, wolken = sys.argv[1], sys.argv[2:]
themen, t = {}, None
for f in sorted(glob.glob(hier + "/../src/themen/*.txt")):
    for z in open(f, encoding="utf-8"):
        if re.match(r"# [a-z]", z): t = z[2:].split("|")[0].strip(); themen[t] = []
        elif z.startswith("=="): themen[t].append([])
        elif " = " in z and z[0] not in "#>": themen[t][-1].append(re.split(r"[ |\[]", z)[0])
alt = open(hier + "/../src/bilder.txt", encoding="utf-8").read()
for w in wolken:
    zeilen = []
    for g in themen[w]:
        for k in g:
            Image.open(f"{png}/{k}.png").save(hier + "/../../b/s-" + "-".join(f"{ord(c):04x}" for c in k) + ".webp", quality=82, method=4)
        zeilen.append(" ".join(k + ("~" if teile.WORT[k][3] else "=") + "3d" for k in g))
    alt, n = re.subn(rf"(\n# {w}\ng:[^\n]*\n)(?:[^#\n][^\n]*\n)*", lambda m: m[1] + "\n".join(zeilen) + "\n", alt)
    assert n == 1, w
open(hier + "/../src/bilder.txt", "w", encoding="utf-8").write(alt)
