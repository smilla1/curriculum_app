from dinge import *
from w_m7kleidung import oberteil, hose, kragen
from mehr import *
@w("教室", 20, 20)
def _(): box(0, 1.2, 1.1, 3.4, .1, 2.2, "creme", .02); box(0, 0, -.05, 3.4, 2.5, .1, "#e6cfa8", .02); tafel(0, 1.1, 1.3, 1.9, 1.0); [(pult(x, y, 0, .62), stuhl(x, y - .42, 0, 180, .42, R)) for x in (-1.0, 0, 1.0) for y in (.3, -.6)]
@w("黑板", 16, 10)
def _(): tafel(0, 0, 0, 2.6, 1.6); text("ABC", .5, "weiss", 0, -.09, .15, d=.01); box(-.6, -.15, -.78, .3, .1, .1, "gelb", .02); [stab((.2 + .3 * i, -.16, -.8), (.4 + .3 * i, -.16, -.8), .03, f) for i, f in enumerate(("weiss", R))]
@w("学生", 18, 8)
def _():
    schulkind(ranzen=True, li=(-.42, -.2, .7), re=(.42, -.2, .7), mund="froh")
@w("校长", 16, 10, 1)
def _(): 
    with blass(): haus_schule(.0, .9, 0, .95)
    mensch(0, -.7, 0, s=.95, hemd="schwarz", hose="schwarz", brille="dgrau", **MANN); platte([(-.1, .1), (.1, .1), (.04, 0), (.08, -.35), (0, -.45), (-.08, -.35), (-.04, 0)], .05, R, 0, -.98, 1.08, r=.01)
@w("班", 14, 16, 1)
def _(): tafel(0, 1.1, 1.45, 1.6, .9); text("1A", .5, "weiss", 0, 1.0, 1.48, d=.01); [mensch(-.9 + .6 * i + .3 * (j % 2), .5 - .55 * j, 0, hemd=R, s=.85, **(JUNGE if (i + j) % 2 else MAED)) for j in range(2) for i in range(4 - (j % 2))]
@w("年级", 16, 12, 1)
def _():
    [(box(-1.05 + .7 * i, 0, .2 + .2 * i, .7, .8, .4 + .4 * i, R if i == 2 else "grau", .03), text(str(i + 1), .42, "weiss", -1.05 + .7 * i, -.42, .2 + .2 * i, d=.02)) for i in range(4)]; schulkind(.35, 0, 1.2, s=.85)
@w("粉笔", 16, 12)
def _():
    box(0, .3, .35, 2.7, .12, 1.7, "holz", .04); box(0, .24, .35, 2.45, .1, 1.45, "#2f6b4f", .02); box(0, .1, -.55, 2.7, .4, .1, "holz", .03)
    rohr([(-1.0 + .1 * i, .175, .45 + .28 * math.sin(i * .95)) for i in range(17)], .045, "weiss", weich=True)
    with T(.72, -.02, .33, ry=38, rx=-20): zyl(0, 0, .42, .11, .85, "weiss", b=.02)
    [zyl(x, .02, -.42, .085, .5, f, "x", b=.015) for x, f in ((-.85, R), (-.2, "gelb"))]
@w("课桌", 28, 16)
def _():
    pult(0, 0, 0, 1.35); stuhl(0, 1.0, 0, 0, 1.3, "grau", "dgrau")
    with T(1.02, 0, .55): box(0, 0, 0, .28, .72, .74, R, .1); box(.12, 0, .16, .12, .74, .42, "#c4232d", .06); [box(.19, k * .2, -.04, .04, .1, .12, "gold", .02) for k in (-1, 1)]; ring(0, 0, .4, .12, .03, "#c4232d", "x")
@w("上课", 14, 10, 1)
def _(): tafel(0, .8, 1.5, 2.2, 1.2); text("1+1", .5, "weiss", .25, .7, 1.55, d=.01); mensch(-.9, .25, 0, hemd=R, re=(.55, .0, 1.5), **FRAU); [mensch(x, -.75, 0, 180, hemd="grau", haut_="haut", s=.8, **JUNGE) for x in (.35, 1.1)]
@w("下课", 14, 10, 1)
def _(): glocke(-.95, 0, 1.55, .8); [mensch(x, y, 0, 40, hemd=f, bein=((-.05, -.28), (.05, .3)), li=(-.5, -.2, 1.5), re=(.5, -.2, 1.5), mund="froh", augen="froh", s=1.05, **t) for x, y, f, t in ((.1, -.3, R, JUNGE), (1.0, .2, "gelb", MAED))]
@w("小学", 16, 12)
def _():
    haus_schule(); box(0, -.29, .42, .57, .05, .87, "braun", .03); kugel(.18, -.33, .42, .035, "gold"); [mensch(x, -.9, 0, hemd=f, s=.62, **t) for x, f, t in ((-1.15, R, JUNGE), (-.62, "gelb", MAED))]
    X, Y_ = 1.05, -1.0  # Klettergerüst
    for y in (Y_ - .3, Y_ + .3): [stab((X + k * .5, y, 0), (X + k * .3, y, .85), .032, "blau") for k in (-1, 1)]; stab((X - .3, y, .85), (X + .3, y, .85), .032, "blau")
    [stab((X + k * (.5 - .2 * t), Y_ - .3, .85 * t), (X + k * (.5 - .2 * t), Y_ + .3, .85 * t), .026, "gelb") for k in (-1, 1) for t in (.3, .65)]; [stab((X - .3 + .2 * i, Y_ - .3, .85), (X - .3 + .2 * i, Y_ + .3, .85), .026, "gelb") for i in range(4)]
@w("中学", 16, 12)
def _():
    box(0, .4, .95, 3.0, 1.0, 1.9, "#d9b98a", .03); fenster(-1.4, 1.4, .75, 1.8, 6, 2, -.12, "#a9dcfa"); box(0, .4, 1.95, 3.15, 1.15, .14, R, .03); box(0, -.12, .32, .7, .05, .62, "dbraun", .02)
    [stab((k * .45, .3, 2.0), (k * .45, .3, 2.3), .05, "stahl") for k in (-1, 1)]; box(0, .28, 2.85, 1.35, .16, 1.2, R, .08); zeichen_("中", .85, "weiss", 0, .17, 2.85); [mensch(x, -.8, 0, hemd="weiss", s=.55, **t) for x, t in ((-1.1, MANN), (-.7, FRAU), (.95, MANN))]
@w("课程表", 14, 8)
def _():
    box(0, 0, 0, 2.0, .08, 1.7, "weiss", .04); box(0, -.03, .68, 2.0, .06, .34, R, .02); [text(t, .19, "weiss", -.72 + .36 * i, -.08, .68, d=.01) for i, t in enumerate(("Mo", "Di", "Mi", "Do", "Fr"))]
    q = ("blau", "gelb", "gruen", "orange", "lila"); [box(-.72 + .36 * i, -.05, .34 - .28 * j, .31, .04, .22, q[(i * 2 + j * 3) % 5] if (i, j) != (2, 4) else "hgrau", .02) for i in range(5) for j in range(5)]
def fach(fn, f=R): buch(0, .25, 0, s=1.25, f=f); fn()
@w("数学", 14, 10, 1)
def _(): [(box(x, 0, z, .85, .2, .85, f, .1), text(t, .7, "weiss", x, -.12, z, d=.03)) for x, z, t, f in ((-.48, .48, "+", R), (.48, .48, "-", "blau"), (-.48, -.48, "x", "gruen"), (.48, -.48, "=", "orange"))]
@w("历史", 14, 12, 1)
def _():
    from w_s5sehenswertes import saeule, krieger
    platte([(-1.15, 0), (.55, 0), (-.3, 1.35)], .9, "#e0b868", -.95, .5, 0, r=.02); [box(-1.25, .03 + .02 * i, .28 + .28 * i, 1.35 - .36 * i, .02, .02, "#b98d42", .002) for i in range(4)]
    saeule(.2, 0, 0, 1.75, .24, "weiss"); krieger(1.15, -.1, 0, .9)
    pfeil((-1.9, -.75, .05), (1.85, -.75, .05), R, .07, .22); [kugel(x, -.75, .05, .13, "weiss") for x in (-1.2, .2, 1.05)]
@w("体育", 14, 10, 1)
def _():
    from sport import fussball
    schulkind(-.35, 0, 0, 35, hemd="weiss", hose=R, bein=((-.1, -.35), (.1, .4)), li=(-.45, .25, 1.2), re=(.4, -.5, 1.3), mund="froh"); fussball(.85, -.5, .35, .35)
def ball(x, y, z, r):
    kugel(x, y, z, r, "weiss"); g = [(0, 0)] + [(1.15 * math.cos(a), 1.15 * math.sin(a)) for a in [2 * math.pi * i / 5 + .3 for i in range(5)]]
    for a, b in g:
        p = [(r * 1.0 * math.sin(a + .38 * math.cos(t)) * math.cos(b + .38 * math.sin(t)), r * 1.0 * math.sin(b + .38 * math.sin(t))) for t in [2 * math.pi * i / 5 + .3 for i in range(6)]]
        d = (math.sin(a) * math.cos(b * .8), -math.cos(a) * math.cos(b * .8), math.sin(b * .8)); kugel(x + d[0] * r * .8, y + d[1] * r * .8, z + d[2] * r * .8, r * .25, "schwarz")
@w("科学", 14, 10, 1)
def _(): 
    for w_ in (0, 60, 120):
        with T(ry=w_): rohr([(1.15 * math.cos(t), -.35 * math.sin(t) * 1.0, .42 * math.sin(t)) for t in [2 * math.pi * i / 30 for i in range(30)]], .045, "blau", zu=True)
    kugel(0, 0, 0, .27, R); [kugel(*p, .12, "gelb") for p in ((1.1, -.1, .12), (-.5, -.2, 1.0), (-.65, -.1, -.95))]
@w("汉语", 14, 10, 1)
def _(): buch(-.1, .25, 0, s=1.2, f=R); zeichen_("中", .85, "gelb", -.05, -.0, .0)
def zeichen_(t, g, f, x, y, z): 
    if t == "中": s = g / .85; [box(x, y, z + k * s, .66 * s, .08, .09 * s, f, .01) for k in (.25, -.1)]; [box(x + k * .29 * s, y, z + .075 * s, .09 * s, .08, .43 * s, f, .01) for k in (-1, 1)]; box(x, y - .03, z, .1 * s, .08, 1.0 * s, f, .01); 
@w("外语", 14, 10, 1)
def _(): [(sprech(x, y, z, 1.15, .75, f, s), text(t, .36, "weiss", x, y - .09, z, d=.02)) for x, y, z, f, t, s in ((-.55, .1, .55, R, "Hello", -1), (.5, -.1, -.1, "blau", "Hola", 1), (-.5, -.3, -.75, "gruen", "Ciao", -1))]
@w("语文", 10, 16, 1)
def _():
    from w_s1stadt import buch_auf
    buch_auf(0, 0, .3, 1.15, 62)
    with T(0, 0, .3, 62, s=1.15):
        box(-.56, .02, .3, .84, 1.2, .02, "weiss", .005)
        with T(-.56, .05, .33, rx=-90): zeichen_("中", .78, R, 0, 0, 0)
    stift((1.2, -.8, 1.35), (.55, -.85, .15), .09)
def flagge(x, y, z, art, s=1):
    with T(x, y, z, s=s):
        if art == "de": [box(0, 0, .3 - .3 * i, 1.5, .08, .3, f, .005) for i, f in enumerate(("schwarz", R, "gelb"))]
        if art == "gb":
            box(0, 0, 0, 1.5, .08, .9, "#1f3fa0", .01)
            for k in (-1, 1): stab_(k, .13, "weiss", -.045); stab_(k, .055, R, -.05)
            box(0, -.05, 0, 1.5, .03, .28, "weiss", .002); box(0, -.05, 0, .28, .03, .9, "weiss", .002); box(0, -.065, 0, 1.5, .03, .16, R, .002); box(0, -.065, 0, .16, .03, .9, R, .002)
def stab_(k, b, f, y): a = math.degrees(math.atan2(.9, 1.5)); l = math.hypot(.9, 1.5) - b * 1.6; box(0, y, 0, l, .02, b, f, .002, ry=k * a)
@w("英语", 14, 8, 1)
def _(): box(0, .1, 0, 1.75, .3, 2.1, "blau", .06); flagge(0, -.1, .35, "gb", .92); text("ABC", .42, "weiss", 0, -.07, -.55, d=.03)
@w("德语", 14, 8, 1)
def _(): box(0, .1, 0, 1.75, .3, 2.1, "gruen", .06); flagge(0, -.1, .35, "de", .92); text("ÄÖÜ", .42, "weiss", 0, -.07, -.55, d=.03)
def globus(x=0, y=0, z=0, s=1, staender=True, f="#3fa0ff"):
    with T(x, y, z, s=s):
        kugel(0, 0, 0, .95, f)
        for a, b, r, e in ((-.45, .45, .36, 1.2), (-.2, .15, .2, 1), (-.25, -.4, .28, .7), (.55, .5, .32, 1.3), (.6, .05, .25, .8), (.9, .3, .2, 1), (.5, -.5, .16, 1), (-1.1, .1, .25, .8), (1.3, -.3, .22, 1)): kugel(.72 * math.sin(a) * math.cos(b), -.72 * math.cos(a) * math.cos(b), .72 * math.sin(b), r, "gruen", (e, 1, 1))
        if staender: ring(0, 0, 0, 1.08, .05, "gold", "y"); stab((0, 0, -1.05), (0, 0, -1.4), .07, "gold"); zyl(0, 0, -1.42, .5, .1, "dbraun")
@w("地理", 14, 12, 1)
def _(): from runde3 import globus3; globus3()
@w("生物", 14, 12, 1)
def _(): 
    P = lambda k, t: (k * .42 * math.cos(t * 1.25 * math.pi * 2), -.42 * k * math.sin(t * 1.25 * math.pi * 2), -1.2 + 2.4 * t); n = 24
    with T(ry=20): [rohr([P(k, i / n) for i in range(n + 1)], .07, f, weich=True) for k, f in ((1, R), (-1, "blau"))]; [stab(P(1, i / 12), P(-1, i / 12), .035, "gelb") for i in range(13) if abs(math.cos(i / 12 * 1.25 * math.pi * 2)) > .2]
    blatt_(.7, -.2, -.6, .7, .3, "gruen", ry=-40)
@w("物理", 14, 10, 1)
def _(): 
    box(0, 0, 1.05, 2.2, .5, .08, "holz", .02); [stab((k * 1.0, 0, 1.05), (k * 1.0, 0, -.75), .05, "holz") for k in (-1, 1)]; box(0, 0, -.8, 2.4, .8, .1, "holz", .02)
    [(stab((x, 0, 1.0), (x + d, 0, z + .15), .015, "dgrau"), kugel(x + d, 0, z, .2, f)) for x, d, z, f in ((-.6, -.55, -.15, R), (-.2, 0, -.35, "metall"), (.2, 0, -.35, "metall"), (.6, 0, -.35, "metall"))]
@w("化学", 14, 10, 1)
def _(): kolben(-.35, .1, 0, 1.25, "gruen"); reagenz(.75, -.3, -.05, .85, R, .5, 0)
@w("美术", 14, 12, 1)
def _():
    platte(weichform([(-1.05, .1), (-.7, .7), (.1, .8), (.9, .5), (1.05, -.1), (.6, -.35), (.35, -.7), (-.4, -.75), (-.95, -.4)]), .12, "holz", r=.04); zyl(.45, -.02, -.3, .13, .16, "#2f2822", "y"); [kugel(x, -.1, z, .17, f, (1, .4, 1)) for x, z, f in ((-.7, .2, R), (-.35, .5, "gelb"), (.1, .55, "gruen"), (.55, .35, "blau"), (-.6, -.25, "lila"))]; pinsel((1.25, -.5, 1.15), (.1, -.35, -.35))
def pinsel(p, q, f=R):
    P, Q = Vector(p), Vector(q); n = lambda t: tuple(P + (Q - P) * t); stab(n(0), n(.72), .035, "holz", .06); stab(n(.7), n(.82), .07, "metall"); stab(n(.81), n(1), .075, f, .01)
@w("实验", 14, 10, 1)
def _(): mensch(-.65, .1, 0, hemd="weiss", re=(.45, -.45, 1.15), brille="blau", **FRAU); kolben(.55, -.4, 1.15, .62, R); [kugel(.55 + a, -.4, 1.75 + b, r, "#ffb0a8") for a, b, r in ((0, .05, .08), (.1, .28, .11), (-.06, .5, .14))]
@w("实验室", 20, 14)
def _(): box(0, 0, .42, 2.8, .9, .84, "weiss", .03); box(0, 0, .88, 2.95, 1.0, .08, "dgrau", .02); [box(-.95 + .95 * i, -.46, .42, .8, .04, .6, "hgrau", .02) for i in range(3)]; mikro_(-.85, 0, .92, .5); kolben(.05, -.1, 1.26, .55, "blau"); [reagenz(.65 + .22 * i, 0, 1.35, .5, f, .5) for i, f in enumerate((R, "gruen", "gelb"))]; box(.87, 0, 1.12, .8, .25, .08, "holz", .02); box(.87, 0, .95, .8, .25, .05, "holz", .01)
def mikro_(x, y, z, s=1, f="blau"):
    with T(x, y, z, s=s): box(0, .1, .08, 1.0, 1.0, .16, f, .06); rohr([(.35, .1, .15), (.62, .1, .6), (.55, .1, 1.15), (.15, .1, 1.45)], .13, f, weich=True); box(-.05, .1, .55, .75, .7, .07, "dgrau", .02); zyl(-.1, .1, .3, .12, .2, "hgrau"); stab((-.1, .1, .75), (-.1, .1, .95), .08, "metall"); stab((-.1, .1, .95), (-.1, .1, 1.75), .17, "weiss"); stab((-.1, .1, 1.75), (-.1, .1, 1.95), .13, "schwarz"); zyl(.5, -.05, .62, .16, .16, "dgrau", "y")
@w("显微镜", 24, 10)
def _(): mikro_(0, 0, 0, 1, R)
@w("试管", 14, 10)
def _(): reagenz(0, 0, 0, 1.2, R, .5, 14)
@w("放大镜", 14, 10)
def _(): lupe()
@w("温度计", 14, 10)
def _(): box(0, .05, 0, .8, .12, 2.4, "weiss", .1); stab((0, 0, -.75), (0, 0, .95), .1, "hgrau"); kugel(0, -.05, -.85, .2, R); stab((0, -.05, -.8), (0, -.05, .3), .07, R); [stab((.17, -.03, -.5 + .16 * i), (.32 if i % 2 else .25, -.03, -.5 + .16 * i), .014, "dgrau") for i in range(10)]
@w("护目镜", 18, 12)
def _(): 
    from essen import weichform; o = weichform([(-1.05, .1), (-.9, .5), (0, .5), (.9, .5), (1.05, .1), (.75, -.5), (.25, -.35), (0, -.15), (-.25, -.35), (-.75, -.5)]); platte(o, .4, R, 0, .1, 0, r=.08); platte([(a * .84, b * .78) for a, b in o], .1, "#a9dcfa", 0, -.14, .01, r=.03); rohr([(-1.0, .2, .05), (-1.2, .9, .15), (0, 1.5, .25), (1.2, .9, .15), (1.0, .2, .05)], .09, "dgrau", weich=True)
@w("课间", 14, 10, 1)
def _(): glocke(-.95, 0, 1.6, .75); mensch(.1, -.1, 0, hemd=R, re=(.32, -.45, 1.25), **MAED); from_apfel(.2, -.5, 1.05); mensch(1.05, .1, 0, hemd="blau", mund="froh", **JUNGE)
def from_apfel(x, y, z): from w_e2gemuese import apfel; apfel(x, y, z, .15)
@w("操场", 24, 28)
def _(): 
    o = lambda a, b: [(k * a + b * math.cos(t), b * math.sin(t)) for k, r in ((1, (-90, 91)), (-1, (90, 271))) for t in [math.radians(q) for q in range(r[0], r[1], 12)]]
    platte(o(.75, 1.2), .08, R, 0, 0, 0, rx=0, r=.01); [rohr([(a, b, .045) for a, b in o(.75, r)], .02, "weiss", zu=True) for r in (1.08, .94)]; platte(o(.75, .74), .06, "gruen", 0, 0, .05, rx=0, r=.005); ring(0, 0, .085, .25, .018, "weiss"); stab((0, -.72, .085), (0, .72, .085), .018, "weiss"); [rohr([(k * 1.2, -.25, .08), (k * 1.2, -.25, .4), (k * 1.2, .25, .4), (k * 1.2, .25, .08)], .025, "weiss") for k in (-1, 1)]
@w("食堂", 18, 16)
def _(): 
    box(0, .5, .45, 2.8, .6, .9, "stahl", .03); [box(-.95 + .63 * i, .4, .92, .5, .35, .06, f, .02) for i, f in enumerate(("gruen", "orange", "gelb", "braun"))]; mensch(0, 1.05, .15, hemd="weiss", **FRAU); zyl(0, 1.05, 2.27, .3, .3, "weiss", r2=.36); mensch(-.75, -.55, 0, 180, hemd=R, s=.95, re=(.3, -.5, 1.1), li=(-.3, -.5, 1.1), **MANN); box(-.75, -.02, 1.05, .75, .5, .05, R, .03)
@w("饭盒", 20, 34)
def _(): 
    box(0, 0, 0, 1.9, 1.3, .55, R, .15); box(0, 0, .2, 1.7, 1.1, .3, "#ffd9d6", .08); box(0, 0, .3, .05, 1.1, .16, R, .01); [box(-.45, -.22 + .4 * i, .42, .7, .34, .32, "#e8b46a", .06) for i in range(2)]; [box(-.45, -.22 + .4 * i, .46, .74, .1, .3, "gruen", .03) for i in range(2)]; tomate_(.3, .25); tomate_(.6, .2); moe_(.45, -.25)
def tomate_(x, y): from w_e2gemuese import tomate; tomate(x, y, .45, .17)
def moe_(x, y): [stab((x - .28, y + .13 * i, .42), (x + .25, y + .13 * i, .42), .06, "orange") for i in range(-1, 2)]
@w("校服", 14, 8)
def _(): oberteil("dblau"); platte([(-.28, .8), (.28, .8), (0, .1)], .05, "weiss", 0, -.13, 0, r=.01); platte([(-.08, .55), (.08, .55), (.03, .45), (.08, -.0), (0, -.12), (-.08, 0), (-.03, .45)], .06, R, 0, -.17, 0, r=.01); platte([(-.13, .15), (.13, .15), (.13, -.02), (0, -.17), (-.13, -.02)], .04, "gold", .38, -.14, .3, r=.01); [kugel(0, -.15, z, .04, "gold", (1, .5, 1)) for z in (-.3, -.55)]
@w("滑梯", 24, 16)
def _(): 
    haut(lambda u, v: (-.55 + 2.0 * u, -.32 + .64 * v, 1.45 - 1.38 * (3 * u * u - 2 * u ** 3)), R, 30, 6, .06); [rohr([(-.55 + 2.0 * u, y, 1.55 - 1.38 * (3 * u * u - 2 * u ** 3)) for u in [i / 12 for i in range(13)]], .06, R, weich=True) for y in (-.34, .34)]; box(-.85, 0, 1.45, .62, .7, .08, "gelb", .02); [stab((x, y, 0), (x, y, 2.05), .05, "blau") for x in (-1.12, -.58) for y in (-.33, .33)]; [stab((-1.45 + .33 * (i / 5), -.33, .2 + .25 * i), (-1.45 + .33 * (i / 5), .33, .2 + .25 * i), .035, "stahl") for i in range(5)]; [stab((-1.5, y, 0), (-1.12, y, 1.45), .045, "blau") for y in (-.33, .33)]; [stab((-1.12, y, 2.0), (-.58, y, 2.0), .04, "blau") for y in (-.33, .33)]
@w("秋千", 24, 12)
def _(): [(stab((k * 1.2, -.55, 0), (k * 1.1, 0, 2.2), .06, "blau"), stab((k * 1.2, .55, 0), (k * 1.1, 0, 2.2), .06, "blau")) for k in (-1, 1)]; stab((-1.15, 0, 2.2), (1.15, 0, 2.2), .07, "blau"); [stab((k * .32, 0, 2.2), (k * .32, -.35, .65), .02, "stahl") for k in (-1, 1)]; box(0, -.35, .62, .85, .35, .08, R, .02)
