from verkehr import *
from w_s1stadt import fenster, saeulen, stern
from w_e5kochen import haken
from w_u4zug import uniform
from w_e6mahlzeit import mond, sonne_uhr
@w("宾馆", 18, 12)
def _(): box(0, .4, 1.2, 2.2, .9, 2.4, "ziegel", .04); fenster(-1.05, 1.05, .75, 2.2, 4, 3, -.06, "#fff0b0"); box(0, -.25, .72, 1.2, .6, .12, R, .03); box(0, -.06, .33, .6, .05, .64, "#2c3a52", .02); box(0, .1, 2.72, 1.7, .14, .46, "dblau", .05); text("HOTEL", .36, "gelb", 0, .01, 2.72, d=.03); [stern(-.45 + .3 * i, .05, 3.12, .14) for i in range(4)]
def theke(): box(0, 0, .5, 2.2, .6, 1.0, R, .05); box(0, -.03, 1.04, 2.35, .75, .1, "holz", .03)
def klingel(x, y, z, s=1): zyl(x, y, z, .16 * s, .03, "schwarz"); rot(rund([(0, .13 * s), (.1 * s, .1 * s), (.14 * s, .02 * s)]), "gold", x, y, z); kugel(x, y, z + .15 * s, .025 * s, "gold")
@w("前台", 18, 12)
def _(): theke(); mensch(.1, .45, .25, hemd="weiss", **FRAU); klingel(-.75, -.15, 1.1, 1.3); box(.75, .7, 1.75, .1, .1, .1, "gold", .01); box(0, 1.0, 1.9, 2.4, .08, .9, "hholz", .02); [(box(-.85 + .34 * i, .93, 2.1 - .35 * j, .2, .05, .22, "dbraun", .01), kugel(-.85 + .34 * i, .9, 2.12 - .35 * j, .04, "gold")) for i in range(6) for j in range(2)]
def zimmerschluessel(x, y, z, s=.5): schluessel(x, y, z, s, ry=90)
@w("入住", 14, 12, 1)
def _():
    with blass():
        box(.75, 0, .5, 1.3, .6, 1.0, "grau", .05); box(.75, -.03, 1.04, 1.45, .75, .1, "holz", .03)
        with T(.95, .62, .18): mensch(0, 0, 0, rz=-50, li=(-.4, -.1, .7), **FRAU)
    mensch(-.75, -.2, 0, rz=62, hemd=R, li=(-.14, -.55, 1.12), **MANN); koffer(-1.6, -.25, 0, .66, "blau"); box(-.02, -.5, 1.2, .5, .04, .34, "weiss", .02, ry=-8); box(-.12, -.53, 1.21, .14, .02, .16, "blau", .01, ry=-8); klingel(1.0, -.15, 1.1, 1.0)
    pfeil((-1.1, -.3, 2.4), (.65, -.3, 2.4), "gruen", .09, .26)
@w("退房", 18, 12, 1)
def _():
    from runde3 import zu
    with blass(): theke(); mensch(-.55, .45, .25, **FRAU)
    klingel(-.1, -.12, 1.09, 1.9); g = zu(1.5, -.35, 60, (2.02, -.62, .98))
    mensch(1.5, -.35, 0, rz=60, hemd=R, bein=((-.05, -.25), (.05, .28)), li=g, re=(.4, .1, .72), **MANN); koffer(2.05, -.62, 0, .56, "blau"); pfeil((1.7, -.4, 2.35), (2.5, -.4, 2.35), R, .06, .19)
def zimmer(): box(0, .95, .95, 2.9, .1, 1.9, "creme", .02); box(0, 0, -.05, 2.9, 2.0, .1, "holz", .02)
@w("单人间", 22, 24)
def _(): zimmer(); bett(-.2, .0, 0, 0, .62, decke=R); box(.85, .88, 1.15, .6, .05, .75, "#8fd0ff", .03); box(.75, .65, .22, .4, .4, .44, "braun", .03); lampe(.75, .65, .44, .5, .5)
@w("双人间", 22, 24)
def _(): zimmer(); bett(-.8, .0, 0, 0, .62, decke=R); bett(.8, .0, 0, 0, .62, decke=R); box(0, .7, .2, .4, .4, .4, "braun", .03); lampe(0, .7, .4, .5, .5)
@w("房卡", 16, 14)
def _(): 
    with T(ry=-14): box(0, 0, 0, 1.7, .08, 1.08, R, .04); box(0, -.03, .32, 1.7, .05, .2, "schwarz", .005); text("305", .42, "weiss", -.4, -.05, -.2, d=.02); schluessel(.45, -.06, -.2, .32, f="gold")
@w("大堂", 20, 20)
def _():
    box(0, 1.1, 1.05, 3.2, .1, 2.2, "#dcd3c4", .02); box(0, 0, -.05, 3.2, 2.3, .1, "#e6cfa8", .02); platte(kreis(1.0, 40), .03, R, 0, -.1, .015, rx=0, r=.005); sofa(-.75, .45, 0, 0, .55); pflanze(1.25, .7, 0, .8)
    box(-.52, -.4, .2, .8, .36, .06, "holz", .02); [stab((-.52 + a * .33, -.4 + b * .12, 0), (-.52 + a * .33, -.4 + b * .12, .18), .03, "dbraun") for a in (-1, 1) for b in (-1, 1)]
    stab((.45, .2, 2.7), (.45, .2, 2.3), .03, "gold"); [(rohr([(.45, .2, 2.25), (.45 + .3 * math.cos(a), .2 + .3 * math.sin(a), 2.1), (.45 + .5 * math.cos(a), .2 + .5 * math.sin(a), 2.25)], .025, "gold", weich=True), kugel(.45 + .5 * math.cos(a), .2 + .5 * math.sin(a), 2.33, .08, "leucht:gelb")) for a in [2 * math.pi * i / 6 for i in range(6)]]; koffer(.8, -.55, 0, .42, "blau")
    from w_t2kino import bild_berg
    box(-.85, 1.02, 1.25, 1.0, .07, .7, "gold", .02); bild_berg(-.85, .96, 1.25, .87, .57)
@w("保险箱", 20, 14)
def _():
    k = box(0, .1, 0, 1.7, 1.2, 1.6, "dgrau", .08); loch(k, box(0, -.3, 0, 1.36, 1.5, 1.26, "schwarz", .03))
    box(0, .42, 0, 1.36, .02, 1.26, "#24222b", .002); box(0, 0, -.05, 1.38, .84, .05, "stahl", .01)
    [box(-.38 + .3 * i, -.2, -.55 + .0, .26, .5, .15, "gold", .03) for i in range(3)]; [box(-.23 + .3 * i, -.2, -.39, .26, .5, .15, "gold", .03) for i in range(2)]
    [box(-.28 + .02 * (i % 2), -.15, .02 + .075 * i, .62, .4, .07, "#6fbf7a", .01) for i in range(4)]; box(-.28, -.15, .15, .14, .42, .31, "weiss", .005); [zyl(.38, -.18, .0 + .07 * i, .16, .065, "gold" if i % 2 else "#ffd86a") for i in range(6)]
    with T(.85, -.52, 0, rz=62):
        box(.85, 0, 0, 1.66, .16, 1.56, R, .05); box(.85, .1, 0, 1.3, .06, 1.2, "stahl", .03); zyl(.85, -.12, .0, .3, .1, "metall", "y"); [stab((.85, -.2, 0), (.85 + .4 * math.cos(a), -.2, .4 * math.sin(a)), .04, "metall") for a in [math.pi / 2 * i + .4 for i in range(4)]]; [stab((1.6, .02, z), (1.76, .02, z), .06, "metall") for z in (-.45, 0, .45)]
@w("叫醒服务", 14, 12, 1)
def _():
    telefon(0, 0, -.2, 1); uhr(.95, -.35, .85, .45, 7, 12, "gelb"); [rohr([(k * (r) * math.cos(a) * .9, 0, .62 + r * math.sin(a)) for a in [.45 + .15 * i for i in range(6)]], .04, "gelb") for k in (-1,) for r in (.75, .98)]
def telefon(x, y, z, s=1, f=R):
    with T(x, y, z, s=s): platte([(-.75, -.45), (.75, -.45), (.5, .2), (-.5, .2)], .9, f, r=.1); zyl(0, -.5, -.12, .3, .1, "weiss", "y", rx=-18); zyl(0, -.55, -.12, .13, .1, f, "y", rx=-18); [kugel(.2 * math.cos(a), -.56, -.12 + .2 * math.sin(a), .04, "dgrau") for a in [2 * math.pi * i / 9 for i in range(9)]]; rohr([(-.72, 0, .42), (-.5, 0, .62), (.5, 0, .62), (.72, 0, .42)], .13, f, weich=True); [zyl(k * .74, 0, .36, .2, .22, f) for k in (-1, 1)]; [box(k * .3, 0, .27, .12, .3, .2, "dgrau", .03) for k in (-1, 1)]
@w("客房服务", 18, 16)
def _():
    box(0, 0, .85, 1.7, .9, .08, "weiss", .03); haut(lambda u, v: (-.86 + 1.72 * u, -.47 - .02 * math.sin(u * 30), .86 - .45 * v), "weiss", 40, 4, .03); [stab((a, b, .15), (a, b, .85), .035, "gold") for a in (-.75, .75) for b in (-.35, .35)]; [zyl(a, b, .08, .08, .06, "schwarz", "y") for a in (-.75, .75) for b in (-.35, .35)]; box(0, 0, .28, 1.5, .75, .05, "gold", .01); zyl(-.25, 0, .93, .48, .04, "metall"); rot(rund([(0, .42), (.25, .38), (.42, .15), (.43, .0)]), "metall", -.25, 0, .95); kugel(-.25, 0, 1.42, .06, "gold"); vase_(.55, .1, .9)
def vase_(x, y, z): rot(rund([(0, 0), (.07, 0), (.1, .12), (.05, .25), (.06, .3)]), "blau", x, y, z); blume(x, y, z + .2, .35, R, .5)
@w("房间号", 14, 6)
def _():
    with blass(): box(0, .1, 0, 1.6, .12, 2.6, "grau", .03); kugel(.6, -.04, -.35, .09, "dgrau"); box(0, .16, 0, 1.9, .1, 2.9, "dgrau", .03)
    box(0, 0, .55, .95, .08, .5, "gold", .04); text("305", .36, R, 0, -.07, .55, d=.03)
@w("请勿打扰", 14, 6)
def _():
    with blass(): box(0, .25, 0, 1.9, .1, 2.8, "grau", .03); zyl(0, .1, .85, .15, .2, "dgrau", "y"); stab((0, -.02, .85), (.55, -.02, .85), .07, "dgrau")
    platte([(-.42, -1.1), (.42, -1.1), (.42, .55)] + [(.42 * math.cos(math.radians(a)), .7 + .42 * math.sin(math.radians(a))) for a in range(0, 181, 15)] + [(-.42, .55)], .06, R, 0, -.06, .1, r=.02); zyl(0, -.09, .85, .2, .05, "dgrau", "y"); text("z", .3, "weiss", -.12, -.11, .1, d=.02); box(0, -.11, -.45, .55, .03, .14, "weiss", .02); ring(0, -.11, -.45, .34, .05, "weiss", "y")
