from koerper import *
from w_p4winter import tanne
from w_y3wetter import blatt_gross
from w_y4land import kaktus, GR
from mehr import *
B = "braun"
def vollbaum(x=0, y=0, z=0, s=1, stamm=B, krone="gruen", wurzel=None, aeste=None):
    """Baum mit Wurzeln und Ästen zum Einfärben einzelner Teile."""
    with T(x, y, z, s=s):
        rot(rund([(0, .1), (.17, .1), (.18, -.4), (.26, -.8), (0, -.8)]), stamm); [stab((0, 0, 0), p, .09, aeste or stamm, .045) for p in ((-.55, 0, .55), (.55, 0, .55), (.05, -.1, .85), (-.25, .1, .75), (.3, .1, .72))]
        if krone: [kugel(a, b, c, r, krone) for a, b, c, r in ((-.5, 0, .55, .42), (.5, 0, .55, .42), (0, -.05, .9, .5), (0, .1, .5, .45))]
        if wurzel: [rohr([(k * .1, 0, -.75), (k * .35, 0, -.95), (k * b, 0, -1.4 + abs(b) * .35)], .06, wurzel, weich=True, spitz=False) for k in (-1, 1) for b in (.25, .55, .95)]
@w("植物", 14, 10)
def _(): pflanze(0, 0, -.9, 1.3)
@w("树", 14, 8)
def _(): vollbaum()
@w("叶子", 14, 8)
def _(): blatt_gross()
@w("竹子", 14, 8)
def _(): 
    for x, y, h, k in ((-.5, .1, 2.3, 1), (0, -.1, 2.6, -1), (.48, .1, 2.1, 1)): [(zyl(x, y, -1.2 + .42 * i, .12, .4, "gruen"), ring(x, y, -1.0 + .42 * i, .125, .03, "dgruen")) for i in range(int(h / .42))]; [blatt_(x, y - .1, -1.0 + .42 * i, .55, .13, ry=k * m * 50) for i in (2, 4) for m in (1, -1)]
@w("根", 14, 8)
def _(): vollbaum(stamm=G, krone=G, wurzel=R); box(0, .35, -.82, 2.6, .5, .05, "grau", .01)
@w("树枝", 14, 8)
def _(): vollbaum(stamm=G, krone=None, aeste=R)
@w("树皮", 14, 8)
def _():
    vollbaum(-.75, .4, .1, 1.35, stamm=R, krone="#8fb58a", aeste="#9a7a62")
    with T(.85, -.4, -.35, s=.68):
        rot(rund([(0, 1.1), (.5, 1.1), (.52, .2), (.56, -.7), (.62, -1.1), (0, -1.1)]), R); zyl(0, 0, 1.1, .48, .06, "hholz"); [ring(0, 0, 1.14, r, .015, "holz") for r in (.15, .28, .4)]; q = random.Random(4); [rohr([(.555 * math.sin(a), -.555 * math.cos(a), z), (.56 * math.sin(a + .05), -.56 * math.cos(a + .05), z - .17), (.57 * math.sin(a), -.57 * math.cos(a), z - .33)], .03, "#a51c26", weich=True) for a, z in [(q.uniform(-1.3, 1.3), q.uniform(-.5, .95)) for _ in range(22)]]
@w("果实", 14, 8)
def _(): vollbaum(krone=G, stamm=G); [kugel(x, -.45, z, .13, R) for x, z in ((-.55, .5), (-.2, .85), (.25, 1.05), (.55, .6), (.1, .5))]
@w("开花", 14, 10)
def _(): [(stab((x, 0, -.9), (x, 0, z), .035, "gruen"), blatt_(x, 0, -.55, .35, .12, ry=50)) for x, z in ((-.85, -.15), (0, .1), (.9, .35))]; kugel(-.85, 0, 0, .17, "gruen", (1, 1, 1.4)); kugel(0, 0, .28, .22, R, (1, 1, 1.35)); kugel(0, 0, .12, .16, "gruen"); bluete(.9, -.05, .5, 1.25, R, "gelb", 7, rx=80); [pfeil((x, -.1, -.95), (x + .4, -.1, -.95), "gelb", .035, .11) for x in (-.62, .25)]
@w("仙人掌", 14, 10)
def _(): topf(0, 0, -1.0, 1.0); kaktus(0, 0, -.35, .95); bluete(0, -.1, 1.15, .6, "rosa", "gelb", 6, rx=40)
@w("苔藓", 14, 18)
def _(): from_fels(); q = random.Random(3); [kugel(.75 * r_ * math.cos(a), .75 * r_ * math.sin(a) - .05, .42 - .35 * r_ ** 2 + .03, .13, q.choice(("gruen", "#7fbf3f", "dgruen"))) for a, r_ in [(q.uniform(0, 6.28), math.sqrt(q.random())) for _ in range(110)]]
def from_fels(): kugel(0, 0, -.2, 1, "grau", (1.05, .95, .65)); kugel(.8, -.4, -.55, .4, "hgrau", (1.1, 1, .7))
@w("松树", 12, 8)
def _():
    B_ = "#8a5233"; rohr([(0, 0, -1.2), (.06, 0, -.4), (-.02, 0, .4), (.06, 0, 1.15)], .12, B_, weich=True); q = random.Random(3)
    for x, z, r in ((-.72, .02, .42), (.75, .3, .42), (-.5, .72, .38), (.5, 1.02, .36), (.05, 1.38, .4)):
        stab((.02, 0, z - .22), (x * .95, 0, z - .04), .05, B_)
        for i in range(120): a, b = q.uniform(0, 6.283), q.uniform(-.1, 1.35); o = (x + q.uniform(-.28, .28), q.uniform(-.18, .18), z); l = r * q.uniform(.85, 1.2); stab(o, (o[0] + l * math.cos(a) * math.cos(b), o[1] + l * math.sin(a) * math.cos(b), z + l * .85 * math.sin(b)), .022, q.choice(("dgruen", "#2f7d3c", "#3f9a48")), .006)
    [zapfen(x, -.1, z) for x, z in ((-.72, -1.05), (.68, -1.05))]
def zapfen(x, y, z): [[kugel(x + .13 * (1 - abs(i - 1.3) / 3.2) * math.cos(a + i), y + .13 * (1 - abs(i - 1.3) / 3.2) * math.sin(a + i), z - .15 + .1 * i, .07, "#8a5a36") for a in [2 * math.pi * k / 6 for k in range(6)]] for i in range(4)]
def eichblatt(x, y, z, s=1, f="gruen"): 
    p = [(0, -1)]; l = [(.18, -.8), (.42, -.6), (.2, -.42), (.6, -.12), (.26, .06), (.58, .4), (.22, .5), (.3, .85), (0, 1)]; platte([(x + a * s, z + b * s) for a, b in weichform(p + l + [(-a, b) for a, b in l[:-1][::-1]], 6)], .12 * s, f, 0, y, 0, r=.04 * s); stab((x, y - .08 * s, z + .8 * s), (x, y - .08 * s, z - 1.3 * s), .035 * s, "dgruen")
@w("橡树", 14, 8)
def _(): eichblatt(-.35, 0, .1, .95); eichel(.6, -.15, -.35, 1); eichel(.98, -.05, -.1, .8)
def eichel(x, y, z, s): kugel(x, y, z, .24 * s, "#c98a3f", (1, 1, 1.4)); kugel(x, y, z + .2 * s, .29 * s, "#7a4a24", (1, 1, .6)); stab((x, y, z + .3 * s), (x + .04, y, z + .5 * s), .04 * s, "#7a4a24")
@w("柳树", 14, 8)
def _(): stab((0, 0, -1.2), (.05, 0, .55), .15, B, .11); kugel(0, 0, .75, .55, "#7fbf4f", (1.4, 1.1, .75)); q = random.Random(1); [rohr([(r * math.cos(a) * .55, r * math.sin(a) * .5, .95), (r * math.cos(a), r * math.sin(a) * .85, .7), (r * 1.12 * math.cos(a), r * .95 * math.sin(a), .1), (r * 1.13 * math.cos(a), r * .95 * math.sin(a), -.55 - .35 * q.random())], .055, q.choice(("#7fbf4f", "#95cf5f", "gruen")), weich=True) for a, r in [(2 * math.pi * i / 26 + .1, q.uniform(.75, 1.0)) for i in range(26)]]
@w("银杏", 14, 8)
def _(): ginkgo(-.25, 0, .1, 1.0, 8); ginkgo(.75, .15, -.45, .6, -20, "#e8b820")
def ginkgo(x, y, z, s, ry, f="gelb"):
    with T(x, y, z, s=s, ry=ry): 
        p = [(0, -.55)] + [((1.0 + .035 * math.sin(i * 2.2)) * math.sin(a) * 1.0 * (1 - (.38 * math.exp(-(a / .1) ** 2))), -.55 + (1.35 + .035 * math.sin(i * 2.2)) * math.cos(a) * (1 - .38 * math.exp(-(a / .1) ** 2))) for i, a in enumerate([math.radians(68 - 136 * j / 44) for j in range(45)])]; platte(p, .1, f, r=.03); stab((0, 0, -.5), (.12, 0, -1.3), .045, "#c9a020"); [stab((0, -.07, -.45), (.85 * math.sin(a), -.07, -.55 + 1.15 * math.cos(a)), .012, "#d99f10") for a in [math.radians(q) for q in (-55, -38, -20, 20, 38, 55)]]
def bl_f(x, y, z, r, f, n=5, mitte="gelb", kerbe=False, rx=78, staub=0, innen=None):
    """Blüte von vorn mit n runden Blättern."""
    with T(x, y, z, rx=rx - 90): [(kugel(.55 * r * math.sin(a), 0, .55 * r * math.cos(a), .46 * r, f, (.85, .22, 1.05), ry=math.degrees(a)), kerbe and [kugel((.98 * r) * math.sin(a + k * .16), -.0, .98 * r * math.cos(a + k * .16), .13 * r, f, (1, .5, 1)) for k in (-1, 1)]) for a in [2 * math.pi * i / n for i in range(n)]]; kugel(0, -.08 * r, 0, .2 * r, innen or mitte, (1, .6, 1)); staub and [(stab((0, -.1 * r, 0), (.42 * r * math.sin(a), -.2 * r, .42 * r * math.cos(a)), .014 * r, "weiss"), kugel(.43 * r * math.sin(a), -.21 * r, .43 * r * math.cos(a), .045 * r, mitte)) for a in [2 * math.pi * i / staub + .3 for i in range(staub)]]
def zweig(bl, f="dbraun"): rohr([(-1.3, .15, -.8), (-.5, .15, -.35), (.3, .15, .1), (1.2, .15, .75)], .08, f, weich=True); rohr([(-.2, .15, -.15), (-.25, .15, .4), (.0, .15, .85)], .055, f, weich=True); bl()
@w("樱花", 14, 8)
def _(): zweig(lambda: ([bl_f(x, -.1, z, r, "#ffb7d2", 5, "gelb", True, staub=8, innen=R) for x, z, r in ((-.55, .15, .5), (.25, -.15, .55), (.75, .55, .42), (.0, .95, .38))]))
@w("梅花", 14, 8)
def _(): zweig(lambda: ([bl_f(x, -.1, z, r, R, 5, "gelb", False, staub=9) for x, z, r in ((-.6, -.05, .42), (.2, .25, .48), (.9, .45, .36), (.0, .95, .32))], [kugel(x, 0, z, .12, R) for x, z in ((-1.05, -.5), (.6, .15), (1.25, .85))]), "schwarz")
@w("荷花", 14, 18)
def _(): zyl(0, .1, -.75, 1.25, .07, "gruen"); zyl(-.95, .6, -.7, .6, .06, "dgruen"); [[kugel(r * math.cos(a + o), r * math.sin(a + o), z, .5, f, (.42, .16, 1), rz=math.degrees(a + o) + 90, rx=k) for a in [2 * math.pi * i / n for i in range(n)]] for r, z, n, k, o, f in ((.62, -.35, 9, 48, 0, "#ff8fb8"), (.42, -.15, 8, 26, .35, "#ffa9c9"), (.22, -.02, 6, 10, 0, "#ffc7dc"))]; zyl(0, 0, -.1, .2, .3, "gelb", r2=.24)
@w("菊花", 14, 8)
def _(): stab((0, .1, .2), (.05, .1, -1.3), .05, "gruen"); [blatt_(.05, .1, -.75, .5, .18, ry=k * 60) for k in (-1, 1)]; [[stab((.12 * math.sin(a + o), -.05 - .12 * j, .35 + .12 * math.cos(a + o)), (l * math.sin(a + o), -.05 - .16 * j, .35 + l * math.cos(a + o)), .055, f, .075) for a in [2 * math.pi * i / n for i in range(n)]] for j, (l, n, o, f) in enumerate(((.92, 24, 0, "gelb"), (.72, 20, .15, "#ffb820"), (.5, 16, 0, "gelb"), (.3, 10, .2, "#ffb820")))]; kugel(0, -.55, .35, .13, "orange")
@w("牡丹", 14, 10)
def _(): stab((0, .2, 0), (.05, .2, -1.25), .055, "gruen"); [blatt_(.05, .2, -.7, .6, .25, ry=k * 62) for k in (-1, 1)]; [[kugel(r * math.sin(a + o), y, .3 + r * math.cos(a + o), s, f, (1, .35, 1), ry=math.degrees(a + o)) for a in [2 * math.pi * i / n for i in range(n)]] for r, y, s, n, o, f in ((.62, .1, .36, 9, 0, "#e8336d"), (.45, -.1, .32, 8, .4, "#f04f86"), (.28, -.28, .26, 6, 0, "#ff74a3"), (.12, -.42, .18, 4, .5, "#ff9dbf"))]; kugel(0, -.55, .3, .1, "gelb")
@w("向日葵", 14, 8)
def _(): stab((0, .1, .2), (.0, .1, -1.35), .065, "gruen"); [blatt_(0, .1, -.8, .65, .26, ry=k * 60) for k in (-1, 1)]; [[kugel(r * math.sin(a + o), y, .4 + r * math.cos(a + o), .28, f, (.42, .15, 1.15), ry=math.degrees(a + o)) for a in [2 * math.pi * i / 18 for i in range(18)]] for r, y, o, f in ((.68, .02, 0, "#ffb01f"), (.62, -.05, .17, "gelb"))]; kugel(0, -.08, .4, .5, "#6b3f1f", (1, .3, 1)); [kugel(.075 * math.sqrt(i) * math.cos(2.4 * i), -.225 + .0025 * i, .4 + .075 * math.sqrt(i) * math.sin(2.4 * i), .032, "#3f2412") for i in range(36)]
@w("兰花", 14, 8)
def _(): topf(-.35, .1, -1.2, .6); rohr([(-.35, .1, -.8), (-.45, .1, .2), (-.1, .1, .95), (.75, .1, 1.0)], .04, "gruen", weich=True); [blatt_(-.35, .1, -.78, .75, .17, ry=a) for a in (60, -55, 25)]; [orchidee(x, -.05, z, s) for x, z, s in ((-.25, .55, .5), (.3, .75, .48), (.85, .7, .42))]
def orchidee(x, y, z, s, f="#c77be0"):
    with T(x, y, z, s=s): [kugel(.55 * math.sin(a), .05, .55 * math.cos(a), .4, "#d99bec", (.62, .2, 1.1), ry=math.degrees(a)) for a in (0, 2.25, -2.25)]; [kugel(k * .52, -.02, .1, .46, f, (1.05, .2, .9)) for k in (-1, 1)]; kugel(0, -.18, -.2, .2, R, (1, .8, 1.2)); kugel(0, -.25, .02, .1, "gelb")
