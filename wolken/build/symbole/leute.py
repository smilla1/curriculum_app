"""Köpfe und Figuren mit Frisur, Alter und Gesichtsausdruck; Stammbaum."""
from teile import *


def auf(x, z, r=1.0):
    """Punkt auf der Vorderseite der Kopfkugel."""
    return (x * r, -math.sqrt(max(.02, 1 - x * x - z * z)) * r, z * r)
def strich(p, r=.04, f="dbraun"): rohr([auf(x, z, 1.01) for x, z in p], r, f, weich=True)
def bogen(x, z, b, h, r=.045, f="dbraun"): strich([(x + b * t, z + h * (1 - t * t)) for t in (-1, -.6, -.2, .2, .6, 1)], r, f)
def haut(f_, f, nx=30, ny=16, d=.05): tuch(f_, f, nx, ny, d)
def herz(x=0, y=0, z=0, s=1, f="rot", d=.3, ry=0, r=.12):
    platte([(s * .062 * 16 * math.sin(t) ** 3, s * .062 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))) for t in [math.pi * 2 * i / 44 for i in range(44)]], d * s, f, x, y, z, ry=ry, r=r * s)


def kopf(x=0, y=0, z=0, s=1, rz=0, rx=0, ry=0, haar="dbraun", stil="kurz", mund="lach", augen="auf", brauen=None, wangen=False, bart=None, brille=None, traenen=0, schnauz=None, falten=False, haut_="haut", ohren=True, nase=True, lippen=None):
    with T(x, y, z, rx, ry, rz, s):
        if haut_: kugel(0, 0, 0, 1, haut_)
        if ohren: [kugel(k * .98, .05, -.05, .2, haut_, (.6, 1, 1.2)) for k in (-1, 1)]
        if nase: kugel(0, -1.0, -.08, .1, haut_)
        for k in (-1, 1):
            X, Z = k * .36, .12
            if augen == "auf": kugel(*auf(X, Z), .115, "schwarz", (1, .5, 1.3)); kugel(*auf(X + .03, Z + .06, 1.05), .035, "weiss")
            elif augen == "froh": bogen(X, Z - .06, .16, .17)
            elif augen == "zu": bogen(X, Z + .04, .16, -.12)
            elif augen == "weit": kugel(*auf(X, Z), .22, "weiss", (1, .4, 1.15)); kugel(*auf(X, Z, 1.09), .08, "schwarz", (1, .5, 1.1))
            elif augen == "herz": 
                with T(*auf(X, Z, 1.03), rz=k * 18): herz(s=.24)
            elif augen == "seite": kugel(*auf(X, Z), .2, "weiss", (1, .4, 1.1)); kugel(*auf(X + .09, Z - .02, 1.09), .085, "schwarz", (1, .5, 1.1))
            elif augen == "oben": kugel(*auf(X, Z), .2, "weiss", (1, .4, 1.1)); kugel(*auf(X + .02, Z + .1, 1.08), .09, "schwarz", (1, .5, 1.1))
            elif augen == "unten": kugel(*auf(X, Z), .2, "weiss", (1, .4, 1.1)); kugel(*auf(X, Z - .1, 1.08), .09, "schwarz", (1, .5, 1.1))
            elif augen == "strich": strich([(X - .15, Z), (X, Z), (X + .15, Z)])
            elif augen == "kreuz": strich([(X - .12, Z - .12), (X, Z), (X + .12, Z + .12)]); strich([(X - .12, Z + .12), (X, Z), (X + .12, Z - .12)])
            if brauen == "wut": strich([(k * .14, .3), (k * .35, .42), (k * .56, .5)], .055, haar)
            elif brauen == "sorge": strich([(k * .16, .52), (k * .36, .46), (k * .56, .34)], .05, haar)
            elif brauen == "hoch": bogen(X, .5, .17, .08, .05, haar)
            elif brauen: bogen(X, .4, .18, .07, .06, brauen)
            if wangen: kugel(*auf(k * .6, -.22, .97), .17, "#ff8f7a", (1, .35, .75), rz=k * 35)
            if falten: strich([(k * .62, .2), (k * .74, .24)], .022, "#c98a1b"); strich([(k * .62, .1), (k * .75, .08)], .022, "#c98a1b"); strich([(k * .3, -.2), (k * .42, -.35), (k * .4, -.5)], .022, "#c98a1b")
            if brille: 
                with T(*auf(k * .37, .1, 1.1), rz=k * 20): ring(0, 0, 0, .28, .045, brille, "y")
                stab(auf(k * .66, .12, 1.12), (k * 1.02, 0, .1), .035, brille)
            if traenen > (k < 0): tropfen(*auf(k * .42, -.42, 1.08), .45); 
        if brille: stab(auf(-.1, .12, 1.12), auf(.1, .12, 1.12), .035, brille)
        if falten: [bogen(0, .5 + .13 * i, .3, .03, .022, "#c98a1b") for i in range(2)]
        l = lippen or "dbraun"
        if mund == "lach": bogen(0, -.36, .3, -.17, .045 if not lippen else .08, l)
        elif mund == "klein": bogen(0, -.4, .16, -.08, .045, l)
        elif mund == "traurig": bogen(0, -.55, .26, .16, .045, l)
        elif mund == "gerade": strich([(-.22, -.45), (0, -.45), (.22, -.45)], .045, l)
        elif mund == "schief": strich([(-.22, -.5), (0, -.46), (.26, -.36)], .045, l)
        elif mund == "welle": strich([(-.3, -.48), (-.15, -.4), (0, -.48), (.15, -.4), (.3, -.48)], .045, l)
        elif mund == "o": kugel(*auf(0, -.5), .17, "#7a1f2b", (.9, .4, 1.15))
        elif mund == "kuss": kugel(*auf(0, -.45, 1.02), .11, "rot", (1, .8, 1))
        elif mund in ("froh", "schrei"):
            m = 1 if mund == "froh" else -1; g = lambda b, h, z0, r: (lambda u, v: auf((u - .5) * 2 * b * math.sqrt(max(0, 1 - v * v)), z0 - m * v * h, r))
            haut(g(.4, .38, -.26 if m > 0 else -.62, 1.0), "#7a1f2b"); haut(g(.2, .15, -.5, 1.03) if m > 0 else g(.2, .1, -.58, 1.03), "rot")
            if m > 0: haut(lambda u, v: auf((u - .5) * .66, -.27 - .09 * v, 1.03), "weiss")
        elif mund == "zaehne": haut(lambda u, v: auf((u - .5) * .74, -.34 - .24 * v, 1.0), "weiss", d=.07); [rohr([auf(k * .13, z, 1.05) for z in (-.34, -.46, -.58)], .014, "dgrau") for k in range(-2, 3)]; rohr([auf(x, -.46, 1.05) for x in (-.36, -.18, 0, .18, .36)], .014, "dgrau")
        if schnauz: [kugel(*auf(k * .17, -.25, 1.04), .19, schnauz, (1.3, .5, .55), ry=k * 16) for k in (-1, 1)]
        if bart: 
            haut(lambda u, v: (lambda a, b: (1.08 * math.sin(a) * math.cos(b), -1.08 * math.cos(a) * math.cos(b), 1.08 * math.sin(b)))((u - .5) * 3.0, -.1 - 1.25 * v - (.42 * math.cos((u - .5) * 3.14) ** 2) * (1 - v)), bart, d=.14); [kugel(*auf(k * .16, -.27, 1.04), .17, bart, (1.25, .5, .6), ry=k * 18) for k in (-1, 1)]
            if mund: bogen(0, -.5, .16, -.07, .05, "#8c2b2b")
        kappe = lambda t=97, r=1.08: rot([(0, r)] + [(r * math.sin(math.radians(a)), r * math.cos(math.radians(a))) for a in range(6, t, 6)] + [(r * .82, r * math.cos(math.radians(t)) + .02)], haar)
        hinten = lambda u0, z1, r=1.1, w=1.75: haut(lambda u, v: (r * (1 + .06 * v) * math.sin((u - .5) * 2 * w), r * (1 + .06 * v) * math.cos((u - .5) * 2 * w), u0 + (z1 - u0) * v), haar, d=.16)
        if stil in ("kurz", "lang", "zopf", "dutt", "bob", "pony", "schwanz", "kurzf"):
            with T(0, .04, .06, rx=-30): kappe()
        if stil == "kurz": pass
        if stil == "lang": hinten(.35, -1.55)
        if stil in ("bob", "kurzf"): hinten(.35, -.55 if stil == "bob" else -.3)
        if stil in ("pony",): hinten(.35, -.7)
        if stil == "pony": haut(lambda u, v: auf((u - .5) * 1.5 * (1 - .12 * v), .82 - .42 * v + .03 * math.cos(u * 40), 1.09), haar, 40, 10, .1)
        if stil == "dutt": kugel(0, .2, 1.25, .4, haar)
        if stil == "schwanz": rohr([(0, .9, .5), (0, 1.4, .5), (0, 1.6, -.1), (0, 1.45, -.9)], .24, haar, weich=True)
        if stil == "zopf":
            for k in (-1, 1): [kugel(k * (1.05 + .05 * (i % 2)), -.05, -.25 - .27 * i, .2 - .012 * i, haar) for i in range(5)]; kugel(k * 1.05, -.05, -1.6, .13, "rot"); kugel(k * 1.03, -.05, -1.82, .13, haar)
        if stil == "locken":
            import random; R = random.Random(3)
            for i in range(95):
                a, b = R.uniform(0, 6.283), R.uniform(-.35, 1.5)
                X, Y, Z = math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b)
                if Y < -.25 and Z < .55: continue
                kugel(X * 1.1, Y * 1.1, Z * 1.1, .24, haar)
        if stil == "igel": [stab((.85 * math.sin(a) * math.cos(b), .85 * math.sin(a) * math.sin(b) + .1, .85 * math.cos(a)), (1.35 * math.sin(a) * math.cos(b), 1.35 * math.sin(a) * math.sin(b) + .1, 1.35 * math.cos(a)), .17, haar, .02) for a in (.1, .45, .8, 1.1) for b in [math.pi / 6 * k for k in range(13)] if not (a > .75 and math.sin(b) < -.35)]
        if stil == "kranz": [kugel(1.0 * math.cos(b), 1.0 * math.sin(b), .12 + .12 * (i % 2), .24, haar) for i, b in enumerate([math.radians(-8 + 9.8 * k) for k in range(21)])]
        if stil == "flaum": rohr([(0, -.35, .95), (.1, -.5, 1.12), (.22, -.4, 1.18)], .05, haar, weich=True)


def mensch(x=0, y=0, z=0, rz=0, s=1, hemd="blau", hose="dblau", li=(-.42, -.15, .68), re=(.42, -.15, .68), rock=None, kind=False, sitzt=False, schuh="dgrau", bein=None, k=.37, kz=1.63, haut_="haut", neig=0, ueber=None, faeuste=(True, True), **kw):
    """Figur wie person(), Kopf über kopf(). kind: kleiner Körper, großer Kopf. rock: Farbe."""
    if kind: s *= .72; k = .46; kz = 1.68
    with T(x, y, z, rz=rz, s=s):
        if sitzt: [(stab((i * .15, 0, .58), (i * .17, -.45, .56), .125, hose), stab((i * .17, -.45, .56), (i * .17, -.48, .14), .11, hose), kugel(i * .17, -.54, .08, .14, schuh, (.95, 1.35, .6))) for i in (-1, 1)]
        else:
            for i, (a, b) in zip((-1, 1), bein or ((0, 0), (0, 0))): stab((i * .15 + a, b, .14), (i * .15, 0, .6), .11 if rock else .125, haut_ if rock else hose); kugel(i * .15 + a, b - .06, .08, .14, schuh, (.95, 1.35, .6))
        with T(0, 0, .5, rx=neig):
            z0 = -.5
            rot([(0, .48 + z0), (.26, .5 + z0), (.31, .66 + z0), (.3, .95 + z0), (.24, 1.18 + z0), (.12, 1.29 + z0), (0, 1.31 + z0)], hemd)
            if rock: rot([(.27, .85 + z0), (.33, .7 + z0), (.52, .3 + z0), (.48, .3 + z0), (0, .5 + z0)], rock)
            for i, h, fa in ((-.25, li, faeuste[0]), (.25, re, faeuste[1])):
                if h: stab((i, 0, 1.12 + z0), (h[0], h[1], h[2] + z0), .085, hemd); fa and kugel(h[0], h[1], h[2] + z0, .115, haut_)
            kopf(0, 0, kz + z0, k, haut_=haut_, **kw)

# Typen
MANN = dict(stil="kurz"); FRAU = dict(stil="lang"); OPA = dict(stil="kranz", haar="weiss", falten=True, brauen="weiss"); OMA = dict(stil="dutt", haar="weiss", falten=True, brille="dgrau")
JUNGE = dict(stil="igel", kind=True); MAED = dict(stil="zopf", kind=True)
def ohne_kind(d): return {k: v for k, v in d.items() if k != "kind"}
KM = dict(MANN); KF = dict(FRAU)


def baby(x=0, y=0, z=0, s=1, rz=0, f="hblau", **kw):
    """Gewickeltes Baby, stehend an der Unterkante."""
    with T(x, y, z, rz=rz, s=s): kugel(0, .1, .62, .6, f, (.95, .8, 1.15)); kopf(0, 0, 1.55, .58, **{**dict(stil="flaum", wangen=True), **kw}); haut(lambda u, v: (.72 * math.cos(3.14 * u - 0) * (1), -.42 + .5 * math.sin(3.14 * v) * 0 - .16 * math.sin(3.14 * u), 1.02 + .06 * math.cos(6.28 * u) - .16 * v), "weiss", d=.08)


def stammbaum(kn, li, s=.4):
    """kn: {name: (x, z, Typ, Hemd oder None)}; None = grau. li: Paare (oben, unten) oder ("=", a, b) für ein Ehepaar."""
    for l in li:
        if l[0] == "=": a, b = kn[l[1]], kn[l[2]]; stab((a[0], .1, a[1]), (b[0], .1, b[1]), .045, "weiss")
        else:
            o, u = l; ox, oz = (kn[o][:2] if isinstance(o, str) else ((kn[o[0]][0] + kn[o[1]][0]) / 2, kn[o[0]][1])); ux, uz = kn[u][:2]; m = (oz + uz) / 2 + .05
            rohr([(ox, .1, oz), (ox, .1, m), (ux, .1, m), (ux, .1, uz)], .045, "weiss")
    for n, (x, z, t, f) in kn.items():
        t = ohne_kind(t); k = s * (1 if n != "ich" else .9)
        def fig(): kopf(x, 0, z, k, **t); rot([(0, 0), (.85 * k, 0), (.8 * k, .4 * k), (.45 * k, .72 * k), (0, .78 * k)], f or "grau", x, .06, z - 1.62 * k)
        if f: fig()
        else:
            with blass(): fig()
        if n == "ich": zyl(x, .42, z - .17, .77, .06, "gruen", "y", b=.02); text("ich", .34, "gelb", x, -.2, z - .17 - .77 - .2, d=.02)


def splat(x=0, y=0, z=0, f="rot", s=1):
    """Farbklecks, liegt schräg zur Kamera."""
    import random; R = random.Random(4); n = 72
    p = [((1 + .28 * math.sin(7 * a + .6) * abs(math.sin(3.5 * a + 1)) + .1 * math.sin(3 * a)) * s) for a in [2 * math.pi * i / n for i in range(n)]]
    platte([(p[i] * math.cos(2 * math.pi * i / n), p[i] * math.sin(2 * math.pi * i / n)) for i in range(n)], .26 * s, f, x, y, z, r=.12 * s)
    [kugel(x + a * s, y, z + b * s, c * s, f, (1, .6, 1)) for a, b, c in ((1.25, .75, .16), (-1.3, .6, .12), (-1.15, -.85, .17), (1.2, -.9, .1), (.2, 1.42, .12))]
