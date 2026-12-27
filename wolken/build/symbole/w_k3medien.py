from dinge import *
from w_b4bewerbung import megafon, BLASS, kurve
from w_b3berufe import mik, schlips
from w_s5sehenswertes import kamera
def tv(x=0, y=0, z=0, s=1, fn=None, bild="#a9dcfa", rahmen="schwarz"):
    """Flachbildfernseher; fn() malt (Mitte 0, vorn bei y = -.1, Fläche 2.3 x 1.3)."""
    with T(x, y, z, s=s): box(0, 0, 0, 2.5, .12, 1.5, rahmen, .05); box(0, -.05, 0, 2.36, .05, 1.36, bild, .02); [stab((k * .7, 0, -.72), (k * .8, 0, -.95), .05, "dgrau") for k in (-1, 1)]; [box(k * .8, 0, -.96, .12, .55, .05, "dgrau", .02) for k in (-1, 1)]; fn and fn()
def halb(x, z, s=1, hemd="dblau", krawatte=True, **k): 
    """Brustbild auf Bildschirm."""
    with T(x, -.16, z, s=s): platte([(-.45, -.5), (.45, -.5), (.4, -.12), (.2, .02), (-.2, .02), (-.4, -.12)], .12, hemd, r=.03); krawatte and platte([(-.05, .0), (.05, .0), (.06, -.35), (0, -.42), (-.06, -.35)], .05, R, 0, -.08, 0, r=.01); kopf(0, 0, .3, .3, **k)
@w("新闻", 14, 8, 1)
def _(): tv(fn=lambda: (halb(-.55, -.12, .95, **MANN), box(0, -.13, -.52, 2.3, .06, .26, R, .02), text("NEWS", .22, "weiss", -.6, -.17, -.52, d=.01), stab((-.15, -.17, -.52), (.95, -.17, -.52), .03, "weiss"), globus_(.6, .15)))
def globus_(x, z):
    from w_k2internet import netzkugel
    netzkugel(x, -.05, z, .42, "blau", "weiss")
@w("消息", 14, 10, 1)
def _(): sprech(0, 0, 0, 1.7, 1.1, R, -1); stab((0, -.1, .32), (0, -.1, -.05), .09, "weiss"); kugel(0, -.1, -.28, .1, "weiss")
@w("信息", 14, 10, 1)
def _(): zyl(0, 0, 0, 1.0, .22, "blau", "y"); stab((0, -.15, -.5), (0, -.15, .12), .12, "weiss"); stab((-.18, -.15, .12), (0, -.15, .12), .1, "weiss"); stab((-.22, -.15, -.52), (.22, -.15, -.52), .1, "weiss"); kugel(0, -.15, .5, .15, "weiss")
@w("广告", 16, 10, 1)
def _():
    from w_e4getraenke import dose
    box(0, 0, .7, 2.6, .14, 1.5, "dgrau", .03); box(0, -.06, .7, 2.42, .06, 1.32, "gelb", .02); [stab((k * .8, .05, .0), (k * .8, .05, -1.0), .08, "stahl") for k in (-1, 1)]
    with T(-.72, -.3, .7, ry=-10, s=.62): dose(f=R); zyl(0, -.5, 0, .22, .06, "weiss", "y")
    text("NEU!", .56, R, .42, -.12, .72, d=.03)
@w("媒体", 14, 10, 1)
def _(): tv(-.2, .4, .45, .62, fn=lambda: play_(0, 0, .3)); zeitung(-.85, -.2, -.5, .5); handy(.95, -.15, .0, .5); radio_(.15, -.35, -.72, .42)
def play_(x, z, r): zyl(x, -.12, z, r, .08, R, "y"); platte([(-r * .35, -r * .5), (r * .55, 0), (-r * .35, r * .5)], .06, "weiss", x, -.18, z, r=.015)
def radio_(x=0, y=0, z=0, s=1, f=R, ant=True):
    with T(x, y, z, s=s): 
        box(0, 0, 0, 2.2, .65, 1.25, f, .16); zyl(-.55, -.32, -.05, .43, .08, "dgrau", "y"); [ring(-.55, -.37, -.05, r, .02, "hgrau", "y") for r in (.12, .24, .36)]; box(.5, -.32, .25, .8, .06, .3, "creme", .03); stab((.6, -.37, .13), (.6, -.37, .37), .02, R); [zyl(.25 + .5 * i, -.36, -.25, .14, .12, "weiss", "y") for i in range(2)]; ant and (stab((.85, .1, .6), (1.35, .1, 1.6), .03, "metall"), kugel(1.35, .1, 1.6, .06, "metall")); rohr([(-.8, 0, .6), (-.8, 0, .85), (.5, 0, .85), (.5, 0, .6)], .05, "dgrau")
@w("采访", 10, 8, 1)
def _():
    mensch(-.95, 0, 0, rz=62, hemd=R, li=(-.12, -.62, 1.3), **FRAU); mik((-.42, -.32, 1.22), (-.02, -.32, 1.5)); mensch(.85, 0, 0, rz=-62, hemd="blau", mund="o", **MANN)
    sprech(.75, 0, 2.5, 1.0, .5, "weiss", 1); [kugel(.5 + .25 * i, -.1, 2.5, .065, "dgrau") for i in range(3)]
@w("报道", 14, 10, 1)
def _():
    mensch(-.95, 0, 0, rz=62, hemd=R, li=(-.08, -.42, 1.2), mund="o", **FRAU); mik((-.62, -.26, 1.18), (-.48, -.2, 1.42)); filmkamera(1.0, -.1, 1.55, .85)
def filmkamera(x, y, z, s=1):
    with T(x, y, z, s=s): box(0, 0, 0, 1.0, .45, .6, "schwarz", .06); zyl(-.65, 0, 0, .22, .35, "dgrau", "x"); zyl(-.83, 0, 0, .18, .05, "#5fa8e0", "x"); box(.1, 0, .42, .7, .12, .1, "dgrau", .03); kugel(.35, -.24, .2, .05, "leucht:rot"); [stab((0, 0, -.3), (a, b, -1.65), .04, "dgrau") for a, b in ((-.5, -.3), (.5, -.3), (0, .5))]
@w("头条", 14, 10)
def _(): 
    [box(.03 * i, .05 * i, -.02 * i, 1.7, .05, 2.1, "weiss" if i == 0 else "hgrau", .01) for i in range(2)]; box(0, -.05, .55, 1.5, .06, .55, R, .02); text("WOW!", .42, "weiss", 0, -.1, .55, d=.01); box(-.38, -.03, -.05, .7, .03, .5, "hgrau", .01); [stab((.1, -.03, .13 - .13 * i), (.72, -.03, .13 - .13 * i), .02, "grau") for i in range(4)]; [stab((-.72, -.03, -.5 - .13 * i), (.72, -.03, -.5 - .13 * i), .02, "grau") for i in range(4)]
@w("电视", 18, 10)
def _():
    tv(rahmen=R); zyl(0, .1, .79, .22, .12, "dgrau"); [(stab((0, .1, .82), (k * .75, .1, 1.7), .035, "stahl"), kugel(k * .75, .1, 1.7, .07, R)) for k in (-1, 1)]
@w("节目", 14, 10, 1)
def _(): tv(0, .2, .2, .85, fn=lambda: play_(0, 0, .35)); brett_(1.0, -.45, -.45, .6, 4, False)
@w("频道", 14, 10, 1)
def _(): tv(-.2, .2, .1, .85, fn=lambda: [(box(-.75 + .75 * i, -.1, 0, .62, .06, .62, f, .05), text(str(i + 1), .4, "weiss", -.75 + .75 * i, -.15, 0, d=.02)) for i, f in enumerate(("blau", R, "gruen"))]); fernb(1.1, -.6, -.35, .75)
def fernb(x, y, z, s=1):
    with T(x, y, z, ry=14, s=s): box(0, 0, 0, .5, .22, 1.6, "schwarz", .1); zyl(0, -.12, .6, .1, .06, R, "y"); [box(-.13 + .13 * i, -.12, .3 - .17 * j, .09, .06, .1, "weiss", .02) for i in range(3) for j in range(4)]; zyl(0, -.12, -.5, .14, .05, "grau", "y")
@w("电视剧", 14, 10, 1)
def _(): tv(fn=lambda: (box(0, -.08, 0, 2.3, .03, 1.3, "#ffc9da", .01), kopf(-.38, -.3, -.12, .4, rz=25, **MANN), kopf(.38, -.3, -.12, .4, rz=-25, **FRAU), herz(0, -.3, .42, .2)))
@w("主持人", 14, 10)
def _(): mensch(0, 0, 0, hemd="dblau", hose="dblau", re=(.28, -.42, 1.2), li=(-.65, -.15, 1.25), mund="froh", **MANN); schlips(0, 0, R); mik((.24, -.44, 1.1), (.12, -.5, 1.35), "dgrau", R); [box(-.72 - .02 * i, -.25, 1.4, .34, .03, .24, "weiss", .01, ry=-10 + 8 * i) for i in range(2)]
@w("纪录片", 14, 10, 1)
def _(): 
    def f(): box(0, -.08, -.42, 2.3, .03, .48, "#d9b04a", .005); zyl(.75, -.09, .3, .2, .03, "gelb", "y"); elefant(-.15, -.2, -.12, .55)
    tv(fn=f)
def elefant(x, y, z, s=1, f="dgrau"):
    with T(x, y, z, s=s): kugel(.2, 0, .1, .6, f, (1.2, .5, .85)); [stab((a, b, -.1), (a, b, -.62), .15, f) for a, b in ((-.2, -.1), (.62, -.1), (0, .1), (.8, .1))]; kugel(-.65, 0, .35, .4, f, (1, .6, 1)); kugel(-.45, -.2, .35, .33, "grau", (.8, .3, 1.1)); rohr([(-.95, 0, .3), (-1.15, 0, -.05), (-1.1, 0, -.4), (-1.3, 0, -.5)], .11, f, weich=True); kugel(-.82, -.22, .45, .05, "schwarz"); stab((-.9, -.14, .15), (-1.2, -.18, .12), .045, "weiss", .015)
@w("动画片", 14, 10, 1)
def _(): tv(fn=lambda: (box(0, -.08, 0, 2.3, .03, 1.3, "#ffe07a", .01), maus_kopf(0, -.35, -.1, .5)))
def maus_kopf(x, y, z, s): 
    with T(x, y, z, s=s): kopf(0, 0, 0, 1, haut_="hgrau", ohren=False, nase=False, stil=None, haar="hgrau", mund="froh"); [(kugel(k * .85, .1, .95, .55, "hgrau", (1, .4, 1)), kugel(k * .85, -.08, .95, .38, "rosa", (1, .4, 1))) for k in (-1, 1)]; kugel(0, -1.08, -.02, .17, R)
@w("直播", 14, 10, 1)
def _(): tv(fn=lambda: (halb(.35, -.2, 1.0, "gelb", False, **{**FRAU, "mund": "froh"}), box(-.7, -.12, .42, .72, .08, .32, R, .05), text("LIVE", .23, "weiss", -.62, -.17, .42, d=.01), kugel(-.97, -.17, .42, .05, "weiss")))
@w("天气预报", 14, 10)
def _(): 
    from w_s1stadt import sonne_
    from w_m5gefuehle import wolke
    def f():
        sonne_s(-.7, .15, .3); wolke(.1, -.18, .15, .42, "weiss"); wolke(.8, -.18, .2, .42, "grau"); [tropfen(.65 + .15 * i, -.2, -.12 - .08 * (i % 2), .22) for i in range(3)]; [text(t, .2, "schwarz", x, -.13, -.45, d=.01) for x, t in ((-.7, "24°"), (.08, "18°"), (.8, "12°"))]
    tv(fn=f)
def sonne_s(x, z, r, y=-.16): kugel(x, y, z, r * .6, "gelb", (1, .4, 1)); [stab((x + r * .78 * math.cos(a), y, z + r * .78 * math.sin(a)), (x + r * 1.05 * math.cos(a), y, z + r * 1.05 * math.sin(a)), r * .08, "gelb") for a in [math.pi / 4 * i for i in range(8)]]
@w("字幕", 14, 10, 1)
def _(): tv(fn=lambda: (kopf(0, -.3, .15, .42, mund="o", **FRAU), box(0, -.55, -.48, 1.9, .06, .3, "schwarz", .03), text("Hallo!", .25, "gelb", 0, -.6, -.48, d=.01)))
@w("广播", 14, 10, 1)
def _(): 
    stab((0, .1, -1.2), (0, .1, .9), .07, "stahl"); [(rot([(0, -.35), (.14, -.35), (.45, .4), (.4, .42), (.1, -.25)], R, k * .55, 0, .55, ry=k * 90), box(k * .14, 0, .55, .3, .22, .25, "dgrau", .04)) for k in (-1, 1)]; [rohr([(k * (.75 + r) * math.cos(a) * 1.1, 0, .55 + (.75 + r) * math.sin(a)) for a in (-.35, -.12, .12, .35)], .045, "gelb", weich=True) for k in (-1, 1) for r in (.4, .62)]
@w("收音机", 18, 10)
def _(): radio_()
@w("电台", 14, 10, 1)
def _(): box(0, 0, -.85, 1.9, .8, .5, "holz", .04); mensch(0, .5, -1.0, hemd=R, li=(-.35, -.3, 1.0), re=(.35, -.3, 1.0), mund="o", **MANN); rohr([(.42 * math.cos(math.radians(a)), .5, .66 + .42 * math.sin(math.radians(a))) for a in range(0, 181, 20)], .05, "schwarz", weich=True); [kugel(k * .42, .48, .62, .13, "schwarz", (.7, 1, 1.2)) for k in (-1, 1)]; studiomik(-.62, -.15, -.1, .55); box(0, -.42, -.85, 1.0, .04, .3, R, .03); text("ON AIR", .2, "weiss", 0, -.46, -.85, d=.01)
def studiomik(x, y, z, s=1, f="dgrau"):
    with T(x, y, z, s=s): stab((0, 0, -.35), (0, 0, .35), .27, "metall"); [ring(0, 0, h, .28, .025, f) for h in (-.25, 0, .25)]; zyl(0, 0, -.38, .3, .14, f); stab((0, 0, -.4), (0, 0, -.9), .05, f); zyl(0, 0, -.92, .35, .07, f)
@w("播客", 14, 10, 1)
def _(): studiomik(-.35, 0, .1, 1.15, R); rohr([(.75 + .42 * math.cos(math.radians(a)), -.1, -.1 + .42 * math.sin(math.radians(a))) for a in range(0, 181, 15)], .06, "schwarz", weich=True); [zyl(.75 + k * .42, -.1, -.2, .18, .16, "schwarz", "x") for k in (-1, 1)]
@w("听众", 12, 10, 1)
def _():
    [(kopf(x, y, z, .5, augen="zu", mund="lach", **t), rohr([(x + .56 * math.cos(math.radians(a)), y, z + .56 * math.sin(math.radians(a))) for a in range(0, 181, 15)], .06, R, weich=True), [zyl(x + k * .55, y, z - .02, .17, .14, R, "x") for k in (-1, 1)]) for x, y, z, t in ((-.78, 0, 0, MANN), (.78, 0, 0, FRAU), (0, .5, 1.05, dict(stil="kurz", haar="#c98a2e")))]
@w("天线", 18, 6)
def _(): [stab((.38 * math.cos(a), .38 * math.sin(a), -1.3), (0, 0, .9), .035, R) for a in [math.radians(45 + 90 * i) for i in range(4)]]; [rohr([(q * math.cos(a), q * math.sin(a), z) for a in [math.radians(45 + 90 * i) for i in range(4)]], .025, R, zu=True) for z, q in ((-.85, .3), (-.4, .225), (.05, .147), (.45, .078))]; kugel(0, 0, 1.0, .1, "leucht:rot"); [rohr([(k * r * math.cos(a), 0, 1.0 + r * math.sin(a)) for a in (-.6, -.3, 0, .3, .6)], .045, "gelb", weich=True) for k in (-1, 1) for r in (.35, .6)]
@w("报纸", 16, 12)
def _(): zeitung(s=1.1)
@w("杂志", 18, 12)
def _(): box(0, .02, 0, 1.6, .1, 2.1, "weiss", .02); box(0, -.03, 0, 1.6, .06, 2.1, R, .02); text("STYLE", .42, "weiss", 0, -.08, .76, d=.01); halb(-.05, -.42, 1.25, "gelb", False, **FRAU); [stab((.35, -.08, -.0 - .14 * i), (.7, -.08, -.0 - .14 * i), .025, "gelb") for i in range(0)]
@w("出版社", 16, 12, 1)
def _(): box(0, .3, 1.0, 1.9, .9, 2.0, "grau", .04); fenster(-.88, .88, .9, 1.8, 5, 3, -.16, "hgrau"); box(0, -.17, .3, .5, .05, .58, "dgrau", .02); [buch(-.62 + .16 * i, -.55, .32, rz=90, s=.42, f=f) for i, f in enumerate((R, "blau", "gelb"))]; buch(.0, .3, 2.45, s=.62, f=R)
@w("印刷", 20, 14, 1)
def _(): [box(k * .95, 0, 0, .2, 1.0, 1.7, "dgrau", .05) for k in (-1, 1)]; [zyl(0, 0, z, .3, 1.7, f, "x") for z, f in ((.42, R), (-.2, "metall"))]; haut(lambda u, v: (-.7 + 1.4 * u, -.35 - 1.1 * v, .1 - .55 * v ** 1.6), "weiss", 4, 12, .03); [stab((-.5, -.75 - .17 * i, -.05 - .13 * i), (.5, -.75 - .17 * i, -.05 - .13 * i), .02, "schwarz") for i in range(3)]
@w("标题", 14, 10, 1)
def _(): box(0, 0, 0, 1.7, .06, 2.0, "weiss", .02); box(0, -.04, .62, 1.4, .06, .42, R, .04); text("TITEL", .32, "weiss", 0, -.09, .62, d=.01); [stab((-.65, -.04, .15 - .2 * i), (.65 - .4 * (i == 4), -.04, .15 - .2 * i), .03, "hgrau") for i in range(5)]
@w("文章", 14, 10, 1)
def _(): box(0, 0, 0, 1.7, .06, 2.0, "weiss", .02); box(-.2, -.04, .75, .95, .04, .14, "dgrau", .02); [stab((-.65, -.05, .45 - .2 * i), (.65 - .5 * (i in (2, 6)), -.05, .45 - .2 * i), .035, R) for i in range(7)]
@w("读者", 14, 10)
def _(): mensch(-.0, .2, .05, sitzt=True, hemd=R, li=(-.42, -.45, 1.0), re=(.42, -.45, 1.0), **OMA); box(0, .35, .3, 1.15, .75, .4, "blau", .14); box(0, .72, .75, 1.15, .25, 1.2, "blau", .14); [box(k * .55, .3, .5, .22, .75, .6, "blau", .1) for k in (-1, 1)]; zeitung_auf(0, -.4, .98, .5)
def zeitung_auf(x, y, z, s): 
    with T(x, y, z, s=s): [box(k * .58, 0, 0, 1.15, .04, 1.1, "weiss", .005, rz=k * 14) for k in (-1, 1)]; text("NEWS", .3, R, .55, -.12, .34, rz=14, d=.005); [stab((-1.0, -.0 + .0, .3 - .2 * i), (-.2, -.13 + .1, .3 - .2 * i), .02, "grau") for i in range(4)]
@w("订阅", 14, 10, 1)
def _(): zeitung(-.3, .1, 0, .95); bogenpfeil(.75, -.3, -.45, .42, 20, 165, R, .06, .18); bogenpfeil(.75, -.3, -.45, .42, 200, 345, R, .06, .18)
@w("漫画", 14, 10)
def _(): 
    box(0, .02, 0, 1.75, .1, 2.1, "weiss", .02); box(-.4, -.04, .5, .82, .04, .9, "hblau", .01); box(.45, -.04, .5, .72, .04, .9, "gelb", .01); box(0, -.04, -.5, 1.62, .04, .9, "#ffb3a8", .01); kopf(-.4, -.15, .38, .26, mund="froh", stil="igel"); p = [((.42 if i % 2 == 0 else .24) * math.sin(math.pi * i / 9), (.36 if i % 2 == 0 else .22) * math.cos(math.pi * i / 9)) for i in range(18)]; platte(p, .06, R, .45, -.09, .5, r=.005); text("BUM", .2, "weiss", .45, -.14, .5, d=.01); kopf(-.4, -.15, -.6, .24, mund="o", augen="weit", stil="lang"); sprech(.32, -.1, -.4, .75, .4, "weiss", -1); text("Oh!", .24, "schwarz", .32, -.19, -.4, d=.01)
