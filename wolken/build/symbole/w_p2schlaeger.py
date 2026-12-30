from sport import *
from w_b3berufe import muetze as muetze_
from mehr import *
def bschl(x=0, y=0, z=0, s=1, **k): schlaeger(x, y, z, s, a=.4, b=.5, griff=.55, hals=.65, **k)
@w("羽毛球", 14, 10)
def _(): bschl(-.35, .1, .55, 1, ry=-22, f="blau"); federball(.65, -.4, -.55, .62, ry=22)
@w("球拍", 14, 8)
def _(): schlaeger(-.1, 0, .5, 1, ry=22, f=R)
def platz(f, aussen, doppel=True, farb=None):
    box(0, 0, -.06, 3.8, 2.3, .1, aussen, .02); box(0, 0, -.045, 3.1, 1.6, .1, f, .005); linie([(-1.55, -.8), (1.55, -.8), (1.55, .8), (-1.55, .8)], True); [linie([(-1.55, k * .62), (1.55, k * .62)]) for k in (-1, 1)]; [linie([(k * .7, -.62), (k * .7, .62)]) for k in (-1, 1)]; linie([(-.7, 0), (.7, 0)]); netz_(0, .03, .38, 1.8, 18, 5, 0, "weiss", .009, "y"); [stab((0, k * .92, 0), (0, k * .92, .42), .03, "dgrau") for k in (-1, 1)]; stab((0, -.92, .39), (0, .92, .39), .02, "weiss")
@w("羽毛球场", 26, 34)
def _(): platz("#2f9a5a", "#7fcf9a"); federball(.6, -.35, .35, .22, ry=20)
@w("网球场", 26, 34)
def _(): platz("#d9693a", "#3f9a5a"); tennisball(.75, -.4, .12, .11)
def spieler(x, f, k=1, sch="gelb", **q):
    """Spieler mit Schläger, k=1 schaut nach rechts."""
    mensch(x, 0, 0, hemd=f, hose="weiss", **{**(dict(re=(.5, -.3, 1.2)) if k > 0 else dict(li=(-.5, -.3, 1.2))), **MANN, **q}); schlaeger(x + .72 * k, -.32, 1.68, .42, ry=k * 28, f=sch)
@w("单打", 14, 12, 1)
def _(): spieler(-1.2, R); spieler(1.2, "blau", -1); netzq(); tennisball(.1, -.3, 1.9, .13)
def netzq(): netz_(0, .1, .85, 1.3, 9, 5, 0, "weiss", .014, "y"); [stab((0, k * .65, 0), (0, k * .65, .9), .04, "dgrau") for k in (-1, 1)]; stab((0, -.65, .85), (0, .65, .85), .03, "weiss")
@w("双打", 14, 16, 1)
def _():
    for y, z in ((.75, 0), (-.35, 0)):
        with T(0, y, z): spieler(-1.2 - .25 * (y < 0), R, **(FRAU if y > 0 else {})); spieler(1.45 + 1.0 * (y > 0), "blau", -1, **(FRAU if y > 0 else {}))
    netzq(); tennisball(.1, -.3, 1.95, .13)
@w("网球", 14, 10)
def _(): schlaeger(-.35, .1, .5, 1, ry=-22, f="blau"); tennisball(.75, -.4, -.55, .42)
def hand_sp(vor):
    tennisball(1.1, -.4, 1.1, .17)
    if vor: figur(-.3, 0, 0, K=(.02, 1.66), S=(0, 1.12), H=(-.02, .64), A=(((.3, 1.0), (.55, 1.05)), ((-.3, 1.0), (-.5, 1.15))), B=(((.2, .38), (.35, .08)), ((-.2, .36), (-.4, .08))), hose="weiss", blick=60); schlaeger(.68, -.28, 1.38, .5, ry=38, f="gelb")
    else: figur(-.3, 0, 0, K=(.02, 1.66), S=(0, 1.12), H=(-.02, .64), A=(((.15, .92), (-.32, 1.0)), ((.32, .95), (.0, .95))), B=(((.2, .38), (.35, .08)), ((-.2, .36), (-.4, .08))), hose="weiss", blick=60); schlaeger(-1.0, -.3, 1.32, .5, ry=-50, f="gelb")
@w("正手", 12, 8, 1)
def _():
    mensch(.35, 0, 0, hemd="blau", hose="weiss", li=(-.72, -.25, 1.15), re=(.6, -.1, 1.2), mund="froh", **MANN); schlaeger(-.87, -.3, 1.86, .62, ry=-35, f=R); tennisball(-1.62, -.4, 1.95, .17)
@w("反手", 12, 8, 1)
def _():
    mensch(-.35, 0, 0, hemd="blau", hose="weiss", li=(.42, -.5, 1.05), re=(.55, -.42, 1.12), mund="froh", **MANN); schlaeger(.66, -.48, 1.79, .62, ry=35, f=R); tennisball(1.42, -.5, 1.9, .17)
@w("比分", 14, 10, 1)
def _(): box(0, 0, 0, 2.5, .2, 1.4, "schwarz", .08); [(box(k * .62, -.09, .02, .85, .06, .95, f, .05), text(t, .75, "weiss", k * .62, -.14, .02, d=.02)) for k, t, f in ((-1, "3", R), (1, "1", "blau"))]; [kugel(0, -.12, z, .08, "gelb") for z in (-.18, .22)]
def ttschl(x=0, y=0, z=0, s=1, ry=0, f=R):
    with T(x, y, z, ry=ry, s=s): platte([(.62 * math.sin(math.radians(a)), .66 * math.cos(math.radians(a))) for a in range(-145, 146, 10)] + [(.12, -.75), (-.12, -.75)], .1, "holz", r=.02); platte([(.6 * math.sin(math.radians(a)), .64 * math.cos(math.radians(a))) for a in range(-135, 136, 10)], .08, f, 0, -.07, 0, r=.02); box(0, 0, -.98, .22, .2, .62, "holz", .06)
@w("乒乓球", 14, 10)
def _(): ttschl(-.2, .1, .15, 1, 25); kugel(.75, -.4, -.45, .22, "weiss")
@w("乒乓球台", 24, 18)
def _(): box(0, 0, .8, 2.9, 1.6, .08, "blau", .01); [box(0, y, .845, 2.9, .035, .01, "weiss", .002) for y in (-.78, 0, .78)] + [box(k * 1.43, 0, .845, .035, 1.6, .01, "weiss", .002) for k in (-1, 1)]; netz_(0, .85, 1.08, 1.75, 20, 4, 0, "weiss", .009, "y"); [stab((a, b, 0), (a, b, .78), .05, "dgrau") for a in (-1.2, 1.2) for b in (-.6, .6)]; [stab((0, k * .87, .8), (0, k * .87, 1.1), .025, "dgrau") for k in (-1, 1)]; kugel(.6, -.3, 1.05, .07, "orange")
@w("乒乓球拍", 14, 10)
def _(): ttschl(.35, .2, .1, 1, 28, "schwarz"); ttschl(-.35, -.15, .1, 1, -28, R)
@w("旋转", 14, 10, 1)
def _(): tennisball(0, 0, 0, .62); bogenpfeil(0, -.2, 0, .95, 15, 160, R, .08, .24); bogenpfeil(0, -.2, 0, .95, 195, 340, R, .08, .24)
def golfball(x, y, z, r): 
    kugel(x, y, z, r, "weiss"); n = 90
    for i in range(n):
        t = math.acos(1 - 2 * (i + .5) / n); a = 2.39996 * i; d = (math.sin(t) * math.cos(a), math.sin(t) * math.sin(a), math.cos(t))
        if d[1] < .3: kugel(x + d[0] * r * .93, y + d[1] * r * .93, z + d[2] * r * .93, r * .1, "#9d9aac", (1, 1, 1))
def tee(x, y, z, s=1): rot([(0, -.9), (.05, -.7), (.07, -.1), (.22, .06), (.18, .08), (0, .02)], R, x, y, z, ecken=False)
@w("高尔夫球", 14, 10)
def _(): golfball(0, 0, .5, .62); tee(0, 0, -.08); [halm(-.6 + .12 * i, .1 * (-1) ** i, -1.0, .32 + .08 * (i % 3), bx=.05 * (-1) ** i) for i in range(11)]; box(0, 0, -1.05, 1.7, .7, .12, "#6cc04a", .05)
def gschl(p, q, s=1, holz=False):
    P, Q = Vector(p), Vector(q); d = Q - P; n = lambda t: tuple(P + d * t); stab(n(0), n(.28), .055 * s, "schwarz"); stab(n(.26), n(1), .028 * s, "metall")
    if holz: kugel(q[0] + .14 * s, q[1], q[2], .2 * s, "metall", (1.25, .9, .75))
    else: platte([(-.05, -.1), (.42, -.12), (.46, .2), (.02, .06)], .09 * s, "metall", q[0], q[1], q[2], r=.02)
@w("球杆", 10, 10)
def _(): from runde3 import golfschlaeger; golfschlaeger(.5, .1, 0, 1, 1, True); golfschlaeger(-.5, -.25, 0, 1, -1, False)
def loch(x, y, s=1, f=R): zyl(x, y, .012, .13 * s, .02, "schwarz"); stab((x, y, 0), (x, y, 1.35 * s), .025 * s, "weiss"); platte([(0, 0), (.55 * s, -.17 * s), (0, -.36 * s)], .03, f, x + .02, y, 1.34 * s, r=.005)
@w("高尔夫球场", 22, 26)
def _(): box(0, 0, -.12, 3.4, 2.2, .24, "#5fb846", .06); platte(weichform([(-.2, .0), (.3, .65), (1.1, .7), (1.45, .1), (.9, -.4), (.2, -.45)]), .04, "#8fdc6a", 0, 0, .015, rx=0, r=.01); loch(.75, .15, .95); platte(weichform([(-1.2, -.3), (-.9, .1), (-.4, -.1), (-.3, -.6), (-.9, -.8)]), .04, "#f0d9a0", 0, 0, .015, rx=0, r=.01); platte(weichform([(-1.4, .4), (-1.0, .9), (-.4, .75), (-.6, .4)]), .04, "wasser", 0, 0, .015, rx=0, r=.01); baum(1.4, -.65, 0, .38); baum(-.05, .9, 0, .42); golfball(.4, -.15, .1, .07)
@w("球洞", 18, 28)
def _(): platte(kreis(1.2, 60), .3, "#6cc04a", 0, 0, -.15, rx=0, r=.05); zyl(0, 0, .005, .42, .03, "weiss"); zyl(0, 0, .012, .37, .03, "#1b1a22"); stab((0, 0, 0), (0, 0, 1.9), .035, "weiss"); platte([(0, 0), (.75, -.24), (0, -.5)], .04, R, .03, 0, 1.88, r=.01); golfball(-.72, -.45, .15, .15)
@w("球童", 14, 10)
def _(): mensch(-.4, 0, 0, hemd="weiss", hose="gruen", re=(.5, -.2, 1.15), **MANN); muetze_(-.4, 0, 1.76); golftasche(.45, -.05, .05, .9, 8)
def golftasche(x, y, z, s=1, ry=0):
    with T(x, y, z, ry=ry, s=s): zyl(0, 0, .6, .3, 1.2, R); zyl(0, 0, 1.2, .33, .1, "schwarz"); box(0, -.3, .45, .36, .16, .55, "#c9282f", .06); [(stab((a, b, 1.1), (a * 1.4, b, h), .025, "metall"), box(a * 1.4 + .06, b, h + .02, .2, .07, .13, "metall", .03)) for a, b, h in ((-.12, .05, 1.65), (.08, -.05, 1.8), (.0, .12, 1.95))]
