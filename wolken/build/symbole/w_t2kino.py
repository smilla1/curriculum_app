from sport import *
from w_s5sehenswertes import kamera, ticket_e
from w_k3medien import filmkamera
from w_b4bewerbung import BLASS
from mehr import *
def klappe(x=0, y=0, z=0, s=1, ry=0):
    with T(x, y, z, ry=ry, s=s): 
        box(0, 0, -.15, 2.0, .12, 1.3, "schwarz", .04); streif(0, .62, 0); [stab((-.85, -.07, z_), (.85, -.07, z_), .015, "weiss") for z_ in (.05, -.35)]; stab((0, -.07, .05), (0, -.07, -.35), .015, "weiss")
        with T(-1.0, 0, .76, ry=-18): streif(1.0, .08, 0)
def streif(x, z, y): box(x, y, z, 2.0, .13, .24, "weiss", .02); [platte([(-.95 + .4 * i, -.12), (-.75 + .4 * i, -.12), (-.6 + .4 * i, .12), (-.8 + .4 * i, .12)], .03, "schwarz", x, y - .065, z, r=.002) for i in range(5)]
def filmrolle(x, y, z, r, f="dgrau"): zyl(x, y, z, r, .16, f, "y"); [zyl(x + r * .56 * math.cos(a), y - .06, z + r * .56 * math.sin(a), r * .2, .08, "hgrau", "y") for a in [2 * math.pi * i / 5 + .3 for i in range(5)]]; zyl(x, y - .07, z, r * .14, .08, "hgrau", "y")
def streifen(fn=None, bilder=("hblau", "gelb", "rosa")): 
    box(0, 0, 0, 3.0, .06, 1.15, "schwarz", .02); [[box(-1.38 + .23 * i, -.03, k * .48, .12, .03, .1, "weiss", .01) for i in range(13)] for k in (-1, 1)]; [box(-.98 + .98 * i, -.03, 0, .88, .04, .72, f, .02) for i, f in enumerate(bilder)]
def plakat(f, fn, wort=None): 
    """Filmplakat: farbiger Hochkant-Rahmen mit Motiv."""
    box(0, .1, 0, 1.75, .1, 2.35, "gold", .03); box(0, .04, 0, 1.6, .06, 2.2, f, .02); fn(); [kugel(-.72 + .24 * i, .02, k * 1.12, .045, "leucht:gelb") for i in range(7) for k in (-1, 1)]
@w("电影", 14, 10)
def _(): klappe(-.15, .15, .1); filmrolle(.95, -.35, -.6, .48, R)
@w("导演", 14, 10)
def _(): regiestuhl(0, .1); mensch(0, .1, .45, sitzt=True, hemd=R, li=(-.4, -.25, 1.0), re=(.45, -.35, 1.35), mund="o", **MANN); from_mega(.42, -.45, 1.88); from_mz(0, .1, 2.2)
def from_mega(x, y, z):
    with T(x, y, z, rz=-60, s=.42): rot([(.1, -.45), (.5, .5), (.46, .5), (.06, -.45)], "weiss", ry=90); rot([(.48, .4), (.53, .52), (.48, .54)], R, ry=90)
def from_mz(x, y, z): from w_b3berufe import muetze; muetze(x, y, z, "schwarz")
def regiestuhl(x, y): [stab((x + a, y + b, 0), (x - a, y + b, 1.0), .04, "holz") for a in (-.45, .45) for b in (-.3, .35)]; box(x, y, .98, .95, .75, .06, "schwarz", .02); [stab((x + k * .47, y + .35, .95), (x + k * .47, y + .35, 1.85), .04, "holz") for k in (-1, 1)]; box(x, y + .37, 1.6, .95, .05, .38, "schwarz", .02); [box(x + k * .47, y, 1.3, .08, .7, .05, "holz", .02) for k in (-1, 1)]
@w("电影票", 14, 12)
def _(): ticket_k(-.05, .1, .2, "gelb", -12, "KINO"); ticket_k(.1, -.25, -.35, R, 6, "KINO")
def ticket_k(x, y, z, f, ry, t):
    o = [(-1.05, -.45), (1.05, -.45)] + [(1.05 - .14 * math.cos(math.radians(a)), .14 * math.sin(math.radians(a))) for a in range(-90, 91, 30)] + [(1.05, .45), (-1.05, .45)] + [(-1.05 + .14 * math.cos(math.radians(a)), .14 * math.sin(math.radians(a))) for a in range(90, -91, -30)]
    with T(x, y, z, ry=ry): platte(o, .07, f, r=.01); text(t, .42, "weiss" if f == R else "schwarz", -.2, -.05, 0, d=.02); [stab((.5, -.045, -.36 + .15 * i), (.5, -.045, -.29 + .15 * i), .014, "weiss") for i in range(5)]; box(.75, -.045, 0, .26, .03, .4, "schwarz", .02); [box(.75 + k * .1, -.065, -.13 + .13 * i, .04, .02, .06, "weiss", .003) for k in (-1, 1) for i in range(3)]
@w("喜剧", 14, 8, 1)
def _():
    klappe(0, .5, .35, 1.35); kopf(.15, -.55, -.55, .78, mund="froh", augen="froh", traenen=2, **MANN)
@w("动作片", 14, 8, 1)
def _():
    plakat("#1d2740", lambda: (explosion(0, -.5, .02, .56), auto(.02, -.75, -.95, .42, f="blau")))
def explosion(x, y, z, s):
    """Feuerball auf dem Autodach, darüber steigt der Rauch auf."""
    q = random.Random(5)
    with T(x, y, z, s=s):
        for n, l0, l1, r, f, yy in ((11, .85, 1.2, .28, R, .12), (9, .62, .9, .25, "orange", -.08), (8, .4, .62, .22, "gelb", -.3)):
            for i in range(n): a = 2 * math.pi * (i + q.uniform(-.2, .2)) / n; l = q.uniform(l0, l1); stab((.16 * math.cos(a), yy, .16 * math.sin(a)), (l * math.cos(a), yy - .1, max(-.8, l * math.sin(a))), r, f, .012)
        kugel(0, -.42, 0, .32, "#ffe98a", (1, .6, 1))
        for a, d, r, f in ((-.62, 1.0, .33, "#565262"), (-.2, 1.18, .4, "#6b6778"), (.28, 1.12, .38, "#565262"), (.68, .98, .3, "#6b6778"), (-.42, 1.52, .3, "#74707f"), (.05, 1.62, .36, "#5f5b6c"), (.45, 1.5, .28, "#74707f")): kugel(a, .1, d, r, f)
@w("恐怖片", 14, 8, 1)
def _(): plakat("#3a2f5c", lambda: (geist(0, -.25, -.1, .8), zyl(.45, -.01, .72, .22, .04, "gelb", "y")))
def geist(x, y, z, s=1): 
    with T(x, y, z, s=s): haut(lambda u, v: ((.62 + .08 * (1 - v) + .05 * math.sin(u * 44) * (1 - v)) * math.cos(2 * math.pi * u), .4 * math.sin(2 * math.pi * u), -.85 + 1.1 * v), "weiss", 60, 8, .04); kugel(0, 0, .25, .62, "weiss", (1, .65, 1)); [kugel(k * .22, -.4, .32, .1, "schwarz", (1, .5, 1.4)) for k in (-1, 1)]; kugel(0, -.42, .02, .12, "schwarz", (.9, .5, 1.4)); [stab((k * .55, -.1, .0), (k * .9, -.2, .3), .12, "weiss") for k in (-1, 1)]
@w("爱情片", 14, 8, 1)
def _(): plakat("#ffb3cd", lambda: (herz(0, -.05, .1, .68), kopf(-.32, -.4, -.2, .36, rz=25, **MANN), kopf(.32, -.4, -.2, .36, rz=-25, **FRAU)))
def ufo(x, y, z, s=1): 
    with T(x, y, z, s=s): rot(rund([(0, .15), (.6, .12), (1.0, 0), (.6, -.14), (0, -.18)]), "stahl"); rot(rund([(0, .55), (.3, .45), (.42, .12), (0, .1)]), "#7fe08a"); [kugel(.78 * math.cos(a), .78 * math.sin(a), .04, .08, "leucht:gelb") for a in [2 * math.pi * i / 10 for i in range(10)]]
@w("科幻片", 14, 8, 1)
def _(): plakat("#1d2740", lambda: (ufo(0, -.35, .35, .62), [kugel(x, 0, z, .035, "leucht:weiss") for x, z in ((-.6, .85), (.5, .9), (.1, .75), (-.65, -.3), (.6, -.15), (-.2, -.45), (.3, -.55))], kugel(-.35, -.1, -.75, .3, "orange"), ring(-.35, -.1, -.75, .45, .04, "gelb", rx=20)))
@w("预告片", 14, 10, 1)
def _(): streifen(bilder=("hblau", R, "hblau")); platte([(-.16, -.22), (.24, 0), (-.16, .22)], .1, "weiss", 0, -.1, 0, r=.02); uhr(1.25, -.3, -.6, .42, 12, 2, "gelb")
@w("主角", 14, 10, 1)
def _(): [mensch(x, .6, 0, **{**MANN, **BLASS}) for x in (-1.0, 1.0)]; mensch(0, -.1, .0, hemd=R, li=(-.4, -.3, .95), re=(.4, -.3, .95), mund="froh", **MANN); stern(0, -.1, 2.55, .32); zyl(0, -.1, .0, .75, .05, "leucht:#fff3b0")
@w("照相机", 16, 12)
def _(): kamera(0, 0, 0, 1)
def bild_berg(x, y, z, b, h, s=1): box(x, y, z, b, .03, h, "hblau", .005); platte([(-b / 2, 0), (-b * .15, h * .5), (b * .08, h * .22), (b * .25, h * .38), (b / 2, 0)], .03, "gruen", x, y - .02, z - h / 2, r=.003); zyl(x + b * .28, y - .02, z + h * .27, h * .12, .03, "gelb", "y")
def foto(x, y, z, s=1, ry=0, fn=None):
    with T(x, y, z, ry=ry, s=s): box(0, 0, 0, 1.5, .04, 1.75, "weiss", .02); fn() if fn else bild_berg(0, -.02, .15, 1.28, 1.2)
@w("照片", 14, 10)
def _(): foto(-.3, .2, .1, .95, -12); foto(.35, -.15, -.1, .95, 9, lambda: (box(0, -.02, .15, 1.28, .03, 1.2, "#ffd98a", .005), kopf(0, -.35, .05, .42, mund="froh", **FRAU)))
@w("拍照", 14, 10)
def _(): mensch(0, 0, 0, hemd=R, li=(-.3, -.6, 1.55), re=(.3, -.6, 1.55), **MANN); kamera(0, -.62, 1.6, .32); funkel(.62, -.95, 2.12, .5)
@w("镜头", 28, 14)
def _(): zyl(0, .2, 0, .62, .9, "schwarz", "y"); [zyl(0, .45 - .28 * i, 0, .66, .12, f, "y") for i, f in enumerate(("dgrau", R, "dgrau"))]; zyl(0, -.35, 0, .78, .32, "schwarz", "y"); zyl(0, -.52, 0, .66, .04, "#2b5f9e", "y"); zyl(0, -.55, 0, .42, .04, "#5fa8e0", "y"); kugel(-.2, -.6, .22, .1, "weiss", (1, .3, 1)); [stab((.655 * math.sin(a), .5 - .1, .655 * math.cos(a)), (.655 * math.sin(a), .72 - .1, .655 * math.cos(a)), .015, "grau") for a in [2 * math.pi * i / 24 for i in range(24)]]
@w("闪光灯", 16, 12)
def _(): box(0, 0, .35, 1.1, .6, .75, "schwarz", .08); box(0, -.3, .4, .95, .08, .52, "leucht:weiss", .03); box(0, .05, -.4, .85, .55, .75, "dgrau", .08); box(0, 0, -.85, .5, .4, .12, "metall", .02); [stab((r * math.cos(a), -.35, .4 + r * .8 * math.sin(a)), (r * 1.3 * math.cos(a), -.35, .4 + r * 1.05 * math.sin(a)), .05, "gelb") for a in [math.radians(q) for q in (0, 30, 60, 90, 120, 150, 180)] for r in (.85,)]
@w("三脚架", 18, 10)
def _(): 
    [(stab((.08 * math.cos(a), .08 * math.sin(a), 1.35), (.4 * math.cos(a), .4 * math.sin(a), .65), .07, R), stab((.4 * math.cos(a), .4 * math.sin(a), .65), (.72 * math.cos(a), .72 * math.sin(a), 0), .045, R), kugel(.72 * math.cos(a), .72 * math.sin(a), .02, .07, "schwarz")) for a in (-math.pi / 2, math.pi / 6, 5 * math.pi / 6)]; stab((0, 0, 1.3), (0, 0, 1.65), .06, R); box(0, 0, 1.4, .3, .3, .2, "schwarz", .04); stab((0, 0, 1.6), (.35, .3, 1.4), .03, "schwarz")
    with blass(): kamera(0, 0, 2.0, .38)
@w("自拍", 6, 8)
def _():
    mensch(-.4, 0, 0, rz=48, hemd=R, re=(.12, -.72, 1.6), mund="froh", **FRAU)
    with T(.38, -.52, 1.72, rz=-128, s=.33): box(0, 0, 0, 1.15, .16, 2.15, "schwarz", .13); box(0, -.06, 0, 1.0, .08, 1.95, "#a9dcfa", .08); [zyl(-.32, .09, .72 - .3 * i, .12, .08, "hblau" if i else "weiss", "y") for i in range(2)]
@w("相册", 12, 30)
def _():
    box(0, .1, 0, 3.1, .12, 2.1, R, .06); [box(k * .76, .0, 0, 1.46, .1, 1.94, "#f0e6d0", .02) for k in (-1, 1)]; [ring(0, -.04, z, .1, .025, "metall", "z") for z in (-.7, -.35, 0, .35, .7)]
    box(-.76, -.08, .1, 1.2, .04, 1.3, "weiss", .01); bild_berg(-.76, -.12, .18, 1.06, .98)
    box(.76, -.08, .1, 1.2, .04, 1.3, "weiss", .01); box(.76, -.12, .18, 1.06, .03, .98, "#8fcdf2", .005); kopf(.52, -.24, .1, .24, mund="froh", **FRAU); kopf(1.0, -.24, .1, .24, mund="froh", **MANN)
@w("合影", 14, 10)
def _(): box(0, .5, .6, 3.0, .08, 2.3, "weiss", .03); box(0, .45, .65, 2.75, .04, 2.0, "hblau", .01); [mensch(-.9 + .6 * i, .1, -.35, hemd=f, s=.72 if i % 2 else .78, mund="froh", **t) for i, (f, t) in enumerate(((R, MANN), ("gelb", FRAU), ("blau", OPA), ("gruen", FRAU)))]
@w("清楚", 14, 10, 1)
def _(): foto(-.1, .1, .1, 1, 0, lambda: (box(0, -.02, .15, 1.28, .03, 1.2, "hblau", .005), kopf(0, -.35, .1, .42, mund="froh", **FRAU))); haken(.65, -.6, -.6, .75)
@w("背景", 14, 10, 1)
def _(): 
    box(0, .5, .3, 3.0, .06, 2.0, "hblau", .02); platte([(-1.5, 0), (-.7, 1.1), (-.1, .5), (.6, 1.3), (1.5, 0)], .06, R, 0, .42, -.7, r=.01); mensch(0, -.3, -.95, s=.85, haut_="hgrau", hemd="grau", hose="grau", haar="dgrau", stil="kurz", schuh="dgrau")
