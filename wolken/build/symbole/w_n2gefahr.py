from w_n1hilfe import *
from w_p4winter import schneeberg, tanne, muetze2
from w_p3wasser import fl
from w_g2innen import schildw
from mehr import *
def warn(x=0, y=0, z=0, s=1, fn=None):
    p = [(-1.1, -.85), (1.1, -.85), (0, 1.05)]
    with T(x, y, z, s=s): platte(p, .14, R, r=.12); platte([(a * .74, b * .74 - .07) for a, b in p], .08, "weiss", 0, -.09, 0, r=.05); fn() if fn else (box(0, -.17, .06, .17, .08, .62, "schwarz", .05), kugel(0, -.17, -.48, .12, "schwarz", (1, .5, 1)))
@w("危险", 14, 8, 1)
def _(): warn()
@w("雪崩", 12, 10)
def _():
    platte([(-1.9, -.9), (1.9, -.9), (1.9, -.75), (-1.0, 1.6), (-1.35, 1.75), (-1.9, 1.2)], 1.1, "#7d879f", 0, .3, 0, r=.05); q = random.Random(4); d = Vector((2.9, 0, -2.35)).normalized()
    for i in range(70): t = q.random() ** .8; r_ = .1 + .3 * t * q.uniform(.7, 1.1); kugel(-1.2 + 2.1 * t + q.uniform(-.08, .08), -.15 + q.uniform(-.35, .3), 1.72 - 1.75 * t + q.uniform(-.1, .35 * t + .05), r_, q.choice(("#e9eff8", "#dbe4f2", "#cbd8ec")))
    figur(1.65, -.55, -.95, .55, hemd=R, mund="schrei", **LAUF)
@w("救援", 14, 10, 1)
def _(): ring_r(-.0, 0, .0, 1.0); hand(-.85, -.3, -.75, rx=0, ry=40, s=.7, aermel=R); hand(.9, -.3, .75, ry=-140, s=.7) 
def ring_r(x, y, z, s=1, f2="weiss"):
    with T(x, y, z, s=s): [haut(lambda u, v, i=i: ((.78 + .24 * math.cos(6.283 * v)) * math.cos(math.pi / 4 * (i + u)), .24 * math.sin(6.283 * v), (.78 + .24 * math.cos(6.283 * v)) * math.sin(math.pi / 4 * (i + u))), R if i % 2 else f2, 10, 24, .02) for i in range(8)]
def retter(x=0, y=0, z=0, s=1, rz=0, **k):
    with T(x, y, z, s=s, rz=rz): mensch(0, 0, 0, **{**dict(hemd=R, hose="dgrau"), **MANN, **k}); bauhelm_(0, 0, 1.72); plus(.0, -.31, 1.0, .2, "weiss")
def bauhelm_(x, y, z): from w_s5sehenswertes import bauhelm; bauhelm(x, y, z, .41, "gelb")
@w("救援队", 14, 12)
def _(): [retter(x, .1, 0, 1, li=(-.42, -.05, .55), re=(.42, -.05, .55)) for x in (-1.1, 1.1)]; box(0, .1, .55, 1.5, .55, .1, "orange", .04); liegt_(.0, .05, .8, .62, hemd="hblau", augen="zu")
@w("登山鞋", 24, 18)
def _():
    for x, y in ((-.15, -.5), (.3, .55)):
        with T(x, y, 0, rz=8): bergschuh()
def bergschuh(f="#a5673f"):
    """Runder Bergstiefel aus einem Guss, Spitze links."""
    from modell import Schuh, guss
    with T(rz=180):
        st = Schuh([(-.8, 0, .22), (-.785, .16, .38), (-.68, .3, .56), (-.4, .33, .66), (-.05, .32, .6), (.3, .35, .5), (.62, .37, .45), (.88, .3, .38), (1.02, .14, .24), (1.05, 0, .1)], -.45)
        guss(lambda: (st.huelle(f), rot([(0, -.42), (.34, -.42), (.34, -.05), (.335, .35), (.36, .78), (0, .78)], f, -.36, 0, 0), stab((-.28, 0, .05), (.14, 0, -.12), .27, f, .22)), f, .025, 14)
        st.sohle("#2b2a35", .16, auf=.045); rohr([(-.36 + .35 * math.cos(t), .35 * math.sin(t), .8) for t in [6.2832 * i / 36 for i in range(36)]], .085, "#4a4754", True); zyl(-.36, 0, .8, .3, .06, "#2b2430")
        for (x, z), w_ in zip(((.3, .06), (.17, .14), (.06, .24), (.0, .39), (-.01, .55)), (62, 55, 38, 14, 4)):
            n = (math.cos(math.radians(w_)), math.sin(math.radians(w_))); rohr([(x + n[0] * d, y, z + n[1] * d) for y, d in ((-.23, -.12), (-.12, .0), (0, .03), (.12, .0), (.23, -.12))], .036, R, weich=True)
def schuhe(f="#a5673f"):
    p = weichform([(-1.1, -.45), (-1.1, -.1), (-.8, .1), (-.2, .25), (.05, .85), (.7, .85), (.75, .1), (.8, -.45)], 6); platte(p, .75, f, r=.2); platte(weichform([(-1.2, -.7), (.88, -.7), (.88, -.42), (-1.2, -.42)], 4), .85, "schwarz", r=.05); [box(-1.0 + .3 * i, 0, -.74, .16, .86, .12, "schwarz", .03) for i in range(7)]; zyl(.38, 0, .88, .36, .16, "dgrau"); [stab((-.6 + .15 * i, -.2, .2 + .15 * i), (-.6 + .15 * i, .2, .24 + .15 * i), .04, R) for i in range(5)]
@w("冻伤", 14, 8)
def _(): handd(grund="#ffd98a"); [kugel(-.36 + (0, .2, .42, .7)[i] * 1.0 - .02, -.02, (1.02, 1.2, 1.14, .92)[i], .13, "#1fc4ea", (1, 1, 1.4)) for i in range(4)]; flocke(.95, -.1, .5, .42)
def flocke(x, y, z, r, f="hblau"): [(stab((x - r * math.cos(a), y, z - r * math.sin(a)), (x + r * math.cos(a), y, z + r * math.sin(a)), r * .09, f), [stab((x + k * r * .6 * math.cos(a), y, z + k * r * .6 * math.sin(a)), (x + k * r * .88 * math.cos(a + m * .35), y, z + k * r * .88 * math.sin(a + m * .35)), r * .07, f) for k in (-1, 1) for m in (-1, 1)]) for a in (math.pi / 2, math.pi / 6, -math.pi / 6)]
def fels(x, y, z, r, f="grau", seed=1): q = random.Random(seed); platte([(r * k * math.cos(a), r * k * math.sin(a)) for a, k in [(2 * math.pi * i / 8, q.uniform(.78, 1.08)) for i in range(8)]], r * 1.2, f, x, y, z, r=r * .25)
@w("落石", 14, 10, 1)
def _():
    from runde3 import brocken
    platte(kurve_([(-1.55, -1.0), (-.05, -1.0), (-.12, -.82), (-.4, -.45), (-.55, .0), (-.72, .5), (-.82, .95), (-1.05, 1.25), (-1.35, 1.3), (-1.55, 1.15)]), .9, "#a07f5c", 0, .2, 0, r=.16); [brocken(x, -.1, z, r, seed=i + 1) for i, (x, z, r) in enumerate(((-.3, .95, .27), (.25, .25, .37), (.62, -.68, .31)))]; pfeil((.8, -.1, 1.15), (1.3, -.1, -.1), R, .07, .22)
def kurve_(p):
    from modell import kurve
    return kurve(p + [p[0]], 6)[:-1]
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
@w("沉船", 12, 10)
def _():
    from w_u6schiff import dampfer
    with T(.45, .1, .1, ry=-38, s=.78): dampfer(R)
    box(0, 0, -.75, 3.8, 1.9, 1.3, "#2f86d8", .06); [rohr([(.15 + r * math.cos(t), .0 + .6 * r * math.sin(t), -.09) for t in [2 * math.pi * i / 30 for i in range(30)]], .025, "#bfe0f7", zu=True) for r in (1.1, 1.4)]
@w("求救", 12, 12, 1)
def _():
    box(0, 0, -.35, 3.2, 1.7, .7, "#2f86d8", .06); mensch(-.45, 0, -.85, hemd="gelb", mund="schrei", brauen="sorge", li=(-.62, -.1, 2.0), re=(.62, -.1, 2.0), **MANN); ring(-.45, 0, .01, .45, .025, "#bfe0f7", "z")
    sprech(.95, 0, 1.55, 1.25, .68, "weiss", -1); text("SOS", .5, R, .95, -.1, 1.55, d=.02)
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
@w("丢", 10, 8, 1)
def _():
    mensch(.7, 0, 0, hemd="grau", hose="dgrau", bein=((0, -.2), (0, .2)), rz=62, mund="lach", **MANN)
    with T(-.75, -.2, .28, ry=-22, s=1.35): box(0, 0, 0, .62, .2, .42, R, .07); box(.22, -.1, 0, .22, .06, .14, "gold", .03); box(-.05, .02, .22, .5, .04, .2, "#7fbf7a", .01)
    [zyl(x, -.35, .03, .1, .04, "gold") for x in (-1.35, -.25)]
def geldb(x, y, z): box(x, y, z, .62, .2, .42, R, .07); box(x + .22, y - .1, z, .22, .06, .14, "gold", .03); text("?", .55, "gelb", x, y, z + .62, d=.04)
@w("逃跑", 12, 8)
def _():
    [feuer(x, y, 0, s_) for x, y, s_ in ((-1.15, .1, 2.0), (-.6, -.15, 1.2), (-1.65, -.1, 1.2))]; figur(.65, 0, 0, 1.1, hemd=R, **{**LAUF, "mund": "schrei", "brauen": "sorge", "blick": 48})
@w("避难所", 16, 8, 1)
def _():
    with blass(): haus(0, .3, 0, 1.15)
    box(0, .5, -.72, 3.0, 1.2, 1.45, "erde", .02); [box(k * 1.25, -.35, -.72, .5, .8, 1.45, "erde", .02) for k in (-1, 1)]; box(0, -.35, -1.4, 2.0, .8, .12, "erde", .02)
    box(0, -.12, -.7, 2.05, .06, 1.3, R); box(0, -.4, -1.31, 2.05, .66, .06, "#ff8a8e"); box(0, -.4, -.06, 2.1, .7, .12, "dgrau", .02)
    [mensch(x, -.45, -1.28, s=.5, hemd=h, mund="lach", **t) for x, h, t in ((-.6, "blau", MANN), (-.1, "gelb", FRAU))]; schildw(.6, -.3, -.65, .3, "gruen")
@w("紧急", 14, 8, 1)
def _():
    uhr(-.2, 0, 0, 1.1, 11.92, 11, R); box(1.3, -.1, .25, .26, .26, 1.05, R, .1); kugel(1.3, -.1, -.6, .18, R)
@w("安全", 14, 8, 1)
def _(): from_sch()
def from_sch(): 
    p = weichform([(-1, .95), (-.5, .9), (0, 1.12), (.5, .9), (1, .95), (.95, -.1), (.6, -.75), (0, -1.15), (-.6, -.75), (-.95, -.1)], 5); platte(p, .2, "weiss", r=.06); platte([(a * .82, b * .82) for a, b in p], .1, "gruen", 0, -.12, 0, r=.03); rohr([(-.4, -.24, .05), (-.1, -.24, -.28), (.45, -.24, .4)], .1, "weiss")
