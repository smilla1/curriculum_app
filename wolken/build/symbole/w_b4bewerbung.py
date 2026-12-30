from dinge import *
from w_b3berufe import schlips, werkbank, zahnrad, schluessel_
from w_m5gefuehle import daumen
from w_m3feste import geschenk
BLASS = dict(hemd="grau", hose="grau", haut_="hgrau", haar="dgrau", schuh="dgrau")
def lebenslauf(x=0, y=0, z=0, s=1, ry=0):
    with T(x, y, z, ry=ry, s=s): box(0, 0, 0, 1.45, .06, 1.95, "weiss", .03); box(-.4, -.05, .55, .5, .05, .6, "hblau", .03); kopf(-.4, -.13, .58, .17, ohren=False, nase=False, mund="lach"); platte([(-.2, -.26), (.2, -.26), (.14, -.08), (-.14, -.08)], .05, R, -.4, -.09, .55, r=.01); box(.32, -.05, .72, .6, .04, .1, R, .02); [stab((.05, -.05, .5 - .15 * i), (.58, -.05, .5 - .15 * i), .02, "grau") for i in range(2)]; [stab((-.58, -.05, .02 - .17 * i), (.58 - .35 * (i % 3 == 2), -.05, .02 - .17 * i), .025, "grau") for i in range(5)]
def anzug(x=0, y=0, z=0, **k): 
    q = {**dict(hemd="dblau", hose="dblau"), **k}; mensch(x, y, z, **q); schlips(x, y, R, z)
@w("应聘", 14, 10, 1)
def _(): anzug(-.75, 0, 0, re=(.5, -.4, 1.15), **MANN); lebenslauf(.1, -.45, 1.35, .42, 8); pfeil((.45, -.3, 1.35), (1.0, -.3, 1.35), R, .06, .19); box(1.55, .1, 1.0, .75, .7, 2.0, "grau", .03); fenster(1.2, 1.9, .5, 1.9, 2, 4, -.26, "hgrau")
@w("面试", 16, 14)
def _(): werkbank(0, -.1, 1.0); mensch(-1.05, 0, 0, 60, sitzt=True, hemd=R, li=(-.25, -.45, .9), re=(.25, -.45, .9), **FRAU); mensch(1.05, 0, 0, -60, sitzt=True, hemd="dblau", li=(-.25, -.45, .9), re=(.25, -.45, 1.0), **MANN); [hocker(k * 1.1, .05) for k in (-1, 1)]; box(.1, -.1, .85, .5, .35, .02, "weiss", .005); sprech(.75, -.0, 2.35, .7, .42, "weiss", 1); text("?", .34, R, .75, -.09, 2.35, d=.02)
def hocker(x, y): box(x, y, .4, .55, .5, .1, "grau", .04); stab((x, y, 0), (x, y, .4), .06, "dgrau"); zyl(x, y, .03, .25, .05, "dgrau")
@w("经验", 14, 12, 1)
def _(): brett_(-.35, .1, 0, 1, 4, True); [stern(.75, -.3, .6 - .55 * i, .25) for i in range(3)]
@w("能力", 10, 8, 1)
def _():
    mensch(0, 0, 0, hemd=R, li=(-.62, -.35, 1.05), re=(.62, -.35, 1.05), mund="froh", augen="auf", **MANN)
    [kugel(1.05 * math.cos(math.radians(a)), -.35, 1.35 + 1.2 * math.sin(math.radians(a)), .17, f) for a, f in ((172, "blau"), (132, "gelb"), (90, R), (48, "gruen"), (8, "blau"))]
@w("机会", 14, 8, 1)
def _():
    from w_s1stadt import stern
    stern(.55, -.1, 2.55, .62, "leucht:#ffc51f")
    mensch(-.35, 0, .35, rz=20, hemd=R, re=(.62, -.15, 1.8), li=(-.5, .05, .9), bein=((-.12, .2), (.05, -.25)), mund="froh", neig=-4, **MANN)
@w("简历", 14, 10)
def _(): lebenslauf()
@w("招聘", 14, 10, 1)
def _():
    [mensch(-.9 + .9 * i, .25, 0, **({**dict(hemd=R), **MANN} if i == 1 else {**(FRAU if i else MANN), **BLASS})) for i in range(3)]
    with T(.05, -.75, 1.55, ry=-40, s=1.25): ring(0, 0, 0, .55, .08, "blau", "y"); stab((0, 0, -.62), (0, 0, -.8), .06, "metall"); stab((0, 0, -.8), (0, 0, -1.5), .1, "blau")
@w("职位", 14, 10, 1)
def _(): [(stab((a, b, 0), (a, b, .5), .05, "stahl"), kugel(a, b, .05, .07, "schwarz")) for a, b in ((-.4, -.3), (.4, -.3), (-.4, .35), (.4, .35))]; box(0, 0, .58, 1.05, .95, .2, R, .08); box(0, .45, 1.2, 1.0, .16, 1.0, R, .08); text("?", .75, "weiss", 0, .34, 1.2, d=.03)
@w("证书", 14, 10)
def _():
    from w_b2uni import urkunde
    urkunde(0, 0, 0, 1.1)
@w("找工作", 14, 12, 1)
def _(): box(-.15, .1, 0, 1.6, .08, 1.9, "weiss", .02); text("JOBS", .4, R, -.15, .03, .68, d=.02); [(box(-.55 + .78 * (i % 2), .04, .2 - .55 * (i // 2), .66, .04, .42, "hgrau", .02), [stab((-.78 + .78 * (i % 2), .0, .28 - .13 * j - .55 * (i // 2)), (-.32 + .78 * (i % 2), .0, .28 - .13 * j - .55 * (i // 2)), .018, "dgrau") for j in range(2)]) for i in range(4)]; lupe(.55, -.4, -.05, .72, "blau")
@w("实习", 14, 10, 1)
def _(): mensch(-.75, 0, 0, hemd="grau", hose="dgrau", re=(.5, -.3, 1.25), brille="dgrau", **MANN); mensch(.65, -.1, 0, hemd=R, s=.88, li=(-.3, -.45, 1.0), re=(.3, -.45, 1.0), **JUNGE_()); brett_(.65, -.55, .92, .35, 3, True)
def JUNGE_(): return dict(stil="igel")
@w("工资", 14, 12, 1)
def _(): platte([(-1.0, -.55), (1.0, -.55), (1.0, .5), (-1.0, .5)], .1, "#e8c98a", 0, .1, -.25, r=.03); [schein(-.2 + .2 * i, .02 - .04 * i, .4 - .05 * i, .85, ry=-6 + 8 * i) for i in range(2)]; platte([(-1.0, -.55), (1.0, -.55), (1.0, .3), (0, -.05), (-1.0, .3)], .1, "#f0d9a0", 0, -.12, -.25, r=.03); coin(.85, -.4, -.7, .28)
@w("奖金", 14, 12, 1)
def _(): schachtel(); [schein(x, .1, z, .55, ry=r) for x, z, r in ((-.35, .55, -20), (.35, .6, 18))]; coin(0, -.05, .75, .3)
def schachtel(): box(0, 0, -.3, 1.5, 1.1, .9, R, .04); box(0, -.02, -.3, .22, 1.14, .92, "gelb", .02); rohr([(0, -.6, .05), (-.35, -.65, .25), (-.35, -.65, 0), (0, -.6, .05)], .06, "gelb", weich=True); rohr([(0, -.6, .05), (.35, -.65, .25), (.35, -.65, 0), (0, -.6, .05)], .06, "gelb", weich=True)
@w("成功", 14, 10, 1)
def _(): pokal(0, 0, 0, 1.3); stern(0, -.72, .85, .26, R)
@w("升职", 14, 12, 1)
def _(): treppe_(-1.0, 0, 0, 4, .6, .4, .8, "grau"); anzug(.2, 0, 1.2, s=.8, bein=((0, 0), (.0, 0)), li=(-.5, -.15, 1.5), mund="froh", augen="froh", **MANN); pfeil((-1.1, -.45, .9), (-.3, -.45, 2.0), "gruen", .07, .22)
def tuer_(x=0, y=0): box(x, y, 1.0, 1.05, .1, 2.0, "grau", .02); kugel(x + .38, y - .09, .95, .06, "dgrau")
def kiste_mit(x, y, z): karton(x, y, z, .6, .42, .36); pflanze(x + .12, y, z + .3, .25); stab((x - .15, y, z + .3), (x - .18, y, z + .6), .03, "blau")
@w("辞职", 14, 10, 1)
def _(): tuer_(1.2, .4); mensch(-.3, 0, 0, 0, hemd=R, li=(-.55, -.2, 1.5), re=(.3, -.5, 1.1), **MANN); platte([(-.3, -.22), (.3, -.22), (.3, .22), (-.3, .22)], .04, "weiss", -.05, -.6, 1.15, r=.01); text("ICH", .12, "dgrau", -.05, -.64, 1.2, d=.005); text("KÜNDIGE", .12, R, -.05, -.64, 1.06, d=.005); pfeil((.25, -.3, .35), (1.0, -.3, .35), R, .07, .22)
@w("失业", 14, 10, 1)
def _(): box(.2, .15, .42, 2.4, .5, .1, "braun", .03); box(.2, .38, .8, 2.4, .08, .35, "braun", .03); [stab((.2 + k * 1.0, .15, 0), (.2 + k * 1.0, .15, .4), .06, "dgrau") for k in (-1, 1)]; mensch(-.35, .1, .0, sitzt=True, hemd=R, li=(-.4, -.3, .68), re=(.4, -.3, .68), mund="traurig", brauen="sorge", **MANN); karton(.85, .08, .48, .85, .55, .62)
@w("解雇", 14, 10, 1)
def _():
    from runde3 import zu
    with blass(): mensch(-1.15, .0, 0, rz=80, hemd="grau", re=(.3, .1, .72), li=zu(-1.15, 0, 80, (-.43, -.28, 1.3)), brauen="wut", mund="gerade", **MANN); tuer_(1.85, .5)
    g = lambda p: zu(.2, -.1, 80, p)
    mensch(.2, -.1, 0, 80, hemd=R, li=g((.62, -.34, .92)), re=g((.62, .14, .92)), mund="traurig", brauen="sorge", **MANN); karton(.8, -.1, .92, .5, .42, .36); pflanze(.8, -.1, 1.24, .27); pfeil((.95, -.5, .3), (1.75, -.5, .3), R, .06, .19)
def tagkreis(anteil, f=R): 
    zyl(0, .02, 0, 1.0, .12, "hgrau", "y"); n = int(48 * anteil); platte([(0, 0)] + [(.92 * math.sin(2 * math.pi * anteil * i / n), .92 * math.cos(2 * math.pi * anteil * i / n)) for i in range(n + 1)], .1, f, 0, -.06, 0, r=.01)
@w("兼职", 14, 10, 1)
def _(): voll_halb(.5)
def voll_halb(a, f=R):
    if a < 1: tagkreis(a, f)
    else: zyl(0, .02, 0, 1.0, .12, "hgrau", "y"); zyl(0, -.06, 0, .92, .1, f, "y")
    [stab((.76 * math.sin(math.pi / 6 * i), -.13, .76 * math.cos(math.pi / 6 * i)), (.86 * math.sin(math.pi / 6 * i), -.13, .86 * math.cos(math.pi / 6 * i)), .025, "schwarz") for i in range(12)]; stab((0, -.14, 0), (0, -.14, .62), .045, "schwarz"); stab((0, -.14, 0), (.0 if a == .5 else .4, -.14, -.42 if a == .5 else 0), .05, "schwarz"); kugel(0, -.14, 0, .08, "schwarz"); ring(0, 0, 0, 1.02, .07, "dgrau", "y")
@w("全职", 14, 10, 1)
def _(): voll_halb(1)
@w("退休金", 14, 12, 1)
def _(): mensch(-.6, .1, 0, **{**OPA, "hemd": R, "mund": "froh"}, re=(.45, -.35, 1.1)); stab((-.15, -.26, 0), (-.15, -.26, 1.05), .035, "holz"); sack_geld(.7, -.1, 0, .8)
@w("公司", 18, 12)
def _(): box(0, .3, 1.2, 1.9, .9, 2.4, "blau", .04); fenster(-.88, .88, .7, 2.0, 5, 4, -.16, "#cfeaff"); box(0, .3, 2.45, 2.0, 1.0, .12, "dblau", .02); box(0, -.17, .3, .55, .05, .58, "schwarz", .02); box(0, -.2, 2.2, 1.2, .08, .32, R, .04); text("FIRMA", .24, "weiss", 0, -.26, 2.2, d=.02); [(kugel(k * 1.25, -.1, .25, .28, "gruen")) for k in (-1, 1)]
@w("经理", 14, 10, 1)
def _(): anzug(0, 0, 0, li=(-.42, -.3, .95), **FRAU); aktentasche(.6, -.2, .35, .6); [mensch(x, .9, 0, s=.75, **{**MANN, **BLASS}) for x in (-.95, .95)]
def aktentasche(x, y, z, s=1, f="braun"):
    with T(x, y, z, s=s): box(0, 0, 0, 1.0, .3, .7, f, .08); box(0, -.05, .12, 1.02, .25, .1, "dbraun", .02); box(0, -.17, .08, .16, .06, .14, "gold", .02); rohr([(-.2, 0, .34), (-.2, 0, .5), (.2, 0, .5), (.2, 0, .34)], .04, "dbraun")
@w("老板", 14, 12, 1)
def _(): box(0, .45, 1.15, 1.0, .25, 1.6, "schwarz", .15); anzug(0, .1, .05, hemd="schwarz", li=(-.45, -.35, 1.05), re=(.45, -.35, 1.05), **{**MANN, "haar": "grau"}); box(0, -.45, .48, 2.3, .7, .95, "braun", .05); box(0, -.45, .97, 2.4, .8, .08, "dbraun", .02); box(0, -.82, .6, .75, .05, .24, "gold", .02); text("CHEF", .2, "dbraun", 0, -.86, .6, d=.01)
def orga(rot_, chef_=None, gelb=()):
    """Organigramm: Kasten oben, drei darunter, sechs unten; rot_ = Namen der roten Kästen."""
    k = lambda n, x, z, b=.62: box(x, 0, z, b, .16, .42, R if n in rot_ else "grau", .06)
    k("a", 0, 1.1, .8); [k("b%d" % i, -.95 + .95 * i, .3) for i in range(3)]; [k("c%d" % i, -1.17 + .467 * i, -.5, .4) for i in range(6)]
    l = lambda p, q: stab(p, q, .025, "hgrau"); l((0, .05, .9), (0, .05, .7)); l((-.95, .05, .7), (.95, .05, .7)); [l((x, .05, .7), (x, .05, .5)) for x in (-.95, 0, .95)]; [(l((x, .05, .1), (x, .05, -.1)), l((x - .23, .05, -.1), (x + .23, .05, -.1)), l((x - .23, .05, -.1), (x - .23, .05, -.3)), l((x + .23, .05, -.1), (x + .23, .05, -.3))) for x in (-.95, 0, .95)]
@w("总经理", 12, 8, 1)
def _(): orga("a"); kopf(0, -.15, 1.12, .17, mund="lach", nase=False)
@w("员工", 12, 8, 1)
def _(): orga(["c%d" % i for i in range(6)]); [kopf(-1.17 + .467 * i, -.15, -.48, .15, mund="lach", nase=False, stil=("kurz", "lang")[i % 2]) for i in range(6)]
@w("部门", 12, 8, 1)
def _(): orga(("b1", "c2", "c3"))
def abteilung(fn): 
    box(0, .45, 1.0, 2.2, .1, 2.0, "hgrau", .03); fn()
def abt(fn, wer=MANN, f=R): mensch(-.65, .1, 0, hemd=f, re=(.5, -.35, 1.1), **wer); fn()
@w("人事部", 14, 10, 1)
def _(): abt(lambda: (aktenordner(.6, .1, .75, 1.0), [mensch(.6 + .32 * (i - 1), -.05, .92, s=.3, **t) for i, t in enumerate((MANN, FRAU, MANN))]), FRAU)
def aktenordner(x, y, z, s): box(x, y, z - .3, 1.1, .7, .9, "grau", .04)
@w("销售部", 14, 10, 1)
def _(): abt(lambda: (kurve(.7, .1, 1.05, .8)), MANN)
def kurve(x, y, z, s, f="gruen"):
    with T(x, y, z, s=s): box(0, .05, 0, 1.7, .08, 1.4, "weiss", .03); [box(-.55 + .36 * i, -.03, -.5 + .2 + .1 * i, .24, .08, .4 + .2 * i, "blau", .02) for i in range(4)]; rohr([(-.6, -.12, .0), (-.25, -.12, .22), (.05, -.12, .15), (.45, -.12, .5)], .035, f); pfeil((.3, -.12, .37), (.65, -.12, .68), f, .035, .13)
@w("财务部", 14, 10, 1)
def _(): 
    from w_b3berufe import rechner
    abt(lambda: (rechner(.55, .15, 1.2, .62), stapel_(.35, -.45, 0, 4, .2), stapel_(.85, -.4, 0, 7, .2)), MANN)
@w("市场部", 14, 10, 1)
def _(): abt(lambda: megafon(.45, -.2, 1.35, .75), FRAU)
def megafon(x, y, z, s=1, f=R, ry=-12):
    with T(x, y, z, ry=ry, s=s): rot([(0, -.45), (.17, -.45), (.52, .5), (.48, .52), (.15, -.35)], "weiss", ry=90); rot([(.49, .4), (.56, .52), (.5, .54)], f, ry=90); zyl(-.5, 0, 0, .19, .25, f, "x"); stab((-.35, 0, -.1), (-.4, 0, -.55), .07, f); [rohr([(r * math.cos(a), 0, r * math.sin(a)) for a in (-.35, -.15, .15, .35)], .04, "gelb", weich=True) for r in (.85, 1.1)]
@w("股东", 14, 12, 1)
def _(): 
    platte([(.95 * math.sin(math.radians(a)), .95 * math.cos(math.radians(a))) for a in range(100, 361, 10)] + [(0, 0)], .25, "grau", -.1, .2, .1, r=.02); platte([(.95 * math.sin(math.radians(a)), .95 * math.cos(math.radians(a))) for a in range(0, 101, 10)] + [(0, 0)], .25, R, .05, .1, .25, r=.02); text("€", .42, "weiss", .42, -.06, .55, d=.02); anzug(.95, -.6, -.95, s=.78, li=(-.5, -.1, 1.45), **MANN)
