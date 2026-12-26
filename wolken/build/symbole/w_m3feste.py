from leute import *
from w_m1familie import paar, ringe, schleier
R = "rot"
def grau(*a, **k):
    with blass(): mensch(*a, **k)
def laterne(x=0, y=0, z=0, s=1, f="rot"):
    with T(x, y, z, s=s):
        kugel(0, 0, 0, .8, f, (1.1, 1.1, .85))
        for i in range(8): a = math.pi / 4 * i + .2; rohr([(.9 * math.cos(a) * math.cos(b), .9 * math.sin(a) * math.cos(b), .7 * math.sin(b)) for b in [math.radians(k) for k in range(-75, 76, 15)]], .02, "gold")
        [zyl(0, 0, k * .68, .38, .14, "gold") for k in (-1, 1)]; stab((0, 0, .75), (0, 0, 1.15), .03, "gold"); zyl(0, 0, -.85, .05, .2, "gold"); [stab((.1 * math.cos(i), .1 * math.sin(i), -.92), (.13 * math.cos(i), .13 * math.sin(i), -1.5), .025, "gelb") for i in range(7)]
def boeller(x=0, y=0, z=0, s=1):
    with T(x, y, z, s=s):
        stab((0, 0, 1.3), (0, 0, -1.2), .03, "gold")
        for i in range(6):
            for k in (-1, 1): 
                with T(k * .26, 0, .85 - .38 * i, ry=k * -38): zyl(0, 0, 0, .13, .5, "rot"); zyl(0, 0, .2, .135, .07, "gold"); zyl(0, 0, -.2, .135, .07, "gold")
def feuerwerk(x, y, z, s=1, f="gelb", n=12):
    for i in range(n): a = 2 * math.pi * i / n; stab((x + .25 * s * math.cos(a), y, z + .25 * s * math.sin(a)), (x + .8 * s * math.cos(a), y, z + .8 * s * math.sin(a)), .05 * s, "leucht:" + f, .02 * s); kugel(x + s * math.cos(a), y, z + s * math.sin(a), .07 * s, "leucht:" + f)
def torte(x=0, y=0, z=0, s=1, kerzen=5):
    with T(x, y, z, s=s):
        zyl(0, 0, .03, 1.05, .06, "weiss"); zyl(0, 0, .35, .85, .6, "rosa", b=.08); zyl(0, 0, .82, .58, .45, "creme", b=.07); [kugel(.85 * math.cos(a), .85 * math.sin(a), .64, .11, "weiss") for a in [math.pi / 9 * i for i in range(18)]]
        for i in range(kerzen): a = 2 * math.pi * i / kerzen + .3; X, Y = .36 * math.cos(a), .36 * math.sin(a); zyl(X, Y, 1.2, .045, .35, ("rot", "blau", "gelb", "gruen", "lila")[i % 5]); feuer(X, Y, 1.38, .22)
def geschenk(x=0, y=0, z=0, s=1, f="rot", b="gelb"):
    with T(x, y, z, s=s): box(0, 0, .5, 1.2, 1.2, 1, f); box(0, 0, 1.06, 1.32, 1.32, .22, f); [box(0, 0, .59, *a, 1.2, b, .02) for a in ((.22, 1.35), (1.35, .22))]; [ring(k * .24, 0, 1.35, .22, .07, b, "y", rx=0, ry=k * 20) for k in (-1, 1)]; kugel(0, 0, 1.22, .11, b)
def mond(x, y, z, r=.8): zyl(x, y, z, r, .1, "leucht:#ffe58a", "y")
def mondkuchen(x=0, y=0, z=0, s=1):
    with T(x, y, z, s=s):
        zyl(0, 0, .25, .72, .5, "#c9762b", b=.06); [zyl(.7 * math.cos(a), .7 * math.sin(a), .25, .16, .48, "#c9762b", b=.05) for a in [math.pi / 6 * i for i in range(12)]]; zyl(0, 0, .5, .58, .08, "#e09a4a"); [kugel(.3 * math.cos(a), .3 * math.sin(a), .55, .16, "#c9762b", (1.2, .7, .35), rz=math.degrees(a)) for a in [math.pi / 3 * i for i in range(6)]]; kugel(0, 0, .55, .12, "#c9762b", (1, 1, .5))
def zongzi(x=0, y=0, z=0, s=1, rz=0):
    with T(x, y, z, rz=rz, s=s):
        o = netz([(-.8, -.45, 0), (.8, -.45, 0), (0, .7, 0), (0, -.05, 1.15)], [(0, 2, 1), (0, 1, 3), (1, 2, 3), (2, 0, 3)]); fertig(o, "dgruen", kante=.14, seg=5); rohr([(-.56, -.45, .3), (.56, -.45, .3), (0, .42, .3)], .035, "creme", True); rohr([(-.4, -.4, .5), (.4, -.4, .5), (0, .28, .5)], .035, "creme", True); rohr([(.0, -.46, .3), (.1, -.7, .1), (-.05, -.8, .02)], .03, "creme", weich=True)
def jiaozi(x=0, y=0, z=0, s=1, rz=0):
    with T(x, y, z, rz=rz, s=s): kugel(0, 0, .2, .5, "creme", (1.15, .62, .6)); tuch(lambda u, v: (.62 * math.cos(math.pi * u), -.02 + .05 * math.sin(u * 44) * v, .22 + (.42 + .16 * v) * math.sin(math.pi * u)), "#fbe3bd", 70, 6, .07)
def schale(x=0, y=0, z=0, s=1, f="blau", drin=None):
    with T(x, y, z, s=s): rot([(0, 0), (.35, 0), (.38, .1), (.75, .45), (.85, .75), (.8, .75), (.7, .5), (0, .42)], f); drin and zyl(0, 0, .6, .73, .05, drin)
@w("节日", 12, 8, 1)
def _(): laterne(0, 0, .1); feuerwerk(-1.35, .6, 1.0, .6, "gelb"); feuerwerk(1.35, .6, .8, .6, "orange")
@w("春节", 14, 8)
def _(): laterne(-.75, 0, .55, .75); laterne(.75, 0, .55, .75); boeller(0, -.2, -.35, .8)
@w("中秋节", 14, 12, 1)
def _(): mond(0, .8, 1.35, 1.05); mondkuchen(-.45, 0, 0, .7); mondkuchen(.65, -.25, 0, .7)
def boot(x=0, z=0, s=1):
    with T(x, 0, z, s=s):
        tuch(lambda u, v: ((u - .5) * 3.0, .32 * math.cos(math.pi * (u - .5)) * (v * 2 - 1), .02 + .55 * (v * 2 - 1) ** 2 * .5 + .9 * abs(u - .5) ** 3 * 4), "rot", 40, 16, .07); rohr([(-1.45, 0, .4), (-1.75, 0, .75), (-1.7, 0, 1.15)], .15, "gruen", weich=True)
        kugel(-1.85, 0, 1.22, .24, "gruen", (1.35, .8, .85)); [kugel(-1.9, k * .15, 1.4, .07, "weiss") for k in (-1, 1)]; [stab((-1.65, k * .1, 1.4), (-1.4, k * .18, 1.65), .05, "gold", .02) for k in (-1, 1)]; [platte([(0, 0), (.22, .06), (0, .22)], .06, "gelb", -1.62 + .05 * i, 0, 1.05 - .2 * i) for i in range(3)]
@w("端午节", 14, 14)
def _():
    kugel(0, -.1, -.05, 1, "wasser", (2.3, .8, .08)); boot(); [(mensch(-.75 + .65 * i, 0, .1, rz=-90, s=.52, hemd="gelb", li=(-.5, -.35, .75), re=(.2, -.45, .9), **MANN), stab((-.95 + .65 * i, -.2, .85), (-.75 + .65 * i, -.6, .05), .03, "holz")) for i in range(3)]
@w("元宵节", 12, 8, 1)
def _(): laterne(-.7, .1, .9, .62, "rot"); laterne(.75, .1, .9, .62, "orange"); schale(0, -.35, -.75, .8, "blau", "creme"); [kugel(.2 * math.cos(a), -.35 + .2 * math.sin(a), -.2, .2, "weiss") for a in (.6, 2.6, 4.7)]
@w("国庆节", 16, 8)
def _():
    zyl(-1.0, 0, 0, .05, 3, "stahl"); kugel(-1.0, 0, 1.55, .09, "gold"); tuch(lambda u, v: (-.95 + 2.0 * u, .1 * math.sin(u * 7), 1.42 - 1.3 * v), "rot", 40, 10, .05); st = lambda x, z, s: platte([((s if i % 2 == 0 else s * .4) * math.sin(math.pi * i / 5), (s if i % 2 == 0 else s * .4) * math.cos(math.pi * i / 5)) for i in range(10)], .1, "gelb", x, .1 * math.sin((x + .95) * 3.5) - .05, z, r=.01); st(-.55, 1.02, .28); [st(x, z, .09) for x, z in ((-.12, 1.28), (.03, 1.12), (.03, .92), (-.12, .76))]
@w("圣诞节", 18, 8)
def _():
    zyl(0, 0, .15, .16, .4, "braun"); [rot([(0, 1.0 - .1 * i), (.95 - .2 * i, 0), (.8 - .2 * i, -.05), (0, .05)][::-1], "dgruen", 0, 0, .35 + .58 * i) for i in range(3)]
    for i in range(16): a = i * 2.4; h = .42 + .1 * i; r = [.86, .66, .46][min(2, int((h - .35) / .58))] - ((h - .35) % .58) * .75; kugel(r * math.cos(a), r * math.sin(a), h + .02, .08, ("rot", "gelb", "blau")[i % 3])
    platte([((.26 if i % 2 == 0 else .11) * math.sin(math.pi * i / 5), (.26 if i % 2 == 0 else .11) * math.cos(math.pi * i / 5)) for i in range(10)], .09, "leucht:gelb", 0, 0, 2.5); geschenk(.85, -.55, 0, .36)
@w("新年", 12, 8, 1)
def _():
    box(0, 0, 0, 1.7, .16, 1.6, "weiss", .06); box(0, -.02, .62, 1.7, .18, .42, "rot", .05); text("1. 1.", .62, "schwarz", 0, -.1, -.15); [ring(k * .45, 0, .85, .12, .035, "stahl", "x") for k in (-1, 1)]; feuerwerk(-1.35, .3, 1.15, .55, "gelb"); feuerwerk(1.35, .3, 1.15, .55, "orange")
@w("生日", 14, 16)
def _(): torte()
@w("过年", 12, 10, 1)
def _(): mensch(-.75, 0, 0, hemd=R, mund="froh", re=(.5, -.2, 1.3), **MANN); mensch(.55, .2, 0, hemd=R, rock=R, mund="froh", **MAED); boeller(1.35, -.1, 1.15, .75); laterne(-.05, .5, 2.55, .42)
@w("庆祝", 14, 8)
def _():
    import random; Q = random.Random(2)
    with T(-.55, 0, -.6, ry=38): rot([(0, -.9), (.55, .45), (.5, .45), (0, .3)], "gelb"); [ring(0, 0, z, .07 + .41 * (z + .75), .035, "rot") for z in (-.45, -.1, .25)]
    for i in range(34): a = Q.uniform(.1, 1.45); r = Q.uniform(.5, 2.1); box(-.3 + r * math.cos(a), Q.uniform(-.3, .3), -.35 + r * math.sin(a), .15, .04, .1, Q.choice(("rot", "blau", "gelb", "gruen", "rosa", "lila")), .01, rx=Q.uniform(0, 180), ry=Q.uniform(0, 180))
    rohr([(.0, -.2, -.1), (.35, -.2, .3), (.3, -.2, .65), (.75, -.2, .95), (.7, -.2, 1.35)], .045, "rosa", weich=True)
def strauss(x=0, y=0, z=0, s=1):
    with T(x, y, z, s=s): rot([(0, -.9), (.5, .1), (.45, .1), (0, -.1)], "weiss"); ring(0, 0, -.42, .23, .05, "rot"); [bluete(a, b - .05, c, .8, f, "gelb") for a, b, c, f in ((-.35, 0, .25, "rosa"), (.35, 0, .25, "rot"), (0, -.2, .3, "gelb"), (-.15, .1, .6, "rot"), (.22, .1, .58, "rosa"))]; [blattgr(0, 0, .1, .75, r, 0, -30) for r in (20, 160, 200, 340)]
@w("祝贺", 12, 10, 1)
def _(): grau(.8, 0, 0, rz=-50, li=(-.3, -.4, .95), mund="froh", **FRAU); mensch(-.8, 0, 0, rz=50, hemd=R, re=(.3, -.5, 1.0), mund="froh", **MANN); strauss(0, -.45, 1.15, .55)
@w("祝", 12, 8, 1)
def _():
    mensch(0, 0, 0, hemd=R, li=(-.04, -.4, 1.05), re=(.04, -.4, 1.05), augen="zu", **FRAU); funkel(-.8, 0, 1.9, .22); funkel(.8, 0, 2.05, .28); funkel(.95, 0, 1.45, .13)
@w("礼物", 28, 20)
def _(): geschenk()
@w("送", 12, 10, 1)
def _(): mensch(-.95, 0, 0, rz=55, hemd=R, li=(-.2, -.55, .95), re=(.25, -.55, .95), **MANN); grau(.95, 0, 0, rz=-55, li=(-.25, -.5, .95), re=(.2, -.5, .95), mund="froh", **FRAU); geschenk(-.18, -.25, .85, .33); pfeil((-.45, -.4, .45), (.55, -.4, .45), "gelb", .05, .15)
@w("红包", 14, 10)
def _(): box(0, 0, 0, 1.25, .1, 1.9, "rot", .06); platte([(-.6, .92), (.6, .92), (.6, .6), (0, .28), (-.6, .6)], .05, "#d11f2a", 0, -.06, 0); zyl(0, -.1, .32, .2, .06, "gold", "y"); ring(0, -.06, -.4, .38, .03, "gold", "y"); box(0, -.06, -.4, .3, .04, .3, "gold", .02, ry=45); box(.1, .06, .35, 1.05, .04, 1.6, "gruen", .02)
def glas(x, y, z, s=1, ry=0, f="gelb"):
    with T(x, y, z, 0, ry, 0, s): zyl(0, 0, .5, .4, .85, "#f0a020"); zyl(0, 0, .06, .45, .12, "hblau"); [stab((.4 * math.cos(b), .4 * math.sin(b), .15), (.4 * math.cos(b), .4 * math.sin(b), .85), .035, "gelb") for b in [math.pi / 4 * i for i in range(8)]]; [kugel(.25 * math.cos(a), .25 * math.sin(a), 1.0, .22, "weiss") for a in [1.05 * i for i in range(6)]]; kugel(0, 0, 1.05, .25, "weiss"); rohr([(.45, 0, .95), (.8, 0, .9), (.8, 0, .3), (.45, 0, .25)], .07, "weiss", weich=True)
@w("干杯", 10, 8)
def _():
    glas(.55, 0, -.4, 1, -16)
    with T(-.55, 0, -.4, rz=180): glas(0, 0, 0, 1, -16)
    [stab((.0 + .3 * k, -.1, 1.0), (.0 + .5 * k, -.1, 1.35), .04, "leucht:gelb") for k in (-1, 0, 1)]
def huetchen(x, y, z, s=.37, f="gelb"): rot([(0, 0), (.55, 0), (0, 1.15)][::1], f, x, y, z); kugel(x, y, z + 1.15, .13, "weiss")
@w("聚会", 12, 10)
def _():
    for x, y, t, f in ((-1.0, .1, MANN, "blau"), (0, .35, FRAU, R), (1.0, .1, {**MANN, "stil": "igel"}, "gruen")):
        mensch(x, y, 0, hemd=f, mund="froh", augen="froh", li=(-.5, -.1, 1.55), re=(.5, -.1, 1.55), **t)
        with T(x, y, 1.95, s=.42): huetchen(0, 0, 0, f="gelb")
    torte(0, -.75, 0, .5, 3)
@w("饺子", 16, 26)
def _(): rot([(0, 0), (.62, 0), (1.1, .18), (1.14, .22), (1.1, .25), (.66, .1), (0, .09)], "blau"); [jiaozi(x, y, .1, .62, r) for x, y, r in ((-.5, .1, 20), (.45, .25, -15), (0, -.45, 5))]
@w("月饼", 22, 30)
def _(): mondkuchen(-.3, .1, 0, 1); 
@w("粽子", 14, 26)
def _():
    for a, l in ((-6, 1.4), (186, 1.4), (55, 1.3), (125, 1.3), (-45, 1.2), (225, 1.2)):
        with T(0, 0, .0, rz=a): tuch(lambda u, v, l=l: (l * u, (v - .5) * .95 * math.sin(math.pi * min(1, .16 + .84 * u)) ** .8, .03 + .3 * u ** 2.2 + .12 * (2 * v - 1) ** 2), "gruen", 24, 9, .05); rohr([(l * u, 0, .07 + .3 * u ** 2.2) for u in (.1, .4, .7, .95)], .022, "dgruen", weich=True)
    o = netz([(-.8, -.5, 0), (.8, -.5, 0), (0, .7, 0), (0, -.02, 1.15)], [(0, 2, 1), (0, 1, 3), (1, 2, 3), (2, 0, 3)]); 
    with T(0, .05, .22): fertig(o, "weiss", kante=.16, seg=5)
    import random; Z = random.Random(5); E = [Vector(p) for p in ((-.8, -.5, 0), (.8, -.5, 0), (0, .7, 0), (0, -.02, 1.15))]
    for i, j in ((0, 1), (1, 2), (2, 0)):
        for _ in range(75):
            p, q = Z.random(), Z.random(); p, q = (p, q) if p + q < 1 else (1 - p, 1 - q); c = (E[0] + E[1] + E[2] + E[3]) / 4
            v = E[3] + (E[i] - E[3]) * p + (E[j] - E[3]) * q; v = c + (v - c) * .95; kugel(v.x, v.y + .05, v.z + .22, .09, "#f7f5fb", (1.5, .75, .75), rz=Z.uniform(0, 180), ry=Z.uniform(-50, 50))
@w("汤圆", 18, 32)
def _(): schale(0, 0, 0, 1.2, "rot", "creme"); [kugel(.42 * math.cos(a) * r, .42 * math.sin(a) * r, .76, .23, f) for a, r, f in ((.5, 1, "weiss"), (1.75, 1, "rosa"), (3.0, 1, "weiss"), (4.3, 1, "weiss"), (5.5, 1, "rosa"))]
@w("年夜饭", 12, 30, 1)
def _():
    zyl(0, 0, -.06, 1.7, .12, "rot"); zyl(0, 0, .02, .95, .06, "holz"); schale(0, 0, .05, .55, "blau", "orange"); 
    for i, a in enumerate([math.pi / 3 * k + .3 for k in range(6)]): teller(1.3 * math.cos(a), 1.3 * math.sin(a), 0, .55)
    kugel(.62, -.3, .14, .2, "orange", (1.5, .7, .6)); platte([(0, 0), (.16, .12), (.16, -.12)], .04, "orange", .85, -.3, .14, rx=0); [jiaozi(-.55 + .02 * i, -.35 + .28 * i, .06, .25, 30 * i) for i in range(2)]; [kugel(-.05 + .1 * i, .62 - .04 * i, .12, .1, "gruen") for i in range(4)]; laterne(0, 1.6, 1.6, .5)
@w("糖", 14, 10)
def _():
    kugel(0, 0, 0, .6, "rot"); [platte([(k * .5, 0), (k * 1.2, .42), (k * 1.05, 0), (k * 1.2, -.42)], .16, "rot") for k in (-1, 1)]; [box(x, -.3, z, .36, .36, .36, "weiss", .05, rz=r) for x, z, r in ((-.5, -.95, 10), (.0, -.95, -15), (.5, -.95, 25))]
@w("文化", 12, 10, 1)
def _():
    from w_t1musik import gitarre
    gitarre(1.0, .3, .15, .8, 14, "orange")
    [box(-.15 + a, -.1, -.72 + .24 * i, 1.35, .8, .22, f, .04, rz=r) for i, (a, f, r) in enumerate(((0, "blau", 3), (.05, "gruen", -6), (-.04, "blau", 5)))]; [box(-.15 + a, -.13, -.72 + .24 * i, 1.29, .8, .13, "weiss", .02, rz=r) for i, (a, r) in enumerate(((0, 3), (.05, -6), (-.04, 5)))]
    with T(-.4, -.2, .75):
        kugel(0, 0, 0, .8, "weiss", (.85, .35, 1.1)); [kugel(k * .29, -.27, .16, .15, "schwarz", (1.3, .5, .7), ry=k * -15) for k in (-1, 1)]; kugel(0, -.29, -.45, .13, "rot", (1.3, .5, .6)); [platte([(k * .08, .53), (k * .48, .66), (k * .53, .32), (k * .1, .3)], .08, "rot", 0, -.26, 0) for k in (-1, 1)]; platte([(-.07, .32), (.07, .32), (.1, -.16), (-.1, -.16)], .1, "rot", 0, -.29, 0)
@w("传统", 14, 14, 1)
def _():
    box(0, 0, .1, 2.2, 1.2, .2, "hgrau"); [zyl(x, -.42, .75, .09, 1.1, "rot") for x in (-.85, -.3, .3, .85)]; box(0, .1, .75, 1.7, .7, 1.1, "#c8302f")
    for h, b in ((1.3, 1.3), (1.95, .9)): tuch(lambda u, v, h=h, b=b: ((u - .5) * 2 * b * (1.12 - .55 * (1 - abs(2 * v - 1))), (v - .5) * 1.5 * b * .9, h + .38 * (1 - abs(2 * v - 1)) + .28 * abs(2 * u - 1) ** 4), "gold", 30, 21, .1)
    box(0, 0, 1.75, 1.1, .6, .35, "#c8302f"); box(0, 0, 2.4, 1.0, .14, .12, "gold")
@w("风俗", 14, 14, 1)
def _():
    box(0, .1, .3, 1.3, .7, .6, "braun"); zyl(0, 0, .75, .3, .3, "gold"); [(stab((k * .12, 0, .85), (k * .14, 0, 1.5), .025, "rot"), kugel(k * .14, 0, 1.52, .04, "leucht:orange"), dampf(k * .14, 0, 1.6, .5, r=.02, a=.05)) for k in (-1, 0, 1)]; [kugel(x, y, .7 + z, .15, "orange") for x, y, z in ((-.5, .0, .05), (-.42, .25, .05), (.48, .05, .05), (.42, .28, .05))]; mensch(-1.15, -.3, 0, rz=60, hemd=R, neig=18, li=(-.04, -.42, 1.0), re=(.04, -.42, 1.0), augen="zu", **MANN)
@w("灯笼", 14, 6)
def _(): laterne()
@w("鞭炮", 12, 6)
def _():
    with T(-.75, -.1, -.35, ry=12):
        stab((.0, .1, -1.35), (.0, .1, .3), .045, "holz"); zyl(0, 0, .2, .27, 1.1, R); zyl(0, 0, -.12, .28, .1, "gold"); zyl(0, 0, .5, .28, .1, "gold"); rot([(.36, 0), (.36, .03), (0, .62)], "gold", 0, 0, .75); feuer(0, 0, -.62, .55)
    for n, r, f, g in ((14, 1.0, "leucht:gelb", .06), (14, .62, "leucht:rot", .05)):
        for i in range(n): a = 2 * math.pi * (i + (.5 if r < 1 else 0)) / n; stab((.75 + r * .45 * math.cos(a), .2, .85 + r * .45 * math.sin(a)), (.75 + r * .88 * math.cos(a), .2, .85 + r * .88 * math.sin(a)), g * .5, f, g); kugel(.75 + r * 1.05 * math.cos(a), .2, .85 + r * 1.05 * math.sin(a), g * 1.25, f)
@w("龙", 10, 8)
def _():
    G_, B_, O = "gruen", "#ffd97a", "rot"
    q = [(a - 5, c) for a, c in rund([(6.75, -.55), (6.45, .15), (6.0, .3), (5.65, -.35), (5.2, -.7), (4.65, -.45), (4.5, .15), (4.3, .75)], 9)]; n = len(q)
    for i, (x, z) in enumerate(q):
        r = .1 + .26 * min(1, i / (n * .55)); kugel(x, .15, z, r, G_)
        dx, dz = (q[min(i + 1, n - 1)][0] - q[max(i - 1, 0)][0], q[min(i + 1, n - 1)][1] - q[max(i - 1, 0)][1]); l = math.hypot(dx, dz) or 1; nx, nz = dz / l, -dx / l
        kugel(x - nx * r * .35, .15 - r * .45, z - nz * r * .35, r * .72, B_)
        if i % 4 == 2 and i < n - 3: platte([(-.13, 0), (.13, 0), (.03, .3)], .09, O, x + nx * r * .85, .15, z + nz * r * .85, ry=math.degrees(math.atan2(nx, nz)))
    [platte([(-.1, 0), (.1, 0), (.02, .55)], .1, O, 1.75, .15, -.6, ry=a) for a in (100, 140, 180)]
    for x, z, k in ((1.1, .0, 1), (-.2, -.45, -1)): stab((x, -.2, z), (x + .1 * k, -.5, z - .42), .11, G_); [stab((x + .1 * k, -.5, z - .42), (x + .1 * k + a, -.68, z - .54), .045, "gold", .015) for a in (-.17, 0, .17)]
    with T(-.85, -.25, 1.0, rz=-28, s=1.15):
        [stab((.25 * math.cos(a), .25, .1 + .3 * math.sin(a)), (.95 * math.cos(a), .4, .1 + .85 * math.sin(a)), .17, O, .03) for a in [math.radians(d) for d in range(-50, 231, 28)]]
        kugel(0, 0, .1, .5, G_, (1.05, .9, .95)); kugel(0, -.5, -.1, .36, G_, (1.1, 1.1, .7)); kugel(0, -.42, -.36, .3, G_, (1.05, 1.1, .45)); haut(lambda u, v: (.3 * math.cos(math.pi * (1 + u)), -.5 + .42 * math.sin(math.pi * (1 + u)), -.3 + .07 * v), "#7a1f2b", 24, 4, .05)
        [(kugel(k * .16, -.86, .02, .09, G_), kugel(k * .16, -.94, .02, .04, "schwarz"), kugel(k * .24, -.4, .36, .17, "weiss"), kugel(k * .24, -.55, .37, .08, "schwarz"), rohr([(k * .1, -.45, .56), (k * .27, -.5, .6), (k * .42, -.35, .5)], .06, O, weich=True), rohr([(k * .2, 0, .5), (k * .32, .05, .85), (k * .55, .05, 1.0), (k * .5, .05, 1.25)], .075, "gold", weich=True, spitz=True), rohr([(k * .26, -.78, -.05), (k * .6, -.85, .08), (k * .85, -.8, -.2), (k * 1.0, -.8, -.05)], .035, "gold", weich=True), rot([(0, 0), (.05, .13), (0, .14)], "weiss", k * .2, -.82, -.38)) for k in (-1, 1)]
@w("团圆", 12, 26, 1)
def _():
    zyl(0, 0, .5, .95, .1, "rot"); zyl(0, 0, .25, .12, .5, "braun"); kochtopf(0, 0, .55, .45, "gold", False); [mensch(1.35 * math.cos(a), 1.2 * math.sin(a), 0, rz=math.degrees(a) - 90, s=.72, sitzt=True, hemd=f, **t) for a, f, t in ((1.57, R, OPA), (.5, "blau", MANN), (2.64, "orange", FRAU), (3.6, "gruen", {**MANN, "stil": "igel"}), (5.8, "lila", {**FRAU, "stil": "zopf"}))]
@w("打扮", 14, 8, 1)
def _():
    with T(.85, .3, 1.2, s=(.55, 1, 1)): zyl(0, 0, 0, 1, .1, "gold", "y"); zyl(0, -.05, 0, .9, .05, "#bfe6ff", "y")
    stab((.85, .3, 0), (.85, .3, .3), .06, "gold"); zyl(.85, .3, .04, .4, .08, "gold"); mensch(-.45, -.1, 0, rz=35, hemd=R, rock=R, re=(.38, -.2, 1.35), wangen=True, lippen="rot", stil="dutt"); [kugel(-.45 + .3 * math.cos(a), -.1 + .3 * math.sin(a), 1.24, .05, "gold") for a in [math.pi / 7 * i for i in range(14)]]
@w("出生", 12, 14)
def _():
    box(0, 0, .35, 1.9, 1.1, .12, "weiss"); [box(0, k * .53, .55, 1.9, .05, .45, "glas", .01) for k in (-1, 1)]; [box(k * .93, 0, .55, .05, 1.1, .45, "hblau") for k in (-1, 1)]; [stab((x, y, 0), (x, y, .3), .04, "stahl") for x in (-.8, .8) for y in (-.4, .4)]; kopf(-.55, -.05, .72, .32, rx=-60, stil="flaum", augen="zu", wangen=True); box(.25, 0, .55, 1.15, .8, .28, R, .13); herz(.25, -.6, .55, .16)
@w("订婚", 14, 8)
def _(): mensch(-.75, 0, -.25, rz=65, hemd="blau", re=(.25, -.55, 1.15), bein=((.1, -.2), (-.1, .25)), **MANN); mensch(.75, 0, 0, rz=-55, hemd=R, rock=R, li=(-.12, -.32, 1.25), re=(.12, -.32, 1.25), mund="froh", **FRAU); ring(-.2, -.25, 1.25, .16, .04, "gold", "y"); kugel(-.2, -.25, 1.46, .09, "#cdf3ff")
@w("婚礼", 14, 10, 1)
def _():
    [zyl(k * 1.2, .4, 1.25, .07, 2.5, "weiss") for k in (-1, 1)]; ring(0, .4, 2.5, 1.2, .1, "gruen", "y", 0, 180); [bluete(1.2 * math.cos(a), .25, 2.5 + 1.2 * math.sin(a), .75, f, rx=85) for a, f in zip([math.pi / 7 * i for i in range(8)], ("rosa", "weiss", "rot", "rosa") * 2)]; paar()
@w("新娘", 12, 8)
def _(): mensch(0, 0, 0, hemd="weiss", rock="weiss", li=(-.12, -.38, .85), re=(.12, -.38, .85), lippen="rot", **FRAU); schleier(0, 1.63); strauss(0, -.5, 1.0, .4)
@w("新郎", 12, 8)
def _(): mensch(0, 0, 0, hemd="#3b3f58", hose="#3b3f58", **MANN); platte([(-.13, .2), (.13, .2), (0, -.35)], .06, "weiss", 0, -.29, 1.05); [platte([(0, 0), (k * .17, .09), (k * .17, -.09)], .07, R, 0, -.34, 1.2) for k in (-1, 1)]; bluete(.2, -.32, 1.02, .3, R, "gelb", rx=85)
@w("去世", 14, 8, 1)
def _():
    box(0, .1, .06, 1.6, .7, .12, "grau"); box(0, .15, .8, 1.1, .24, 1.4, "hgrau", .1); zyl(0, .15, 1.45, .55, .24, "hgrau", "y"); box(0, .02, .95, .09, .05, .7, "dgrau"); box(0, .02, 1.1, .4, .05, .09, "dgrau"); [blume(x, -.35, 0, .4, "weiss", .7) for x in (-.6, .6)]; stab((0, -.4, .12), (.0, -.4, .3), .1, "creme"); feuer(0, -.4, .38, .25)
@w("葬礼", 14, 12, 1)
def _():
    box(0, 0, .35, 2.2, .8, .5, "dbraun", .06); box(0, 0, .65, 2.3, .9, .14, "braun"); [mensch(x, .9, 0, hemd="#3b3f58", hose="#3b3f58", mund="traurig", augen="zu", rock="#3b3f58" if t is FRAU else None, **t) for x, t in ((-.9, FRAU), (0, MANN), (.9, OPA))]
@w("移民", 10, 8, 1)
def _():
    from w_y2karten import welt
    welt(mitte=-30)
    with T(.62, -.35, -1.05, s=.62): mensch(0, 0, 0, rz=-35, hemd=R, **MANN); box(.62, -.1, .38, .5, .24, .6, "braun", .06); ring(.62, -.1, .72, .1, .03, "schwarz", "y", 0, 180)
    rohr([(.38, -.3, .38), (.12, -.4, .72), (-.25, -.4, .72), (-.5, -.3, .45)], .05, R, weich=True); pfeil((-.46, -.3, .5), (-.64, -.24, .24), R, .05, .15)
