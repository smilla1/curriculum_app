from verkehr import *
from w_e7restaurant import laden
from w_e5kochen import haken
def fenster(x0, x1, z0, z1, nx, nz, y, f=SCH, d=.04, k=.62):
    dx, dz = (x1 - x0) / nx, (z1 - z0) / nz; [box(x0 + dx * (i + .5), y, z0 + dz * (j + .5), dx * k, d, dz * k, f, .015) for i in range(nx) for j in range(nz)]
def giebel(b, h, t, f, y=.4, z=1.5): platte([(-b / 2, 0), (b / 2, 0), (0, h)], t, f, 0, y, z, r=.03)
def saeulen(n, b, h, y, z=0, r=.1, f="weiss"): [(zyl(-b / 2 + b / (n - 1) * i, y, z + h / 2, r, h, f), box(-b / 2 + b / (n - 1) * i, y, z + h - .04, r * 2.8, r * 2.8, .08, f, .02), box(-b / 2 + b / (n - 1) * i, y, z + .04, r * 2.8, r * 2.8, .08, f, .02)) for i in range(n)]
def tempelbau(zeichen=None, f="weiss", dach="weiss", stufen=3, wand="creme"):
    """Amtliches Gebäude mit Säulen und Giebel."""
    [box(0, .1 - .08 * (stufen - i), .06 + .12 * i, 2.7 - .14 * i, 1.6 - .1 * i, .12, "hgrau", .02) for i in range(stufen)]; z = .12 * stufen
    box(0, .4, z + .65, 2.2, .8, 1.3, wand, .03); saeulen(5, 2.1, 1.25, -.25, z, f=f); box(0, .2, z + 1.36, 2.55, 1.3, .18, f, .03); platte([(-1.3, 0), (1.3, 0), (0, .62)], 1.3, dach, 0, .2, z + 1.45, r=.03); box(0, -.02, z + .5, .45, .05, .95, "dbraun", .02); zeichen and zeichen(0, -.5, z + 1.68)
def buch_auf(x, y, z, s=1, rx=62, f=R):
    """Großes aufgeschlagenes Buch mit Textzeilen, der Kamera zugeneigt."""
    with T(x, y, z, rx, s=s):
        for k in (-1, 1):
            h = lambda u: .07 + .2 * math.sin(math.pi * min(1, u * 1.15)) * (1 - u * .3)
            box(k * .57, 0, -.03, 1.16, 1.62, .07, f, .03); tuch(lambda u, v, k=k: (k * u * 1.05, -.72 + 1.44 * v, h(u)), "weiss", dicke=.07)
            [tuch(lambda u, v, k=k, i=i: (k * (.2 + .68 * u), .42 - .24 * i + .07 * v, h(.19 + .65 * u) + .04), "dgrau", 10, 2, .012) for i in range(4)]
@w("图书馆", 18, 12)
def _():
    with blass(): tempelbau()
    buch_auf(0, -.75, 1.75, .95)
@w("邮局", 18, 12)
def _(): laden(lambda: umschlag(0, -.12, 1.62, .55), "gelb"); briefkasten(1.5, -.35, -.85, .7)
def umschlag(x, y, z, s=1, f="weiss"):
    with T(x, y, z, s=s): box(0, 0, 0, 1.7, .1, 1.1, f, .04); rohr([(-.8, -.07, .5), (0, -.07, -.08), (.8, -.07, .5)], .04, R)
def briefkasten(x, y, z, s=1, f="gelb"):
    with T(x, y, z, s=s): box(0, 0, .3, .15, .15, .6, "dgrau", .03); box(0, 0, 1.0, .7, .5, .9, f, .1); box(0, -.26, 1.2, .45, .04, .08, "schwarz", .01)
@w("药店", 18, 12)
def _(): laden(lambda: (box(0, -.05, 1.65, .9, .16, .3, "leucht:gruen", .03), box(0, -.05, 1.65, .3, .16, .9, "leucht:gruen", .03)), "gruen")
@w("电影院", 18, 12)
def _():
    box(0, .4, .8, 2.4, .9, 1.6, "#5b2a8c", .05); box(0, -.05, 1.55, 2.6, .5, .55, R, .05); box(0, -.32, 1.55, 2.2, .05, .36, "leucht:#fff0c0", .03); text("KINO", .36, R, 0, -.36, 1.55, d=.03); [kugel(-1.2 + .2 * i, -.32, z, .045, "leucht:gelb") for i in range(13) for z in (1.32, 1.79)]; [box(k * .8, -.07, .7, .55, .05, .8, f, .02) for k, f in ((-1, "gelb"), (1, "hblau"))]; box(0, -.07, .55, .7, .05, 1.05, "#2c2333", .03)
    film(0, -.05, 2.3, .42)
def film(x, y, z, r): zyl(x, y, z, r, .14, "dgrau", "y"); [zyl(x + r * .56 * math.cos(a), y - .05, z + r * .56 * math.sin(a), r * .2, .1, "hgrau", "y") for a in [2 * math.pi * i / 5 + .3 for i in range(5)]]; zyl(x, y - .06, z, r * .14, .1, "hgrau", "y")
@w("博物馆", 16, 12)
def _():
    with blass(): box(0, .95, 1.1, 3.4, .1, 2.3, "creme", .02); box(0, .1, -.05, 3.4, 1.8, .1, "grau", .02)
    box(-.75, .87, 1.4, 1.35, .08, 1.05, "gold", .04); box(-.75, .83, 1.4, 1.12, .06, .82, "#8ccdf0", .01); platte([(-.55, -.4), (.55, -.4), (.55, -.05), (.2, .15), (-.1, -.12), (-.35, .05), (-.55, -.1)], .03, "#4f9a55", -.75, .79, 1.4, r=.005); kugel(-.45, .79, 1.62, .1, "gelb", (1, .2, 1))
    box(.85, .35, .42, .75, .75, .84, "weiss", .04); vase(.85, .35, .84, .75, R)
    [(zyl(x, -.6, .04, .16, .06, "gold"), stab((x, -.6, .04), (x, -.6, .7), .04, "gold"), kugel(x, -.6, .74, .07, "gold")) for x in (-1.5, 0, 1.5)]; [rohr([(x, -.6, .66), (x + .4, -.6, .42), (x + .75, -.6, .36), (x + 1.1, -.6, .42), (x + 1.5, -.6, .66)], .05, R, weich=True) for x in (-1.5, 0)]
def vase(x, y, z, s=1, f="blau"):
    with T(x, y, z, s=s): rot(rund([(0, 0), (.3, 0), (.62, .55), (.5, 1.0), (.22, 1.3), (.24, 1.5), (.34, 1.6), (.3, 1.6)]), "gold"); [rot([(r_, z_), (r_ + .012, z_), (r2 + .012, z_ + .1), (r2, z_ + .1)], f) for r_, r2, z_ in ((.6, .62, .45), (.56, .5, .82), (.24, .23, 1.3))]
@w("体育馆", 22, 18)
def _():
    platte([(-1.5, 0), (1.5, 0), (1.5, .75)] + [(1.5 * math.cos(math.radians(a)), .75 + .6 * math.sin(math.radians(a))) for a in range(9, 172, 9)] + [(-1.5, .75)], 1.7, "blau", 0, .5, 0, r=.04); platte([(1.42 * math.cos(math.radians(a)), .78 + .5 * math.sin(math.radians(a))) for a in range(0, 181, 9)], .06, "#a9dcfa", 0, -.36, 0, r=.01); box(0, -.37, .3, .8, .05, .6, "#2c3a52", .03); 
    kugel(1.35, -.75, .35, .35, "orange"); [ring(1.35, -.75, .35, .353, .012, "schwarz", a, ry=r) for a, r in (("y", 0), ("x", 20), ("z", 0))]
@w("警察局", 18, 12)
def _(): box(0, .4, .8, 2.4, .9, 1.6, "weiss", .05); box(0, .4, 1.68, 2.6, 1.05, .16, "blau", .04); box(0, -.08, 1.35, 1.7, .08, .36, "blau", .03); text("POLICE", .28, "weiss", 0, -.13, 1.35, d=.02); fenster(-1.15, -.4, .4, 1.1, 1, 1, -.06); fenster(.4, 1.15, .4, 1.1, 1, 1, -.06); box(0, -.06, .5, .55, .05, .95, "dblau", .03); blaulicht(0, .1, 1.8, .7); auto(1.6, -.8, 0, .5, f="weiss"); box(1.6, -.8, .26, 1.3, .54, .08, "blau", .01); blaulicht(1.5, -.8, .67, .35)
@w("学校", 18, 12)
def _(): box(0, .4, .65, 3.0, .9, 1.3, "#e8734a", .04); box(0, .3, 1.1, 1.0, 1.1, 2.1, "#e8734a", .04); platte([(-.65, 0), (.65, 0), (0, .5)], 1.2, "dbraun", 0, .3, 2.15, r=.03); [box(k * 1.0, .4, 1.36, 1.1, 1.0, .12, "dbraun", .03) for k in (-1, 1)]; uhr(0, -.27, 1.72, .28); [fenster(a, a + .95, .3, 1.15, 2, 2, -.06, "#a9dcfa") for a in (-1.48, .53)]; box(0, -.27, .42, .55, .05, .85, "gruen", .03); stab((0, .3, 2.6), (0, .3, 3.1), .03, "stahl"); platte([(0, 0), (.45, -.1), (0, -.28)], .03, R, .02, .3, 3.08)
@w("大楼", 24, 14)
def _(): box(0, 0, 1.6, 1.3, 1.2, 3.2, "blau", .04); fenster(-.6, .6, .5, 3.1, 4, 8, -.61, "#cfeaff"); [box(.655, -.6 + .3 * (i + .5), .5 + .325 * (j + .5), .04, .19, .2, "#cfeaff", .01) for i in range(4) for j in range(8)]; box(0, -.62, .22, .5, .05, .42, "schwarz", .02); box(0, 0, 3.25, 1.4, 1.3, .1, "dblau", .02)
    
@w("市政府", 18, 12)
def _(): box(0, .4, .75, 3.2, 1.0, 1.5, "creme", .04); saeulen(4, 1.0, 1.3, -.25, .15, .08); box(0, -.05, 1.52, 1.35, .7, .14, "weiss", .02); giebel(1.4, .4, .7, "weiss", -.05, 1.6); fenster(-1.55, -.65, .25, 1.35, 2, 2, -.12); fenster(.65, 1.55, .25, 1.35, 2, 2, -.12); box(0, .4, 1.55, 3.3, 1.1, .1, "hgrau", .02); box(0, .4, 2.0, .6, .6, .9, "creme", .03); uhr(0, .08, 2.1, .2); rot([(0, .5), (.42, 0), (0, 0)], "dgruen", 0, .4, 2.45, n=4, ecken=True, rz=45); stab((0, .4, 2.9), (0, .4, 3.35), .025, "stahl"); platte([(0, 0), (.42, 0), (.42, -.26), (0, -.26)], .03, R, .02, .4, 3.33, r=.005)
@w("教堂", 20, 12)
def _(): box(.45, .45, .6, 1.7, 1.0, 1.2, "creme", .03); platte([(-.6, 0), (.6, 0), (0, .7)], 1.75, "ziegel", .45, .45, 1.18, rz=90, r=.03); box(-.65, .35, 1.05, .8, .8, 2.1, "creme", .03); rot([(0, 1.3), (.62, 0), (0, 0)], "ziegel", -.65, .35, 2.1, n=4, ecken=True, rz=45); stab((-.65, .35, 3.35), (-.65, .35, 3.85), .04, "gold"); stab((-.82, .35, 3.68), (-.48, .35, 3.68), .04, "gold"); platte([(-.18, 0), (.18, 0), (.18, .5), (0, .72), (-.18, .5)], .05, "dbraun", -.65, -.06, 0, r=.01); uhr(-.65, -.05, 1.65, .2); [platte([(-.12, 0), (.12, 0), (.12, .4), (0, .58), (-.12, .4)], .05, "blau", x, -.06, .4, r=.01) for x in (.1, .5, .9)]
@w("法院", 18, 12)
def _(): tempelbau(lambda x, y, z: waage(x, y - .05, z + .55, .55))
def waage(x, y, z, s=1, f="gold"):
    with T(x, y, z, s=s): stab((0, 0, -.7), (0, 0, .9), .06, f); kugel(0, 0, .98, .1, f); stab((-.95, 0, .72), (.95, 0, .72), .05, f); zyl(0, 0, -.75, .4, .12, f); [(stab((k * .9, 0, .7), (k * .9 + j * .3, 0, .0), .018, f), rot([(0, -.18), (.22, -.12), (.36, 0), (0, 0)], f, k * .9, 0, 0)) for k in (-1, 1) for j in (-1, 1)]
@w("大使馆", 18, 12)
def _():
    box(0, .4, .8, 2.4, .9, 1.6, "creme", .05); box(0, .4, 1.66, 2.6, 1.05, .14, "weiss", .03); saeulen(2, .95, 1.15, -.25, 0, .08); box(0, -.12, 1.2, 1.25, .5, .12, "weiss", .02); fenster(-1.15, -.55, .3, 1.4, 1, 2, -.06); fenster(.55, 1.15, .3, 1.4, 1, 2, -.06); box(0, -.06, .5, .5, .05, .95, "dbraun", .02); stab((0, .1, 1.7), (0, .1, 2.95), .03, "stahl"); platte([(0, 0), (1.0, 0), (1.0, -.64), (0, -.64)], .05, R, .03, .1, 2.92, r=.01); stern(.22, .05, 2.74, .15); [stern(.45, .05, 2.86 - .11 * i, .045) for i in range(3)]
    zaun_(-1.5, 1.5, -.75)
def stern(x, y, z, r, f="gelb"): platte([((r if i % 2 == 0 else r * .42) * math.sin(math.pi * i / 5), (r if i % 2 == 0 else r * .42) * math.cos(math.pi * i / 5)) for i in range(10)], .05, f, x, y, z, r=.005)
def zaun_(a, b, y, f="dgrau"): [stab((a + .15 * i, y, 0), (a + .15 * i, y, .45), .02, f) for i in range(int((b - a) / .15) + 1)]; [stab((a, y, z), (b, y, z), .02, f) for z in (.12, .36)]
@w("幼儿园", 18, 14)
def _(): box(-.3, .4, .6, 1.9, .9, 1.2, "gelb", .05); platte([(-1.15, 0), (1.15, 0), (0, .7)], 1.1, R, -.3, .4, 1.2, r=.04); box(-.3, -.07, .42, .45, .05, .82, "blau", .03); [zyl(-.3 + k * .62, -.07, .7, .22, .06, f, "y") for k, f in ((-1, "gruen"), (1, "#ff8dc0"))]; sonne_(-.3, -.18, 1.5)
def sonne_(x, y, z): kugel(x, y, z, .17, "gelb", (1, .4, 1)); [stab((x + .22 * math.cos(a), y, z + .22 * math.sin(a)), (x + .3 * math.cos(a), y, z + .3 * math.sin(a)), .025, "gelb") for a in [math.pi / 4 * i for i in range(8)]]
@w("购物中心", 18, 12)
def _():
    box(0, .55, 1.0, 3.6, 1.1, 2.0, "hgrau", .05); box(0, .55, 2.03, 3.75, 1.2, .12, "weiss", .03); box(0, .0, 1.0, 3.6, .1, .08, "weiss", .02)
    for z in (.12, 1.1):
        for i, x in enumerate((-1.22, 0, 1.22)):
            if z < 1 and x == 0: continue
            box(x, -.02, z + .36, 1.0, .06, .68, "#fff0c0", .02); n = 6; f = ("blau", "gruen", "orange", "lila", R, "tuerkis")[i + (3 if z > 1 else 0)] if False else "blau"
            [platte([(x - .55 + 1.1 / n * j, 0), (x - .55 + 1.1 / n * (j + 1), 0), (x - .55 + 1.1 / n * (j + 1), -.3), (x - .55 + 1.1 / n * j, -.3)], .05, f if j % 2 else "weiss", 0, -.04, z + .82, rx=50, r=.01) for j in range(n)]
    from w_s4kaufen import shirt
    shirt(-1.22, -.1, .36, .22, R); shirt(1.22, -.1, .36, .22, "gelb"); buch(0, -.1, 1.38, s=.25, f=R, rz=0); kugel(-1.22, -.1, 1.36, .15, "gelb"); tuete_(1.22, -.1, 1.36, .28, R)
    box(0, -.06, .45, .95, .1, .9, "dgrau", .03); [box(k * .22, -.12, .43, .38, .05, .8, "#a9dcfa", .02) for k in (-1, 1)]
    box(0, .3, 2.5, 3.0, .16, .62, R, .06); text("SHOPPING", .46, "weiss", 0, .2, 2.5, d=.025)
def tuete_(x, y, z, s=1, f=R, schrift=None):
    with T(x, y, z, s=s): platte([(-.5, -.55), (.5, -.55), (.55, .5), (-.55, .5)], .45, f, r=.03); [rohr([(-.25, y_, .48), (-.22, y_, .85), (.22, y_, .85), (.25, y_, .48)], .035, "weiss", weich=True) for y_ in (-.18, .18)]; schrift and schrift()
@w("广场", 20, 36)
def _():
    box(0, 0, -.06, 3.4, 2.8, .12, "#e6cfa8", .03); [box(0, y, .005, 3.3, .03, .02, "#c9ae82", .003) for y in (-.95, -.32, .32, .95)]; [box(x, 0, .005, .03, 2.7, .02, "#c9ae82", .003) for x in (-1.1, -.37, .37, 1.1)]; brunnen(0, 0, 0, .5)
    for x, y in ((-1.4, 1.1), (1.4, 1.1)): baum(x, y, 0, .5)
    mensch(-1.0, -.7, 0, s=.36, hemd=R, **MANN); mensch(1.1, -.6, 0, s=.36, hemd="blau", rock="blau", **FRAU)
def brunnen(x, y, z, s=1):
    with T(x, y, z, s=s):
        rot([(0, 0), (1.1, 0), (1.2, .1), (1.2, .4), (1.05, .4), (1.05, .28), (0, .28)], "beton"); zyl(0, 0, .3, 1.04, .04, "wasser"); zyl(0, 0, .65, .14, .8, "beton"); rot([(0, 1.0), (.2, 1.0), (.6, 1.2), (.62, 1.27), (.55, 1.25), (0, 1.2)], "beton"); zyl(0, 0, 1.23, .5, .05, "wasser"); stab((0, 0, 1.2), (0, 0, 1.75), .07, "wasser")
        [rohr([(0, 0, 1.72), (.22 * math.cos(a), .22 * math.sin(a), 1.9), (.45 * math.cos(a), .45 * math.sin(a), 1.3)], .035, "wasser", weich=True) for a in [2 * math.pi * i / 7 for i in range(7)]]; [rohr([(.58 * math.cos(a), .58 * math.sin(a), 1.25), (.78 * math.cos(a), .78 * math.sin(a), 1.1), (.86 * math.cos(a), .86 * math.sin(a), .32)], .04, "wasser", weich=True) for a in [2 * math.pi * i / 9 for i in range(9)]]
@w("路灯", 18, 8)
def _(): zyl(0, 0, .08, .24, .16, "dgrau"); stab((0, 0, .1), (0, 0, 2.6), .06, "dgrau"); rohr([(0, 0, 2.55), (.1, 0, 2.95), (.5, 0, 3.05), (.75, 0, 2.9)], .05, "dgrau", weich=True); rot([(0, .3), (.12, .28), (.32, 0), (.28, 0), (0, .1)], "dgrau", .78, 0, 2.62); kugel(.78, 0, 2.6, .2, "leucht:gelb")
@w("喷泉", 18, 16)
def _(): brunnen(0, 0, 0)
@w("雕像", 18, 8)
def _():
    box(0, 0, .15, 1.2, 1.1, .3, "beton", .03); box(0, 0, .65, .9, .8, .8, "beton", .03); box(0, -.42, .65, .5, .04, .25, "gold", .01)
    f = "#5fae9a"; mensch(0, 0, 1.05, s=.95, hemd=f, hose=f, schuh=f, haut_=f, haar=f, re=(.45, -.3, 1.75), stil="kurz")
@w("广告牌", 20, 8)
def _():
    from w_e6mahlzeit import burger
    [stab((x, .1, 0), (x, .1, 1.2), .07, "stahl") for x in (-.75, .75)]; box(0, 0, 2.0, 2.6, .16, 1.55, "dgrau", .05); box(0, -.07, 2.0, 2.4, .08, 1.35, "gelb", .03); burger(-.55, -.12, 1.95, .42); text("SALE", .42, R, .5, -.12, 2.15, d=.03); text("-50%", .3, R, .5, -.12, 1.72, d=.03); [stab((x, -.1, 2.85), (x, -.4, 3.0), .03, "dgrau") for x in (-.7, .7)]
@w("公共厕所", 18, 12)
def _():
    box(0, .4, .75, 2.2, .9, 1.5, "hblau", .05); box(0, .4, 1.56, 2.4, 1.1, .14, "blau", .04); [box(k * .55, -.07, .52, .55, .05, 1.0, "weiss", .03) for k in (-1, 1)]; 
    for k, f in ((-1, "blau"), (1, R)):
        x = k * .55; kugel(x, -.14, 1.3, .09, f); stab((x, -.14, 1.12), (x, -.14, 1.0), .07, f); k > 0 and platte([(-.06, .12), (.06, .12), (.15, -.1), (-.15, -.1)], .05, f, x, -.14, 1.0, r=.01); [stab((x + j * .04, -.14, .98), (x + j * .05, -.14, .82), .035, f) for j in (-1, 1)]
    box(0, -.05, 1.85, .7, .1, .4, "weiss", .04); text("WC", .32, "blau", 0, -.12, 1.85, d=.02)
@w("小巷", 0, 14)
def _():
    for k, f in ((-1, "ziegel"), (1, "#e9d9b4")):
        X = k * 1.12; box(X, .6, 1.2, 1.24, 3.0, 2.4, f, .03); box(X, .6, 2.43, 1.36, 3.12, .1, "dbraun", .03); box(X, .6, 1.2, 1.28, 3.04, .07, "weiss", .015)
        [box(k * .49, y, z, .04, .4, .45, SCH, .02) for y in (-.3, .6) for z in (.65, 1.8)]
        fe = lambda x, z: (box(x, -.91, z, .42, .05, .56, "weiss", .02), box(x, -.935, z, .33, .04, .47, SCH, .015), box(x, -.96, z, .03, .02, .47, "weiss", .004), box(x, -.96, z, .33, .02, .03, "weiss", .004))
        [fe(X + j * .28, 1.8) for j in (-1, 1)]; fe(X + k * .28, .72); T_ = X - k * .28; box(T_, -.91, .48, .44, .05, .96, "weiss", .02); box(T_, -.935, .46, .35, .05, .88, "braun", .015); kugel(T_ + .12, -.97, .46, .03, "gold")
    box(0, .6, -.03, 1.1, 3.4, .1, "#8d8896", .02); [box(-.36 + .24 * i, -1.0 + .35 * j, .025, .2, .3, .03, "#a9a7b0", .02) for i in range(4) for j in range(9)]; rohr([(-.5, .2, 2.05), (0, .2, 1.88), (.5, .2, 2.05)], .015, "schwarz", weich=True); [platte([(-.09, 0), (.09, 0), (.07, -.25), (-.07, -.25)], .02, f, x, .2, 1.96) for x, f in ((-.25, R), (0, "gelb"), (.25, "blau"))]
@w("城市", 24, 18)
def _(): box(0, 0, -.05, 3.8, 2.2, .1, "#8fcf6a", .03); [(box(x, y, h / 2, a, .55, h, f, .03), fenster(x - a / 2 + .04, x + a / 2 - .04, .2, h - .1, 3, max(2, int(h / .28)), y - .28, "#fff0b0")) for x, y, a, h, f in ((-1.4, .5, .65, 1.5, "blau"), (-.6, .65, .7, 2.6, "#5b6f9c"), (.2, .55, .6, 1.9, R), (.95, .6, .7, 3.0, "#3f8f9c"), (1.55, .2, .5, 1.3, "orange"), (-1.1, -.35, .55, .9, "gelb"), (.5, -.3, .6, 1.1, "gruen"))]; box(0, -.85, .01, 3.7, .4, .03, "#5d5a68", .01); auto(-.3, -.85, .03, .24)
@w("公园", 22, 28)
def _():
    box(0, 0, -.06, 3.4, 2.4, .12, "#7fcf5a", .05); haut(lambda u, v: (-1.65 + 3.3 * u, .35 * math.sin(u * 5) - .4 + (v - .5) * .4, .015), "#e6cfa8", 30, 4, .03); [baum(x, y, 0, s) for x, y, s in ((-1.2, .75, .85), (1.25, .7, .95), (.1, .9, .7))]; box(-.25, .32, .28, .9, .28, .07, "holz", .02); box(-.25, .46, .52, .9, .06, .3, "holz", .02); [stab((x, .32, 0), (x, .32, .28), .03, "dgrau") for x in (-.6, .1)]; platte(oval_(.55, .32), .05, "wasser", .95, -.75, .01, rx=0); [blume(x, y, 0, .25, f, .45) for x, y, f in ((-1.2, -.9, R), (-.9, -1.0, "gelb"), (-.55, -.95, "rosa"))]
def oval_(a, b): from essen import oval; return oval(a, b)
@w("郊区", 24, 26)
def _():
    box(0, 0, -.06, 3.8, 2.4, .12, "#7fcf5a", .05); box(0, -.45, .01, 3.8, .45, .03, "#5d5a68", .01); [haus(x, .45, 0, .42, dach=d) for x, d in ((-1.25, R), (0, "blau"), (1.25, "orange"))]
    with blass(): [box(-1.4 + .42 * i, 2.2, h / 2 - .1, .36, .3, h, "grau", .02) for i, h in enumerate((1.5, 2.2, 1.8, 2.6, 2.0, 1.6))]
    baum(-.62, -.95, 0, .42); baum(.65, .6, 0, .42); auto(.6, -.45, .02, .26)
@w("农村", 24, 26)
def _():
    box(0, 0, -.06, 3.8, 2.6, .12, "#8fcf5a", .05); [box(-1.25 + .28 * i, -.6, .03, .14, 1.1, .12, "#a9742f" if i % 2 else "gelb", .04) for i in range(7)]; box(1.0, .5, .5, 1.1, .9, 1.0, R, .03); platte([(-.65, 0), (-.45, .35), (0, .6), (.45, .35), (.65, 0)], 1.0, "dbraun", 1.0, .5, 1.0, r=.03); box(1.0, .03, .35, .45, .05, .65, "weiss", .02); [stab((.8, -.01, .05), (1.2, -.01, .65), .025, R), stab((1.2, -.01, .05), (.8, -.01, .65), .025, R)]; baum(-1.4, .7, 0, .8); kuh(-.35, .6, 0, .42); zaun(1.0, -.7, 0, 1.4, 6, .35)
def kuh(x, y, z, s=1):
    with T(x, y, z, s=s): box(0, 0, .95, 1.5, .65, .7, "weiss", .2); [kugel(a, b, c, .2, "schwarz", (1.2, .5, 1)) for a, b, c in ((-.3, -.3, 1.05), (.3, -.3, .85))]; [stab((a, b, .7), (a, b, .08), .1, "weiss") for a in (-.55, .55) for b in (-.2, .2)]; kugel(.95, 0, 1.3, .3, "weiss", (1.2, .85, 1)); kugel(1.2, 0, 1.2, .19, "rosa"); [kugel(.95, k * .28, 1.45, .12, "schwarz", (.6, 1.3, .6)) for k in (-1, 1)]; [kugel(1.12, k * .2, 1.4, .045, "schwarz") for k in (-1, 1)]; [stab((.85, k * .12, 1.55), (.88, k * .2, 1.75), .04, "creme") for k in (-1, 1)]; rohr([(-.75, 0, 1.15), (-.95, 0, .9), (-.95, 0, .6)], .03, "weiss", weich=True)
@w("热闹", 18, 14, 1)
def _():
    q = [(-1.15, 0, R, MANN), (-.4, -.35, "gelb", FRAU), (.4, -.35, "blau", MANN), (1.15, 0, "gruen", FRAU), (0, .45, "orange", JUNGE), (-.8, .5, "lila", MANN), (.8, .5, "rosa", MAED)]
    [mensch(x, y, 0, hemd=f, rock=f if t in (FRAU, MAED) else None, li=(-.5, -.2, 1.45 if i % 2 else .8), re=(.5, -.2, 1.55 if i % 3 == 0 else .8), mund="froh", **t) for i, (x, y, f, t) in enumerate(q)]; [laterne_(x, .6, 2.55) for x in (-1.1, 0, 1.1)]; rohr([(-1.6, .6, 2.95), (-1.1, .6, 2.85), (0, .6, 2.8), (1.1, .6, 2.85), (1.6, .6, 2.95)], .02, "dbraun", weich=True)
def laterne_(x, y, z): kugel(x, y, z, .24, R, (1.1, 1.1, .85)); [zyl(x, y, z + k * .2, .11, .06, "gold") for k in (-1, 1)]; stab((x, y, z - .22), (x, y, z - .4), .025, "gelb")
@w("安静", 14, 6, 1)
def _(): kopf(mund="klein", augen="zu"); stab((.0, -1.25, -.95), (.0, -1.2, -.35), .1, "haut"); kugel(0, -1.18, -1.05, .24, "haut", (1.1, .7, .9)); stab((0, -1.2, -1.2), (.45, -1.2, -1.6), .15, R)
@w("方便", 18, 24, 1)
def _(): zyl(0, 0, -.04, 1.35, .06, "#d9f2c4"); ring(0, 0, 0, 1.35, .035, "gruen"); haus(0, .1, 0, .5); bus(-.95, -.55, 0, .26, f=R); wagen_(1.0, -.5, 0, .45); haken(.95, .2, 1.35, .9)
def wagen_(x, y, z, s=1, f="rot"):
    """Einkaufswagen, Griff links."""
    with T(x, y, z, s=s):
        o_ = [(-.75, -.4, 1.05), (.8, -.34, .95), (.8, .34, .95), (-.75, .4, 1.05)]; u = [(-.6, -.33, .5), (.65, -.28, .55), (.65, .28, .55), (-.6, .33, .5)]; m = lambda p, q, t: tuple(a + (b - a) * t for a, b in zip(p, q))
        [stab(k[i], k[(i + 1) % 4], .035, f) for k in (o_, u) for i in range(4)]; [stab(m(o_[i], o_[(i + 1) % 4], t), m(u[i], u[(i + 1) % 4], t), .018, "stahl") for i in range(4) for t in [j / 7 for j in range(8)]]; [stab(m(m(o_[i], u[i], h), m(o_[(i + 1) % 4], u[(i + 1) % 4], h), 0), m(o_[(i + 1) % 4], u[(i + 1) % 4], h), .015, "stahl") for i in range(4) for h in (.33, .66)]; [stab(m(u[0], u[1], t), m(u[3], u[2], t), .015, "stahl") for t in [j / 6 for j in range(7)]]
        [stab((-.75, k * .4, 1.05), (-1.05, k * .4, 1.2), .035, "stahl") for k in (-1, 1)]; stab((-1.05, -.42, 1.2), (-1.05, .42, 1.2), .06, f); [(rohr([(-.6, k * .33, .5), (-.75, k * .33, .22), (.7, k * .3, .22)], .03, "stahl"), [zyl(a, k * .32, .1, .1, .07, "schwarz", "y") for a in (-.7, .65)]) for k in (-1, 1)]
@w("居民", 20, 12)
def _():
    with blass(): box(0, .5, 1.3, 2.4, .9, 2.6, "grau", .04)
    platte([(-1.2, 0), (1.2, 0), (0, .78)], .86, "hgrau", 0, .5, 2.58, r=.02); [box(k * .69, .5, 2.99, 1.72, 1.12, .14, "ziegel", .03, ry=k * 33) for k in (-1, 1)]
    for i, (x, z, t, f) in enumerate(((-.7, 1.95, MANN, R), (.7, 1.95, FRAU, "gelb"), (-.7, .95, OMA, "lila"), (.7, .95, JUNGE, "blau"))): box(x, .03, z, .8, .06, .75, "#fff0b0", .03); kopf(x, -.12, z + .05, .22, **{k: v for k, v in t.items() if k in ("stil", "haar", "brille", "falten")}); platte([(-.3, -.02), (.3, -.02), (.2, .17), (-.2, .17)], .14, f, x, -.1, z - .34, r=.04); box(x, -.05, z - .39, .95, .2, .07, "weiss", .02)
@w("市民", 18, 12, 1)
def _():
    with blass(): [box(-1.35 + .54 * i, 1.0, h / 2, .5, .4, h, "grau", .02) for i, h in enumerate((1.9, 2.6, 2.1, 2.9, 2.3, 1.8))]
    [mensch(x, y, 0, hemd=f, rock=f if t is FRAU else None, **t) for x, y, f, t in ((-.85, 0, R, FRAU), (0, -.2, R, MANN), (.85, 0, R, OPA))]
@w("噪音", 14, 8, 1)
def _(): kopf(-.4, 0, 0, .9, augen="zu", mund="zaehne", brauen="wut"); [(stab((-.4 + k * 1.0, -.55, -.75), (-.4 + k * .92, -.1, .02), .16, R), kugel(-.4 + k * .9, -.12, .05, .23, "haut")) for k in (-1, 1)]; box(1.45, -.2, .1, .8, .5, 1.3, "schwarz", .06); zyl(1.45, -.47, -.12, .3, .08, "dgrau", "y"); zyl(1.45, -.5, -.12, .16, .08, "hgrau", "y"); zyl(1.45, -.47, .45, .16, .08, "dgrau", "y"); blitz(.85, -.4, .85, .5)
@w("拥挤", 20, 30, 1)
def _(): [mensch(-1.0 + .5 * i + .25 * (j % 2), -.7 + .42 * j, .12 if (i, j) == (2, 0) else 0, s=.62, hemd=R if (i, j) == (2, 0) else "grau", **(dict(MANN) if (i, j) == (2, 0) else {**dict(MANN), "haut_": "grau", "haar": "dgrau", "hose": "grau"})) for i in range(5) for j in range(4)]
