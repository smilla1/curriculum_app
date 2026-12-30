from sport import *
from mehr import *
SCHUSS = dict(K=(-.1, 1.68), S=(-.12, 1.12), H=(0, .64), A=(((-.4, .95), (-.65, .9)), ((.2, .95), (.42, 1.15))), B=(((.36, .55), (.72, .42)), ((-.08, .34), (-.15, .08))), hose="weiss")
@w("足球", 14, 10)
def _(): fussball()
@w("队", 14, 12, 1)
def _(): [mensch(x, y, z, hemd=R, hose="weiss", s=.85, **{**MANN, "stil": st}) for x, y, z, st in ((-1.2, .5, .3, "kurz"), (-.4, .5, .3, "igel"), (.4, .5, .3, "kurz"), (1.2, .5, .3, "igel"), (-.8, -.2, 0, "igel"), (0, -.2, 0, "kurz"), (.8, -.2, 0, "kurz"))]; fussball(0, -.75, .22, .22)
@w("踢球", 12, 10)
def _(): from runde3 import ath; ath(-.35, lean=-14, arme=((-62, -30), (62, 100)), beine=((62, 48, -18), (-6, -14)), hemd=R); fussball(1.05, -.15, .62, .27)
@w("足球场", 24, 34)
def _(): 
    feld(3.6, 2.2); linie([(0, -.98), (0, .98)]); ring(0, 0, .005, .35, .018, "weiss"); [linie([(k * 1.68, -.5), (k * 1.2, -.5), (k * 1.2, .5), (k * 1.68, .5)]) for k in (-1, 1)]; [rohr([(k * 1.68, -.3, 0), (k * 1.68, -.3, .3), (k * 1.68, .3, .3), (k * 1.68, .3, 0)], .03, "weiss") for k in (-1, 1)]; fussball(.25, -.3, .1, .1)
@w("球门", 16, 14)
def _(): tor(f=R)
@w("进球", 16, 14, 1)
def _(): from runde3 import stand; tor(0, .2, 0, 1); fussball(.45, .55, .85, .26, rx=0); stand("1:0", R, .85, 0, .2, 2.05, .13)
@w("守门员", 14, 12)
def _(): 
    with blass(): tor(0, .7, 0, 1.05)
    mensch(-.1, 0, 0, hemd="gruen", hose="schwarz", li=(-.55, -.25, 1.5), re=(.6, -.25, 1.75), **MANN); [kugel(*p, .16, "orange") for p in ((-.65, -.25, 1.5), (.5, -.25, 1.75))]; fussball(.95, -.3, 1.95, .27)
@w("前锋", 12, 10)
def _(): figur(-.4, 0, 0, hose="weiss", **LAUF); fussball(.55, -.2, .24, .24)
@w("点球", 14, 22, 1)
def _(): gras_(3.0, 2.4); tor(0, .9, 0, .95); zyl(0, -.55, .01, .1, .02, "weiss"); fussball(0, -.6, .25, .23); linie([(-1.1, .9), (-1.1, .2), (1.1, .2), (1.1, .9)])
@w("红牌", 14, 10)
def _(): box(.1, 0, .75, .95, .06, 1.4, R, .06, ry=8); hand(-.05, .02, -.35, s=1, aermel="schwarz")
@w("裁判", 14, 10)
def _(): mensch(0, 0, 0, hemd="schwarz", hose="schwarz", re=(.5, -.2, 1.85), li=(-.12, -.5, 1.35), **MANN); box(.52, -.22, 2.12, .3, .03, .42, "gelb", .02); pfeife(-.02, -.5, 1.47, .28)
def pfeife(x, y, z, s=1, f="gelb"):
    with T(x, y, z, s=s): zyl(0, 0, 0, .5, .45, f, "y"); box(.6, 0, .32, 1.1, .4, .34, f, .06); box(.32, 0, .5, .3, .42, .06, "schwarz", .01); ring(-.55, 0, .1, .12, .04, "metall", "y")
@w("世界杯", 14, 10, 1)
def _(): 
    rot(rund([(0, -.95), (.42, -.95), (.44, -.75), (.24, -.45), (.2, -.1), (.42, .3), (0, .35)]), "gold"); [zyl(0, 0, z, .45, .1, "dgruen") for z in (-.82, -.62)]; kugel(0, 0, .62, .48, "gold"); [ring(0, 0, .62, .485, .02, "#d99a1e", "x", rz=a) for a in (30, 90, 150)]; ring(0, 0, .62, .485, .02, "#d99a1e")
    fussball(.8, -.5, -.65, .33)
@w("手球", 14, 10)
def _(): from runde3 import ath; p = ath(-.2, lean=-8, arme=((-108, -176, .12, .06), (84, 98)), beine=((-30, -48), (42, 4)), hemd=R, blick=60, neig=8); h = p["hand_v"]; handball_(h.x - .03, h.y - .02, h.z + .27, .25)
@w("传球", 10, 8, 1)
def _():
    from w_s3bank import ellpfeil
    mensch(-1.15, 0, 0, rz=62, hemd=R, hose="weiss", li=(-.2, -.5, 1.35), re=(.2, -.5, 1.35), **MANN); mensch(1.15, 0, 0, rz=-62, hemd=R, hose="weiss", li=(-.2, -.5, 1.35), re=(.2, -.5, 1.35), **{**MANN, "stil": "igel"})
    handball_(-.1, -.3, 1.5, .24); ellpfeil(.62, .35, 155, 15, "gelb", .05, .17, -.3, 1.72)
@w("射门", 14, 12, 1)
def _(): from runde3 import ath; tor(1.55, .7, 0, 1.2); fussball(1.45, -.1, .8, .36); pfeil((-.12, -.15, .42), (.98, -.15, .7), R, .07, .22); ath(-1.1, -.1, 0, .95, lean=-14, arme=((-62, -30), (62, 100)), beine=((62, 48, -18), (-6, -14)), hemd=R)
@w("防守", 14, 10, 1)
def _(): platte(weichform([(-.8, .9), (0, 1.1), (.8, .9), (.75, .0), (.45, -.6), (0, -.95), (-.45, -.6), (-.75, 0)]), .22, "blau", r=.06); platte([(a * .82, b * .82 + .02) for a, b in weichform([(-.8, .9), (0, 1.1), (.8, .9), (.75, .0), (.45, -.6), (0, -.95), (-.45, -.6), (-.75, 0)])], .1, "hblau", 0, -.1, 0, r=.02); fussball(0, -.35, .1, .45)
@w("排球", 14, 10)
def _(): volleyball()
def vnetz(b=2.4, h0=1.0, h1=1.7, y=0): netz_(0, h0, h1, b, 16, 5, y); [stab((k * b / 2, y, 0), (k * b / 2, y, h1 + .05), .05, "stahl") for k in (-1, 1)]; [stab((-b / 2, y, h), (b / 2, y, h), .035, "weiss") for h in (h0, h1)]
@w("沙滩排球", 20, 16)
def _(): box(0, 0, -.06, 3.0, 1.9, .12, "#f0d28a", .04); vnetz(2.5, .85, 1.45); volleyball(.35, -.45, 1.85, .24); sonne_k(-1.0, .5, 2.05, .3); [kugel(x, -.7, .05, .12, "#e8c474", (1.5, 1, .5)) for x in (-1, .3, 1.0)]
def sonne_k(x, y, z, r): kugel(x, y, z, r * .62, "leucht:gelb"); [stab((x + r * .8 * math.cos(a), y, z + r * .8 * math.sin(a)), (x + r * 1.1 * math.cos(a), y, z + r * 1.1 * math.sin(a)), r * .09, "gelb") for a in [math.pi / 4 * i for i in range(8)]]
@w("球网", 16, 10)
def _(): netz_(0, .75, 1.75, 2.8, 18, 7, 0, "weiss", .018); [stab((k * 1.4, 0, 0), (k * 1.4, 0, 1.85), .06, "dgrau") for k in (-1, 1)]; [stab((-1.4, 0, h), (1.4, 0, h), .05, R) for h in (.75, 1.75)]
@w("发球", 14, 10, 1)
def _():
    from runde3 import ath
    p = ath(-.3, lean=-6, arme=((-118, 176, .16, .06), (108, 126)), beine=((-24, -36), (24, 6)), hemd=R, blick=60, neig=6); h = p["hand_h"]; volleyball(h.x + .22, 0, h.z + .3, .24); pfeil((h.x + .55, 0, h.z + .38), (h.x + 1.15, 0, h.z + .28), "gelb", .05, .18)
@w("扣球", 14, 10, 1)
def _():
    from runde3 import ath
    with blass(): vnetz_s(1.0)
    p = ath(-.5, -.1, 1.12, frei=True, lean=8, arme=((122, 142, .12, .02), (58, 92)), beine=((-6, -62), (-24, -92)), hemd=R, blick=60); h = p["hand_v"]; volleyball(h.x + .2, h.y, h.z + .22, .23); pfeil((h.x + .52, h.y, h.z + .2), (1.75, h.y, 2.02), R, .06, .2)
def vnetz_s(x): netz_(x, .95, 1.75, 1.0, 7, 6, 0, "grau", .014, "y"); [stab((x, k * .5, 0), (x, k * .5, 1.8), .045, "grau") for k in (-1, 1)]
@w("篮球", 14, 10)
def _(): basketball()
def korb(x=0, y=0, z=0, s=1, ringf=R, brett="weiss", pfosten=False):
    with T(x, y, z, s=s):
        box(0, .5, .55, 1.7, .08, 1.15, brett, .03); [stab(p, q, .025, R) for p, q in (((-.3, .44, .2), (.3, .44, .2)), ((-.3, .44, .65), (.3, .44, .65)), ((-.3, .44, .2), (-.3, .44, .65)), ((.3, .44, .2), (.3, .44, .65)))]; ring(0, 0, .15, .42, .04, ringf); box(0, .45, .15, .2, .12, .1, ringf, .02)
        for i in range(12):
            for k in (-1, 1): rohr([((.42 - .17 * t) * math.cos(a + k * .26 * 2 * t), (.42 - .17 * t) * math.sin(a + k * .26 * 2 * t), .15 - .62 * t) for a in [2 * math.pi * i / 12] for t in (0, .33, .66, 1)], .012, "weiss")
        pfosten and stab((0, .75, -1.9), (0, .75, .4), .08, "dgrau"); pfosten and stab((0, .75, .4), (0, .5, .5), .07, "dgrau")
@w("篮筐", 22, 14)
def _(): korb()
@w("投篮", 16, 10, 1)
def _():
    from runde3 import ath
    p = ath(-.85, lean=2, arme=((112, 160, .06, -.12), (112, 160, .06, -.12)), beine=((10, -8), (-8, -22)), hemd=R, blick=72, neig=-6); h = p["hand_v"]; basketball(h.x + .1, 0, h.z + .24, .23)
    with T(1.0, .1, 1.95, rz=-50, s=.72): korb3()
    rohr([(h.x + .3, 0, h.z + .6), (h.x + .72, 0, h.z + .86), (.82, 0, h.z + .7)], .045, "gelb", weich=True); pfeil((.78, 0, h.z + .74), (.98, 0, h.z + .42), "gelb", .045, .16)
def korb3():
    """Korb mit Brett und geknüpftem Netz: Rauten, die nach unten enger werden und mit den Maschen am Ring hängen."""
    box(0, .62, .6, 1.7, .08, 1.15, "weiss", .03); [stab(p, q, .025, R) for p, q in (((-.3, .56, .25), (.3, .56, .25)), ((-.3, .56, .7), (.3, .56, .7)), ((-.3, .56, .25), (-.3, .56, .7)), ((.3, .56, .25), (.3, .56, .7)))]; ring(0, 0, .15, .44, .04, R); box(0, .52, .15, .22, .16, .1, R, .02)
    n = 10; r = lambda t: .44 - .2 * t ** .8 + .03 * t * t; g = lambda i, t: ((r(t)) * math.cos(6.2832 * i / n), r(t) * math.sin(6.2832 * i / n), .13 - .72 * t)
    for i in range(n):
        for k in (-1, 1): rohr([g(i + k * .5 * t * 5, t) for t in [j / 15 for j in range(16)]], .017, "weiss", weich=True)
    for j in range(1, 6): [kugel(*g(i + .5 * j, j / 5), .03, "weiss") for i in range(n)]
    stab((0, .85, -2.3), (0, .85, .5), .09, "dgrau"); stab((0, .85, .5), (0, .64, .6), .08, "dgrau")
@w("运球", 14, 10, 1)
def _(): from runde3 import ath; p = ath(-.3, lean=20, arme=((30, 62), (-34, 24)), beine=((46, -22), (-18, -56)), hemd=R, neig=-8); h = p["hand_v"]; basketball(h.x + .1, h.y - .05, .3, .26); pfeil((h.x + .55, h.y, .8), (h.x + .55, h.y, .15), "gelb", .05, .16)
@w("篮板球", 16, 10, 1)
def _(): korb(0, .4, 1.9, .75); mensch(0, -.35, .25, hemd=R, hose="weiss", li=(-.3, -.15, 1.95), re=(.35, -.15, 1.95), s=.9, bein=((-.08, .15), (.08, .15)), **MANN); basketball(.02, -.55, 2.25, .24)
@w("棒球", 14, 10)
def _(): baseball(.65, -.5, -.35, .42); stab((-.95, .1, -.95), (-.45, .05, -.25), .075, "schwarz", .085); stab((-.45, .05, -.25), (.55, 0, 1.15), .085, "holz", .2); kugel(-.99, .1, -1.0, .11, "schwarz")
@w("橄榄球", 14, 10)
def _(): 
    with T(ry=-28): kugel(0, 0, 0, 1, "#a5522f", (1.25, .72, .72)); [ring(k * .78, 0, 0, .575, .035, "weiss", "x") for k in (-1, 1)]; stab((-.32, -.73, .12), (.32, -.73, .12), .03, "weiss"); [stab((-.24 + .16 * i, -.72, .02), (-.24 + .16 * i, -.71, .22), .03, "weiss") for i in range(4)]
@w("冰球", 10, 12)
def _(): from runde3 import eisschlaeger; eisschlaeger(.42, .1, 0, 1, 1); eisschlaeger(-.42, -.12, 0, 1, -1); puck(-.02, -.75, -.06, .3)
def puck(x, y, z, r): zyl(x, y, z, r, r * .55, "schwarz")
@w("保龄球", 14, 12)
def _(): [kegel(x, y, 0, .9) for x, y in ((0, .0), (-.38, .45), (.38, .45))]; kugel(.75, -.7, .42, .42, R); [kugel(.68 + a, -1.09, .55 + b, .05, "schwarz") for a, b in ((0, .08), (.12, .1), (.05, -.05))]
def kegel(x, y, z, s=1, rx=0, ry=0):
    with T(x, y, z, rx, ry, s=s): rot(rund([(0, 0), (.16, 0), (.27, .4), (.24, .75), (.1, 1.1), (.11, 1.25), (.17, 1.45), (.12, 1.62), (0, 1.66)]), "weiss"); [ring(0, 0, h, .108, .025, R) for h in (1.08, 1.17)]
@w("台球", 16, 34)
def _(): 
    box(0, 0, 0, 2.6, 1.6, .1, "dgruen", .01); [box(0, k * .87, .06, 2.9, .16, .26, "dbraun", .04) for k in (-1, 1)]; [box(k * 1.37, 0, .06, .16, 1.6, .26, "dbraun", .04) for k in (-1, 1)]; [zyl(a, b, .1, .13, .22, "schwarz") for a in (-1.24, 0, 1.24) for b in (-.76, .76)]
    F_ = ("gelb", "blau", R, "lila", "orange", "gruen", "schwarz", "gelb", R, "blau"); n = 0
    for i in range(4):
        for j in range(i + 1): kugel(.35 + .2 * i, -.11 * i + .22 * j, .17, .115, F_[n]); n += 1
    kugel(-.45, 0, .17, .115, "weiss"); stab((-1.9, -.45, .5), (-.6, -.05, .2), .045, "holz", .02)
@w("水球", 14, 16)
def _(): wasser_(2.6, 1.4, 0); kopf(-.25, 0, .35, .42, mund="froh", **MANN); rot(rund([(0, .46), (.3, .36), (.44, .1), (.45, 0), (0, 0)]), R, -.25, .02, .42); rohr([(-.05, 0, .05), (.35, -.05, .35), (.4, -.05, .75)], .09, "haut", weich=True); tennisball(.45, -.08, 1.05, .28, "gelb", "orange"); [tropfen(x, -.4, z, .2) for x, z in ((.75, .5), (.95, .3))]
