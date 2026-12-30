"""Wiederkehrende Gegenstände. Ursprung meist Mitte unten, Vorderseite nach -y."""
from werkzeug import *
WORT = {}


def w(name, az=28, el=20, d=0):
    """Symbol anmelden; d=1: abstrakt, deutsches Wort steht unter dem Bild."""
    def deko(f): WORT[name] = (f, az, el, d); return f
    return deko


def tuch(fn, f, nx=40, ny=40, dicke=.03):
    """Stoff: fn(u, v) -> (x, y, z), u und v von 0 bis 1."""
    v = [fn(i / nx, j / ny) for j in range(ny + 1) for i in range(nx + 1)]; k = nx + 1
    o = netz(v, [(j * k + i, j * k + i + 1, (j + 1) * k + i + 1, (j + 1) * k + i) for j in range(ny) for i in range(nx)])
    m = o.modifiers.new("s", "SOLIDIFY"); m.thickness = dicke; m.offset = 0
    return fertig(o, f)

def haus(x=0, y=0, z=0, s=1, wand="creme", dach="rot", tuer="braun", glas="hblau", schorn="ziegel"):
    with T(x, y, z, s=s):
        box(0, 0, .55, 1.6, 1.4, 1.1, wand); platte([(-.72, 0), (0, .66), (.72, 0)], 1.38, wand, 0, 0, 1.08)
        for k in (-1, 1): box(k * .47, 0, 1.44, 1.3, 1.62, .13, dach, ry=k * 41)
        box(0, -.71, .38, .36, .06, .74, tuer); kugel(.11, -.76, .38, .035, "gold")
        for k in (-.52, .52): box(k, -.7, .65, .34, .05, .36, "weiss"); box(k, -.73, .65, .27, .03, .29, glas)
        if schorn: box(.45, .35, 1.75, .22, .22, .5, schorn)

def raum(b=2.4, t=2, h=1.7, boden="holz", wand="creme", links=None):
    box(0, 0, -.05, b + .1, t + .1, .1, boden, .02); box(0, t / 2 + .05, h / 2, b + .1, .1, h, wand, .02); box(-b / 2 - .05, 0, h / 2, .1, t + .1, h, links or wand, .02)

def bodenmuster(b=2.4, t=2, f="holz", f2="hholz", n=6):
    for i in range(n): box(0, -t / 2 + t / n * (i + .5), .005, b, t / n - .02, .03, f if i % 2 else f2, .01)

def person(x=0, y=0, z=0, rz=0, hemd="blau", hose="dblau", haar="dbraun", li=(-.42, -.15, .68), re=(.42, -.15, .68), s=1, lang=False, haut="haut"):
    with T(x, y, z, rz=rz, s=s):
        for k in (-.15, .15): stab((k, 0, .14), (k, 0, .6), .125, hose); kugel(k, -.06, .08, .14, "dgrau", (.95, 1.35, .6))
        rot([(0, .48), (.26, .5), (.31, .66), (.3, .95), (.24, 1.18), (.12, 1.29), (0, 1.31)], hemd)
        for k, h in ((-.25, li), (.25, re)): stab((k, 0, 1.12), h, .085, hemd); kugel(*h, .115, haut)
        kugel(0, 0, 1.63, .37, haut)
        with T(0, .02, 1.65, rx=-30): rot([(0, .4)] + [(.4 * math.sin(math.radians(a)), .4 * math.cos(math.radians(a))) for a in range(6, 97, 6)] + [(.33, -.03)], haar)
        if lang: kugel(0, .2, 1.45, .36, haar, (1, .6, 1.15))
        for k in (-.13, .13): kugel(k, -.345, 1.63, .045, "schwarz")
        ring(0, -.335, 1.55, .09, .018, "dbraun", "y", 205, 335)

def feuer(x, y, z, s=1, f=("orange", "gelb")):
    with T(x, y, z, s=s): p = [(0, 0), (.17, .05), (.27, .2), (.27, .36), (.18, .58), (.07, .8), (0, .95)]; p = rund(p); rot(p, "leucht:" + f[0])
    with T(x, y - .14 * s, z + .02 * s, s=s * .62): rot(p, "leucht:" + f[1])

def tropfen(x, y, z, s=1, f="wasser"):
    with T(x, y, z, s=s): rot([(0, 0), (.12, .03), (.2, .13), (.21, .24), (.14, .4), (.05, .56), (0, .66)], f)

def dampf(x, y, z, h=.6, f="weiss", r=.035, a=.07): rohr([(x + (a if i % 2 else -a), y, z + h * i / 4) for i in range(5)], r, f, weich=True)
def blitz(x=0, y=0, z=0, s=1, f="leucht:gelb", d=.18):
    platte([(a * s, b * s) for a, b in ((.12, 1), (-.45, -.08), (-.05, -.08), (-.2, -1), (.48, .2), (.06, .2), (.4, 1))], d, f, x, y, z)
def funkel(x, y, z, s=.2, f="leucht:gelb"):
    platte([(s * (1 if i % 2 == 0 else .3) * math.sin(math.pi * i / 4), s * (1 if i % 2 == 0 else .3) * math.cos(math.pi * i / 4)) for i in range(8)], .06, f, x, y, z)
def blase(x, y, z, r): kugel(x, y, z, r, "#cfeeff"); kugel(x - r * .3, y - r * .75, z + r * .4, r * .22, "weiss")
def schaum(x, y, z, b=.5, t=.3, n=14, r=.12, seed=3):
    import random; R = random.Random(seed)
    for _ in range(n): blase(x + R.uniform(-b, b), y + R.uniform(-t, t), z + R.uniform(-.03, .08), r * R.uniform(.6, 1.2))
def kreuz(x, y, z, s=1, f="rot"):
    for k in (-45, 45): box(x, y, z, 2 * s, .12, .24 * s, f, .05, ry=k)
def muenze(x, y, z, r=.3, rx=0, rz=0, z_="€"):
    with T(x, y, z, rx, 0, rz): zyl(0, 0, 0, r, .1, "gold", "y", b=.03); zyl(0, -.05, 0, r * .8, .02, "gelb", "y"); text(z_, r * 1.25, "#c47d10", 0, -.06, 0, d=.02)
def stapel(x, y, z, n, r=.25):
    for i in range(n): zyl(x + .015 * (i % 3 - 1), y, z + .09 * i + .045, r, .085, "gold" if i % 2 else "gelb", b=.02)

def blatt(x=0, y=0, z=0, b=1.2, h=1.6, zeilen=5, f="weiss", rx=0, rz=0, ry=0, tinte="grau"):
    with T(x, y, z, rx, ry, rz):
        box(0, 0, 0, b, .05, h, f, .04)
        for i in range(zeilen): box(-.06 * b * (i % 2), -.035, h * (.3 - .13 * i), b * (.72 - .12 * (i % 2)), .02, h * .04, tinte, .008)

def bluete(x, y, z, s=1, f="rosa", mitte="gelb", n=6, rx=60, rz=0):
    with T(x, y, z, rx, 0, rz, s):
        for i in range(n): a = 2 * math.pi * i / n; kugel(.2 * math.cos(a), .2 * math.sin(a), 0, .15, f, (1.15, .85, .4), rz=math.degrees(a))
        kugel(0, 0, .04, .12, mitte, (1, 1, .7))
def halm(x, y, z, h, f="gruen", bx=0, by=0, r=.03): stab((x, y, z), (x + bx, y + by, z + h), r, f, r * .4)
def blattgr(x, y, z, l=.35, rz=0, rx=0, ry=-35, f="gruen", breit=.45):
    with T(x, y, z, rx, ry, rz): kugel(l / 2, 0, 0, l / 2, f, (1, breit, .14))
def blume(x, y, z, h=.7, f="rosa", s=1, mitte="gelb", rz=20):
    stab((x, y, z), (x, y, z + h), .03 * s, "dgruen"); blattgr(x, y, z + h * .25, .3 * s, 10); blattgr(x, y, z + h * .35, .3 * s, 180); bluete(x, y - .03, z + h, s, f, mitte, rz=rz)
def gras(x, y, z, s=1, n=9, f="gruen", seed=1):
    import random; R = random.Random(seed)
    with T(x, y, z, s=s):
        for i in range(n):
            a = R.uniform(0, 6.28); k = R.uniform(.1, .35); rohr([(.1 * math.cos(a), .1 * math.sin(a), 0), (.12 * math.cos(a) + k * .4 * math.cos(a), .1 * math.sin(a), R.uniform(.3, .4)), (k * 1.6 * math.cos(a), k * math.sin(a), R.uniform(.55, .85))], .055, f if i % 3 else "dgruen", weich=True, spitz=True)
def pflaenzchen(x, y, z, s=1, breit=.45):
    with T(x, y, z, s=s): stab((0, 0, 0), (0, 0, .4), .035, "gruen"); blattgr(0, 0, .38, .42, 0, breit=breit); blattgr(0, 0, .38, .42, 180, breit=breit)
def topf(x=0, y=0, z=0, s=1, f="ziegel", erde=True):
    with T(x, y, z, s=s):
        rot([(0, 0), (.3, 0), (.33, .03), (.45, .6), (.53, .6), (.55, .63), (.55, .8), (.52, .82), (.46, .8), (.44, .68), (0, .68)], f)
        if erde: zyl(0, 0, .7, .45, .06, "erde")
def pflanze(x=0, y=0, z=0, s=1, f="ziegel"):
    topf(x, y, z, s, f)
    with T(x, y, z + .7 * s, s=s):
        for i in range(9): blattgr(0, 0, .05 + .09 * (i % 4), .75, i * 137, 0, -30 - 6 * i)
def baum(x, y, z, s=1):
    with T(x, y, z, s=s): zyl(0, 0, .3, .1, .6, "braun"); kugel(0, 0, .95, .42, "gruen"); kugel(.25, -.1, .75, .28, "gruen"); kugel(-.25, .05, .78, .28, "dgruen")
def erde(x, y, z, b=.6, h=.3, t=None): kugel(x, y, z, 1, "erde", (b, t or b, h))

def tisch(x=0, y=0, z=0, b=2, t=1.2, h=1, f="holz", bein="braun", r=.07):
    with T(x, y, z):
        box(0, 0, h - .06, b, t, .12, f)
        for i in (-1, 1):
            for j in (-1, 1): zyl(i * (b / 2 - .15), j * (t / 2 - .15), (h - .1) / 2, r, h - .1, bein)
def stuhl(x=0, y=0, z=0, rz=0, s=1, f="orange", bein="braun"):
    with T(x, y, z, rz=rz, s=s):
        box(0, 0, .5, .62, .6, .1, f)
        for i in (-.24, .24):
            zyl(i, -.23, .24, .04, .48, bein); zyl(i, .24, .6, .04, 1.2, bein)
        box(0, .24, 1.05, .6, .08, .34, f)
def sofa(x=0, y=0, z=0, rz=0, s=1, f="rot", f2="#ff6a6e"):
    with T(x, y, z, rz=rz, s=s):
        box(0, 0, .28, 1.9, .85, .3, f, .1); box(0, .36, .65, 1.9, .28, .85, f, .13)
        for k in (-1, 1): box(k * .95, -.02, .45, .28, .9, .62, f, .12); box(k * .41, -.08, .5, .78, .72, .2, f2, .09); box(k * .41, .22, .8, .76, .2, .5, f2, .09, rx=-10); zyl(k * .85, -.3, .07, .05, .16, "braun"); zyl(k * .85, .3, .07, .05, .16, "braun")
def bett(x=0, y=0, z=0, rz=0, s=1, rahmen="holz", matr="weiss", kissen="weiss", decke="blau"):
    """Kopfende hinten (y+)."""
    with T(x, y, z, rz=rz, s=s):
        box(0, 0, .28, 1.4, 2.1, .22, rahmen); box(0, 1.05, .6, 1.5, .12, 1, rahmen); box(0, -1.05, .38, 1.5, .12, .5, rahmen)
        for i in (-.65, .65):
            for j in (-1, 1): box(i, j, .1, .12, .12, .2, rahmen)
        if matr: box(0, 0, .5, 1.3, 1.98, .24, matr, .09)
        if kissen: box(0, .7, .7, .95, .46, .2, kissen, .1, rx=12)
        if decke: box(0, -.32, .6, 1.42, 1.32, .2, decke, .09); box(0, .27, .66, 1.42, .26, .16, "weiss" if decke != "rot" else "#ff8a8e", .07)
def regal(x=0, y=0, z=0, b=1.4, h=2, f="holz", buecher=True, n=4, t=.45):
    import random; R = random.Random(5); farben = ["rot", "blau", "gelb", "gruen", "lila", "orange", "tuerkis", "rosa"]
    with T(x, y, z):
        box(0, t / 2 - .03, h / 2, b, .05, h, f if f != "holz" else "braun", .02)
        for k in (-1, 1): box(k * b / 2, 0, h / 2, .08, t, h, f)
        for i in range(n + 1):
            zz = .04 + (h - .08) * i / n; box(0, 0, zz, b, t, .07, f)
            if i < n and buecher:
                xx = -b / 2 + .08; H = (h - .08) / n
                while xx < b / 2 - .2 - .25 * (i % 2): d = R.uniform(.08, .14); hh = H * R.uniform(.6, .8); box(xx + d / 2, -.03, zz + .04 + hh / 2, d - .01, t * .75, hh, R.choice(farben), .015); xx += d
def schrank(b=1.4, t=.7, h=1.9, f="holz", tuer="hholz", knopf="gold"):
    box(0, 0, h / 2 + .08, b, t, h, f)
    for k in (-1, 1): box(k * b / 4, -t / 2 - .02, h / 2 + .08, b / 2 - .08, .06, h - .16, tuer, .03); kugel(k * .09, -t / 2 - .08, h / 2 + .08, .05, knopf); box(k * (b / 2 - .1), 0, .04, .12, t - .1, .1, "braun")
def lampe(x=0, y=0, z=0, h=1.9, s=1, schirm="gelb", an=True):
    with T(x, y, z, s=s): zyl(0, 0, .04, .3, .08, "dgrau"); zyl(0, 0, h / 2, .035, h, "stahl"); rot([(.42, h - .35), (.44, h - .33), (.27, h + .2), (.24, h + .2), (.4, h - .33)], ("leucht:" if an else "") + schirm); kugel(0, 0, h - .22, .13, "leucht:#fff3c0")
def maschine(x=0, y=0, z=0, s=1, drin=("blau", "rot", "gelb"), f="weiss"):
    with T(x, y, z, s=s):
        box(0, 0, .95, 1.5, 1.35, 1.9, f, .1); box(0, -.67, 1.66, 1.36, .06, .28, "hgrau", .03); zyl(.48, -.72, 1.66, .1, .09, "blau", "y"); box(-.38, -.71, 1.66, .5, .04, .14, "dgrau", .02); kugel(.18, -.71, 1.66, .035, "leucht:gruen")
        zyl(0, -.69, .82, .5, .06, "#4a5a86", "y")
        for i, c in enumerate(drin): kugel(-.16 + .17 * i, -.7, .62 + .07 * (i % 2), .19, c, (1.1, .3, .9))
        zyl(0, -.72, .78, .44, .03, "glas", "y"); ring(0, -.73, .82, .5, .085, "metall", "y"); box(.56, -.8, .82, .1, .06, .26, "stahl", .03)
def hemdchen(x, y, z, s=1, f="blau", d=.12, rz=0, ry=0):
    p = [(-.18, .62), (-.45, .52), (-.78, .12), (-.52, -.06), (-.4, .1), (-.4, -.7), (.4, -.7), (.4, .1), (.52, -.06), (.78, .12), (.45, .52), (.18, .62), (.1, .5), (0, .46), (-.1, .5)]
    with T(x, y, z, rz=rz, ry=ry, s=s): platte(p, d, f, r=.05)
def eimer(x=0, y=0, z=0, s=1, f="blau", drin="wasser", griff=True):
    with T(x, y, z, s=s):
        rot([(0, 0), (.36, 0), (.4, .03), (.52, .85), (.57, .86), (.57, .92), (.5, .92), (.46, .8), (.44, .7), (0, .7)], f)
        if drin: zyl(0, 0, .76, .475, .05, drin)
        if griff: ring(0, 0, .88, .55, .03, "stahl", "y", 0, 180, rx=-28)
def teller(x=0, y=0, z=0, s=1, f="weiss", rand="blau", rx=0, ry=0, rz=0):
    with T(x, y, z, rx, ry, rz, s): rot([(0, 0), (.28, 0), (.5, .08), (.52, .1), (.5, .115), (.3, .045), (0, .04)], f); ring(0, 0, .095, .45, .014, rand)
def gabel(x, y, z, s=1, rz=0, f="metall"):
    with T(x, y, z, 0, 0, rz, s):
        box(0, -.25, 0, .07, .6, .04, f); box(0, .1, 0, .22, .12, .04, f)
        for k in (-.08, 0, .08): box(k, .25, 0, .04, .25, .04, f, .015)
def messer(x, y, z, s=1, rz=0, f="metall"):
    with T(x, y, z, 0, 0, rz, s): box(0, -.28, 0, .08, .5, .05, f); box(0, .16, 0, .12, .5, .03, f, .02)
def flasche(x=0, y=0, z=0, s=1, f="gruen", deckel="weiss", etikett="weiss"):
    with T(x, y, z, s=s): rot([(0, 0), (.3, 0), (.33, .04), (.33, .85), (.28, 1), (.12, 1.12), (.11, 1.25), (0, 1.25)], f); zyl(0, 0, 1.3, .14, .2, deckel); rot([(.335, .22), (.342, .22), (.342, .72), (.335, .72)], etikett)
def buch(x=0, y=0, z=0, rx=0, ry=0, rz=0, s=1, f="rot", b=1.1, h=1.5, d=.26):
    with T(x, y, z, rx, ry, rz, s): box(.03, 0, 0, b - .06, d - .06, h - .1, "weiss", .02); box(0, -d / 2, 0, b, .06, h, f, .03); box(0, d / 2, 0, b, .06, h, f, .03); box(-b / 2, 0, 0, .07, d + .06, h, f, .03)
def offenbuch(x=0, y=0, z=0, s=1, f="blau", rx=0):
    with T(x, y, z, rx, s=s):
        for k in (-1, 1):
            tuch(lambda u, v, k=k: (k * u * 1.05, -.7 + 1.4 * v, .05 + .2 * math.sin(math.pi * min(1, u * 1.15)) * (1 - u * .3)), "weiss", dicke=.07); box(k * .55, 0, 0, 1.12, 1.5, .05, f, .02)
def laptop(x=0, y=0, z=0, s=1, rz=0, schirm="leucht:hblau", f="stahl"):
    with T(x, y, z, rz=rz, s=s):
        box(0, 0, .03, 1.1, .75, .06, f); box(0, .03, .065, .95, .42, .02, "dgrau", .01)
        with T(0, .37, .05, rx=-14): box(0, 0, .38, 1.1, .05, .76, f); box(0, -.03, .39, 1, .02, .64, schirm, .01)
def schluessel(x=0, y=0, z=0, s=1, ry=0, rz=0, f="gold"):
    with T(x, y, z, 0, ry, rz, s): ring(0, 0, .55, .26, .09, f, "y"); stab((0, 0, .3), (0, 0, -.8), .075, f); box(.15, 0, -.7, .25, .1, .12, f, .03); box(.13, 0, -.48, .2, .1, .12, f, .03)
def schloss(x=0, y=0, z=0, s=1, f="gold"):
    with T(x, y, z, s=s): ring(0, 0, .3, .26, .07, "stahl", "y", 0, 180); [stab((k, 0, .1), (k, 0, .3), .07, "stahl") for k in (-.26, .26)]; box(0, 0, -.12, .8, .32, .62, f, .1); zyl(0, -.17, -.07, .08, .03, "schwarz", "y"); box(0, -.17, -.2, .06, .03, .2, "schwarz", .01)
def klo(x=0, y=0, z=0, s=1, rz=0, f="weiss"):
    with T(x, y, z, rz=rz, s=s):
        rot([(0, 0), (.24, 0), (.22, .25), (.38, .55), (.42, .6), (0, .6)], f, 0, -.12); zyl(0, -.12, .62, .42, .07, "hblau" if f == "weiss" else f); zyl(0, -.12, .655, .28, .02, "wasser")
        box(0, .36, .72, .85, .32, .75, f, .08); box(0, .36, 1.12, .92, .38, .08, f); zyl(0, .36, 1.18, .08, .05, "stahl")
        with T(0, .13, .66, rx=-2): zyl(0, 0, .35, .38, .06, f, "y")
def hahn(x=0, y=0, z=0, s=1, f="metall", griff="blau"):
    with T(x, y, z, s=s): zyl(0, 0, .05, .2, .1, f); stab((0, 0, .05), (0, 0, .7), .1, f); rohr([(0, 0, .65), (0, -.05, .92), (0, -.32, 1.02), (0, -.6, .9), (0, -.62, .7)], .09, f, weich=True); zyl(0, -.62, .66, .12, .12, f); stab((.05, 0, .55), (.38, 0, .62), .06, griff)
def becken(x=0, y=0, z=0, s=1, f="weiss", saeule=True, wasser=True):
    with T(x, y, z, s=s):
        rot([(0, .02), (.3, .02), (.58, .3), (.62, .36), (.6, .4), (.54, .36), (.3, .14), (0, .12)], f)
        if wasser: zyl(0, 0, .26, .42, .02, "wasser")
        if saeule: zyl(0, .05, -.4, .17, .85, f, r2=.2)
        box(0, .56, .42, .8, .24, .12, f); hahn(0, .55, .45, .55)
def bildschirm(x, y, z, b=1.4, h=.85, bild="leucht:hblau"):
    box(x, y, z + h / 2 + .15, b, .08, h, "schwarz"); box(x, y - .045, z + h / 2 + .15, b - .1, .02, h - .1, bild, .01); box(x, y, z + .08, .1, .08, .2, "dgrau"); box(x, y, z + .02, .6, .3, .04, "dgrau")
def hand(x=0, y=0, z=0, rx=0, ry=0, rz=0, s=1, zeig=False, f="haut", aermel="blau"):
    """Finger nach +z, Handrücken nach -y."""
    with T(x, y, z, rx, ry, rz, s):
        box(0, 0, 0, .52, .24, .52, f, .11)
        for i, k in enumerate((-.19, -.065, .065, .19)):
            if zeig and i != 1: stab((k, .02, .22), (k, .1, .28), .075, f)
            else: stab((k, 0, .2), (k, 0, (.52, .62, .6, .48)[i] + (.1 if zeig else 0)), .073, f)
        stab((-.22, .02, -.1), (-.42, .02, .18), .08, f); zyl(0, 0, -.42, .23, .34, aermel)
def karton(x, y, z, a=.6, b=.5, h=.5, rz=0):
    with T(x, y, z, rz=rz): box(0, 0, h / 2, a, b, h, "#d2a06a", .02); box(0, 0, h / 2, .12, b + .01, h + .01, "#efd9a8", .01)
def kochtopf(x=0, y=0, z=0, s=1, f="metall", deckel=True):
    with T(x, y, z, s=s):
        rot([(0, 0), (.52, 0), (.58, .05), (.58, .68), (.61, .7), (.58, .73), (.53, .7), (.53, .5), (0, .5)], f)
        for k in (-1, 1): ring(k * .6, 0, .52, .12, .04, "dgrau", "z", -90 if k > 0 else 90, 90 if k > 0 else 270)
        if deckel: rot([(0, .9), (.2, .88), (.45, .81), (.6, .73), (0, .73)][::-1], f); kugel(0, 0, .97, .1, "dgrau")
def besen(p, q, f="gelb", stiel="holz"):
    """Stiel von p (oben) nach q (unten)."""
    stab(p, q, .045, stiel); x, y, z = q
    platte([(-.14, .12), (.14, .12), (.32, -.3), (-.32, -.3)], .2, f, x, y, z); box(x, y, z + .08, .32, .24, .12, "rot")
def wolke_staub(x, y, z, s=1, f="#c9b9a4"):
    for a, b, r in ((0, 0, .16), (.2, .02, .12), (-.18, .02, .11), (.07, .13, .11)): kugel(x + a * s, y, z + b * s, r * s, f)
def zaun(x=0, y=0, z=0, b=2, n=6, h=.8, f="weiss", rz=0):
    with T(x, y, z, rz=rz):
        for k in (.25, .58): box(0, .05, h * k, b, .06, .1, f, .02)
        for i in range(n): platte([(-.09, 0), (.09, 0), (.09, h * .85), (0, h), (-.09, h * .85)], .07, f, -b / 2 + b / n * (i + .5), 0, 0)
def rad(x, y, z, r=.25, f="schwarz", ax="x"): zyl(x, y, z, r, .14, f, ax, b=.05); zyl(x, y, z, r * .5, .16, "hgrau", ax)
def bogenpfeil(x, y, z, R, von, bis, f="rot", r=.05, k=.17, ax="y"):
    """Kreisbogen mit Spitze am Ende, in der Bildebene."""
    ring(x, y, z, R, r, f, ax, von, bis); a = math.radians(bis); s = 1 if bis > von else -1
    p = Vector((x + R * math.cos(a), y, z + R * math.sin(a))); d = Vector((-math.sin(a) * s, 0, math.cos(a) * s)); o = rot([(0, 0), (k, .0), (.02, k * 1.6), (0, k * 1.62)], f)
    o.matrix_world = STAPEL[-1] @ Matrix.Translation(p - d * .03) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4()
