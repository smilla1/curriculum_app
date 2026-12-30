from leute import *
from w_m7kleidung import oberteil, hose, T_, knoepfe, kragen
from modell import Schuh, HALB, socke, stiefel, pumps
R = "rot"
def grau(*a, **k):
    with blass(): mensch(*a, **k)
def brille(glas, f, dick=.07, y=0):
    for k in (-1, 1): kugel(k * .52, y, 0, .4, glas, (1, .16, .95)); ring(k * .52, y, 0, .41, dick, f, "y"); rohr([(k * .93, y, .1), (k * 1.02, y + .15, .1), (k * 1.02, y + 1.0, .1), (k * 1.02, y + 1.25, -.12)], dick * .85, f, weich=True)
    rohr([(-.13, y, .08), (0, y - .02, .16), (.13, y, .08)], dick, f, weich=True)
@w("帽子", 16, 12)
def _(): rot(rund([(0, .85), (.5, .85), (.62, .7), (.68, .02), (1.15, .0), (1.2, -.05), (1.15, -.1), (0, -.1)]), R); zyl(0, 0, .13, .7, .22, "dblau")
@w("眼镜", 22, 14)
def _(): brille("klar", R)
@w("太阳镜", 22, 14)
def _(): brille("#23232e", R); [stab((k * .52 - .15, -.09, -.02), (k * .52 + .0, -.09, .2), .03, "weiss") for k in (-1, 1)]
@w("手表", 16, 8)
def _(): platte([(-.26, -1.25), (.26, -1.25), (.32, 0), (.26, 1.25), (-.26, 1.25), (-.32, 0)], .1, R, 0, .08, 0, r=.04); zyl(0, 0, 0, .52, .22, "metall", "y"); zyl(0, -.1, 0, .44, .06, "weiss", "y"); stab((0, -.16, 0), (0, -.16, .3), .03, "schwarz"); stab((0, -.16, 0), (.2, -.16, .1), .03, "schwarz"); [box(.37 * math.sin(a), -.14, .37 * math.cos(a), .04, .02, .07, "dgrau", .005, ry=math.degrees(a)) for a in [math.pi / 2 * i for i in range(4)]]; zyl(.56, 0, 0, .07, .1, "metall", "x"); [box(0, .0, -.75 - .17 * i, .07, .1, .07, "dbraun", .02) for i in range(3)]
def tasche(f, dk, leder=False):
    platte([(-.95, -.7), (.95, -.7), (.75, .45), (-.75, .45)], .5, f, r=.1); rohr([(-.42, -.1, .4), (-.38, -.1, 1.0), (0, -.1, 1.2), (.38, -.1, 1.0), (.42, -.1, .4)], .07, dk, weich=True)
@w("包", 20, 12)
def _(): tasche(R, "#c4232d"); box(0, -.27, .3, .32, .06, .2, "gold", .04)
@w("皮包", 20, 12)
def _():
    tasche("#8a4b24", "#5e3014"); platte([(-.78, .5), (.78, .5), (.82, .1), (0, -.2), (-.82, .1)], .1, "#a45c2e", 0, -.3, 0, r=.04); zyl(0, -.37, -.05, .09, .06, "gold", "y"); [box(k * .42, -.1, .42, .14, .18, .1, "gold", .03) for k in (-1, 1)]
    [stab((a, -.36, b), (a + .055 * c, -.36, b + .055 * d_), .012, "gelb") for k in (-1, 1) for i in range(6) for a, b, c, d_ in ((k * (.72 - .12 * i), .06 - .052 * i, -k, -.4),)]
@w("围巾", 12, 6)
def _():
    with blass(): kopf(0, 0, 1.0, .85); rot(rund([(0, -1.5), (1.05, -1.5), (1.02, -.7), (.75, -.25), (.35, -.02), (.3, .3), (0, .3)]), "grau")
    haut(lambda u, v: (lambda a: ((.66 + .13 * math.sin(math.pi * v)) * math.sin(a), -(.66 + .13 * math.sin(math.pi * v)) * math.cos(a) - .08, -.22 + .52 * v + .07 * math.cos(a) - .1 * math.cos(a) * (1 - v)))(u * 2 * math.pi), R, 48, 10, .14)
    leib = [(-1.6, 1.06), (-.7, 1.02), (-.45, .92), (-.25, .76), (-.02, .45), (.2, .3)]  # Umriss des Körpers, damit der Schal aufliegt
    rad_ = lambda z: next(a[1] + (b[1] - a[1]) * (z - a[0]) / (b[0] - a[0]) for a, b in zip(leib, leib[1:]) if z <= b[0])
    for x, l, dy, k in ((-.22, 1.3, .16, -.1), (.2, 1.02, .24, .12)):
        bahn = lambda von, bis, auf, f, d: haut(lambda u, v: (lambda X, Z: (X, -max(math.sqrt(max(0, rad_(Z) ** 2 - X * X)) + dy, .86 + dy * .3) - auf, Z))(x + k * (von + (bis - von) * v) + (u - .5) * .44, -(von + (bis - von) * v) * l), f, 12, 24, d)
        bahn(0, 1, 0, R, .1); bahn(.72, .79, .05, "weiss", .04); bahn(.87, .94, .05, "weiss", .04)
    kugel(0, -.98, .02, .25, R, (1.1, .75, .95))
@w("手套", 14, 6)
def _():
    for k in (-1, 1):
        with T(k * .62, 0, 0, ry=k * 8):
            box(0, 0, 0, .62, .3, .6, R, .13); [stab((-.22 + .147 * i, 0, .2), (-.25 + .167 * i, 0, (.55, .68, .66, .5)[i]), .095, R) for i in range(4)]; stab((-k * .2, 0, -.15), (-k * .5, 0, .2), .11, R); box(0, 0, -.42, .56, .34, .26, "weiss", .07)
@w("腰带", 16, 24)
def _(): tuch(lambda u, v: (1.1 * math.cos(u * 6.283), .72 * math.sin(u * 6.283), (v - .5) * .34), "#8a4b24", 80, 6, .06); [box(k * .23, -.76, 0, .07, .08, .5, "gold", .03) for k in (-1, 1)]; [box(0, -.76, k * .22, .5, .08, .07, "gold", .03) for k in (-1, 1)]; stab((-.2, -.8, 0), (.2, -.8, 0), .03, "gold"); [kugel(.42 + .16 * i, -.7 + .04 * i, 0, .035, "schwarz") for i in range(3)]
def kette(n, rx, rz, z0, f, r, y=0): [kugel(rx * math.sin(a), y, z0 - rz * math.cos(a), r, f) for a in [-2.55 + 5.1 * i / (n - 1) for i in range(n)]]
@w("项链", 12, 8)
def _(): kette(34, .8, .95, 0, "gold", .06); herz(0, -.02, -1.25, .34, R)
@w("戒指", 24, 12)
def _(): ring(0, 0, 0, .62, .1, "gold", "y"); zyl(0, 0, .68, .14, .14, "gold"); rot([(0, 0), (.32, .3), (.2, .44), (0, .44)], "#ff3b4a", 0, 0, .72, n=8, ecken=True)
@w("耳环", 14, 6)
def _():
    for k in (-1, 1): ring(k * .5, 0, .62, .15, .03, "gold", "y"); kugel(k * .5, 0, .38, .09, "gold"); rot(rund([(0, .5), (.08, .35), (.26, .0), (.2, -.2), (0, -.3)]), R, k * .5, 0, -.18)
@w("手链", 16, 26)
def _(): [kugel(.95 * math.cos(a), .72 * math.sin(a), 0, .13, R if i % 3 == 0 else "gold") for i, a in enumerate([2 * math.pi * i / 24 for i in range(24)])]; herz(0, -.8, -.38, .22, R)
@w("钱包", 18, 20)
def _():
    box(0, 0, 0, 1.7, .22, 1.05, R, .08, rx=0); box(.62, -.12, .0, .5, .1, .32, "#c4232d", .05); zyl(.52, -.18, 0, .07, .05, "gold", "y"); [box(-.15 + .1 * i, .02 + .05 * i, .55 + .08 * i, 1.1, .03, .5, f, .01, ry=4 * i) for i, f in enumerate(("gruen", "#7fd08f"))]; stab((-.8, -.12, .42), (.8, -.12, .42), .015, "weiss")
@w("背包", 20, 10)
def _():
    box(0, 0, 0, 1.2, .65, 1.45, R, .26); box(0, -.36, -.3, .95, .25, .65, "#ff6a6e", .11); stab((-.36, -.5, -.1), (.36, -.5, -.1), .025, "gelb"); rohr([(-.45, -.34, .35), (-.3, -.35, .52), (.3, -.35, .52), (.45, -.34, .35)], .025, "gelb", weich=True); rohr([(-.18, 0, .7), (-.15, 0, .92), (.15, 0, .92), (.18, 0, .7)], .05, "dblau", weich=True); [rohr([(k * .4, .3, .65), (k * .62, .6, .4), (k * .62, .6, -.2), (k * .45, .3, -.6)], .08, "dblau", weich=True) for k in (-1, 1)]
SOHLE = [(-.82, -.42), (.85, -.42), (.95, -.36), (.95, -.27), (-.86, -.27)]
def halb(f, sohle, hoch=.42, absatz=0): 
    platte([(-.82, -.28), (.9, -.28), (.95, -.12), (.8, .04), (.45, .12), (.12, .22), (-.12, hoch), (-.72, hoch), (-.86, .1)], .56, f, r=.13); platte(SOHLE, .62, sohle, r=.05); absatz and box(-.6, 0, -.5, .5, .6, .2, sohle, .04)
    kugel(-.42, 0, hoch - .02, .3, "#3a2a2a", (1, .72, .18))
def schnuere(n=3, f="weiss", x=.02, z=.35, d=(.13, -.075)): [stab((x + d[0] * i, -.2, z + d[1] * i), (x + d[0] * i + .06, .2, z + d[1] * i + .02), .032, f) for i in range(n)]
def paar(fn, dy=.75, dx=.25):
    fn()
    with T(dx, dy, 0): fn()
@w("鞋", 30, 24)
def _():
    def einer(): s = Schuh(); s.huelle(R); s.sohle("weiss"); s.oeffnung(R); s.schnuere(4)
    paar(einer, .78, .22)
@w("袜子", 20, 12)
def _():
    socke()
    with T(.62, .62, 0): socke()
@w("运动鞋", 28, 20)
def _():
    s = Schuh(); W = "#cccad8"; s.huelle(W); s.huelle(R, .66, auf=.022); s.huelle(R, bis=-.72, auf=.022); s.sohle("blau", .15); s.oeffnung(W); s.schnuere(4, "blau")
    [rohr([s.pt(-.3 + .16 * i + .16 * j / 6, 8 + 44 * j / 6, .012) for j in range(7)], .04, R, weich=True) for i in range(3)]
@w("皮鞋", 28, 20)
def _():
    s = Schuh([(x, b, h * .93) for x, b, h in HALB]); L = "#6e3a1a"; s.huelle(L); s.huelle("#8a4b26", .56, auf=.014); rohr([s.pt(.565, 180 * j / 20, .02) for j in range(21)], .018, "#4a240f"); s.sohle("schwarz", .09); box(-.58, 0, -.42, .5, .5, .15, "schwarz", .06); s.oeffnung(L, r=.035); s.schnuere(3, "schwarz", w_=30)
@w("高跟鞋", 32, 22)
def _(): pumps()
@w("靴子", 24, 14)
def _(): stiefel()
@w("凉鞋", 26, 26)
def _():
    platte([(-.85 , -.2), (-.6, -.34), (-.1, -.27), (.45, -.38), (.85, -.25), (.95, 0), (.85, .25), (.45, .36), (-.1, .27), (-.6, .32), (-.85, .2)], .14, "holz", 0, 0, -.35, rx=0, r=.05)
    for x, h, b in ((.5, .24, .37), (.12, .3, .31)): tuch(lambda u, v, x=x, h=h, b=b: (x + (v - .5) * .2, -b * math.cos(math.pi * u), -.33 + h * math.sin(math.pi * u)), R, 24, 4, .05)
    tuch(lambda u, v: (-.55 - .28 * math.sin(math.pi * u) + .2 * (1 - math.sin(math.pi * u)), -.33 * math.cos(math.pi * u), -.05 + (v - .5) * .14), R, 24, 4, .05); [rohr([(-.35, k * .33, -.05), (-.3, k * .33, -.33)], .05, R) for k in (-1, 1)]; [rohr([(-.35, k * .33, -.05), (0, k * .15, .08), (.12, 0, -.03)], .04, R, weich=True) for k in (-1, 1)]
@w("拖鞋", 28, 24)
def _():
    def f():
        platte([(-.85, -.2), (-.6, -.32), (0, -.28), (.55, -.36), (.9, -.2), (.95, 0), (.9, .2), (.55, .36), (0, .28), (-.6, .32), (-.85, .2)], .16, "creme", 0, 0, -.35, rx=0, r=.06)
        tuch(lambda u, v: (.0 + .92 * v - .12 * math.sin(math.pi * u) * (1 - v), -(.33 if v < .75 else .33 - .75 * (v - .75) ) * math.cos(math.pi * u), -.32 + (.42 - .3 * v * v) * math.sin(math.pi * u)), R, 26, 14, .07)
    paar(f, .85, -.12)
@w("鞋带", 40, 26)
def _():
    s = Schuh()
    with blass(): s.huelle("rot"); s.sohle("weiss"); s.oeffnung("rot")
    s.schnuere(4, R, r=.036); x, y, z = s.pt(-.04, 90, .06); kugel(x, y, z, .085, R)
    for k in (-1, 1): p = lambda r, h, v=0: (x + .77 * k * r + .5 * v, y + .64 * k * r - .6 * v, z + h); rohr([p(0, 0), p(.24, .3), p(.52, .36), p(.6, .16), p(.3, .02), p(0, 0)], .048, R, weich=True); rohr([p(0, 0), p(.14, .02, .12), p(.24, -.16, .3), p(.27, -.36, .36)], .042, R, weich=True)
FARB = {"红色": "#f0202c", "黄色": "#ffd21f", "蓝色": "#2468e8", "绿色": "#1fae48", "黑色": "#17171c", "白色": "#ffffff", "灰色": "#8b909c", "紫色": "#8636d8", "粉色": "#ff8dc0", "棕色": "#7a4522", "橙色": "#ff8412"}
def pinselbild(f):
    splat(0, .15, -.05, f, 1.0); d = (.5, -.12, .62); p = lambda t: tuple(a + b * t for a, b in zip((-.1, -.3, -.25), d))
    stab(p(0), p(.45), .02, f, .13); stab(p(.4), p(.62), .13, "metall"); stab(p(.6), p(1.75), .085, "holz", .05)
def fw(n, f): w(n, 12, 6, 1)(lambda: pinselbild(f))
for _n, _f in FARB.items(): fw(_n, _f)
@w("颜色", 14, 30, 1)
def _():
    platte([(-1.1, 0), (-.95, .5), (-.45, .82), (.2, .85), (.8, .6), (1.1, .15), (1.0, -.2), (.6, -.25), (.42, -.45), (.45, -.75), (.1, -.85), (-.5, -.72), (-.95, -.42)], .14, "holz", rx=90, r=.05); [kugel(x, -.1, z, .17, f, (1, .5, 1)) for x, z, f in ((-.75, .12, "rot"), (-.5, .5, "orange"), (-.02, .6, "gelb"), (.45, .42, "gruen"), (.78, .1, "blau"), (-.62, -.3, "#8636d8"), (-.15, -.5, "#ff8dc0"))]; zyl(.05, -.05, -.05, .14, .12, "dgrau", "y")
@w("穿", 12, 8, 1)
def _(): 
    grau(0, .05, 0, li=(-.75, -.1, 1.25), re=(.5, -.1, .75), **MANN)
    haut(lambda u, v: ((.33 + .02) * math.cos(-.2 + 3.6 * u + 1.2), .05 + .3 * math.sin(-.2 + 3.6 * u + 1.2), .62 + .66 * v), R, 30, 10, .06)
    stab((-.28, 0, 1.17), (-.6, -.07, 1.22), .13, R); stab((.28, 0, 1.17), (.44, -.05, .92), .13, R); pfeil((-1.75, -.1, .78), (-.6, -.1, .78), "#f5b800", .07, .2)
@w("戴", 12, 6, 1)
def _():
    with blass(): kopf(stil="kurz")
    rot(rund([(0, .72), (.55, .7), (.85, .4), (.98, .0), (1.5, -.05), (1.5, -.12), (0, -.12)]), R, 0, .05, .62); pfeil((0, .0, 2.35), (0, .0, 1.55), "gelb", .08, .24)
@w("脱", 12, 8, 1)
def _():
    grau(-.25, 0, 0, re=(.6, -.2, 1.15), **MANN)
    with T(.72, -.3, .78, s=.5, ry=12): oberteil(R)
    pfeil((.15, -.5, .35), (.95, -.5, .15), "gelb", .05, .16)
@w("试", 14, 8, 1)
def _():
    box(.85, .3, 1.1, 1.0, .1, 2.0, "grau", .05); box(.85, .23, 1.1, .82, .04, 1.82, "#cfeeff", .02)
    mensch(-.4, -.2, 0, rz=35, hemd="weiss", hose="dgrau", li=(-.3, -.42, 1.12), re=(.3, -.42, 1.12), **FRAU)
    with T(-.4, -.2, 0, rz=35): 
        with T(0, -.5, .72, s=.62): platte([(-.36, .75), (-.24, .75), (-.15, .5), (.15, .5), (.24, .75), (.36, .75), (.36, .35), (.28, .05), (.72, -1.0), (-.72, -1.0), (-.28, .05), (-.36, .35)], .1, R, r=.04)
@w("合适", 14, 8, 1)
def _():
    with T(-.25, 0, 0, s=1.0): platte(T_, .22, R, r=.08)
    zyl(.72, -.25, -.55, .42, .14, "gruen", "y"); rohr([(.5, -.36, -.55), (.66, -.36, -.72), (.95, -.36, -.36)], .06, "weiss")
@w("大小", 10, 8, 1)
def _():
    for x, s, t in ((-1.2, .5, "S"), (-.2, .75, "M"), (1.15, 1.0, "L")):
        with T(x, 0, .85 * s, s=s): platte(T_, .22, "grau", r=.08); text(t, .6, "weiss", 0, -.13, -.3, d=.03)
    text("?", 1.3, R, -.2, 0, 2.3, d=.1)
@w("流行", 12, 6, 1)
def _(): mensch(0, 0, 0, hemd=R, rock=R, stil="lang", brille="schwarz", li=(-.32, -.15, .75), re=(.55, -.2, 1.3), mund="lach", bein=((-.1, 0), (.1, -.1))); [funkel(x, 0, z, s) for x, z, s in ((-.8, 1.8, .25), (.85, 1.95, .2), (-.75, .8, .16))]
