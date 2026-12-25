"""Bausteine für Essen und Trinken: Tiere als grauer Hinweis, Fische, Geschirr, Gläser, Füllungen."""
import random
from leute import *
R = "rot"
ROH, FETT, BRATEN, KRUSTE, BLATT = "#e8434e", "#ffe3dc", "#b5652b", "#8a4519", "#46b84a"
def oval(a, b, n=30, x=0, z=0, w=0): return [(x + a * math.cos(t) * math.cos(w) - b * math.sin(t) * math.sin(w), z + a * math.cos(t) * math.sin(w) + b * math.sin(t) * math.cos(w)) for t in [2 * math.pi * i / n for i in range(n)]]
def weichform(p, n=6):
    """Geschlossenen Umriss runden (Catmull-Rom)."""
    e = []; m = len(p)
    for i in range(m):
        a, b, c, d = p[i - 1], p[i], p[(i + 1) % m], p[(i + 2) % m]
        for j in range(n): t = j / n; e.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)))
    return e
def scheibe(p, d, f, x=0, y=0, z=0, rx=0, ry=0, rz=0, r=.08): platte(p, d, f, x, y, z, rx, ry, rz, r)
def schale(x=0, y=0, z=0, s=1, f="blau", innen="weiss"):
    with T(x, y, z, s=s): rot(rund([(0, 0), (.4, 0), (.42, .1), (.75, .35), (.95, .72), (1.0, .76), (.95, .8)], 5) + rund([(.9, .74), (.7, .38), (.4, .16), (0, .12)], 5), f); ring(0, 0, .77, .96, .04, innen)
def platter(x=0, y=0, z=0, s=1, f="weiss", rand="#9db7e8"): 
    with T(x, y, z, s=s): rot([(0, 0), (.6, 0), (1.0, .12), (1.04, .15), (1.0, .17), (.62, .07), (0, .07)], f); ring(0, 0, .155, .97, .025, rand)
def glas(x=0, y=0, z=0, s=1, f="orange", h=1.5, voll=.75, r1=.38, r2=.5, eis=0):
    """Glas mit gut sichtbarer Füllung (Glas als dünner Rand, damit nichts rauscht)."""
    with T(x, y, z, s=s):
        k = r1 + (r2 - r1) * voll; rot([(0, .06), (r1 - .02, .06), (k, h * voll), (0, h * voll)], f); rot([(0, 0), (r1, 0), (r1 + .02, .05), (0, .05)], "#cfe6f5"); ring(0, 0, h, r2, .025, "#e6f3fb"); rot([(k + .01, h * voll), (r2, h)], "glas")
        for i in range(eis): box((-.18, .16, .02)[i % 3], (-.1, .1, .2)[i % 3], h * voll + .02, .25, .25, .25, "#dff4ff", .05, 20 * i, 25, 30 * i)
def tasse(x=0, y=0, z=0, s=1, f="weiss", drin="#5a2f16", unter=True):
    with T(x, y, z, s=s):
        if unter: rot([(0, 0), (.5, 0), (.85, .1), (.88, .13), (.5, .06), (0, .06)], f)
        rot(rund([(0, .06), (.3, .06), (.48, .3), (.55, .75), (.55, .8), (.51, .8), (.49, .7)], 5) + [(0, .7)], f); zyl(0, 0, .7, .49, .03, drin); ring(.6, 0, .45, .2, .055, f, "y", -110, 110)
def dampfen(x, y, z, n=3, h=.55): [dampf(x + .28 * (i - (n - 1) / 2), y, z, h, "weiss", .035, .05) for i in range(n)]
def fisch(x=0, y=0, z=0, s=1, f="blau", bauch=None, flosse=None, rz=0, punkte=None, streifen=None, form=1.0):
    fl = flosse or f
    with T(x, y, z, rz=rz, s=s):
        haut(lambda u, v: (lambda t, a: (-1.05 + 2.0 * t, .24 * math.sin(math.pi * t ** .8) ** .8 * math.cos(a), (.46 * form) * math.sin(math.pi * t ** .75) ** .85 * math.sin(a)))(.001 + .998 * v, u * 2 * math.pi), f, 40, 40, .01)
        platte(weichform([(.8, .0), (1.15, .25), (1.42, .48), (1.3, 0), (1.42, -.48), (1.15, -.25)]), .1, fl, r=.03); platte(weichform([(-.35, .35 * form), (-.1, .72 * form), (.35, .55 * form), (.45, .25 * form)]), .08, fl, r=.03); platte(weichform([(-.1, -.38 * form), (.05, -.66 * form), (.35, -.5 * form), (.3, -.28 * form)]), .08, fl, r=.03)
        if bauch: haut(lambda u, v: (lambda t, a: (-1.05 + 2.0 * t, .255 * math.sin(math.pi * t ** .8) ** .8 * math.cos(a), (.475 * form) * math.sin(math.pi * t ** .75) ** .85 * math.sin(a)))(.03 + .9 * v, math.pi + u * math.pi), bauch, 24, 40, .01)
        kugel(-.72, -.17, .1, .085, "weiss"); kugel(-.74, -.24, .1, .045, "schwarz"); rohr([(-.98, -.08, -.08), (-.88, -.15, -.12), (-.8, -.18, -.1)], .018, "dgrau", weich=True); platte(weichform([(-.3, 0), (.05, .14), (.12, -.1)]), .05, fl, 0, -.28, -.02, r=.02)
        for a, b in punkte or (): kugel(a, -.19 * (1 - abs(b) * .9), b, .045, R if form < 1 else "dgrau", (1, .6, 1))
        for a in streifen or (): rohr([(a, -.2, .33 * form), (a + .06, -.25, .1), (a, -.23, -.02)], .03, "dblau", weich=True)
def zitrone(x, y, z, r, f="gelb", ax="y"): zyl(x, y, z, r, .1, f, ax); zyl(x, y - (.03 if ax == "y" else 0), z + (.03 if ax == "z" else 0), r * .88, .08, "#fff3c0", ax); [stab((x + r * .16 * math.cos(a), y - .08, z + r * .16 * math.sin(a)), (x + r * .62 * math.cos(a), y - .08, z + r * .62 * math.sin(a)), r * .13, f, r * .2) for a in [math.pi / 4 * i for i in range(8)]] if ax == "y" else [stab((x + r * .16 * math.cos(a), y + r * .16 * math.sin(a), z + .07), (x + r * .62 * math.cos(a), y + r * .62 * math.sin(a), z + .07), r * .1, f, r * .17) for a in [math.pi / 4 * i for i in range(8)]]
def haufen(f, x=0, y=0, z=0, b=.7, h=.45, n=60, r=.09, s=(1, 1, 1), seed=2, streu=None):
    """Kuppel aus Körnern/Stücken."""
    q = random.Random(seed); streu = streu or [f]; kugel(x, y, z, 1, f, (b * .92, b * .92, h * .9))
    for i in range(n):
        a = i * 2.39996; k = math.sqrt((i + .5) / n); c = math.sqrt(max(0, 1 - k * k)); kugel(x + b * k * math.cos(a), y + b * k * math.sin(a), z + h * c, r * q.uniform(.85, 1.15), q.choice(streu), s, q.uniform(0, 360), q.uniform(0, 60), q.uniform(0, 360))
def nudeln(f, x=0, y=0, z=0, b=.75, h=.35, n=16, r=.05, seed=4):
    q = random.Random(seed); kugel(x, y, z, 1, f, (b * .9, b * .9, h * .75))
    for i in range(n):
        a = q.uniform(0, 6.28); w = q.uniform(.5, 1); m = q.uniform(-.25, .25); pt = []
        for j in range(8): t = a + j * w * .8; k = .25 + .75 * abs(math.sin(j * 1.3 + i)); pt.append((x + b * k * math.cos(t) * .95, y + b * k * math.sin(t) * .95, z + h * math.sqrt(max(0, 1 - (k * .95) ** 2)) + .03 * m))
        rohr(pt, r, f, weich=True)
def tierkopf(art, x=0, y=0, z=0, s=1):
    """Kleiner Tierkopf: sagt, von welchem Tier das Fleisch ist."""
    with T(x, y, z, s=s):
        aug = lambda a=.3, b=.15, c=-.86: [kugel(k * a, c, b, .1, "schwarz") for k in (-1, 1)]
        if art == "rind": kugel(0, 0, 0, .9, "#a5673f", (.85, .85, 1)); kugel(0, -.5, -.45, .6, "#f6cdb4", (1, .7, .75)); [kugel(k * .2, -.92, -.4, .08, "dbraun") for k in (-1, 1)]; [rohr([(k * .45, 0, .75), (k * .85, 0, .95), (k * .9, 0, 1.35)], .12, "creme", weich=True, spitz=True) for k in (-1, 1)]; [kugel(k * .95, .05, .4, .3, "#a5673f", (1.2, .4, .7), ry=k * 20) for k in (-1, 1)]; aug(.34, .2, -.76)
        if art == "schaf": [kugel(.72 * math.cos(a), .1, .15 + .72 * math.sin(a), .42, "weiss") for a in [math.pi * 2 * i / 9 for i in range(9)]]; kugel(0, -.1, .1, .8, "weiss"); kugel(0, -.4, -.15, .62, "#f0b8a0", (.85, .8, 1.1)); [kugel(k * .75, -.3, .0, .28, "#f0b8a0", (1.2, .4, .6), ry=k * 25) for k in (-1, 1)]; [kugel(k * .22, -.92, .0, .09, "schwarz") for k in (-1, 1)]; kugel(0, -.9, -.35, .1, "dbraun", (1.3, .6, .8)); [kugel(k * .22, -.35, .72, .26, "weiss") for k in (-1, 0, 1)]
        if art == "schwein": kugel(0, 0, 0, .95, "#ff9fb8", (1, .85, .95)); zyl(0, -.88, -.12, .34, .24, "#ff7f9f", "y"); [kugel(k * .13, -1.0, -.12, .07, "#b0405e") for k in (-1, 1)]; [platte([(-.25, 0), (.25, 0), (k * .3, .55)], .14, "#ff7f9f", k * .55, -.1, .7, ry=k * 15) for k in (-1, 1)]; aug(.4, .25, -.73)
        if art == "huhn": kugel(0, 0, 0, .8, "weiss", (.95, .9, 1.1)); [kugel(k * .22, -.05, .95 - abs(k) * .1, .22, R, (.8, .6, 1.1)) for k in (-1, 0, 1)]; platte([(-.2, .1), (.2, .1), (0, -.22)], .4, "orange", 0, -.85, -.05); kugel(0, -.72, -.42, .16, R, (.8, .7, 1.4)); aug(.3, .22, -.7)
        if art == "ente": kugel(0, 0, 0, .8, "#ffd84a", (.95, .95, 1)); kugel(0, -.8, -.15, .4, "orange", (1.1, .9, .35)); aug(.32, .2, -.7)
def blattwerk(x, y, z, s=1, f=BLATT, n=5): [kugel(x + s * .22 * math.cos(a), y + s * .22 * math.sin(a), z, s * .2, f, (1.4, .7, .35), rz=math.degrees(a), ry=-30) for a in [2 * math.pi * i / n for i in range(n)]]
def stiel(x, y, z, h=.3, f="#6d8b2e", bx=.08, r=.05): rohr([(x, y, z), (x + bx * .3, y, z + h * .5), (x + bx, y, z + h)], r, f, weich=True)
def blatt_(x, y, z, l=.5, b=.2, f=BLATT, rx=0, ry=0, rz=0):
    with T(x, y, z, rx, ry, rz): haut(lambda u, v: (l * v, b * math.sin(math.pi * v ** .8) * (u * 2 - 1), .12 * math.sin(math.pi * v) + .1 * abs(u * 2 - 1) * b), f, 10, 16, .03)
def plus(x, y, z, s, f): box(x, y, z, 1.0 * s, .22 * s, .28 * s, f, .06 * s); box(x, y, z, .28 * s, .22 * s, 1.0 * s, f, .06 * s)
def haken(x, y, z, s=1): zyl(x, y, z, .42 * s, .14, "gruen", "y"); rohr([(x - .22 * s, y - .11, z), (x - .06 * s, y - .11, z - .17 * s), (x + .23 * s, y - .11, z + .19 * s)], .06 * s, "weiss")
def verbot(x=0, y=0, z=0, r=1, d=.09): ring(x, y, z, r, d, R, "y"); stab((x - r * .7, y, z + r * .7), (x + r * .7, y, z - r * .7), d * .9, R)
