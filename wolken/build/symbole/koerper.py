"""Körper, Hand, Fuß und Rumpf-Umriss: das gemeinte Teil rot, der Rest grau."""
from sport import *
from essen import weichform, oval, plus
G = "#b4b8c4"
def vorn_(a, b, r, f): haut(lambda u, v: (r * math.sin((u - .5) * 2.5), -r * math.cos((u - .5) * 2.5) * 1.02, a + (b - a) * v), f, 24, 8, .06)
def leib(*t, rz=0, x=0, y=0, z=-1.45, s=1, f=R, grund=G, gesicht=True, arme=None):
    """Graue Figur. t: kopf hals schulter brust bauch taille ruecken po arm ellbogen hand oberschenkel knie unterschenkel fuss."""
    c = lambda n: f if n in t else grund
    with T(x, y, z, rz=rz, s=s):
        kugel(0, 0, 2.72, .36, c("kopf"), (.95, 1, 1.08))
        if gesicht: [kugel(k * .13, -.33, 2.76, .04, "schwarz", (1, .5, 1.3)) for k in (-1, 1)]; rohr([(-.1, -.345, 2.6), (0, -.35, 2.57), (.1, -.345, 2.6)], .018, "schwarz", weich=True); kugel(0, -.36, 2.69, .04, c("kopf"))
        zyl(0, 0, 2.3, .15 if "hals" not in t else .165, .34, c("hals"))
        rot(rund([(0, 1.32), (.34, 1.36), (.3, 1.62), (.36, 1.95), (.4, 2.1), (.26, 2.22), (0, 2.25)]), grund); kugel(0, 0, 1.3, .36, c("becken"), (1, .8, .7))
        if "brust" in t: vorn_(1.8, 2.14, .42, f)
        if "bauch" in t: vorn_(1.38, 1.74, .37, f)
        if "taille" in t: rot(rund([(.28, 1.42), (.375, 1.44), (.345, 1.62), (.37, 1.74), (.28, 1.76)]), f)
        if "ruecken" in t: haut(lambda u, v: (.4 * math.sin((u - .5) * 2.6) * (1 - .16 * math.sin(math.pi * v)), .42 * math.cos((u - .5) * 2.6) * (1 - .14 * math.sin(math.pi * v)), 1.42 + .74 * v), f, 20, 20, .05)
        if "po" in t: [kugel(k * .16, .17, 1.26, .22, f, (1, 1, 1.05)) for k in (-1, 1)]
        for k in (-1, 1):
            S, E, H = (arme or {}).get(k, ((.43, 0, 2.08), (.6, .02, 1.55), (.68, -.1, 1.05)))
            S, E, H = [(k * p[0], p[1], p[2]) for p in (S, E, H)]
            kugel(*S, .15 if "schulter" not in t else .19, c("schulter")); a = "arm" in t and k > 0
            stab(S, E, .105, f if a else grund); stab(E, H, .09, f if a else grund); kugel(*E, .1 if "ellbogen" not in t else .155, f if a else c("ellbogen")); kugel(*H, .13, f if a else c("hand"), (.85, .7, 1.15))
            b = "bein" in t and k > 0; F = lambda n: f if b or n in t else grund
            stab((k * .18, 0, 1.2), (k * .2, -.02, .74), .16, F("oberschenkel"), .13); stab((k * .2, -.02, .68), (k * .2, .02, .16), .125, F("unterschenkel"), .09); kugel(k * .2, -.04, .7, .13 if "knie" not in t else .17, F("knie")); kugel(k * .2, -.1, .08, .13, F("fuss"), (.9, 1.6, .65))
FING = ((-.27, .78, -8), (-.09, .92, -2), (.09, .86, 3), (.27, .66, 10))
def handd(*t, x=0, y=0, z=0, s=1, rz=0, ry=0, naegel=False, f=R, grund=G):
    """Offene Hand. t: daumen zeige mittel ring klein alle flaeche gelenk nagel."""
    n = ("zeige", "mittel", "ring", "klein"); c = lambda q: f if q in t else grund
    with T(x, y, z, s=s, rz=rz, ry=ry):
        platte(weichform([(-.4, .05), (-.36, .42), (0, .5), (.36, .4), (.4, .0), (.3, -.45), (-.28, -.45)], 5), .28, c("flaeche"), r=.1)
        for (a, l, w_), q in zip(FING, n):
            r = math.radians(w_); p = lambda d: (a + math.sin(r) * d, 0, .32 + math.cos(r) * d); col = f if q in t or "alle" in t else grund
            stab(p(.05), p(l), .1, col, .09); [stab((p(l * u)[0] - .05, -.095, p(l * u)[2]), (p(l * u)[0] + .05, -.095, p(l * u)[2]), .008, "grau") for u in (.42, .72)] if not naegel else None
            if naegel: kugel(p(l)[0], -.075, p(l)[2] - .0, .075, f, (.85, .45, 1.25), ry=w_)
        col = f if "daumen" in t or "alle" in t else grund
        stab((-.3, 0, -.2), (-.55, -.02, .1), .13, col, .115); stab((-.55, -.02, .1), (-.66, -.02, .36), .115, col, .1)
        if naegel: kugel(-.67, -.1, .37, .075, f, (.85, .45, 1.25), ry=-20)
        zyl(0, 0, -.58, .21, .34, c("gelenk"), r2=.24); zyl(0, 0, -.98, .25, .55, grund, r2=.21)
def fuss(*t, x=0, y=0, z=0, s=1, f=R, grund=G):
    """Fuß von der Seite, Zehen links vorn. t: zeh zehen ferse knoechel sehne."""
    c = lambda q: f if q in t else grund
    with T(x, y, z, s=s):
        platte(weichform([(.25, 1.35), (.22, .35), (-.05, .05), (-.75, -.22), (-.95, -.4), (-.7, -.5), (.75, -.5), (.92, -.3), (.8, .1), (.85, 1.35)], 6), .72, grund, r=.24)
        if "ferse" in t: platte(weichform([(.3, -.5), (.75, -.52), (.94, -.3), (.84, .08), (.5, -.05)], 6), .78, f, r=.2)
        if "knoechel" in t: kugel(.5, -.36, .08, .17, f, (1, .6, 1))
        if "alle" not in t: [kugel(-.82 + .03 * i * i, -.25 + .13 * i, -.4, (.12, .09, .085, .08, .075)[i], f if "zehen" in t or ("zeh" in t and i == 0) else grund, (1.25, .85, .95)) for i in range(5)]
        if "sehne" in t: rohr([(.9, -.1, 1.1), (.86, -.1, .5), (.93, -.1, -.1)], .11, f, weich=True)
def sohle(*t, f=R, grund=G, z=0):
    """Fuß von oben. t: alle zehen."""
    a = f if "alle" in t else grund; b = f if t else grund
    platte(weichform([(-.52, .55), (.0, .72), (.5, .42), (.42, -.1), (.36, -.8), (.1, -1.15), (-.22, -1.05), (-.3, -.7), (-.34, -.1)], 6), .5, a, 0, 0, z, r=.18)
    [stab((x, 0, z + h - .12), (x * 1.04, 0, z + h + .06), r, b, r * .92) for x, h, r in ((-.42, .92, .185), (-.12, 1.0, .13), (.12, .93, .12), (.33, .8, .11), (.5, .62, .1))]
RUMPF = [(-.28, 1.25), (.28, 1.25), (.28, .98), (.95, .8), (1.02, .3), (.72, -.1), (.68, -.5), (.82, -1.2), (-.82, -1.2), (-.68, -.5), (-.72, -.1), (-1.02, .3), (-.95, .8), (-.28, .98)]
def rumpf(f=G): platte(weichform(RUMPF, 5), .3, f, 0, .25, 0, r=.1)
def herz_o(x, y, z, s=1, f=R, adern=True):
    """Anatomisches Herz."""
    with T(x, y, z, s=s, ry=18):
        kugel(0, 0, 0, .5, f, (.9, .7, 1)); kugel(.1, 0, -.28, .36, f, (.85, .75, 1.1)); kugel(-.28, 0, .3, .24, f); kugel(.26, 0, .32, .24, f)
        if adern: rohr([(.02, -.05, .3), (.02, -.05, .72), (.22, 0, .92), (.45, .05, .75)], .13, f, weich=True); rohr([(-.3, .05, .3), (-.32, .05, .85)], .1, "blau"); rohr([(-.05, -.3, .3), (.1, -.36, 0), (.2, -.3, -.3)], .03, "gelb", weich=True)
def lunge(x=0, y=0, z=0, s=1, f=R):
    with T(x, y, z, s=s): stab((0, 0, 1.0), (0, 0, .5), .09, "weiss"); [(stab((0, 0, .5), (k * .3, 0, .25), .07, "weiss"), platte([(k * a, b) for a, b in weichform([(.18, .62), (.42, .72), (.7, .3), (.82, -.35), (.7, -.62), (.3, -.45), (.2, -.1)], 5)], .3, f, r=.1)) for k in (-1, 1)]
def magen(x=0, y=0, z=0, s=1, f=R):
    with T(x, y, z, s=s): stab((.12, 0, .85), (.1, 0, .45), .09, f); platte(weichform([(.02, .4), (.3, .55), (.58, .35), (.55, -.15), (.2, -.5), (-.3, -.48), (-.5, -.3), (-.42, -.2), (-.15, -.22), (.08, -.05)], 6), .34, f, r=.13); rohr([(-.4, 0, -.38), (-.66, 0, -.4), (-.7, 0, -.7)], .09, f, weich=True)
def darm(x=0, y=0, z=0, s=1, f=R, f2=None):
    with T(x, y, z, s=s): rohr([(-.5, 0, -.55), (-.56, 0, .35), (0, 0, .45), (.56, 0, .35), (.52, 0, -.4), (.1, 0, -.62), (.02, 0, -.85)], .13, f, weich=True); rohr([(-.28, -.06, .15), (.28, -.06, .15), (.28, -.06, -.03), (-.28, -.06, -.03), (-.28, -.06, -.2), (.24, -.06, -.2), (.2, -.06, -.36), (-.3, -.06, -.36)], .085, f2 or f, weich=True)
def niere(x, y, z, s=1, k=1, f=R):
    with T(x, y, z, s=s): platte([(k * a, b) for a, b in weichform([(-.1, .5), (.22, .45), (.38, 0), (.22, -.45), (-.1, -.5), (-.2, -.28), (-.02, 0), (-.2, .28)], 6)], .3, f, r=.12)
def knochen(p, q, r=.12, f="weiss"):
    P, Q = Vector(p), Vector(q); d = (Q - P).normalized(); o = Vector((-d.z, 0, d.x)); stab(p, q, r, f); [kugel(*(M + o * k * r * .85 - d * e * r * .3), r * 1.35, f) for M, e in ((P, 1), (Q, -1)) for k in (-1, 1)]
def schaedel(x=0, y=0, z=0, s=1, f="weiss"):
    with T(x, y, z, s=s): kugel(0, 0, .2, .75, f, (.95, 1, .95)); box(0, -.28, -.45, .82, .75, .5, f, .16); [kugel(k * .3, -.64, .12, .2, "schwarz", (1, .5, 1.1)) for k in (-1, 1)]; platte([(-.09, -.1), (.09, -.1), (0, .1)], .1, "schwarz", 0, -.73, -.2, r=.01); [box(-.24 + .12 * i, -.66, -.5, .1, .06, .22, "weiss" if f != "weiss" else "creme", .03) for i in range(5)]
def skelett(*t, s=1, z=-1.45, f=R, grund="weiss"):
    c = lambda q: f if q in t else grund
    with T(0, 0, z, s=s):
        schaedel(0, 0, 2.72, .42, c("kopf")); [kugel(0, .03, 1.28 + .115 * i, .075, c("wirbel"), (1.15, 1, .75)) for i in range(10)]
        for i in range(5): h = 2.12 - .13 * i; b = (.27, .34, .36, .35, .29)[i]; ring(0, 0, h, b, .034, c("rippe"), "z", rx=8)
        stab((0, -.3, 2.1), (0, -.35, 1.72), .045, c("rippe")); [stab((0, -.18, 2.22), (k * .42, 0, 2.2), .04, grund) for k in (-1, 1)]
        [(kugel(k * .18, 0, 1.24, .19, c("becken"), (1.1, .6, .9)), stab((k * .1, -.05, 1.1), (0, -.08, 1.0), .06, c("becken"))) for k in (-1, 1)]
        for k in (-1, 1): g = c("arme"); knochen((k * .46, 0, 2.14), (k * .57, 0, 1.68), .045, g); knochen((k * .6, 0, 1.56), (k * .68, -.05, 1.16), .04, g); [stab((k * .69, -.05, 1.06), (k * (.62 + .05 * i), -.07, .85), .022, g) for i in range(4)]; knochen((k * .22, 0, 1.12), (k * .22, 0, .74), .055, g); knochen((k * .22, 0, .6), (k * .22, 0, .2), .05, g); kugel(k * .22, -.12, .07, .09, g, (.9, 2, .6))
def muskelarm(bizeps=R, x=0, y=0, z=0, s=1, f=G):
    """Angewinkelter Arm mit Faust."""
    with T(x, y, z, s=s): kugel(-.95, 0, -.25, .38, f); stab((-.95, 0, -.25), (.35, 0, -.45), .25, f, .22); kugel(-.28, 0, -.08, .33, bizeps, (1.3, .9, .85), ry=8); stab((.4, 0, -.45), (.55, 0, .45), .22, f, .15); faust(.5, 0, .78, .55, f)
def faust(x=0, y=0, z=0, s=1, f=G): 
    with T(x, y, z, s=s): box(0, 0, 0, .95, .7, .85, f, .22); [stab((-.33 + .22 * i, -.38, .22), (-.33 + .22 * i, -.4, -.12), .125, f) for i in range(4)]; stab((-.45, -.38, -.28), (.12, -.52, -.24), .13, f); zyl(0, 0, -.62, .3, .5, f)
def zahn(x=0, y=0, z=0, s=1, f="weiss", loch=False):
    with T(x, y, z, s=s):
        platte(weichform([(-.62, .55), (-.4, .82), (-.1, .7), (.1, .7), (.4, .82), (.62, .55), (.55, 0), (.42, -.9), (.27, -.9), (.12, -.2), (-.12, -.2), (-.27, -.9), (-.42, -.9), (-.55, 0)], 6), .7, f, r=.24)
def blutstropfen(x=0, y=0, z=0, s=1, f=R): haut(lambda u, v: (lambda r: (x + s * r * math.cos(6.283 * u), y + s * r * math.sin(6.283 * u), z + s * (1.0 - 1.8 * v)))(.55 * math.sin(math.pi * v ** 1.55) ** .85 + .001), f, 48, 40, .02)
