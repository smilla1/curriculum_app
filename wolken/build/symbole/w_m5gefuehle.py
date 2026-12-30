from leute import *
R = "rot"
def wolke(x=0, y=0, z=0, s=1, f="weiss"): [kugel(x + a * s, y, z + b * s, r * s, f) for a, b, r in ((-.5, 0, .32), (0, .15, .42), (.48, 0, .34), (0, -.05, .35), (-.22, -.08, .3), (.25, -.08, .3))]
def ruf(x, y, z, s=1, f=R): rot([(0, 0), (.1, .05), (.2, .75), (.14, .9), (0, .95)], f, x, y, z); kugel(x, y, z - .2, .13, f)
@w("高兴", 12, 6, 1)
def _(): kopf(mund="froh", augen="froh", wangen=True)
@w("快乐", 12, 6, 1)
def _(): mensch(0, 0, .35, hemd=R, li=(-.6, -.05, 1.7), re=(.6, -.05, 1.7), bein=((-.2, .15), (.25, .15)), mund="froh", augen="froh", **MANN); kugel(0, 0, .0, .45, "dgrau", (1, .6, .04))
@w("开心", 12, 6, 1)
def _(): kopf(mund="froh", augen="froh", wangen=True, stil="zopf"); [stab((1.4 * math.cos(a), .3, 1.4 * math.sin(a)), (1.65 * math.cos(a), .3, 1.65 * math.sin(a)), .06, "leucht:gelb") for a in [math.pi / 8 * i for i in range(1, 8)]]
@w("幸福", 12, 6, 1)
def _():
    kopf(mund="lach", augen="froh", wangen=True, stil="lang")
    with T(1.5, -.95, -.5, ry=-8, s=.68):
        o = lambda r: [(r * 1.0 * math.sin(math.radians(a)), -r * 1.12 * math.cos(math.radians(a))) for a in range(-150, 151, 10)]
        platte(o(.95) + o(.55)[::-1], .24, "stahl", r=.05); [kugel(.75 * math.sin(math.radians(a)), -.13, -.84 * math.cos(math.radians(a)), .06, "dbraun", (1, .4, 1)) for a in (-125, -85, -45, 45, 85, 125)]; [box(k * .4, 0, .78, .5, .26, .16, "stahl", .05, ry=k * -30) for k in (-1, 1)]
def daumen(x=0, y=0, z=0, s=1, f="haut", runter=False):
    with T(x, y, z, ry=180 if runter else 0, s=s): box(0, 0, 0, .6, .4, .6, f, .12); [stab((.1, -.18, .2 - .14 * i), (-.22, -.24, .2 - .14 * i), .085, f) for i in range(4)]; stab((-.1, 0, .2), (-.12, 0, .68), .12, f); zyl(.48, 0, -.02, .28, .35, "blau", "x")
@w("满意", 12, 6, 1)
def _():
    from handmodell import hand3, HOCH
    kopf(mund="lach", augen="zu", wangen=True); hand3(h=HOCH, spiegel=True, x=1.32, y=-1.2, z=-.72, rz=180, ry=-90, s=1.05, dick=.03, arm=.3)
@w("感动", 12, 6, 1)
def _(): kopf(mund="lach", brauen="sorge", traenen=1, stil="lang"); herz(1.15, -.85, -.65, .42)
@w("激动", 12, 6, 1)
def _():
    kopf(mund="o", augen="weit", brauen="hoch", wangen=True, stil="igel"); [stab((k * 1.3, 0, .3 + .35 * i), (k * 1.6, 0, .38 + .42 * i), .05, "leucht:gelb") for k in (-1, 1) for i in (-1, 0, 1)]
@w("放心", -14, 6, 1)
def _():
    kopf(mund="klein", augen="zu"); [rohr([(-.35 - .22 * i - .25 * j, -1.05 - .08 * i, -.55 - .13 * j + .05 * math.sin(i * 2)) for i in range(5)], .05, "hblau", weich=True) for j in (0, 1)]
@w("轻松", 12, 8, 1)
def _():
    [stab((k * 2.0, 0, 0), (k * 1.8, 0, 1.85), .08, "holz") for k in (-1, 1)]; h = lambda x: 1.62 - 1.0 * (1 - (x / 1.75) ** 2); g = lambda x, d=0: (lambda n: (x - 2 * x / 3.06 * d / n, h(x) + d / n))(math.hypot(1, 2 * x / 3.06))
    tuch(lambda u, v: ((u - .5) * 3.5, (v - .5) * 1.15 * (1 - .75 * abs(2 * u - 1) ** 3), h((u - .5) * 3.5) + .16 * (2 * v - 1) ** 2), R, 50, 14, .06)
    P = lambda x, d, y=0: (lambda q: (q[0], y, q[1]))(g(x, d))
    from modell import guss, kette
    guss(lambda: kette([P(-.55, .3), P(-.3, .31), P(0, .3), P(.18, .27)], (.2, .27, .25, .2), "blau"), "blau", .025, 8)
    for k in (-1, 1): guss(lambda: kette([P(.2, .26, k * .13), P(.55, .24, k * .14), P(.88, .23, k * .15), P(1.15, .22, k * .16)], (.14, .13, .115, .1), "dblau"), "dblau", .025, 5); q = P(1.27, .3, k * .17); kugel(*q, .13, "dgrau", (.7, .85, 1.4), ry=-35)
    q = P(-.93, .42); guss(lambda: kette([P(-.5, .36, -.24), P(-.28, .5, -.42), P(-.02, .6, -.22)], (.1, .09, .085), "blau"), "blau", .02, 4); kugel(*P(.06, .62, -.12), .11, "haut")
    with T(q[0], 0, q[2], ry=-52): kopf(0, 0, 0, .37, rz=20, rx=-22, augen="zu")
def note(x, y, z, s=1, f="gelb"):
    with T(x, y, z, s=s): kugel(0, 0, 0, .16, f, (1.2, .7, .85), ry=-20); stab((.16, 0, .05), (.16, 0, .7), .035, f); rohr([(.16, 0, .7), (.35, 0, .55), (.38, 0, .35)], .04, f, weich=True)
@w("愉快", -14, 6, 1)
def _():
    kopf(mund="kuss", augen="froh", wangen=True); note(-1.35, -.4, .55, 1.1); note(-1.65, -.3, -.15, .8, "orange")
@w("难过", 12, 6, 1)
def _(): kopf(mund="traurig", brauen="sorge", traenen=1)
@w("伤心", 12, 6, 1)
def _(): kopf(mund="traurig", brauen="sorge", augen="zu", traenen=2, stil="lang"); herz(1.3, -.8, -.7, .4); platte([(.05, .35), (-.08, .12), (.07, 0), (-.08, -.15), (.03, -.35), (.02, -.35), (-.02, -.15), (.13, 0), (-.02, .12), (.1, .35)], .1, "schwarz", 1.3, -.96, -.72, r=.005)
@w("生气", 12, 6)
def _(): kopf(mund="zaehne", brauen="wut", stil="igel", haut_="#ff7a4a"); [dampf(k * 1.35, 0, .35, .7, r=.07, a=.1) for k in (-1, 1)]
@w("担心", 12, 6, 1)
def _(): kopf(mund="welle", brauen="sorge", stil="lang"); tropfen(.95, -.75, .45, .55)
@w("害怕", 12, 6)
def _(): kopf(mund="schrei", brauen="sorge", augen="weit", haut_="#c9dcff"); [hand(k * .92, -.72, -.55, rx=0, ry=k * -12, s=.62, f="#c9dcff", aermel=R) for k in (-1, 1)]
@w("着急", 14, 6, 1)
def _():
    zyl(-1.0, .1, 1.3, .5, .12, "weiss", "y"); ring(-1.0, .04, 1.3, .5, .07, R, "y"); stab((-1.0, -.03, 1.3), (-1.0, -.03, 1.65), .035, "schwarz"); stab((-1.0, -.03, 1.3), (-.8, -.03, 1.4), .035, "schwarz")
    mensch(.35, 0, 0, hemd=R, bein=((-.05, -.35), (.05, .38)), li=(-.38, -.35, 1.45), re=(.38, -.35, 1.45), mund="o", augen="weit", brauen="sorge", **MANN); tropfen(.85, -.2, 1.95, .35)
@w("紧张", 12, 6, 1)
def _(): kopf(mund="zaehne", brauen="sorge", augen="weit"); tropfen(-.95, -.7, .5, .4); tropfen(1.0, -.7, .3, .5)
@w("失望", 12, 2, 1)
def _(): kopf(rx=14, mund="traurig", brauen="sorge", augen="zu", stil="lang")
@w("无聊", 14, 6, 1)
def _(): kopf(ry=16, mund="gerade", augen="strich"); hand(.72, -.72, -.85, ry=-10, s=.75, aermel="blau")
@w("烦恼", 12, 6, 1)
def _(): kopf(mund="welle", brauen="sorge"); blitz(-.75, 0, 1.45, .4); blitz(.75, 0, 1.45, .4); wolke(0, .1, 1.55, .75, "dgrau")
@w("后悔", 12, 6, 1)
def _():
    kopf(mund="traurig", augen="zu", brauen="sorge", stil="igel"); [(kugel(*auf(k * .62, .5, 1.12), .22, "haut"), stab(auf(k * .7, .45, 1.15), (k * 1.35, -.5, -.55), .17, "blau")) for k in (-1, 1)]
@w("孤独", 16, 16, 1)
def _():
    box(0, 0, .42, 2.6, .7, .1, "holz"); [box(k * 1.1, 0, .2, .12, .6, .4, "braun") for k in (-1, 1)]; box(0, .33, .85, 2.6, .08, .35, "holz"); mensch(-.85, -.05, -.05, hemd=R, sitzt=True, mund="traurig", li=(-.15, -.45, .7), re=(.15, -.45, .7), s=.95, **MANN)
@w("嫉妒", 12, 6, 1)
def _(): kopf(mund="traurig", brauen="wut", augen="seite", haut_="#a9d66b", stil="lang")
@w("笑", 12, 6)
def _():
    kopf(mund="froh", augen="froh", ry=14)
@w("哭", 12, 6)
def _(): kopf(mund="schrei", brauen="sorge", augen="zu", traenen=2); [stab(auf(k * .42, -.05, 1.06), (k * .5, -.98, -.95), .09, "wasser") for k in (-1, 1)]
@w("爱", 12, 6)
def _(): kopf(augen="herz", mund="froh", wangen=True)
@w("喜欢", 12, 6, 1)
def _(): kopf(mund="lach", augen="froh", wangen=True); herz(1.1, -.9, -.5, .48)
@w("讨厌", 8, 6, 1)
def _():
    from koerper import faust
    kopf(mund="traurig", brauen="wut", augen="strich")
    for k in (-1, 1):
        with T(k * 1.05, -.95, -.75, ry=k * 6, s=(.62 * k * -1, .62, .62)): faust(f="haut"); zyl(0, 0, -.72, .4, .4, "blau")
@w("羡慕", 14, 8, 1)
def _():
    mensch(-.7, -.1, 0, rz=38, hemd=R, mund="froh", augen="froh", li=(-.1, -.5, 1.12), re=(.1, -.5, 1.12), **MANN)
    with T(-.7, -.1, 0, rz=38):
        [kugel(k * .075, -.56, 1.2, .17, "haut", (.45, .75, 1.15), ry=k * -8) for k in (-1, 1)]
    [stab(p, q, .03, "gelb") for p, q in (((-.21, -.6, 1.55), (-.13, -.6, 1.72)), ((-.12, -.6, 1.4), (.03, -.6, 1.5)), ((-.09, -.6, 1.2), (.09, -.6, 1.2)))]
    with blass(): mensch(.8, .1, 0, re=(.5, -.1, 1.55), **MANN)
    rot([(0, 0), (.2, 0), (.06, .08), (.06, .2), (.2, .35), (.24, .6), (0, .55)], "gold", 1.3, .0, 1.6)
@w("想念", 14, 8, 1)
def _():
    kopf(-.55, 0, -.45, .8, brauen="sorge", mund="traurig", stil="lang"); wolke(.85, .1, 1.0, 1.05); [kugel(.25 - .22 * i, 0, .5 - .15 * i, .1 - .025 * i, "weiss") for i in range(2)]; kopf(.72, -.45, 1.0, .26); herz(1.2, -.42, 1.05, .16)
@w("原谅", 12, 10, 1)
def _(): mensch(-.5, 0, 0, rz=55, hemd="blau", re=(.25, -.55, 1.1), li=(-.3, -.35, .8), mund="lach", **MANN); mensch(.65, 0, 0, rz=-55, hemd=R, li=(-.3, -.35, 1.0), neig=15, mund="traurig", augen="zu", **FRAU); herz(.05, -.1, 2.3, .27)
@w("心情", 12, 6, 1)
def _(): [kopf(x, 0, z, .62, stil="glatze", ohren=False, haut_=f, **k) for x, z, f, k in ((-.75, .65, "haut", dict(mund="froh", augen="froh")), (.75, .65, "hblau", dict(mund="traurig", brauen="sorge", traenen=1)), (-.75, -.75, "#ff7a4a", dict(mund="zaehne", brauen="wut")), (.75, -.75, "#a9d66b", dict(mund="gerade")))]
@w("感觉", 12, 6, 1)
def _():
    mensch(0, 0, 0, hemd="blau", li=(-.13, -.47, .86), re=(.13, -.47, .86), augen="zu", mund="lach", **MANN); herz(.0, -.4, 1.06, .21); [ring(0, -.5, 1.05, r, .03, R, "y", a - 25, a + 25) for r in (.55, .72) for a in (0, 180)]
@w("感情", 12, 6, 1)
def _(): herz(0, 0, 0, 1.2); kugel(-.35, -.3, .3, .1, "schwarz", (1, .5, 1.3)); kugel(.35, -.3, .3, .1, "schwarz", (1, .5, 1.3)); rohr([(-.25, -.3, 0), (0, -.3, -.12), (.25, -.3, 0)], .045, "dbraun", weich=True)
@w("压力", 14, 8, 1)
def _():
    mensch(0, 0, 0, s=.95, hemd="blau", li=(-.5, -.05, 1.95), re=(.5, -.05, 1.95), mund="traurig", brauen="sorge", **MANN); kugel(0, 0, 2.62, .72, "dgrau", (1.2, .9, .85))
@w("突然", 12, 6, 1)
def _(): platte([((1.7 if i % 2 == 0 else 1.05) * math.sin(math.pi * i / 9), (1.35 if i % 2 == 0 else .85) * math.cos(math.pi * i / 9)) for i in range(18)], .2, "leucht:gelb", 0, 0, 0); ruf(0, -.3, -.25, 1)
