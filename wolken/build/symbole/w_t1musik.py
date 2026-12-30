from sport import *
from essen import weichform
from w_m5gefuehle import note
from w_b3berufe import mik, schlips
from mehr import *
def dnote(x, y, z, s=1, f=R):
    """Zwei verbundene Achtel."""
    with T(x, y, z, s=s): [kugel(a, 0, b, .26, f, (1.2, .6, .85), ry=-20) for a, b in ((-.55, -.75), (.5, -.55))]; stab((-.28, 0, -.7), (-.28, 0, .7), .065, f); stab((.77, 0, -.5), (.77, 0, .9), .065, f); platte([(-.34, .5), (.83, .7), (.83, .98), (-.34, .78)], .14, f, r=.02)
def system(b=2.4, y=0, z=0, f="weiss", a=.2, r=.018): [stab((-b / 2, y, z + a * (i - 2)), (b / 2, y, z + a * (i - 2)), r, f) for i in range(5)]
def gitarre(x=0, y=0, z=0, s=1, ry=0, f="orange", elektro=False):
    """Gitarre stehend, Nullpunkt Korpusmitte."""
    with T(x, y, z, ry=ry, s=s):
        o = weichform([(0, .62), (-.38, .55), (-.4, .2), (-.33, .02), (-.62, -.35), (-.45, -.85), (0, -.95), (.45, -.85), (.62, -.35), (.33, .02), (.4, .2), (.38, .55)]) if not elektro else weichform([(-.1, .35), (-.42, .85), (-.55, .4), (-.38, .0), (-.6, -.5), (-.35, -.95), (.2, -.9), (.6, -.55), (.4, -.05), (.62, .5), (.42, .75), (.1, .35)])
        platte(o, .34 if not elektro else .2, f, r=.05); elektro or (zyl(0, -.17, .05, .2, .04, "schwarz", "y"), ring(0, -.17, .05, .22, .025, "weiss", "y")); elektro and (platte([(a * .6 + .06, b * .6 - .1) for a, b in o], .03, "weiss", 0, -.11, 0, r=.005), [box(0, -.14, z_, .3, .05, .09, "schwarz", .02) for z_ in (.12, -.15)])
        box(0, -.12, 1.05, .16, .14, 1.55, "dbraun", .02); [stab((-.07, -.2, .45 + .16 * i), (.07, -.2, .45 + .16 * i), .008, "gold") for i in range(9)]; box(0, -.1, 1.98, .28, .12, .42, "dbraun" if not elektro else f, .04); [kugel(k * .19, -.1, 1.85 + .13 * i, .045, "metall") for k in (-1, 1) for i in range(3)]; box(0, -.18, -.5, .4, .06, .08, "dbraun", .02); [stab((-.05 + .033 * i, -.22, -.5), (-.05 + .033 * i, -.2, 1.85), .006, "weiss") for i in range(4)]
def geige(x=0, y=0, z=0, s=1, ry=0, f="#b8562a", cello=False):
    with T(x, y, z, ry=ry, s=s):
        o = weichform([(0, .85), (-.4, .72), (-.42, .35), (-.24, .18), (-.24, -.08), (-.5, -.28), (-.5, -.75), (0, -.95), (.5, -.75), (.5, -.28), (.24, -.08), (.24, .18), (.42, .35), (.4, .72)]); platte(o, .28, f, r=.06); [rohr([(k * .2 - .03, -.15, .2), (k * .24, -.15, .1), (k * .2, -.15, -.05), (k * .24 + .03, -.15, -.2)], .022, "schwarz", weich=True) for k in (-1, 1)]; box(0, -.2, .72, .13, .08, 1.35, "schwarz", .02); box(0, -.05, 1.15, .12, .14, .75, f, .03); kugel(0, -.05, 1.6, .11, f); [stab((k * .05, -.05, 1.38 + .09 * i), (k * .2, -.05, 1.4 + .09 * i), .025, "schwarz") for k in (-1, 1) for i in range(2)]; box(0, -.2, -.12, .3, .05, .1, "holz", .01); platte([(-.06, -.25), (.06, -.25), (.1, -.72), (-.1, -.72)], .05, "schwarz", 0, -.18, 0, r=.01); [stab((-.045 + .03 * i, -.25, -.3), (-.03 + .02 * i, -.24, 1.35), .006, "weiss") for i in range(4)]
        if cello: stab((0, 0, -.9), (0, 0, -1.35), .03, "metall")
        else: kugel(-.22, -.18, -.82, .15, "schwarz", (1.2, .4, .7))
def bogen_v(p, q, f="dbraun"): P, Q = Vector(p), Vector(q); stab(p, q, .03, f); o = Vector((0, 0, -.12)); stab(tuple(P + o), tuple(Q + o * .5), .012, "weiss"); stab(tuple(P), tuple(P + o), .04, "schwarz")
def klavier(x=0, y=0, z=0, s=1, f=R):
    with T(x, y, z, s=s): box(0, .3, .75, 2.2, .5, 1.5, f, .05); box(0, .3, 1.53, 2.3, .6, .08, f, .02); box(0, -.2, .62, 2.2, .55, .16, f, .03); tasten(0, -.27, .72, 2.0); [stab((k * 1.0, -.38, 0), (k * 1.0, -.38, .55), .06, f) for k in (-1, 1)]; box(0, .04, 1.1, .8, .03, .45, "weiss", .005, rx=-8); [box(k * .1, -.02, .08, .1, .25, .04, "gold", .01) for k in (-1, 1)]
def tasten(x, y, z, b, n=14, t=.38): [box(x - b / 2 + b / n * (i + .5), y, z, b / n * .92, t, .07, "weiss", .01) for i in range(n)]; [box(x - b / 2 + b / n * (i + 1), y + t * .17, z + .06, b / n * .55, t * .62, .07, "schwarz", .01) for i in range(n - 1) if i % 7 not in (2, 6)]
def trommel(x=0, y=0, z=0, s=1, f=R, r=.8, h=.7):
    with T(x, y, z, s=s): zyl(0, 0, 0, r, h, f); [zyl(0, 0, k * h / 2, r * 1.05, .1, "gold") for k in (-1, 1)]; zyl(0, 0, h / 2 + .03, r * .96, .06, "creme"); p = [(r * 1.02 * math.cos(math.pi * i / 8), r * 1.02 * math.sin(math.pi * i / 8), (h / 2 - .06) * (1 if i % 2 else -1)) for i in range(16)]; rohr(p, .02, "weiss", zu=True)
def stoecke(z): [(stab((k * .95, -.35, z + .75), (k * .15, -.1, z), .04, "holz"), kugel(k * .13, -.09, z, .08, "holz")) for k in (-1, 1)]
def trompete(x=0, y=0, z=0, s=1, ry=0, f="gold"):
    with T(x, y, z, ry=ry, s=s): rot([(.055, -1.1), (.06, .4), (.12, .75), (.42, 1.12), (.44, 1.12), (.38, 1.12), (.1, .75), (.04, .4)], f, ry=90); rohr([(-.75, 0, 0), (-.85, 0, -.2), (-.75, 0, -.4), (.35, 0, -.4), (.5, 0, -.2), (.35, 0, 0)], .055, f, weich=True); [(zyl(-.25 + .19 * i, 0, -.12, .085, .55, f), stab((-.25 + .19 * i, 0, .15), (-.25 + .19 * i, 0, .32), .03, "metall"), zyl(-.25 + .19 * i, 0, .34, .065, .04, "weiss")) for i in range(3)]; rot([(.04, 0), (.05, .1), (.13, .2), (.1, .2)], "metall", -1.1, 0, 0, ry=-90)
@w("音乐", 14, 10, 1)
def _(): dnote(0, 0, 0, 1.2)
@w("歌", 14, 10, 1)
def _():
    box(0, 0, 0, 1.9, .06, 2.35, "#f3efe4", .03); box(0, -.04, .95, 1.0, .03, .1, "dgrau", .01)
    for z in (.5, -.42):
        [box(0, -.04, z + .11 * (i - 2), 1.6, .02, .016, "grau", .002) for i in range(5)]
        for i, (x, h) in enumerate(((-.55, -.16), (-.1, .0), (.35, .1))): kugel(x, -.09, z + h, .1, R, (1.25, .5, .9), ry=-20); stab((x + .1, -.09, z + h), (x + .1, -.09, z + h + .42), .025, R); i == 2 and rohr([(x + .1, -.09, z + h + .42), (x + .26, -.09, z + h + .28), (x + .24, -.09, z + h + .1)], .025, R, weich=True)
        [box(-.55 + .45 * i, -.04, z - .4, .32, .02, .07, "dgrau", .01) for i in range(4)]
    mik((1.25, -.5, -1.25), (.8, -.55, -.55), "dgrau", "schwarz")
@w("唱歌", 14, 10)
def _():
    kopf(-.35, 0, 0, 1, mund="froh", augen="zu", **FRAU); note(1.0, -.2, .75, .85, R); note(1.65, -.2, .05, .85, R); note(1.12, -.2, -.75, .85, R)
    stab((.38, -1.35, -1.55), (-.0, -1.4, -1.0), .1, "dgrau", .14); kugel(-.1, -1.42, -.82, .26, "schwarz"); ring(-.03, -1.41, -.95, .2, .045, "metall", ry=-32)
@w("跳舞", 14, 10)
def _(): mensch(-.5, 0, 0, 25, hemd="blau", hose="dblau", li=(-.35, -.3, 1.7), re=(.45, -.25, 1.3), bein=((0, 0), (.12, -.15)), **MANN); mensch(.45, -.1, 0, -25, hemd=R, rock=R, li=(-.4, -.2, 1.35), re=(.55, -.1, 1.55), bein=((0, 0), (.25, .1)), mund="froh", **FRAU); note(1.25, 0, 1.9, .38, "gelb")
@w("声音", 14, 10, 1)
def _(): box(-.75, 0, 0, .4, .45, .6, "dgrau", .05); rot([(0, 0), (.3, 0), (.62, .5), (.55, .52), (0, .3)], "dgrau", -.6, 0, 0, ry=90); [rohr([(r * math.cos(a), 0, r * math.sin(a)) for a in (-.75, -.4, 0, .4, .75)], .07, R, weich=True) for r in (.45, .78, 1.1)]
def buehne(b=3.2, t=1.6, f="dgrau"): box(0, 0, -.12, b, t, .25, f, .03)
def strahler(x, f): zyl(x, .55, 2.6, .14, .3, "schwarz", rx=25); rot([(.12, 0), (.42, -1.5), (.4, -1.5), (.1, 0)], "klar", x, .5, 2.45)
def publikum(z=-.35): [(kugel(x, -1.05 - .12 * (i % 2), z, .2, "dgrau")) for i, x in enumerate((-1.2, -.75, -.3, .15, .6, 1.05))]
@w("音乐会", 14, 12)
def _(): buehne(); stab((-1.5, .6, 0), (-1.5, .6, 2.6), .05, "stahl"); stab((1.5, .6, 0), (1.5, .6, 2.6), .05, "stahl"); stab((-1.5, .6, 2.6), (1.5, .6, 2.6), .06, "stahl"); [(zyl(x, .5, 2.42, .14, .25, "schwarz"), zyl(x, .48, 2.29, .11, .03, "leucht:" + f)) for x, f in ((-.9, "gelb"), (-.3, "rosa"), (.3, "hblau"), (.9, "gelb"))]; mensch(0, .1, 0, hemd=R, re=(.2, -.4, 1.3), li=(-.55, -.1, 1.7), mund="froh", **FRAU); mik((.18, -.42, 1.2), (.08, -.46, 1.42), "dgrau", "schwarz"); [box(k * 1.05, .2, .45, .5, .4, .9, "schwarz", .04) for k in (-1, 1)]; [zyl(k * 1.05, -.02, z, r, .05, "grau", "y") for k in (-1, 1) for z, r in ((.3, .18), (.68, .1))]; publikum()
@w("流行音乐", 14, 8, 1)
def _():
    from w_s1stadt import stern
    stern(0, .5, 1.25, 1.35, "gelb"); zyl(0, 0, -.12, 1.25, .22, "dgrau"); mensch(0, 0, 0, hemd="#e0359a", hose="schwarz", mund="froh", brille="schwarz", re=(.12, -.5, 1.38), li=(-.72, -.1, 1.85), **FRAU); mik((.16, -.52, 1.18), (.06, -.55, 1.5), "dgrau", "schwarz")
@w("古典音乐", 14, 10, 1)
def _(): geige(-.35, 0, -.15, .95, -14); bogen_v((.75, -.3, -1.0), (.35, -.3, 1.2)); note(1.1, -.1, .35, .5, "gelb")
@w("摇滚乐", 14, 10, 1)
def _(): gitarre(-.1, 0, -.3, .9, 28, R, True); blitz(-.75, -.2, 1.0, .5)
@w("节奏", 14, 12, 1)
def _(): 
    platte([(-.65, -.9), (.65, -.9), (.3, .95), (-.3, .95)], .6, "holz", r=.05); platte([(-.45, -.45), (.45, -.45), (.22, .75), (-.22, .75)], .04, "creme", 0, -.31, 0, r=.01); [stab((-.12, -.34, -.2 + .15 * i), (.12, -.34, -.2 + .15 * i), .012, "dgrau") for i in range(6)]; stab((0, -.4, -.45), (.45, -.4, 1.05), .03, "metall"); box(.27, -.4, .45, .22, .08, .2, R, .02, ry=17); bogenpfeil(0, -.4, -.45, 1.75, 72, 108, "gelb", .045, .16)
@w("歌词", 14, 10, 1)
def _(): box(-.1, 0, 0, 1.6, .06, 2.0, "weiss", .02); [(stab((-.7, -.05, .7 - .38 * i), (.45 - .25 * (i % 2), -.05, .7 - .38 * i), .035, R), stab((-.7, -.05, .55 - .38 * i), (.2, -.05, .55 - .38 * i), .022, "hgrau")) for i in range(5)]; note(1.12, -.3, -.15, .95, "gelb")
@w("乐队", 14, 12)
def _():
    trommel(0, .75, .45, .7); mensch(0, 1.15, .15, hemd="blau", li=(-.4, -.4, 1.05), re=(.4, -.4, 1.05), **{**MANN, "stil": "igel"}); mensch(-1.05, 0, 0, hemd=R, li=(-.25, -.42, .95), re=(.4, -.38, 1.2), **MANN); gitarre(-1.0, -.42, .85, .42, 62, "gelb", True); mensch(.0, -.35, 0, hemd="lila", rock="lila", re=(.2, -.42, 1.3), mund="froh", **FRAU); mik((.18, -.78, 1.2), (.06, -.82, 1.42), "dgrau", "schwarz"); mensch(1.05, 0, 0, hemd="gruen", li=(-.3, -.42, .95), re=(.4, -.38, 1.2), **OPA); gitarre(1.1, -.42, .85, .42, 62, "orange")
@w("卡拉OK", 14, 8)
def _():
    box(0, .6, 1.95, 2.7, .12, 1.55, "schwarz", .05); box(0, .53, 1.95, 2.52, .04, 1.38, "#3b2a78", .02); text("LA LA LA", .46, "weiss", 0, .48, 2.28, d=.02); [stab((k * .9, .65, 1.2), (k * .9, .65, 0), .06, "dgrau") for k in (-1, 1)]
    for x, r_, h, t in ((-.72, 22, R, FRAU), (.72, -22, "blau", MANN)): mensch(x, -.35, 0, rz=r_, s=.88, hemd=h, mund="froh", augen="zu", re=(.12, -.5, 1.36), **t); a = math.radians(r_); X = lambda p, q: (x + .88 * (p * math.cos(a) - q * math.sin(a)), -.35 + .88 * (p * math.sin(a) + q * math.cos(a))); mik((*X(.16, -.52), 1.03), (*X(.06, -.57), 1.32), "dgrau", "schwarz")
def musiker(x, y, z, art, f="schwarz"):
    with T(x, y, z, s=.72):
        mensch(0, 0, 0, sitzt=False, hemd=f, hose="schwarz", li=(-.32, -.42, 1.1), re=(.35, -.42, 1.05), **(FRAU if art in "gc" else MANN))
        if art == "g": geige(.12, -.45, 1.18, .33, 60)
        if art == "c": geige(.0, -.5, .75, .62, 0, cello=True)
        if art == "t": trompete(.35, -.5, 1.42, .45, -10)
        if art == "f": stab((-.35, -.5, 1.38), (.55, -.5, 1.38), .035, "metall")
@w("管弦乐团", 14, 16)
def _(): [box(0, .6 * i, .12 * i - .2, 3.3, .6, .25 + .24 * i, "holz", .02) for i in range(3)]; [musiker(x, y, z, a) for x, y, z, a in ((-1.25, 0, -.05, "g"), (-.45, 0, -.05, "g"), (.45, 0, -.05, "c"), (1.25, 0, -.05, "c"), (-.9, .65, .2, "f"), (0, .65, .2, "t"), (.9, .65, .2, "t"))]; mensch(0, -1.0, -.3, 180, hemd=R, hose="schwarz", s=.75, li=(-.55, -.1, 1.55), re=(.55, -.1, 1.55), **OPA); stab((-.41, -.95, .87), (-.5, -1.0, 1.3), .02, "weiss")
@w("指挥", 14, 10)
def _(): mensch(0, .1, .25, hemd="schwarz", hose="schwarz", li=(-.6, -.25, 1.35), re=(.55, -.25, 1.6), augen="zu", **{**OPA, "stil": "igel", "haar": "weiss"}); schlips(0, .1, "schwarz", .25); stab((.55, -.18, 1.85), (.95, -.3, 2.4), .025, "weiss"); box(0, .1, .12, 1.1, .9, .24, R, .03)
@w("交响乐", 14, 10, 1)
def _(): geige(-.85, .1, -.1, .8, -12); trompete(.45, -.1, .55, .72, -12); trommel(.6, -.2, -.65, .55); note(-.05, -.2, .85, .4, "gelb")
@w("乐谱", 14, 10)
def _(): 
    box(0, 0, 0, 2.3, .06, 1.7, "weiss", .02)
    for z in (.42, -.42): system(2.0, -.05, z, "dgrau", .12, .01)
    [(kugel(x, -.07, z, .075, R, (1.25, .6, .9), ry=-20), stab((x + .08, -.07, z), (x + .08, -.07, z + .36), .015, R)) for x, z in ((-.6, .3), (-.25, .42), (.1, .36), (.45, .48), (.75, .42), (-.6, -.54), (-.2, -.42), (.2, -.48), (.6, -.36))]
@w("合唱团", 14, 12)
def _(): [mensch(-1.15 + .57 * i + .28 * (j % 2), .45 * j, .3 * j, hemd=R, hose="schwarz", s=.75, mund="o", li=(-.12, -.42, 1.0), re=(.12, -.42, 1.0), **(FRAU if (i + j) % 2 else MANN)) for j in range(2) for i in range(5 - j)]; note(-1.0, 0, 2.15, .38, "gelb"); note(1.05, 0, 2.2, .38, "gelb")
@w("演奏", 16, 12)
def _(): klavier(.35, .35, 0, .85, "schwarz"); mensch(-.1, -.75, .0, 180, hemd=R, li=(-.4, -.42, .95), re=(.4, -.42, .95), **MANN)
@w("钢琴", 24, 14)
def _(): fluegel()
def fluegel():
    o = weichform([(-1.0, -.6), (1.0, -.6), (1.0, .0), (.75, .55), (.2, .85), (-.05, 1.5), (-.6, 1.65), (-1.0, 1.3)], 4); platte(o, .32, "schwarz", 0, 0, .95, rx=0, r=.03)
    with T(-1.0, 0, 1.14, ry=-38): platte([(a + 1.0, b) for a, b in o], .05, "schwarz", 0, 0, 0, rx=0, r=.02)
    platte([(a * .88, b * .88 + .08) for a, b in o], .03, "gold", .0, 0, 1.12, rx=0, r=.005); stab((.7, .25, 1.1), (.28, .25, 2.15), .025, "gold"); box(0, -.78, .9, 2.0, .4, .16, "schwarz", .03); tasten(0, -.78, .99, 1.85, 14, .34); [stab((x, y, 0), (x, y, .8), .08, "schwarz", .06) for x, y in ((-.85, -.5), (.85, -.5), (-.4, 1.2))]
@w("吉他", 14, 8)
def _(): gitarre(0, 0, -.4, 1, 18)
@w("乐器", 14, 10)
def _(): gitarre(-.75, .1, -.3, .78, -10); trommel(.55, 0, -.6, .7); trompete(.55, -.1, .55, .7, -15)
@w("小提琴", 14, 8)
def _(): geige(-.25, 0, -.2, 1.05, -12); bogen_v((.85, -.25, -1.05), (.45, -.25, 1.4))
@w("大提琴", 14, 8)
def _(): mensch(-.0, .55, .05, sitzt=True, hemd="blau", li=(-.42, -.45, 1.35), re=(.45, -.55, .85), **FRAU); box(0, .6, .3, .7, .6, .1, "holz", .02); [stab((a, b, 0), (a, b, .3), .04, "holz") for a in (-.28, .28) for b in (.38, .82)]; geige(.05, -.25, .85, .85, 6, cello=True); bogen_v((.75, -.6, .82), (-.45, -.6, .92))
@w("鼓", 16, 20)
def _(): trommel(0, 0, -.2, 1.1); stoecke(.25)
@w("笛子", 14, 10)
def _():
    with T(ry=-24): stab((-1.4, 0, 0), (1.4, 0, 0), .11, "hholz"); [zyl(-.3 + .22 * i, -.1, .02, .04, .05, "schwarz", "y") for i in range(6)]; zyl(-.95, -.1, .02, .055, .05, "schwarz", "y"); [zyl(x, 0, 0, .125, .07, R, "x") for x in (-1.3, -.6, .95, 1.3)]; rohr([(1.32, -.05, -.1), (1.4, -.1, -.4), (1.32, -.1, -.6)], .02, R, weich=True); stab((1.32, -.1, -.58), (1.32, -.1, -.95), .05, R, .08)
@w("小号", 14, 10)
def _(): trompete(ry=-16)
@w("二胡", 16, 8)
def _(): zyl(0, 0, -.9, .27, .55, "dbraun", "y", n=6); zyl(0, -.28, -.9, .23, .03, "#e8dcc0", "y", n=6); stab((0, .05, -.9), (0, .05, 1.35), .045, "dbraun"); rohr([(0, .05, 1.3), (0, .02, 1.5), (0, -.12, 1.58)], .05, "dbraun", weich=True); [(stab((-.05, .05, z), (.42, .05, z), .035, "dbraun"), stab((.3, .05, z), (.5, .05, z), .06, "dbraun")) for z in (1.15, .88)]; [stab((k * .03, -.32, -.75), (k * .03, -.02, 1.1), .008, "weiss") for k in (-1, 1)]; ring(0, 0, .6, .07, .02, R); rohr([(-.35, -.2, -.72), (.2, -.2, -.66), (1.05, -.2, -.42), (1.25, -.2, -.25)], .028, "holz", weich=True); stab((-.35, -.2, -.74), (1.22, -.2, -.33), .014, "weiss"); box(0, 0, -1.2, .42, .5, .08, "dbraun", .02)
@w("古筝", 18, 30)
def _(): haut(lambda u, v: (-1.6 + 3.2 * u, -.38 + .76 * v, .14 * math.sin(math.pi * v) + .02), "#b8702f", 10, 14, .1); box(0, 0, -.06, 3.2, .76, .14, "dbraun", .03); [box(k * 1.45, 0, .08, .08, .7, .16, "creme", .02) for k in (-1, 1)]; [(stab((-1.45, y, .26), (1.45, y, .26), .008, "weiss"), platte([(-.05, 0), (.05, 0), (0, .16)], .03, "creme", -.75 + 1.3 * i / 8, y, .12, r=.004)) for i in range(9) for y in [-.3 + .6 * i / 8]]; [(stab((x, y, -.1), (x * 1.05, y * 1.1, -.85), .05, "dbraun")) for x in (-1.2, 1.2) for y in (-.28, .28)]
@w("琵琶", 14, 8)
def _(): rot(rund([(0, -1.0), (.45, -.92), (.62, -.55), (.5, -.05), (.24, .5), (.13, .85), (0, .9)]), "#b8702f", 0, .12, 0); platte(weichform([(0, -.95), (-.45, -.85), (-.58, -.5), (-.46, -.02), (-.22, .5), (-.12, .9), (.12, .9), (.22, .5), (.46, -.02), (.58, -.5), (.45, -.85)]), .1, "#e0a860", 0, -.18, 0, r=.02); box(0, -.12, 1.15, .16, .14, .65, "dbraun", .03); [box(0, -.25, .1 + .13 * i, .3 - .02 * i, .05, .035, "creme", .005) for i in range(7)]; box(0, -.25, -.6, .45, .06, .09, "dbraun", .02); [stab((-.06 + .04 * i, -.29, -.6), (-.05 + .033 * i, -.26, 1.4), .007, "weiss") for i in range(4)]; kugel(0, -.02, 1.6, .16, "dbraun", (1, .7, 1.1)); [stab((k * .1, -.05, 1.25 + .14 * i), (k * .4, -.05, 1.27 + .14 * i), .035, "schwarz") for k in (-1, 1) for i in range(2)]
def vorhang(b=1.6, h=2.6, f=R, offen=.55, y=0): [haut(lambda u, v, k=k: (k * (b - offen * b * (.55 + .45 * abs(v - .35)) * u * 1.0), y - .07 * math.sin(u * 24), h * v), f, 44, 8, .06) for k in (-1, 1)]; box(0, y - .05, h + .05, 2 * b + .15, .25, .35, f, .06); [haut(lambda u, v, x=x: (x + (u - .5) * b * .5, y - .2, h - .05 - .3 * math.sin(math.pi * u) * v), "#c9282f" if f == R else f, 12, 4, .05) for x in [-b + b * .5 * (i + .5) for i in range(4)]]
def theater(fn, f=R): box(0, .1, -.1, 3.4, 1.7, .2, "holz", .03); vorhang(y=.6, f=f); fn()
@w("表演", 14, 10)
def _(): theater(lambda: (mensch(-.4, .0, 0, hemd="blau", re=(.6, -.15, 1.5), li=(-.5, -.15, 1.3), mund="froh", s=.9, **MANN), mensch(.5, .0, 0, hemd="gelb", rock="gelb", li=(-.4, -.2, 1.2), re=(.5, -.1, 1.6), s=.9, mund="froh", **FRAU)))
@w("京剧", 14, 8)
def _(): 
    kopf(0, 0, 0, 1, haut_="weiss", stil=None, ohren=False, nase=False, mund="klein", lippen="rot", augen=None); [(platte(weichform([(.08, .02), (.35, .32), (.75, .5), (.72, .15), (.42, -.12)]) if k > 0 else weichform([(-.08, .02), (-.35, .32), (-.75, .5), (-.72, .15), (-.42, -.12)]), .1, "schwarz", 0, -.93, .0, r=.02), kugel(k * .38, -1.0, .1, .1, "weiss", (1.2, .5, .7)), kugel(k * .38, -1.05, .1, .045, "schwarz"), kugel(*auf(k * .6, -.25, .97), .28, "#ff6a7a", (1, .3, 1.1), rz=k * 35)) for k in (-1, 1)]; platte([(-.1, .3), (0, .85), (.1, .3)], .08, R, 0, -.92, 0, r=.02)
    rot(rund([(0, 1.2), (.7, .95), (1.08, .35), (1.05, .25), (0, .3)]), "gold", 0, .12, .1); [kugel(1.05 * math.sin(a), .12 - 1.05 * math.cos(a), .55, .12, f) for a, f in zip([math.radians(q) for q in range(-75, 76, 25)], (R, "blau", "weiss", R, "weiss", "blau", R))]; [kugel(.7 * math.sin(a), .05 - .7 * math.cos(a), 1.12, .15, R) for a in (-.7, 0, .7)]; [(rohr([(k * .5, .3, 1.2), (k * 1.1, .4, 1.9), (k * 1.7, .4, 1.8), (k * 1.95, .4, 1.2)], .06, "#c98a4b", weich=True), rohr([(k * 1.05, 0, .3), (k * 1.12, 0, -.2), (k * 1.08, 0, -.75)], .05, "gelb"), kugel(k * 1.08, 0, -.85, .12, R)) for k in (-1, 1)]
@w("精彩", 14, 10, 1)
def _(): from runde3 import daumen_hoch; daumen_hoch(-.15, 0, -.25, 1.25); funkel(1.05, -.3, 1.0, .35); funkel(-.75, -.3, 1.05, .22); funkel(1.3, -.3, .3, .2)
def daumen(*a): from w_m5gefuehle import daumen as d; d(*a)
@w("有名", 14, 10, 1)
def _(): platte([((1.1 if i % 2 == 0 else .5) * math.sin(math.pi * i / 5), (1.1 if i % 2 == 0 else .5) * math.cos(math.pi * i / 5)) for i in range(10)], .25, "gold", 0, .2, .1, r=.04); kopf(0, -.15, .05, .42, mund="froh", **FRAU); sonnenb(0, -.15, .05, .42)
def sonnenb(x, y, z, s):
    with T(x, y, z, s=s): [platte(weichform([(-.3, .15), (.3, .15), (.22, -.22), (-.22, -.22)]), .1, "schwarz", k * .36, -1.02, .14, rz=k * 18, r=.03) for k in (-1, 1)]; stab((-.12, -1.1, .2), (.12, -1.1, .2), .05, "schwarz")
@w("剧院", 14, 8)
def _():
    theater(lambda: (maske_(-.42, -.25, 1.5, .52, True), maske_(.45, -.35, .95, .52, False, "hblau")))
def maske_(x, y, z, s=1, froh=True, f="gelb"):
    with T(x, y, z, s=s):
        haut(lambda u, v: ((u - .5) * 1.7 * (1 - .32 * v ** 2.2), .35 * (2 * u - 1) ** 2 - .1, .85 - 1.9 * v), f, 20, 16, .12)
        [platte(weichform([(-.24, .0), (0, .17), (.24, .0), (0, -.05 if froh else -.12)]), .1, "schwarz", k * .38, -.1, .25, rz=k * 20, r=.02) for k in (-1, 1)]; g = 1 if froh else -1; platte(weichform([(-.42, .15 * g), (0, -.06 * g), (.42, .15 * g), (0, -.38 * g)]), .1, "schwarz", 0, -.18, -.4, r=.02)
@w("舞台", 14, 12)
def _(): box(0, .1, -.1, 3.4, 1.7, .3, R, .03); vorhang(y=.6, f="grau"); platte(kreis(.55, 40), .02, "leucht:#fff3b0", 0, -.05, .06, rx=0, r=.002)
@w("话剧", 14, 10, 1)
def _(): theater(lambda: (mensch(-.5, 0, 0, 20, hemd="blau", mund="o", re=(.45, -.3, 1.3), s=.85, **MANN), mensch(.55, 0, 0, -20, hemd="gelb", rock="gelb", li=(-.45, -.3, 1.0), s=.85, **FRAU), sprech(-.1, -.3, 2.05, .7, .4, "weiss", -1), [kugel(-.3 + .2 * i, -.4, 2.05, .05, "dgrau") for i in range(3)]))
@w("歌剧", 14, 10)
def _(): theater(lambda: (mensch(0, 0, 0, hemd="lila", rock="lila", li=(-.6, -.2, 1.25), re=(.6, -.2, 1.25), mund="o", augen="zu", **{**FRAU, "stil": "dutt"}), note(-.75, -.1, 1.75, .35, "gelb"), note(.65, -.1, 1.85, .35, "gelb")))
@w("芭蕾舞", 14, 8)
def _(): 
    stab((0, 0, .05), (0, 0, .75), .1, "#ffd9e6", .11); stab((0, 0, .75), (.42, -.12, .52), .11, "#ffd9e6"); stab((.42, -.12, .52), (.02, -.14, .42), .09, "#ffd9e6"); rot([(0, .06), (0.1, 0), (.09, .2), (.0, .2)], R, 0, 0, 0); stab((0, 0, .85), (0, 0, 1.28), .22, R, .2); [zyl(0, 0, .88 + .05 * i, .75 - .1 * i, .035, "rosa") for i in range(3)]; [rohr([(k * .2, 0, 1.3), (k * .5, -.05, 1.6), (k * .35, -.05, 2.15), (k * .06, -.05, 2.35)], .075, "haut", weich=True) for k in (-1, 1)]; kopf(0, 0, 1.75, .34, stil="dutt", augen="zu")
@w("面具", 14, 8)
def _(): maske_(-.5, .1, .15, .85, True); maske_(.6, -.3, -.2, .85, False, "hblau")
@w("鼓掌", 14, 10)
def _():
    from handmodell import hand3
    for k in (-1, 1): hand3(x=k * .8, y=-.05 * k, z=-.1, rz=k * 46, ry=k * 4, spiegel=k < 0, s=1.15, dick=.03, arm=.4, aermel=R)
    [stab((r * math.sin(a), 0, .15 + r * math.cos(a)), (r * 1.2 * math.sin(a), 0, .15 + r * 1.2 * math.cos(a)), .045, "gelb") for a in (-.65, 0, .65) for r in (1.15,)]
@w("幕布", 14, 8)
def _(): vorhang(1.4, 2.4, R, .5); 
@w("角色", 14, 10, 1)
def _(): mensch(-.35, 0, 0, hemd=R, re=(.45, -.4, 1.25), li=(-.42, -.2, .75), **MANN); maske_(.15, -.55, 1.68, .3, True); stab((.12, -.5, 1.3), (.15, -.5, 1.5), .03, "holz"); krone(-.35, 0, 1.95)
def krone(x, y, z, s=1, f="gold"):
    with T(x, y, z, s=s): rot([(.36, 0), (.38, .22), (.35, .22), (.33, 0)], f); [(rot([(0, .2), (.09, 0), (0, 0)], f, .36 * math.cos(a), .36 * math.sin(a), .18, n=12), kugel(.36 * math.cos(a), .36 * math.sin(a), .39, .045, R)) for a in [2 * math.pi * i / 8 for i in range(8)]]
