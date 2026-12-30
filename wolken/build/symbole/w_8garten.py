from teile import *
@w("花", 14, 10)
def _(): stab((0, 0, -1.3), (0, 0, .5), .05, "dgruen"); blattgr(0, 0, -.8, .75, 0); blattgr(0, 0, -.6, .75, 180); bluete(0, -.05, .55, 2, "rosa", "gelb", 7, rx=78)
@w("草", 20, 14)
def _(): [gras(x, y, 0, s, 11, seed=i) for i, (x, y, s) in enumerate(((-.5, 0, 1), (0, -.15, 1.25), (.5, .05, 1.05), (-.22, .25, 1.1), (.3, .3, 1.15)))]; kugel(0, .05, 0, .95, "dgruen", (1, .55, .08))
@w("院子", 30, 26)
def _():
    box(0, -.1, -.07, 3, 2.9, .14, "gruen")
    with blass(): haus(-.35, .75, 0, .85, schorn=None)
    zaun(0, -1.5, 0, 3, 11, .42); zaun(1.45, -.1, 0, 2.8, 10, .42, rz=90); zaun(-1.45, -.1, 0, 2.8, 10, .42, rz=90); baum(.95, .55, 0, 1.05); [blume(x, y, 0, .28, f, .7) for x, y, f in ((-1.0, -.6, "rot"), (-.7, -.95, "gelb"), (-1.1, -1.05, "rosa"))]; box(.75, -.75, .28, .75, .45, .06, "holz"); [box(.75 + k, -.75, .14, .06, .4, .28, "braun") for k in (-.3, .3)]; box(-.3, -.6, .01, .35, 1.4, .03, "creme")
@w("草地", 24, 22)
def _():
    import random; R = random.Random(8); kugel(0, 0, -.1, 1, "gruen", (1.6, 1.0, .22)); [gras(R.uniform(-1.2, 1.2), R.uniform(-.6, .6), .05, .4, 6, seed=i) for i in range(16)]; [blume(x, y, .05, .4, f, .75) for x, y, f in ((-.9, -.3, "rot"), (-.3, -.55, "weiss"), (.35, -.4, "gelb"), (.95, -.15, "lila"), (.1, .15, "rosa"), (-.55, .25, "gelb"))]
    for k in (-1, 1): kugel(.55 + k * .1, -.45, 1.0, .13, "orange", (.9, .3, 1.1), ry=k * 28)
    stab((.55, -.5, .9), (.55, -.5, 1.08), .025, "schwarz")
@w("篱笆", 24, 12)
def _(): zaun(0, 0, 0, 2.6, 7, 1.2, "holz"); [gras(x, -.12, 0, .4, 7, seed=i) for i, x in enumerate((-1.1, -.4, .5, 1.15))]
@w("池塘", 24, 30)
def _():
    import random; R = random.Random(5); kugel(0, 0, -.05, 1, "gruen", (1.7, 1.25, .08)); kugel(0, 0, .02, 1, "wasser", (1.3, .88, .04))
    for i in range(20): a = math.pi / 10 * i; kugel(1.33 * math.cos(a), .92 * math.sin(a), .06, R.uniform(.13, .19), R.choice(["grau", "stahl", "hgrau"]), (1.1, .9, .7))
    for x, y, r in ((-.5, .2, .26), (.2, .4, .2), (.55, -.05, .24)): zyl(x, y, .07, r, .03, "dgruen")
    [bluete(-.5, .2, .14 + .05 * k, .7 - .2 * k, "rosa", "gelb", 7, rx=8, rz=20 * k) for k in (0, 1)]; kugel(-.15, -.4, .07, .16, "orange", (1.5, .7, .3)); platte([(0, 0), (.16, .1), (.16, -.1)], .03, "orange", .05, -.4, .08, rx=0); [stab((1.0 + .1 * k, .75, 0), (1.0 + .12 * k, .75, .75 + .1 * k), .025, "dgruen") for k in (0, 1, 2)]; [stab((1.0 + .12 * k, .75, .7 + .1 * k), (1.0 + .12 * k, .75, .9 + .1 * k), .05, "braun") for k in (0, 1, 2)]
@w("长椅", 28, 14)
def _():
    for i in range(3): box(0, -.28 + .2 * i, .55, 2.2, .16, .08, "holz"); box(0, .36 + .03 * i, .8 + .2 * i, 2.2, .07, .16, "holz")
    for k in (-.85, .85): box(k, -.25, .27, .1, .1, .52, "dgrau"); stab((k, .3, 0), (k, .47, 1.35), .055, "dgrau"); box(k, 0, .48, .1, .65, .07, "dgrau"); rohr([(k, -.32, .5), (k, -.34, .85), (k, .32, .87)], .04, "dgrau", weich=False)
@w("温室", 30, 16)
def _():
    box(0, 0, .03, 2.2, 1.6, .06, "erde")
    for y in (-.8, 0, .8): rohr([(-1.05, y, 0), (-1.05, y, 1), (0, y, 1.65), (1.05, y, 1), (1.05, y, 0)], .05, "weiss")
    for x, z in ((-1.05, 1), (1.05, 1), (0, 1.65), (1.05, .5), (-1.05, .5)): stab((x, -.8, z), (x, .8, z), .04, "weiss")
    box(1.05, 0, .5, .02, 1.6, 1, "klar", .004); box(.525, 0, 1.33, 1.24, 1.6, .02, "klar", .004, ry=31.8); platte([(-1.05, 0), (1.05, 0), (1.05, 1), (0, 1.65), (-1.05, 1)], .02, "klar", 0, -.8, 0, r=.004); [stab((k, -.8, 0), (k, -.8, 1.0), .035, "weiss") for k in (-.35, .35)]; stab((-1.05, -.8, 1), (1.05, -.8, 1), .035, "weiss")
    for i, x in enumerate((-.7, 0, .7)): pflanze(x, -.3, .06, .42); [kugel(x + .1 * k, -.55, .62 + .06 * k, .07, "rot") for k in (-1, 0, 1)]; pflanze(x, .45, .06, .45)
def rose(f="rot"):
    kugel(0, 0, 0, .34, f, (1, 1, 1)); 
    for i in range(5): 
        with T(0, 0, 0, rz=72 * i): kugel(.2, 0, -.05, .3, f if i % 2 else "#d81f2c", (.55, .95, 1.05), ry=14)
    for i in range(5):
        with T(0, 0, 0, rz=72 * i + 36): kugel(.33, 0, -.14, .28, "#ff4a52" if i % 2 else f, (.45, 1, .9), ry=32)
    rohr([((.03 + .0055 * i) * math.cos(i * .4), (.03 + .0055 * i) * math.sin(i * .4), .36 - .0022 * i) for i in range(42)], .03, "#a3101c")
@w("玫瑰", 20, 38)
def _():
    with T(0, -.2, .9, rx=14, s=1.25): rose(); [blattgr(0, 0, -.3, .5, 72 * i, 0, 10) for i in range(5)]
    rohr([(0, -.1, .5), (.03, .1, -.2), (0, .1, -1.4)], .06, "dgruen", weich=True); [platte([(0, 0), (k * .14, .06), (0, .12)], .06, "dgruen", k * .04, .08, z) for k, z in ((1, -.5), (-1, -.15), (-1, -1.0))]; blattgr(0, .1, -.75, .75, 0); blattgr(0, .1, -.45, .7, 180)
@w("郁金香", 18, 10)
def _():
    stab((0, 0, -1.3), (0, 0, .3), .06, "gruen")
    for i in range(6): 
        with T(0, 0, .3, rz=60 * i): kugel(.17, 0, .42, .5, "rot" if i % 2 else "#ff5a4a", (.38, .56, 1.0), ry=4)
    kugel(0, 0, .28, .28, "rot", (1, 1, .8)); [platte([(0, 0), (k * .3, .5), (k * .42, 1.15), (k * .12, .75), (0, .4)], .07, "dgruen", 0, -.03, -1.3, r=.03) for k in (-1, 1)]
@w("铁锹", 20, 10)
def _():
    with T(ry=24): platte([(-.36, .35), (.36, .35), (.38, -.1), (.2, -.45), (0, -.62), (-.2, -.45), (-.38, -.1)], .07, "metall", 0, 0, -.75); stab((0, 0, -.6), (0, 0, .95), .07, "holz"); zyl(0, 0, -.38, .1, .3, "metall"); ring(0, 0, 1.15, .2, .065, "rot", "y")
@w("耙子", 24, 14)
def _():
    with T(ry=18):
        stab((0, 0, -.75), (0, 0, 1.4), .06, "holz"); box(0, 0, -.8, 1.3, .12, .12, "rot"); [stab((-.58 + .194 * i, 0, -.82), (-.58 + .194 * i, -.12, -1.2), .035, "metall") for i in range(7)]
    import random; Z = random.Random(8)
    for i in range(34): blattgr(-.45 + Z.gauss(0, .42), -.35 + Z.gauss(0, .2), -1.3 + .035 * (i % 9), .36, Z.uniform(0, 360), Z.uniform(-20, 20), Z.uniform(-25, 10), ("orange", "#d8a400", "rot", "#b5562a", "orange")[i % 5], .62)
@w("剪刀", 14, 10)
def _():
    with T(ry=20):
        for k in (-1, 1):
            with T(0, -.04 * k, 0, ry=k * 17): platte([(-.1, -.1), (.1, -.1), (.12 if k > 0 else .03, .9), (0 if k > 0 else -.0, 1.35), (-.03 if k > 0 else -.12, .9)], .06, "metall", r=.015); stab((0, 0, 0), (0, 0, -.5), .085, "rot")
        for k in (-1, 1): 
            with T(k * .33, 0, -.85, s=(.8, 1, 1.15)): ring(0, 0, 0, .3, .1, "rot", "y")
        zyl(0, -.08, 0, .08, .08, "gold", "y")
@w("花盆", 24, 18)
def _(): 
    with blass(): pflanze()
    topf(0, 0, 0, 1.01, "rot", False)
@w("割草机", 30, 18)
def maeher():
    box(0, 0, .32, 1.35, .95, .3, "rot", .12); box(-.05, 0, .58, .6, .55, .3, "dgrau", .08); zyl(-.05, 0, .76, .2, .08, "gelb"); [rad(x, y, .22, .24 if x < 0 else .19, ax="y") for x in (-.55, .55) for y in (-.52, .52)]
    for y in (-.38, .38): stab((-.55, y, .4), (-1.45, y, 1.35), .045, "stahl")
    stab((-1.45, -.38, 1.35), (-1.45, .38, 1.35), .06, "schwarz"); box(-.98, 0, .5, .55, .7, .55, "gruen", .1); [gras(1.0 + .25 * (i % 2), -.5 + .25 * i, 0, .4, 7, seed=i) for i in range(5)]
def kanne(x=0, y=0, z=0, s=1, ry=0, f="blau", rz=0):
    with T(x, y, z, 0, ry, rz, s):
        rot([(0, 0), (.45, 0), (.48, .04), (.42, .8), (.4, .82), (.36, .78), (0, .72)], f); stab((-.4, 0, .2), (-.95, 0, .85), .08, f); rot([(0, 0), (.08, 0), (.24, .22), (0, .25)], "gelb", -.92, 0, .82, ry=-42); rohr([(.4, 0, .15), (.8, 0, .4), (.7, 0, .95), (.2, 0, 1.15), (-.25, 0, .8)], .06, f, weich=True)
@w("喷壶", 16, 14)
def _(): kanne()
@w("手推车", 25, 18)
def _():
    platte([(-.85, .55), (.7, .55), (.4, 0), (-.5, 0)], .95, "rot", 0, 0, .5, r=.05); box(-.07, 0, 1.06, 1.45, .8, .04, "erde", .01); kugel(-.1, 0, 1.0, .6, "erde", (1.05, .6, .45)); zyl(-.85, 0, .28, .28, .16, "schwarz", "y", b=.05); zyl(-.85, 0, .28, .13, .18, "gelb", "y")
    for y in (-.35, .35): stab((-.85, y * .5, .28), (1.4, y, .85), .045, "stahl"); stab((1.15, y, .79), (1.45, y, .86), .07, "schwarz"); stab((.45, y, .6), (.55, y, 0), .045, "stahl")
    pflaenzchen(-.15, 0, 1.22, .75)
def beet(b=1.1, t=.6, h=.3): kugel(0, 0, 0, 1, "erde", (b, t, h))
@w("种", 20, 16)
def _(): beet(); pflaenzchen(0, -.05, .25, 1.3, .95); from handmodell import hand3; [hand3(x=k * .55, y=-.2, z=.42, ry=-k * 68, s=.68, spiegel=k > 0, dick=.025, arm=.25) for k in (-1, 1)]; pfeil((0, -.2, 1.6), (0, -.2, 1.05), "gelb", .06, .17)
@w("浇水", 16, 14)
def _():
    beet(.8, .5, .2); pflaenzchen(0, 0, .15, 1.3, .95); kanne(1.3, 0, 1.2, .9, -28); [tropfen(-.06 + .1 * i, -.1 * (i % 2), 1.02 + .1 * ((i * 2) % 3), .24) for i in range(4)]
@w("种花", 20, 16)
def _():
    person(-.6, .15, 0, 25, "gruen", haar="orange", lang=True, li=(-.0, -.5, .72), re=(.38, -.5, .85)); 
    with T(.45, -.35, 0): beet(.75, .5, .28); blume(-.12, 0, .2, .55, "rosa", 1.1); blume(.4, .05, .15, .4, "gelb", .9)
    with T(.02, -.72, .5, ry=150, s=.5): platte([(-.2, 0), (.2, 0), (0, .6)], .05, "metall"); stab((0, 0, 0), (0, 0, -.5), .09, "rot")
@w("割草", 24, 16)
def _():
    box(.2, 0, -.05, 3.2, 1.6, .1, "gruen"); 
    with T(.45, 0, 0, s=.7): maeher()
    person(-.95, 0, 0, 90, "orange", li=(-.27, -.4, .95), re=(.27, -.4, .95), s=.95); [gras(1.45 + .12 * (i % 2), -.65 + .22 * i, 0, .5, 8, seed=i) for i in range(6)]; [blattgr(.6 + .15 * i, -.7, .15 + .15 * (i % 2), .16, 50 * i) for i in range(4)]
@w("挖", 20, 16)
def _():
    person(-.4, .1, 0, 25, "rot", li=(-.02, -.5, 1.0), re=(.28, -.47, .75)); stab((-.16, -.55, 1.12), (.5, -.65, .35), .05, "holz")
    with T(.58, -.62, .22, ry=150): platte([(-.2, -.2), (.2, -.2), (.2, .1), (0, .32), (-.2, .1)], .05, "metall")
    kugel(.72, -.62, 0, .5, "dbraun", (1.1, .7, .06)); kugel(1.35, -.15, 0, .5, "erde", (1, .8, .85)); [kugel(1.0 + .1 * i, -.5 + .1 * i, .5 + .1 * (i % 2), .06, "erde") for i in range(4)]
@w("施肥", 18, 14)
def _():
    beet(.95, .55, .22); pflaenzchen(-.05, 0, .17, 1.35)
    with T(.95, 0, 1.0, ry=-105, s=.8): box(0, 0, .45, .8, .4, 1.1, "gelb", .12); box(0, -.21, .5, .55, .03, .55, "gruen", .02); 
    import random; R = random.Random(2); [kugel(.12 + R.uniform(-.12, .3), R.uniform(-.3, 0), R.uniform(.35, 1.0), .055, "weiss" if i % 2 else "hblau") for i in range(16)]; [kugel(R.uniform(-.6, .6), R.uniform(-.45, -.25), .14, .055, "weiss" if i % 2 else "hblau") for i in range(10)]
@w("种子", 22, 20)
def _():
    box(-.4, .2, .8, 1.1, .16, 1.55, "gruen", .03); box(-.4, .11, .8, .9, .03, 1.15, "weiss", .02); bluete(-.4, .05, .95, 1.25, "gelb", "braun", 9, rx=88); [stab((-.4, .07, .35), (-.4, .07, .62), .03, "dgruen")]
    import random; R = random.Random(3); [kugel(R.uniform(-.1, 1.1), R.uniform(-.85, -.25), .07, .12, "#e8c58a" if i % 3 else "braun", (1.35, .75, .6), rz=R.uniform(0, 180)) for i in range(18)]
@w("土", 24, 18)
def _():
    import random; R = random.Random(6); rot([(1.15, 0), (1.0, .14), (.7, .45), (.35, .78), (.12, .9), (0, .92)], "erde")
    for _ in range(150): r = R.uniform(.05, 1.15); a = R.uniform(0, 6.283); kugel(r * math.cos(a), r * math.sin(a), max(0, .93 - .86 * r), R.uniform(.05, .13), R.choice(["erde", "dbraun", "#8a5735"]))
    with blass(), T(.3, .1, .75, ry=18): stab((0, 0, .1), (0, 0, 1.35), .06, "holz"); platte([(-.3, .3), (.3, .3), (.3, -.3), (-.3, -.3)], .06, "metall"); ring(0, 0, 1.52, .17, .055, "holz", "y")
@w("杂草", 22, 30)
def _():
    with blass(): kugel(0, 0, 0, 1, "erde", (1.0, .75, .22))
    def distelblatt(l, rz, ry, f):  # gezacktes, gebogenes Blatt
        n = 9; r = [(l * i / n, l * (.34 if i % 2 else .17) * math.sin(math.pi * min(1, (i + .8) / (n + .8))) ** .7) for i in range(n)] + [(l, 0)]
        with T(0, 0, .12, rz=rz): b = lambda x: x * math.sin(math.radians(ry)) - .55 * x * x / l * math.sin(math.radians(ry)); P = [(x, y) for x, y in r] + [(x, -y) for x, y in r[-2::-1]]; m = len(P); v = [(x, y, b(x) + .35 * abs(y) + d) for d in (-.02, .02) for x, y in P]; fertig(netz(v, [tuple(range(m))[::-1], tuple(range(m, 2 * m))] + [(i, (i + 1) % m, m + (i + 1) % m, m + i) for i in range(m)]), f, kante=.015); rohr([(x, 0, b(x) + .015) for x in [l * i / 8 for i in range(9)]], .02, "#6fce7a", weich=True)
    [distelblatt(1.0, 45 * i + 10, 38, ("gruen", "#2fa84f")[i % 2]) for i in range(8)]; [distelblatt(.72, 60 * i + 30, 62, ("#2fa84f", "gruen")[i % 2]) for i in range(6)]
    for a, h, r in ((0, 1.25, .16), (-.4, .92, .13), (.42, 1.0, .13)):
        rohr([(0, 0, .2), (a * .35, 0, .6), (a, 0, h)], .05, "dgruen", weich=True); kugel(a, 0, h + r * .8, r, "gruen", (1, 1, 1.2)); [stab((a, 0, h + r * 1.4), (a + r * .8 * math.cos(j * .7), r * .8 * math.sin(j * .7), h + r * 3.1), .025, "#a5e07a", .012) for j in range(9)]
        for i in range(46):
            c = 1 - 2 * (i + .5) / 46; q = math.sqrt(1 - c * c); w_ = i * 2.39996; d = Vector((q * math.cos(w_), q * math.sin(w_), c)); p = Vector((a, 0, h + r * .8)); d.z < .6 and stab(p + d * r * .9, p + (d + Vector((0, 0, .5))) * r * 1.35, .022, "dgruen", .006)
