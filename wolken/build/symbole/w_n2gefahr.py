from w_n1hilfe import *
from w_p4winter import schneeberg, tanne, muetze2
from w_p3wasser import fl
from w_g2innen import schildw
def warn(x=0, y=0, z=0, s=1, fn=None):
    p = [(-1.1, -.85), (1.1, -.85), (0, 1.05)]
    with T(x, y, z, s=s): platte(p, .14, R, r=.12); platte([(a * .74, b * .74 - .07) for a, b in p], .08, "weiss", 0, -.09, 0, r=.05); fn() if fn else (box(0, -.17, .06, .17, .08, .62, "schwarz", .05), kugel(0, -.17, -.48, .12, "schwarz", (1, .5, 1)))
@w("危险", 14, 8, 1)
def _(): warn()
@w("雪崩", 14, 12)
def _(): 
    platte([(-1.6, -.8), (1.5, -.8), (-1.0, 1.4)], 1.0, "#8d95a8", 0, .2, 0, r=.05); q = random.Random(4); [kugel(-.85 + 1.9 * t + q.uniform(-.1, .1), -.35 + q.uniform(-.2, .2), 1.15 - 1.75 * t + q.uniform(-.05, .2), .16 + .22 * t * q.uniform(.6, 1.1), "weiss") for t in [i / 38 for i in range(39)]]; pfeil((-.05, -.8, 1.35), (1.25, -.8, .15), R, .07, .22)
@w("救援", 14, 10, 1)
def _(): ring_r(-.0, 0, .0, 1.0); hand(-.85, -.3, -.75, rx=0, ry=40, s=.7, aermel=R); hand(.9, -.3, .75, ry=-140, s=.7) 
def ring_r(x, y, z, s=1, f2="weiss"):
    with T(x, y, z, s=s): [haut(lambda u, v, i=i: ((.78 + .24 * math.cos(6.283 * v)) * math.cos(math.pi / 4 * (i + u)), .24 * math.sin(6.283 * v), (.78 + .24 * math.cos(6.283 * v)) * math.sin(math.pi / 4 * (i + u))), R if i % 2 else f2, 10, 24, .02) for i in range(8)]
def retter(x=0, y=0, z=0, s=1, rz=0, **k):
    with T(x, y, z, s=s, rz=rz): mensch(0, 0, 0, **{**dict(hemd=R, hose="dgrau"), **MANN, **k}); bauhelm_(0, 0, 1.72); plus(.0, -.31, 1.0, .2, "weiss")
def bauhelm_(x, y, z): from w_s5sehenswertes import bauhelm; bauhelm(x, y, z, .41, "gelb")
@w("救援队", 14, 12)
def _(): [retter(x, .1, 0, 1, li=(-.42, -.05, .55), re=(.42, -.05, .55)) for x in (-1.1, 1.1)]; box(0, .1, .55, 1.5, .55, .1, "orange", .04); liegt_(.0, .05, .8, .62, hemd="hblau", augen="zu")
@w("登山鞋", 20, 12)
def _(): schuhe()
def schuhe(f="#a5673f"):
    p = weichform([(-1.1, -.45), (-1.1, -.1), (-.8, .1), (-.2, .25), (.05, .85), (.7, .85), (.75, .1), (.8, -.45)], 6); platte(p, .75, f, r=.2); platte(weichform([(-1.2, -.7), (.88, -.7), (.88, -.42), (-1.2, -.42)], 4), .85, "schwarz", r=.05); [box(-1.0 + .3 * i, 0, -.74, .16, .86, .12, "schwarz", .03) for i in range(7)]; zyl(.38, 0, .88, .36, .16, "dgrau"); [stab((-.6 + .15 * i, -.2, .2 + .15 * i), (-.6 + .15 * i, .2, .24 + .15 * i), .04, R) for i in range(5)]
@w("冻伤", 14, 8)
def _(): handd(grund="#ffd98a"); [kugel(-.36 + (0, .2, .42, .7)[i] * 1.0 - .02, -.02, (1.02, 1.2, 1.14, .92)[i], .13, "#4a7fd6", (1, 1, 1.4)) for i in range(4)]; flocke(.95, -.1, .5, .42)
def flocke(x, y, z, r, f="hblau"): [(stab((x - r * math.cos(a), y, z - r * math.sin(a)), (x + r * math.cos(a), y, z + r * math.sin(a)), r * .09, f), [stab((x + k * r * .6 * math.cos(a), y, z + k * r * .6 * math.sin(a)), (x + k * r * .88 * math.cos(a + m * .35), y, z + k * r * .88 * math.sin(a + m * .35)), r * .07, f) for k in (-1, 1) for m in (-1, 1)]) for a in (math.pi / 2, math.pi / 6, -math.pi / 6)]
def fels(x, y, z, r, f="grau", seed=1): q = random.Random(seed); platte([(r * k * math.cos(a), r * k * math.sin(a)) for a, k in [(2 * math.pi * i / 8, q.uniform(.78, 1.08)) for i in range(8)]], r * 1.2, f, x, y, z, r=r * .25)
@w("落石", 14, 10, 1)
def _(): platte([(-1.5, -1.0), (-.2, -1.0), (-.5, -.2), (-.75, .1), (-.9, 1.3), (-1.5, 1.3)], .9, "#9a9fae", 0, .2, 0, r=.08); [fels(x, -.1, z, r, R, i) for i, (x, z, r) in enumerate(((-.25, .75, .24), (.3, .2, .32), (.75, -.65, .26)))]; pfeil((.55, -.1, 1.15), (1.15, -.1, -.1), "gelb", .06, .2)
@w("山路", 14, 16)
def _(): schneeberg(0, .4, -.9, 1.25); rohr([(.5, -1.15, -.82), (-.55, -.85, -.55), (.35, -.62, -.18), (-.25, -.35, .15), (.1, -.15, .42)], .075, R, weich=True)
@w("溺水", 14, 10)
def _(): fl(3.0, 1.4); kopf(0, 0, .28, .42, mund="o", augen="weit"); [(stab((k * .55, 0, .0), (k * .8, 0, .85), .1, R), kugel(k * .82, 0, .95, .14, "haut")) for k in (-1, 1)]; [ring(0, 0, .05, r, .03, "weiss") for r in (.6, .95)]
@w("救生圈", 14, 8)
def _(): ring_r(0, 0, 0, 1.2); [rohr([(1.22 * math.cos(a), -.05, 1.22 * math.sin(a)), (1.4 * math.cos(a + .39), -.05, 1.4 * math.sin(a + .39)), (1.22 * math.cos(a + .78), -.05, 1.22 * math.sin(a + .78))], .035, "holz", weich=True) for a in [math.pi / 4 * i for i in range(8)]]
@w("救生员", 14, 10)
def _(): mensch(0, 0, 0, hemd=R, hose=R, haut_="haut", li=(-.62, -.15, .75), re=(.35, -.42, 1.5), **MANN); plus(0, -.31, 1.0, .26, "weiss"); ring_r(-.72, -.2, .55, .42); from_pf(.12, -.42, 1.45)
def from_pf(x, y, z): kugel(x, y, z, .06, "gelb", (1.4, .8, 1))
@w("救生艇", 18, 16)
def _(): fl(3.2, 1.7); haut(lambda u, v: ((1.15 + .24 * math.cos(6.283 * v)) * math.cos(6.283 * u) * 1.05, (.55 + .24 * math.cos(6.283 * v)) * math.sin(6.283 * u), .22 + .24 * math.sin(6.283 * v)), "orange", 60, 20, .03); box(0, 0, .12, 1.8, .7, .1, "dgrau", .05); [mensch(x, 0, .1, s=.6, sitzt=False, hemd=f, **t) for x, f, t in ((-.55, R, MANN), (.05, "gelb", FRAU), (.6, "blau", OPA))]
@w("沉船", 14, 10)
def _(): 
    from w_u6schiff import dampfer
    with T(.1, .1, .15, ry=38, s=.62): dampfer(R)
    fl(3.4, 1.6); [ring(.25, -.2, .06, r, .03, "weiss") for r in (.75, 1.1)]
@w("求救", 14, 10, 1)
def _(): fl(2.6, 1.2); rot(rund([(0, .3), (.75, .22), (1.0, 0), (0, 0)]), "#f5d690", 0, 0, 0); mensch(-.1, 0, .25, s=.9, hemd="blau", mund="schrei", li=(-.65, -.1, 1.85), re=(.65, -.1, 1.85), **MANN); box(1.2, 0, 1.95, 1.0, .1, .5, R, .05); text("SOS", .36, "weiss", 1.2, -.07, 1.95, d=.02)
@w("漩涡", 20, 34)
def _(): haut(lambda u, v: ((.1 + 1.3 * v) * math.cos(6.283 * u), (.1 + 1.3 * v) * math.sin(6.283 * u), -.95 * (1 - v) ** 2.2), "#2f9be0", 60, 24, .06); [rohr([((.12 + 1.15 * t) * math.cos(o + 7 * t), (.12 + 1.15 * t) * math.sin(o + 7 * t), -.95 * (1 - (.02 + 1.15 * t) / 1.3) ** 2.2 + .05) for t in [i / 24 for i in range(25)]], .04, "weiss") for o in (0, 2.1, 4.2)]
@w("车祸", 20, 14)
def _(): auto(-1.35, 0, 0, .9, f=R); auto(1.35, 0, 0, .9, rz=180, f="blau"); knall(0, -.55, .95, .62)
def knall(x, y, z, s, f="gelb"): p = [((1 if i % 2 == 0 else .55) * s * math.sin(math.pi * i / 9), (1 if i % 2 == 0 else .55) * s * math.cos(math.pi * i / 9)) for i in range(18)]; platte(p, .12, f, x, y, z, r=.01); platte([(a * .55, b * .55) for a, b in p], .1, "orange", x, y - .08, z, r=.01)
@w("爆炸", 14, 8)
def _(): knall(0, 0, 0, 1.3, R); platte([((.8 if i % 2 == 0 else .45) * math.sin(math.pi * i / 9 + .17), (.8 if i % 2 == 0 else .45) * math.cos(math.pi * i / 9 + .17)) for i in range(18)], .1, "gelb", 0, -.17, 0, r=.01)
@w("事故", 14, 12, 1)
def _(): auto(.35, .4, -.95, .8, f="grau"); warn(-.75, -.45, -.4, .62)
@w("失踪", 14, 8, 1)
def _(): box(0, 0, 0, 1.8, .06, 2.4, "weiss", .03); text("VERMISST", .27, R, 0, -.05, .92, d=.02); box(0, -.02, .1, 1.1, .05, 1.15, "hblau", .02); kopf(0, -.2, .1, .4, **FRAU); [stab((-.6, -.04, -.72 - .2 * i), (.6 - .3 * i, -.04, -.72 - .2 * i), .03, "grau") for i in range(2)]
@w("丢", 14, 10, 1)
def _(): mensch(-.55, 0, 0, hemd="grau", hose="dgrau", bein=((0, -.18), (0, .18)), rz=-60, mund="gerade", **MANN); geldb(.75, -.3, .2)
def geldb(x, y, z): box(x, y, z, .62, .2, .42, R, .07); box(x + .22, y - .1, z, .22, .06, .14, "gold", .03); text("?", .55, "gelb", x, y, z + .62, d=.04)
@w("逃跑", 14, 10)
def _(): figur(.45, 0, 0, hemd=R, **LAUF); feuer(-.95, 0, 0, 1.5)
@w("避难所", 16, 14, 1)
def _(): haus(0, 0, -.8, 1.0, dach=R, wand="hgrau", schorn="hgrau"); schildw(.85, -.75, -.35, .42)
@w("紧急", 14, 8, 1)
def _(): uhr(-.15, 0, 0, 1.0, 12, 1, R); box(1.15, -.1, .2, .24, .24, .95, R, .1); kugel(1.15, -.1, -.6, .16, R)
@w("安全", 14, 8, 1)
def _(): from_sch()
def from_sch(): 
    p = weichform([(-1, .95), (-.5, .9), (0, 1.12), (.5, .9), (1, .95), (.95, -.1), (.6, -.75), (0, -1.15), (-.6, -.75), (-.95, -.1)], 5); platte(p, .2, "weiss", r=.06); platte([(a * .82, b * .82) for a, b in p], .1, "gruen", 0, -.12, 0, r=.03); rohr([(-.4, -.24, .05), (-.1, -.24, -.28), (.45, -.24, .4)], .1, "weiss")
