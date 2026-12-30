from leute import *
R = "rot"
def bueste(**k):
    kopf(**k); rot([(0, 0), (1.0, 0), (.95, .5), (.5, .85), (0, .9)], "grau", 0, .1, -1.75)
def gk(**k):
    with blass(): kopf(**k)
A = dict(az=14, el=6)
@w("脸", 12, 6)
def _():
    kopf(stil="glatze", ohren=False, wangen=True)
    with blass(): kopf(stil="lang", mund="", augen="", nase=False, ohren=False, haut_=None)
@w("眼睛", 12, 6)
def _():
    gk(augen="", stil="kurz")
    for k in (-1, 1): kugel(*auf(k * .37, .1, .98), .29, R, (1.1, .5, .85)); kugel(*auf(k * .37, .1, 1.1), .13, "schwarz", (1, .4, 1)); kugel(*auf(k * .37 + .06, .17, 1.17), .04, "weiss")
@w("耳朵", 30, 6)
def _():
    gk(ohren=False, stil="glatze"); 
    for k in (-1, 1): kugel(k * 1.0, .05, -.02, .34, R, (.45, .8, 1.2)); kugel(k * 1.1, -.02, .0, .2, "#ff9a9d", (.4, .75, 1.2))
@w("鼻子", 24, 6)
def _(): gk(nase=False, stil="kurz"); kugel(0, -1.12, -.08, .24, R, (.95, 1.1, 1.0)); [kugel(k * .17, -1.0, -.16, .13, R) for k in (-1, 1)]
@w("嘴", 12, 6)
def _(): gk(mund="", stil="kurz"); g = lambda b, h, z0, r: (lambda u, v: auf((u - .5) * 2 * b * math.sqrt(max(0, 1 - v * v)), z0 - v * h, r)); haut(g(.5, .46, -.24, 1.0), "#7a1f2b"); haut(g(.28, .16, -.52, 1.04), "#ff6a6e"); haut(lambda u, v: auf((u - .5) * .84, -.25 - .1 * v, 1.04), "weiss"); strich([(-.52, -.23), (0, -.23), (.52, -.23)], .055, R); strich([(-.52, -.23), (-.42, -.5), (0, -.72), (.42, -.5), (.52, -.23)], .055, R)
@w("皮肤", 20, 10, 1)
def _():
    hand(0, 0, .3, rz=0, s=1.2, aermel="haut"); stab((0, 0, -.5), (0, 0, -1.3), .27, "haut"); pfeil((-1.1, -.4, -.9), (-.35, -.25, -.9), R, .06, .18)
@w("额头", 12, 6)
def _(): gk(stil="", ohren=True); haut(lambda u, v: auf((u - .5) * 1.25 * (1 - .25 * v), .3 + .42 * v, 1.03), R, d=.05)
@w("眉毛", 12, 6)
def _(): gk(stil="kurz"); [strich([(k * .13, .4), (k * .36, .5), (k * .6, .38)], .085, R) for k in (-1, 1)]
@w("下巴", 16, 2)
def _(): gk(stil="kurz"); haut(lambda u, v: (lambda a, r: auf(.4 * r * math.cos(a), -.76 + .2 * r * math.sin(a), 1.04))(2 * math.pi * u, v), R, 40, 10, .08); pfeil((1.2, -1.0, -1.1), (.45, -.85, -.85), "gelb", .06, .18)
@w("嘴唇", 12, 6)
def _(): gk(mund="", stil="lang"); strich([(-.38, -.42), (-.2, -.33), (-.07, -.3), (0, -.34), (.07, -.3), (.2, -.33), (.38, -.42)], .085, R); strich([(-.36, -.43), (-.18, -.55), (0, -.59), (.18, -.55), (.36, -.43)], .1, R)
@w("皱纹", 12, 6)
def _():
    gk(**{**OPA, "falten": False}); [bogen(0, .42 + .15 * i, .42 - .06 * i, .05, .04, R) for i in range(3)]
    for k in (-1, 1): [strich([(k * .6, .12 + .02 * i), (k * .78, .12 + .12 * i)], .035, R) for i in (-1, 0, 1)]; strich([(k * .28, -.2), (k * .48, -.38), (k * .44, -.6)], .04, R)
@w("酒窝", 12, 6)
def _(): gk(mund="", stil="lang", augen="froh"); bogen(0, -.32, .36, -.22, .05); [(kugel(*auf(k * .5, -.32, 1.0), .09, R, (1, .4, 1))) for k in (-1, 1)]; pfeil((1.45, -.9, -.75), (.72, -.92, -.42), "gelb", .06, .18)
def haarkopf(**k):
    """Graues Gesicht, farbiges Haar."""
    with blass(): kopf(**{**k, "stil": "glatze"})
    kopf(**{**k, "mund": "", "augen": "", "nase": False, "ohren": False, "haut_": None})
@w("头发", 14, 6)
def _(): haarkopf(stil="lang", haar=R)
@w("长发", 24, 6)
def _(): haarkopf(stil="lang", haar=R); haut(lambda u, v: (1.16 * math.sin((u - .5) * 3.2), 1.16 * math.cos((u - .5) * 3.2) , -1.4 - 1.0 * v), R, d=.16)
@w("短发", 14, 6)
def _(): haarkopf(stil="kurz", haar=R)
@w("卷发", 14, 6)
def _(): haarkopf(stil="locken", haar=R)
@w("直发", 14, 6)
def _():
    haarkopf(stil="lang", haar=R); [haut(lambda u, v, k=k: (k * (1.12 + .02 * v), -.35 + .5 * u, .1 - 1.9 * v), R, d=.14) for k in (-1, 1)]; [stab((k * 1.24, -.25 + .17 * i, -.3), (k * 1.26, -.25 + .17 * i, -1.7), .025, "#a3101c") for k in (-1, 1) for i in range(3)]
@w("辫子", 14, 6)
def _(): haarkopf(stil="zopf", haar=R); [kugel(k * 1.05, -.05, -1.6, .15, "gelb") for k in (-1, 1)]
@w("刘海儿", 12, 6)
def _():
    with blass(): kopf(stil="bob")
    haut(lambda u, v: auf((u - .5) * 1.55 * (1 - .12 * v), .86 - .5 * v + .025 * math.cos(u * 40), 1.12), R, 40, 10, .1)
@w("胡子", 14, 4)
def _(): gk(stil="kurz", mund=""); kopf(stil="", mund="", augen="", nase=False, ohren=False, haut_=None, bart=R)
@w("光头", 16, 10)
def _(): kopf(stil="glatze"); funkel(.5, -.75, .85, .28, "leucht:#ffffff")
@w("染发", 16, 8)
def _():
    haarkopf(stil="bob", haar="lila")
    with T(1.28, -.8, .95, ry=-52, s=1.75):
        platte([(-.06, -1.15), (.06, -1.15), (.085, -.7), (.06, -.3), (.2, -.1), (-.2, -.1), (-.06, -.3), (-.085, -.7)], .12, "#8a5228", r=.05); box(0, 0, .02, .46, .16, .24, "metall", .03)
        [stab((-.19 + .0475 * i, y, .12), (-.23 + .0575 * i, y * .4, .52 + .05 * math.sin(i * 2.1)), .035, "lila", .02) for i in range(9) for y in (-.04, .04)]
@w("理发", 16, 8)
def _():
    gk(stil="bob")
    with T(1.35, -.55, .3, ry=-62, s=.85):
        for k in (-1, 1):
            with T(0, -.04 * k, 0, ry=k * 17): platte([(-.1, -.1), (.1, -.1), (.12 if k > 0 else .03, .9), (0, 1.35), (-.03 if k > 0 else -.12, .9)], .06, "metall", r=.015); stab((0, 0, 0), (0, 0, -.5), .085, R)
        [ring(k * .28, 0, -.85, .27, .09, R, "y") for k in (-1, 1)]
    [stab((x, -1.0, z), (x + .12, -1.0, z - .2), .035, "dbraun") for x, z in ((.35, -1.2), (.6, -1.45), (.1, -1.5))]
def paarv(a, b):
    """Ein Farbiger neben einem Grauen."""
    a()
    with blass(): b()
@w("高", 10, 6)
def _():
    paarv(lambda: mensch(0, 0, 0, s=1.0, hemd=R, **MANN), lambda: mensch(.95, 0, 0, s=.62, **MANN)); pfeil((-.75, 0, 0), (-.75, 0, 2.05), "gelb", .05, .16)
@w("矮", 10, 6)
def _():
    paarv(lambda: mensch(.95, 0, 0, s=.62, hemd=R, **MANN), lambda: mensch(0, 0, 0, s=1.0, **MANN)); pfeil((1.6, 0, 2.05), (1.6, 0, 1.35), "gelb", .05, .16)
def breit(x, f, hemd):
    with T(x, 0, 0, s=(f, max(.75, f * .9), 1)): mensch(0, 0, 0, hemd=hemd, k=.001, kz=1.2)
    kopf(x, 0, 1.63, .37 * (1 + (f - 1) * .15))
@w("胖", 10, 6)
def _():
    breit(0, 1.0, R); kugel(0, -.05, .88, .62, R, (1.05, .95, .85)); [(stab((k * .4, 0, 1.15), (k * .8, -.12, .72), .1, R), kugel(k * .8, -.12, .72, .13, "haut")) for k in (-1, 1)]
    with blass(): mensch(1.25, .2, 0, **MANN)
@w("瘦", 10, 6)
def _():
    breit(0, .5, R)
    with blass(): mensch(1.0, .2, 0, **MANN)
@w("漂亮", 12, 6)
def _(): kopf(stil="lang", augen="froh", wangen=True, lippen=R); bluete(.75, -.75, .75, 1.3, "rosa", "gelb", rx=75); funkel(-1.35, 0, .95, .25); funkel(1.45, 0, -.2, .18)
@w("帅", 14, 6)
def _(): kopf(stil="igel", mund="schief", augen=""); [kugel(*auf(k * .38, .1, 1.08), .27, "schwarz", (1.1, .35, .8), rz=k * 20) for k in (-1, 1)]; stab(auf(-.15, .18, 1.12), auf(.15, .18, 1.12), .05, "schwarz"); [stab(auf(k * .6, .15, 1.12), (k * 1.03, .05, .12), .045, "schwarz") for k in (-1, 1)]; funkel(1.25, -.4, .7, .28)
@w("可爱", 10, 6)
def _():
    C = "#f3d6b0"; kugel(0, 0, -1.15, .55, C, (1, .9, .85)); kugel(0, 0, .1, 1.05, C, (1.12, .95, .95)); [kugel(k * .85, .1, .88, .3, C) for k in (-1, 1)]; [kugel(k * .85, -.1, .88, .19, "rosa") for k in (-1, 1)]
    for k in (-1, 1): kugel(k * .46, -.86, .0, .33, "schwarz", (1, .45, 1.15), rz=k * 24); kugel(k * .46 + .1, -1.03, .16, .115, "weiss", (1, .5, 1)); kugel(k * .46 - .09, -1.03, -.13, .055, "weiss", (1, .5, 1)); kugel(k * .82, -.62, -.36, .16, "rosa", (1, .4, .7), rz=k * 45); kugel(k * .42, -.4, -1.0, .17, C)
    kugel(0, -.98, -.3, .075, "schwarz", (1.2, .7, .8)); rohr([(-.12, -.95, -.44), (-.05, -.96, -.49), (0, -.97, -.43), (.05, -.96, -.49), (.12, -.95, -.44)], .025, "dbraun", weich=True); herz(1.3, -.2, 1.25, .28)
@w("年轻", 10, 6)
def _():
    mensch(-.1, -.3, 0, hemd=R, mund="froh", **JUNGE)
    with blass(): mensch(.75, .15, 0, s=1.15, **{**MANN, "bart": "dbraun"})
@w("老", 10, 6)
def _():
    paarv(lambda: mensch(.95, 0, 0, rz=42, neig=30, hemd=R, li=(-.3, -.3, .75), re=(.3, -.62, 1.02), **OPA), lambda: mensch(-.35, .1, 0, stil="igel"))
    with T(.95, 0, 0, rz=42): rohr([(.3, -1.0, 0), (.3, -.97, .72), (.3, -.93, .84), (.3, -.8, .87), (.3, -.7, .8)], .045, "holz", weich=True)
@w("个子", 12, 6, 1)
def _():
    mensch(0, 0, 0, hemd=R, **MANN); box(-.95, .1, 1.1, .3, .1, 2.2, "gelb"); [box(-.86 if i % 2 else -.9, .04, .2 + .2 * i, .12 if i % 2 else .2, .04, .03, "schwarz", .005) for i in range(10)]; box(-.35, .0, 2.08, 1.3, .4, .07, "holz")
@w("身材", 10, 6, 1)
def _():
    rot(rund([(.0, .86), (.2, .88), (.4, 1.02), (.44, 1.14), (.36, 1.34), (.19, 1.58), (.24, 1.76), (.33, 1.94), (.3, 2.1), (.15, 2.22), (.09, 2.28), (0, 2.3)]), R)
    rot(rund([(.42, 1.1), (.45, 1.0), (.43, .8), (.38, .62), (.36, .62), (.3, .85)]), R); [kugel(k * .15, -.2, 1.93, .16, R) for k in (-1, 1)]
    [(stab((k * .19, 0, .75), (k * .15, 0, .1), .115, "haut", .07), kugel(k * .15, -.07, .05, .1, R, (.8, 1.5, .6)), stab((k * .3, 0, 2.08), (k * .66, .02, 1.66), .07, "haut"), stab((k * .66, .02, 1.66), (k * .4, -.12, 1.28), .065, "haut"), kugel(k * .4, -.14, 1.28, .085, "haut")) for k in (-1, 1)]; stab((0, 0, 2.2), (0, 0, 2.4), .09, "haut"); kopf(0, 0, 2.62, .3, stil="lang", lippen=R)
@w("苗条", 10, 6, 1)
def _():
    with T(0, 0, 0, s=(.62, .7, 1)): mensch(0, 0, 0, hemd=R, rock=R, k=.001, kz=1.2)
    kopf(0, 0, 1.63, .34, stil="lang")
    with blass(): mensch(1.1, .2, 0, rock="grau", **FRAU)
@w("强壮", 10, 6)
def _():
    mensch(0, 0, 0, hemd=R, li=None, re=None, **MANN)
    for k in (-1, 1): stab((k * .3, 0, 1.12), (k * .72, 0, 1.08), .13, "haut"); kugel(k * .52, 0, 1.2, .18, "haut"); stab((k * .72, 0, 1.08), (k * .66, 0, 1.55), .11, "haut"); kugel(k * .65, 0, 1.62, .15, "haut")

