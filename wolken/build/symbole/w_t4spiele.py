from sport import *
from essen import weichform
from w_b1schule import zeichen_
from w_b5buero import puzzle
from w_t1musik import gitarre
from w_t3kunst import schere_, lesen
from mehr import *
def wuerfel(x, y, z, s=.5, rz=0, f=R, p="weiss", ry=0):
    with T(x, y, z, rz=rz, ry=ry, s=s):
        box(0, 0, 0, 1.5, 1.5, 1.5, f, .2); a = .4
        [kugel(u, -.75, v, .15, p, (1, .3, 1)) for u, v in ((-a, a), (a, -a), (0, 0), (a, a), (-a, -a))]; kugel(0, 0, .75, .2, p, (1, 1, .3)); [kugel(k * .75, u, v, .15, p, (.3, 1, 1)) for k in (-1, 1) for u, v in ((-a, a), (a, -a), (0, 0))]
def springer(x, y, z, s, f): 
    with T(x, y, z, s=s): rot(rund([(0, 0), (.42, 0), (.42, .14), (.28, .24), (.26, .36), (0, .36)]), f); platte(weichform([(-.26, .3), (.26, .3), (.3, .75), (.18, 1.12), (.02, 1.25), (-.14, 1.12), (-.46, .82), (-.38, .66), (-.1, .74), (-.2, .5)], 5), .3, f, 0, 0, 0, r=.06); [kugel(-.1, k * .17, .98, .05, "weiss" if f != "weiss" else "schwarz") for k in (-1, 1)]
def bauer(x, y, z, s, f): rot([(0, 0), (.36 * s, 0), (.36 * s, .12 * s), (.16 * s, .3 * s), (.13 * s, .6 * s), (.22 * s, .66 * s), (0, .68 * s)], f, x, y, z); kugel(x, y, z + .84 * s, .22 * s, f)
def schachbrett(z=0, n=6, b=2.3): box(0, 0, z, b + .2, b + .2, .16, "dbraun", .04); e = b / n; [box((i - (n - 1) / 2) * e, (j - (n - 1) / 2) * e, z + .085, e, e, .02, "creme" if (i + j) % 2 else "#8a5a3a", .002) for i in range(n) for j in range(n)]
@w("游戏", 16, 24)
def _(): box(0, 0, 0, 2.0, 2.0, .1, "gelb", .06); [box(x * .37, y * .37, .06, .32, .32, .03, "weiss" if (x + y) % 2 else R, .03) for x in range(-2, 3) for y in range(-2, 3) if max(abs(x), abs(y)) == 2]; bauer(-.74, -.74, .08, .6, "blau"); bauer(.74, 0, .08, .6, "gruen"); wuerfel(0, 0, .35, .33, 25, "weiss", "schwarz")
@w("下棋", 14, 22)
def _(): box(0, -.1, .68, 1.7, 1.0, .1, "holz", .03); [stab((x, y, 0), (x, y, .65), .05, "holz") for x in (-.7, .7) for y in (-.5, .3)]; box(0, -.1, .76, .85, .85, .06, "dbraun", .01); [box((i - 1.5) * .2, -.1 + (j - 1.5) * .2, .795, .2, .2, .01, "creme" if (i + j) % 2 else "#8a5a3a", 0) for i in range(4) for j in range(4)]; [mensch(k * 1.35, 0, 0, -k * 75, hemd=f, re=(.15, -.75, 1.05) if k < 0 else None, **t) for k, f, t in ((-1, R, MANN), (1, "blau", FRAU))]; [springer(-.25, -.2, .8, .3, "weiss"), bauer(.1, -.1, .8, .28, "schwarz"), bauer(.3, -.3, .8, .28, "schwarz"), bauer(-.05, .15, .8, .28, "weiss")]
def xstein(x, y, z, r, c, f, d=.02): zyl(x, y, z, r, r * .55, "hholz"); ring(x, y, z + r * .28, r * .8, r * .06, f); text(c, r * 1.1, f, x, y, z + r * .28, d=d, rx=0)
@w("象棋", 14, 48)
def _(): 
    box(0, 0, 0, 2.4, 2.2, .14, "holz", .04); [stab((-1 + .4 * i, a, .075), (-1 + .4 * i, b, .075), .012, "dbraun") for i in range(6) for a, b in ((-.95, -.2), (.2, .95))]; [stab((-1, y, .075), (1, y, .075), .012, "dbraun") for y in (-.95, -.58, -.2, .2, .58, .95)]
    [xstein(x, y, .17, .27, c, f) for x, y, c, f in ((-.6, -.58, "帅", R), (.35, -.45, "马", R), (-.35, .5, "将", "schwarz"), (.6, .45, "车", "schwarz"))]
@w("围棋", 14, 42)
def _(): box(0, 0, 0, 2.2, 2.2, .3, "holz", .04); [(stab((-1 + .25 * i, -1, .155), (-1 + .25 * i, 1, .155), .01, "dbraun"), stab((-1, -1 + .25 * i, .155), (1, -1 + .25 * i, .155), .01, "dbraun")) for i in range(9)]; [kugel(x * .25, y * .25, .2, .125, f, (1, 1, .5)) for x, y, f in ((-1, 0, "schwarz"), (0, 0, "schwarz"), (0, -1, "weiss"), (1, 0, "weiss"), (1, 1, "schwarz"), (0, 1, "schwarz"), (2, 0, "weiss"), (-1, -1, "weiss"), (1, -2, "weiss"), (-2, 2, "schwarz"), (2, 2, "weiss"), (-2, -2, "schwarz"))]
def mstein(x, y, z, fn, ry=0, s=1): 
    with T(x, y, z, ry=ry, s=s): box(0, .12, 0, .8, .2, 1.1, "gruen", .08); box(0, -.05, 0, .8, .2, 1.1, "weiss", .08); fn()
@w("麻将", 16, 10)
def _(): mstein(-.85, 0, .15, lambda: zeichen_("中", .62, R, 0, -.17, 0)); mstein(.05, 0, .15, lambda: [(zyl(a, -.15, b, .13, .04, f, "y"), zyl(a, -.17, b, .05, .04, "weiss", "y")) for a, b, f in ((-.2, .3, "blau"), (.2, .3, "blau"), (0, 0, R), (-.2, -.3, "gruen"), (.2, -.3, "gruen"))]); mstein(.95, 0, .15, lambda: [box(a, -.16, b, .08, .05, .34, "gruen", .03) for a, b in ((-.2, .25), (0, .25), (.2, .25), (-.2, -.25), (0, -.25), (.2, -.25))])
def spielkarte(x, y, z, ry, wert, f, form):
    with T(x, y, z, ry=ry): box(0, 0, 0, 1.1, .035, 1.6, "weiss", .05); text(wert, .3, f, -.38, -.03, .56, d=.01); form(0, -.03, 0)
def pik(x, y, z, s=1, f="schwarz"): platte(herzform(.3 * s), .04, f, x, y, z + .05, ry=180, r=.01); platte([(-.12 * s, -.36 * s), (.12 * s, -.36 * s), (0, 0)], .04, f, x, y, z, r=.005)
def herzform(r): return [(r * 16 * math.sin(t) ** 3 / 16, r * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 16) for t in [2 * math.pi * i / 40 for i in range(40)]]
@w("扑克牌", 12, 10)
def _(): spielkarte(-.55, .15, 0, -18, "K", "schwarz", lambda *p: pik(*p)); spielkarte(0, .05, .1, 0, "Q", R, lambda *p: platte([(0, -.4), (.28, 0), (0, .4), (-.28, 0)], .04, R, *p, r=.01)); spielkarte(.55, -.05, 0, 18, "A", R, lambda *p: platte(herzform(.36), .04, R, *p, r=.01))
@w("拼图", 14, 10)
def _(): puzzle_()
def puzzleform(k):
    """Puzzleteil, k = Nase (1), Bucht (-1) oder glatt (0) je Seite: unten, rechts, oben, links."""
    p = []
    for i, n in enumerate(k):
        a = math.radians(90 * i); q = [(-.5, -.5)] + ([(-.1, -.5)] + [(.17 * math.sin(math.radians(t)) * 1, -.5 - n * (.17 - .17 * math.cos(math.radians(t)) * -1 * 1 + .0)) for t in range(-150, 151, 25)] + [(.1, -.5)] if n else [])
        p += [(x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)) for x, y in q]
    return p
def puzzle_(): 
    e = 1.0
    for x, z, k, f, d in ((-.5, .5, (1, -1, 0, 0), "blau", 0), (.5, .5, (-1, 0, 0, 1), "gelb", 0), (-.5, -.5, (0, 1, -1, 0), "gruen", 0), (.72, -.78, (0, 0, 1, -1), R, 1)): platte(puzzleform(k), .16, f, x, -.25 * d, z, ry=14 * d, r=.02)
@w("骰子", 24, 26)
def _(): wuerfel(-.42, 0, 0, .68, 18); wuerfel(.75, -.45, -.12, .5, -20, "weiss", "schwarz")
def pad(x, y, z, s=1, f=R):
    with T(x, y, z, s=s): platte(weichform([(-1.0, .5), (-.4, .52), (.4, .52), (1.0, .5), (1.3, -.3), (1.2, -.75), (.9, -.7), (.5, -.25), (-.5, -.25), (-.9, -.7), (-1.2, -.75), (-1.3, -.3)], 6), .4, f, r=.12); [box(-.75, -.26, .15, a, .12, b, "schwarz", .03) for a, b in ((.42, .14), (.14, .42))]; [kugel(.75 + a, -.24, .15 + b, .09, g, (1, .7, 1)) for a, b, g in ((.17, 0, "gelb"), (-.17, 0, "blau"), (0, .17, "gruen"), (0, -.17, "weiss"))]; [(zyl(k * .35, -.25, -.08, .15, .12, "schwarz", "y"), zyl(k * .35, -.33, -.08, .11, .06, "dgrau", "y")) for k in (-1, 1)]
@w("电子游戏", 14, 14)
def _(): pad(0, 0, 0)
@w("捉迷藏", 14, 10)
def _(): baum(.75, .3, -.9, 1.0) ; mensch(1.25, .55, -.9, s=.75, hemd=R, mund="froh", re=(.4, -.2, 1.2), **JUNGE); mensch(-.75, -.2, -.9, s=.85, hemd="blau", li=(-.22, -.52, 1.72), re=(.22, -.52, 1.72), augen=None, **MAED)
@w("规则", 14, 10, 1)
def _(): box(0, 0, 0, 1.7, .1, 2.2, "weiss", .04); box(0, -.05, .85, 1.5, .06, .3, R, .03); text("REGELN", .22, "weiss", 0, -.09, .85, d=.01); [(text(str(i + 1), .26, R, -.6, -.06, .42 - .42 * i, d=.02), stab((-.35, -.06, .42 - .42 * i), (.6, -.06, .42 - .42 * i), .035, "grau")) for i in range(4)]
@w("爱好", 14, 10, 1)
def _(): from w_b1schule import pinsel; herz(0, .2, .1, .85); fussball(-.8, -.35, -.55, .36); gitarre(.75, -.35, -.35, .5); pinsel((-1.15, -.35, .2), (-.6, -.35, 1.0), "gelb")
def pinsel_(x, z): from w_b1schule import pinsel; pinsel((x - .25, -.3, z + .35), (x + .25, -.35, z - .3), "gelb")
@w("兴趣", 14, 10, 1)
def _(): mensch(-.45, 0, 0, hemd="blau", augen="auf", mund="froh", re=(.55, -.55, 1.15), **JUNGE); lupe(.5, -.5, 1.45, .75, "schwarz", 0) ; stern(.5, -.35, 1.5, .28, R)
@w("收集", 14, 12)
def _(): box(0, 0, 0, 2.6, .12, 1.8, "dbraun", .05); box(0, -.05, 0, 2.4, .06, 1.6, "creme", .02); [marke(-.8 + .8 * i, -.1, .38 - .76 * j, f) for (i, j), f in zip([(a, b) for b in (0, 1) for a in (0, 1, 2)], (R, "blau", "gelb", "gruen", "orange", "lila"))]
def marke(x, y, z, f): box(x, y, z, .56, .03, .62, "weiss", .005); [kugel(x + a, y, z + b, .035, "creme", (1, 1, 1)) for a, b in [(k * .28, -.24 + .12 * i) for k in (-1, 1) for i in range(5)] + [(-.18 + .12 * i, k * .31) for k in (-1, 1) for i in range(4)]]; box(x, y - .02, z, .44, .03, .5, f, .005); stern(x, y - .05, z, .15, "weiss")
@w("园艺", 10, 10)
def _():
    box(.75, 0, .12, 1.4, .8, .24, "braun", .08); [blume(.35 + .4 * i, -.05, .22, .6, f, .7) for i, f in enumerate((R, "gelb", R))]; mensch(-.75, .05, 0, rz=62, hemd="gruen", li=(-.1, -.55, 1.15), neig=8, **OMA); kanne(-.0, -.3, 1.2, .5)
def kanne(x, y, z, s, f="blau"):
    with T(x, y, z, s=s, ry=15): zyl(0, 0, 0, .4, .7, f, r2=.36); stab((.3, 0, -.2), (.95, 0, .35), .07, f); kugel(.98, 0, .37, .14, f); ring(-.42, 0, .05, .26, .05, f, "y"); 
@w("旅行", 14, 10)
def _(): koffer_(-.2, -.25, -.55, 1.0); sonnenhut_(-.2, -.25, .75)
def koffer_(x, y, z, s=1, f=R):
    with T(x, y, z, s=s): box(0, 0, .15, 1.5, .55, 1.15, f, .14); [box(k * .42, 0, .15, .13, .58, 1.18, "gelb", .05) for k in (-1, 1)]; rohr([(-.25, 0, .7), (-.25, 0, .95), (.25, 0, .95), (.25, 0, .7)], .05, "schwarz")
def sonnenhut_(x, y, z): from w_s5sehenswertes import sonnenhut; sonnenhut(x, y, z)
@w("养花", 14, 12)
def _(): [(rot([(0, 0), (.25 * s, 0), (.34 * s, .5 * s), (0, .5 * s)], "orange", x, y, z), zyl(x, y, z + .5 * s, .38 * s, .12 * s, "orange"), blume(x, y, z + .5 * s, .95 * s, f, 1.25 * s)) for x, y, z, s, f in ((-.75, .1, -.8, 1, "gelb"), (.05, 0, -.8, 1.15, R), (.85, .1, -.8, 1, "rosa"))]
@w("模型", 14, 12)
def _(): box(0, 0, -.55, 2.4, .9, .16, "holz", .04); auto(-.2, -.0, -.46, .62, f=R)
@w("弹吉他", 14, 10)
def _(): mensch(0, .1, 0, hemd=R, li=(-.38, -.45, 1.0), re=(.62, -.4, 1.3), mund="froh", **MANN); gitarre(-.02, -.42, 1.02, .5, 48)
def kalender_(tage, f=R): box(0, 0, 0, 2.2, .1, 1.9, "weiss", .05); box(0, -.03, .75, 2.2, .1, .42, f, .05); [ring(x, -.02, .98, .09, .025, "dgrau", "x") for x in (-.7, 0, .7)]; [box(-.84 + .28 * i, -.07, .3 - .32 * j, .2, .03, .2, R if (i, j) in tage else "hgrau", .02) for i in range(7) for j in range(4)]
@w("周末", 14, 10, 1)
def _(): box(0, 0, 0, 2.3, .1, 1.3, "weiss", .05); [(box(-.94 + .313 * i, -.06, .32, .27, .04, .32, R if i > 4 else "hgrau", .03), text(t, .15, "weiss" if i > 4 else "dgrau", -.94 + .313 * i, -.09, .32, d=.01), box(-.94 + .313 * i, -.06, -.2, .27, .04, .55, "#ffb0b2" if i > 4 else "#eeeeee", .03)) for i, t in enumerate(("Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"))]
@w("放假", 14, 10, 1)
def _(): kalender_([(i, j) for i in range(7) for j in (1, 2)], "grau"); sonne_(.95, -.35, -.6, .42)
def sonne_(x, y, z, r): from w_k3medien import sonne_s; sonne_s(x, z, r, y)
@w("玩", 14, 10)
def _(): [mensch(k * .95, 0, 0, -k * 40, hemd=f, li=(-.35, -.5, 1.35), re=(.35, -.5, 1.35), mund="froh", **t) for k, f, t in ((-1, "blau", JUNGE), (1, "gelb", MAED))]; ball_w(0, -.3, 1.75, .3)
def ball_w(x, y, z, r): kugel(x, y, z, r, R); ring(x, y, z, r * .99, r * .1, "weiss", "z", rx=25, ry=20); ring(x, y, z, r * .99, r * .1, "weiss", "x", rx=0, ry=20)
@w("休闲", 14, 12, 1)
def _(): haengematte()
def haengematte(): 
    from w_b5buero import palme
    palme(-1.35, .2, -.9, .85); palme(1.35, .2, -.9, .85)
    haut(lambda u, v: (-1.05 + 2.1 * u, -.35 + .7 * v, .1 - .55 * math.sin(math.pi * u) + .12 * (2 * v - 1) ** 2), R, 20, 8, .04); [stab((k * 1.3, .2, .3), (k * 1.03, y, .1), .02, "holz") for k in (-1, 1) for y in (-.3, .3)]; kugel(-.55, -.05, .1, .27, "gelb"); kugel(-.57, 0, .16, .28, "dbraun", (1, 1, .9), ry=-40); [stab((-.3, y, -.1), (.35, y * 1.1, -.22), .15, "blau") for y in (0,)]; [stab((.35, y, -.22), (.85, y, .05), .09, "gelb") for y in (-.1, .12)]
@w("放松", 14, 10, 1)
def _(): mensch(0, .1, -.1, sitzt=True, hemd="blau", li=(-.55, -.1, 1.75), re=(.55, -.1, 1.75), augen="zu", **MANN); box(0, .25, .2, 1.2, .9, .42, R, .16); box(0, .68, .72, 1.2, .28, 1.25, R, .16); [box(k * .62, .2, .42, .24, .85, .6, R, .1) for k in (-1, 1)]
@w("活动", 14, 10, 1)
def _(): kalender_([], "grau"); [f_() for f_ in (lambda: fussball(-.62, -.3, .12, .24), lambda: herz(.35, -.2, .1, .26, "rosa"), lambda: pokal(.0, -.3, -.75, .32), lambda: ball_w(.8, -.3, -.5, .22))]
@w("邀请", 14, 10)
def _(): umschlag(0, .1, -.3, 1.0) ; box(0, .0, .35, 1.5, .05, 1.2, "creme", .02); text("Komm", .28, R, 0, -.04, .7, d=.02); text("zur Party!", .24, R, 0, -.04, .4, d=.02); platte([(-1.05, -1.0), (1.05, -1.0), (1.05, .35), (0, -.35), (-1.05, .35)], .06, "gelb", 0, -.12, 0, r=.01)
@w("有空", 14, 8, 1)
def _():
    uhr(-.85, .55, 1.85, .5, 3, 0, R)
    with T(.25, 0, 0, rz=-22): box(0, .35, .32, 1.25, .85, .45, "#7f8aa8", .15); box(0, .78, .85, 1.25, .28, 1.35, "#7f8aa8", .15); [box(k * .62, .3, .55, .22, .85, .62, "#7f8aa8", .1) for k in (-1, 1)]; mensch(0, .22, .1, sitzt=True, hemd="gelb", augen="zu", mund="lach", li=(-.52, .15, 1.95), re=(.52, .15, 1.95), **MANN)
@w("游乐园", 16, 8)
def _():
    def rad_():
        [ring(0, y, .35, 1.25, .055, "grau", "y") for y in (-.15, .1)]; zyl(0, 0, .35, .16, .45, "dgrau", "y")
        for i in range(8):
            a = 2 * math.pi * i / 8 + .2; x, z = 1.25 * math.sin(a), .35 + 1.25 * math.cos(a); stab((0, 0, .35), (x, 0, z), .03, "grau"); f = (R, "gelb", "blau", "gruen")[i % 4]; box(x, -.03, z - .28, .36, .34, .22, f, .07); rot([(0, .14), (.24, 0), (0, 0)], f, x, -.03, z - .03); [stab((x + k * .14, -.03, z - .2), (x + k * .14, -.03, z), .015, "weiss") for k in (-1, 1)]
        [stab((k * .75, y, -1.4), (0, y, .35), .065, "dgrau") for k in (-1, 1) for y in (-.3, .25)]
    rad_(); box(.3, -.2, -1.45, 3.2, 1.8, .1, "gruen", .03)
    zyl(1.25, -.55, -1.05, .5, .7, "weiss"); haut(lambda u, v: ((.62 * (1 - v) + .001) * math.cos(6.283 * u) + 1.25, (.62 * (1 - v) + .001) * math.sin(6.283 * u) - .55, -.72 + .62 * v), R, 32, 6, .03); stab((1.25, -.55, -.1), (1.25, -.55, .2), .025, "dgrau"); platte([(0, 0), (.28, .09), (0, .18)], .03, "gelb", 1.25, -.55, .02, r=.005); box(1.2, -1.05, -1.12, .3, .06, .55, "dbraun", .02)
@w("逛公园", 14, 12)
def _(): box(0, .1, -.95, 3.1, 1.5, .1, "gruen", .05); box(0, -.25, -.9, 3.1, .5, .04, "#f5d690", .01); [baum(x, .5, -.9, .9) for x in (-1.1, 1.15)]; mensch(-.28, -.25, -.88, 35, s=.8, hemd=R, bein=((0, -.2), (0, .2)), **MANN); mensch(.38, -.25, -.88, 35, s=.77, hemd="gelb", bein=((0, .2), (0, -.2)), **FRAU)
