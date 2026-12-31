#!/usr/bin/env python3
"""Schriften nachbearbeiten, gemeinsam für Lehrbuch, Zeichen, Wortwolken und Pèng.

verschmelze(datei): macht aus überlappenden Strichen eine Form. Sonst zeichnet das iPhone an den Kreuzungen dunkle Nähte.
handschriften(ordner, quellen): schreibt hand.woff2 (LXGW WenKai GB) und notiz.woff2 (Long Cang) mit denselben
    chinesischen Zeichen wie ordner/shs-400.woff2. Fehlt eine Quelldatei in quellen, bleibt die vorhandene Datei.

Aufruf von Hand: python3 schriften.py APP/fonts QUELLEN     (braucht fonttools, brotli, skia-pathops)
Quellen: LXGWWenKaiGB-Regular.ttf (github.com/lxgw/LxgwWenkaiGB), LongCang-Regular.ttf (github.com/google/fonts, ofl/longcang)
"""
import glob, os, shutil, sys
from fontTools import subset
from fontTools.ttLib import TTFont, removeOverlaps

HAN = lambda c: 0x3400 <= c < 0xa000 or 0x3001 <= c <= 0x301b or 0xff01 <= c <= 0xff1f


def _speichere(f, ziel, name):
    if "CFF " in f: f["CFF "].cff.desubroutinize()
    removeOverlaps.removeOverlaps(f, ignoreErrors=True)
    for n in f["name"].names:   # geänderte Fassung, darf den geschützten Namen nicht tragen (OFL)
        if n.nameID in (1, 3, 4, 6, 16): n.string = "Lern-" + name
    f.flavor = "woff2"; f.save(ziel + ".neu"); os.replace(ziel + ".neu", ziel)


def verschmelze(datei):
    _speichere(TTFont(datei), datei, os.path.basename(datei)[:-6])


def handschriften(ordner, quellen):
    zeichen = sorted(c for c in TTFont(os.path.join(ordner, "shs-400.woff2")).getBestCmap() if HAN(c))
    for datei, ziel in (("LXGWWenKaiGB-Regular.ttf", "hand"), ("LongCang-Regular.ttf", "notiz")):
        quelle = os.path.join(quellen, datei)
        if not os.path.exists(quelle): print("Schrift übersprungen, fehlt:", datei); continue
        opt = subset.Options(); opt.layout_features = []; opt.hinting = False
        f = subset.load_font(quelle, opt); s = subset.Subsetter(opt); s.populate(unicodes=zeichen); s.subset(f)
        fehlt = "".join(chr(c) for c in zeichen if c >= 0x3400 and c not in f.getBestCmap())
        _speichere(f, os.path.join(ordner, ziel + ".woff2"), ziel)
        if fehlt: print(ziel, "ohne:", fehlt)
    shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), "web", "SCHRIFTEN_LIZENZ.txt"), os.path.join(ordner, "LIZENZ.txt"))


if __name__ == "__main__":
    ordner, quellen = sys.argv[1:]
    for d in sorted(glob.glob(os.path.join(ordner, "shs-*.woff2"))): verschmelze(d)
    handschriften(ordner, quellen)
