"""Bausteine für Verkehr: Fahrzeuge fahren nach +x, Räder stehen auf z = 0."""
import random
from leute import *
R = "rot"
SCH, REIFEN, FELGE = "#33475f", "#2b2830", "#d5d9e4"
def reifen(x, y, z, r=.3, t=.2, felge=FELGE, ax="y"):
    zyl(x, y, z, r, t, REIFEN, ax, b=.07); zyl(x, y, z, r * .58, t + .03, felge, ax, b=.02); zyl(x, y, z, r * .16, t + .06, "dgrau", ax)
def hell(x, y, z, a=.06, b=.24, c=.16, f="leucht:#ffe9a0"): box(x, y, z, a, b, c, f, .03)
def auto(x=0, y=0, z=0, s=1, rz=0, f=R, art="pkw", glas_=SCH, raeder=True, licht="leucht:#ffe9a0", kennz=None):
    """art: pkw, suv, sport, bus (Kleinbus), cabrio, taxi, polizei, kranken"""
    B = 1.05
    with T(x, y, z, rz=rz, s=s):
        unten = {"suv": (.42, 1.0), "sport": (.26, .62)}.get(art, (.3, .78)); r = {"suv": .38, "sport": .3}.get(art, .3); u, o_ = unten
        if art == "bus":
            platte([(-1.25, .3), (1.2, .3), (1.3, .45), (1.25, .85), (1.0, 1.55), (.85, 1.62), (-1.2, 1.62), (-1.3, 1.5)], B, f, r=.09); [box(-.95 + .55 * i, k * (B / 2 + .003), 1.2, .46, .03, .42, glas_, .02) for i in range(3) for k in (-1, 1)]; [platte([(.7, .99), (1.08, .99), (.9, 1.41), (.7, 1.41)], .03, glas_, 0, k * (B / 2 + .003), 0, r=.005) for k in (-1, 1)]; platte([(-.42, -.24), (.42, -.24), (.38, .24), (-.38, .24)], .03, glas_, 1.145, 0, 1.2, rz=90, rx=70, r=.01)
        else:
            if art == "sport": p = [(-1.4, u), (1.35, u), (1.42, .4), (1.2, .52), (.45, o_), (-1.25, .72), (-1.42, .6)]; k_ = [(-1.05, .6), (.62, .58), (.12, .98), (-.45, 1.0)]
            elif art == "suv": p = [(-1.35, u), (1.32, u), (1.38, .55), (1.34, .92), (.65, o_), (-1.36, o_), (-1.4, .6)]; k_ = [(-1.32, .95), (.68, .95), (.38, 1.55), (-1.25, 1.55)]
            else: p = [(-1.4, u), (1.35, u), (1.42, .42), (1.36, .66), (.7, o_), (-1.3, o_), (-1.44, .6)]; k_ = [(-1.08, .74), (.75, .74), (.3, 1.24), (-.72, 1.24)]
            platte(p, B, f, r=.09)
            if art != "cabrio":
                platte(k_, B - .14, glas_, r=.04); a, b, c, d = k_; q = lambda P, Q, t: (P[0] + (Q[0] - P[0]) * t, P[1] + (Q[1] - P[1]) * t)
                platte([q(d, a, .16), q(c, b, .16), (c[0] - .02, c[1] + .06), (d[0] + .02, d[1] + .06)], B - .1, f, r=.04)
                for P, Q in ((a, d), (b, c)): [stab((P[0], k * (B / 2 - .09), P[1]), (Q[0], k * (B / 2 - .09), Q[1]), .045, f) for k in (-1, 1)]
                [stab((-.18, k * (B / 2 - .08), a[1]), (-.18, k * (B / 2 - .08), c[1]), .045, f) for k in (-1, 1)]
            else:
                platte([(.45, .74), (.52, .74), (.22, 1.18), (.16, 1.18)], B - .1, "#a9dcfa", r=.02); [(box(x_, k * .24, .8, .16, .34, .5, "creme", .07, ry=-10)) for x_ in (-.25, -.85) for k in (-1, 1)]; box(-.35, 0, .765, 1.45, .86, .04, "dbraun", .02); ring(.18, -.24, .98, .13, .025, "schwarz", "x", ry=0)
            [box(-.12, k * (B / 2 + .005), o_ - .1, .16, .03, .04, "stahl", .01) for k in (-1, 1)]
        if raeder: [reifen(x_, k * (B / 2 - .04), r, r) for x_ in (-.85, .85) for k in (-1, 1)]
        zf = {"suv": .74, "sport": .46, "bus": .62}.get(art, .58); xf = {"bus": 1.28, "sport": 1.36}.get(art, 1.39); [hell(xf, k * .36, zf, .1, .24, .15, licht) for k in (-1, 1)]; box(xf - .01, 0, zf - .16, .08, .55, .1, "dgrau", .02); [box(-1.41 if art != "bus" else -1.29, k * .38, zf + .02, .06, .2, .14, "#a8121c", .03) for k in (-1, 1)]
        kennz and box(xf + .02, 0, zf - .2, .05, .42, .13, "weiss", .01)
        if art == "taxi": box(-.2, 0, 1.4, .3, .5, .18, "gelb", .04); [text("TAXI", .16, "schwarz", -.2, -.26, 1.4, d=.01), text("TAXI", .16, "schwarz", -.04, 0, 1.4, rz=90, d=.01)]; [box(-1.1 + .2 * i, -(B / 2 + .01), .52 + .1 * (i % 2), .1, .02, .1, "schwarz", .002) for i in range(12) if abs(abs(-1.1 + .2 * i) - .85) > .3]
def blaulicht(x, y, z, b=.7): box(x, y, z, .2, b, .06, "dgrau", .02); [zyl(x, y + k * b * .3, z + .1, .09, .16, "leucht:#2a6bff") for k in (-1, 1)]
def bus(x=0, y=0, z=0, s=1, rz=0, f=R, zahl="8", n=5, l=3.4):
    with T(x, y, z, rz=rz, s=s):
        box(0, 0, 1.05, l, 1.1, 1.6, f, .12); box(0, 0, 1.38, l - .25, 1.115, .55, SCH, .03); [box(-l / 2 + .3 + (l - .6) / (n - 1) * i, 0, 1.38, .07, 1.13, .56, f, .01) for i in range(n)]; box(l / 2, 0, 1.3, .03, .92, .75, SCH, .03); box(l / 2 + .01, 0, 1.76, .04, .6, .15, "schwarz", .02); text(zahl, .17, "leucht:gelb", l / 2 + .035, 0, 1.76, rz=90, d=.01); [hell(l / 2, k * .38, .5) for k in (-1, 1)]; [reifen(x_, k * .5, .3, .3) for x_ in (-l / 3.1, l / 3.1) for k in (-1, 1)]; box(l / 2 - .32, -.56, .95, .42, .03, 1.1, "#a9dcfa", .02); box(0, 0, .72, l + .01, 1.12, .08, "weiss", .01)
def lkw(x=0, y=0, z=0, s=1, rz=0, f=R, kasten="weiss", l=1.9):
    with T(x, y, z, rz=rz, s=s):
        platte([(.65, .35), (1.55, .35), (1.6, .5), (1.58, .95), (1.42, 1.5), (.65, 1.5)], 1.1, f, r=.08); [platte([(.85, .95), (1.47, .95), (1.34, 1.38), (.85, 1.38)], .03, SCH, 0, k * .56, 0, r=.005) for k in (-1, 1)]; platte([(-.44, -.24), (.44, -.24), (.4, .24), (-.4, .24)], .04, SCH, 1.52, 0, 1.18, rz=90, rx=74, r=.01); box(-.55, 0, .38, 2.4, .8, .14, "dgrau", .03)
        kasten and box(.52 - l / 2, 0, 1.15, l, 1.15, 1.42, kasten, .05); [hell(1.6, k * .38, .58) for k in (-1, 1)]; [reifen(x_, k * .46, .3, .3) for x_ in (-1.0, -.35, 1.1) for k in (-1, 1)]
def strasse(b=3, t=1.5, f="#5d5a68", strich_=True, z=0): box(0, 0, z - .05, b, t, .1, f, .02); strich_ and [box(-b / 2 + .35 + .6 * i, 0, z + .005, .34, .09, .02, "weiss", .004) for i in range(int((b - .2) / .6))]
def schild(zeichnen, form="rund", f="weiss", rand=R, z=1.75, r=.62, pfosten=True):
    """Verkehrsschild am Pfosten; zeichnen() malt aufs Schild (Mitte 0,-.12,z)."""
    pfosten and stab((0, .06, 0), (0, .06, z), .05, "stahl")
    if form == "rund": zyl(0, 0, z, r, .1, rand, "y"); f != rand and zyl(0, -.03, z, r * .8, .1, f, "y")
    if form == "dreieck": platte([(-r * 1.1, -r * .75), (r * 1.1, -r * .75), (0, r * 1.15)], .1, rand, 0, 0, z, r=.04); platte([(-r * .74, -r * .54), (r * .74, -r * .54), (0, r * .72)], .06, f, 0, -.05, z, r=.01)
    if form == "eckig": box(0, 0, z, r * 2, .1, r * 1.5 if r > .8 else r * 1.8, f, .06)
    if form == "acht": platte([(r * 1.08 * math.cos(math.radians(22.5 + 45 * i)), r * 1.08 * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)], .1, "weiss", 0, 0, z); platte([(r * .97 * math.cos(math.radians(22.5 + 45 * i)), r * .97 * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)], .08, f, 0, -.03, z)
    zeichnen()
def flugzeug(x=0, y=0, z=0, s=1, rx=0, ry=0, rz=0, f="weiss", f2=R, fluegel=None):
    with T(x, y, z, rx, ry, rz, s):
        fl = fluegel or f; rot(rund([(0, 1.6), (.16, 1.5), (.3, 1.15), (.33, .6), (.33, -.8), (.2, -1.4), (.07, -1.75), (0, -1.78)]), f, ry=90)
        [platte([(.45, 0), (-.1, 0), (-.75, k * 1.75), (-.45, k * 1.75)], .08, fl, 0, 0, -.1, rx=0, r=.03) for k in (-1, 1)]; [platte([(-1.3, 0), (-1.6, 0), (-1.85, k * .62), (-1.62, k * .62)], .06, f2, 0, 0, .08, rx=0, r=.02) for k in (-1, 1)]; platte([(-1.15, .15), (-1.65, .15), (-1.95, .92), (-1.65, .92)], .08, f2, r=.03)
        [zyl(.05, k * .72, -.27, .13, .42, f2 if not fluegel else f, "x") for k in (-1, 1)]; [box(-.95 + .22 * i, k * .322, .08, .1, .03, .11, SCH, .02) for i in range(9) for k in (-1, 1)]; platte([(1.12, .12), (1.42, .1), (1.18, .27)], .45, SCH, r=.03)
def schiffsrumpf(l=2.4, h=.7, b=.9, f=R, deck_="holz", z=0):
    """Rumpf mit Bug nach +x."""
    fn = lambda k: lambda u, v: (-l / 2 + l * u + (.25 * v * (1 if u > .9 else u ** 3)), k * b / 2 * (1 - max(0, (u - .45) / .55) ** 2.2) * (.72 + .28 * v), z + h * v + .16 * max(0, u - .5) * v)
    [haut(fn(k), f, 30, 8, .04) for k in (-1, 1)]; platte([(-l / 2 + l * u + (.25 * (1 if u > .9 else u ** 3)) * .8, b / 2 * (1 - max(0, (u - .45) / .55) ** 2.2) * .97) for u in [i / 16 for i in range(17)]] + [(-l / 2 + l * u + .25 * u ** 3 * .8, -b / 2 * (1 - max(0, (u - .45) / .55) ** 2.2) * .97) for u in [i / 16 for i in range(15, -1, -1)]], .06, deck_, 0, 0, z + h * .8, rx=0, r=.01); box(-l / 2, 0, z + h / 2 + .02, .05, b * .9, h * .96, f, .02)
def wellen(b=3, z=0, y=-.6, f="wasser", n=5): [rohr([(-b / 2 + b / (4 * n) * i, y_, z + (.09 if i % 4 == 1 else -.09 if i % 4 == 3 else 0)) for i in range(4 * n + 1)], .075, f, weich=True) for y_ in (y,)]
def meer(b=3, t=1.6, z=0): box(0, 0, z - .08, b, t, .16, "wasser", .06); [rohr([(x + .12 * i, y, z + .02 + (.03 if i % 2 else 0)) for i in range(4)], .02, "weiss", weich=True) for x, y in ((-b * .4, -t * .35), (b * .18, -t * .38), (-b * .1, -t * .42))]
def ticket(x=0, y=0, z=0, s=1, f=R, rx=0, ry=0, rz=0, wort=None, d=.06):
    with T(x, y, z, rx, ry, rz, s):
        p = []; [p.extend(q) for q in ([(-1.0, .5), (1.0, .5)], [(1.0 - .14 * math.sin(math.radians(a)), .14 * math.cos(math.radians(a))) for a in range(0, 181, 30)], [(1.0, -.5), (-1.0, -.5)], [(-1.0 + .14 * math.sin(math.radians(a)), -.14 * math.cos(math.radians(a))) for a in range(0, 181, 30)])]
        platte(p, d, f, r=.02); [box(.5, -d / 2, .38 - .152 * i, .03, .02, .08, "weiss", .003) for i in range(6)]; wort and text(wort, .34, "weiss", -.25, -d / 2 - .01, 0, d=.02)
def uhr(x, y, z, r=.4, h=10, m=2, f=R): zyl(x, y, z, r, r * .25, f, "y"); zyl(x, y - r * .08, z, r * .84, r * .2, "weiss", "y"); [stab((x, y - r * .22, z), (x + r * l * math.sin(a), y - r * .22, z + r * l * math.cos(a)), r * .07, "schwarz") for l, a in ((.45, 2 * math.pi * h / 12), (.68, 2 * math.pi * m / 12))]
def koffer(x=0, y=0, z=0, s=1, f=R, rz=0):
    with T(x, y, z, rz=rz, s=s): box(0, 0, .72, .95, .42, 1.2, f, .12); [box(-.3 + .2 * i, -.2, .72, .06, .06, 1.0, f, .02) for i in range(4)]; rohr([(-.22, .1, 1.3), (-.22, .1, 1.75), (.22, .1, 1.75), (.22, .1, 1.3)], .035, "stahl"); [kugel(a, b, .07, .08, "schwarz") for a in (-.35, .35) for b in (-.12, .12)]
def haeuschen(x, y, z, s=1, f="grau"):
    with T(x, y, z, s=s): box(0, 0, .4, .8, .7, .8, f, .03); platte([(-.55, 0), (.55, 0), (0, .5)], .8, f, 0, 0, .8, r=.03); box(0, -.36, .25, .22, .03, .5, "dgrau", .01)
def pin(x, y, z, s=1, f=R): rot(rund([(0, -.75), (.08, -.6), (.36, .0), (.38, .18), (.27, .4), (0, .5)]), f, x, y, z) if s == 1 else pin_(x, y, z, s, f)
def pin_(x, y, z, s, f):
    with T(x, y, z, s=s): pin(0, 0, 0, 1, f); zyl(0, -.3, .13, .14, .2, "weiss", "y")
