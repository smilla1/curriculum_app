from sport import *
from essen import weichform, plus
from w_b1schule import globus, flagge
from w_b5buero import palme
from w_t2kino import foto, bild_berg
from w_t4spiele import koffer_, kalender_, sonne_
from mehr import *
def sandboden(z=-.9, wasser=True, b=3.0): box(0, 0, z, b, 1.7, .14, "#f5d690", .06); wasser and box(0, .75, z + .03, b, .6, .14, "#3fb4e8", .05)
def strandschirm(x, y, z, s=1, f=R, g="weiss", ry=-14, stiel="weiss"):
    with T(x, y, z, s=s, ry=ry): stab((0, 0, 0), (0, 0, 1.95), .045, stiel); haut_kegel(f, g); kugel(0, 0, 2.02, .07, f)
def haut_kegel(f, g):
    for i in range(8):
        a0, a1 = 2 * math.pi * i / 8, 2 * math.pi * (i + 1) / 8
        haut(lambda u, v, a0=a0, a1=a1: (1.05 * math.sin(u * 1.35) / .976 * math.cos(a0 + (a1 - a0) * v), 1.05 * math.sin(u * 1.35) / .976 * math.sin(a0 + (a1 - a0) * v), 1.35 + .62 * math.cos(u * 1.35) + .02), f if i % 2 else g, 10, 6, .03)
def liege(x, y, z, s=1, f=R, rz=0):
    with T(x, y, z, s=s, rz=rz): box(.35, 0, .42, 1.5, .75, .1, f, .04); box(-.72, 0, .74, .85, .75, .1, f, .04, ry=48); [stab((a, b, .4), (a, b, 0), .045, "holz") for a in (-.35, 1.0) for b in (-.32, .32)]; [stab((-.42, b, .36), (1.12, b, .36), .035, "holz") for b in (-.36, .36)]
@w("旅游", 14, 10)
def _():
    koffer_(-.55, -.3, -.75, .9); from_flug(-.55, .2, 1.05); palme(1.05, .2, -.95, 1.05)
def from_flug(x, y, z): from verkehr import flugzeug; flugzeug(x, y, z, .42)
@w("导游", 14, 12)
def _():
    [mensch(x, 1.0, 0, 0, s=.88, haut_="hgrau", hemd="grau", hose="grau", haar="dgrau", schuh="dgrau", stil="kurz") for x in (-1.65, -.85, .95, 1.75)]
    mensch(.0, -.5, 0, 180, hemd=R, li=(-.55, -.15, 1.85), re=(.42, -.15, .68), **FRAU); flagge_k(.55, -.35, 1.8)
def flagge_k(x, y, z): stab((x, y, z - .3), (x, y, z + .85), .03, "holz"); platte([(0, 0), (.65, .22), (0, .45)], .04, "gelb", x, y, z + .38, r=.005)
@w("风景", 14, 14)
def _(): from_berg(-.55, .5, -.75, 1.0); from_berg(.65, .6, -.75, .75); box(0, 0, -.82, 3.0, 1.8, .16, "gruen", .06); platte(weichform([(-.5, -.35), (.4, -.4), (.7, 0), (.2, .3), (-.6, .2)]), .05, "#3fb4e8", .35, -.35, -.73, rx=0, r=.01); [baum(x, y, -.75, s) for x, y, s in ((-1.05, -.3, .5), (-.65, -.45, .42), (1.2, -.1, .5))]; sonne_(1.05, .7, 1.0, .25)
def from_berg(x, y, z, s): from w_p4winter import schneeberg; schneeberg(x, y, z, s)
@w("计划", 14, 10, 1)
def _(): brett_()
@w("参观", 14, 12)
def _(): 
    with T(.35, .6, -.9, s=.72): tempelbau()
    mensch(-.75, -.4, -.9, 150, s=.75, hemd=R, re=(.45, -.4, 1.5), **MANN); mensch(-1.3, -.2, -.9, 160, s=.72, hemd="blau", **FRAU)
@w("假期", 14, 10, 1)
def _(): kalender_([(i, j) for i in range(7) for j in (1, 2)], "grau"); strandschirm(.75, -.4, -1.0, .62, "gruen", "gelb", stiel="#8d90a3")
@w("旅行社", 14, 12)
def _(): theke_()
def theke_(): 
    box(0, .9, 1.05, 3.0, .08, 2.1, "hblau", .02); box(0, -.25, .4, 2.4, .65, .8, "weiss", .05); box(0, -.25, .83, 2.5, .75, .08, "holz", .03); mensch(-.45, .35, 0, hemd=R, s=.95, mund="froh", **FRAU); from_flug(.75, .75, 1.55); globus(.7, -.2, .88, .45); box(0, -.6, .42, 1.7, .04, .4, R, .02); text("REISEN", .3, "weiss", 0, -.63, .42, d=.02)
@w("纪念品", 14, 14)
def _(): kugel_s(-.5, 0, -.6); magnet_(.75, -.3, -.1)
def kugel_s(x, y, z): 
    zyl(x, y, z, .62, .3, R); zyl(x, y, z + .17, .55, .06, "weiss"); kugel(x, y, z + .7, .68, "glas"); turm_e(x, y, z + .2, .55); q = random.Random(2); [kugel(x + q.uniform(-.4, .4), y + q.uniform(-.35, .1), z + q.uniform(.35, 1.15), .03, "weiss") for _ in range(14)]
def turm_e(x, y, z, s): 
    with T(x, y, z, s=s): [stab((a * .4, b * .4, 0), (a * .1, b * .1, .95), .05, "braun", .035) for a in (-1, 1) for b in (-1, 1)]; [box(0, 0, h, w_, w_, .06, "braun", .01) for h, w_ in ((.4, .62), (.9, .3))]; stab((0, 0, .9), (0, 0, 1.75), .09, "braun", .02)
def magnet_(x, y, z): box(x, y, z, .85, .1, .62, "weiss", .04); bild_berg(x, y - .06, z, .75, .52)
@w("度假", 14, 14)
def _(): sandboden(); palme(1.0, .25, -.85, 1.0); liege(-.35, -.25, -.83, .85, R)
@w("国外", 14, 10, 1)
def _():
    from runde3 import globus3
    globus3(0, .2, -1.0, 1.35); from_flug(.7, -.75, .75)
def globus_r(): kont()
def kont(): from w_b1schule import globus as g; g(0, .2, -1.0, 1.35)
@w("自助游", 14, 8, 1)
def _():
    from w_b3berufe import muetze
    with T(-.6, 0, 0, rz=50): mensch(0, 0, 0, hemd="gelb", hose="braun", bein=((0, -.22), (0, .22)), li=(-.35, -.3, 1.0), mund="lach", **MANN); box(0, .46, 1.05, .62, .42, .95, R, .15); zyl(0, .46, 1.64, .14, .7, "blau", "x"); [rohr([(k * .17, .25, 1.35), (k * .18, -.05, 1.42), (k * .22, -.26, 1.15), (k * .24, .1, .75)], .045, "#b81f2b", weich=True) for k in (-1, 1)]; muetze(0, 0, 1.76, "gruen", .4)
    stab((.95, .1, 0), (.95, .1, 2.15), .07, "holz"); [platte([(-.5 * k, -.16), (.38 * k, -.16), (.58 * k, 0), (.38 * k, .16), (-.5 * k, .16)], .1, f, .95, 0, z, r=.02) for k, z, f in ((1, 1.85, "holz"), (-1, 1.4, "holz"))]
def rucks(x, y, z): box(x, y, z + .1, .95, .4, 1.1, "gruen", .16); zyl(x, y, z + .82, .16, 1.0, "blau", "x"); [rohr([(x + k * .25, y - .2, z + .5), (x + k * .27, y - .55, z + .4), (x + k * .3, y - .72, z + .05)], .05, "gruen", weich=True) for k in (-1, 1)]
def karte_f(x, y, z): [box(x + (i - 1) * .3, y + .04 * (i % 2), z, .32, .02, .45, f, .003, rz=12 * (-1) ** i) for i, f in enumerate(("#bfe3a0", "#a5d6f5", "#bfe3a0"))]; rohr([(x - .35, y - .05, z - .1), (x, y - .05, z + .08), (x + .3, y - .05, z - .05)], .018, R)
@w("海滩", 14, 18)
def _(): sandboden(-.8); palme(-1.05, .2, -.75, 1.0); strandschirm(.5, -.1, -.75, .8); liege(.4, -.35, -.73, .45, "blau")
@w("沙子", 14, 14)
def _(): rot(rund([(0, .75), (.3, .62), (.75, .25), (1.25, 0), (0, 0)]), "#f0cf86", 0, 0, -.6); eimer(.95, -.55, -.62, .5); schaufel_(-.25, -.55, .15)
def eimer(x, y, z, s, f=R):
    with T(x, y, z, s=s): rot([(0, 0), (.42, 0), (.58, .9), (.63, .9), (.63, .98), (.52, .98), (.5, .85), (0, .85)], f); bogen_e()
def bogen_e(): rohr([(.58 * math.cos(math.radians(a)), -.1 - .35 * math.sin(math.radians(a)), .92 - .3 * math.sin(math.radians(a))) for a in range(0, 181, 15)], .035, "gelb", weich=True)
def schaufel_(x, y, z, s=1): 
    with T(x, y, z, s=s, ry=-20): stab((0, 0, 0), (0, 0, .75), .05, "blau"); box(0, 0, .8, .3, .1, .09, "blau", .03); platte(weichform([(-.2, .05), (.2, .05), (.2, -.3), (0, -.48), (-.2, -.3)]), .06, "blau", r=.02)
@w("太阳伞", 14, 10)
def _(): strandschirm(.0, 0, -1.0, 1.05, "gruen", "gelb", stiel="#8d90a3")
@w("晒太阳", 14, 14)
def _(): liege(0, 0, -.7, 1.0, "blau"); liegt(0, 0, -.7); sonne_(.85, .2, 1.05, .38)
def liegt(x, y, z): 
    stab((x - .75, y - .0, z + 1.0), (x - .2, y, z + .62), .22, R); [(stab((x - .1, y + k * .13, z + .58), (x + .5, y + k * .13, z + .62), .11, "blau", .1), stab((x + .5, y + k * .13, z + .6), (x + 1.05, y + k * .13, z + .58), .09, "haut"), kugel(x + 1.1, y + k * .13, z + .66, .1, "haut", (.8, 1, 1.4)), stab((x - .7, y + k * .3, z + .95), (x - .2, y + k * .38, z + .62), .08, "haut")) for k in (-1, 1)]
    with T(x - 1.0, y, z + 1.32, ry=-38, rz=0): kugel(0, 0, 0, .33, "haut"); haube()
def haube(): kugel(-.06, 0, .06, .335, "dbraun"); [box(.27, k * .13, .06, .1, .2, .13, "schwarz", .04) for k in (-1, 1)]; box(.3, 0, .08, .04, .3, .04, "schwarz", .01)
@w("海浪", 14, 12)
def _(): 
    p = [(-1.4, -.7), (1.4, -.7), (1.4, -.35), (1.0, -.3), (.55, -.12), (.4, .2), (.55, .48), (.8, .5), (.95, .3), (1.12, .42), (1.0, .8), (.6, 1.0), (.1, .9), (-.45, .5), (-.9, .05), (-1.4, -.25)]
    platte(weichform(p, 5), .9, "#2f8fe0", 0, .2, 0, r=.06); platte(weichform([(a * .8 - .05, b * .72 - .1) for a, b in p], 5), .08, "#5fc0f5", 0, -.28, -.05, r=.02); [kugel(a, -.15, b, r, "weiss") for a, b, r in ((1.08, .35, .14), (1.12, .55, .15), (1.0, .78, .17), (.78, .95, .16), (.5, 1.02, .14), (.25, .98, .12))]
@w("沙堡", 14, 14)
def _(): 
    f = "#eec77a"; rot(rund([(0, .12), (1.4, .06), (1.45, 0), (0, 0)]), "#f5d690", 0, 0, -.85); box(0, 0, -.4, 1.3, 1.0, .75, f, .04); [(zyl(x, y, -.25 + h / 2 - .3, .28, 1.0 + h, f, r2=.25), [box(x + .2 * math.cos(a), y + .2 * math.sin(a), .25 + h - .3 + .05, .13, .13, .16, f, .02) for a in [2 * math.pi * i / 6 for i in range(6)]]) for x, y, h in ((-.7, -.4, .1), (.7, -.4, .1), (0, .1, .75))]
    platte([(-.17, 0), (.17, 0), (.17, .28), (0, .45), (-.17, .28)], .05, "#9a6b34", 0, -.52, -.77, r=.01); flagge_r(0, .1, .85)
def flagge_r(x, y, z): stab((x, y, z - .2), (x, y, z + .55), .025, "holz"); platte([(0, 0), (.42, .15), (0, .3)], .04, R, x, y, z + .25, r=.005)
@w("躺椅", 14, 16)
def _(): liege(0, 0, -.5, 1.25, R)
@w("游泳圈", 14, 24)
def _(): [bogenring(i) for i in range(8)]
def bogenring(i): haut(lambda u, v: ((.78 + .3 * math.cos(2 * math.pi * v)) * math.cos(math.pi / 4 * (i + u)), .3 * math.sin(2 * math.pi * v), (.78 + .3 * math.cos(2 * math.pi * v)) * math.sin(math.pi / 4 * (i + u))), R if i % 2 else "weiss", 10, 24, .02)
def zelt(x, y, z, s=1, f=R):
    with T(x, y, z, s=s): 
        for k in (-1, 1): haut(lambda u, v, k=k: (k * (1.05 * (1 - v)), -.85 + 1.7 * u, 1.35 * v), f, 4, 6, .05)
        platte([(-1.02, 0), (1.02, 0), (0, 1.32)], .04, "#c9303a", 0, .82, 0, r=.005); [platte([(k * 1.02, 0), (k * .42, 0), (k * .12, .75), (0, 1.32)], .05, "#ff8488", 0, -.84, 0, r=.005) for k in (-1, 1)]; box(0, 0, .0, 2.0, 1.6, .04, "dgrau", .01); [stab((k * 1.0, y, .1), (k * 1.35, y, 0), .015, "weiss") for k in (-1, 1) for y in (-.8, .8)]
@w("帐篷", 22, 14)
def _(): zelt(0, 0, -.6, 1.1)
@w("露营", 14, 14)
def _(): box(0, 0, -.88, 3.1, 1.9, .14, "gruen", .06); zelt(-.5, .25, -.8, .78); lagerf(.85, -.45, -.8, .5); tanne_(1.1, .55, -.8, 1.0)
def tanne_(x, y, z, s): from w_p4winter import tanne; tanne(x, y, z, s)
def lagerf(x, y, z, s): 
    with T(x, y, z, s=s): [stab((.75 * math.cos(a), .75 * math.sin(a), .06), (-.3 * math.cos(a), -.3 * math.sin(a), .35), .13, "braun") for a in [2 * math.pi * i / 5 + .3 for i in range(5)]]; feuer(0, 0, .2, 1.0); [kugel(.95 * math.cos(a), .95 * math.sin(a), .06, .18, "grau", (1, 1, .75)) for a in [2 * math.pi * i / 10 for i in range(10)]]
@w("睡袋", 14, 30)
def _(): 
    haut(lambda u, v: ((-1.2 + 2.4 * u), (.52 - .2 * u ** 2) * math.cos(2 * math.pi * v) * min(1, (1 - u) * 9 + .02) ** .5, .22 * math.sin(2 * math.pi * v) * min(1, (1 - u) * 9 + .02) ** .5), R, 40, 24, .04); [rohr([(x, -(.52 - .2 * ((x + 1.2) / 2.4) ** 2) * math.cos(t), .235 * math.sin(t)) for t in [math.pi * i / 10 for i in range(11)]], .025, "#c9303a") for x in (-.6, -.2, .2, .6, .95)]; kugel(-1.25, 0, .1, .4, "creme", (.7, 1, .4)); kugel(-1.2, 0, .32, .3, "haut"); kugel(-1.27, .0, .35, .31, "dbraun")
@w("篝火", 14, 14)
def _(): lagerf(0, 0, -.7, 1.0)
@w("手电筒", 14, 10)
def _(): 
    with T(0, 0, 0, ry=-60): zyl(0, 0, -.55, .2, 1.1, R); zyl(0, 0, .12, .22, .3, "schwarz", r2=.38); zyl(0, 0, .36, .4, .22, R); zyl(0, 0, .48, .34, .04, "leucht:weiss"); box(0, -.2, -.35, .12, .08, .25, "schwarz", .03); [stab((k * .25, 0, .7), (k * .55, 0, 1.4), .06, "gelb") for k in (-1, 0, 1)]
@w("野餐", 14, 24)
def _(): 
    [box(-1.1 + .44 * i, -.88 + .44 * j, -.6, .44, .44, .05, R if (i + j) % 2 else "weiss", .003) for i in range(6) for j in range(5)]; korb_p(.45, .3, -.57); [kugel(-.75 + .28 * i, -.3 + .1 * i, -.42, .15, f) for i, f in enumerate((R, "gruen"))]; brot_p(-.6, .4, -.45); from_glas(.25, -.6, -.57)
def from_glas(x, y, z): zyl(x, y, z + .2, .15, .4, "klar", r2=.18); zyl(x, y, z + .17, .13, .28, "orange", r2=.15)
def brot_p(x, y, z): kugel(x, y, z, .3, "#d99548", (1.5, .8, .6)); [stab((x - .25 + .22 * i, y - .15, z + .13), (x - .15 + .22 * i, y + .05, z + .18), .03, "#f7d9a0") for i in range(3)]
def korb_p(x, y, z): box(x, y, z + .3, 1.0, .65, .55, "#c98a45", .06); [box(x, y, z + .12 + .15 * i, 1.03, .68, .04, "#a86c30", .02) for i in range(4)]; box(x, y, z + .6, 1.06, .7, .08, "#a86c30", .03); rohr([(x + .48 * math.cos(math.radians(a)), y, z + .6 + .5 * math.sin(math.radians(a))) for a in range(0, 181, 15)], .05, "#a86c30", weich=True)
@w("烧烤", 14, 20)
def _(): 
    [stab((.4 * math.cos(a), .4 * math.sin(a), .75), (.62 * math.cos(a), .62 * math.sin(a), 0), .04, "dgrau") for a in (-math.pi / 2, math.pi / 6, 5 * math.pi / 6)]; rot(rund([(0, .55), (.4, .62), (.75, .85), (.82, 1.05), (.76, 1.05), (.68, .9), (0, .9)]), R); zyl(0, 0, .95, .74, .05, "leucht:#ff7a2a"); [stab((-.78 * math.cos(math.asin(y / .8)), y, 1.05), (.78 * math.cos(math.asin(y / .8)), y, 1.05), .018, "metall") for y in [-.6 + .2 * i for i in range(7)]]; [stab((-.35, y, 1.15), (.15, y + .05, 1.15), .1, "#b5532a") for y in (-.35, -.05)]; box(.35, .3, 1.14, .5, .35, .1, "#8a4a2a", .06); [kugel(.45 + .0, -.2, 1.13, .12, f) for f in (R,)]
@w("蚊子", 14, 12)
def _(): 
    kugel(0, 0, .1, .3, "dgrau", (1.1, .8, .85)); kugel(-.5, 0, .15, .2, "dgrau"); [kugel(-.6, k * .12, .23, .1, R) for k in (-1, 1)]; stab((-.65, 0, .08), (-1.15, 0, -.4), .035, "schwarz", .008); kugel(.62, 0, -.05, .22, R, (2.2, .75, .8), ry=15); [ring(.45 + .25 * i, 0, -.02 - .06 * i, .16 - .01 * i, .02, "dgrau", "x") for i in range(3)]
    [haut(lambda u, v, k=k: (.05 + 1.0 * u, k * (.1 + .35 * u) + .0, .35 + .75 * u + (.32 * (2 * v - 1)) * math.sin(math.pi * min(1, u * .9 + .08))), "#cfe8ff", 14, 8, .02) for k in (-1, 1)]; [rohr([(-.15 + .2 * i, k * .15, -.05), (-.35 + .4 * i, k * .55, .1), (-.5 + .55 * i, k * .75, -.75)], .028, "schwarz") for i in range(3) for k in (-1, 1)]
@w("瑞士军刀", 14, 10)
def _():
    platte(weichform([(-.85, -.2), (.85, -.2), (1.0, 0), (.85, .2), (-.85, .2), (-1.0, 0)], 4), .35, R, 0, 0, -.5, r=.08); plus(.0, -.18, -.5, .26, "weiss")
    [platte(p, .05, "#8a90a6", x, y, -.35, ry=r, r=.008) for p, x, y, r in (([(-.1, 0), (.12, 0), (.12, 1.0), (0, 1.25), (-.1, 1.1)], -.8, -.08, -35), ([(-.09, 0), (.09, 0), (.09, .75), (.17, .75), (.17, .88), (-.02, .95), (-.09, .85)], 0, 0, 0), ([(-.08, 0), (.08, 0), (.05, .85), (-.05, .85)], .8, .08, 35))]
