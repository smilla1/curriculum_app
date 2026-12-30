from essen2 import *
STEAK = weichform([(-1.0, .1), (-.75, .62), (-.1, .72), (.45, .55), (.95, .45), (1.05, .0), (.75, -.4), (.2, -.45), (-.3, -.68), (-.85, -.5)])
def steak(f=ROH, fett=FETT, knochen=True, d=.34):
    scheibe(STEAK, d, fett, r=.12); scheibe([(a * .86 + .0, b * .82) for a, b in STEAK], d + .05, f, r=.1); knochen and (zyl(-.55, .12, d / 2 + .02, .17, .08, "weiss"), zyl(-.55, .12, d / 2 + .05, .07, .06, "#d9a08a"))
@w("牛肉", 14, 34)
def _(): steak(); [rohr([(x, -.35 + .1 * i, .21), (x + .3, -.2 + .12 * i, .21), (x + .55, -.25 + .14 * i, .21)], .025, FETT, weich=True) for i, x in enumerate((-.1, .05, -.15, .1))]; tierkopf("rind", 1.05, .75, .45, .55)
@w("羊肉", 14, 26)
def _(): 
    for i in range(3):
        with T(-.55 + .55 * i, -.25 * i, 0, rz=0): kugel(0, 0, .1, .4, ROH, (1, .55, 1)); kugel(0, -.05, .1, .34, "#f58a8a", (1, .6, 1)); rohr([(0, .02, .35), (.08, .05, .8), (.28, .05, 1.2)], .07, "creme", weich=True); kugel(.3, .05, 1.24, .1, "creme")
    tierkopf("schaf", 1.3, .4, .55, .5)
@w("肉", 14, 34)
def _(): steak()
@w("猪肉", 14, 30)
def _():
    [box(0, 0, .12 + .16 * i, 1.7, 1.1, .17, f, .05) for i, f in enumerate(("#f0647a", FETT, "#f0647a", FETT, "#ffb39c"))]; tierkopf("schwein", 1.15, .7, .65, .55)
@w("牛排", 14, 40)
def _(): 
    platter(0, 0, -.12, 1.5)
    with T(0, 0, .16, s=.85): steak("#8a4519", "#c98a4e", False, .3); [stab((-.65 + .32 * i, -.3, .19), (-.35 + .32 * i, .38, .19), .035, "#4a2410") for i in range(4)]
    box(.0, -.05, .42, .3, .3, .12, "gelb", .03, rz=20)
@w("香肠", 14, 24)
def _():
    y = -.2; rohr([(-1.0, y, .32), (-.5, y, .02), (.5, y, .02), (1.0, y, .32)], .3, "#c9472f", weich=True); [rohr([(x - .1, y - .27, .12), (x, y - .22, .24), (x + .1, y - .12, .31)], .028, "#7a2415", weich=True) for x in (-.45, 0, .45)]
    [(kugel(k * 1.0, y, .32, .3, "#c9472f"), kugel(k * 1.25, y, .49, .08, "#7a2415")) for k in (-1, 1)]
@w("火腿", 16, 16)
def _():
    S, M_, A = "#f3e3da", "#d42f36", "#cf4a48"  # Speck, Anschnitt, Außenseite
    P = lambda t, a, k=1.0: (-.9 + 1.75 * t, k * .74 * (1 - t ** 2.3) ** .5 * math.cos(a) * (1 - .12 * t), k * .82 * (1 - t ** 2.3) ** .5 * math.sin(a))
    with T(-.15, .25, .1, rz=58, ry=-14):
        haut(lambda u, v: P(.97 * v, u * 6.283), A, 48, 24, .05)
        for a, t0, t1 in ((2.35, .1, .72), (3.0, .22, .86), (3.65, .08, .7), (4.3, .25, .8), (1.7, .2, .8)): rohr([P(t0 + (t1 - t0) * i / 8, a + .1 * math.sin(i * .9 + a), 1.02) for i in range(9)], .035, S, weich=True)
        with T(-.9, 0, 0, s=(1, .9, 1)): zyl(0, 0, 0, .83, .14, S, "x", b=.06); zyl(-.05, 0, 0, .68, .14, M_, "x", b=.04); [rohr([(-.125, a, b), (-.125, a + c * .5, b + .1), (-.125, a + c, b + d)], .025, S, weich=True) for a, b, c, d in ((-.45, .1, .3, .25), (.1, -.45, .35, .15), (-.4, -.3, .3, -.1), (.2, .3, .25, -.12))]; zyl(-.09, .05, .02, .17, .12, "creme", "x"); zyl(-.12, .05, .02, .09, .1, "#c98a78", "x")
        stab((.6, 0, 0), (1.35, 0, 0), .11, "creme"); [kugel(1.42, 0, k * .11, .15, "creme") for k in (-1, 1)]
    with T(.75, -1.0, -.72, rx=0, rz=15): zyl(0, 0, 0, .58, .09, S, b=.04); zyl(0, 0, .02, .47, .09, M_, b=.03); [rohr([(a, b, .068), (a + c * .5, b + .06, .068), (a + c, b + d, .068)], .018, S, weich=True) for a, b, c, d in ((-.3, .1, .25, .12), (.02, -.25, .28, .1))]
@w("培根", 14, 30)
def _():
    for j in range(3):
        for i, f in enumerate((ROH, FETT, "#c8323c", FETT, ROH)): haut(lambda u, v, i=i, j=j: (-1.1 + 2.2 * v, .65 * (j - 1) + (u + i) * .1 - .25, .1 * math.sin(v * 17 + j)), f, 4, 60, .06)
@w("肉末", 14, 26)
def _(): 
    platter(0, 0, 0, 1.15); q = random.Random(3)
    [(lambda a, k, h: rohr([(k * math.cos(a) + d * .16 * math.cos(b), k * math.sin(a) + d * .16 * math.sin(b), h + .03 * math.sin(d * 3)) for d in range(-1, 2)], .065, q.choice((ROH, "#f0646c", "#c8323c")), weich=True))(i * 2.4, .72 * math.sqrt(i / 75), .1 + .55 * (1 - i / 75)) for i, b in ((i, q.uniform(0, 6)) for i in range(75))]
@w("排骨", 16, 34)
def _():
    M, KN, n = "#8f3414", "#e0cda8", 7
    def rippe(L, r, x, y, z, rz):
        with T(x, y, z, rz=rz): rohr([(0, -L, .05), (.03, 0, .16), (0, L, .05)], .075, KN, weich=True); haut(lambda u, v: (lambda a, t: (r * math.sin(math.pi * (.06 + .88 * t)) ** .35 * math.cos(a) + .03 * math.sin(math.pi * t), (t - .5) * 1.62 * L, .1 + .08 * math.sin(math.pi * t) + .95 * r * math.sin(math.pi * (.06 + .88 * t)) ** .35 * math.sin(a)))(u * 6.28318, v), M, 30, 24, .01)
    box(0, 0, -.12, 3.0, 2.35, .16, "holz", .07)
    def platte_(u, v):
        a, x = u * 6.28318, 2 * v - 1; e = max(0, 1 - abs(x) ** 7) ** .35; c, s = math.cos(a), math.sin(a); w = abs(math.sin(math.pi * n * v))
        return (1.32 * x, .42 + .56 * e * math.copysign(abs(c) ** .55, c), .2 + e * (.17 * math.copysign(abs(s) ** .6, s) + (.13 * w * s if s > 0 else 0)) + .1 * (1 - x * x))
    haut(platte_, M, 60, 160, .01)
    for i in range(n):
        v = (i + .5) / n; x = 1.32 * (2 * v - 1); h = .22 + .1 * (1 - (2 * v - 1) ** 2); stab((x, .0, h), (x, -.34, h - .02), .085, KN); zyl(x, -.42, h - .02, .045, .03, "#a8683c", "y")
    rippe(.55, .17, -.5, -.72, .03, 78); rippe(.55, .17, .75, -.74, .03, 100)
def keule(f=BRATEN, s=1):
    with T(s=s): rot(rund([(0, -.62), (.4, -.5), (.56, -.1), (.42, .3), (.2, .62), (.14, .72), (0, .74)]), f, 0, 0, 0); stab((0, 0, .6), (0, 0, 1.25), .085, "creme"); [kugel(k * .09, 0, 1.32, .12, "creme") for k in (-1, 1)]
@w("鸡肉", 14, 22)
def _():
    platter(0, 0, 0, 1.5); kugel(0, 0, .55, .7, BRATEN, (1.15, .85, .72))
    for k in (-1, 1):
        with T(.6, k * .42, .55, ry=62, rz=k * 20, s=.62): keule("#c9772f")
    kugel(-.25, -.62, .55, .24, "#c9772f", (1.5, .5, .8)); [blattwerk(x, y, .4, .85) for x, y in ((-1.02, -.3), (-.72, -.8), (.42, -1.05))]
@w("鸡腿", 14, 14)
def _():
    with T(ry=38): keule()
@w("鸡翅", 12, 20)
def _():
    B = "#b8692a"
    rot(rund([(0, -.62), (.3, -.56), (.42, -.25), (.36, .15), (.24, .55), (.2, .75), (0, .85)], 7), B, -.72, 0, -.05, ry=38)
    stab((-.28, 0, .48), (.62, .0, -.12), .27, B, .24); kugel(.08, -.05, .2, .33, B, (1.35, .8, .85), ry=34); kugel(-.24, 0, .5, .28, B); kugel(.66, 0, -.14, .26, B)
    rohr([(.66, 0, -.14), (1.0, 0, .12), (1.2, 0, .5), (1.22, 0, .85)], .23, B, weich=True, spitz=True); rohr([(.95, -.02, .05), (1.25, -.05, .12), (1.42, -.05, .3)], .11, B, weich=True, spitz=True)
    stab((-1.02, 0, -.45), (-1.22, 0, -.72), .1, "#e2cfae"); [kugel(-1.22 + .07 * k, 0, -.76 - .06 * k, .12, "#e2cfae") for k in (-1, 1)]
    q = random.Random(4); [kugel(a, -d, c, q.uniform(.03, .055), "#7a3a12", (1, .5, 1)) for a, d, c in ((-.85, .4, -.1), (-.6, .38, -.25), (-.7, .36, .15), (-.45, .33, .15), (.0, .3, .3), (.25, .29, .08), (.1, .3, .1), (.5, .24, .0), (1.02, .19, .2), (-.95, .36, -.3))]
@w("鸡胸肉", 14, 34)
def _(): 
    p = weichform([(-1.05, .1), (-.6, .6), (.1, .62), (.7, .3), (1.1, -.25), (.6, -.42), (-.1, -.5), (-.8, -.4)]); scheibe(p, .42, "#ffc2b8", r=.19); [rohr([(-.7 + .35 * i, -.25, .235), (-.5 + .35 * i, .05, .24), (-.45 + .33 * i, .28 - .08 * i, .235)], .02, "#f09a90", weich=True) for i in range(4)]; tierkopf("huhn", 1.15, .75, .4, .52)
@w("鸭肉", 12, 24)
def _():
    with blass():
        with T(-.75, 1.0, .72, s=.72):
            kugel(0, 0, 0, .8, "weiss", (1.3, .8, .75), ry=-8); rot([(0, 0), (.34, .1), (.1, .7), (0, .75)], "weiss", .75, 0, .1, ry=55); rohr([(-.75, 0, .1), (-.98, 0, .5), (-.85, 0, 1.0)], .24, "weiss", weich=True); kugel(-.88, 0, 1.15, .34, "weiss"); kugel(-1.25, 0, 1.06, .22, "orange", (1.3, .8, .38), ry=-8); kugel(-1.0, -.28, 1.24, .055, "schwarz"); kugel(.15, -.58, .05, .5, "stahl", (1.25, .3, .7), ry=-12); [stab((x, -.1, -.5), (x, -.1, -.95), .06, "orange") for x in (-.15, .2)]
    platter(0, 0, -.35, 1.6, PORZ)
    P = weichform([(-.6, -.24), (0, -.3), (.6, -.24), (.7, .02), (.42, .32), (0, .42), (-.42, .32), (-.7, .02)], 8)
    def scheibe_(x, y, z, rz, rx, d=.17):
        with T(x, y, z, rz=rz, rx=rx): platte(P, d, "#7d3a14", r=.03); platte([(a * .95, b_ * .95 - .035) for a, b_ in P], d + .02, "#e6c59c", r=.02); platte([(a * .92, b_ * .8 - .07) for a, b_ in P], d + .04, "#b8463f", r=.03); platte([(a * .66, b_ * .52 - .06) for a, b_ in P], d + .055, "#d9736a", r=.03)
    [scheibe_(-.85 + .36 * i, -.22 + .05 * i, .02, -38, 24) for i in range(4)]
    with T(.78, .08, .06, rz=-38): platte(P, .85, "#7d3a14", 0, .1, 0, r=.16); platte([(a * .92, b_ * .8 - .07) for a, b_ in P], .1, "#b8463f", 0, -.32, 0, r=.03); platte([(a * .66, b_ * .52 - .06) for a, b_ in P], .1, "#d9736a", 0, -.335, 0, r=.03)
@w("烤鸭", 14, 10)
def _():
    rohr([(0, 0, 2.05), (.18, 0, 2.2), (0, 0, 2.38), (-.18, 0, 2.2)], .045, "metall", weich=True); rohr([(0, 0, 2.05), (0, 0, 1.4), (-.02, 0, .8)], .17, "#a8461c", weich=True); kugel(-.03, -.05, 1.5, .25, "#a8461c"); kugel(-.03, -.38, 1.47, .16, "orange", (.8, 1.5, .45)); rot(rund([(0, -.75), (.35, -.68), (.62, -.2), (.5, .4), (.2, .85), (0, .95)]), "#a8461c"); [kugel(k * .58, -.05, .15, .26, "#c25a22", (.5, .8, 1.6), ry=k * -14) for k in (-1, 1)]; [stab((k * .3, 0, -.6), (k * .38, 0, -1.0), .1, "#c25a22") for k in (-1, 1)]; kugel(-.18, -.52, .1, .14, "#e8894a", (1, .4, 2.2))
@w("鹅", 10, 10)
def _():
    kugel(.25, 0, 0, .8, "weiss", (1.15, .75, .75)); platte(weichform([(.9, .1), (1.45, .55), (1.1, -.15)]), .3, "weiss"); rohr([(-.45, 0, .15), (-.72, 0, .7), (-.6, 0, 1.3), (-.7, 0, 1.45)], .2, "weiss", weich=True); kugel(-.72, 0, 1.5, .28, "weiss"); rot([(.16, 0), (.12, .2), (.04, .4), (0, .42)], "orange", -.92, 0, 1.46, ry=-95); kugel(-.8, -.23, 1.6, .05, "schwarz"); kugel(.35, -.52, .1, .5, "hgrau", (1.1, .3, .65)); [(stab((x, y, -.5), (x, y, -.95), .06, "orange"), platte([(-.32, -.15), (-.32, .15), (.08, 0)], .07, "orange", x, y, -1.0, rx=0)) for x, y in ((.1, -.2), (.4, .2))]
@w("鱼", 16, 8)
def _(): fisch(f="blau", bauch="#bfe0ff", flosse="dblau")
@w("三文鱼", 16, 14)
def _(): 
    fisch(0, .3, .5, 1, "#8fa3b8", "#dfe6ee", "#75879c", punkte=[(-.2, .25), (.1, .28), (.35, .2), (-.05, .15)])
    with T(.1, -.6, -.45): platte(weichform([(-.75, -.2), (-.6, .25), (0, .36), (.7, .22), (.8, -.2)]), .42, "#ff7f50", r=.1); [rohr([(-.45 + .3 * i, -.225, -.17), (-.38 + .3 * i, -.225, .05), (-.5 + .3 * i, -.225, .25)], .022, "#ffd0b8", weich=True) for i in range(4)]
@w("金枪鱼", 16, 10)
def _(): 
    fisch(0, .3, .6, 1, "#2a4f8f", "#dfe6ee", "#2a4f8f", form=1.12); rk = lambda x: .6 + .46 * 1.12 * math.sin(math.pi * ((x + 1.05) / 2) ** .75) ** .85; [platte([(-.02, -.05), (.1, -.05), (.12, .13)], .06, "gelb", x, .3, rk(x + .04), ry=22, r=.015) for x in (.47, .58, .69, .8)]
    zyl(0, -.7, -.5, .6, .38, "#e05050"); zyl(0, -.7, -.5, .605, .24, "weiss"); zyl(0, -.7, -.3, .53, .04, "#e8a890"); text("TUNA", .27, "dblau", 0, -1.31, -.5, d=.02)
@w("鳕鱼", 16, 8)
def _(): fisch(f="#a8a07c", bauch="#f1ecd8", flosse="#8d8564", form=1.05, punkte=[(-.3, .28), (-.1, .2), (.15, .3), (.3, .18), (.5, .2), (0, .33)]); rohr([(-.9, -.05, -.2), (-.92, -.05, -.38)], .025, "#8d8564")
@w("鳟鱼", 16, 8)
def _(): fisch(f="#7fae6a", bauch="#ffc7b8", flosse="#5f8f50", form=.9, punkte=[(-.45, .18), (-.25, .28), (-.05, .2), (.12, .3), (.3, .17), (.5, .2), (.0, .1), (.65, .1)])
@w("鱼片", 14, 34)
def _(): platter(0, 0, 0, 1.4, "#2f62b8", "weiss"); [(scheibe(weichform([(-.85, 0), (-.5, .27), (.3, .26), (.85, .05), (.3, -.22), (-.5, -.26)]), .24, "#fff3ea", 0, y, .2, rz=12, r=.1), [stab((-.5 + .27 * i, y - .1 + .04 * i, .325), (-.42 + .27 * i, y + .17 + .02 * i, .325), .018, "#f0b8a8") for i in range(4)]) for y in (.32, -.28)]; zitrone(.95, -.62, .2, .28, ax="z")
@w("鱼刺", 14, 8)
def _():
    stab((-.7, 0, 0), (.95, 0, 0), .06, R, .04); [(rohr([(-.45 + .22 * i, 0, 0), (-.35 + .22 * i, 0, k * (.3 - .025 * i)), (-.2 + .22 * i, 0, k * (.5 - .05 * i))], .045, R, weich=True)) for i in range(6) for k in (-1, 1)]
    with blass(): platte(weichform([(-1.35, 0), (-1.05, .4), (-.65, .42), (-.6, 0), (-.65, -.42), (-1.05, -.4)]), .3, "weiss", r=.1); kugel(-1.0, -.17, .13, .09, "schwarz"); platte(weichform([(.9, 0), (1.35, .45), (1.25, 0), (1.35, -.45)]), .12, "weiss")
def garnele(x=0, y=0, z=0, s=1, rz=0):
    with T(x, y, z, rz=rz, s=s):
        for i in range(8): a = math.radians(200 - 32 * i); kugel(.62 * math.cos(a), 0, .62 * math.sin(a), .33 - .022 * i, "#ff7a4a" if i % 2 else "#ff9a70", (1, .85, 1))
        a = math.radians(-55); [platte(weichform([(0, 0), (.1, .2), (.5, .28), (.55, .05)]), .08, "#f0502a", .40, k * .08, -.45, ry=30 + 25 * k) for k in (-1, 1)]; [rohr([(-.75, k * .1, -.1), (-1.15, k * .15, .25), (-1.1, k * .2, .85)], .025, "#f0502a", weich=True) for k in (-1, 1)]; [stab((.36 * math.cos(b), -.1, .36 * math.sin(b)), (.14 * math.cos(b), -.12, .14 * math.sin(b) - .06), .035, "#f0502a") for b in [math.radians(170 - 32 * i) for i in range(5)]]; kugel(-.78, -.22, -.12, .07, "schwarz")
@w("虾", 14, 8)
def _(): garnele()
def krabbe(x=0, y=0, z=0, s=1, f=R):
    with T(x, y, z, s=s):
        kugel(0, 0, 0, .75, f, (1.15, .8, .7)); [(stab((k * .22, -.35, .4), (k * .25, -.42, .75), .05, f), kugel(k * .25, -.45, .82, .13, "weiss"), kugel(k * .25, -.56, .84, .06, "schwarz")) for k in (-1, 1)]; rohr([(-.2, -.58, .1), (0, -.62, .02), (.2, -.58, .1)], .03, "#7a1218", weich=True)
        for k in (-1, 1): [rohr([(k * .35, .1 * i, -.12 - .08 * i), (k * .75, .1 * i, -.08 - .1 * i), (k * 1.15, .1 * i, .02 - .15 * i), (k * 1.35, .1 * i, -.4 - .12 * i)], .07, f, weich=True) for i in range(3)]; rohr([(k * .5, -.15, .05), (k * 1.05, -.35, .3), (k * 1.05, -.4, .6)], .1, f, weich=True); kugel(k * 1.08, -.4, .85, .27, f, (.9, .6, 1.1)); [platte([(-.1, 0), (.1, 0), (j * .13, .4)], .16, f, k * 1.08 + j * .13, -.4, .98, ry=j * -8) for j in (-1, 1)]
@w("螃蟹", 12, 14)
def _(): krabbe()
@w("龙虾", 14, 50)
def _():
    f = "#d8262e"; kugel(0, .35, 0, .36, f, (.95, 1.5, .8)); [kugel(0, -.2 - .2 * i, 0, .33 - .028 * i, "#f0454a" if i % 2 else f, (1.1, .5, .8)) for i in range(5)]; [kugel(.17 * k, -1.25 + .06 * abs(k), 0, .19, f, (.55, 1.1, .3), rz=k * 24) for k in (-1, 0, 1)]
    for k in (-1, 1): rohr([(k * .25, .6, 0), (k * .65, .75, 0), (k * .65, 1.1, 0)], .08, f, weich=True); kugel(k * .68, 1.4, 0, .27, f, (.85, 1.3, .6)); [stab((k * .68 + j * .12, 1.6, 0), (k * .68 + j * .07, 1.95, 0), .1, f, .03) for j in (-1, 1)]; [stab((k * .28, .4 - .2 * i, -.05), (k * .72, .3 - .28 * i, -.2), .04, f) for i in range(3)]; rohr([(k * .1, .85, .05), (k * .2, 1.4, .2), (k * .28, 1.9, .1)], .022, f, weich=True); kugel(k * .13, .85, .17, .06, "schwarz")
@w("贝壳", 10, 12)
def _(): muschel()
def muschel(): haut(lambda u, v: (lambda a: (1.1 * v * math.sin(a) * (1 + .03 * math.cos(u * 18 * math.pi)), -.38 * math.sin(math.pi * min(1, v * .62 + .05)) - .05 * math.cos(u * 18 * math.pi) * v, -.7 + 1.45 * v * math.cos(a)))(math.radians(-72 + 144 * u)), "#ff9f8a", 110, 24, .06); platte([(-.42, -.2), (.42, -.2), (.25, .08), (-.25, .08)], .22, "#f07f6c", 0, -.05, -.68, r=.06)
@w("牡蛎", 14, 40)
def _():
    p = weichform([(-1.0, -.1), (-.8, .5), (-.2, .7), (.5, .72), (1.0, .3), (.95, -.25), (.4, -.6), (-.4, -.55)]); scheibe(p, .26, "#6f6a62", r=.1); scheibe([(a * .84, b * .82) for a, b in p], .3, "#f1edf4", r=.05); scheibe([(a * .62, b * .58) for a, b in p], .4, "#b9a98f", r=.14); scheibe([(a * .4 + .1, b * .36) for a, b in p], .47, "#e3d3b5", r=.1); kugel(-.45, -.12, .26, .15, "weiss")
@w("鱿鱼", 12, 8)
def _():
    from modell import guss, kurve
    f, dk, h_ = "#ef8b78", "#c4513f", "#ffd9cc"; q = random.Random(4)
    P = kurve([(0, 1.62), (.1, 1.5), (.27, 1.05), (.385, .5), (.4, .05), (.35, -.16), (.28, -.2)], 6)
    with T(ry=16):
        rot(P + [(0, -.18)], f)
        for k in (-1, 1):  # breite, weich gewellte Flossen an der Mantelspitze
            haut(lambda u, v: (lambda z, b: (k * (.05 + b * v), .06 + .07 * math.sin(u * 9) * v, z - .12 * v))(1.55 - .95 * u, .72 * math.sin(math.pi * u ** .8) ** .8 + .1), dk, 30, 12, .06)
        for i in range(46):  # Pigmentflecken
            a = q.uniform(-1.5, 1.5); z = q.uniform(-.05, 1.3); r = next(p[0] + (n[0] - p[0]) * (p[1] - z) / (p[1] - n[1]) for p, n in zip(P, P[1:]) if n[1] <= z); kugel(r * math.sin(a), -r * math.cos(a), z, q.uniform(.02, .04), dk, (1, 1, 1.2))
        kugel(0, 0, -.38, 1, f, (.29, .26, .27)); [(kugel(k * .25, -.13, -.37, .135, "weiss"), kugel(k * .29, -.235, -.37, .07, "schwarz", (1.2, .6, .8))) for k in (-1, 1)]
        for i in range(8):  # acht spitz zulaufende Arme
            a = 2 * math.pi * (i + .5) / 8; c, s_ = math.cos(a), math.sin(a); l = 1.0 + .12 * (i % 3)
            pt = [(.13 * c, .11 * s_, -.5), (.24 * c, .2 * s_, -.82), (.36 * c, .28 * s_, -.62 - l * .6), (.3 * c + .12 * (1 if c > 0 else -1), .3 * s_, -.62 - l)]; rohr(pt, .1, f, weich=True, spitz=True)
        for k in (-1, 1):  # zwei lange Fangarme mit Keule
            rohr([(k * .16, -.1, -.5), (k * .55, -.16, -.95), (k * .78, -.16, -1.5), (k * .62, -.16, -1.95)], .042, f, weich=True)
            with T(k * .56, -.16, -2.12, ry=k * 18): kugel(0, 0, 0, 1, f, (.1, .07, .24)); [kugel(j * .04, -.065, -.13 + .065 * n, .026, h_) for n in range(5) for j in (-1, 1)]
@w("海鲜", 14, 30)
def _():
    platter(0, 0, 0, 1.6, "#cfe8ff"); krabbe(-.45, .35, .62, .62); garnele(.95, .2, .6, .55); garnele(.85, -.7, .55, .5)
    with T(-.55, -.85, .55, s=.42, rx=-30): muschel()
