from verkehr import *
from w_e7restaurant import laden
from w_s1stadt import tuete_, wagen_, fenster, stern
from w_s3bank import coin, schein, qr, stapel_, karte
from w_e5kochen import haken
from w_m7kleidung import T_
from w_m5gefuehle import daumen
from w_e2gemuese import apfel, orange_, banane, tomate, moehre
from w_e4getraenke import dose
from w_e3vorrat import milchtuete
def shirt(x, y, z, s=1, f=R):
    with T(x, y, z, s=s): platte(T_, .22, f, r=.08)
def kasse(x=0, y=0, z=0, s=1):
    with T(x, y, z, s=s): box(0, 0, .25, 1.5, 1.1, .5, "dgrau", .06); box(0, -.55, .25, 1.35, .06, .34, "stahl", .02); platte([(-.55, 0), (.45, 0), (.45, .35), (-.2, .7), (-.55, .7)], 1.2, R, 0, .05, .5, rz=90, r=.05); [box(-.35 + .23 * i, -.32 + .17 * j, .8 + .17 * j * .95, .16, .12, .09, "weiss" if i < 3 else "gelb", .02, rx=43) for i in range(4) for j in range(3)]; box(0, .45, 1.45, 1.0, .12, .42, "schwarz", .04); text("88,00", .25, "leucht:gruen", 0, .37, 1.45, d=.01)
@w("商店", 16, 10)
def _(): laden(lambda: tuete_(0, -.05, 1.5, .55))
@w("逛街", 16, 10)
def _(): 
    with blass(): 
        with T(.0, .8, .85): laden(lambda: None)
    mensch(-.45, -.4, 0, rz=20, hemd=R, rock=R, bein=((-.05, -.15), (.05, .15)), **FRAU); tuete_(-.95, -.65, .42, .4, "gelb"); tuete_(.05, -.65, .42, .4, "blau")
@w("市场", 18, 14)
def _(): stand((("orange", orange_), (R, apfel), ("gruen", None)))
def stand(ware):
    [stab((x, y, 0), (x, y, 1.9), .05, "holz") for x in (-1.15, 1.15) for y in (-.35, .5)]; [platte([(-1.35 + .3 * i, 0), (-1.05 + .3 * i, 0), (-1.05 + .3 * i, 1.15), (-1.35 + .3 * i, 1.15)], .06, R if i % 2 else "weiss", 0, -.6, 1.75, rx=18, r=.01) for i in range(9)]; box(0, 0, .45, 2.4, .8, .1, "holz", .02)
    for i, (f, _w) in enumerate(ware):
        with T(-.78 + .78 * i, -.05, .62, rx=22): box(0, 0, 0, .72, .75, .2, "hholz", .02); [kugel(-.24 + .16 * a + .08 * (b % 2), -.26 + .15 * b, .14 + .03 * ((a + b) % 2), .1, f) for a in range(4) for b in range(4)]
@w("书店", 14, 10)
def _():
    from w_s1stadt import buch_auf
    laden(lambda: buch_auf(0, -.1, 1.72, .62, 66), R); box(-.45, -.12, -.5, 1.0, .2, .06, "holz", .02)
    [box(-.84 + .13 * i, -.14, -.47 + h / 2, .11, .16, h, f, .01) for i, (h, f) in enumerate(((.42, R), (.36, "blau"), (.44, "gelb"), (.38, "gruen"), (.42, "blau"), (.35, R), (.43, "gruen")))]
@w("服装店", 16, 10)
def _(): laden(lambda: shirt(0, -.05, 1.72, .7), "#d84f8f")
@w("鞋店", 16, 10)
def _():
    from w_m8accessoires import halb, schnuere
    def f():
        with T(0, -.05, 1.5, s=.68): halb(R, "weiss"); schnuere()
    laden(f, "orange")
@w("花店", 16, 10)
def _(): laden(lambda: [bluete(x, -.1, z, 1.1, f, "gelb", 6, rx=80) for x, z, f in ((-.5, 1.55, "rosa"), (0, 1.75, R), (.5, 1.55, "lila"))], "gruen"); [(topf(x, -.35, -.85, .32), blume(x, -.35, -.65, .4, f, .55)) for x, f in ((-1.3, "gelb"), (1.3, "rosa"))]
def schere(x, y, z, s=1, ry=0, auf_=22):
    with T(x, y, z, ry=ry, s=s):
        for k in (-1, 1):
            with T(0, k * .03, 0, ry=k * auf_): platte([(-.09, -.1), (.07, -.1), (.02, 1.15), (-.03, 1.15)], .05, "metall", r=.01); stab((0, 0, -.1), (0, 0, -.35), .055, R); ring(k * -.08, 0, -.6, .22, .06, R, "y")
        zyl(0, 0, 0, .06, .16, "dgrau", "y")
@w("理发店", 16, 10)
def _():
    laden(lambda: schere(0, -.1, 1.75, .55, 0), "tuerkis"); zyl(1.4, -.25, -.1, .13, .9, "weiss"); [haut(lambda u, v, i=i: (1.4 + .14 * math.sin(v * 9 + i * 2.09 + u * .9), -.25 - .14 * math.cos(v * 9 + i * 2.09 + u * .9), -.52 + .84 * v), f, 4, 30, .01) for i, f in enumerate((R, "blau"))]; [kugel(1.4, -.25, z, .16, "metall", (1, 1, .6)) for z in (.36, -.56)]; stab((1.4, -.25, -.6), (1.4, -.25, -.85), .05, "stahl")
@w("水果店", 16, 10)
def _(): laden(lambda: (apfel(-.35, -.05, 1.55, .42), banane(.4, -.05, 1.55, .45)), "gruen"); [(box(x, -.4, -.68, .55, .35, .25, "hholz", .02), [kugel(x - .16 + .16 * i, -.42 + .0, -.52, .1, f) for i in range(3)]) for x, f in ((-1.35, "orange"), (1.35, R))]
@w("眼镜店", 16, 10)
def _():
    from w_m8accessoires import brille
    def f():
        with T(0, -.05, 1.62, s=.62): brille("#bfe6ff", R, .1)
    laden(f, "blau")
@w("百货商店", 18, 12)
def _():
    box(0, .4, 1.25, 2.6, .9, 2.5, "creme", .04); [box(0, -.03, z, 2.62, .12, .1, "gold", .02) for z in (.85, 1.55)]; fenster(-1.25, 1.25, .95, 1.5, 4, 1, -.06); [platte([(-.55 + .22 * j, 0), (-.33 + .22 * j, 0), (-.33 + .22 * j, -.4), (-.55 + .22 * j, -.4)], .05, R if j % 2 else "weiss", x, -.1, .82, rx=50, r=.005) for x in (-.72, .82) for j in range(5)]; [box(x, -.06, .35, .95, .05, .55, "leucht:#fff0c0", .02) for x in (-.75, .75)]
    shirt(-.8, -.1, 1.95, .38, "blau"); tuete_(0, -.12, 1.9, .38); schuh_(.8, -.12, 1.85, .38); box(0, .4, 2.55, 2.75, 1.0, .12, R, .03)
def schuh_(x, y, z, s):
    from w_m8accessoires import halb
    with T(x, y, z, s=s): halb("gelb", "weiss")
@w("网店", 16, 12)
def _():
    laptop(0, 0, 0, 1.6, schirm="weiss")
    with T(0, .592, .08, rx=-14, s=1.6):
        n = 8; [platte([(-.55 + 1.1 / n * i, 0), (-.55 + 1.1 / n * (i + 1), 0), (-.55 + 1.1 / n * (i + 1), -.24), (-.55 + 1.1 / n * i, -.24)], .035, R if i % 2 == 0 else "weiss", 0, -.04, .76, rx=52, r=.006) for i in range(n)]
        for i, x in enumerate((-.32, 0, .32)): box(x, -.045, .3, .28, .02, .4, "#cfe6f7", .01)
        shirt(-.32, -.08, .35, .105, "blau"); tuete_(0, -.08, .31, .17, "gelb"); zyl(.31, -.09, .33, .065, .15, "gruen"); ring(.385, -.09, .33, .04, .014, "gruen", "y"); [box(x, -.065, .15, .2, .02, .06, R, .01) for x in (-.32, 0, .32)]
        platte([(0, 0), (0, -.24), (.055, -.19), (.09, -.27), (.13, -.25), (.095, -.175), (.165, -.17)], .03, "schwarz", .38, -.14, .3, r=.004)
@w("超市", 18, 12)
def _(): box(0, .4, .7, 3.0, .9, 1.4, "weiss", .04); box(0, .3, 1.5, 3.2, 1.1, .4, R, .05); text("SUPERMARKT", .3, "weiss", 0, -.27, 1.5, d=.02); box(0, -.07, .5, 2.6, .05, .85, "#a9dcfa", .02); [box(x, -.1, .5, .05, .04, .85, "weiss", .005) for x in (-.7, 0, .7)]; wagen_(1.2, -.8, 0, .55)
@w("购物车", 26, 16)
def _(): wagen_(0, 0, 0)
@w("购物袋", 18, 12)
def _(): tuete_(0, 0, 0, 1.2)
@w("收银台", 24, 20)
def _(): box(0, .1, .4, 2.8, .9, .8, "hgrau", .05); box(-.55, .0, .83, 1.6, .6, .05, "schwarz", .02); milchtuete(-1.05, 0, 1.12, .25); apfel(-.65, -.05, .98, .16); dose(-.25, .05, 1.04, .22); kasse(.95, .1, .8, .5); 
@w("货架", 20, 12)
def _():
    box(0, .3, 1.1, 2.3, .08, 2.2, R, .02); [box(k * 1.15, 0, 1.1, .08, .7, 2.2, R, .02) for k in (-1, 1)]; [box(0, 0, z, 2.3, .65, .07, R, .02) for z in (.1, .8, 1.5)]
    [box(-.9 + .3 * i, -.05, .33, .24, .3, .38, ("gelb", "blau", "gruen")[i % 3], .02) for i in range(7)]; [dose(-.9 + .26 * i, -.05, 1.03, .24, ("orange", "tuerkis")[i % 2]) for i in range(8)]; [zyl(-.9 + .3 * i, -.05, 1.68, .11, .3, ("lila", "gelb", "rosa")[i % 3]) for i in range(7)]
@w("排队", 14, 16)
def _(): [mensch(-1.5 + .72 * i, 0, 0, rz=80, s=.82, hemd=f, **t) for i, (f, t) in enumerate(((R, MANN), ("gelb", FRAU), ("blau", MANN), ("gruen", FRAU)))]; box(1.6, .1, .45, .7, .9, .9, "grau", .05); kasse(1.6, .1, .9, .35)
@w("冷冻食品", 18, 14)
def _(): 
    box(-.3, .1, 0, 1.6, .5, 1.1, "blau", .05); [fisch_s(-.65 + .55 * i, -.2, -.1 - .2 * (i % 2), .3) for i in range(2)]; schnee(.15, -.2, .25, .3); [box(x, -.5, z, .32, .32, .32, "#bfe6ff", .05, rz=r) for x, z, r in ((.75, -.4, 15), (1.1, -.42, -20), (.9, -.12, 40))]
def fisch_s(x, y, z, s): from essen import fisch; fisch(x, y, z, s, "orange", "#ffe0b0", "#d9701a")
def schnee(x, y, z, r, f="weiss"): [(stab((x - r * math.cos(a), y, z - r * math.sin(a)), (x + r * math.cos(a), y, z + r * math.sin(a)), r * .09, f), [stab((x + k * r * .62 * math.cos(a), y, z + k * r * .62 * math.sin(a)), (x + k * r * .62 * math.cos(a) + r * .28 * math.cos(a + j * 1.0 + (0 if k > 0 else math.pi)), y, z + k * r * .62 * math.sin(a) + r * .28 * math.sin(a + j * 1.0 + (0 if k > 0 else math.pi))), r * .07, f) for k in (-1, 1) for j in (-1, 1)]) for a in (0, math.pi / 3, 2 * math.pi / 3)]
@w("保质期", 18, 12)
def _():
    milchtuete(-.55, .1, 0, 1); box(.75, -.3, -.15, 1.1, .12, 1.1, "weiss", .05); box(.75, -.36, .3, 1.1, .06, .24, R, .03); [box(.42 + .22 * i, -.37, .02 - .2 * j, .13, .03, .11, R if (i, j) == (2, 1) else "grau", .01) for i in range(4) for j in range(3)]; [stab((.45 + .6 * i, -.33, .42), (.45 + .6 * i, -.33, .58), .04, "stahl") for i in range(2)]
@w("小卖部", 18, 14)
def _():
    box(0, .3, .7, 1.7, 1.0, 1.4, "blau", .05); box(0, -.2, .95, 1.3, .06, .7, "#1d2740", .02); mensch_h(0, -.1, .75, .6); box(0, -.35, .58, 1.6, .4, .08, "holz", .02); [platte([(-.9 + .3 * i, 0), (-.6 + .3 * i, 0), (-.6 + .3 * i, -.5), (-.9 + .3 * i, -.5)], .06, R if i % 2 else "weiss", 0, -.22, 1.42, rx=50, r=.01) for i in range(6)]; box(0, .3, 1.48, 1.9, 1.2, .1, R, .03); [box(-.6 + .28 * i, -.56, .2, .24, .03, .34, f, .01) for i, f in enumerate(("gelb", "weiss", "rosa", "gruen", "orange"))]; dose(.6, -.4, .75, .15)
def mensch_h(x, y, z, s):
    with T(x, y, z, s=s): kopf(0, 0, .4, .3, stil="kurz"); platte([(-.36, -.35), (.36, -.35), (.28, .1), (-.28, .1)], .2, "gelb", r=.06)
@w("香烟", 18, 14)
def _(): 
    box(-.3, 0, 0, .95, .5, 1.35, R, .04); box(-.3, 0, -.25, .97, .52, .5, "weiss", .02); [zyl(-.6 + .15 * i, -.05, .72 + .1 * (i % 2 + (i == 2)), .06, .3, "orange") for i in range(5)]
    with T(.75, -.35, -.35, ry=65): zyl(0, 0, .15, .08, .85, "weiss"); zyl(0, 0, -.4, .082, .3, "orange"); zyl(0, 0, .6, .078, .07, "leucht:rot")
    dampf(1.25, -.35, -.05, .6)
@w("打火机", 14, 10)
def _(): box(0, 0, -.35, .62, .32, 1.25, R, .12); box(0, 0, .38, .56, .3, .24, "metall", .03); zyl(.15, 0, .56, .11, .16, "dgrau", "y"); box(-.2, 0, .55, .2, .22, .12, "schwarz", .03); feuer(-.08 + .0, 0, .62, .85)
@w("彩票", 14, 14)
def _(): 
    box(-.2, .1, .05, 1.5, .06, 1.7, "gelb", .02); box(-.2, .06, .68, 1.5, .04, .34, R, .01); text("LOTTO", .27, "weiss", -.2, .03, .68, d=.01); [(box(-.72 + .26 * i, .06, .3 - .26 * j, .2, .03, .2, "weiss", .01)) for i in range(5) for j in range(4)]; [text("x", .22, R, -.72 + .26 * i, .03, .32 - .26 * j, d=.01) for i, j in ((0, 0), (3, 1), (1, 2), (4, 3), (2, 0))]
    [(kugel(x, -.6, z, .25, f), text(t, .22, "weiss", x, -.86, z, d=.01)) for x, z, f, t in ((.55, -.65, R, "7"), (1.05, -.6, "blau", "23"), (.8, -.2, "gruen", "8"))]
@w("口香糖", 8, 8)
def _():
    kopf(.25, .5, .75, .95, mund="", brauen="hoch"); kugel(.25, -.75, .28, .46, "rosa"); kugel(.1, -1.13, .45, .07, "weiss")
    with T(-.2, -.9, -.5, rz=8):
        box(0, 0, 0, 1.75, .3, .58, R, .05); box(-.02, -.15, 0, 1.3, .05, .4, "weiss", .02); text("GUM", .36, R, -.02, -.19, 0, d=.015)
        [box(.95 + .16 * i, -.08 + .09 * i, .0, .6, .05, .42 - .03 * i, f, .015) for i, f in enumerate(("rosa", "metall"))]
@w("明信片", 14, 12)
def _(): 
    with T(ry=-8): box(0, 0, 0, 1.9, .06, 1.25, "weiss", .02); box(-.45, -.03, .02, .85, .04, 1.05, "#8fd0ff", .01); box(-.45, -.05, -.32, .85, .03, .38, "#f0d9a0", .01); box(-.45, -.045, -.1, .85, .03, .2, "wasser", .01); zyl(-.65, -.06, .32, .11, .03, "gelb", "y"); rohr([(-.25, -.07, -.3), (-.22, -.07, .1)], .025, "braun"); [stab((-.22, -.07, .12), (-.22 + .18 * math.cos(a), -.07, .12 + .14 * math.sin(a)), .03, "gruen") for a in (.3, 1.2, 2.2, 3.0)]; box(.02, -.035, 0, .015, .02, 1.05, "grau", .002); box(.72, -.04, .38, .28, .03, .34, R, .01); [stab((.2, -.04, -.0 - .17 * i), (.8, -.04, -.0 - .17 * i), .015, "dgrau") for i in range(3)]
def haendler(l_kauft):
    """Käufer links, Verkäufer rechts mit Theke; der Gemeinte ist farbig."""
    k = lambda: mensch(-1.05, -.05, 0, hemd=R, re=(.5, -.42, 1.1), **MANN); v = lambda: (box(.75, -.3, .42, .95, .55, .84, "gelb" if not l_kauft else "grau", .04), mensch(.95, .25, .12, hemd=R, li=(-.45, -.45, 1.15), **FRAU))
    if l_kauft: k(); 
    else: v()
    with blass(): v() if l_kauft else k()
@w("买", 8, 8, 1)
def _():
    from w_s3bank import gegenueber
    gegenueber(lambda: shirt(0, -.42, 1.2, .4, "blau"), True, pf=-1)
    with blass(): box(.33, .12, .42, .42, .6, .84, "grau", .04)
@w("卖", 8, 8, 1)
def _():
    from w_s3bank import gegenueber
    gegenueber(lambda: shirt(0, -.42, 1.2, .4, "blau"), False, pf=-1); box(.33, .12, .42, .42, .6, .84, "gelb", .04)
def etikett(z_, f, g=.5, x=0, y=0, z=0, s=1, ry=0):
    with T(x, y, z, 0, ry, 0, s): platte([(-1.0, -.45), (.7, -.45), (1.05, 0), (.7, .45), (-1.0, .45)], .1, f, r=.03); zyl(.72, -.04, 0, .09, .08, "weiss", "y"); text(z_, g, "weiss", -.2, -.07, 0, d=.03); rohr([(.72, 0, 0), (1.15, 0, .2), (1.35, 0, .55)], .025, "creme", weich=True)
@w("价格", 14, 10, 1)
def _(): etikett("9,99", R)
@w("便宜", 14, 10, 1)
def _(): shirt(-.55, .1, .1, .85, "blau"); etikett("1 €", "gruen", .55, .75, -.3, -.2, .6)
@w("贵", 14, 10, 1)
def _(): tuete_tasche(-.55, .1, 0); etikett("9999", R, .5, .8, -.3, -.2, .68)
def tuete_tasche(x, y, z):
    from w_m8accessoires import tasche
    with T(x, y, z, s=.8): tasche("gelb", "gold"); box(0, -.27, .3, .32, .06, .2, "gold", .04); 
    funkel(x - .75, y - .2, z + .75, .2); funkel(x + .55, y - .2, z + .95, .15)
@w("打折", 14, 10, 1)
def _(): platte([((1.05 if i % 2 == 0 else .85) * math.cos(2 * math.pi * i / 32), (1.05 if i % 2 == 0 else .85) * math.sin(2 * math.pi * i / 32)) for i in range(32)], .16, R, r=.02); text("%", 1.1, "weiss", 0, -.1, 0, d=.05)
@w("质量", 14, 10, 1)
def _(): [platte([(k * .1, 0), (k * .55, 0), (k * .8, -1.0), (k * .5, -.85), (k * .3, -1.1)], .06, "blau", 0, .08, -.4, r=.01) for k in (-1, 1)]; zyl(0, 0, .15, .78, .16, "gold", "y"); zyl(0, -.05, .15, .62, .14, "#ffd86a", "y"); stern(0, -.13, .15, .42, R)
@w("顾客", 16, 10)
def _(): mensch(-.45, 0, 0, rz=55, hemd=R, li=(-.2, -.55, 1.1), re=(.2, -.55, 1.1), **FRAU); wagen_(.85, -.25, 0, .85, "stahl")
@w("讲价", 8, 10, 1)
def _():
    mensch(-1.2, 0, 0, rz=62, hemd=R, li=(-.14, -.5, 1.25), mund="o", **MANN); tuete_(-1.55, -.45, .42, .5, "blau")
    [stab((x, .45, 0), (x, .45, 2.35), .045, "holz") for x in (.2, 1.75)]; n = 6; [platte([(.0 + .325 * i, 0), (.325 * (i + 1), 0), (.325 * (i + 1), -.8), (.325 * i, -.8)], .06, "gruen" if i % 2 else "weiss", 0, .4, 2.62, rx=36, r=.01) for i in range(n)]
    mensch(1.15, .2, .0, rz=-55, hemd="gruen", li=(-.3, -.2, .8), re=(.14, -.5, 1.25), mund="schief", brauen="wut", **FRAU)
    box(.95, -.42, .32, 1.5, .55, .64, "holz", .04); [kugel(.42 + .2 * i + .1 * (j % 2), -.55 + .16 * j, .72 + .05 * j, .115, R) for i in range(6) for j in range(3) if i + j % 2 < 6]
    for x, z_, t, f, k in ((-1.0, 2.72, "50?", R, -1), (.95, 3.35, "80!", "dgruen", 1)): box(x, -.3, z_, 1.15, .12, .62, "weiss", .12); platte([(-.13, 0), (.13, 0), (0, -.24)], .1, "weiss", x, -.3, z_ - .28); text(t, .46, f, x, -.38, z_, d=.025)
def ellpfeil_(x, y, z):
    """Rückgabezeichen: Pfeil läuft im Bogen zurück."""
    from w_s3bank import ellpfeil
    with T(x, y, z): ellpfeil(.27, .17, -120, 120, R, .035, .1)
@w("退货", 8, 10, 1)
def _():
    from w_s3bank import gegenueber
    gegenueber(lambda: None, pf=0, x=1.2)
    with blass(): box(.2, .1, .42, 1.15, .62, .84, "grau", .04)
    with T(-.0, .0, .84): k = box(0, 0, .3, .95, .62, .62, "#d2a06a", .02); shirt(.0, .0, .78, .36, "blau"); platte([(-.5, 0), (-.5, .3), (-.42, .3), (-.42, 0)], .5, "#d2a06a", r=.005) if False else None; ellpfeil_(0, -.36, .3)
@w("特价", 14, 10, 1)
def _(): box(0, 0, 0, 2.0, .12, 1.4, "gelb", .05); box(0, -.05, .45, 2.0, .06, .5, R, .03); text("ANGEBOT", .32, "weiss", 0, -.1, .45, d=.02); text("5 €", .55, R, .4, -.08, -.2, d=.03); text("9 €", .32, "dgrau", -.52, -.08, -.2, d=.02); stab((-.85, -.12, -.35), (-.2, -.12, -.05), .035, R)
@w("收据", 16, 14)
def _(): kasse(.1, .3, -.6, .85); platte([(-.3, .9), (.3, .9)] + [(.3 - .1 * i, -.55 if i % 2 else -.47) for i in range(7)], .04, "weiss", -.85, -.55, -.1, r=.005); [stab((-1.05, -.58, .65 - .17 * i), (-.65 - .1 * (i % 2), -.58, .65 - .17 * i), .02, "dgrau") for i in range(5)]; text("88 €", .17, R, -.85, -.58, -.33, d=.01)
