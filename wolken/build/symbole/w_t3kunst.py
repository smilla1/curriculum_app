from sport import *
from essen import weichform
from w_b1schule import pinsel, zeichen_
from w_b3berufe import naehmaschine
from w_t2kino import bild_berg
from mehr import *
def rahmen(x=0, y=0, z=0, b=1.8, h=1.4, f="gold", fn=None): box(x, y, z, b + .28, .14, h + .28, f, .05); box(x, y - .05, z, b, .08, h, "creme", .01); fn and fn()
def staffelei(x=0, y=0, z=0, s=1, fn=None):
    with T(x, y, z, s=s): [stab((k * .6, -.1, 0), (k * .15, .1, 2.1), .05, "holz") for k in (-1, 1)]; stab((0, .7, 0), (0, .1, 1.9), .05, "holz"); box(0, -.12, .72, 1.4, .16, .07, "holz", .02); box(0, -.05, 1.3, 1.35, .07, 1.05, "weiss", .01); fn and fn()
def sonnenbild(x, y, z, b, h): bild_berg(x, y, z, b, h)
@w("艺术", 14, 10, 1)
def _():
    rahmen(-.55, .45, .55, 1.6, 1.25, "gold", lambda: sonnenbild(-.55, .36, .55, 1.55, 1.2))
    S_ = "#e3e1da"; box(.75, -.25, -.85, .8, .7, .75, "dgrau", .03); rot(rund([(0, -.02), (.3, -.02), (.2, .12), (.16, .3), (0, .3)]), S_, .75, -.25, -.45); kugel(.75, -.25, -.12, .42, S_, (1.15, .7, .62)); zyl(.75, -.25, .2, .13, .3, S_); kopf(.75, -.25, .58, .36, rz=-18, haar="#cfccc2", haut_=S_, stil="locken", mund="gerade")
def vase_a(x, y, z, s): rot(rund([(0, 0), (.25, 0), (.42, .4), (.35, .8), (.16, 1.0), (.17, 1.15), (.24, 1.22), (.18, 1.22)]), R, x, y, z); [ring(x, y, z + h, r, .03, "gold") for h, r in ((.3, .41), (.72, .39))]
@w("画", 14, 10)
def _():
    from w_b1schule import pinsel
    rahmen(-.15, .15, .2, 2.0, 1.5, "gold", lambda: sonnenbild(-.15, .06, .2, 1.95, 1.45)); palette(.55, -.4, -.75, .62)
    with T(1.05, -.55, -.35, s=1.7): pinsel((.28, 0, .62), (-.12, 0, -.2), R)
@w("画画", 14, 10)
def _(): staffelei(.55, .2, 0, .95, lambda: (blume(0, -.12, .95, .5, R, .8))); mensch(-.75, -.1, 0, hemd="blau", re=(.55, -.2, 1.35), **FRAU); pinsel((-.3, -.32, 1.25), (.12, -.05, 1.55))
@w("作品", 14, 10, 1)
def _(): box(0, 0, -.7, 1.1, 1.0, .9, "weiss", .03); vase_a(0, 0, -.25, 1); box(0, -.52, -.65, .5, .03, .22, "gold", .01)
@w("展览", 16, 14)
def _(): box(0, .9, 1.0, 3.4, .1, 2.0, "creme", .02); box(0, 0, -.05, 3.4, 1.9, .1, "holz", .02); [rahmen(x, .8, 1.25, .75, .6, "gold", lambda x=x, f=f: (box(x, .73, 1.25, .72, .03, .57, f, .005), kugel(x, .7, 1.25, .16, g, (1, .3, 1)))) for x, f, g in ((-1.1, "hblau", "gelb"), (0, "rosa", R), (1.1, "gruen", "weiss"))]; [mensch(x, -.2, 0, 180, hemd=f, s=.68, **t) for x, f, t in ((-.35, R, MANN), (.3, "blau", FRAU))]; [(stab((x, .35, 0), (x, .35, .5), .03, "gold"), kugel(x, .35, .52, .05, "gold")) for x in (-1.4, -.6, .6, 1.4)]; [stab((a, .35, .45), (b, .35, .45), .025, R) for a, b in ((-1.4, -.6), (.6, 1.4))]
@w("画家", 14, 10)
def _(): mensch(-.0, 0, 0, hemd="weiss", re=(.5, -.35, 1.4), li=(-.45, -.35, 1.0), **MANN); barett(0, 0, 1.93); pinsel((.38, -.4, 1.2), (.75, -.45, 1.75)); palette(-.6, -.48, 1.05, .38); [kugel(x, -.29, z, .05, f, (1, .5, 1)) for x, z, f in ((.1, .95, R), (-.08, .8, "blau"), (.12, .72, "gelb"))]
def barett(x, y, z, f=R): kugel(x - .05, y, z, .42, f, (1.1, 1, .38), ry=-10); stab((x, y, z + .1), (x, y, z + .22), .03, f)
def palette(x, y, z, s): 
    with T(x, y, z, s=s): platte(weichform([(-1.05, .1), (-.7, .7), (.1, .8), (.9, .5), (1.05, -.1), (.6, -.35), (.35, -.7), (-.4, -.75), (-.95, -.4)]), .12, "holz", r=.04); [kugel(x, -.1, z, .2, f, (1, .4, 1)) for x, z, f in ((-.7, .2, R), (-.35, .5, "gelb"), (.1, .55, "gruen"), (.55, .35, "blau"), (-.6, -.25, "lila"))]
@w("油画", 14, 10)
def _(): rahmen(-.1, .1, .1, 1.5, 1.5, "gold", lambda: (box(-.1, .01, .1, 1.48, .03, 1.48, "#2f6b8f", .005), [bluete(x, -.08, z, 1.0, "gelb", "dbraun", 8, rx=85) for x, z in ((-.4, .4), (.25, .3), (-.1, -.05))], rot(rund([(0, 0), (.22, 0), (.3, .25), (.2, .42), (0, .42)]), "weiss", -.1, 0, -.6))); tube(.95, -.45, -.65, .9, 65)
def tube(x, y, z, s, ry, f=R):
    with T(x, y, z, ry=ry, s=s): haut(lambda u, v: ((.17) * math.cos(2 * math.pi * u), (.17 * (1 - v) + .02) * math.sin(2 * math.pi * u), -.1 - .8 * v), "stahl", 24, 6, .02); zyl(0, 0, -.45, .175, .3, f, r2=.175); zyl(0, 0, .0, .1, .16, "weiss")
@w("水彩", 16, 32)
def _():
    box(-.25, 0, 0, 2.3, 1.1, .16, "schwarz", .06); [zyl(-1.15 + .36 * i, .22 - .44 * j, .09, .15, .05, f) for i in range(6) for j, f in enumerate(((R, "orange", "gelb", "gruen", "blau", "lila")[i], ("rosa", "braun", "#ffe9a0", "dgruen", "hblau", "schwarz")[i]))]; pinsel((1.0, -1.0, .75), (-.4, -.95, .05), "blau")
    rot(rund([(0, 0), (.3, 0), (.32, .08), (.32, .75), (.26, .95), (.13, 1.1), (.13, 1.22), (0, 1.22)]), "#4fb4ee", 1.35, .25, -.08); zyl(1.35, .25, 1.24, .16, .16, "weiss"); haut(lambda u, v: (1.35 + .335 * math.sin((u - .5) * 3), .25 - .335 * math.cos((u - .5) * 3), .28 + .3 * v), "weiss", 20, 3, .02); tropfen(1.35, -.12, .33, .2, "blau")
@w("雕塑", 16, 8)
def _(): 
    f = "#e2dfd8"; box(0, 0, -1.05, .95, .85, .35, "grau", .03); rot(rund([(0, -.9), (.55, -.88), (.62, -.55), (.35, -.25), (.2, -.15), (.2, .1), (0, .1)]), f); kugel(0, 0, .42, .46, f, (.88, .95, 1.1)); kugel(0, -.47, .4, .07, f, (.8, 1, 1.6)); [(kugel(k * .16, -.39, .5, .06, "#c8c4ba", (1.2, .5, .7)), rohr([(k * .08, -.42, .58), (k * .18, -.43, .62), (k * .28, -.38, .58)], .03, f, weich=True)) for k in (-1, 1)]; rohr([(-.1, -.43, .2), (0, -.46, .18), (.1, -.43, .2)], .035, "#c8c4ba", weich=True); q = random.Random(3); [kugel(.45 * math.sin(a) * math.sin(b), .47 * math.cos(b) * .9 if math.cos(b) > -.4 else -.2, .5 + .48 * math.cos(a) * 1.0, .14, f) for a, b in [(q.uniform(-1.3, 1.3), q.uniform(-1.7, 1.7)) for _ in range(46)]]
@w("素描", 14, 12)
def _(): box(-.1, 0, 0, 1.7, .08, 2.0, "weiss", .02); [ring(-.75 + .22 * i, 0, 1.0, .08, .02, "dgrau", "x") for i in range(7)]; q = lambda p: rohr(p, .018, "dgrau"); [q([(-.6, -.05, -.4), (.3, -.05, -.4), (.3, -.05, .15), (-.6, -.05, .15), (-.6, -.05, -.4)]), q([(-.75, -.05, .15), (-.15, -.05, .6), (.45, -.05, .15)]), q([(-.25, -.05, -.4), (-.25, -.05, -.05), (-.02, -.05, -.05), (-.02, -.05, -.4)])]; stift((1.15, -.6, .55), (.35, -.15, -.3), .08, "dgrau")
@w("剪纸", 14, 8)
def _(): 
    from w_s4kaufen import schere
    n = 8; ring(0, 0, .1, .92, .06, R, "y"); [(herz(.56 * math.sin(a), 0, .1 + .56 * math.cos(a), .24, R, .06, ry=math.degrees(a)), stab((.2 * math.sin(a + .39), 0, .1 + .2 * math.cos(a + .39)), (.9 * math.sin(a + .39), 0, .1 + .9 * math.cos(a + .39)), .03, R), kugel(.98 * math.sin(a), 0, .1 + .98 * math.cos(a), .12, R, (1, .3, 1))) for a in [2 * math.pi * i / n for i in range(n)]]; ring(0, 0, .1, .2, .05, R, "y"); schere(.95, -.4, -.55, .55, -40)
@w("折纸", 14, 14)
def _(): kranich()
def kranich(f=R, h="#ff7a7e"):
    """Gefaltetes Papierboot."""
    platte([(-1.25, .3), (1.25, .3), (.72, -.5), (-.72, -.5)], .06, f, 0, -.22, 0, rx=80, r=.01); platte([(-1.25, .3), (1.25, .3), (.72, -.5), (-.72, -.5)], .06, h, 0, .22, 0, rx=100, r=.01); platte([(-.62, -.3), (.62, -.3), (0, .95)], .12, f, 0, 0, .1, r=.01); stab((0, -.065, 1.02), (0, -.065, .1), .01, h); [stab((k * .72, -.32, -.48), (k * .3, -.24, .28), .01, h) for k in (-1, 1)]
@w("彩色铅笔", 14, 10)
def _(): [stift((-1.0 + .4 * i, 0, -.9), (-1.0 + .4 * i, 0, .75 + .12 * math.sin(i * 1.7)), .16, f, f, f) for i, f in enumerate((R, "orange", "gelb", "gruen", "blau", "lila"))]
def schere_(*a): from w_s4kaufen import schere; schere(*a)
@w("手工", 14, 10, 1)
def _(): schere_(-.55, 0, .05, .85, -18); flaschekleber(.45, .1, -.1); [box(.95, -.35, -.75 + .0, .55, .03, .55, "gelb", .01, ry=20), herz(1.05, -.42, -.3, .22, "blau", .06)]
def flaschekleber(x, y, z): box(x, y, z, .5, .3, .95, "weiss", .12); rot([(0, .75), (.05, .7), (.14, .45), (0, .45)], R, x, y, z); box(x, y - .15, z - .05, .4, .04, .4, "blau", .02)
@w("做手工", 14, 14, 1)
def _(): box(0, -.4, .75, 2.2, .9, .1, "holz", .03); [stab((x, y, 0), (x, y, .72), .05, "holz") for x in (-.95, .95) for y in (-.75, -.05)]; mensch(0, .3, 0, hemd=R, li=(-.35, -.45, 1.0), re=(.35, -.45, 1.0), **{**MAED, "kind": False}); schere_(.42, -.25, 1.12, .3, 30); herz(-.35, -.3, 1.08, .2, "gelb", .04); [box(x, -.5, .82, .4, .3, .02, f, .005, rz=r) for x, f, r in ((-.7, "blau", 12), (.75, "gruen", -10))]
def tuschpinsel(p, q, r=.075, f="holz"):
    P, Q = Vector(p), Vector(q); n = lambda t: tuple(P + (Q - P) * t); stab(n(0), n(.7), r, f); stab(n(.68), n(.74), r * 1.25, "dbraun"); stab(n(.73), n(.84), r * 1.3, "weiss", r * 1.35); stab(n(.83), n(1), r * 1.35, "schwarz", .005); ring(*n(-.03), .06, .015, R, "y")
@w("书法", 12, 12)
def _():
    box(-.2, .1, 0, 1.75, .04, 2.1, "#f4ecd8", .01); [zyl(-.2, .1, k * 1.08, .075, 2.0, "dbraun", "x") for k in (-1, 1)]; pinselschrift("永", 1.65, "schwarz", -.2, .06, .02); tuschpinsel((1.35, -.6, 1.15), (.42, -.3, -.62), .1)
@w("毛笔", 14, 14)
def _():
    box(-.1, .25, -1.0, 2.4, 1.1, .05, "#f4ecd8", .01); tuschpinsel((.75, 0, 1.45), (-.35, 0, -.93), .16, "#b9834a"); haut(lambda u, v: (-.38 + 1.2 * u, -.02 + (v - .5) * (.3 - .16 * u) + .05 * math.sin(4 * u), -.96), "schwarz", 24, 6, .015)
@w("墨水", 14, 12)
def _(): box(0, 0, -.25, 1.2, .9, 1.0, "#1d2433", .14); zyl(0, 0, .35, .3, .2, "#1d2433"); zyl(0, 0, .52, .36, .24, "gold"); platte(weichform([(-.4, -.3), (.4, -.3), (.4, .3), (-.4, .3)], 4), .05, "weiss", 0, -.45, -.25, r=.01); tropfen(0, -.5, -.42, .5, "schwarz"); 
@w("宣纸", 16, 16)
def _(): box(0, .1, 0, 1.6, .03, 1.7, "#fff6e0", .005); [zyl(0, .0, k * .92, .17, 1.6, "#f3e6c4", "x") for k in (-1, 1)]; [zyl(j * .88, .0, k * .92, .08, .18, R, "x") for k in (-1, 1) for j in (-1, 1)]; [stab((-.45 + .3 * i, .07, .65), (-.45 + .3 * i, .07, -.65), .008, "#e8d5a5") for i in range(4)]
@w("砚台", 18, 38)
def _(): box(0, 0, 0, 1.5, 2.0, .3, "#3c3946", .1); platte([(a * .58, b * .8) for a, b in weichform([(-1, -1), (1, -1), (1, 1), (-1, 1)], 6)], .06, "#57535f", 0, 0, .15, rx=0, r=.02); platte(weichform([(-.5, .25), (.5, .25), (.45, .72), (-.45, .72)], 6), .05, "#121118", 0, 0, .175, rx=0, r=.01); box(.1, -.35, .5, .3, .2, .75, "schwarz", .03, rx=20, ry=10); [box(.1, -.45, .62, .12, .05, .3, "gold", .01, rx=20, ry=10)]
@w("汉字", 14, 8)
def _(): box(0, .1, 0, 2.0, .1, 2.0, "weiss", .05); [stab(p, q, .012, "#e9a0a0") for p, q in (((-1, .04, 0), (1, .04, 0)), ((0, .04, -1), (0, .04, 1)))]; zeichen_("中", 1.6, R, 0, 0, 0)
@w("笔画", 14, 8, 1)
def _(): box(0, .1, 0, 2.0, .1, 2.0, "weiss", .05); zeichen_("中", 1.6, "hgrau", 0, .03, 0); s = 1.6 / .85; box(0, -.06, 0, .12 * s, .1, 1.0 * s, R, .02)
@w("缝纫机", 20, 12)
def _(): naehmaschine(0, 0, 0, 1.2, R)
def nadel(p, q, r=.05, f="metall"): P, Q = Vector(p), Vector(q); n = lambda t: tuple(P + (Q - P) * t); stab(n(.12), n(1), r, f, .004); d = (Q - P).normalized(); o = Vector((-d.z, 0, d.x)); [stab(tuple(Vector(n(.0)) + o * k * r * .2), tuple(Vector(n(.13)) + o * k * r * .85), r * .4, f) for k in (-1, 1)]; stab(tuple(Vector(n(0))), tuple(Vector(n(.0)) + d * .01), r * .5, f)
@w("针", 14, 8)
def _(): nadel((-.8, 0, .85), (.85, 0, -.85), .08); rohr([(-.75, -.12, .78), (-.6, -.15, 1.05), (-.2, -.1, .9), (.1, -.1, 1.1), (.45, -.1, .8), (.35, -.1, .5)], .025, R, weich=True)
def garnrolle(x, y, z, s=1, f=R):
    with T(x, y, z, s=s): [zyl(0, 0, k * .62, .52, .16, "holz") for k in (-1, 1)]; zyl(0, 0, 0, .4, 1.1, f); [ring(0, 0, -.46 + .115 * i, .41, .05, f) for i in range(9)]
@w("线", 16, 14)
def _(): garnrolle(-.1, 0, 0, 1.15); rohr([(.35, -.3, -.5), (.75, -.5, -.75), (1.05, -.3, -.55), (1.35, -.4, -.85)], .035, R, weich=True)
def knopf(x, y, z, r, f=R): zyl(x, y, z, r, r * .3, f, "y"); ring(x, y - r * .15, z, r * .85, r * .08, f, "y"); [zyl(x + a * r * .25, y - r * .14, z + b * r * .25, r * .1, .05, "schwarz", "y") for a in (-1, 1) for b in (-1, 1)]
@w("纽扣", 14, 10)
def _(): knopf(-.3, .1, .2, .75); knopf(.65, -.3, -.5, .42, "blau"); knopf(.7, .0, .55, .32, "gelb")
@w("布", 16, 22)
def _(): zyl(0, .3, 0, .38, 2.3, R, "x"); zyl(0, .3, 0, .14, 2.45, "hholz", "x"); haut(lambda u, v: (-1.13 + 2.26 * u, .28 - .38 - 1.1 * v, .0 - .36 * (1 - math.exp(-5 * v)) + .05 * math.sin(u * 11) * v), R, 40, 16, .03); [kugel(-.9 + .45 * i + .22 * (j % 2), -.35 - .32 * j, -.3, .06, "weiss", (1, 1, .5)) for i in range(5 - 0) for j in range(3) if -.9 + .45 * i + .22 * (j % 2) < 1.05]
def wolle(x, y, z, r, f=R): 
    kugel(x, y, z, r * .94, f)
    for i in range(16):
        a, b = i * 1.3, i * .9; ring(x, y, z, r * (.93 + .004 * i), r * .05, f if i % 3 else "#ff6a6e", "z", rx=math.degrees(a), ry=math.degrees(b))
@w("毛线", 16, 14)
def _(): wolle(-.2, 0, .05, .85); rohr([(.4, -.4, -.65), (.85, -.5, -.8), (1.1, -.3, -.6), (1.4, -.4, -.8)], .05, R, weich=True)
@w("织毛衣", 14, 14)
def _(): 
    haut(lambda u, v: (-.8 + 1.6 * u, 0, -.6 + 1.05 * v), R, 6, 6, .1); [[rohr([(-.75 + .2 * i - .06, -.07, -.5 + .16 * j + .07), (-.75 + .2 * i, -.09, -.5 + .16 * j), (-.75 + .2 * i + .06, -.07, -.5 + .16 * j + .07)], .028, "#ff8a8d", weich=True) for i in range(8)] for j in range(6)]; [(stab((k * -.55, -.05 - .06 * (k > 0), .42 + .0), (k * 1.25, -.05 - .06 * (k > 0), .85), .045, "holz"), kugel(k * 1.27, -.05 - .06 * (k > 0), .86, .1, "gelb")) for k in (-1, 1)]; wolle(1.05, -.45, -.55, .38)
@w("拉链", 14, 8)
def _(): [platte([(k * .06, -1.1), (k * .06, .15), (k * .5, 1.1), (k * .95, 1.1), (k * .95, -1.1)], .06, R, 0, .05, 0, r=.02) for k in (-1, 1)]; [box((-1) ** i * .035, 0, -1.05 + .1 * i, .13, .08, .06, "gold", .01) for i in range(12)]; [box(k * (.08 + .1 * i * .46), 0, .2 + .1 * i, .1, .08, .06, "gold", .01, ry=-k * 24) for k in (-1, 1) for i in range(9)]; platte([(-.16, .15), (.16, .15), (.1, -.18), (-.1, -.18)], .16, "gold", 0, -.05, .15, r=.03); box(0, -.16, -.2, .13, .05, .42, "gold", .04)
@w("缝", 14, 10)
def _(): box(-.2, .05, -.1, 2.0, .06, 1.4, "blau", .03); [stab((-1.0 + .3 * i, -.0, -.1), (-.86 + .3 * i, -.0, -.1), .03, "weiss") for i in range(5)]; nadel((1.35, -.35, .55), (.5, -.05, -.1), .05); rohr([(.4, 0, -.1), (.6, -.3, .5), (1.0, -.35, .9), (1.32, -.35, .56)], .02, "weiss", weich=True)
@w("绣花", 14, 12)
def _(): ring(0, 0, 0, 1.0, .07, "holz", "y"); zyl(0, .02, 0, .97, .03, "creme", "y"); box(0, 0, 1.1, .2, .14, .16, "gold", .03); [kugel(.3 * math.sin(a), -.04, .18 + .3 * math.cos(a), .2, R, (.6, .2, 1), ry=math.degrees(a)) for a in [2 * math.pi * i / 6 for i in range(6)]]; kugel(0, -.07, .18, .13, "gelb", (1, .4, 1)); rohr([(0, -.02, -.15), (.03, -.02, -.4), (-.05, -.02, -.7)], .035, "gruen", weich=True); kugel(.16, -.03, -.45, .14, "gruen", (1, .2, .5), ry=-30); nadel((.95, -.5, .1), (.35, -.1, -.35), .04); rohr([(.95, -.5, .1), (1.15, -.5, -.2), (.9, -.5, -.6)], .018, R, weich=True)
def cover(f, fn, d=.4): buch(0, .1, 0, s=1.3, f=f, d=d); fn()
@w("小说", 18, 12)
def _(): cover("dblau", lambda: (text("ROMAN", .27, "weiss", 0, -.2, .62, d=.02), herz(0, -.24, -.05, .3), [stab((-.35, -.18, -.62 - .13 * i), (.35, -.18, -.62 - .13 * i), .02, "weiss") for i in range(2)]))
@w("作家", 14, 14)
def _(): box(0, -.4, .75, 2.2, .9, .1, "holz", .03); [stab((x, y, 0), (x, y, .72), .05, "holz") for x in (-.95, .95) for y in (-.75, -.05)]; mensch(0, .3, 0, hemd=R, li=(-.4, -.45, .95), re=(.4, -.45, 1.0), brille="dgrau", **MANN); box(.1, -.5, .82, .6, .5, .03, "weiss", .005); feder((.4, -.25, 1.05), (.25, -.5, .84)); [buch(-.7, -.4, .86 + .12 * i, rx=90, s=.36, f=f, rz=6 * i) for i, f in enumerate(("blau", "gelb", R))]
def feder(p, q, s=1): P, Q = Vector(p), Vector(q); o = P + (P - Q) * 1.3; stab(q, tuple(o), .018, "weiss"); mid = P + (P - Q) * .5; w_ = math.degrees(math.atan2(o.x - Q.x, o.z - Q.z)); kugel(mid.x, mid.y, mid.z, (o - P).length * .75, "blau", (.28, .08, 1), ry=w_)
@w("作者", 14, 10, 1)
def _(): cover("grau", lambda: (stab((-.4, -.18, .55), (.4, -.18, .55), .05, "hgrau"), box(0, -.2, -.6, 1.1, .05, .3, R, .03), text("AUTOR", .22, "weiss", 0, -.25, -.6, d=.01), kopf(0, -.35, .05, .32, brille="dgrau", **MANN)))
@w("诗", 14, 10)
def _(): box(-.1, 0, 0, 1.6, .06, 2.0, "creme", .02); [stab((-.1 - l, -.05, .65 - .2 * i - .12 * (i // 4)), (-.1 + l, -.05, .65 - .2 * i - .12 * (i // 4)), .025, "dgrau") for i, l in enumerate((.35, .5, .3, .45, .4, .5, .28))]; feder((.65, -.3, .15), (.3, -.2, -.5)); herz(-.6, -.1, -.75, .16)
def lesen(**k): mensch(0, .2, .05, sitzt=True, hemd=R, li=(-.42, -.52, 1.0), re=(.42, -.52, 1.0), neig=8, **{**dict(augen="unten"), **MANN, **k}); buch_v(0, -.62, 1.08, .5, "blau"); box(0, .35, .3, 1.15, .75, .4, "gelb", .14); box(0, .72, .75, 1.15, .25, 1.2, "gelb", .14); [box(k * .55, .3, .5, .22, .75, .6, "gelb", .1) for k in (-1, 1)]
@w("阅读", 14, 10)
def _(): mensch(0, .2, .05, sitzt=True, hemd=R, li=(-.4, -.6, .98), re=(.4, -.6, .98), neig=8, augen="unten", **MANN); box(0, .35, .3, 1.15, .75, .4, "gelb", .14); box(0, .72, .75, 1.15, .25, 1.2, "gelb", .14); [box(k * .55, .3, .5, .22, .75, .6, "gelb", .1) for k in (-1, 1)]; buch_gekippt()
def buch_gekippt():
    with T(0, -.72, .98, rx=25): buch_v(0, 0, 0, .5, "blau")
@w("看书", 12, 10)
def _():
    kopf(0, .1, .5, .95, augen="unten", **FRAU); buch_v(0, -1.15, -.85, .95, R); [kugel(k * .98, -1.05, -.95, .19, "haut", (.8, 1, 1.2)) for k in (-1, 1)]
@w("内容", 14, 24, 1)
def _(): offenbuch(0, 0, -.2, 1.15, "grau", 50); [[stab((k * .55 - .32, -.16 - .0 + .0 - .12 * i, .42 - .15 * i - .1), (k * .55 + .32, -.16 - .12 * i, .42 - .15 * i - .1), .035, R) for i in range(5)] for k in (-1, 1)]
@w("故事", 14, 16, 1)
def _(): offenbuch(0, 0, -.65, 1.05, R, 35); schloss_(0, .1, -.25, .5); stern(-.85, -.1, .75, .18); stern(.9, -.1, .55, .14); stern(.65, -.1, 1.0, .1)
def schloss_(x, y, z, s=1):
    with T(x, y, z, s=s): box(0, 0, .45, 1.2, .5, .9, "hgrau", .03); [(zyl(a, 0, h / 2, .27, h, "hgrau"), rot([(0, .65), (.36, 0), (0, 0)], f, a, 0, h)) for a, h, f in ((-.65, 1.25, "blau"), (.65, 1.25, "blau"), (0, 1.75, R))]; platte([(-.17, 0), (.17, 0), (.17, .3), (0, .48), (-.17, .3)], .05, "dbraun", 0, -.28, 0, r=.01)
@w("童话", 14, 10, 1)
def _(): drache(-.55, .1, -.6, .85); schloss_(.75, .2, -.6, .72); stern(.0, -.1, 1.15, .15)
def drache(x, y, z, s=1, f="gruen"):
    with T(x, y, z, s=s): rot(rund([(0, 0), (.5, .02), (.52, .4), (.32, .85), (0, .95)]), f); platte(weichform([(0, .05), (.32, .3), (.2, .75), (-.2, .75), (-.32, .3)]), .1, "gelb", 0, -.42, 0, r=.03); kugel(0, -.1, 1.25, .38, f, (1, 1, .95)); kugel(0, -.42, 1.13, .24, f, (1.05, .9, .75)); [(kugel(k * .16, -.42, 1.38, .08, "schwarz"), kugel(k * .09, -.64, 1.18, .03, "dgruen"), stab((k * .2, .0, 1.55), (k * .28, .05, 1.82), .06, "gelb", .01), haut(lambda u, v, k=k: (k * (.3 + .75 * u), .25, .75 + .55 * u - (.55 * v) * (1 - .3 * u) + .1 * math.sin(3 * math.pi * u) * v), "orange", 14, 6, .04), kugel(k * .28, -.4, .06, .17, f, (1, 1.3, .7)), stab((k * .3, -.25, .65), (k * .28, -.52, .5), .09, f)) for k in (-1, 1)]; rohr([(-.3, .3, .15), (-.8, .3, .12), (-1.05, .2, .4)], .12, f, weich=True); [rot([(0, .16), (.09, 0), (0, 0)], "orange", 0, .28 - .1 * i, z_) for i, z_ in enumerate((.95, 1.25, 1.58))]
@w("封面", 18, 12)
def _(): 
    with blass(): buch(0, .1, 0, s=1.3, d=.5)
    box(0, -.27, 0, 1.43, .07, 1.95, R, .03); text("TITEL", .3, "weiss", 0, -.33, .5, d=.02); stern(0, -.33, -.2, .3)
@w("书签", 14, 24)
def _():
    with blass(): offenbuch(0, 0, -.2, 1.15, "grau", 50)
    haut(lambda u, v: (.42 + .24 * u, -.2 - .62 * v * .85 - .06, .62 - .85 * v + .0), R, 4, 10, .03); rohr([(.54, -.2, .62), (.5, -.1, .9), (.75, -.15, 1.05)], .035, R, weich=True); kugel(.75, -.15, 1.05, .09, "gold")
@w("电子书", 18, 10)
def _(): box(0, 0, 0, 1.6, .12, 2.1, "schwarz", .1); box(0, -.05, .1, 1.35, .05, 1.65, "#f1efe6", .02); [stab((-.55, -.08, .75 - .16 * i), (.55 - .3 * (i in (4, 8)), -.08, .75 - .16 * i), .02, "dgrau") for i in range(9)]; box(0, -.07, -.9, .3, .03, .07, "grau", .02)
