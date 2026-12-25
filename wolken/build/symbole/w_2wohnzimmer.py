from teile import *
@w("沙发", 28, 18)
def _(): sofa()
@w("灯", 20, 10)
def _(): lampe(h=1.9)
@w("茶几", 28, 22)
def _():
    with blass(): sofa(0, .95, 0)
    box(0, -.45, .5, 1.7, .85, .1, "rot"); box(0, -.45, .2, 1.45, .65, .06, "#ff7a5c")
    for i in (-.72, .72):
        for j in (-.8, -.1): zyl(i, j, .25, .05, .5, "braun")
    with T(-.3, -.45, .55, s=.3): rot([(0, 0), (.4, 0), (.6, .3), (.5, .65), (.2, .8), (0, .8)], "tuerkis"); kugel(0, 0, .87, .1, "gold"); rohr([(.5, 0, .3), (.8, 0, .45), (.9, 0, .8)], .09, "tuerkis", weich=True); ring(-.55, 0, .4, .27, .06, "tuerkis", "y")
    zyl(.3, -.5, .61, .09, .12, "weiss"); zyl(.52, -.35, .61, .09, .12, "weiss")
@w("书架", 25, 12)
def _(): regal(b=1.5)
@w("地毯", 28, 32)
def _():
    box(-.2, 0, .03, 2, 1.4, .07, "rot", .03); box(-.2, 0, .055, 1.75, 1.15, .05, "gelb", .02); box(-.2, 0, .07, 1.6, 1, .05, "rot", .02)
    for k in (-.65, 0, .65): box(-.2 + k * .75, 0, .085, .3, .3, .05, "gelb" if k else "blau", .02, rz=45)
    zyl(.85, 0, .2, .2, 1.4, "#c92831", "y", b=.02); ring(.85, -.71, .2, .12, .025, "gelb", "y")
    for i in range(12): stab((-1.2, -.66 + .12 * i, .03), (-1.38, -.66 + .12 * i, .02), .025, "gelb")
@w("窗帘", 16, 8)
def _():
    with blass(): box(0, .12, 0, 1.7, .1, 1.9, "leucht:#8fd0ff"); [box(k * .82, .05, 0, .12, .14, 2, "weiss") for k in (-1, 0, 1)]; [box(0, .05, k, 1.75, .14, .12, "weiss") for k in (-.95, 0, .95)]
    stab((-1.45, -.15, 1.2), (1.45, -.15, 1.2), .05, "gold"); kugel(-1.5, -.15, 1.2, .1, "gold"); kugel(1.5, -.15, 1.2, .1, "gold")
    for k in (-1, 1): tuch(lambda u, v, k=k: (k * (1.3 - (.85 - .5 * math.sin(math.pi * min(1, v * 1.15)) ** 2 * .8) * u), -.17 - .07 * math.sin(u * 28), 1.15 - 2.45 * v), "rot", 90, 30, .04); ring(k * 1.05, -.16, -.25, .28, .05, "gold", "z", s := 0, 360)
@w("垫子", 28, 22)
def _():
    with blass(): stuhl(0, 0, 0, 0, 1.6)
    box(0, -.05, .98, .92, .9, .24, "rot", .11); [kugel(i, j, 1.09, .05, "gelb") for i in (-.2, .2) for j in (-.25, .15)]
@w("壁炉", 22, 12)
def _():
    box(0, .1, .85, 1.9, .5, 1.7, "ziegel"); box(0, -.02, 1.72, 2.2, .75, .16, "weiss"); box(0, -.05, .06, 2.2, .8, .12, "hgrau"); box(0, -.16, .62, 1.15, .06, 1, "#3a2620", .02)
    for z in range(6):
        for k in (-1, 1): box(k * .76, -.16, .26 + .25 * z, .3 if z % 2 else .34, .05, .21, "#e8745a", .02)
    for z in range(2): [box(-.38 + .38 * i, -.16, 1.28 + .23 * z, .34, .05, .19, "#e8745a", .02) for i in range(3)]
    zyl(0, -.28, .22, .09, .8, "braun", "x"); zyl(0, -.38, .2, .09, .7, "dbraun", "x", rz=12)
    for a, b in ((-.22, .62), (.2, .68), (0, .9)): feuer(a, -.33, .25, b)
@w("花瓶", 20, 12)
def _():
    rot([(0, 0), (.3, 0)] + rund([(.34, .05), (.52, .45), (.46, .8), (.24, 1.05), (.22, 1.15), (.34, 1.3)]) + [(.3, 1.3), (.18, 1.15), (0, 1.1)], "blau"); rot([(.53, .4), (.545, .45), (.53, .52)], "weiss"); rot([(.45, .78), (.47, .82), (.43, .86)], "weiss")
    for i, (a, f) in enumerate(((-.42, "rosa"), (0, "gelb"), (.42, "rot"))): p = (a, -.05, 1.95 + (.25 if not a else 0)); stab((0, 0, 1.1), p, .03, "dgruen"); bluete(*p, .85, f, "orange" if f == "gelb" else "gelb")
    blattgr(.1, 0, 1.35, .4, 0); blattgr(-.1, 0, 1.4, .4, 180)
@w("遥控器", 18, 20)
def _():
    with T(ry=18, rx=-20):
        box(0, 0, 0, .75, .26, 2.1, "dgrau", .12); zyl(0, -.14, .82, .13, .05, "leucht:rot", "y"); ring(0, -.14, .38, .22, .06, "hgrau", "y"); zyl(0, -.14, .38, .09, .05, "weiss", "y")
        for i in range(3):
            for j in range(3): zyl(-.21 + .21 * i, -.14, -.05 - .22 * j, .07, .05, "weiss", "y")
        for i, f in enumerate(("rot", "gruen", "gelb", "blau")): box(-.24 + .16 * i, -.14, -.78, .12, .05, .1, f, .02)
@w("桌子")
def _(): tisch()
@w("椅子", 32, 16)
def _(): stuhl()
@w("餐桌", 28, 24)
def _():
    with blass(): stuhl(-.6, .85, 0, 0, 1); stuhl(.6, .85, 0, 0, 1); stuhl(-1.45, 0, 0, 90, 1); stuhl(1.45, 0, 0, -90, 1)
    tisch(0, 0, 0, 2.2, 1.3, .9)
    for x in (-.6, .6):
        for y in (-.35, .38): teller(x, y, .9, .42)
    zyl(0, 0, 1.05, .06, .28, "weiss"); feuer(0, 0, 1.18, .2)
@w("桌布", 28, 24)
def _():
    with blass(): tisch(0, 0, 0, 2.1, 1.3, 1.05)
    def f(u, v):
        x, y = (u - .5) * 2.9, (v - .5) * 2.1; ax, ay = max(0, abs(x) - 1.08), max(0, abs(y) - .68)
        return (math.copysign(min(abs(x), 1.08) + .05 * math.sin(y * 9) * ax * 2, x), math.copysign(min(abs(y), .68) + .06 * math.sin(x * 8) * ay * 3, y), 1.09 - max(ax, ay))
    n = 14
    for i in range(n):
        for j in range(10): tuch(lambda u, v, i=i, j=j: f((i + u) / n, (j + v) / 10), "rot" if (i + j) % 2 else "weiss", 4, 4, .035)
@w("蜡烛", 20, 14)
def _():
    zyl(0, 0, .05, .55, .1, "gold"); zyl(0, 0, .75, .26, 1.4, "creme"); kugel(.2, -.12, 1.25, .08, "creme", (1, 1, 2)); stab((0, 0, 1.45), (0, 0, 1.6), .025, "schwarz"); feuer(0, 0, 1.55, .7); ring(.62, 0, .1, .14, .04, "gold", "y")
@w("餐巾", 20, 38)
def _():
    with blass(): teller(0, 0, 0, 2.1); gabel(-1.35, 0, .05, 1.5); messer(1.35, 0, .05, 1.5)
    for i in range(9): a = 25 + 130 * i / 8; platte([(0, 0), (.16, .85), (0, .95), (-.16, .85)], .05, "rot" if i % 2 else "#ff6a6e", 0, -.03 * (i % 2) - .15, .12, ry=90 - a)
    zyl(0, -.17, .2, .16, .16, "gold", "y")
@w("摆桌子", 20, 24)
def _():
    person(0, .95, .0, 0, "orange", s=1.15, li=(-.45, -.75, 1), re=(.45, -.75, 1), lang=True); tisch(0, -.35, 0, 2.2, 1.2, .85, "holz")
    teller(0, .0, 1.1, .55, "weiss", "rot"); pfeil((0, -.45, 1.45), (0, -.45, .98), "gruen", .045, .14)
    for x in (-.7, .7): teller(x, -.45, .86, .5); gabel(x - .33, -.5, .88, .5); messer(x + .33, -.5, .88, .5)
@w("冰箱", 28, 14)
def _():
    box(0, 0, 1.15, 1.1, .1, 2.3, "stahl"); [box(k * .52, -.35, 1.15, .08, .75, 2.3, "stahl") for k in (-1, 1)]; [box(0, -.35, z, 1.1, .75, .08, "stahl") for z in (.04, 1.55, 2.26)]; box(0, -.08, .8, 1, .04, 1.45, "leucht:#d9f3ff"); box(0, -.38, 1.92, 1.02, .72, .68, "hblau")
    for z in (.55, 1.05): box(0, -.38, z, 1, .6, .04, "glas")
    flasche(-.3, -.45, 1.07, .32, "gruen"); zyl(.0, -.45, 1.2, .1, .26, "weiss"); kugel(.3, -.45, 1.18, .11, "rot"); box(-.2, -.45, .67, .4, .3, .18, "gelb"); kugel(.25, -.45, .68, .11, "orange"); box(0, -.45, .2, .9, .55, .24, "gruen")
    with T(.55, -.75, .0, rz=62): box(.52, 0, .78, 1.08, .12, 1.5, "stahl", .05); box(.52, .1, .5, .9, .16, .12, "weiss"); flasche(.4, .13, .5, .28, "orange"); flasche(.7, .13, .5, .28, "weiss", "blau", "hblau")
    box(0, -.77, 1.92, 1.1, .1, .72, "stahl"); box(-.4, -.86, 1.9, .06, .08, .4, "dgrau")
@w("空调", 22, 6)
def _():
    box(0, 0, .5, 2.3, .55, .75, "weiss", .16); box(0, -.27, .22, 2, .06, .14, "dgrau", .03); box(0, -.32, .3, 2, .2, .04, "hgrau", rx=25); box(.72, -.275, .6, .52, .03, .28, "schwarz", .02); text("18°", .2, "leucht:gruen", .73, -.3, .58, d=.008)
    for i in range(4): x = -.75 + .5 * i; rohr([(x, -.35, .05), (x - .08, -.45, -.2), (x + .06, -.52, -.42), (x, -.6, -.65)], .055, "leucht:hblau", weich=True); pfeil((x, -.6, -.62), (x, -.65, -.95), "leucht:hblau", .055, .15)
    for x, z in ((-.5, -.55), (.5, -.55)):
        for k in range(3): a = math.pi / 3 * k; stab((x - .14 * math.cos(a), -.62, z - .14 * math.sin(a)), (x + .14 * math.cos(a), -.62, z + .14 * math.sin(a)), .025, "weiss")
@w("洗衣机")
def _(): maschine()
@w("镜子", 16, 6)
def _():
    with T(s=(.78, 1, 1.1)): zyl(0, 0, 0, 1, .12, "gold", "y"); ring(0, -.05, 0, .97, .1, "gold", "y"); zyl(0, -.07, 0, .88, .03, "#bfe6ff", "y")
    for x, l in ((-.18, .75), (.05, .5)): box(x, -.095, .15, .09, .01, l, "weiss", .004, ry=28)
    zyl(0, 0, -1.35, .1, .5, "gold"); zyl(0, 0, -1.6, .5, .1, "gold")
@w("柜子")
def _(): schrank(1.5, .7, 1.5)
@w("抽屉", 30, 24)
def _():
    with blass():
        box(0, 0, .9, 1.5, .9, 1.8, "holz")
        for z in (.36, 1.46): box(0, -.46, z, 1.34, .06, .46, "hholz"); kugel(0, -.53, z, .06, "gold")
    box(0, -.44, .91, 1.36, .02, .5, "schwarz", .005); box(0, -1.1, .91, 1.38, .08, .5, "rot"); box(0, -.75, .7, 1.25, .7, .05, "#ff8a8e"); [box(k * .63, -.75, .87, .06, .7, .36, "#ff6a6e") for k in (-1, 1)]; kugel(0, -1.2, .91, .08, "gold")
    zyl(-.3, -.75, .98, .13, .7, "blau", "y", rz=5); zyl(.03, -.75, .98, .13, .7, "gelb", "y"); zyl(.34, -.75, .98, .13, .7, "gruen", "y")
@w("风扇", 18, 10)
def _():
    zyl(0, .1, .07, .58, .14, "dblau"); zyl(0, .1, .15, .5, .05, "blau"); [zyl(-.2 + .2 * i, -.27, .19, .07, .05, "weiss" if i else "rot") for i in range(3)]; zyl(0, .15, .62, .09, 1.0, "weiss")
    with T(0, 0, 1.6, rz=-20):
        zyl(0, .42, 0, .3, .5, "dblau", "y", r2=.2, b=.08); ring(0, .12, 0, .95, .05, "blau", "y"); ring(0, -.12, 0, .95, .05, "blau", "y")
        for i in range(24): a = math.pi / 12 * i; c, s = math.cos(a), math.sin(a); stab((.95 * c, .12, .95 * s), (.95 * c, -.12, .95 * s), .012, "stahl"); rohr([(.95 * c, -.12, .95 * s), (.75 * c, -.25, .75 * s), (.45 * c, -.32, .45 * s), (.15 * c, -.34, .15 * s)], .009, "weiss", weich=True)
        for i in range(4):
            with T(0, 0, 0, ry=90 * i + 20): tuch(lambda u, v: ((.1 + .72 * v) * math.sin((u - .5) * (.55 + .85 * math.sin(math.pi * min(1, .25 + v * .72)))), -.02 + .16 * (u - .5), (.1 + .72 * v) * math.cos((u - .5) * (.55 + .85 * math.sin(math.pi * min(1, .25 + v * .72))))), "#ff8a1f", 16, 16, .035)
        zyl(0, -.08, 0, .16, .22, "blau", "y"); zyl(0, -.35, 0, .16, .05, "blau", "y")
        for z, l in ((.5, .9), (.0, 1.15), (-.5, .9)): rohr([(0 + z * .2, -.75 - l * i / 6, z + .06 * math.sin(i * 1.6)) for i in range(7)], .035, "leucht:#cdeeff", weich=True)
@w("钟", 14, 4)
def _():
    zyl(0, 0, 0, 1, .2, "blau", "y"); zyl(0, -.08, 0, .87, .06, "weiss", "y")
    for i in range(12): a = math.pi / 6 * i; box(.72 * math.sin(a), -.115, .72 * math.cos(a), .05 if i % 3 else .08, .02, .1 if i % 3 else .18, "schwarz", .008, ry=30 * i)
    stab((0, -.14, 0), (-.3, -.14, .27), .045, "schwarz"); stab((0, -.17, 0), (.35, -.17, .5), .035, "schwarz"); zyl(0, -.17, 0, .075, .08, "rot", "y")
def sauger(x=0, y=0, z=0, s=1):
    with T(x, y, z, s=s):
        kugel(0, 0, .42, .5, "rot", (1.25, .85, .75)); box(-.05, 0, .72, .5, .2, .12, "dgrau"); zyl(-.35, -.38, .25, .25, .12, "dgrau", "y"); zyl(-.35, .38, .25, .25, .12, "dgrau", "y"); zyl(.4, -.3, .12, .12, .1, "dgrau", "y"); zyl(.62, 0, .5, .14, .12, "dgrau", "x")
@w("吸尘器", 22, 14)
def _():
    sauger(-.5, .1); rohr([(.15, .1, .5), (.55, .1, .75), (.55, -.05, 1.6), (.85, -.1, 1.9), (1.05, -.12, 1.7)], .08, "dgrau", weich=True); stab((1.02, -.12, 1.75), (1.5, -.2, .2), .055, "stahl"); box(1.55, -.22, .08, .75, .4, .16, "rot"); 
