from leute import *
R = "rot"
def grau(*a, **k):
    with blass(): mensch(*a, **k)
def blase_(x, y, z, s=1, f="weiss", ry=0, inhalt="punkte"):
    with T(x, y, z, s=s):
        box(0, 0, 0, 1.2, .14, .75, f, .07); platte([(-.12, .1), (.16, .1), (-.25 if ry == 0 else .3, -.3)], .12, f, 0, 0, -.35)
        if inhalt == "punkte": [kugel(k * .28, -.09, 0, .09, "dgrau") for k in (-1, 0, 1)]
        elif inhalt: text(inhalt, .42, "schwarz", 0, -.08, 0, d=.01)
@w("朋友", 12, 8, 1)
def _(): mensch(-.42, 0, 0, hemd="blau", re=(.6, .1, 1.12), mund="froh", **MANN); mensch(.42, 0, 0, hemd=R, li=(-.6, .12, 1.12), mund="froh", stil="igel")
@w("同学", 14, 14, 1)
def _():
    for x, t, f in ((-.6, JUNGE, "blau"), (.6, MAED, R)): mensch(x, .3, 0, s=1.15, hemd=f, li=(-.25, -.45, .95), re=(.25, -.45, .95), **t); tisch(x, -.25, 0, 1.05, .6, .72); offenbuch(x, -.3, .75, .3)
@w("客人", 16, 10)
def _():
    with blass(): box(.75, .4, 1.15, 1.3, .1, 2.3, "holz"); [box(.75 + k * .7, .4, 1.2, .12, .2, 2.4, "weiss") for k in (-1, 1)]; box(.75, .4, 2.4, 1.52, .2, .12, "weiss")
    mensch(-.35, -.3, 0, rz=30, hemd=R, re=(.35, -.42, .95), **FRAU); box(.15, -.62, 1.0, .38, .38, .32, "gelb"); box(.15, -.62, 1.0, .08, .4, .34, "rot")
@w("关系", 10, 10, 1)
def _():
    kn = [(-1.2, .9), (1.2, .9), (-1.2, -.9), (1.2, -.9), (0, 0)]
    for x, z in kn[:4]: stab((0, .2, 0), (x, .2, z), .05, "gelb")
    for i, (x, z) in enumerate(kn):
        if i == 4: kopf(x, 0, z, .5); rot([(0, 0), (.42, 0), (.4, .2), (.2, .36), (0, .38)], R, x, .05, z - .85)
        else:
            with blass(): kopf(x, 0, z, .4, **(FRAU if i % 2 else MANN))
def handschlag(f1="blau", f2=R):
    for k, f in ((-1, f1), (1, f2)):
        stab((k * 1.7, 0, -.15), (k * .95, 0, -.03), .32, f); zyl(k * .85, 0, -.02, .3, .14, "weiss", "x"); box(k * .38, .06 * k, 0, .85, .26, .55, "haut" if k < 0 else "#ffb35c", .12)
    [stab((.0 + .02 * i, -.2, .2 - .14 * i), (.42, -.2, .16 - .14 * i), .08, "haut") for i in range(4)]; stab((-.3, -.1, .3), (.1, -.12, .42), .09, "haut"); stab((.3, .05, .3), (-.05, .1, .42), .09, "#ffb35c")
@w("友谊", 10, 10, 1)
def _(): handschlag(); herz(0, -.1, 1.05, .4)
@w("见面", 12, 10, 1)
def _():
    mensch(-1.0, 0, 0, rz=60, hemd="blau", re=(.35, -.35, 1.35), mund="froh", **MANN); mensch(1.0, 0, 0, rz=-60, hemd=R, rock=R, li=(-.35, -.35, 1.35), mund="froh", **FRAU)
@w("聊天", 10, 8)
def _(): kopf(-.95, 0, 0, .8, rz=30, mund="froh"); kopf(.95, 0, 0, .8, rz=-30, stil="lang"); blase_(-.75, -.2, 1.3, .85, "hblau", 1); blase_(.8, -.2, 1.45, .85, "weiss")
@w("照顾", 16, 14, 1)
def _():
    with blass(): bett(.2, .3, 0, 90, .9, decke="blau"); kopf(1.0, .3, .95, .26, rx=-40, **{k: v for k, v in OMA.items() if k != "brille"})
    mensch(.1, -.8, 0, rz=60, hemd=R, rock=R, li=(-.2, -.4, .95), re=(.3, -.5, 1.0), **FRAU); zyl(.55, -.75, 1.05, .13, .16, "weiss"); dampf(.55, -.75, 1.18, .3, r=.02, a=.03)
@w("陌生人", 10, 8, 1)
def _():
    with blass(): kopf(0, 0, 0, 1, stil="kurz", mund="", augen="", nase=False); rot([(0, 0), (1.0, 0), (.95, .5), (.5, .85), (0, .9)], "grau", 0, .1, -1.75)
    text("?", 1.35, R, 0, -1.02, .0, d=.08)
@w("熟人", 8, 8, 1)
def _():
    mensch(-.95, 0, 0, rz=62, hemd="blau", li=(-.42, -.1, .7), re=(.42, -.45, 1.4), **MANN); mensch(.95, 0, 0, rz=-62, hemd=R, re=(.42, -.1, .7), li=(-.42, -.45, 1.4), **{**MANN, "stil": "glatze", "bart": "dbraun"})
@w("信任", 14, 10, 1)
def _():
    mensch(.55, 0, 0, rz=-90, hemd="blau", li=(-.25, -.6, 1.05), re=(.25, -.6, 1.05), **MANN)
    with T(-.75, 0, 0, ry=26): mensch(0, 0, 0, rz=-75, hemd=R, augen="zu", li=(-.5, 0, 1.1), re=(.5, 0, 1.1), **FRAU)
@w("帮助", 14, 12, 1)
def _():
    grau(.42, 0, 0, neig=12, li=(-.45, -.2, .9), re=(.5, -.42, .82), **OPA)
    with blass(): rohr([(.92, -.62, 0), (.92, -.62, .85), (.92, -.55, .97), (.92, -.42, .93)], .04, "holz", weich=True)
    mensch(-.5, .05, 0, rz=25, hemd=R, li=(-.42, -.15, .68), re=(.62, -.2, .95), mund="froh", **FRAU)
@w("婴儿", 10, 8)
def _(): baby(f="hblau"); 
@w("儿童", 12, 8, 1)
def _(): mensch(-.5, 0, 0, hemd="blau", re=(.45, -.1, .8), mund="froh", **JUNGE); mensch(.5, 0, 0, hemd=R, rock=R, li=(-.45, -.1, .8), mund="froh", **MAED)
@w("青少年", 12, 8, 1)
def _(): mensch(-.42, 0, 0, s=.95, hemd="gruen", hose="dblau", stil="igel", haar="orange"); mensch(.45, 0, 0, s=.95, hemd="lila", stil="schwanz", re=(.35, -.35, 1.05)); box(.8, -.42, 1.12, .16, .05, .3, "schwarz", .02); ring(-.42, .02, 1.63, .4, .035, "rot", "y", 0, 180); [zyl(-.42 + k * .39, .0, 1.6, .12, .1, "rot", "x") for k in (-1, 1)]
@w("年轻人", 10, 8, 1)
def _():
    mensch(-.95, .05, 0, hemd="blau", mund="lach", schnauz="dbraun", li=(-.55, -.1, 1.6), **MANN); mensch(.95, .05, 0, hemd="blau", mund="lach", schnauz="schwarz", re=(.55, -.1, 1.6), **{**MANN, "haar": "schwarz"}); mensch(0, -.15, 0, hemd=R, rock=R, mund="froh", **FRAU)
@w("成年人", 12, 8, 1)
def _():
    mensch(0, 0, 0, hemd="weiss", hose="dgrau", **{**MANN, "bart": "dbraun"}); platte([(-.07, 0), (.07, 0), (.09, -.4), (0, -.5), (-.09, -.4)], .05, R, 0, -.33, 1.15); box(.5, -.15, .42, .5, .16, .36, "braun")
    with blass(): mensch(-.95, .1, 0, **JUNGE)
@w("老人", 14, 8)
def _(): mensch(0, 0, 0, hemd=R, neig=12, re=(.5, -.42, .82), **OPA); rohr([(.5, -.62, 0), (.5, -.62, .85), (.5, -.55, .97), (.5, -.42, .93)], .04, "holz", weich=True)
@w("童年", 14, 8, 1)
def _():
    [stab((k * 1.0, 0, 0), (k * .85, 0, 2.5), .06, "holz") for k in (-1, 1)]; stab((-.95, 0, 2.5), (.95, 0, 2.5), .07, "holz"); [stab((k * .3, 0, 2.5), (k * .3, -.25, .75), .025, "weiss") for k in (-1, 1)]; box(0, -.25, .72, .75, .32, .07, R); mensch(0, -.2, .35, s=1.05, sitzt=True, hemd="gelb", li=(-.4, -.05, 1.2), re=(.4, -.05, 1.2), mund="froh", **MAED)
@w("长大", 10, 8)
def _():
    with blass(): baby(-1.55, 0, 0, .32); mensch(-.8, 0, 0, s=.8, **JUNGE)
    mensch(.95, 0, 0, s=1.05, hemd=R, **MANN)
    with blass(): mensch(.05, 0, 0, s=.8, stil="igel")
    pfeil((-1.6, -.2, 1.3), (.2, -.2, 2.35), "gelb", .05, .16)
@w("退休", 14, 12, 1)
def _():
    with T(0, 0, 0): [box(0, .28, .55 + .2 * i, 1.0, .06, .15, "blau", rx=-20) for i in range(4)]; box(0, -.15, .5, 1.0, .9, .08, "blau"); [stab((k * .5, -.55, 0), (k * .5, .3, .7), .04, "holz") for k in (-1, 1)]; [stab((k * .5, .3, 0), (k * .5, -.5, .6), .04, "holz") for k in (-1, 1)]
    mensch(0, 0, .02, sitzt=True, hemd=R, augen="zu", **{k: v for k, v in OPA.items()}); rohr([(1.0, .2, 0), (1.05, .2, 1.4), (1.0, .2, 2.6)], .05, "holz"); rot([(1.3, 0), (.7, .35), (0, .5), (0, .42), (.68, .28), (1.28, 0)], "gelb", 1.0, .2, 2.3)
@w("你好", 12, 8)
def _(): mensch(0, 0, 0, hemd=R, re=(.55, -.2, 1.65), mund="froh", **MANN); [ring(.55, -.2, 1.68, r, .025, "gelb", "y", 20, 80) for r in (.25, .36)]
@w("您好", 14, 10, 1)
def _(): mensch(0, 0, 0, rz=35, hemd=R, neig=32, li=(-.12, -.32, .82), re=(.12, -.32, .82), augen="zu", **MANN)
@w("早上好", 12, 8)
def _():
    kugel(0, .7, .55, .9, "leucht:gelb"); [stab((1.1 * math.cos(a), .7, .55 + 1.1 * math.sin(a)), (1.35 * math.cos(a), .7, .55 + 1.35 * math.sin(a)), .06, "leucht:orange") for a in [math.pi / 8 * i for i in range(9)]]; mensch(0, -.3, -.6, s=1.0, hemd=R, li=(-.55, -.05, 1.75), re=(.55, -.05, 1.75), mund="froh", augen="froh", **MANN)
@w("晚安", 14, 14)
def _():
    bett(0, 0, 0, 0, 1, decke="dblau"); kopf(0, .62, 1.02, .34, rx=-55, augen="zu", stil="kurz"); platte([(.55 * math.cos(math.radians(a)), .55 * math.sin(math.radians(a))) for a in range(60, 301, 12)] + [(.22 + .43 * math.cos(math.radians(a)), .43 * math.sin(math.radians(a))) for a in range(285, 74, -12)], .14, "leucht:gelb", 1.05, .6, 2.3); [text("z", g, "weiss", x, .3, z) for g, x, z in ((.3, .1, 1.7), (.42, .3, 2.05))]
@w("再见", 8, 8, 1)
def _():
    from w_b4bewerbung import BLASS
    mensch(-.95, -.2, 0, hemd=R, rz=52, re=(.55, -.3, 1.72), **FRAU); mensch(1.0, .3, 0, s=.88, rz=-52, li=(-.55, -.3, 1.72), **{**MANN, **BLASS})
@w("欢迎", 12, 8)
def _(): mensch(0, .1, 0, hemd=R, li=(-.75, -.3, 1.2), re=(.75, -.3, 1.2), mund="froh", augen="froh", **FRAU); box(0, -.55, .03, 1.4, .6, .06, "braun"); box(0, -.55, .06, 1.2, .42, .03, "orange")
@w("握手", 10, 10)
def _(): handschlag()
@w("拥抱", 10, 8)
def _():
    mensch(-.27, .05, 0, rz=62, hemd="blau", li=(-.12, -.62, 1.0), re=(.3, -.48, 1.05), augen="zu", **MANN); mensch(.3, -.02, 0, rz=-62, hemd=R, li=(-.3, -.5, 1.0), re=(.15, -.62, 1.1), augen="zu", **FRAU)
@w("告别", 12, 8, 1)
def _():
    with blass():
        box(.8, .5, 1.15, 4.4, .9, 1.7, "blau", .16); [box(-.85 + .7 * i, .03, 1.42, .5, .04, .6, "weiss", .05) for i in range(6)]; box(.8, .03, .65, 4.4, .03, .1, "weiss"); [rad(x, .12, .22, .24, ax="y") for x in (-.9, -.3, 2.1, 2.7)]
    mensch(-1.0, -.7, -.1, rz=30, s=1.3, hemd=R, re=(.5, -.2, 1.65), mund="traurig", traenen=1, **FRAU)
