from koerper import *
from w_b3berufe import kittel
def venus(x, y, z, s=1, f=R): ring(x, y, z + .3 * s, .42 * s, .1 * s, f, "y"); stab((x, y, z - .12 * s), (x, y, z - .75 * s), .1 * s, f); stab((x - .25 * s, y, z - .45 * s), (x + .25 * s, y, z - .45 * s), .1 * s, f)
def mars(x, y, z, s=1, f="blau"): ring(x, y, z - .15 * s, .42 * s, .1 * s, f, "y"); stab((x + .3 * s, y, z + .15 * s), (x + .68 * s, y, z + .53 * s), .1 * s, f); [stab((x + .7 * s, y, z + .55 * s), p, .1 * s, f) for p in ((x + .35 * s, y, z + .55 * s), (x + .7 * s, y, z + .2 * s))]
@w("性别", 14, 8, 1)
def _(): venus(-.65, 0, 0, 1.1); mars(.5, 0, 0, 1.1)
@w("男性", 14, 8)
def _(): mars(.0, 0, 0, 1.4)
@w("女性", 14, 8)
def _(): venus(0, 0, 0, 1.4)
def gebaer(fu=R, fo="grau", fv="grau", s=1.0, z=0):
    """Schematische Zeichnung: Gebärmutter, Eierstöcke, Scheide."""
    with T(0, 0, z, s=s):
        platte(weichform([(-.5, .5), (0, .55), (.5, .5), (.3, -.1), (.14, -.45), (-.14, -.45), (-.3, -.1)], 6), .3, fu, r=.12); stab((0, 0, -.55), (0, 0, -1.0), .17, fv)
        for k in (-1, 1): rohr([(k * .42, 0, .42), (k * .75, 0, .62), (k * 1.02, 0, .4), (k * 1.0, 0, .2)], .06, "grau" if fu == R else fu, weich=True); kugel(k * .88, -.05, .02, .19, fo, (1.25, .8, .9))
@w("子宫", 14, 6, 1)
def _(): gebaer()
@w("卵巢", 14, 6, 1)
def _(): gebaer(G, R, G)
@w("阴道", 14, 6, 1)
def _(): gebaer(G, G, R)
def marke_(x, z, r=.3): ring(x, -.62, z, r, .05, R, "y"); pfeil((x + 1.25, -.62, z + .3), (x + r + .1, -.62, z + .05), R, .055, .17)
@w("阴茎", 14, 6, 1)
def _(): leib(); marke_(0, -.3)
@w("睾丸", 14, 6, 1)
def _(): [(kugel(k * .42, 0, -.4, .4, R, (.85, .85, 1.1)), rohr([(k * .42, .05, 0), (k * .5, .05, .6), (k * .12, .05, .85)], .06, G, weich=True)) for k in (-1, 1)]
@w("乳房", 14, 6, 1)
def _(): rumpf(); [kugel(k * .36, -.02, .16, .3, R, (1, .8, 1)) for k in (-1, 1)]
def schwanger(x=0, y=0, z=0, rz=55, hemd=R, bauch=True, **k):
    with T(x, y, z, rz=rz): mensch(0, 0, 0, hemd=hemd, li=(-.34, -.48, .98), re=(.34, -.48, .9), **{**FRAU, **k}); kugel(0, -.2, .82, .34, hemd, (.95, 1.05, 1))
@w("怀孕", 14, 8)
def _(): schwanger(-.25, 0, 0, 60); herz(-.05 + .85, -.2, 1.15, .24)
@w("孕妇", 14, 8)
def _(): schwanger(0, 0, 0, 40, "gelb")
@w("验孕棒", 14, 12)
def _():
    with T(ry=-28): box(0, 0, 0, 2.6, .22, .5, "weiss", .1); box(-1.45, 0, 0, .5, .2, .34, "rosa", .06); box(.15, -.11, 0, .8, .04, .28, "#e8eef5", .04); [box(.0 + .28 * i, -.135, 0, .07, .03, .24, R, .005) for i in range(2)]
def foetus(x=0, y=0, z=0, s=1, f="haut"):
    with T(x, y, z, s=s): kugel(-.12, 0, .38, .42, f, (1, .9, 1)); rohr([(.1, .05, .15), (.38, .05, -.1), (.32, .05, -.5), (0, .05, -.58)], .24, f, weich=True); stab((-.02, -.05, -.58), (-.32, -.12, -.2), .13, f); stab((-.32, -.12, -.2), (-.42, -.1, -.58), .1, f); kugel(-.46, -.12, -.64, .1, f); stab((.18, -.2, .02), (-.18, -.28, -.05), .09, f); kugel(-.2, -.3, -.04, .1, f); rohr([auf_(-.35, .36), auf_(-.27, .32), auf_(-.18, .36)], .022, "dbraun", weich=True)
def auf_(a, b): return (a, -.39, b)
@w("胎儿", 14, 6)
def _(): zyl(0, .3, 0, 1.12, .2, "#ff9da6", "y"); ring(0, .2, 0, 1.1, .14, R, "y"); foetus(0, -.1, 0, 1.0); rohr([(.02, -.15, -.25), (.5, -.1, -.55), (.75, .1, -.2), (1.0, .2, -.35)], .06, "#d9485a", weich=True)
def stetho(x, y, z, s=1): 
    with T(x, y, z, s=s): rohr([(-.17, 0, .28), (-.16, -.1, .0), (0, -.13, -.15), (.16, -.1, .0), (.17, 0, .28)], .03, "schwarz", weich=True); rohr([(0, -.13, -.15), (.03, -.15, -.3), (.1, -.15, -.38)], .03, "schwarz", weich=True); zyl(.1, -.18, -.4, .07, .05, "metall", "y")
def doktor(x=0, y=0, z=0, s=1, stetho_=True, **k):
    k = {**MANN, **dict(hemd="weiss", hose="dblau"), **k}
    with T(x, y, z, s=s): mensch(0, 0, 0, **k); kittel(0, 0); stetho_ and stetho(0, -.27, 1.05)
@w("妇科医生", 14, 10)
def _(): doktor(-.35, **{**FRAU}); venus(.75, -.1, 1.15, .75)
def monitor_(bild, x=0, y=0, z=0, s=1):
    with T(x, y, z, s=s): box(0, 0, 0, 2.2, .16, 1.6, "weiss", .08); box(0, -.08, .05, 1.95, .05, 1.3, "schwarz", .03); box(0, .05, -.95, .3, .16, .4, "hgrau"); box(0, .0, -1.15, 1.1, .5, .08, "hgrau", .03); bild()
@w("超声波", 14, 8)
def _(): monitor_(lambda: (platte([(-.18, .6), (.18, .6), (.85, -.35), (.45, -.55), (0, -.6), (-.45, -.55), (-.85, -.35)], .04, "#59606e", 0, -.12, .02, r=.01), foetus(0, -.2, -.05, .5, "#d5dbe6")), z=.2); rohr([(1.1, .1, -.2), (1.5, -.1, -.6), (1.3, -.4, -.95), (.95, -.5, -.75)], .04, "dgrau", weich=True); box(.92, -.5, -.62, .2, .16, .4, R, .07)
@w("避孕", 14, 10, 1)
def _(): 
    with T(ry=12): box(0, 0, 0, 2.3, .06, 1.5, "stahl", .05); [(zyl(-.9 + .3 * i, -.06, .5 - .33 * j, .115, .08, "weiss", "y"), kugel(-.9 + .3 * i, -.09, .5 - .33 * j, .085, R, (1, .5, 1))) for i in range(7) for j in range(4)]
def liegebett(x=0, y=0, z=0, s=1, decke="hblau", rz=0):
    """Krankenbett längs zum Betrachter, Kopf links."""
    with T(x, y, z, s=s, rz=rz): box(0, 0, .45, 2.7, 1.0, .12, "hgrau", .03); box(.15, 0, .6, 2.4, .95, .2, "weiss", .08); [box(k * 1.38, 0, .72 + (k < 0) * .12, .1, 1.05, .75 + .25 * (k < 0), "hgrau", .05) for k in (-1, 1)]; [(stab((k * 1.2, y_, .42), (k * 1.2, y_, .12), .04, "metall"), kugel(k * 1.2, y_, .08, .09, "schwarz")) for k in (-1, 1) for y_ in (-.4, .4)]; box(-.95, 0, .8, .55, .75, .22, "weiss", .1, ry=-14); decke and box(.45, 0, .82, 1.75, 1.0, .32, decke, .14)
def liegende(x=0, z=0, kopf_=None, hemd="gelb", bauch=0):
    kopf(x - .92, -.05, z + 1.2, .34, rx=-8, **{**FRAU, **(kopf_ or {})}); kugel(x - .5, 0, z + .87, .3, hemd, (1.2, 1.2, .7)); bauch and kugel(x + .02, 0, z + .98, .42, "hblau", (1, 1, .95))
@w("分娩", 14, 14)
def _(): liegebett(); liegende(kopf_=dict(mund="zaehne", augen="strich"), bauch=1); doktor(1.0, .75, 0, .95, hemd="gruen", stetho_=False)
@w("生孩子", 14, 10)
def _(): from runde3 import liegebaby; mensch(0, 0, 0, hemd=R, li=(-.36, -.62, .92), re=(.42, -.6, .98), augen="froh", **FRAU); liegebaby(0, -.52, 1.08, .42)
def arm_baby(x, y, z, s=.42, f="hblau"): 
    with T(x, y, z, ry=72, s=s): kugel(0, 0, -.35, .5, f, (.9, .8, 1.35)); kopf(0, 0, .5, .48, rz=0, ry=-20, stil="flaum", augen="zu", mund="klein", wangen=True)
@w("产房", 14, 8)
def _(): box(0, .1, -.1, 1.75, .12, 2.3, "weiss", .04); box(0, .05, -.1, 1.45, .12, 2.1, "hblau", .03); stab((.52, -.08, -.35), (.52, -.08, -.1), .05, "metall"); zyl(0, -.05, .4, .48, .08, "weiss", "y"); kopf(0, -.25, .4, .32, stil="flaum", wangen=True); plus(0, -.05, 1.35, .5, R)
@w("助产士", 14, 10)
def _(): from runde3 import liegebaby; mensch(0, 0, 0, hemd="gruen", hose="gruen", li=(-.36, -.62, .92), re=(.42, -.6, .98), **{**FRAU, "stil": "dutt"}); liegebaby(0, -.52, 1.08, .42); haube_(0, 0, 1.63)
def haube_(x, y, z): box(x, y - .2, z + .36, .48, .08, .2, "weiss", .04, rx=-25); plus(x, y - .26, z + .37, .13, R)
@w("新生儿", 14, 14)
def _(): [box(0, y, -.4, 1.9, .05, .4, "#cfe8f7", .02) for y in (.5,)]; [box(k * .95, 0, -.4, .05, 1.0, .4, "#cfe8f7", .02) for k in (-1, 1)]; box(0, 0, -.55, 1.8, .9, .22, "weiss", .08); [stab((k * .85, y, -.7), (k * .85, y, -1.3), .045, "metall") for k in (-1, 1) for y in (-.4, .4)]; box(0, 0, -.74, 1.95, 1.05, .08, "hgrau", .03); arm_baby(-.05, -.05, -.18, .72)
@w("脐带", 14, 8)
def _(): foetus(-.35, 0, 0, 1.15); rohr([(-.3, -.22, -.3), (.15, -.3, -.85), (.6, -.1, -.3), (.95, 0, .3), (1.2, 0, -.2), (1.5, 0, .15)], .1, R, weich=True)
@w("喂奶", 14, 10)
def _(): from runde3 import liegebaby; sofa_s(); mensch(0, .0, .05, sitzt=True, hemd=R, li=(-.36, -.62, .92), re=(.42, -.6, .98), augen="froh", neig=6, **FRAU); liegebaby(0, -.54, 1.08, .42)
def sofa_s(f="gelb"): box(0, .25, .25, 1.2, .9, .42, f, .16); box(0, .6, .75, 1.2, .28, 1.2, f, .16); [box(k * .62, .12, .45, .22, .85, .55, f, .1) for k in (-1, 1)]
@w("宝宝", 14, 8)
def _(): from modell import wickelbaby; wickelbaby(mund="froh")
