from koerper import *
def dpfeil(p, q, f=R, r=.055, k=.18): m = tuple((a + b) / 2 for a, b in zip(p, q)); pfeil(m, p, f, r, k); pfeil(m, q, f, r, k)
def lineal(l=3.0, n=10, z=0): box(0, 0, z, l, .1, .5, "gelb", .03); [stab((-l / 2 + .15 + (l - .3) * i / n, -.06, z + .22), (-l / 2 + .15 + (l - .3) * i / n, -.06, z + (.02 if i % 5 == 0 else .1)), .014, "schwarz") for i in range(n + 1)]
def label(t, x, z, g=.42, f=R): text(t, g, f, x, -.05, z, d=.03)
@w("米", 14, 10)
def _(): lineal(3.0, n=10, z=-.1); dpfeil((-1.4, 0, .5), (1.4, 0, .5)); label("1 m", 0, .95, .5)
@w("厘米", 14, 10)
def _(): lineal(3.0, n=10, z=-.1); box(-1.2, -.07, -.1, .3, .04, .5, R, .01); label("1 cm", -1.0, .55, .48)
@w("公里", 14, 14)
def _(): box(0, .1, -.7, 3.2, .9, .08, "dgrau", .02); [box(-1.3 + .52 * i, .1, -.65, .28, .06, .02, "weiss", .003) for i in range(6)]; auto(-1.05, .1, -.66, .4, f=G); stab((1.25, .3, -.7), (1.25, .3, .4), .05, "metall"); box(1.1, .25, .5, .95, .08, .5, R, .04); text("1 km", .28, "weiss", 1.1, .18, .5, d=.015); dpfeil((-.55, -.1, -.1), (.85, -.1, -.1))
@w("平方米", 14, 30)
def _(): box(0, 0, -.1, 2.0, 2.0, .1, R, .02); [stab((-1 + .5 * i, -1, -.03), (-1 + .5 * i, 1, -.03), .012, "#ff9a9e") for i in range(5)]; [stab((-1, -1 + .5 * i, -.03), (1, -1 + .5 * i, -.03), .012, "#ff9a9e") for i in range(5)]; text("1 m²", .55, "weiss", 0, 0, .0, rx=35, d=.03); text("1 m", .3, "weiss", 0, -1.25, -.1, rx=60, d=.02); text("1 m", .3, "weiss", 1.35, 0, -.05, rx=60, d=.02)
@w("升", 14, 10)
def _(): box(0, 0, -.2, 1.05, .8, 1.7, "weiss", .04); platte([(-.52, 0), (.52, 0), (.0, .42)], .8, "weiss", 0, 0, .63, r=.03); box(0, -.38, -.35, 1.07, .06, .85, R, .02); text("1 L", .5, "weiss", 0, -.43, -.35, d=.02); zyl(.0, -.3, .85, .14, .16, R, "y")
@w("长度", 20, 18)
def _(): stab((-1.4, 0, 0), (1.4, 0, 0), .16, "holz"); dpfeil((-1.5, 0, -.5), (1.5, 0, -.5)); [stab((k * 1.55, 0, -.7), (k * 1.55, 0, .3), .025, "grau") for k in (-1, 1)]
@w("宽度", 14, 12)
def _(): box(0, .1, 0, 1.7, .5, 2.0, G, .04); [stab((k * .02, -.17, -.9), (k * .02, -.17, .9), .012, "dgrau") for k in (0,)]; [kugel(k * .13, -.2, 0, .06, "dgrau") for k in (-1, 1)]; dpfeil((-.85, -.3, -1.25), (.85, -.3, -1.25))
@w("高度", 14, 10)
def _(): box(-.25, 0, 0, .95, .8, 2.2, G, .04); [box(-.47 + .22 * i, -.41, -.8 + .4 * j, .13, .03, .2, "hblau", .005) for i in range(3) for j in range(5)]; dpfeil((.65, -.3, -1.1), (.65, -.3, 1.1))
@w("深", 14, 14, 1)
def _(): [box(k * 1.05, 0, 0, .8, 1.2, 1.9, "#a08a78", .04) for k in (-1, 1)]; box(0, .5, -.05, 1.4, .2, 1.8, "#8a7564", .02); box(0, 0, -.9, 1.4, 1.2, .1, "#8a7564", .02); box(0, .05, -.2, 1.32, 1.05, 1.35, "#3f9df0", .03); [box(k * 1.05, 0, .97, .82, 1.22, .08, "gruen", .03) for k in (-1, 1)]; pfeil((0, -.65, 1.0), (0, -.65, -.8), R, .08, .24)
@w("厚", 18, 14, 1)
def _(): buch(-.55, .1, -.0, rx=90, s=1.0, f=R, d=.75, rz=0); buch(.95, .1, -.28, rx=90, s=.8, f="grau", d=.14); dpfeil((-1.35, -.6, -.38), (-1.35, -.6, .38), "gelb", .05, .16)
@w("面积", 14, 34, 1)
def _(): platte([(-1.2, -.9), (1.2, -.9), (1.2, .2), (.2, .2), (.2, .9), (-1.2, .9)], .12, R, rx=0, r=.02); stab((-1.2, -.9, .08), (1.2, -.9, .08), .05, "weiss"); [stab(p + (.08,), q + (.08,), .05, "weiss") for p, q in (((1.2, -.9), (1.2, .2)), ((1.2, .2), (.2, .2)), ((.2, .2), (.2, .9)), ((.2, .9), (-1.2, .9)), ((-1.2, .9), (-1.2, -.9)))]
@w("距离", 14, 12, 1)
def _(): [(kugel(k * 1.35, 0, .35, .24, G), rot([(0, -.55), (.17, 0), (0, 0)], G, k * 1.35, 0, .28), kugel(k * 1.35, -.2, .37, .09, "weiss")) for k in (-1, 1)]; dpfeil((-1.05, 0, -.3), (1.05, 0, -.3))
def gewicht(x, y, z, s=1, t="kg", f=R): 
    with T(x, y, z, s=s): rot(rund([(0, .5), (.42, .5), (.55, .35), (.75, -.6), (.7, -.7), (0, -.7)]), f); ring(0, 0, .68, .22, .07, f, "y"); t and text(t, .42, "weiss", 0, -.72, -.15, d=.05, rx=78)
@w("重量", 14, 8)
def _(): gewicht(0, 0, 0, 1.2)
@w("重", 14, 10, 1)
def _(): mensch(0, 0, 0, hemd="blau", li=(-.22, -.62, 1.12), re=(.22, -.62, 1.12), mund="zaehne", augen="strich", brauen="wut", neig=8, **MANN); gewicht(0, -.72, .72, .55)
def feder_(x, y, z, s, f="weiss", ry=25): 
    with T(x, y, z, s=s, ry=ry): platte(weichform([(0, -.75), (.3, -.35), (.34, .3), (.1, .95), (-.12, .95), (-.32, .3), (-.28, -.35)], 6), .06, f, r=.02); stab((0, -.05, -1.15), (0, -.05, .85), .025, "hgrau"); [stab((0, -.05, -.45 + .25 * i), (k * .26, -.05, -.22 + .25 * i), .01, "hgrau") for i in range(5) for k in (-1, 1)]
@w("轻", 14, 10, 1)
def _(): hand_o(0, 0, -.75); feder_(.05, -.1, .55, .85, R)
def hand_o(x, y, z): box(x, y, z, 1.0, .8, .24, "haut", .11); [stab((x - .45, y - .28 + .19 * i, z), (x - 1.0, y - .3 + .2 * i, z + .1), .1, "haut") for i in range(4)]; stab((x + .1, y - .4, z), (x - .3, y - .72, z + .15), .11, "haut"); zyl(x + .75, y, z, .3, .6, "blau", "x")
@w("公斤", 14, 8)
def _(): gewicht(0, 0, 0, 1.2, "1 kg")
def waage(x=0, y=0, z=0, s=1, t="500 g", fn=None):
    with T(x, y, z, s=s): box(0, 0, -.55, 1.8, 1.2, .4, G, .1); box(0, -.6, -.55, .95, .06, .26, "schwarz", .02); text(t, .22, "leucht:#7dff9a", 0, -.65, -.55, d=.01); zyl(0, 0, -.28, .3, .14, "dgrau"); zyl(0, 0, -.17, .95, .1, "stahl"); fn and fn()
@w("克", 14, 26, 1)
def _():
    def f():
        with T(.05, -.05, .16, rx=-62): feder_(0, 0, 0, .88, R, ry=68)
    waage(t="1 g", fn=f)
@w("斤", 14, 12, 1)
def _(): waage(t="500 g", fn=lambda: [kugel(a, b, c, .22, R) for a, b, c in ((-.3, -.1, .08), (.2, -.2, .08), (0, .25, .08), (-.02, 0, .4))])
@w("吨", 14, 10)
def _(): gewicht(-1.4, -.5, -.25, 1.0, None); text("1 t", .82, "weiss", -1.4, -1.28, -.42, d=.05, rx=78); elef(.65, .3, -.95, 1.25)
def elef(x, y, z, s=.62): 
    from w_y5tiere import tier
    tier(G, l=.82, h=.58, b=.52, bein=.45, br=.19, hals=(.6, .22), hr=.35, k=.45, schn=None, ohr=None, schwanz="quaste", huf="grau", s=s, x=x, y=y, z=z, fn=lambda K, Z: ([kugel(K.x - .12, j * .52, K.z + .02, .46, "grau", (.25, .85, 1.05), rz=j * 30) for j in (-1, 1)], rohr([(K.x + .35, 0, K.z - .05), (K.x + .62, 0, K.z - .3), (K.x + .62, 0, K.z - .75), (K.x + .82, 0, K.z - .92)], .14, G, weich=True)))
@w("秤", 14, 12)
def _(): box(0, 0, -.55, 1.8, 1.2, .4, R, .1); zyl(0, -.62, -.52, .3, .08, "weiss", "y"); stab((0, -.68, -.52), (.12, -.68, -.36), .02, "schwarz"); zyl(0, 0, -.28, .3, .14, "dgrau"); rot(rund([(0, -.2), (.6, -.18), (1.0, .05), (1.05, .05), (.95, .05), (0, -.12)]), "stahl")
def haeuf(n, x, z=0, r=.17, f=R): p = []; reihe_ = [1, 2, 3, 4, 5, 6]; [p.append((x + (i - (m - 1) / 2) * r * 2.02, z + (j - 1) * -r * 1.78)) for j, m in enumerate(reihe_) for i in range(m)]; [kugel(a, 0, b, r, f) for a, b in p[-n:]]
@w("多", 14, 8, 1)
def _(): haeuf(21, 0, .35, .24)
@w("少", 14, 12, 1)
def _(): rot(rund([(0, -.3), (.5, -.28), (1.0, .15), (1.05, .25), (.95, .25), (.5, -.15), (0, -.2)]), G); [kugel(x, -.1, .16, .24, R) for x in (-.28, .3)]
def balken(hs, k): [box(-.9 + .6 * i, 0, -.8 + h / 2, .45, .4, h, R if i == len(hs) - 1 else G, .04) for i, h in enumerate(hs)]; a, b = hs[0], hs[-1]; pfeil((-1.0, -.35, -.8 + a + .35), (.95, -.35, -.8 + b + .35), "gelb", .06, .2)
@w("增加", 14, 10, 1)
def _(): balken((.4, .75, 1.1, 1.5), 1)
@w("减少", 14, 10, 1)
def _(): balken((1.5, 1.1, .75, .4), -1)
def fuell(h, linie, f=R, x=0):
    """Messglas: Füllhöhe h, Markierung bei z = linie auf das Glas gedruckt."""
    ob = min(.95, -.85 + h); zyl(x, 0, (-.85 + ob) / 2, .64, ob + .85, f, b=.01); zyl(x, 0, -.89, .66, .08, "#cfe6f5"); ring(x, 0, .95, .65, .03, "#e6f3fb"); ob < .94 and rot([(.65, ob), (.65, .95)], "glas", x, 0, 0)
    a = lambda w, z: (x + .655 * math.sin(math.radians(w)), -.655 * math.cos(math.radians(w)), z)
    rohr([a(w, linie) for w in range(-58, 87, 6)], .03, "gelb"); [rohr([a(w, linie + d) for w in range(-14, 15, 4)], .015, "weiss") for d in (-.6, -.4, -.2, .2, .4) if linie + d < ob - .08 and linie + d > -.75]
@w("够", 14, 10, 1)
def _(): fuell(1.36, .42, x=-.4); haken(1.05, -.25, -.4, .95)
@w("超过", 14, 14, 1)
def _():
    zyl(0, 0, 0, .56, 1.78, R, b=.01); rot([(.68, -.96), (.68, .92)], "klar", n=64); [ring(0, 0, z, .64, .045, "eis") for z in (-.95, .92)]
    a = lambda w, z: (.7 * math.sin(math.radians(w)), -.7 * math.cos(math.radians(w)), z)
    rohr([a(w, .1) for w in range(-58, 87, 6)], .026, "gelb"); [rohr([a(w, .1 + d) for w in range(-14, 15, 4)], .016, "weiss") for d in (-.6, -.4, -.2, .2, .4, .6)]
    platte(weichform([(.25, -.55), (.55, -1.0), (1.15, -1.05), (1.5, -.6), (1.25, -.1), (.7, -.2)]), .05, R, 0, 0, -1.0, rx=0, r=.02)
    q = lambda d, z: (d * math.sin(math.radians(52)), -d * math.cos(math.radians(52)), z)
    rohr([q(.45, .87), q(.62, .93), q(.76, .86), q(.78, .4), q(.77, -.3), q(.79, -.97)], .085, R, weich=True)
@w("至少", 14, 8, 1)
def _(): text("≥", 1.6, R, -.65, 0, 0, d=.12); text("3", 1.5, "weiss", .65, 0, 0, d=.1)
