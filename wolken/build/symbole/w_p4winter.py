from sport import *
from essen import weichform
from w_s4kaufen import schnee
def schneeberg(x=0, y=0, z=0, s=1):
    with T(x, y, z, s=s): rot([(0, 1.6), (.5, .95), (.95, .4), (1.3, 0), (0, 0)], "#8f9ab8", n=7, ecken=True); rot([(0, 1.64), (.3, 1.24), (.5, .98), (.36, .86), (0, 1.1)], "weiss", n=7, ecken=True)
def ski(x, y, z, l=1.5, f=R, ry=0): 
    with T(x, y, z, ry=ry): rohr([(-l / 2, 0, 0), (l / 2 - .15, 0, 0), (l / 2, 0, .06), (l / 2 + .1, 0, .2)], .045, f)
def muetze2(x, y, z, f="blau", b="weiss", r=.4): rot(rund([(0, r * 1.05), (r * .6, r * .85), (r * .98, r * .3), (r, 0), (0, 0)]), f, x, y, z); ring(x, y, z + .02, r * .98, .06, b); kugel(x, y, z + r * 1.1, .1, b)
FAHR = dict(K=(.3, 1.55), S=(.18, 1.05), H=(-.1, .62), A=(((.4, .85), (.62, .95)), ((.4, .85), (.6, .95))), B=(((.22, .45), (.05, .08)), ((.22, .45), (.05, .08))))
def hang(b=3.0, h=1.2, t=1.2): platte([(-b / 2, 0), (b / 2, 0), (b / 2, .15), (-b / 2, h)], t, "weiss", 0, 0, -.1, r=.03)
@w("滑雪", 14, 8)
def _(): hang(3.2, 1.3); a = math.degrees(math.atan2(1.15, 3.2)); W_ = lambda: (figur(0, 0, .05, 1, hemd=R, **FAHR), muetze2(.3, 0, 1.68), [ski(.1, k * .15, .05, 1.7, "blau") for k in (-1, 1)], [stab((.62, k * .26, .98), (-.35, k * .45, .25), .025, "dgrau") for k in (-1, 1)]); T_auf(-.15, -.05, .72, a, W_)
def T_auf(x, y, z, ry, fn):
    with T(x, y, z, ry=ry): fn()
def schuh_eis(x=0, y=0, z=0, s=1, f="weiss"):
    with T(x, y, z, s=s): platte(weichform([(-.55, .95), (.05, .95), (.05, .35), (.55, .15), (.72, -.1), (.6, -.25), (-.55, -.25), (-.62, .1)]), .5, f, r=.12); stab((-.35, 0, -.25), (-.35, 0, -.45), .05, "metall"); stab((.35, 0, -.25), (.35, 0, -.45), .05, "metall"); rohr([(-.65, 0, -.5), (.6, 0, -.5), (.78, 0, -.42), (.82, 0, -.28)], .045, "metall"); [stab((.02 + .06 * i, -.27, .72 - .16 * i), (.1 + .08 * i, .27, .72 - .16 * i), .03, R) for i in range(4)]; box(-.25, 0, .98, .65, .54, .12, R, .05)
@w("滑冰", 14, 10)
def _(): from runde3 import ath; box(0, 0, -.06, 3.0, 1.3, .1, "#cdeeff", .03); p = ath(-.05, 0, 0, 1, boden=.1, lean=26, arme=((-58, -40), (70, 88)), beine=((36, -14), (-48, -74)), hemd=R, hose="dblau", lang=True, aermel=True, schuh="weiss", kufe="metall", neig=-10); k = p["kopf"]; muetze2(k.x, 0, k.z + .17, r=.36)
@w("滑雪板", 14, 8)
def _(): [ski_steh(x, y) for x, y in ((-.75, .1), (-.4, .0))]; platte([(.27 * math.cos(t), 1.25 * math.sin(t)) for t in [2 * math.pi * i / 40 for i in range(40)]], .08, "blau", .55, 0, 0, r=.03); [box(.55, -.07, z, .4, .08, .16, "schwarz", .03) for z in (-.4, .4)]; stern(.55, -.07, 0, .14, "gelb")
def ski_steh(x, y): platte([(-.1, -1.25), (.1, -1.25), (.1, 1.0), (0, 1.3), (-.1, 1.0)], .06, R, x, y, 0, r=.02); box(x, y - .05, -.1, .17, .1, .4, "schwarz", .03)
@w("滑雪场", 16, 12)
def _(): 
    schneeberg(-.3, .7, 0, 1.35); schneeberg(1.0, .9, 0, .95); platte([(-1.7, 0), (1.7, 0), (1.7, .1), (-1.7, .7)], 1.0, "weiss", 0, -.3, -.1, r=.03); [tanne(x, y, z, .42) for x, y, z in ((-1.35, -.1, .5), (-1.0, .1, .45), (1.35, 0, .05))]; T_auf(-.1, -.5, .28, 10, lambda: (figur(0, 0, .05, .5, hemd=R, **FAHR), [ski(.05, k * .08, .03, .9, "blau") for k in (-1, 1)]))
def tanne(x, y, z, s=1, f="dgruen"):
    with T(x, y, z, s=s): stab((0, 0, 0), (0, 0, .4), .1, "braun"); [rot([(0, .75), (.55 - .12 * i, 0), (0, 0)], f, 0, 0, .3 + .42 * i) for i in range(3)]
@w("雪橇", 18, 14)
def _(): [box(0, y, .5, 1.8, .16, .07, R if i % 2 == 0 else "hholz", .02) for i, y in enumerate((-.38, -.19, 0, .19, .38))]; [rohr([(-.95, k * .35, .08), (.8, k * .35, .08), (1.15, k * .35, .25), (1.2, k * .35, .55), (1.0, k * .35, .68)], .05, "holz", weich=True) for k in (-1, 1)]; [stab((x, k * .35, .1), (x, k * .3, .5), .045, "holz") for x in (-.6, .5) for k in (-1, 1)]; stab((1.05, -.4, .65), (1.05, .4, .65), .045, "holz"); rohr([(1.1, -.3, .65), (1.6, -.35, .5), (1.9, -.1, .75)], .025, "dgrau", weich=True); [kugel(x, y, -.02, .16, "weiss", (2, 1, .4)) for x, y in ((-.8, -.6), (.3, -.75), (1.0, -.5))]
@w("缆车", 16, 10)
def _(): stab((-1.7, 0, 1.75), (1.7, 0, 2.3), .03, "schwarz"); box(0, 0, 2.03, .5, .14, .12, "dgrau", .03, ry=-9); stab((0, 0, 2.0), (0, 0, 1.3), .05, "dgrau"); box(0, 0, .7, 1.4, 1.1, 1.2, R, .18); [box(k * .33, -.54, .85, .55, .06, .55, "#a9dcfa", .06) for k in (-1, 1)]; box(.69, 0, .85, .06, .8, .55, "#a9dcfa", .06); schneeberg(-.4, 1.9, -.75, 1.2)
@w("花样滑冰", 14, 10)
def _(): box(0, 0, -.06, 2.6, 1.2, .1, "#cdeeff", .03); figur(0, 0, .08, 1, K=(.42, 1.45), S=(.28, 1.05), H=(0, .7), A=(((.5, 1.25), (.75, 1.45)), ((.0, 1.1), (-.3, 1.3))), B=(((.02, .36), (.02, .08)), ((-.45, .8), (-.95, .95))), hemd=R, hose="haut", schuh="weiss", stil="dutt"); rot([(.2, .12), (.28, .05), (.5, -.12), (.46, -.13), (.1, .05)], R, .0, 0, .8, ry=15); stab((-.15, -.15, .02), (.25, -.15, .02), .03, "metall"); funkel(.95, -.3, 2.1, .16)
def ringe(x, y, z, s=1, r=.07): [ring(x + a * s, y + b, z + c * s, .4 * s, r * s, f, "y") for a, b, c, f in ((-.92, 0, .2, "blau"), (0, 0, .2, "schwarz"), (.92, 0, .2, R), (-.46, -.06, -.22, "gelb"), (.46, -.06, -.22, "gruen"))]
@w("冬奥会", 14, 10, 1)
def _(): platte_w(); ringe(0, 0, .0, .95); schnee(0, -.1, 1.0, .38, "#8fd0ff")
def platte_w(): box(0, .12, 0, 3.0, .08, 1.5, "weiss", .08)
@w("运动", 14, 10, 1)
def _(): fussball(-.7, .1, .55, .5); basketball(.55, .15, .6, .5); tennisball(0, -.3, -.4, .34); [zyl(.75 + k * .42, -.2, -.55, .26, .16, "dgrau", "x") for k in (-1, 1)]; stab((.35, -.2, -.55), (1.15, -.2, -.55), .06, "stahl"); ttschl(-.85, -.2, -.45, .55, -20)
def ttschl(*a): from w_p2schlaeger import ttschl as t; t(*a)
@w("跑步", 14, 10)
def _(): from runde3 import ath, LAUFEN; ath(hemd=R, hose="dblau", **LAUFEN)
@w("爬山", 14, 10)
def _(): 
    platte([(-1.7, 0), (1.5, 0), (1.5, 1.6), (1.1, 1.5), (.6, 1.0), (0, .75), (-.7, .3)], 1.0, "#8fa87a", 0, .1, -.4, r=.04); figur(-.25, -.1, .2, .85, K=(.22, 1.62), S=(.12, 1.1), H=(-.05, .64), A=(((.4, .95), (.62, 1.1)), ((.1, .85), (.3, .9))), B=(((.3, .55), (.35, .28)), ((-.12, .32), (-.35, .1))), hemd=R); box(-.4, -.1, 1.1, .32, .5, .55, "blau", .1); stab((.3, -.32, 1.25), (.4, -.32, .35), .03, "holz")
@w("散步", 14, 10)
def _(): from runde3 import ath; p = ath(-.5, boden=-.055, lean=2, arme=((14, 30), (-20, -8)), beine=((22, 8), (-16, -34)), hemd=R, hose="dblau", lang=True, aermel=True, blick=58); h = p["hand_v"]; hund_k(.75, -.1, -.02, .55); rohr([(h.x, h.y, h.z), (.35, -.25, .4), (.92, -.2, .4)], .02, "dgrau", weich=True); box(.05, 0, -.07, 3.0, 1.0, .1, "#8fcf6a", .03)
def hund_k(x, y, z, s): 
    with T(x, y, z, s=s): kugel(0, 0, .55, .3, "#c98a4b", (1.5, .8, .85)); [stab((a, b, .45), (a, b, .08), .08, "#c98a4b") for a in (-.3, .3) for b in (-.12, .12)]; kugel(.5, 0, .95, .28, "#c98a4b"); kugel(.72, 0, .88, .14, "#f0d9b8", (1.2, .9, .8)); kugel(.86, 0, .92, .05, "schwarz"); [kugel(.62, k * .13, 1.05, .04, "schwarz") for k in (-1, 1)]; [kugel(.45, k * .27, .9, .12, "#8a5a2b", (.8, .4, 1.5)) for k in (-1, 1)]; rohr([(-.42, 0, .65), (-.6, 0, .85), (-.58, 0, 1.0)], .06, "#c98a4b", weich=True); ring(.38, 0, .75, .17, .03, R, ry=30)
@w("田径", 14, 12, 1)
def _(): from runde3 import ath; box(0, 0, -.06, 3.4, 1.3, .1, R, .02); [stab((-1.7, y, 0), (1.7, y, 0), .02, "weiss") for y in (-.4, .05, .5)]; huerde(.02); ath(-.1, -.02, 1.24, .95, frei=True, lean=24, arme=((-52, 10), (74, 112)), beine=((84, 66), (-50, -98)), hemd="blau", hose="weiss", neig=-8)
def huerde(x): [stab((x, k * .42, 0), (x, k * .42, .72), .04, "dgrau") for k in (-1, 1)]; box(x, 0, .72, .06, .95, .18, "weiss", .02); [box(x - .02, y, .72, .06, .15, .19, "schwarz", .01) for y in (-.35, .35)]
@w("马拉松", 14, 10, 1)
def _(): from runde3 import ath, LAUFEN; p = ath(-.3, -.2, 0, 1, hemd=R, hose="dblau", **{**LAUFEN, "arme": ((-74, 14), (42, 128))}); b = p["brust"]; tuch_nr(b.x + .1, b.y - .28, b.z + .02); [stab((x, .6, 0), (x, .6, 2.3), .06, "dgrau") for x in (-1.3, 1.3)]; box(0, .6, 2.3, 2.75, .1, .45, "gelb", .03); text("ZIEL", .36, "schwarz", 0, .53, 2.3, d=.01)
def tuch_nr(x, y, z):
    with T(x, y, z, ry=13): box(0, 0, 0, .34, .03, .26, "weiss", .01); text("42", .2, "schwarz", 0, -.03, 0, d=.01)
@w("体操", 14, 10)
def _(): [(stab((k * .35, 0, 2.9), (k * .35, 0, 2.05), .025, "dgrau"), ring(k * .35, 0, 1.92, .14, .035, "holz", "y")) for k in (-1, 1)]; mensch(0, .05, -.15, hemd=R, hose="weiss", li=(-.35, -.02, 1.98), re=(.35, -.02, 1.98), s=1.0, bein=((-.35, 0), (.35, 0)), **{**FRAU, "stil": "kurz"})
def gurt(x, y, z, f="schwarz"): ring(x, y, z, .285, .045, f); [stab((x + .02, y - .3, z), (x + k * .12, y - .33, z - .28), .03, f) for k in (-1, 1)]
@w("武术", 14, 10)
def _(): figur(-.2, 0, 0, K=(-.3, 1.62), S=(-.2, 1.12), H=(0, .72), A=(((.05, 1.15), (.15, 1.35)), ((-.4, .95), (-.2, 1.05))), B=(((.45, .95), (1.0, 1.25)), ((-.02, .36), (-.05, .08))), hemd="weiss", hose="weiss", barfuss=False, schuh="haut", blick=65); ring(-.2, 0, .8, .27, .05, "schwarz", ry=10); stab((-.12, -.27, .78), (-.2, -.32, .48), .035, "schwarz")
@w("太极拳", 14, 10)
def _(): mensch(0, 0, 0, hemd="weiss", hose="weiss", li=(-.6, -.35, 1.3), re=(.55, -.4, .95), bein=((-.25, -.1), (.25, .05)), **{**OPA, "augen": "zu"}); yinyang(1.05, .2, 1.85, .34)
def yinyang(x, y, z, r):
    zyl(x, y, z, r, .1, "weiss", "y"); p = [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a in range(90, 271, 10)] + [(r / 2 * math.cos(math.radians(a)), -r / 2 + r / 2 * math.sin(math.radians(a))) for a in range(270, 451, 15)][1:] + [(r / 2 * math.cos(math.radians(a)), r / 2 + r / 2 * math.sin(math.radians(a))) for a in range(270, 89, -15)][1:]; platte(p, .04, "schwarz", x, y - .05, z, r=.002); zyl(x, y - .06, z + r / 2, r * .15, .05, "weiss", "y"); zyl(x, y - .06, z - r / 2, r * .15, .05, "schwarz", "y")
def boxhs(x, y, z, s=1, ry=0, f=R, k=1):
    with T(x, y, z, ry=ry, s=s): kugel(0, 0, .15, .5, f, (1, .85, 1.1)); kugel(k * .42, -.2, .0, .24, f, (.8, .9, 1.4), ry=-k * 20); zyl(0, 0, -.48, .34, .45, f, r2=.36); zyl(0, 0, -.55, .36, .22, "weiss")
@w("拳击", 14, 10)
def _(): boxhs(-.5, .1, .15, 1, 15, R, 1); boxhs(.6, -.2, -.05, 1, -15, "blau", -1)
@w("柔道", 14, 10)
def _(): figur(-.45, 0, 0, K=(.1, 1.6), S=(.0, 1.1), H=(-.12, .64), A=(((.3, 1.05), (.6, 1.1)), ((.3, 1.2), (.6, 1.25))), B=(((.1, .36), (.15, .08)), ((-.3, .36), (-.5, .08))), hemd="weiss", hose="weiss", schuh="haut"); figur(.65, 0, 0, K=(-.1, 1.6), S=(.0, 1.1), H=(.12, .64), A=(((-.3, 1.0), (-.6, 1.0)), ((-.3, 1.15), (-.6, 1.2))), B=(((-.1, .36), (-.15, .08)), ((.3, .36), (.5, .08))), hemd="blau", hose="blau", schuh="haut", blick=-65); [ring(x, 0, .75, .275, .05, f) for x, f in ((-.53, "schwarz"), (.73, "schwarz"))]; box(.1, 0, -.06, 2.7, 1.3, .1, "#e8c36a", .02)
def scheibe_(x, y, z, r, rz=0): 
    with T(x, y, z, rz=rz): [zyl(0, -.02 * i, 0, r * (1 - i / 5), .12, f, "y") for i, f in enumerate(("weiss", "schwarz", "blau", R, "gelb"))]
@w("射箭", 14, 10)
def _(): scheibe_(1.15, .2, 1.05, .62, -28); [stab((1.15 + k * .3, .3, .7), (1.15 + k * .42, .35, 0), .04, "holz") for k in (-1, 1)]; figur(-.7, 0, 0, K=(0, 1.66), S=(0, 1.12), H=(0, .64), A=(((-.35, 1.2), (.1, 1.25)), ((.35, 1.2), (.65, 1.22))), B=(((.12, .36), (.25, .08)), ((-.12, .36), (-.25, .08))), hemd=R); rohr([(-.35 + .0, .24, .45), (-.02, .24, .75), (.02, .24, 1.22), (-.02, .24, 1.7), (-.35, .24, 1.98)], .04, "holz", weich=True); rohr([(-.35, .24, .45), (-.58, .1, 1.25), (-.35, .24, 1.98)], .01, "weiss"); stab((-.58, .05, 1.25), (.3, .2, 1.24), .02, "dgrau"); rot([(0, .12), (.05, 0), (0, 0)], "metall", .3, .2, 1.24, ry=90)
@w("攀岩", 14, 8)
def _(): box(.45, .4, 1.3, 2.0, .5, 2.7, "#c9b48e", .06); q = random.Random(9); [kugel(-.4 + 1.7 * q.random(), .13, .2 + 2.3 * q.random(), .1, f, (1.2, .8, .8)) for f in ("blau", "gelb", "gruen", "lila", "orange") * 4]; mensch(.3, -.18, .45, 180, hemd=R, li=(-.35, -.18, 1.75), re=(.42, -.18, 1.35), bein=((-.12, -.15), (.18, -.15)), **MANN); stab((.3, -.1, 1.2), (.3, .1, 2.75), .02, "gelb")
@w("滑板", 18, 14)
def _(): platte([(-1.25, .28), (-.95, .02), (.95, .02), (1.25, .28), (1.22, .34), (.9, .1), (-.9, .1), (-1.22, .34)], .62, R, r=.02); [(box(k * .68, 0, -.06, .22, .4, .12, "metall", .03), [zyl(k * .68, j * .3, -.17, .14, .16, "gelb", "y") for j in (-1, 1)]) for k in (-1, 1)]
def stange_(z): [stab((x, y, 0), (x, y, 2.0), .05, "dgrau") for x, y in ((.9, -.9), (.9, .9))]; [stab((.9, -.9 + .45 * i, z), (.9, -.45 + .45 * i, z), .035, R if i % 2 else "weiss") for i in range(4)]
@w("跳高", 30, 12)
def _(): stange_(1.5); box(1.6, 0, .2, 1.0, 1.9, .4, "blau", .06); figur(1.75, -.05, 1.6, .85, ry=-78, K=(.12, 1.62), S=(.05, 1.12), H=(.12, .62), A=(((.2, 1.4), (.15, 1.75)), ((-.2, .9), (-.25, .7))), B=(((.2, .3), (-.1, .12)), ((.15, .3), (-.15, .15))), hemd=R, hose="weiss", kurz=True)
@w("跳远", 14, 12)
def _(): from runde3 import ath; box(1.1, 0, -.06, 2.0, 1.2, .12, "#f0d28a", .03); box(-.9, 0, -.06, 2.0, 1.2, .1, R, .02); box(.06, 0, .0, .12, 1.2, .02, "weiss", .005); ath(.35, 0, .95, .95, frei=True, lean=16, arme=((96, 84), (110, 96)), beine=((84, 52), (76, 46)), hemd="blau", hose="weiss", neig=-4); B = [(-1.35 + 1.25 * t, -.2, .3 + 1.35 * t - .62 * t * t) for t in [i / 8 for i in range(9)]]; rohr(B, .055, "gelb", weich=True); pfeil((-.24, -.2, .97), (.0, -.2, 1.08), "gelb", .055, .2)
def bogen_(x): rohr([(-1.3, -.2, .35), (-.9, -.2, .85), (-.4, -.2, 1.05)], .04, "gelb", weich=True)
