"""Eigene Motive für die Insel, die es in den Symbolen der Wortwolken nicht gibt. In insel.py mit *name angesprochen."""
import math, random
from w_m8accessoires import *
from sport import figur
from essen import weichform
from modell import kurve
from w_g4krank import schlafkopf
from w_k3medien import filmkamera, mik


def infusion(x, y, z=0, h=2.45, seite=-1):
    """Ständer mit Beutel, der Beutel hängt auf der Seite -1 (links) oder 1. Liefert das untere Ende des Beutels."""
    F_ = "metall"; stab((x, y, z + .1), (x, y, z + h), .045, F_); stab((x - .3, y, z + h), (x + .3, y, z + h), .04, F_)
    for a in range(5): w = math.radians(72 * a + 20); q = (x + .32 * math.cos(w), y + .32 * math.sin(w)); stab((x, y, z + .14), (*q, z + .09), .04, F_); kugel(*q, z + .05, .06, "dgrau")
    b = x + .24 * seite; box(b, y - .03, z + h - .42, .42, .16, .66, "#d9f0ff", .08); box(b, y - .06, z + h - .52, .35, .15, .4, "#4aa8f0", .06); stab((b, y - .03, z + h - .74), (b, y - .03, z + h - .9), .045, "#d9f0ff")
    return b, y - .03, z + h - .9


def krankenbett():
    """Schlafender im Bett mit hellblauer Decke, daneben der Infusionsständer."""
    bett(0, 0, -.6, 25, 1.0, decke="#7fb0ff"); schlafkopf()
    with T(0, 0, -.6, rz=25): b = infusion(-1.12, .5, 0, 2.3, 1); rohr([b, (b[0], b[1] - .08, 1.05), (b[0] + .02, b[1] - .3, .8), (-.74, -.02, .82), (-.56, -.1, .74)], .025, "#4aa8f0", weich=True)


def welle():
    """Welle wie im Symbol 冲浪, der Wellenreiter fährt auf ihr."""
    p = [(-1.5, -.7), (1.5, -.7), (1.5, -.3), (1.1, -.1), (.85, .3), (.95, .75), (1.25, .95), (1.45, .75), (1.6, .9), (1.45, 1.35), (1.0, 1.5), (.45, 1.3), (-.15, .7), (-.7, .1), (-1.5, -.3)]
    platte(weichform(p, 5), 1.0, "#2f8fe0", 0, .3, 0, r=.06); [kugel(a, -.12 + .1 * k, b, r, "#e8f2fb") for a, b, r in ((1.55, .85, .14), (1.62, 1.08, .15), (1.42, 1.34, .17), (1.15, 1.5, .16), (.82, 1.5, .14)) for k in (0, 3, 6)]; box(0, -.45, -.6, 3.0, .9, .22, "#2f8fe0", .06)
    with T(*SURF[:3], ry=SURF[3]):
        platte([(1.05 * math.cos(t), .27 * math.sin(t)) for t in [2 * math.pi * i / 30 for i in range(30)]], .09, "rot", rx=0, r=.03)
        with T(0, 0, .05, ry=-SURF[3] * .55): figur(0, 0, 0, .85, K=(.1, 1.4), S=(.05, .92), H=(-.1, .5), A=(((.42, 1.0), (.72, 1.05)), ((-.35, 1.0), (-.62, 1.2))), B=(((.3, .5), (.36, .24)), ((-.38, .3), (-.34, -.1))), hemd="schwarz", hose="schwarz", barfuss=True, kurz=True, blick=55, mund="froh")
SURF = (-.38, .2, .58, -43)


def sonnenhut():
    with T(0, 0, 0, rx=12, ry=-5): rot(rund([(0, .52), (.36, .5), (.47, .38), (.5, .02), (.98, -.06), (1.02, -.1), (.98, -.13), (0, -.1)]), "#ffd98a"); zyl(0, 0, .1, .515, .17, "rot")


def koerper():
    """Körper: Figur in Unterhose."""
    mensch(0, 0, 0, hemd="haut", hose="haut", schuh="haut", li=(-.5, -.05, 1.28), re=(.5, -.05, 1.28), **MANN)
    rot(rund([(0, .43), (.2, .44), (.3, .54), (.335, .66), (.33, .75), (.3, .76), (0, .76)]), "blau"); [stab((k * .15, 0, .45), (k * .15, 0, .56), .155, "blau") for k in (-1, 1)]; rot([(.325, .715), (.345, .72), (.345, .765), (.32, .77)], "weiss"); kugel(0, -.305, .87, .022, "#d99a1f")


def korbstaender():
    """Basketballkorb, die Stange steht frei hinter Brett und Netz."""
    box(0, .62, .6, 1.7, .08, 1.15, "weiss", .03); [stab(p, q, .025, "rot") for p, q in (((-.3, .56, .25), (.3, .56, .25)), ((-.3, .56, .7), (.3, .56, .7)), ((-.3, .56, .25), (-.3, .56, .7)), ((.3, .56, .25), (.3, .56, .7)))]; ring(0, 0, .15, .44, .04, "rot"); box(0, .52, .15, .22, .12, .1, "rot", .02)
    n = 10; r = lambda t: .44 - .2 * t ** .8 + .03 * t * t; g = lambda i, t: (r(t) * math.cos(6.2832 * i / n), r(t) * math.sin(6.2832 * i / n), .13 - .72 * t)
    for i in range(n):
        for k in (-1, 1): rohr([g(i + k * .5 * t * 5, t) for t in [j / 15 for j in range(16)]], .02, "weiss", weich=True)
    stab((0, 1.2, -1.7), (0, 1.2, .5), .09, "dgrau"); stab((0, 1.2, .5), (0, .78, .6), .08, "dgrau"); box(0, .7, .6, .4, .08, .4, "dgrau", .02); zyl(0, 1.2, -1.75, .42, .14, "dgrau")


def reporter():
    """Reporterin mit Mikrofon vor der Fernsehkamera."""
    mensch(-.8, 0, 0, rz=40, s=1.1, hemd="rot", li=(-.08, -.42, 1.2), mund="o", **FRAU); mik((-.56, -.42, 1.3), (-.42, -.42, 1.6), k="schwarz"); filmkamera(.95, -.1, 1.5, .95)


def briefkasten():
    """Briefkasten wie im Symbol 信箱, der Brief steckt sauber im Schlitz."""
    box(0, 0, 0, 1.4, .6, 1.5, "blau", .12); box(0, -.31, .42, 1.05, .05, .2, "schwarz", .03); box(0, -.31, -.25, 1.05, .06, .75, "#5aa6ff"); zyl(.35, -.36, -.25, .07, .05, "gold", "y")
    with T(0, -.3, .42, rx=62): box(0, 0, .27, .85, .035, .54, "weiss", .015); platte([(-.4, .0), (0, -.26), (.4, 0)], .02, "hgrau", 0, .022, .5, r=.008); kugel(0, .035, .25, .065, "rot", (1, .4, 1))


def etagenbett():
    """Etagenbett, oben liegt der Teddy unter der Decke, die Arme darauf."""
    from teile import WORT
    from w_4zimmer import baer
    WORT["双层床"][0](); X, S_ = .22, .54
    with T(X, 0, 2.0, ry=-90):
        with T(rz=90): baer(0, 0, 0, S_)
    def decke(u, v):
        x, y = -.22 + 1.2 * u, (v - .5) * 1.0; b = math.cos(math.pi / 2 * min(1, abs(y) / .46)) ** .5; return (x, y, 1.885 + .43 * b * (1 - max(0, u - .4) / .6) ** .8)
    tuch(decke, "blau", 40, 40, .05); tuch(lambda u, v: (lambda p: (p[0], p[1], p[2] + .03))(decke(u * .13, v)), "weiss", 10, 40, .05)
    for k in (-1, 1): stab((-.3, k * .2, 2.14), (-.06, k * .33, 2.3), .085, "braun", .08); kugel(-.03, k * .34, 2.31, .1, "braun")
