from dinge import *
from w_u4zug import uniform
from w_m7kleidung import oberteil
def werkbank(x=0, y=0, b=1.8, f="holz"): box(x, y, .78, b, .7, .1, f, .02); [stab((x + a, y + c, 0), (x + a, y + c, .75), .06, f) for a in (-b / 2 + .12, b / 2 - .12) for c in (-.25, .25)]
def schluessel_(x, y, z, s=1, ry=0, f="metall"):
    """Schraubenschlüssel."""
    with T(x, y, z, ry=ry, s=s): box(0, 0, 0, .16, .07, 1.0, f, .03); [platte([(.2 * math.cos(math.radians(a)), .2 * math.sin(math.radians(a))) for a in range(-235, 56, 20)] + [(.08, .05), (-.08, .05)], .08, f, 0, 0, k * .58, ry=0 if k > 0 else 180, r=.015) for k in (-1, 1)]
def hammer(x, y, z, s=1, ry=0):
    with T(x, y, z, ry=ry, s=s): stab((0, 0, -.6), (0, 0, .45), .055, "holz"); box(-.05, 0, .5, .5, .17, .19, "dgrau", .04)
def saege(x, y, z, s=1, ry=0):
    with T(x, y, z, ry=ry, s=s): platte([(-.7, -.05), (.5, -.2), (.5, .2), (-.7, .1)], .035, "metall", r=.005); platte([(.45, -.24), (.85, -.24), (.9, .22), (.45, .22)], .1, R, r=.04); [platte([(-.7 + .1 * i, -.055 - .0125 * i), (-.6 + .1 * i, -.0675 - .0125 * i), (-.65 + .1 * i, -.13 - .0125 * i)], .035, "metall", r=.003) for i in range(11)]
def werkzeugkasten(x, y, z, s=1, f=R):
    with T(x, y, z, s=s): box(0, 0, .28, 1.1, .5, .56, f, .05); box(0, 0, .6, 1.14, .54, .1, "dgrau", .03); rohr([(-.25, 0, .62), (-.25, 0, .85), (.25, 0, .85), (.25, 0, .62)], .045, "dgrau")
def muetze(x, y, z, f="blau", r=.41): rot(rund([(0, r * .85), (r * .6, r * .75), (r * .98, r * .3), (r, 0), (0, 0)]), f, x, y, z); platte([(-r * .75, 0), (r * .75, 0), (r * .5, r * .7), (0, r * .85), (-r * .5, r * .7)], .05, f, x, y - r * .75, z + .02, rx=180, r=.02)
def latz(x, y, f="blau"): platte([(-.2, 0), (.2, 0), (.17, .38), (-.17, .38)], .05, f, x, y - .3, .72, rx=94, r=.03)
@w("职业", 14, 12, 1)
def _(): mensch(-.85, 0, 0, hemd="orange", hose="orange", **MANN); bauhelm(-.85, 0, 1.8); mensch(0, -.15, 0, hemd="weiss", hose="weiss", **FRAU); plus(0, -.47, .95, .24, R); mensch(.85, 0, 0, hemd="weiss", hose="dgrau", **MANN); kochmuetze(.85, 0, 1.92)
def kochmuetze(x, y, z, s=1): zyl(x, y, z + .06, .27 * s, .24, "weiss"); [kugel(x + .17 * s * math.cos(a), y + .17 * s * math.sin(a), z + .26, .18 * s, "weiss") for a in [math.pi / 3 * i for i in range(6)]]; kugel(x, y, z + .3, .2 * s, "weiss")
@w("售货员", 16, 12)
def _():
    from w_s4kaufen import kasse
    from w_s1stadt import tuete_
    box(0, 0, .42, 2.3, .7, .84, "hgrau", .04); mensch(-.1, .55, .1, hemd=R, re=(.5, -.35, 1.05), **FRAU); kasse(.7, .0, .84, .5); tuete_(-.65, -.05, 1.12, .45, "gelb")
@w("厨师", 16, 12)
def _(): 
    from w_e5kochen import pfanne
    mensch(0, 0, 0, hemd="weiss", hose="dgrau", re=(.45, -.45, 1.0), **MANN); kochmuetze(0, 0, 1.93); [kugel(k * .09, -.3, z, .03, "dgrau") for k in (-1, 1) for z in (.75, .95)]; platte([(-.16, .1), (.16, .1), (0, -.1)], .06, R, 0, -.26, 1.18, r=.01); pfanne(.75, -.75, 1.0, s=.42)
@w("理发师", 14, 10)
def _():
    from w_s4kaufen import schere
    mensch(-.7, .35, 0, hemd=R, re=(.55, -.3, 1.45), **MANN); schere(.05, -.05, 1.65, .4, 60); mensch(.7, .1, 0, sitzt=True, hemd="grau", li=None, re=None, **FRAU); rot([(0, 1.28), (.14, 1.26), (.42, .75), (.55, .45), (.5, .45), (0, .7)], "hblau", .7, .1, 0); zyl(.7, .15, .4, .45, .14, "dgrau"); stab((.7, .15, 0), (.7, .15, .4), .1, "metall")
@w("导购", 14, 10)
def _():
    from w_s4kaufen import shirt
    mensch(-.95, 0, 0, hemd=R, re=(.5, -.35, 1.2), **FRAU); box(-1.08, -.31, 1.0, .16, .04, .1, "weiss", .01); mensch(1.1, 0, 0, hemd="grau", li=(-.45, -.35, 1.1), **MANN); shirt(.05, -.4, 1.25, .42, "blau"); rohr([(.05, -.4, 1.58), (.05, -.4, 1.7), (.12, -.4, 1.76), (.05, -.4, 1.82)], .02, "dgrau", weich=True)
@w("保安", 14, 10)
def _(): uniform("schwarz", -.1, 0, 0); platte([(-.13, .12), (.13, .12), (.13, -.03), (0, -.18), (-.13, -.03)], .04, "gold", -.02 - .2, -.31, 1.02, r=.01); stab((.32, -.16, .72), (.55, -.75, .85), .06, "schwarz"); stab((.55, -.75, .85), (.6, -.88, .88), .1, "leucht:gelb")
@w("快递员", 14, 10)
def _(): mensch(-.35, 0, 0, hemd=R, li=(-.2, -.6, .95), re=(.45, -.6, .95), **MANN); muetze(-.35, 0, 1.76, R); karton(-.22, -.62, 1.08, .8, .55, .6); 
@w("清洁工", 14, 10)
def _(): mensch(-.3, 0, 0, hemd="orange", re=(.45, -.35, 1.1), **FRAU); besen((.35, -.4, 2.0), (.15, -.45, .1)); eimer(.95, -.1, 0, .6, R)
@w("秘书", 16, 14)
def _(): 
    from w_s2hotel import telefon
    werkbank(0, -.1, 2.3); mensch(-.15, .55, .05, hemd=R, li=(-.35, -.45, 1.0), re=(.38, -.3, 1.35), **FRAU); laptop(-.3, -.1, .84, .45, 180); telefon(.75, -.1, 1.07, .32, "schwarz"); [blatt_p(-.9, -.1, .85 + .03 * i) for i in range(3)]
def blatt_p(x, y, z): box(x, y, z, .35, .48, .025, "weiss", .005, rz=6)
@w("会计", 16, 14)
def _(): 
    werkbank(0, -.1, 2.3); mensch(0, .55, .05, hemd=R, li=(-.38, -.5, 1.0), re=(.38, -.5, 1.0), brille="dgrau", **MANN); rechner(.1, -.15, .86, .42, rx=-90); stapel_(-.75, -.1, .84, 5, .15); stapel_(-1.0, -.2, .84, 3, .15); schein(.75, -.1, .87, .32, rx=0, rz=15)
def rechner(x, y, z, s=1, rx=0, f="dgrau"):
    with T(x, y, z, rx, s=s): box(0, 0, 0, 1.2, .2, 1.7, f, .1); box(0, -.08, .55, .95, .08, .35, "#bfe8c8", .03); text("88", .28, "schwarz", .22, -.13, .55, d=.01); [box(-.36 + .24 * i, -.1, .18 - .24 * j, .18, .1, .17, R if (i == 3 and j == 3) else "orange" if i == 3 else "weiss", .03) for i in range(4) for j in range(4)]
@w("工人", 14, 10)
def _(): mensch(-.1, 0, 0, hemd="orange", hose="dblau", re=(.45, -.4, 1.15), **MANN); bauhelm(-.1, 0, 1.8); [box(k * .15 - .1, -.29, .85, .07, .05, .5, "gelb", .01) for k in (-1, 1)]; stab((.38, -.42, .55), (.38, -.42, 1.9), .045, "holz"); platte([(-.2, 0), (.2, 0), (.18, -.4), (0, -.55), (-.18, -.4)], .05, "metall", .38, -.42, .58, r=.02)
@w("工程师", 14, 10)
def _(): mensch(-.3, 0, 0, hemd="weiss", re=(.42, -.42, 1.15), **MANN); bauhelm(-.3, 0, 1.8, f="weiss"); rolle_(.15, -.45, 1.2); zahnrad(.95, -.1, .5, .5)
def rolle_(x, y, z): stab((x - .1, y, z - .45), (x + .1, y, z + .55), .09, "blau")
def zahnrad(x, y, z, r, f=R, n=10, d=.2): platte([(r * k * math.cos(2 * math.pi * (i + o) / n), r * k * math.sin(2 * math.pi * (i + o) / n)) for i in range(n) for o, k in ((-.27, .78), (-.17, 1), (.17, 1), (.27, .78))], d, f, x, y, z, r=.02); zyl(x, y - d * .3, z, r * .35, d * .6, "dgrau", "y")
@w("电工", 14, 10)
def _(): mensch(-.5, 0, 0, hemd=R, re=(.5, -.35, 1.3), **MANN); bauhelm(-.5, 0, 1.8); box(.75, .2, 1.2, .95, .2, 1.3, "hgrau", .04); [box(.5 + .25 * i, .06, 1.45, .16, .08, .3, "schwarz", .02) for i in range(3)]; blitz(.75, .02, .95, .32); schraubenzieher((.0, -.36, 1.3), (.42, -.05, 1.32))
def schraubenzieher(p, q, f=R):
    P, Q = Vector(p), Vector(q); n = lambda t: tuple(P + (Q - P) * t); stab(n(-.1), n(.45), .06, "gelb"); stab(n(.45), n(1), .025, "metall")
@w("木匠", 16, 12)
def _(): werkbank(.2, -.1, 2.1); mensch(-.3, .5, 0, hemd=R, re=(.5, -.5, 1.15), **MANN); muetze(-.3, .5, 1.76, "blau"); box(.3, -.15, .9, 1.4, .3, .1, "hholz", .02); saege(.55, -.18, 1.15, .7, 35)
@w("水管工", 14, 10)
def _(): 
    mensch(-.6, 0, 0, hemd=R, re=(.45, -.4, 1.1), **MANN); latz(-.6, 0); muetze(-.6, 0, 1.76, R); schluessel_(-.05, -.45, 1.2, .55, 30)
    rohr([(.4, .1, .3), (.95, .1, .3), (.95, .1, 1.6), (1.5, .1, 1.6)], .15, "metall"); [zyl(*p, .2, .14, "dgrau", a) for *p, a in ((.45, .1, .3, "x"), (.95, .1, .95, "z"), (1.45, .1, 1.6, "x"))]; tropfen(.95, -.1, .6, .4)
@w("机械师", 16, 12)
def _(): auto(.75, .45, 0, .95, f="grau"); mensch(-.85, -.45, 0, hemd="blau", hose="blau", re=(.45, -.35, 1.15), **MANN); muetze(-.85, -.45, 1.76, "blau"); schluessel_(-.35, -.85, 1.25, .6, 25, R)
@w("农民", 14, 10)
def _(): 
    from w_s5sehenswertes import sonnenhut
    from w_e3vorrat import aehre
    mensch(-.4, 0, 0, hemd=R, re=(.45, -.35, 1.1), **MANN); latz(-.4, 0); sonnenhut(-.4, 0, 1.92); stab((.08, -.38, 0), (.08, -.38, 1.75), .04, "holz"); rohr([(-.12, -.38, 2.15), (-.12, -.38, 1.78), (.28, -.38, 1.78), (.28, -.38, 2.15)], .03, "metall"); stab((.08, -.38, 1.75), (.08, -.38, 2.15), .03, "metall"); [aehre(.75 + .22 * i, .0, .75, .75, ry=-6 + 6 * i) for i in range(3)]
@w("裁缝", 16, 12)
def _(): werkbank(0, -.1, 2.2); mensch(-.3, .5, .05, hemd=R, li=(-.3, -.5, 1.0), re=(.45, -.5, 1.0), **OMA); naehmaschine(.35, -.1, .84, .62); box(-.65, -.1, .87, .7, .5, .05, "blau", .02)
def naehmaschine(x, y, z, s=1, f="weiss"):
    with T(x, y, z, s=s): box(0, 0, .08, 1.4, .5, .16, f, .04); box(.5, 0, .5, .3, .36, .8, f, .07); box(-.0, 0, .85, 1.25, .34, .3, f, .1); box(-.5, 0, .6, .2, .28, .35, f, .05); stab((-.5, 0, .5), (-.5, 0, .15), .03, "metall"); zyl(.72, 0, .75, .17, .1, "dgrau", "x"); zyl(.2, 0, 1.12, .1, .25, R)
@w("程序员", 16, 12)
def _():
    werkbank(0, -.05, 2.3); mensch(-.45, -.75, 0, 180, sitzt=False, hemd=R, li=(-.35, -.5, 1.0), re=(.35, -.5, 1.0), **MANN); bildschirm(.25, .1, 1.05, 1.5, .95, "#1d2740"); [box(-.25 + e + l / 2, -.02, 1.8 - .13 * i, l, .03, .055, f, .005) for i, (e, l, f) in enumerate(((0, .4, R), (.12, .6, "gelb"), (.24, .5, "gruen"), (.24, .7, "hblau"), (.12, .4, "gelb"), (0, .3, R)))]
@w("设计师", 14, 12)
def _(): mensch(-.75, 0, 0, hemd="schwarz", hose="dgrau", re=(.5, -.35, 1.15), brille=R, **FRAU); box(.7, .1, 1.1, 1.4, .08, 1.2, "weiss", .03); [zyl(.35 + .33 * i, .0, 1.32, .13, .06, f, "y") for i, f in enumerate((R, "gelb", "blau"))]; platte([(-.4, 0), (.05, 0), (-.18, .38)], .05, "gruen", .55, .02, .65, r=.01); box(1.0, .02, .82, .35, .05, .35, "lila", .02); stift((-.35, -.45, 1.05), (.15, -.2, 1.35), .05)
@w("老师", 14, 10)
def _(): tafel(.45, .7, 1.45, 2.0, 1.25); text("ABC", .45, "weiss", .55, .6, 1.5, d=.01); mensch(-.65, 0, 0, hemd=R, re=(.65, .1, 1.45), li=(-.35, -.4, 1.0), **FRAU); buch(-.95, -.42, 1.05, s=.3, f="blau"); stab((-.05, .1, 1.45), (.3, .5, 1.62), .025, "holz")
@w("律师", 14, 10)
def _():
    from w_s1stadt import waage
    mensch(-.6, 0, 0, hemd="schwarz", hose="schwarz", li=(-.35, -.4, 1.0), **MANN); schlips(-.6, 0); buch(-.9, -.42, 1.05, s=.32, f=R); text("§", .24, "gelb", -.9, -.53, 1.05, d=.01); waage(.7, 0, .95, .95)
def schlips(x, y, f=R, z=0): platte([(-.17, .12), (.17, .12), (0, -.25)], .04, "weiss", x, y - .245, 1.13 + z, rx=82, r=.01); platte([(-.05, .08), (.05, .08), (.02, 0), (.055, -.28), (0, -.36), (-.055, -.28), (-.02, 0)], .05, f, x, y - .29, 1.1 + z, rx=84, r=.01)
@w("记者", 14, 10)
def _(): mensch(-.7, 0, 0, hemd=R, re=(.6, -.35, 1.35), **FRAU); mik((-.1, -.36, 1.3), (.12, -.38, 1.62)); mensch(.85, 0, 0, hemd="grau", mund="o", **MANN); brett_(-1.12, -.4, .85, .32, 3, False)
def mik(p, q, f="dgrau", k=R): P, Q = Vector(p), Vector(q); stab(p, tuple(P + (Q - P) * .8), .05, f, .065); kugel(*q, .13, k)
@w("科学家", 14, 10)
def _(): mensch(-.35, 0, 0, hemd="weiss", hose="dgrau", re=(.5, -.4, 1.25), brille="dgrau", **{**OPA, "brauen": "weiss"}); kolben(.25, -.45, 1.4, .5, "gruen"); [kugel(.25 + a, -.45, 1.88 + b, r, "#9be8ac") for a, b, r in ((0, 0, .06), (.08, .16, .08), (-.05, .33, .1))]; kittel(-.35, 0)
def kittel(x, y): rot([(.29, .75), (.38, .35), (.34, .35), (.2, .75)], "weiss", x, y, 0); stab((x, y - .33, .4), (x, y - .27, 1.12), .012, "grau")
@w("演员", 14, 10)
def _(): 
    box(0, .5, -.05, 3.0, 1.8, .1, "holz", .02); [haut(lambda u, v, k=k: (k * (1.5 - .55 * u), 1.1 - .07 * math.sin(u * 22), 2.6 * v), R, 40, 4, .06) for k in (-1, 1)]; box(0, 1.1, 2.55, 3.1, .2, .3, R, .05); mensch(0, .3, 0, hemd="lila", hose="schwarz", li=(-.6, -.15, 1.5), re=(.6, -.15, 1.5), mund="froh", augen="froh", **MANN)
@w("法官", 16, 12)
def _(): box(0, -.1, .5, 2.2, .7, 1.0, "braun", .05); box(0, -.1, 1.03, 2.35, .85, .1, "dbraun", .03); mensch(-.15, .5, .3, hemd="schwarz", re=(.5, -.4, 1.15), **{**MANN, "haar": "weiss", "stil": "bob"}); platte([(-.1, .1), (.1, .1), (.06, -.2), (-.06, -.2)], .05, "weiss", -.15, .2, 1.4, r=.01); richterhammer(.55, -.15, 1.35, .55)
def richterhammer(x, y, z, s=1, f=R):
    with T(x, y, z, s=s): zyl(-.1, 0, -.42, .35, .12, "dbraun"); zyl(0, 0, .1, .22, .7, f, "x", ry=-25); [zyl(k * .33, 0, .1 + k * .15, .25, .1, "gold", "x", ry=-25) for k in (-1, 1)]; stab((.05, 0, .25), (.45, 0, 1.0), .06, "holz")
@w("兽医", 14, 10)
def _(): mensch(-.55, 0, 0, hemd="weiss", hose="gruen", re=(.55, -.3, 1.0), li=(-.3, -.38, 1.0), **FRAU); plus(-.4, -.31, 1.08, .16, R); rohr([(-.75, -.2, 1.22), (-.68, -.34, .95), (-.55, -.36, .85), (-.42, -.34, .95), (-.35, -.2, 1.22)], .025, "dgrau", weich=True); box(.65, .1, .45, 1.1, .7, .9, "hgrau", .04); hund(.7, .0, .9, .62)
def hund(x, y, z, s=1, f="#c98a4b"):
    with T(x, y, z, s=s): rot(rund([(0, 0), (.42, .02), (.4, .45), (.24, .8), (0, .85)]), f); [kugel(k * .3, -.28, .08, .14, "#f0d9b8", (.9, 1.3, .7)) for k in (-1, 1)]; [stab((k * .17, -.28, .1), (k * .15, -.2, .6), .09, f) for k in (-1, 1)]; kugel(0, -.08, 1.05, .38, f); kugel(0, -.4, .97, .19, "#f0d9b8", (1, .9, .8)); kugel(0, -.57, 1.03, .07, "schwarz"); [(kugel(k * .15, -.4, 1.17, .05, "schwarz"), kugel(k * .38, -.05, 1.0, .15, "#8a5a2b", (.55, .9, 1.7))) for k in (-1, 1)]; rohr([(.3, .25, .2), (.6, .3, .35), (.65, .3, .6)], .07, f, weich=True); ring(0, -.05, .76, .24, .045, R)
@w("心理学家", 14, 12)
def _(): 
    from w_m2beziehungen import blase_
    mensch(-1.05, .2, .0, 55, sitzt=True, hemd=R, brille="dgrau", li=(-.3, -.45, .95), re=(.3, -.45, .95), **MANN); sessel(-1.1, .25); box(.65, .2, .28, 1.7, .7, .3, "blau", .12); box(1.3, .2, .55, .45, .7, .45, "blau", .14); stab((-.05, .1, .55), (.95, .1, .6), .2, "grau"); kopf(1.25, .05, .98, .33, ry=60, rz=20, **MANN); sprech(.9, .1, 1.75, .85, .5, "weiss", 1); [kugel(.65 + .25 * i, .0, 1.75, .06, "dgrau") for i in range(3)]
def sessel(x, y): box(x, y + .1, .28, .8, .75, .35, "braun", .1); box(x - .25, y + .3, .7, .55, .3, .9, "braun", .12, rz=55)
@w("摄影师", 14, 10)
def _():
    from w_s5sehenswertes import kamera
    mensch(0, 0, 0, hemd="schwarz", hose="dgrau", li=(-.28, -.62, 1.55), re=(.28, -.62, 1.55), **MANN); kamera(0, -.62, 1.6, .36); [stab((0, -.6, 1.25), (a, b, 0), .035, "dgrau") for a, b in ((-.5, -.9), (.5, -.9), (0, -.1))]; box(0, -.6, 1.3, .22, .2, .12, "dgrau", .02)
@w("歌手", 14, 10)
def _():
    from w_m5gefuehle import note
    mensch(-.1, 0, 0, hemd=R, rock=R, re=(.35, -.42, 1.35), li=(-.6, -.15, 1.5), mund="froh", augen="froh", **FRAU); mik((.27, -.42, 1.25), (.13, -.5, 1.5), "dgrau", "schwarz"); note(.95, -.1, 1.7, .4); note(-1.05, -.1, 1.95, .32, "gelb")
@w("政治家", 14, 10)
def _(): platte([(-.55, 0), (.55, 0), (.7, 1.1), (-.7, 1.1)], .5, "blau", 0, -.35, 0, r=.05); box(0, -.35, 1.12, 1.55, .65, .08, "dblau", .03); stern(0, -.63, .6, .25); mensch(0, .3, .25, hemd="schwarz", re=(.6, -.2, 1.5), mund="o", **{**MANN, "haar": "grau"}); schlips(0, .3, R, .25); [stab((k * .15, -.35, 1.15), (k * .1, -.2, 1.42), .02, "dgrau") for k in (-1, 1)]; [kugel(k * .1, -.2, 1.45, .06, "schwarz") for k in (-1, 1)]
@w("研究员", 16, 12)
def _():
    from w_b1schule import mikro_
    werkbank(.2, -.1, 2.0, "weiss"); mensch(-.35, .5, .0, hemd="weiss", re=(.5, -.4, 1.05), brille="blau", **FRAU); mikro_(.45, -.1, .84, .5, R); blatt_p(-.45, -.15, .86)
