from koerper import *
from w_y2karten import K, MEER
def alltafel(fn, b=2.6, h=2.0): box(0, .3, 0, b, .1, h, "#1d2740", .06); q = random.Random(5); [kugel(q.uniform(-b / 2 + .1, b / 2 - .1), .23, q.uniform(-h / 2 + .1, h / 2 - .1), q.choice((.018, .026, .035)), "leucht:weiss") for _ in range(34)]; fn()
def erde_(x=0, y=0, z=0, s=1, wolken=False):
    """Erdkugel mit echten Kontinenten, Blick auf Europa und Afrika."""
    with T(x, y, z, s=s, rx=12):
        kugel(0, 0, 0, 1, "#3f9df0")
        def p(a, b, r=1.012): a = math.radians(a - 18); b = math.radians(b); return (r * math.cos(b) * math.sin(a), -r * math.cos(b) * math.cos(a), r * math.sin(b))
        for k, rs in K["welt"].items():
            for r in rs: flaeche(r, p, "weiss" if k == "ant" else "gruen")
def flaeche(r, p, f):
    """Länderumriss auf die Kugel legen: Dreiecke fein teilen, dann projizieren."""
    from mathutils.geometry import tessellate_polygon
    v = [(a, b, 0) for a, b in r]; dr = [tuple(v[i][:2] for i in t) for t in tessellate_polygon([[Vector(q) for q in v]])]; fertig_ = []
    while dr:
        t = dr.pop(); l = [math.dist(t[i], t[(i + 1) % 3]) for i in range(3)]; m = max(range(3), key=lambda i: l[i])
        if l[m] > 9: a, b, c = t[m], t[(m + 1) % 3], t[(m + 2) % 3]; h = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); dr += [(a, h, c), (h, b, c)]
        else: fertig_.append(t)
    vs = [p(*q) for t in fertig_ for q in t]; fl = [(3 * i, 3 * i + 1, 3 * i + 2) for i in range(len(fertig_))]
    fertig(netz(vs, fl), f, Matrix(), glatt=False)
def mondk(x, y, z, r, f="#d9d6cc"): kugel(x, y, z, r, f); [kugel(x + r * .93 * a, y - r * .93 * math.sqrt(1 - a * a - b * b), z + r * .93 * b, r * k, "#b5b1a5", (1, .35, 1), rz=math.degrees(math.asin(a))) for a, b, k in ((-.3, .35, .22), (.35, .1, .16), (-.1, -.4, .2), (.45, -.45, .12), (-.6, -.1, .12), (.15, .65, .13))]
def sonne3(x=0, y=0, z=0, r=1): kugel(x, y, z, r * .68, "leucht:#ffcf33"); [stab((x + r * .85 * math.cos(a), y, z + r * .85 * math.sin(a)), (x + r * 1.15 * math.cos(a), y, z + r * 1.15 * math.sin(a)), r * .08, "gelb") for a in [math.pi / 6 * i for i in range(12)]]
@w("太阳", 14, 8)
def _(): sonne3()
@w("月亮", 14, 8)
def _(): platte(mondform(), .32, "gelb", r=.1)
def mondform(r=1.0): return [(r * math.cos(t), r * math.sin(t)) for t in [math.radians(50.68 + 258.64 * i / 40) for i in range(41)]] + [(r * .43 + r * .8 * math.cos(t), r * .8 * math.sin(t)) for t in [math.radians(284.75 - 209.5 * i / 30) for i in range(1, 30)]]
@w("星星", 14, 8)
def _(): stern_dick(0, 0, 0, 1)
def stern_dick(x, y, z, r): platte([((r if i % 2 == 0 else r * .45) * math.sin(math.pi * i / 5), (r if i % 2 == 0 else r * .45) * math.cos(math.pi * i / 5)) for i in range(10)], .35 * r, "gelb", x, y, z, r=.12 * r)
@w("天空", 14, 10)
def _(): box(0, .4, 0, 2.8, .1, 2.0, "#6bbcf5", .06); [wolke_w(x, .1, z, s) for x, z, s in ((-.6, .35, .6), (.6, -.3, .7))]; box(0, .3, -1.05, 2.8, .4, .14, "gruen", .05)
def wolke_w(x, y, z, s=1, f="weiss"): [kugel(x + a * s, y, z + b * s, r * s, f, (1, .8, 1)) for a, b, r in ((-.55, 0, .32), (0, .1, .45), (.5, 0, .35), (.2, -.08, .33), (-.25, -.08, .33))]
@w("太空", 14, 8)
def _(): alltafel(lambda: (erde_(-.55, -.1, -.35, .55), mondk(.65, 0, .5, .22)))
def galaxie(s=1): 
    q = random.Random(7); kugel(0, 0, 0, .2 * s, "leucht:#fff2c4")
    for arm in (0, math.pi):
        for i in range(70): t = i / 70; a = arm + 4.2 * t; r = s * (.18 + .95 * t); kugel(r * math.cos(a) + q.uniform(-.07, .07), q.uniform(-.03, .03), .62 * (r * math.sin(a) + q.uniform(-.07, .07)), .055 * (1.25 - t) * q.uniform(.6, 1.4), "leucht:" + q.choice(("#ffffff", "#bcd4ff", "#e6b8ff")))
@w("宇宙", 14, 8, 1)
def _(): alltafel(lambda: galaxie(1))
@w("银河", 14, 8)
def _(): alltafel(milch)
def milch(): q = random.Random(3); [kugel(-1.2 + 2.4 * t + q.gauss(0, .06), .15, -.85 + 1.7 * t + q.gauss(0, .15), q.uniform(.015, .05), "leucht:" + q.choice(("#ffffff", "#cfe0ff", "#f0c8ff"))) for t in [q.random() for _ in range(230)]]
def saturn(x, y, z, r, f=R): kugel(x, y, z, r, f); ring(x, y, z, r * 1.5, r * .12, "gelb", rx=18, ry=-14)
@w("行星", 14, 8)
def _(): saturn(0, 0, 0, .8)
@w("火星", 14, 8)
def _(): kugel(0, 0, 0, 1, "#d9512c"); [kugel(.95 * a, -.95 * math.sqrt(1 - a * a - b * b), .95 * b, k, "#a83a1e", (1, .3, .7), rz=math.degrees(math.asin(a))) for a, b, k in ((-.3, .2, .28), (.4, -.1, .2), (0, -.5, .25), (.35, .5, .14))]; kugel(0, 0, .9, .3, "weiss", (1, 1, .38))
@w("流星", 14, 8)
def _(): alltafel(lambda: (stern_dick(-.6, -.1, -.45, .36), [stab((-.38 + a, -.05, -.22 + b), (.75 + a * .4, 0, .75 + b * .4), .05, f, .006) for a, b, f in ((0, 0, "gelb"), (-.14, .14, "orange"), (.14, -.14, "orange"))]))
def rakete(x=0, y=0, z=0, s=1, ry=0): 
    with T(x, y, z, s=s, ry=ry): rot(rund([(0, 1.2), (.22, .9), (.38, .45), (.4, -.1), (.3, -.6), (0, -.62)]), "weiss"); rot(rund([(0, 1.21), (.15, 1.02), (.265, .8), (0, .8)]), R); zyl(0, -.36, .3, .16, .1, "blau", "y"); ring(0, -.4, .3, .16, .035, "metall", "y"); [platte([(k * .28, -.05), (k * .68, -.6), (k * .66, -.85), (k * .25, -.55)], .1, R, r=.03) for k in (-1, 1)]; box(0, -.36, -.5, .1, .25, .5, R, .03); zyl(0, 0, -.68, .22, .14, "dgrau"); rot([(0, -1.45), (.22, -.95), (.2, -.75), (0, -.75)], "leucht:#ff9a2a")
@w("火箭", 14, 10)
def _(): rakete(ry=25)
def astronaut(x=0, y=0, z=0, s=1):
    with T(x, y, z, s=s): mensch(0, 0, 0, hemd="weiss", hose="weiss", schuh="grau", li=(-.6, -.2, 1.35), re=(.5, -.2, .8), haut_="weiss", stil=None, augen=None, mund=None, ohren=False, nase=False); kugel(0, 0, 1.68, .46, "weiss"); kugel(0, -.16, 1.68, .37, "#25344f", (1, 1, .82)); kugel(-.13, -.5, 1.8, .06, "weiss", (1.5, .4, 1)); box(0, .33, .95, .62, .28, .75, "hgrau", .08); box(0, -.3, .92, .28, .08, .2, R, .03)
@w("宇航员", 14, 8)
def _(): astronaut()
def satellit(x=0, y=0, z=0, s=1, ry=20):
    with T(x, y, z, s=s, ry=ry): box(0, 0, 0, .5, .5, .7, "gold", .05); [(stab((k * .25, 0, 0), (k * .5, 0, 0), .04, "metall"), box(k * 1.0, 0, 0, 1.0, .05, .5, "#2456c8", .02), [stab((k * (.55 + .225 * i), -.03, -.25), (k * (.55 + .225 * i), -.03, .25), .01, "weiss") for i in range(5)], stab((k * .5, -.03, 0), (k * 1.5, -.03, 0), .01, "weiss")) for k in (-1, 1)]; stab((0, 0, -.35), (0, 0, -.5), .04, "metall"); rot(rund([(0, -.52), (.2, -.56), (.36, -.72), (.32, -.72), (0, -.58)]), "weiss")
@w("卫星", 14, 8)
def _(): satellit()
@w("空间站", 14, 10)
def _(): 
    with T(ry=8): 
        zyl(0, 0, 0, .22, 2.0, "weiss", "x"); zyl(0, 0, .0, .24, 1.1, "hgrau"); [ring(x, 0, 0, .225, .03, "dgrau", "x") for x in (-.6, .6)]; stab((-1.5, .0, .55), (1.5, 0, .55), .05, "metall")
        [box(k * 1.3 + a, -.02, .55 + b * .62, .3, .04, .95, "#c98a2a", .01) for k in (-1, 1) for a in (-.2, .2) for b in (-1, 1)]
@w("望远镜", 14, 12)
def _(): 
    [stab((0, 0, -.1), (.65 * math.cos(a), .65 * math.sin(a), -1.2), .05, "holz") for a in (-math.pi / 2, math.pi / 6, 5 * math.pi / 6)]
    with T(0, 0, .1, ry=58): zyl(0, 0, .35, .24, 1.3, R); zyl(0, 0, 1.05, .29, .25, "schwarz"); zyl(0, 0, -.5, .16, .5, "schwarz"); zyl(0, 0, -.8, .2, .12, "metall")
@w("黑洞", 14, 24)
def _(): kugel(0, 0, 0, .5, "#05050a"); [ring(0, 0, 0, r, d, f) for r, d, f in ((.66, .05, "leucht:#fff0c0"), (.82, .08, "leucht:#ffb347"), (1.02, .1, "leucht:#ff7a2a"), (1.24, .08, "leucht:#c23a1a"))]; ring(0, 0, 0, .56, .035, "leucht:#ffd98a", "y")
@w("地球", 14, 4)
def _(): erde_()
@w("地震", 14, 12, 1)
def _(): 
    [platte([(k * .08, -.95), (k * .22, -.6), (k * .04, -.35), (k * .2, -.12), (k * 1.5, -.12), (k * 1.5, -.95)], 1.4, "erde", r=.02) for k in (-1, 1)]; [box(k * .86, 0, -.08, 1.28, 1.42, .1, "gruen", .02) for k in (-1, 1)]
    with T(-.75, 0, -.05, ry=-9): haus(0, 0, 0, .6, wand="hgrau", dach=R)
    with T(.85, 0, -.05, ry=12): haus(0, 0, 0, .6, wand="hgrau", dach=R)
def vulkan(aus=True, x=0, y=0, z=0, s=1):
    with T(x, y, z, s=s): rot(rund([(0, .45), (.25, .45), (.32, .55), (.55, .1), (.95, -.5), (1.4, -.9), (0, -.9)]), "#7d6257"); zyl(0, 0, .5, .27, .08, "leucht:#ff5a1f"); [rohr([(.3 * math.cos(a), .3 * math.sin(a), .54), (.55 * math.cos(a), .55 * math.sin(a), .15), (.85 * math.cos(a + .1), .85 * math.sin(a + .1), l)], .08, "leucht:#ff4a1f", weich=True) for a, l in ((-1.6, -.4), (-.7, -.25), (-2.5, -.2))]; aus and ([kugel(a, 0, b, r, "grau") for a, b, r in ((0, .95, .25), (.2, 1.25, .33), (-.18, 1.45, .32), (.12, 1.75, .36))], [kugel(a, -.25, b, .07, "leucht:#ff5a1f") for a, b in ((-.5, .85), (.55, .9), (-.38, 1.15), (.45, 1.2))])
@w("火山", 14, 10)
def _(): vulkan()
@w("赤道", 14, 4)
def _(): 
    erde_()
    with T(rx=12): ring(0, 0, 0, 1.02, .05, R)
def pol(k):
    erde_()
    with T(rx=12): haut(lambda u, v: (1.03 * math.sin(.42 * v + .001) * math.cos(6.283 * u), 1.03 * math.sin(.42 * v + .001) * math.sin(6.283 * u), k * 1.03 * math.cos(.42 * v)), R, 40, 8, .03)
    pfeil((.95, -.3, k * 1.45), (.28, -.2, k * 1.12), "gelb", .05, .17)
@w("北极", 14, 10)
def _(): pol(1)
@w("南极", 14, -14)
def _(): pol(-1)
@w("大气层", 14, 4, 1)
def _(): erde_(0, 0, 0, .8); [ring(0, 0, 0, r, d, f, "y") for r, d, f in ((.95, .06, "#bfe6ff"), (1.12, .05, "#7cc4f0"), (1.27, .04, "blau"))]
@w("岩石", 14, 14)
def _(): from w_n2gefahr import fels; fels(-.35, .1, 0, .75, "grau", 2); fels(.65, -.25, -.35, .45, "#8f93a3", 5); fels(.25, -.6, -.5, .28, "hgrau", 7)
