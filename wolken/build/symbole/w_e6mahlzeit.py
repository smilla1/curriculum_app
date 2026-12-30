from essen2 import *
from w_e2gemuese import *
from w_e3vorrat import loeffel, schuessel, nudeln, reis, staebchen
from w_e5kochen import baozi, topf_, pfanne
from w_e4getraenke import dose, halm_
def spiegelei(x=0, y=0, z=0, s=1):
    with T(x, y, z, s=s): platte(weichform([(-1.0, .1), (-.7, .6), (-.1, .55), (.5, .75), (.95, .4), (.9, -.3), (.4, -.65), (-.2, -.5), (-.7, -.6)]), .16, "weiss", rx=0, r=.07); kugel(0, 0, .08, .36, "#ffb31f", (1, 1, .65))
def sonne_uhr(x, y, z, s=.5):
    """Tageszeit: Sonne klein in der Ecke."""
    kugel(x, y, z, s * .6, "leucht:gelb"); [stab((x + s * .75 * math.cos(a), y, z + s * .75 * math.sin(a)), (x + s * math.cos(a), y, z + s * math.sin(a)), .05, "leucht:orange") for a in [math.pi / 4 * i for i in range(8)]]
@w("早饭", 14, 26)
def _(): platter(-.3, .1, -.3, 1.05, "#5b8fd8", "weiss"); spiegelei(-.55, .1, -.13, .5); [rohr([(-.05, y, -.1), (.2, y - .03, -.08), (.45, y, -.1)], .09, "#c9472f", weich=True) for y in (.2, 0, -.2)]; tasse(1.5, -.1, -.28, .72, "blau", "#4a2513", False); dampfen(1.5, -.1, .36, 2, .35); sonne_uhr(.55, .3, 1.15, .55)
@w("包子", 14, 18)
def _(): baozi(-.55, .2, 0, .8); baozi(.75, -.3, -.05, .7)
@w("油条", 14, 20)
def _():
    for y, z, r in ((.2, 0, 8), (-.35, .05, -8)):
        with T(0, y, z, rz=r): [rohr([(-1.2, k * .12, 0), (-.6, k * .17, .1), (0, k * .15, .02), (.6, k * .17, .1), (1.2, k * .12, 0)], .2, "#d98d2e", weich=True) for k in (-1, 1)]; [kugel(-1.0 + .4 * i, -.2, .14, .13, "#eab054", (1.6, .7, .6)) for i in range(6)]
@w("粥", 14, 24)
def _(): schale(0, 0, -.85, 1.0, "blau"); zyl(0, 0, -.16, .86, .08, "#fdf8ec"); q = random.Random(4); [kugel(.8 * math.sqrt(q.random()) * math.cos(a), .8 * math.sqrt(q.random()) * math.sin(a), -.12, .06, "weiss", (1.7, 1, .7), rz=a * 57) for a in [q.uniform(0, 6.28) for i in range(45)]]; [kugel(x, y, -.09, .09, "gruen", (1, 1, .4)) for x, y in ((-.2, -.2), (.15, .1), (.1, -.4))]; loeffel(.35, .15, .0, None, .85, 20, "weiss"); dampfen(-.2, .3, .1, 3)
@w("煎蛋", 14, 34)
def _(): spiegelei(0, 0, 0, 1)
@w("麦片", 14, 28)
def _(): schale(0, 0, -.85, 1.0, "orange"); zyl(0, 0, -.16, .86, .08, "weiss"); q = random.Random(6); [scheibe(oval(.15, .11, 10), .05, q.choice(("#e8b85c", "#d99a3c", "#f0cc80")), .75 * math.sqrt(i / 34) * math.cos(i * 2.4), .75 * math.sqrt(i / 34) * math.sin(i * 2.4), -.08 + q.uniform(0, .06), q.uniform(-25, 25), q.uniform(-25, 25), q.uniform(0, 180), .02) for i in range(34)]; [kugel(x, y, .03, .13, f) for x, y, f in ((-.25, -.2, R), (.2, -.35, "#4a50c8"), (.1, .15, R), (-.4, .2, "#4a50c8"))]; loeffel(.4, .25, .08, None, .85, 20)
@w("豆沙包", 14, 18)
def _(): baozi(-.6, .3, 0, .8); platte(weichform([(-.65, -.1), (-.5, .42), (0, .66), (.5, .42), (.65, -.1), (.35, -.28), (-.35, -.28)]), .3, "#fff6e8", .75, -.45, .2, r=.12); platte(weichform([(-.4, 0), (-.28, .3), (0, .4), (.28, .3), (.4, 0), (0, -.13)]), .34, "#6b1f22", .75, -.47, .2, r=.06); [kugel(x, y, -.03, .11, "#8f2a2a", (1.4, 1, 1)) for x, y in ((-.1, -.7), (.12, -.9), (-.3, -.9))]
@w("蛋糕", 20, 24)
def _():
    p = [(0, 0)] + kreis(1.5, 10, von=-18, bis=22)
    for i, (h, f) in enumerate(((.32, "#ffd98a"), (.12, "rosa"), (.32, "#ffd98a"), (.16, "weiss"))): z = [.16, .38, .6, .84][i]; platte(p, h, f, -.75, 0, z - .5, rx=0, r=.03)
    [kugel(.6, y, .45, .13, "weiss") for y in (-.32, 0, .35)]; rot(rund([(0, -.24), (.17, 0), (.15, .13), (0, .17)]), R, .25, .05, .66); [blatt_(.25, .05, .8, .18, .05, "gruen", rz=90 * i) for i in range(4)]; platter(0, 0, -.68, 1.1, "hblau")
@w("零食", 14, 18)
def _(): tuete(-.55, .2, 0, .8, "gelb"); tuete2(.5, .15); keks(.55, -.65, -.65, .38); [kugel(-.35 + .25 * i, -.7, -.72, .14, f) for i, f in enumerate((R, "gruen", "blau"))]
def tuete2(x, y): box(x, y, -.05, .75, .3, 1.05, "blau", .12); [platte([(-.4 + .1 * i, 0), (-.35 + .1 * i, .08), (-.3 + .1 * i, 0)], .06, "blau", x, y, .5) for i in range(8)]; zyl(x, y - .17, -.02, .26, .06, "weiss", "y")
def tuete(x, y, z, s=1, f=R):
    with T(x, y, z, s=s): kugel(0, 0, 0, 1, f, (.72, .32, .95)); platte([(-.68, -1.0), (.68, -1.0), (.6, 0), (.68, 1.0), (-.68, 1.0), (-.6, 0)], .22, f, r=.1); [box(0, 0, k * .98, 1.4, .1, .16, f, .02) for k in (-1, 1)]; [stab((-.62 + .155 * i, -.06, k * .92), (-.62 + .155 * i, -.06, k * 1.04), .015, "weiss") for i in range(9) for k in (-1, 1)]
def chips(x, y, z, r=0, s=.32): 
    with T(x, y, z, 20, 20, r): haut(lambda u, v: (s * v * math.cos(u * 6.283) * 1.25, s * v * math.sin(u * 6.283), .28 * s * v * v * math.cos(u * 12.566)), "#ffcf4a", 30, 8, .035)
def keks(x, y, z, r, rx=70):
    with T(x, y, z, rx, 0, 0): zyl(0, 0, 0, r, r * .32, "#d9a050", b=.08); [kugel(r * a, r * b, r * .16, r * .13, "#5a2f16", (1, 1, .7)) for a, b in ((0, .1), (.5, .35), (-.5, .3), (.35, -.4), (-.3, -.5), (.05, .65), (-.75, -.1), (.7, -.1))]
@w("饼干", 14, 16)
def _(): keks(-.35, .15, .25, .85, 75); keks(.65, -.5, -.3, .62, 60)
@w("巧克力", 20, 26)
def _():
    [box(-.6 + .42 * i, -.45 + .42 * j, 0, .4, .4, .2, "#6b3518", .06) for i in range(5) for j in range(3)]; box(.2, 0, -.06, 2.15, 1.3, .1, "#4f2510", .03); box(-.55, 0, .02, 1.05, 1.42, .28, R, .04); box(.02, 0, .02, .16, 1.38, .25, "metall", .02)
@w("薯片", 12, 14)
def _():
    with T(-.35, .3, .1):
        platte([(-.68, -1.05), (.68, -1.05), (.62, -.2), (.7, .72), (-.7, .72), (-.62, -.2)], .34, R, r=.14); kugel(0, 0, -.2, 1, R, (.66, .36, .8)); [platte([(-.7 + .1 * i, 0), (-.65 + .1 * i, .1), (-.6 + .1 * i, 0)], .3, R, 0, 0, .7) for i in range(14)]; zyl(0, -.32, -.2, .46, .06, "#e8dcc0", "y"); chip(0, -.42, -.2, 78, 0, 0, .3)
        [chip(x, y, z, 70, r, 20, .36) for x, y, z, r in ((-.32, .02, .9, 15), (.08, -.02, 1.02, -20), (.4, .04, .88, 30))]
    [chip(x, y, z, a, b_, c, .42) for x, y, z, a, b_, c in ((.55, -.75, -.88, 12, 5, 10), (1.05, -.45, -.86, -8, 10, 70), (.95, -.95, -.72, 25, -18, 130), (.1, -.95, -.9, 5, -10, 40))]
@w("爆米花", 14, 16)
def _():
    gedimmt(-0.8)
    [platte([(-.16, .3), (.16, .3), (.115, -1.0), (-.115, -1.0)], .06, R if i % 2 else "#d5d1da", .72 * math.sin(a), -.72 * math.cos(a), 0, rz=math.degrees(a), rx=97, r=.01) for i, a in enumerate([2 * math.pi * i / 14 for i in range(14)])]; rot([(0, -.98), (.52, -.98), (.68, .2), (0, .2)], "#a87a30")
    q = random.Random(3)
    def pop(x, y, z, s=1):
        for k in range(5): a, e = k * 1.257 + q.random(), q.uniform(-.3, .9); kugel(x + s * .1 * math.cos(a) * math.cos(e), y + s * .1 * math.sin(a) * math.cos(e), z + s * .1 * math.sin(e), s * q.uniform(.075, .11), q.choice(("#eeebe2", "#f4f2ec", "#e8e0ca")))
        kugel(x, y - .02, z - .02, s * .07, "#d9ab52")
    [pop(.68 * math.sqrt(i / 34) * math.cos(i * 2.4), .68 * math.sqrt(i / 34) * math.sin(i * 2.4), .26 + .52 * (1 - i / 34), 1.15) for i in range(34)]; [pop(x, y, -.9, 1.15) for x, y in ((.95, -.4), (1.2, -.15), (.8, -.75))]
@w("冰淇淋", 14, 8)
def _(): rot([(0, -1.3), (.06, -1.28), (.5, 0), (.54, .02), (.5, .06), (0, .06)], "#e0a04c"); [rohr([(.5 * (1 - t) * math.sin(a + k * t * 1.6) * 1.0 + .0, -.5 * (1 - t) * math.cos(a + k * t * 1.6), -1.28 * t) for t in [j / 8 for j in range(9)]], .016, "#a86c24", weich=True) for a in [2 * math.pi * i / 9 for i in range(9)] for k in (-1, 1)]; kugel(-.3, 0, .32, .42, "rosa"); kugel(.3, .05, .32, .42, "#7a4522"); kugel(0, -.05, .85, .42, "#fff3d6"); kugel(0, -.05, 1.33, .13, R)
@w("糖果", 14, 14)
def _():
    for x, y, z, f, r in ((-.5, .2, .35, R, 25), (.6, .0, .45, "gruen", -20), (.05, -.4, -.35, "blau", 5)):
        with T(x, y, z, ry=r, s=.6): kugel(0, 0, 0, .5, f, (1.15, 1, 1)); [platte([(k * .5, 0), (k * 1.05, .38), (k * .95, 0), (k * 1.05, -.38)], .14, f, r=.05) for k in (-1, 1)]; [ring(0, 0, 0, .5, .05, "weiss", "y", 20, 160, ry=rr) for rr in (40, 220)]
@w("瓜子", 14, 24)
def _():
    q = random.Random(5)
    def kern(x, y, z, a, b, c): 
        with T(x, y, z, a, b, c): rot(rund([(0, -.32), (.13, -.18), (.15, .0), (.05, .28), (0, .32)]), "#3c3640"); [rohr([(k * .06, -.13, -.18), (k * .07, -.15, 0), (k * .02, -.06, .24)], .018, "weiss", weich=True) for k in (-1, 0, 1)]
    schale(0, .1, -.9, .85, R); haufen("#3c3640", 0, .1, -.3, .6, .25, 20, .1); [kern(.62 * math.sqrt(i / 26) * math.cos(i * 2.4), .1 + .62 * math.sqrt(i / 26) * math.sin(i * 2.4), .0 + .16 * (1 - i / 26), q.uniform(-50, 10), q.uniform(-60, 60), q.uniform(-40, 40)) for i in range(26)]; kern(.95, -.45, -.75, -60, 30, 0); kern(.65, -.8, -.75, -60, -40, 0)
def erdnuss(x, y, z, ry=0, s=1, f="#dcae68"):
    with T(x, y, z, 0, ry, 0, s): rot(rund([(0, -.82), (.35, -.72), (.42, -.42), (.27, 0), (.36, .38), (.3, .66), (0, .78)]), f); [rohr([(r * math.sin(a), -r * math.cos(a), z_) for r, z_ in ((.3, -.72), (.43, -.42), (.285, 0), (.375, .38), (.28, .66))], .02, "#b8853c", weich=True) for a in (-1, -.5, 0, .5, 1)]
@w("花生", 14, 12)
def _(): erdnuss(-.35, .2, .1, 35); erdnuss(.6, -.3, -.15, -40, .8); [kugel(x, y, z, .15, "#a5522c", (1, 1, 1.35)) for x, y, z in ((-.2, -.5, -.72), (.15, -.65, -.75))]
def pommes(x=0, y=0, z=0, s=1, tief=0):
    with T(x, y, z, s=s):
        platte([(-.5, .1), (-.2, -.05), (.2, -.05), (.5, .1), (.4, -1.0), (-.4, -1.0)], .06, R, 0, -.28, 0, r=.02); platte([(-.52, .3), (.52, .3), (.4, -1.0), (-.4, -1.0)], .06, "#c4232d", 0, .25, 0, r=.02); [box(-.36 + .12 * (i % 7), -.13 + .15 * (i // 7), .12 - tief + .14 * ((i * 5) % 4), .1, .1, 1.1, "#ffcf3a", .02, ry=(i % 7 - 3) * 3.5) for i in range(21)]
        for k in (-1, 1):
            with T(k * .45, 0, -.45, ry=k * 5.2): platte([(-.29, .56), (.27, .56), (.27, -.55), (-.29, -.55)], .06, "#c4232d", rz=90, r=.02)
def burger(x=0, y=0, z=0, s=1):
    with T(x, y, z, s=s): rot(rund([(0, .95), (.5, .88), (.88, .55), (.95, .28), (.85, .2), (0, .2)], 5), "#d98d3a"); [kugel(r * math.cos(a), r * math.sin(a), h, .045, "#fff0c8", (1, 1, .7)) for r, h, n in ((.15, .95, 3), (.42, .88, 7), (.68, .74, 10)) for a in [2 * math.pi * i / n + r for i in range(n)]]; haut(lambda u, v: ((.6 + .4 * v) * math.cos(u * 6.283), (.6 + .4 * v) * math.sin(u * 6.283), .16 + .06 * v * math.sin(u * 75)), "#5fcf4d", 120, 6, .05); zyl(0, 0, .06, .88, .12, R); box(0, 0, -.04, 1.42, 1.42, .06, "gelb", .02, rz=30); zyl(0, 0, -.2, .92, .26, "#6b3518", b=.1); rot(rund([(0, -.65), (.7, -.65), (.92, -.5), (.92, -.36), (0, -.34)], 5), "#d98d3a")
@w("快餐", 14, 16)
def _(): burger(-.45, -.1, -.35, .75); pommes(.55, .3, .1, .75); glas(-.55, .75, -.2, .75, "#3a1810", 1.5, .85); halm_(-.5, .75, .7)
@w("汉堡包", 14, 14)
def _(): burger()
@w("薯条", 14, 12)
def _(): pommes(tief=.38)
@w("比萨饼", 14, 36)
def _():
    p = [(0, -1.0)] + [(.74 - .148 * i, .86 + .2 * (1 - (1 - .2 * i) ** 2)) for i in range(11)]; scheibe(p, .14, "#ffcf4a", r=.05); rohr([(-.78, .88, .06), (0, 1.08, .08), (.78, .88, .06)], .095, "#d98d3a", weich=True); [zyl(x, y, .09, .2, .07, "#d8301f") for x, y in ((-.28, .45), (.28, .55), (.05, -.05))]; [kugel(x, y, .1, .07, "gruen", (1.5, .8, .5), rz=r) for x, y, r in ((.0, .7, 20), (-.1, .2, 70), (.27, .15, -30), (0, -.45, 0))]
@w("三明治", 12, 16)
def _():
    gedimmt(-0.45)
    def drei(k=1.0): return [(-1.15 * k, -.5), (1.15 * k, -.5), (0, .72 * k)]
    BR, KR = "#dcbf8a", "#9c5f28"
    def toast(z): platte([(a, b_ + .01) for a, b_ in drei(1.0)], .3, KR, 0, 0, z, rx=0, r=.05); platte([(-1.06, -.515), (1.06, -.515), (0, .62)], .24, BR, 0, 0, z, rx=0, r=.03); platte([(-1.0, -.45), (1.0, -.45), (0, .58)], .32, BR, 0, 0, z, rx=0, r=.03)
    toast(-.5); toast(.52)
    haut(lambda u, v: ((u - .5) * 2.5 * (1 - .0 * v), -.62 + .25 * v, -.3 + .06 * math.sin(u * 48) * (1 - v)), "#4cab3a", 120, 5, .05); platte(drei(1.02), .07, "#4cab3a", 0, 0, -.31, rx=0)
    [zyl(x, -.2, -.17, .36, .14, R) for x in (-.62, 0, .62)]; platte(drei(1.0), .1, "#e0a92a", 0, -.04, -.03, rx=0, r=.02); platte([(-.55, 0), (-.2, 0), (-.38, -.22)], .05, "#e0a92a", 0, -.56, -.02)
    [platte(drei(1.03), .09, "#e58a92", 0, -.03, z, rx=0, r=.03) for z in (.08, .18)]; haut(lambda u, v: ((u - .5) * 2.5, -.62 + .25 * v, .3 + .06 * math.sin(u * 44 + 1) * (1 - v)), "#4cab3a", 120, 5, .05); platte(drei(1.02), .07, "#4cab3a", 0, 0, .3, rx=0)
@w("热狗", 14, 28)
def _(): [kugel(0, k * .32, 0, .42, "#dc9a48", (3.0, .85, .95)) for k in (-1, 1)]; rohr([(-1.35, 0, .3), (0, 0, .24), (1.35, 0, .3)], .24, "#c9472f", weich=True); [kugel(k * 1.35, 0, .3, .24, "#c9472f") for k in (-1, 1)]; rohr([(-1.15 + .2 * i, .12 * (-1) ** i, .5) for i in range(12)], .055, "gelb", weich=True)
@w("炸鸡", 14, 14)
def _():
    rot([(0, -.95), (.62, -.95), (.85, .25), (.8, .25), (.6, -.8), (0, -.8)], "weiss"); [platte([(-.12, .2), (.12, .2), (.095, -.95), (-.095, -.95)], .04, R, .745 * math.sin(a), -.745 * math.cos(a), .03, rz=math.degrees(a), rx=101, r=.01) for a in [2 * math.pi * i / 8 for i in range(8)]]
    for x, y, r, rz, z in ((-.4, -.1, -28, 0, .55), (.4, -.15, 30, 0, .5), (0, .3, 4, 0, .75), (0, -.3, -4, 0, .4)):
        with T(x, y, z, ry=r, s=.62): rot(rund([(0, -.62), (.4, -.5), (.56, -.1), (.42, .3), (.2, .62), (.14, .72), (0, .74)]), "#c9772f"); [kugel(.5 * math.cos(i * 2.4) * math.sin(.3 + i * .13), .5 * math.sin(i * 2.4) * math.sin(.3 + i * .13), -.1 - .45 * math.cos(.3 + i * .13), .13, "#d98d3a") for i in range(16)]; stab((0, 0, .6), (0, 0, 1.1), .085, "creme"); [kugel(k * .09, 0, 1.17, .12, "creme") for k in (-1, 1)]
@w("外卖", 16, 16)
def _():
    platte([(-.55, -.75), (.55, -.75), (.78, .5), (-.78, .5)], 1.0, "weiss", 0, 0, 0, r=.03); [platte([(-.5, 0), (.5, 0), (.35, .42), (-.35, .42)], .05, "weiss", 0, k * .5, .5, rx=90 + k * -20, r=.01) for k in (-1, 1)]; rohr([(-.68, 0, .4), (-.6, 0, 1.15), (0, 0, 1.35), (.6, 0, 1.15), (.68, 0, .4)], .03, "metall", weich=True); zyl(0, -.52, -.1, .34, .06, R, "y"); nudeln("#ffd76a", 0, 0, .5, .5, .3, 14, .05)
    [stab((.15 + .12 * k, .1, .6), (.75 + .1 * k, .3, 1.6), .035, "dbraun") for k in (0, 1)]
@w("午饭", 14, 26)
def _(): platter(-.25, 0, -.3, 1.05, "#5b8fd8", "weiss"); from runde3 import gabel4; haufen("weiss", -.6, .15, -.15, .38, .3, 60, .06, (1, 1, 1.6)); keule_(.1, .15, .05, .42); [kugel(-.2 + .16 * i, -.5 + .03 * i, -.1, .12, "gruen") for i in range(4)]; gabel4(1.1, -.2, -.22, .65, f="#7d8396"); sonne_uhr(.9, .9, .8, .5)
def keule_(x, y, z, s):
    with T(x, y, z, ry=60, rz=20, s=s): rot(rund([(0, -.62), (.4, -.5), (.56, -.1), (.42, .3), (.2, .62), (.14, .72), (0, .74)]), BRATEN); stab((0, 0, .6), (0, 0, 1.25), .085, "creme"); [kugel(k * .09, 0, 1.32, .12, "creme") for k in (-1, 1)]
@w("晚饭", 14, 26)
def _():
    schale(-.35, 0, -.55, .95, "blau"); reis(-.35, 0, .15, .8, .4, 110); staebchen(-.3, -.1, .4); platter(1.05, -.45, -.5, .55); fisch(1.05, -.45, -.28, .35, "orange", "#ffe0b0", "#d9701a"); mond(1.05, .9, 1.35)
def mond(x, y, z, s=.42): platte([(s * math.cos(math.radians(a)), s * math.sin(math.radians(a))) for a in range(60, 301, 12)] + [(s * .42 + s * .82 * math.cos(math.radians(a)), s * .82 * math.sin(math.radians(a))) for a in range(265, 94, -12)], .14, "leucht:gelb", x, y, z, ry=-20)
@w("主菜", 14, 30, 1)
def _():
    from w_e1fleisch import steak
    platter(0, 0, -.2, 1.35, "#5b8fd8", "weiss"); from modell import messer3; from runde3 import gabel4
    with T(-.2, .2, .05, s=.6): steak("#8a4519", "#c98a4e", False, .32); [stab((-.65 + .32 * i, -.3, .19), (-.35 + .32 * i, .38, .19), .035, "#4a2410") for i in range(4)]
    [box(.65 + .0 * i, -.35 + .16 * i, .0 + .02 * i, .5, .11, .11, "gelb", .02, rz=20 - 12 * i) for i in range(4)]; [kugel(-.6 + .2 * i, -.7 + .03 * i, .0, .12, "gruen") for i in range(4)]; gabel4(-1.87, 0, -.15, .75, f="#7d8396"); messer3(1.75, 0, -.15, .75)
@w("汤", 14, 26)
def _(): schale(0, 0, -.85, 1.0, "weiss", R); zyl(0, 0, -.16, .86, .08, "#f08a24"); [kugel(x, y, -.1, r, f, (1, 1, .5)) for x, y, r, f in ((-.3, -.2, .15, "#ff5a2a"), (.2, -.35, .12, "gruen"), (.35, .2, .15, "#ff5a2a"), (-.1, .3, .12, "gruen"), (0, -.05, .1, "gelb"))]; loeffel(.45, .15, .02, None, .9, 25); dampfen(-.15, .3, .15)
@w("沙拉", 14, 28)
def _():
    schale(0, 0, -.9, 1.0, "blau", PORZ); kugel(0, 0, -.25, .8, "#3f8f35", (1, 1, .45))
    for n, L, W, k, f, z, r0, s in ((8, .75, .42, 58, "#3f9a35", -.35, .35, 0), (6, .65, .38, 38, "#6cc04a", -.15, .2, 25), (4, .5, .3, 20, "#9ed565", .0, .08, 50)):
        for i in range(n): salatblatt(s + 360 / n * i, L, W, k, f, z, r0, seed=i * 2.1 + s)
    [tomate(x, y, z, .23) for x, y, z in ((-.35, -.5, .22), (.5, -.2, .3), (-.1, .2, .52))]; [(zyl(x, y, z, .24, .08, "#1f7a35", rx=rx, ry=ry), zyl(x + .02 * math.sin(math.radians(ry)), y - .02, z + .02, .205, .08, "#c3d99a", rx=rx, ry=ry)) for x, y, z, rx, ry in ((.12, -.62, .22, 50, 8), (-.6, .0, .35, 35, -30), (.35, .25, .5, 30, 25))]
@w("火锅", 14, 30)
def _():
    rot([(0, -.45), (.95, -.45), (1.05, -.3), (1.1, .25), (1.14, .28), (1.08, .3), (1.02, .1), (0, .1)], "gold"); platte(kreis(1.02, 20, von=90, bis=270), .06, "#e0301c", 0, 0, .14, rx=0, r=.01); platte(kreis(1.02, 20, von=-90, bis=90), .06, "#ffeec8", 0, 0, .14, rx=0, r=.01); rohr([(0, -1.0, .2), (.18, -.5, .2), (0, 0, .2), (-.18, .5, .2), (0, 1.0, .2)], .05, "gold", weich=True); [ring(k * 1.12, 0, .1, .17, .05, "gold", "z", -90 if k > 0 else 90, 90 if k > 0 else 270) for k in (-1, 1)]
    [kugel(x, y, .19, r, f, (1, 1, .6)) for x, y, r, f in ((-.5, .1, .14, "#8f1a10"), (-.35, -.45, .13, "#ffb0a0"), (-.6, .5, .12, "#8f1a10"), (.45, -.3, .16, "weiss"), (.5, .35, .15, "gruen"), (.7, 0, .13, "#ff9a70"))]; dampfen(0, .3, .45); feuer(-.3, -.3, -1.0, .5); feuer(.3, -.3, -1.0, .5); feuer(0, -.35, -1.0, .6)
@w("炒饭", 14, 26)
def _(): platter(0, 0, -.3, 1.25, "#5b8fd8", "weiss"); haufen("#ffe09a", 0, 0, -.18, .85, .55, 170, .065, (1, 1, 1.8), 3, ["#ffe09a", "#fff0c4", "#ffd36a"]); q = random.Random(9); [box(.8 * k * math.cos(a), .8 * k * math.sin(a), -.18 + .57 * math.sqrt(1 - k * k) , .13, .13, .13, f, .02, rz=a * 50, rx=20) for i, (k, a, f) in enumerate([(math.sqrt((i + .5) / 20) * .95, i * 2.4 + .4, ("gruen", "orange", "#ff8f9a")[i % 3]) for i in range(20)])]; staebchen(.1, -.2, .2)
@w("炒面", 14, 26)
def _(): platter(0, 0, -.3, 1.25, "#5b8fd8", "weiss"); nudeln("#d99a3c", 0, 0, -.18, .95, .5, 26, .055); [kugel(x, y, z, .12, f, (1.5, .7, .4), rz=r) for x, y, z, f, r in ((-.4, -.3, .2, "gruen", 30), (.3, -.35, .2, R, -20), (.1, .1, .4, "gruen", 70), (-.2, .3, .3, "orange", 0), (.55, .15, .15, "gruen", 40))]; staebchen(.1, -.2, .25)
@w("甜点", 14, 20)
def _(): platter(0, 0, -.8, 1.1, "hblau"); rot(rund([(0, -.7), (.75, -.7), (.7, -.4), (.52, .15), (.45, .2), (0, .2)], 5), "#ffcf4a"); rot(rund([(.6, -.12), (.55, .15), (.45, .24), (0, .24)], 5), "#8a4519"); kugel(0, 0, .35, .26, "weiss", (1, 1, .75)); kugel(0, 0, .6, .15, R); stiel(0, 0, .7, .22)
@w("凉菜", 14, 30)
def _(): platter(0, 0, -.2, 1.25, "#5b8fd8", "weiss"); [zyl(.62 * math.cos(a), .62 * math.sin(a), -.0, .27, .07, "#2f9a45", rx=18 * math.sin(a), ry=-18 * math.cos(a)) for a in [2 * math.pi * i / 10 for i in range(10)]]; [zyl(.62 * math.cos(a), .62 * math.sin(a), .02, .23, .07, "#d8f5b0", rx=18 * math.sin(a), ry=-18 * math.cos(a)) for a in [2 * math.pi * i / 10 for i in range(10)]]; [stab((.22 * math.cos(a), .22 * math.sin(a), .1), (.22 * math.cos(a + 2), .22 * math.sin(a + 2), .25), .05, f) for a, f in [(i * .9, R if i % 3 == 0 else "orange") for i in range(9)]]; [kugel(x, y, .32, .05, R) for x, y in ((0, 0), (.1, .1))]
