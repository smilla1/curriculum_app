from essen2 import *
from w_e2gemuese import *
from w_e3vorrat import loeffel, schuessel, nudeln, reis, staebchen
from w_e4getraenke import weinglas, weinflasche, with_bier, tasse
from w_e6mahlzeit import burger, tuete, keks
from w_m5gefuehle import daumen, wolke
from w_m2beziehungen import blase_
def laden(schild, dach=R, wand="creme", b=2.2, farbe2="weiss"):
    """Ladenfront mit gestreifter Markise; schild zeichnet das Zeichen darüber."""
    box(0, .4, 0, b, .8, 1.7, wand, .04); box(0, .4, .98, b + .1, .9, .3, "dbraun", .04); box(-.45, -.02, -.12, .95, .06, .8, "leucht:#ffe3a0", .03); box(.65, -.02, -.3, .55, .06, 1.05, "braun", .03); kugel(.82, -.08, -.3, .05, "gold")
    n = 8; [platte([(-b / 2 + b / n * i, 0), (-b / 2 + b / n * (i + 1), 0), (-b / 2 + b / n * (i + 1), -.62), (-b / 2 + b / n * i, -.62)], .07, dach if i % 2 else farbe2, 0, -.02, .82, rx=48, r=.01) for i in range(n)]; schild()
def kellner(x=0, y=0, z=0, **k): mensch(x, y, z, hemd="weiss", hose="schwarz", **{**dict(re=(.5, -.4, 1.15)), **k}, **MANN); [platte([(0, 0), (j * .16, .1), (j * .16, -.1)], .08, R, x, y - .27, z + 1.18) for j in (-1, 1)]
@w("饭馆", 16, 10)
def _(): laden(lambda: (zyl(0, -.05, 1.62, .55, .12, "weiss", "y"), gabel_v(-.18, -.16, 1.62, .75), messer_v(.18, -.16, 1.62, .75)))
def gabel_v(x, y, z, s=1, f="dgrau"): stab((x, y, z - .5 * s), (x, y, z + .1 * s), .04 * s, f); [stab((x + k * .1 * s, y, z + .15 * s), (x + k * .1 * s, y, z + .5 * s), .03 * s, f) for k in (-1, 0, 1)]; stab((x - .1 * s, y, z + .13 * s), (x + .1 * s, y, z + .13 * s), .04 * s, f)
def messer_v(x, y, z, s=1, f="dgrau"): stab((x, y, z - .5 * s), (x, y, z), .045 * s, f); platte([(-.06 * s, 0), (.08 * s, 0), (.08 * s, .4 * s), (-.06 * s, .55 * s)], .05, f, x, y, z, r=.02)
@w("菜单", 16, 12)
def _(): box(0, 0, 0, 1.45, .12, 1.95, R, .06); box(0, -.07, 0, 1.2, .05, 1.7, "creme", .03); gabel_v(-.12, -.12, .58, .5, "gold"); messer_v(.12, -.12, .58, .5, "gold"); [(stab((-.45, -.11, .15 - .22 * i), (.12, -.11, .15 - .22 * i), .03, "dgrau"), stab((.35, -.11, .15 - .22 * i), (.47, -.11, .15 - .22 * i), .03, R)) for i in range(4)]
@w("服务员", 14, 8)
def _(): kellner(); zyl(.5, -.5, 1.28, .42, .05, "metall"); glas(.38, -.5, 1.3, .32, "orange", 1.3); glas(.65, -.5, 1.3, .32, "#a3182e", 1.3)
@w("点菜", 10, 8, 1)
def _():
    mensch(-.85, 0, 0, rz=62, hemd=R, sitzt=True, re=(.3, -.5, 1.15), li=(-.25, -.5, 1.0), mund="o", **FRAU)
    with T(-.85, 0, 0, rz=62): box(0, .05, .24, .6, .5, .45, "holz"); box(0, -.62, 1.08, .5, .05, .5, R, .02, rx=-20)
    with blass(): kellner(.8, 0, 0, rz=-55, li=(-.12, -.42, .95), re=(.18, -.42, 1.0))
    with T(.8, 0, 0, rz=-55): box(0, -.5, 1.05, .3, .05, .4, "weiss", .02)
    schuessel_klein(-.05, .1, 2.35)
def schuessel_klein(x, y, z): kugel(x, y + .1, z + .12, .45, "weiss", (1.35, .3, .9)); kugel(x - .45, y + .1, z - .35, .1, "weiss"); schale(x, y - .15, z - .1, .3, "blau"); haufen("gelb", x, y - .15, z + .1, .22, .12, 14, .06)
@w("饿", 14, 8)
def _(): mensch(0, 0, 0, hemd="hblau", li=(-.12, -.36, .72), re=(.12, -.36, .72), mund="traurig", augen="seite", **MANN); keule_w(1.0)
def keule_w(x): 
    kugel(x, .1, 2.1, .5, "weiss", (1.15, .3, 1)); kugel(x - .45, .1, 1.62, .1, "weiss")
    with T(x, -.12, 2.05, ry=35, s=.42): rot(rund([(0, -.62), (.4, -.5), (.56, -.1), (.42, .3), (.2, .62), (.14, .72), (0, .74)]), BRATEN); stab((0, 0, .6), (0, 0, 1.2), .085, "creme"); [kugel(k * .09, 0, 1.27, .12, "creme") for k in (-1, 1)]
@w("饱", 14, 10)
def _(): mensch(-.2, 0, 0, hemd=R, li=(-.38, -.42, .8), re=(.38, -.42, .8), augen="froh", mund="lach", **MANN); kugel(-.2, -.12, .85, .5, R, (1, .85, .85)); [kugel(-.2 + k * .33, -.52, .92, .1, "haut") for k in (-1, 1)]; [zyl(1.0, -.2, .06 + .1 * i, .45, .07, "weiss" if i % 2 else "hblau") for i in range(5)]
@w("买单", 14, 10, 1)
def _():
    mensch(-1.0, 0, 0, rz=52, hemd=R, re=(.2, -.6, 1.05), **FRAU); box(-.18, -.28, 1.1, .5, .05, .32, "blau", .03); box(-.18, -.31, 1.15, .5, .03, .07, "gold", .005)
    with blass(): kellner(1.1, .05, 0, rz=-52, li=(-.2, -.6, 1.0), re=(.42, -.15, .68))
    blatt(.45, -.3, 1.4, .45, .6, 3)
@w("账单", 14, 14)
def _(): platte([(-.6, 1.0), (.6, 1.0)] + [(.6 - .15 * i, -1.0 if i % 2 else -.87) for i in range(9)], .06, "weiss", r=.01); [(stab((-.42, -.06, .62 - .24 * i), (.08, -.06, .62 - .24 * i), .03, "grau"), stab((.28, -.06, .62 - .24 * i), (.42, -.06, .62 - .24 * i), .03, "grau")) for i in range(4)]; stab((-.42, -.06, -.36), (.42, -.06, -.36), .02, "dgrau"); text("27", .36, R, .2, -.06, -.6, d=.03); text("€", .36, R, -.25, -.06, -.6, d=.03)
@w("小费", 14, 28, 1)
def _(): platter(0, 0, 0, 1.2, "#5a5562", "metall"); [(zyl(x, y, z, .28, .09, "gold"), zyl(x, y, z + .03, .2, .07, "#ffd86a")) for x, y, z in ((.15, -.3, .13), (.55, 0, .13), (.38, -.18, .22), (.3, -.45, .32))]; box(-.35, .2, .14, .95, .5, .03, "#7fc98a", .01, rz=15); zyl(-.35, .2, .15, .14, .04, "gruen")
@w("打包", 16, 16, 1)
def _(): 
    platte([(-.6, -.7), (.6, -.7), (.6, .75), (-.6, .75)], .7, "#c99a62", -.2, .2, .1, r=.03); [rohr([(-.42, y, .75), (-.38, y, 1.15), (-.02, y, 1.15), (.02, y, .75)], .035, "#8a5f30", weich=True) for y in (-.05, .45)]; gabel_v(-.33, -.19, .1, .6, "weiss"); messer_v(-.07, -.19, .1, .6, "weiss"); burger(1.0, -.4, -.3, .42)
@w("预订", 14, 12, 1)
def _(): tisch(0, 0, -.9, 1.9, 1.1, .95, "holz"); platte([(-.55, 0), (.55, 0), (.42, .5), (-.42, .5)], .06, R, 0, -.25, .1, rx=75, r=.01); text("RESERVED", .19, "weiss", 0, -.27, .36, rx=75, d=.02); weinglas("glas", -.65, .15, .55, .45); weinglas("glas", .65, .15, .55, .45)
@w("推荐", 14, 16, 1)
def _():
    from essen2 import salatblatt
    from w_e2gemuese import tomate
    from handmodell import hand3, HOCH
    schale(-.35, 0, -.9, .9, "blau")
    with T(-.35, 0, .02, s=.86):
        kugel(0, 0, -.25, .8, "#3f8f35", (1, 1, .45))
        for n, L, W, k, f, z, r0, s in ((8, .75, .42, 58, "#3f9a35", -.35, .35, 0), (6, .65, .38, 38, "#6cc04a", -.15, .2, 25), (4, .5, .3, 20, "#9ed565", .0, .08, 50)):
            for i in range(n): salatblatt(s + 360 / n * i, L, W, k, f, z, r0, seed=i * 2.1 + s)
        for x, y, z in ((-.5, -.52, .16), (.12, -.68, .14), (.6, -.3, .2), (-.1, -.2, .48)): kugel(x, y, z, .2, R)
    [platte([((.17 if i % 2 == 0 else .07) * math.sin(math.pi * i / 5), (.17 if i % 2 == 0 else .07) * math.cos(math.pi * i / 5)) for i in range(10)], .07, "gelb", -.95 + .4 * k, -.1, 1.08, r=.01) for k in range(4)]
    hand3(h=HOCH, x=1.0, y=-.4, z=-.3, rz=180, ry=90, s=.95, dick=.03, arm=.3)
@w("尝", 14, 8, 1)
def _(): kopf(-.2, 0, 0, 1, mund="o", augen="auf"); loeffel(.35, -1.25, -.6, R, .75, 0); text("?", 1.15, "gelb", 1.25, -.3, .55, d=.09)
@w("请客", 8, 10, 1)
def _():
    tisch(0, 0, 0, 1.3, .8, .75, "holz"); mensch(-1.05, 0, 0, rz=68, hemd=R, re=(.3, -.45, 1.1), li=(-.4, -.15, .7), mund="froh", **MANN); muenze(0, -.1, 1.72, .3, 0, 0)
    with blass(): mensch(1.05, 0, 0, rz=-68, mund="froh", rock="grau", **FRAU)
    platter(0, 0, .82, .45); burger(0, 0, 1.02, .22)
@w("筷子", 14, 26)
def _(): [platte([(-1.35, -.03), (1.35, -.075), (1.35, .075), (-1.35, .03)], .12, R, 0, y, .1, rx=0, rz=r, r=.03) for y, r in ((.14, 24), (-.18, 18))]; box(.85, .2, -.08, .2, .75, .2, "weiss", .07, rz=20)
@w("碗", 14, 20)
def _(): schale(0, 0, -.6, 1.1, R); rohr([(.93 * math.cos(a), .93 * math.sin(a), .1 + (.04 if i % 2 else -.04)) for i, a in enumerate([2 * math.pi * i / 40 for i in range(40)])], .025, "gold", True)
@w("盘子", 14, 40)
def _(): platter(0, 0, 0, 1.2, "weiss", "blau")
@w("杯子", 14, 16)
def _(): tasse(-.6, .2, -.35, 1.05, R, "#f3e9dc", False); glas(.75, -.25, -.6, .8, "#8fd4ff", 1.6, .55)
@w("勺子", 14, 30)
def _():
    with T(-.6, 0, 0, rz=28): loeffel(0, 0, 0, None, 1.35)
def flach(pt, x, d=.09, f="metall"): platte(pt, d, f, x, 0, 0, rx=0, r=.03)
@w("叉子", 0, 62)
def _():
    from runde3 import gabel4; gabel4(rz=-32, f="#7d8396")
@w("刀", 0, 62)
def _():
    from modell import messer3; messer3(rz=-32)
@w("茶壶", 14, 16)
def _(): kugel(0, 0, 0, .75, R, (1.1, 1.1, .9)); zyl(0, 0, .66, .36, .09, "#c4232d"); kugel(0, 0, .82, .11, "gold"); rohr([(-.7, 0, -.15), (-1.0, 0, .05), (-1.2, 0, .5)], .13, R, weich=True); rohr([(.7, 0, .35), (1.2, 0, .4), (1.15, 0, -.2), (.72, 0, -.3)], .09, R, weich=True); zyl(0, 0, -.66, .45, .08, "#c4232d"); bluete(0, -.8, .05, .5, "gold", "weiss", 6, rx=88); tasse(1.0, -.85, -.72, .42, "weiss", "#b8651f", False)
@w("酒杯", 14, 10)
def _(): weinglas(h=.45)
@w("吸管", 14, 10)
def _():
    with blass(): glas(0, 0, -.9, 1.1, "orange", 1.4, .7)
    rohr([(.0, 0, .1), (.25, 0, 1.25), (.85, 0, 1.45)], .09, R); [ring(.03 + .1 * i, 0, .3 + .45 * i * .95, .092, .02, "weiss", "z", ry=12) for i in range(3)]
@w("牙签", 14, 18)
def _(): zyl(-.3, .2, -.3, .42, .8, "hblau"); [stab((-.3 + .3 * k * math.cos(a), .2 + .3 * k * math.sin(a), -.1), (-.3 + .42 * k * math.cos(a), .2 + .42 * k * math.sin(a), .65), .025, "hholz", .006) for i, (a, k) in enumerate([(i * 2.4, math.sqrt(i / 20)) for i in range(20)])]; stab((.25, -.55, -.65), (1.25, -.45, -.25), .05, R, .008); stab((.27, -.55, -.64), (.1, -.57, -.72), .05, R, .008)
@w("咖啡馆", 16, 10)
def _(): laden(lambda: tasse(0, -.05, 1.2, .85, R, "#4a2513", False), "#8a5a2a")
@w("酒吧", 16, 10)
def _(): laden(lambda: (weinglas("#ff5d9e", -.3, 0, 1.75, .55), with_bier(.35, 0, 1.62, .5)), "#5b3fa8", "#4a4560")
@w("茶馆", 16, 10)
def _():
    laden(lambda: None, "gruen"); [platte([(-1.45, 0), (1.45, 0), (1.05, .4), (-1.05, .4)], .9, "dgruen", 0, .4, 1.1, r=.04)]; [rohr([(k * 1.35, y, 1.12), (k * 1.55, y, 1.2), (k * 1.62, y, 1.38)], .06, "dgruen", weich=True) for k in (-1, 1) for y in (-.05, .85)]
    kugel(0, -.1, 1.85, .33, R, (1.1, .7, .9)); kugel(0, -.1, 2.18, .07, "gold"); rohr([(-.3, -.1, 1.8), (-.5, -.1, 1.9), (-.55, -.1, 2.08)], .06, R, weich=True); rohr([(.3, -.1, 2.0), (.55, -.1, 1.98), (.5, -.1, 1.72), (.3, -.1, 1.7)], .045, R, weich=True)
@w("面包店", 16, 10)
def _(): laden(lambda: brezel(0, -.1, 1.72, .5), "orange")
def brezel(x, y, z, s):
    with T(x, y, z, s=s): rohr([(-.45, -.1, -.62), (.05, -.12, -.1), (.55, 0, .5), (1.0, 0, .3), (.95, 0, -.3), (.45, 0, -.8), (0, 0, -.85), (-.45, 0, -.8), (-.95, 0, -.3), (-1.0, 0, .3), (-.55, 0, .5), (-.05, .08, -.1), (.45, -.1, -.62)], .19, "#b8651f", weich=True)
@w("吧台", 18, 14)
def _(): box(0, 0, -.3, 2.4, .7, 1.1, R, .05); box(0, -.05, .3, 2.6, .95, .13, "dbraun", .04); [box(-.8 + .8 * i, -.36, -.3, .65, .05, .75, "#d8303a", .04) for i in range(3)]; [(zyl(x, -.95, -.2, .27, .12, "schwarz"), stab((x, -.95, -.25), (x, -.95, -.8), .05, "metall"), zyl(x, -.95, -.85, .24, .05, "metall")) for x in (-.65, .65)]; weinflasche(x=-.7, y=.1, z=.78, s=.38); with_bier(.15, 0, .65, .3); weinglas("#ff5d9e", .75, 0, .7, .36)
@w("拿铁", 14, 14)
def _(): rot([(0, -.95), (.4, -.95), (.44, -.3), (0, -.3)], "weiss"); rot([(0, -.3), (.44, -.3), (.48, .3), (0, .3)], "#b8794a"); rot([(0, .3), (.48, .3), (.51, .75), (0, .75)], "#fff3e2"); kugel(0, 0, .75, .5, "#fffaf0", (1, 1, .35)); ring(0, 0, .8, .53, .025, "#e6f3fb"); rohr([(.45, 0, .35), (.85, 0, .3), (.8, 0, -.4), (.42, 0, -.45)], .06, "#dcecf5", weich=True); [kugel(x, y, .9, .04, "#8a4519", (1.4, 1, .5)) for x, y in ((-.15, -.1), (.1, .1), (.12, -.2), (-.1, .2), (0, 0))]; platter(0, 0, -1.08, .85)
@w("浓缩咖啡", 14, 26)
def _(): tasse(0, 0, -.3, .95, R, "#4a2513"); zyl(0, 0, .39, .42, .02, "#8a5426"); zyl(0, 0, .4, .3, .02, "#5a2f16"); loeffel(.0, -.72, -.15, None, .45, 15); dampfen(0, .1, .6, 2)
