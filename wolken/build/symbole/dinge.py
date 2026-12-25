"""Gemeinsame Gegenstände für Bildung, Kommunikation, Freizeit …: Tafel, Stift, Hut, Lupe, Blase, Pokal …"""
from essen import *
from verkehr import *
from w_e5kochen import haken
from w_s1stadt import stern, tempelbau, fenster, umschlag
from w_s3bank import coin, schein, stapel_, sack_geld

TAFEL = "#2f6b4f"
def tafel(x=0, y=0, z=1.3, b=2.4, h=1.4, f=TAFEL, rahmen="holz"): box(x, y, z, b + .16, .1, h + .16, rahmen, .03); box(x, y - .04, z, b, .08, h, f, .01); box(x, y - .12, z - h / 2 - .06, b * .8, .16, .05, rahmen, .01)
def stift(p, q, r=.07, f="gelb", mine="dgrau", gummi="rosa"):
    """Bleistift von p (Ende) nach q (Spitze)."""
    P, Q = Vector(p), Vector(q); d = (Q - P); l = d.length; e = d / l; n = lambda t: tuple(P + e * t)
    stab(n(0), n(l * .1), r, gummi); stab(n(l * .1), n(l * .15), r * 1.05, "metall"); stab(n(l * .15), n(l * .82), r, f); stab(n(l * .82), n(l * .97), r, "hholz", r * .3); stab(n(l * .95), n(l), r * .32, mine, .005)
def kuli(p, q, r=.07, f="blau"):
    P, Q = Vector(p), Vector(q); d = (Q - P); l = d.length; e = d / l; n = lambda t: tuple(P + e * t)
    stab(n(-l * .06), n(0), r * .5, "metall"); stab(n(0), n(l * .55), r, f); stab(n(l * .54), n(l * .58), r * 1.05, "metall"); stab(n(l * .58), n(l * .85), r, f); stab(n(l * .85), n(l * .98), r * .9, "metall", r * .2)
def doktorhut(x=0, y=0, z=0, s=1, f="schwarz", q="gelb", rz=20):
    with T(x, y, z, rz=rz, s=s): zyl(0, 0, .1, .5, .42, f, r2=.52); box(0, 0, .36, 1.5, 1.5, .08, f, .02, rz=45); kugel(0, 0, .42, .06, q); rohr([(0, 0, .43), (.45, -.35, .43), (.72, -.6, .36), (.74, -.62, .0)], .03, q, weich=True); stab((.74, -.62, .05), (.74, -.62, -.25), .06, q, .09)
def lupe(x=0, y=0, z=0, s=1, f=R, ry=-40, glas_="glas"):
    with T(x, y, z, ry=ry, s=s): ring(0, 0, 0, .55, .08, f, "y"); zyl(0, 0, 0, .5, .05, glas_, "y"); stab((0, 0, -.62), (0, 0, -.8), .06, "metall"); stab((0, 0, -.8), (0, 0, -1.5), .1, f)
def reagenz(x=0, y=0, z=0, s=1, f="gruen", voll=.55, ry=0):
    with T(x, y, z, ry=ry, s=s): rot(rund([(0, -.8), (.14, -.76), (.2, -.62), (.2, .7), (.25, .72), (.25, .77), (.19, .77)]), "klar"); rot(rund([(0, -.75), (.1, -.72), (.155, -.6), (.155, -.75 + 1.5 * voll), (0, -.75 + 1.5 * voll)]), f)
def kolben(x=0, y=0, z=0, s=1, f="blau"):
    with T(x, y, z, s=s): rot([(0, -.6), (.6, -.6), (.66, -.52), (.2, .3), (.2, .7), (.27, .74), (.2, .76), (.15, .7)], "klar"); rot([(0, -.56), (.56, -.56), (.6, -.5), (.38, -.05), (0, -.05)], f); [kugel(a, -.1, b, .06, "weiss") for a, b in ((-.15, .05), (.1, .1))]
def denk(x, y, z, s=1, f="weiss", nach=(-.6, -.75)):
    """Gedankenblase; nach = Richtung der kleinen Kugeln."""
    with T(x, y, z, s=s): [kugel(a, .05, b, r, f, (1, .45, 1)) for a, b, r in ((-.5, 0, .4), (0, .18, .5), (.5, .05, .42), (.1, -.2, .45), (-.3, -.18, .38))]; kugel(nach[0] * .85, .05, nach[1] * .85, .12, f); kugel(nach[0] * 1.15, .05, nach[1] * 1.2, .075, f)
def sprech(x, y, z, b=1.2, h=.7, f="weiss", seite=-1):
    box(x, y, z, b, .14, h, f, .12); platte([(-.12, .06), (.14, .06), (seite * .22, -.24)], .12, f, x + seite * b * .22, y, z - h / 2, r=.02)
def pokal(x=0, y=0, z=0, s=1, f="gold"):
    with T(x, y, z, s=s): rot(rund([(0, .1), (.12, .12), (.45, .5), (.55, 1.1), (.58, 1.12), (.5, 1.1), (0, .9)]), f); stab((0, 0, -.25), (0, 0, .2), .08, f); zyl(0, 0, -.25, .3, .1, f); box(0, 0, -.45, .7, .6, .3, "dbraun", .04); [rohr([(k * .5, 0, 1.0), (k * .85, 0, .95), (k * .8, 0, .55), (k * .35, 0, .4)], .055, f, weich=True) for k in (-1, 1)]
def brett_(x=0, y=0, z=0, s=1, zeilen=4, hk=True, f="braun", ry=0, rz=0):
    """Klemmbrett mit Haken."""
    with T(x, y, z, ry=ry, rz=rz, s=s): box(0, 0, 0, 1.2, .08, 1.6, f, .06); box(0, -.05, -.05, 1.02, .04, 1.35, "weiss", .02); box(0, -.08, .74, .45, .1, .16, "metall", .03); [(stab((-.12, -.08, .4 - .28 * i), (.38, -.08, .4 - .28 * i), .028, "grau"), box(-.34, -.075, .4 - .28 * i, .15, .03, .15, "gruen" if hk else "hgrau", .02)) for i in range(zeilen)]
def haus_schule(x=0, y=0, z=0, s=1, f="#e8734a"):
    with T(x, y, z, s=s): box(0, .4, .65, 3.0, .9, 1.3, f, .04); box(0, .3, 1.1, 1.0, 1.1, 2.1, f, .04); platte([(-.65, 0), (.65, 0), (0, .5)], 1.2, "dbraun", 0, .3, 2.15, r=.03); [box(k * 1.0, .4, 1.36, 1.1, 1.0, .12, "dbraun", .03) for k in (-1, 1)]; uhr(0, -.27, 1.72, .28); [fenster(a, a + .95, .3, 1.15, 2, 2, -.06, "#a9dcfa") for a in (-1.48, .53)]; box(0, -.27, .42, .55, .05, .85, "gruen", .03)
def pult(x=0, y=0, z=0, s=1, f="holz"): 
    with T(x, y, z, s=s): box(0, 0, .72, 1.3, .7, .08, f, .03); box(0, .1, .58, 1.1, .45, .14, "hholz", .02); [stab((a, b, 0), (a, b, .7), .04, "stahl") for a in (-.55, .55) for b in (-.28, .28)]
def glocke(x=0, y=0, z=0, s=1, f="gold"):
    with T(x, y, z, s=s): rot(rund([(0, .75), (.2, .72), (.38, .4), (.45, -.1), (.68, -.4), (.66, -.46), (.4, -.3), (0, -.3)]), f); kugel(0, 0, -.5, .15, "dgrau"); ring(0, 0, .82, .1, .04, f, "y")
def ranzen(x=0, y=0, z=0, s=1, f=R, rz=0):
    with T(x, y, z, rz=rz, s=s): box(0, 0, 0, 1.3, .6, 1.4, f, .22); box(0, -.32, .22, 1.2, .16, .85, "#c9282f" if f == R else f, .1); box(0, -.36, -.42, .9, .2, .5, "#ff6a6e" if f == R else f, .08); [box(k * .32, -.42, -.12, .12, .06, .3, "gelb", .02) for k in (-1, 1)]; rohr([(-.2, 0, .68), (-.18, 0, .9), (.18, 0, .9), (.2, 0, .68)], .05, "dgrau", weich=True)
def treppe_(x=0, y=0, z=0, n=4, b=.5, h=.32, t=.7, f="grau"): [box(x + b * i, y, z + h * (i + 1) / 2, b, t, h * (i + 1), f, .02) for i in range(n)]
def mappe(x=0, y=0, z=0, s=1, f="blau"):
    with T(x, y, z, s=s): platte([(-.8, -.55), (.8, -.55), (.8, .5), (0, .5), (-.12, .65), (-.7, .65), (-.8, .5)], .1, f, 0, .12, 0); box(0, .0, .06, 1.4, .04, 1.05, "weiss", .01, rx=-4); platte([(-.8, -.55), (.8, -.55), (.9, .32), (-.7, .32)], .08, "#5fa8ff" if f == "blau" else f, 0, -.1, 0)
def frage(x, y, z, g=.8, f=R): text("?", g, f, x, y, z, d=.06)
def geld_(x, y, z, s=.45, **k): schein(x, y, z, s, **k)
def bauhelm(x, y, z, r=.44, f="gelb"):
    from w_s5sehenswertes import bauhelm as b; b(x, y, z, r, f)

def handy(x=0, y=0, z=0, s=1, rz=0, ry=0, bild="#a9dcfa", rahmen="schwarz", fn=None):
    """Smartphone, steht; fn() malt auf den Bildschirm (Nullpunkt Mitte, vorn bei y = -.1, Fläche 1.0 x 1.9)."""
    with T(x, y, z, ry=ry, rz=rz, s=s): box(0, 0, 0, 1.15, .14, 2.15, rahmen, .13); box(0, -.05, 0, 1.0, .08, 1.95, bild, .08); box(0, -.09, .88, .28, .03, .07, rahmen, .03); fn and fn()
def rechner_(x=0, y=0, z=0, s=1, fn=None, bild="#a9dcfa", rahmen="schwarz"):
    """Monitor mit Bild; fn() malt (Mitte 0, vorn bei y = -.1, Fläche 2.0 x 1.2)."""
    with T(x, y, z, s=s): box(0, 0, 0, 2.2, .12, 1.4, rahmen, .06); box(0, -.05, 0, 2.05, .05, 1.25, bild, .02); stab((0, .05, -.7), (0, .05, -1.0), .09, "dgrau"); box(0, 0, -1.03, .9, .5, .08, "dgrau", .03); fn and fn()
def seite_(x=0, y=0, z=0, b=1.6, h=1.0, f="weiss", kopf_="blau"): box(x, y, z, b, .05, h, f, .03); box(x, y - .02, z + h / 2 - .09, b, .05, .18, kopf_, .02); [kugel(x - b / 2 + .1 + .11 * i, y - .05, z + h / 2 - .09, .035, c, (1, .5, 1)) for i, c in enumerate((R, "gelb", "gruen"))]
def zeiger(x, y, z, s=1, f="weiss"): platte([(0, 0), (0, -.62), (.14, -.48), (.24, -.72), (.36, -.67), (.26, -.44), (.45, -.44)], .1, f, x, y, z, r=.02) if s == 1 else zeiger_(x, y, z, s, f)
def zeiger_(x, y, z, s, f):
    with T(x, y, z, s=s): zeiger(0, 0, 0, 1, f)
def app(x, y, z, s=1, f=R, fn=None):
    with T(x, y, z, s=s): box(0, 0, 0, 1, .16, 1, f, .2); fn and fn()
def funk(x, y, z, s=1, f="blau", n=3): kugel(x, y, z, .1 * s, f); [rohr([(x + r * s * math.sin(math.radians(a)), y, z + r * s * math.cos(math.radians(a))) for a in range(-45, 46, 15)], .065 * s, f, weich=True) for r in (.34, .6, .86)[:n]]
def papierkorb(x=0, y=0, z=0, s=1, f=R):
    with T(x, y, z, s=s): rot([(0, 0), (.36, 0), (.45, .95), (0, .95)], f, x=0, y=0, z=0); zyl(0, 0, 1.0, .52, .1, f); rohr([(-.14, 0, 1.03), (-.14, 0, 1.16), (.14, 0, 1.16), (.14, 0, 1.03)], .04, f); [stab((.4 * math.sin(a) * .98, -.4 * math.cos(a) * .98, .15), (.46 * math.sin(a), -.46 * math.cos(a), .8), .025, "weiss") for a in (-.55, 0, .55)]
def zeitung(x=0, y=0, z=0, s=1, ry=0, titel="NEWS"):
    with T(x, y, z, ry=ry, s=s): [box(.03 * i, .05 * i, -.02 * i, 1.6, .05, 2.0, "weiss" if i == 0 else "hgrau", .01) for i in range(2)]; text(titel, .42, R, 0, -.05, .72, d=.01); stab((-.7, -.03, .5), (.7, -.03, .5), .012, "schwarz"); box(-.35, -.03, .1, .7, .03, .6, "hblau", .01); [stab((.1, -.03, .34 - .13 * i), (.7, -.03, .34 - .13 * i), .02, "grau") for i in range(5)]; [stab((-.7, -.03, -.35 - .13 * i), (.7 - .3 * (i == 4), -.03, -.35 - .13 * i), .02, "grau") for i in range(5)]
