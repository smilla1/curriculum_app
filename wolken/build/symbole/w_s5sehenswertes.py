from verkehr import *
from w_s1stadt import fenster, saeulen, giebel, tempelbau
def cdach(x, y, z, b, t, h, f="#f0b03c", first=True, heb=.16, n=24, uk=R):
    """Chinesisches Dach: geschwungene Flächen, hochgezogene Ecken, roter Unterbau."""
    fl = .42 if first else 0.0
    def seite(k, quer):
        def g(u, v):
            a = 2 * u - 1; r = 1 - v; w_ = v ** 1.6 * h + heb * abs(a) ** 4 * r ** 2
            if quer: return (x + a * (b / 2 * r + fl * b / 2 * v), y + k * t / 2 * r, z + w_)
            return (x + k * (b / 2 * r + fl * b / 2 * v), y + a * t / 2 * r, z + w_)
        return g
    for k in (-1, 1): haut(seite(k, True), f, n, 14, .05); haut(seite(k, False), f, n, 14, .05)
    if first: box(x, y, z + h, fl * b + .1, .09, .1, "#c98a2a", .03)
    else: kugel(x, y, z + h + .07, b * .06, "gold", (1, 1, 1.4))
    [rohr([(x + i * b / 2 * (1 - v) + i * fl * b / 2 * v, y + j * t / 2 * (1 - v), z + v ** 1.6 * h + heb * (1 - v) ** 2 + .03) for v in [q / 8 for q in range(9)]], .035, "#c98a2a", weich=True) for i in (-1, 1) for j in (-1, 1)]
    box(x, y, z + .0, b * .84, t * .84, .08, uk, .01)
def halle(x, y, z, b, t, hw, hd, n=6, f="#f0b03c", wand=R, doppelt=False):
    box(x, y, z + hw / 2, b * .74, t * .6, hw, wand, .02); [zyl(x - b * .4 + b * .8 / (n - 1) * i, y - t * .38, z + hw / 2, .055, hw, "#c23b3b") for i in range(n)]
    [box(x - b * .32 + b * .64 / (n - 2) * (i + .5), y - t * .31, z + hw * .45, b * .64 / (n - 2) * .7, .04, hw * .7, "#8a2424", .01) for i in range(n - 2)]
    if doppelt: cdach(x, y, z + hw, b, t, hd * .55, f); box(x, y, z + hw + hd * .5, b * .62, t * .5, hd * .5, wand, .02); cdach(x, y, z + hw + hd * .72, b * .82, t * .8, hd * .75, f)
    else: cdach(x, y, z + hw, b, t, hd, f)
def terrasse(b, t, stufen=2, f="weiss"): [box(0, 0, .09 + .16 * i, b - .3 * i, t - .3 * i, .16, f, .02) for i in range(stufen)]; box(0, -t / 2 - .02, .16 * stufen / 2, b * .22, .35, .16 * stufen * .9, "hgrau", .02)
def berg(x, y, r, h, f="#6fae5a"): rot(rund([(0, h), (r * .35, h * .72), (r * .7, h * .3), (r, 0), (0, 0)]), f, x, y, 0)
@w("景点", 16, 12, 1)
def _(): tempelbau(); kamera(1.55, -.9, .5, .55)
def kamera(x, y, z, r):
    with T(x, y, z, s=r): box(0, 0, 0, 1.7, .6, 1.1, R, .12); box(0, 0, .62, .6, .45, .25, "dgrau", .06); zyl(0, -.35, -.02, .42, .3, "schwarz", "y"); zyl(0, -.5, -.02, .3, .08, "#5fa8e0", "y"); kugel(-.1, -.55, .08, .06, "weiss"); box(.6, -.3, .35, .25, .06, .16, "weiss", .02)
def mauer(pts, h=.38, b=.3, f="#c9b48e"):
    """Mauer entlang Punkten (x, y, z), mit Zinnen."""
    P = pts
    for (x0, y0, z0), (x1, y1, z1) in zip(P, P[1:]):
        l = math.hypot(x1 - x0, y1 - y0); n = max(2, int(l / .13)); a = math.degrees(math.atan2(y1 - y0, x1 - x0))
        for i in range(n):
            t = (i + .5) / n; x, y, z = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, z0 + (z1 - z0) * t
            box(x, y, z + h / 2 - .3, l / n * 1.08, b, h + .6, f, .005, rz=a)
            if i % 2 == 0:
                for k in (-1, 1): box(x - k * b * .42 * math.sin(math.radians(a)), y + k * b * .42 * math.cos(math.radians(a)), z + h + .05, l / n, .05, .12, f, .005, rz=a)
def wachturm(x, y, z, s=1, rz=0, f="#c9b48e"):
    with T(x, y, z, rz=rz, s=s): box(0, 0, .3, .62, .62, 1.2, f, .02); box(0, 0, .93, .7, .7, .08, "#a8936d", .01); [box(i, j, 1.03, .12, .12, .14, f, .01) for i in (-.28, 0, .28) for j in (-.28, 0, .28) if i or j]; [box(i, -.315, .62, .12, .03, .2, "dbraun", .005) for i in (-.17, .1)]; [box(.315, i, .62, .03, .12, .2, "dbraun", .005) for i in (-.14, .14)]
@w("长城", 16, 26)
def _():
    W_, D = lambda t: (-1.75 + 3.4 * t, -.55 + 1.35 * t + .62 * math.sin(t * 7.2), .42 + 1.15 * t ** 1.5 + .16 * math.sin(t * 11 + 1)), .19
    Q = [W_(i / 90) for i in range(91)]
    def boden(u, v):
        x, y = -2.35 + 4.7 * u, -1.75 + 3.6 * v; e = max(0, 1 - max(abs(2 * u - 1), abs(2 * v - 1)) ** 6) ** .6
        d, z = min((math.hypot(x - a, y - b), c) for a, b, c in Q); return (x, y, e * (max(.05, z - .02 - .95 * max(0, d - .1) ** 1.15) + .05 * math.sin(3 * x) * math.sin(4 * y) * min(1, d * 2)))
    haut(boden, "#5f9f48", 90, 80, .02)
    def quer(t, s, h): a, b = W_(max(0, t - .005)), W_(min(1, t + .005)); l = math.hypot(b[0] - a[0], b[1] - a[1]); p = W_(t); return (p[0] - s * (b[1] - a[1]) / l, p[1] + s * (b[0] - a[0]) / l, p[2] + h)
    ST, DU = "#c2a878", "#9c8258"
    haut(lambda u, v: quer(u, -D + 2 * D * v, .26), "#d8c39a", 90, 4, .02); [haut(lambda u, v, k=k: quer(u, k * D, -.35 + .72 * v), ST, 90, 6, .045) for k in (-1, 1)]
    for i in range(46):
        for k in (-1, 1): p, q = quer((i + .2) / 46, k * D, .42), quer((i + .8) / 46, k * D, .42); box((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, (p[2] + q[2]) / 2, math.dist(p, q), .055, .11, ST, .006, rz=math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])))
    for t, s in ((.03, 1), (.47, 1), (.93, 1.05)):
        x, y, z = W_(t); a, b = quer(t, 0, 0), quer(t + .02, 0, 0)
        with T(x, y, z - .3, rz=math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])), s=s):
            box(0, 0, .45, .62, .62, 1.1, ST, .02); box(0, 0, .98, .7, .7, .07, DU, .01); [box(i, j, 1.07, .11, .11, .12, ST, .006) for i in (-.29, 0, .29) for j in (-.29, 0, .29) if i or j]
            [box(i, k * .315, .68, .11, .03, .2, "dbraun", .02) for i in (-.17, .0, .17) for k in (-1, 1)]; [box(k * .315, i, .68, .03, .11, .2, "dbraun", .02) for i in (-.17, 0, .17) for k in (-1, 1)]
            box(0, 0, 1.18, .38, .38, .34, "#b8322f", .01); cdach(0, 0, 1.36, .78, .78, .3, "#66707c", heb=.1)
@w("故宫", 20, 30)
def _():
    B, H, G = 2.0, .42, "#f0b03c"
    box(0, 0, -.06, 4.7, 4.5, .1, "hgrau", .03)
    def wand(x, y, a, b): box(x, y, H / 2, a, b, H, "#c23b3b", .01); box(x, y, H + .03, a + .1, b + .1, .07, G, .03)
    wand(-B, 0, .14, 3.9); wand(B, 0, .14, 3.9); wand(0, 1.95, 4.0, .14); [wand(k * 1.3, -1.95, 1.4, .14) for k in (-1, 1)]
    for x in (-B, B):
        for y in (-1.95, 1.95): box(x, y, .3, .42, .42, .6, "#c23b3b", .02); cdach(x, y, .62, .74, .74, .34, G, heb=.1)
    box(0, -1.95, .3, 1.35, .5, .6, "#c23b3b", .02); [platte([(-.12, 0), (.12, 0), (.12, .24), (.07, .33), (-.07, .33), (-.12, .24)], .04, "#4a1518", x, -2.2, .0, r=.005) for x in (-.38, 0, .38)]; halle(0, -1.95, .6, 1.5, .72, .26, .38, 6)
    [box(0, .2 , .06 + .1 * i, 2.3 - .22 * i, 1.35 - .22 * i, .12, "weiss", .02) for i in range(3)]; box(0, -.5, .14, .42, .3, .26, "hgrau", .02); halle(0, .22, .32, 1.95, 1.05, .46, .52, 8, doppelt=True)
    halle(0, 1.35, .0, 1.5, .72, .4, .42, 6)
    for k in (-1, 1):
        for y in (-.95, 1.05):
            with T(k * 1.5, y, 0, rz=90): halle(0, 0, 0, 1.0, .62, .3, .34, 5)
def krieger(x, y, z, s=1, f="#b98a62"):
    with T(x, y, z, s=s):
        [stab((k * .15, 0, .05), (k * .15, 0, .6), .12, f) for k in (-1, 1)]; [box(k * .15, -.06, .05, .2, .34, .1, f, .03) for k in (-1, 1)]
        rot(rund([(0, .5), (.38, .5), (.33, .8), (.3, 1.05), (.26, 1.25), (0, 1.3)]), f, x=0, y=0, z=0); [box(-.2 + .1 * i, -.29 - .01 * (2 - abs(i - 2)), .78 + .13 * j, .085, .06, .11, "#a3774f", .01) for i in range(5) for j in range(3)]
        [rohr([(k * .27, 0, 1.18), (k * .4, -.05, .9), (k * .33, -.25, .72)], .085, f, weich=True) for k in (-1, 1)]; [kugel(k * .33, -.27, .7, .08, f) for k in (-1, 1)]
        kugel(0, 0, 1.52, .21, f, (.9, .95, 1.12)); kugel(.03, 0, 1.78, .1, "#8a6240"); kugel(0, .04, 1.6, .205, "#8a6240", (.95, .95, 1)); [kugel(k * .075, -.185, 1.55, .025, "#5a3d25") for k in (-1, 1)]; kugel(0, -.205, 1.49, .035, f); stab((-.07, -.19, 1.42), (.07, -.19, 1.42), .018, "#5a3d25")
@w("兵马俑", 20, 20)
def _():
    [krieger(-1.0 + 1.0 * i, -.95 + .95 * j, 0, .95) for j in range(3) for i in range(3)]
@w("天安门", 14, 10)
def _():
    box(0, .2, .5, 3.4, 1.0, 1.0, R, .03); box(0, .2, 1.03, 3.5, 1.1, .08, "weiss", .02); [platte([(-w_ / 2, 0), (w_ / 2, 0)] + [(w_ / 2 * math.cos(math.radians(a)), h + w_ / 2 * math.sin(math.radians(a))) for a in range(0, 181, 20)], .04, "#4a1a1a", x, -.31, 0, r=.005) for x, w_, h in ((0, .36, .4), (-.62, .28, .34), (.62, .28, .34), (-1.15, .28, .34), (1.15, .28, .34))]
    platte([(-.17, -.22), (.17, -.22), (.17, .22), (-.17, .22)], .04, "gold", 0, -.33, .82, r=.01); [box(k * .78, -.32, .85, .95, .03, .13, "weiss", .005) for k in (-1, 1)]
    with T(0, .2, 1.07): halle(0, 0, 0, 2.7, 1.0, .42, .55, 9, doppelt=True)
    [(kugel(k * 1.5, -.4, 1.35, .13, R, (1.1, 1.1, .85)), stab((k * 1.5, -.4, 1.07), (k * 1.5, -.4, 1.6), .015, "gold")) for k in (-1, 1)]
@w("寺庙", 18, 14)
def _():
    terrasse(2.6, 1.9, 2, "hgrau"); halle(0, .1, .32, 2.3, 1.4, .8, .8, 6, "#4f8f7a")
    zyl(0, -1.25, .3, .24, .3, "gold", r2=.3); [stab((.2 * math.cos(a), -1.25 + .2 * math.sin(a), 0), (.2 * math.cos(a), -1.25 + .2 * math.sin(a), .2), .04, "gold") for a in (.5, 2.6, 4.7)]; [(stab((x, -1.25, .4), (x, -1.25, .75), .015, R)) for x in (-.1, 0, .1)]; dampf(0, -1.25, .8, .45)
@w("宫殿", 18, 12)
def _():
    box(0, .3, .6, 3.4, .9, 1.2, "#ffe3a8", .03); [box(k * 1.45, .2, .75, .75, 1.15, 1.5, "#ffe3a8", .03) for k in (-1, 1)]; box(0, .2, .8, 1.0, 1.15, 1.6, "#ffe3a8", .03); platte([(-.62, 0), (.62, 0), (0, .46)], 1.5, "weiss", 0, .02, 1.6, r=.03); box(0, -.02, 1.56, 1.24, 1.5, .1, "weiss", .02); saeulen(4, .98, 1.46, -.62, .06, .07); box(0, -.55, .03, 1.35, .75, .08, "weiss", .02); [rot(rund([(0, .5), (.12, .42), (.36, .2), (.4, 0), (0, 0)]), "tuerkis", k * 1.45, .2, 1.5) for k in (-1, 1)]; [stab((k * 1.45, .2, 1.95), (k * 1.45, .2, 2.3), .03, "gold") for k in (-1, 1)]; [fenster(a, a + .45, .2, 1.05, 2, 2, -.16, "#6b8fc0") for a in (-1.06, .61)]; [fenster(k * 1.45 - .3, k * 1.45 + .3, .25, 1.35, 2, 2, -.39, "#6b8fc0") for k in (-1, 1)]; box(0, -.39, .36, .26, .04, .6, "dbraun", .01); kugel(0, -.72, 1.78, .09, "gold", (1, .4, 1)); stab((0, .2, 2.0), (0, .2, 2.6), .025, "stahl"); platte([(0, 0), (.4, -.08), (0, -.24)], .03, R, .02, .2, 2.58)
@w("城堡", 18, 14)
def _():
    f = "hgrau"; box(0, .3, .6, 2.2, .9, 1.2, f, .02); [box(-.95 + .27 * i, -.1, 1.28, .15, .12, .16, f, .01) for i in range(8)]
    for x, y, r, h in ((-1.2, -.1, .36, 1.7), (1.2, -.1, .36, 1.7), (0, .55, .42, 2.3)): zyl(x, y, h / 2, r, h, f); zyl(x, y, h - .02, r * 1.12, .14, f); rot([(0, r * 2.1), (r * 1.2, 0), (0, 0)], R, x, y, h + .05); stab((x, y, h + r * 2.1), (x, y, h + r * 2.1 + .3), .02, "dgrau"); platte([(0, 0), (.25, -.07), (0, -.15)], .02, "gelb", x, y, h + r * 2.1 + .3); box(x, y - r, h * .68, .1, .06, .28, "schwarz", .03)
    platte([(-.3, 0), (.3, 0)] + [(.3 * math.cos(math.radians(a)), .5 + .3 * math.sin(math.radians(a))) for a in range(0, 181, 20)], .06, "dbraun", 0, -.17, 0, r=.01); [stab((x, -.21, 0), (x, -.21, .7), .015, "schwarz") for x in (-.15, 0, .15)]
@w("游客", 16, 10)
def _():
    mensch(0, 0, 0, hemd="#96653a", hose="#c9a66b", li=(-.22, -.5, 1.2), re=(.22, -.5, 1.2), **MANN); kamera(0, -.62, 1.22, .27); box(0, .38, .95, .62, .3, .75, "blau", .12); sonnenhut(0, 0, 1.86)
def sonnenhut(x, y, z): zyl(x, y, z, .56, .05, "#f0d9a0", b=.02); rot(rund([(0, .3), (.25, .27), (.34, .1), (.36, 0), (0, 0)]), "#f0d9a0", x, y, z); ring(x, y, z + .06, .345, .04, "blau")
@w("门票", 14, 12)
def _(): ticket_e(0, .1, .25, 1.05, "orange", -12); ticket_e(.1, -.25, -.3, 1.05, R, 6)
def ticket_e(x, y, z, s, f, ry):
    o = [(-1.0, -.45), (1.0, -.45)] + [(1.0 - .14 * math.cos(math.radians(a)), .14 * math.sin(math.radians(a))) for a in range(-90, 91, 30)] + [(1.0, .45), (-1.0, .45)] + [(-1.0 + .14 * math.cos(math.radians(a)), .14 * math.sin(math.radians(a))) for a in range(90, -91, -30)]
    with T(x, y, z, ry=ry, s=s): platte(o, .07, f, r=.01); text("TICKET", .32, "weiss", -.2, -.05, 0, d=.02); [stab((.5, -.045, -.36 + .15 * i), (.5, -.045, -.29 + .15 * i), .014, "weiss") for i in range(5)]; stern_(.7, -.05, 0, .14)
def stern_(x, y, z, r):
    from w_s1stadt import stern; stern(x, y, z, r, "weiss")
@w("建筑", 24, 14)
def _(): box(-.75, .3, 1.3, .9, .9, 2.6, "blau", .03); fenster(-1.2, -.3, .3, 2.5, 3, 7, -.16, "#cfeaff"); box(.35, .35, .85, 1.0, .9, 1.7, R, .03); fenster(-.12, .82, .2, 1.6, 3, 4, -.11, "#fff0b0"); haus(1.45, -.1, 0, .62)
def bauhelm(x, y, z, r=.44, f="gelb"): rot(rund([(0, r * .95), (r * .55, r * .8), (r * .95, r * .3), (r, 0), (0, 0)]), f, x, y, z); platte(kreis(r * 1.08, 40), .05, f, x, y - r * .15, z, rx=0, r=.01); rohr([(x, y + r * .7, z + r * .65), (x, y, z + r), (x, y - r * .7, z + r * .65)], r * .12, f, weich=True)
@w("建筑师", 16, 14)
def _():
    mensch(-.1, .45, 0, hemd=R, li=(-.4, -.5, .75), re=(.4, -.5, .75), **MANN); bauhelm(-.1, .45, 1.8)
    box(.1, -.55, .55, 1.9, 1.0, .08, "hholz", .02); [stab((x, y, 0), (x, y, .55), .05, "holz") for x in (-.75, .95) for y in (-.95, -.15)]
    with T(.1, -.6, .61, rx=0): box(0, 0, 0, 1.4, .8, .03, "blau", .01); [stab(a, b, .018, "weiss") for a, b in (((-.4, -.25, .03), (.4, -.25, .03)), ((-.4, -.25, .03), (-.4, .1, .03)), ((.4, -.25, .03), (.4, .1, .03)), ((-.5, .1, .03), (0, .33, .03)), ((.5, .1, .03), (0, .33, .03)), ((-.5, .1, .03), (.5, .1, .03)))]
@w("塔", 16, 8)
def _():
    box(0, 0, .08, 1.9, 1.9, .16, "hgrau", .02); z = .16
    for i in range(5): b = 1.05 - .13 * i; h = .42 - .02 * i; box(0, 0, z + h / 2, b, b, h, R, .02); [box(k * b * .27, -b / 2 - .01, z + h * .45, b * .2, .04, h * .6, "#ffe9a0", .01) for k in (-1, 1)]; [box(b / 2 + .01, k * b * .27, z + h * .45, .04, b * .2, h * .6, "#ffe9a0", .01) for k in (-1, 1)]; cdach(0, 0, z + h, b * 1.65, b * 1.65, .3 if i < 4 else .5, "#4f8f7a", False, .12, 16, "#8a2424"); z += h + .17
    stab((0, 0, z + .3), (0, 0, z + .75), .04, "gold"); [kugel(0, 0, z + .42 + .12 * i, .07 - .012 * i, "gold") for i in range(3)]
def saeule(x, y, z, h=2.0, r=.24, f=R):
    box(x, y, z + .06, r * 3.1, r * 3.1, .12, f, .02); zyl(x, y, z + .17, r * 1.3, .12, f, b=.05); zyl(x, y, z + h / 2, r, h - .4, f, r2=r * .88); [stab((x + r * .98 * math.cos(a), y + r * .98 * math.sin(a), z + .25), (x + r * .87 * math.cos(a), y + r * .87 * math.sin(a), z + h - .22), .028, f) for a in [2 * math.pi * i / 16 for i in range(16)]]; zyl(x, y, z + h - .17, r * 1.05, .1, f, r2=r * 1.35); box(x, y, z + h - .06, r * 3.1, r * 3.1, .12, f, .02)
@w("柱子", 18, 10)
def _():
    saeule(0, 0, .2, 2.0)
    with blass(): box(0, 0, .1, 3.0, 1.0, .2, "grau", .02); box(0, 0, 2.32, 3.0, 1.0, .24, "grau", .02); giebel(3.0, .6, 1.0, "grau", 0, 2.44); [saeule(k * 1.05, 0, .2, 2.0, f="grau") for k in (-1, 1)]
@w("拱门", 20, 12)
def _():
    b, h = 1.5, 1.15
    with blass(): 
        n = 18; o = [(-1.4, 0), (-.75, 0), (-.75, h)] + [(-.75 * math.cos(math.pi * i / n), h + .75 * math.sin(math.pi * i / n)) for i in range(1, n)] + [(.75, h), (.75, 0), (1.4, 0), (1.4, 2.6), (-1.4, 2.6)]; platte(o, .7, "grau", 0, 0, 0, r=.02); box(0, 0, 2.66, 3.0, .85, .14, "grau", .02)
    for i in range(9): a = math.pi * (i + .5) / 9; box(-.92 * math.cos(a), -.05, h + .92 * math.sin(a), .33, .78, .27, R, .03, ry=math.degrees(a))
    [box(k * .92, -.05, .14 + .285 * i, .33, .78, .265, R, .03) for k in (-1, 1) for i in range(4)]
@w("圆顶", 18, 10)
def _():
    with blass(): box(0, 0, .45, 2.4, 1.7, .9, "grau", .03); giebel(1.1, .35, .5, "grau", -.75, .9); saeulen(4, .9, .75, -.95, .1, .07, "grau"); zyl(0, 0, 1.15, .82, .55, "grau"); [box(.8 * math.cos(a), .8 * math.sin(a), 1.15, .14, .14, .36, "dgrau", .02, rz=math.degrees(a)) for a in [2 * math.pi * i / 14 for i in range(14)]]
    rot(rund([(0, .95), (.35, .88), (.65, .62), (.82, .3), (.85, 0), (0, 0)]), R, 0, 0, 1.42); [rohr([(r * math.cos(a), r * math.sin(a), 1.42 + z) for r, z in ((.86, .02), (.83, .3), (.66, .63), (.36, .89), (.02, .97))], .022, "#c23b3b", weich=True) for a in [2 * math.pi * i / 12 for i in range(12)]]; zyl(0, 0, 2.45, .14, .22, R); kugel(0, 0, 2.62, .08, "gold")
@w("四合院", 26, 38)
def _():
    box(0, 0, -.05, 3.2, 3.2, .1, "#d9d3c8", .02); f = "#7a7f8c"; w1 = "#b9a99a"
    def flur(x, y, b, t, rz=0):
        with T(x, y, 0, rz=rz): box(0, 0, .25, b * .9, t * .75, .5, w1, .02); [box(-b * .3 + b * .2 * i, -t * .38, .22, b * .13, .04, .4, R, .01) for i in range(4)]; cdach(0, 0, .5, b, t, .38, f, True, .06, 16, "#5a5f6a")
    flur(0, 1.05, 1.9, .95); flur(-1.1, 0, 1.5, .8, 90); flur(1.1, 0, 1.5, .8, -90); flur(0, -1.15, 1.9, .75); baum(0, 0, 0, .42)
@w("摩天大楼", 22, 8)
def _():
    box(0, 0, 1.0, 1.1, 1.0, 2.0, "blau", .03); box(0, 0, 2.5, .85, .78, 1.0, "blau", .03); box(0, 0, 3.3, .55, .5, .6, "blau", .03); rot([(0, .5), (.25, 0), (0, 0)], "blau", 0, 0, 3.6, n=4, ecken=True, rz=45); stab((0, 0, 4.0), (0, 0, 4.6), .03, "stahl"); fenster(-.5, .5, .25, 1.95, 5, 8, -.51, "#cfeaff"); fenster(-.38, .38, 2.05, 2.95, 4, 4, -.4, "#cfeaff"); fenster(-.24, .24, 3.05, 3.55, 3, 2, -.26, "#cfeaff"); [box(.555, -.4 + .2 * i, .35 + .21 * j, .03, .12, .13, "#cfeaff", .005) for i in range(5) for j in range(8)]; [box(.43, -.28 + .19 * i, 2.16 + .22 * j, .03, .11, .13, "#cfeaff", .005) for i in range(4) for j in range(4)]; box(0, -.51, .12, .3, .05, .24, "schwarz", .01); [(box(x, .1, h / 2, .6, .7, h, "grau", .02), fenster(x - .28, x + .28, .1, h - .1, 3, max(2, int(h / .24)), -.26, "hgrau")) for x, h in ((-1.0, 1.1), (1.0, .8))]
@w("现代", 22, 12, 1)
def _(): box(-.2, .2, .5, 2.6, 1.1, .95, "#a9dcfa", .02); [stab((x, -.36, .05), (x, -.36, .95), .03, "dgrau") for x in (-1.45, -.8, -.15, .5, 1.05)]; box(-.1, .1, 1.02, 3.0, 1.4, .12, "weiss", .02); box(.55, .15, 1.5, 1.7, 1.2, .85, "weiss", .02); box(.55, -.46, 1.5, 1.45, .04, .6, "#5fa8e0", .01); box(.55, .15, 1.98, 1.9, 1.4, .12, R, .02); box(0, 0, -.03, 3.4, 1.9, .08, "#8fcf6a", .02); kugel(-1.45, -.7, .12, .2, "gruen")
@w("古老", 18, 12, 1)
def _():
    f = "#cdbb98"; [box(0, 0, .08 + .16 * i, 3.2 - .3 * i, 1.6 - .25 * i, .16, f, .03) for i in range(2)]
    for x, h in ((-1.05, 1.7), (-.35, 1.7), (.35, 1.05), (1.05, .6)): zyl(x, 0, .32 + h / 2, .2, h, f, r2=.18, rx=0); h > 1.5 and box(x, 0, .32 + h, .5, .5, .1, f, .02)
    box(-.7, 0, 2.17, 1.3, .55, .22, f, .03); zyl(.75, -.75, .2, .19, .7, f, "x", rz=25); [kugel(x, y, z, r, f, (1, .8, .7)) for x, y, z, r in ((.1, -.95, .1, .15), (1.45, -.55, .3, .13), (.35, 0, 1.42, .16))]; rohr([(-1.2, -.18, .4), (-.95, -.24, .8), (-1.15, -.22, 1.2), (-1.0, -.24, 1.6)], .025, "dgruen", weich=True); [kugel(x, -.24, z, .07, "gruen", (1, .4, 1)) for x, z in ((-1.12, .6), (-.92, .85), (-1.18, 1.05), (-1.08, 1.35), (-.95, 1.55))]
