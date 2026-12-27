from sport import *
from w_p4winter import ringe
from w_s3bank import coin
from mehr import *
def hantel(x=0, y=0, z=0, s=1, ry=0, rz=0, f=R):
    with T(x, y, z, ry=ry, rz=rz, s=s): stab((-.6, 0, 0), (.6, 0, 0), .09, "metall"); [(zyl(k * .62, 0, 0, .48, .22, f, "x", b=.06), zyl(k * .84, 0, 0, .36, .2, f, "x", b=.06)) for k in (-1, 1)]
def matte(x=0, l=2.4, f="lila"): box(x, 0, -.04, l, .9, .07, f, .03)
@w("锻炼", 14, 10, 1)
def _(): mensch(0, 0, 0, hemd=R, li=(-.55, -.2, 1.45), re=(.55, -.2, 1.45), mund="froh", bein=((-.12, 0), (.12, 0)), **MANN); [hantel(k * .58, -.2, 1.52, .32) for k in (-1, 1)]
@w("减肥", 14, 14, 1)
def _(): box(0, 0, 0, 1.9, 1.6, .22, "weiss", .1); box(0, -.45, .12, .7, .35, .04, "schwarz", .03); text("60", .26, "leucht:gruen", 0, -.45, .15, rx=0, d=.01); mensch(0, .15, .1, hemd=R, s=.95, mund="froh", **MANN); pfeil((1.05, -.2, 1.9), (1.05, -.2, .8), "gruen", .08, .24)
@w("健身房", 18, 14)
def _():
    box(0, .95, 1.25, 3.7, .1, 2.6, "#cfd3dd", .02); box(0, 0, -.05, 3.7, 2.0, .1, "dgrau", .02); text("FITNESS", .42, R, .0, .86, 2.3, d=.03)
    laufband(-1.05, .2, 0, .68, "grau")
    mensch(.75, -.15, 0, hemd=R, hose="schwarz", li=(-.5, -.1, 1.75), re=(.5, -.1, 1.75), mund="lach", s=.95, **MANN); stab((-.3, -.24, 1.72), (1.8, -.24, 1.72), .045, "metall"); [(zyl(.75 + k * .86, -.24, 1.72, .33, .1, "schwarz", "x"), zyl(.75 + k * .97, -.24, 1.72, .24, .1, "schwarz", "x")) for k in (-1, 1)]
    hantel(-.75, -.75, .15, .3, rz=15, f="blau")
def langh(x, y, z, s=1):
    with T(x, y, z, rz=90, s=s): stab((-1.3, 0, 0), (1.3, 0, 0), .04, "metall"); [(zyl(k * 1.0, 0, 0, .42, .12, R, "x"), zyl(k * 1.14, 0, 0, .3, .1, "schwarz", "x")) for k in (-1, 1)]
@w("哑铃", 18, 18)
def _(): hantel(ry=-22)
def laufband(x=0, y=0, z=0, s=1, f=R):
    with T(x, y, z, s=s): box(0, 0, .12, 2.4, 1.0, .2, "dgrau", .06); box(-.05, 0, .23, 2.1, .72, .04, "schwarz", .02); [stab((.95, k * .45, .2), (1.15, k * .45, 1.45), .06, f) for k in (-1, 1)]; box(1.12, 0, 1.5, .2, 1.05, .45, f, .06, ry=-20); box(.99, 0, 1.55, .04, .6, .25, "leucht:hblau", .01, ry=-20); [stab((1.05, k * .45, 1.15), (.45, k * .45, 1.15), .045, f) for k in (-1, 1)]
@w("跑步机", 28, 14)
def _(): laufband()
@w("瑜伽", 14, 12)
def _(): matte(0, 2.0); sitz()
def sitz():
    with T(0, 0, -.45): stab((0, 0, .62), (0, 0, 1.12), .27, R, .24); kopf(0, 0, 1.66, .37, stil="dutt", augen="zu"); [rohr([(k * .22, 0, 1.12), (k * .5, -.05, 1.5), (k * .3, -.05, 2.0), (k * .04, -.05, 2.28)], .085, "haut", weich=True) for k in (-1, 1)]; kugel(0, -.05, 2.32, .12, "haut"); [(stab((k * .12, 0, .6), (k * .72, -.3, .55), .13, "blau"), stab((k * .72, -.3, .55), (-k * .05, -.5, .52), .11, "blau"), kugel(-k * .12, -.55, .55, .12, "haut", (1.4, 1, .8))) for k in (-1, 1)]
@w("俯卧撑", 14, 10)
def _(): matte(); figur(-.9, 0, .05, 1, K=(1.62, .98), S=(1.25, .72), H=(.45, .45), A=(((1.22, .4), (1.28, .1)), ((1.22, .4), (1.28, .1))), B=(((-.1, .25), (-.6, .1)), ((-.1, .25), (-.6, .1))), hemd=R, blick=80)
@w("仰卧起坐", 14, 10)
def _(): matte(); figur(-.3, 0, .05, 1, K=(-.5, 1.05), S=(-.45, .62), H=(0, .25), A=(((-.1, .85), (-.35, 1.0)), ((-.1, .85), (-.35, 1.0))), B=(((.55, .68), (.8, .1)), ((.55, .68), (.8, .1))), hemd=R, blick=55); pfeil((-1.5, -.2, .45), (-1.5, -.2, 1.35), "gelb", .06, .19)
@w("深蹲", 14, 10)
def _(): figur(0, 0, 0, 1, K=(.25, 1.4), S=(.12, .92), H=(-.25, .5), A=(((.45, .92), (.8, .95)), ((.45, .92), (.8, .95))), B=(((.3, .52), (.12, .08)), ((.3, .52), (.12, .08))), hemd=R, blick=65); pfeil((-.85, -.2, 1.4), (-.85, -.2, .6), "gelb", .06, .19)
@w("热身", 14, 10, 1)
def _(): mensch(-.1, 0, 0, hemd=R, li=(-.75, -.05, 1.1), re=(.75, -.05, 1.1), bein=((-.18, 0), (.18, 0)), **MANN); feuer(.95, -.1, .0, .62)
@w("拉伸", 14, 10)
def _(): matte(); figur(-.75, 0, .03, 1, K=(.72, .82), S=(.38, .62), H=(0, .2), A=(((.75, .45), (1.15, .32)), ((.75, .45), (1.15, .32))), B=(((.6, .13), (1.15, .13)), ((.6, .13), (1.15, .13))), hemd=R, blick=70)
@w("出汗", 14, 10)
def _(): kopf(0, 0, 0, 1, mund="o", wangen=True, augen="zu", brauen="sorge"); [tropfen(*auf(x, z, 1.08), .42) for x, z in ((-.55, .42), (.5, .5), (.75, .0), (-.78, -.1))]; [tropfen(x, -.2, z, .3) for x, z in ((1.2, .6), (-1.2, .5))]; ring(0, .04, .52, .9, .1, R, rx=-8)
@w("更衣室", 20, 14)
def _(): [(box(-1.05 + .7 * i, .6, 1.0, .66, .5, 1.9, "blau", .03), box(-1.05 + .7 * i, .33, 1.0, .58, .05, 1.8, R if i == 1 else "#5fa8ff", .02), [stab((-1.2 + .7 * i, .29, 1.6 + .08 * j), (-.9 + .7 * i, .29, 1.6 + .08 * j), .015, "dblau") for j in range(3)], kugel(-.85 + .7 * i, .28, 1.0, .04, "gelb")) for i in range(4)]; box(0, -.45, .42, 2.4, .45, .08, "holz", .03); [stab((x, y, 0), (x, y, .4), .04, "dgrau") for x in (-1, 1) for y in (-.6, -.3)]; tuch_(-.5, -.45, .5); schuh2(.6, -.45, .46)
def tuch_(x, y, z): box(x, y, z, .55, .4, .1, "weiss", .04)
def schuh2(x, y, z): [(kugel(x + k * .13, y - .05, z + .07, .11, R, (.8, 1.7, .7))) for k in (-1, 1)]
@w("跳绳", 14, 10)
def _(): mensch(0, 0, .3, hemd=R, li=(-.6, -.15, .95), re=(.6, -.15, .95), mund="froh", bein=((0, .18), (0, .18)), **{**FRAU, "stil": "zopf"}); rohr([(-.62, -.18, 1.25), (-1.0, -.3, .6), (-.6, -.4, .05), (0, -.42, -.05), (.6, -.4, .05), (1.0, -.3, .6), (.62, -.18, 1.25)], .035, "gelb", weich=True); [stab((k * .56, -.15, 1.25), (k * .72, -.18, 1.25), .05, "blau") for k in (-1, 1)]
@w("哨子", 16, 14)
def _(): from_pf(0, 0, 0, 1.2)
def from_pf(x, y, z, s): 
    from w_p1ball import pfeife
    pfeife(x, y, z, s, R); rohr([(-.65 * s, 0, .1 * s), (-1.0 * s, 0, .5 * s), (-.5 * s, .3, 1.1 * s), (.4 * s, .4, 1.0 * s), (1.2 * s, .2, .9 * s)], .035, "schwarz", weich=True)
def tribuene(): [(box(0, .55 * i, .2 + .2 * i, 3.0, .55, .4 + .4 * i, "hgrau", .02), [box(-1.25 + .42 * j, .55 * i, .5 + .4 * i, .3, .3, .2, R, .05) for j in range(7)]) for i in range(3)]
@w("看台", 22, 18)
def _(): tribuene()
def gestell(h, b=1.6): [stab((k * b / 2, 0, 0), (k * b / 2, 0, h), .06, "dgrau") for k in (-1, 1)]; [stab((k * b / 2, 0, h * .6), (k * b / 2, y, 0), .03, "dgrau") for k in (-1, 1) for y in (-.6, .6)]; stab((-b / 2, 0, h), (b / 2, 0, h), .05, R)
@w("单杠", 18, 10)
def _(): gestell(2.4, 1.8); mensch(0, .02, .55, hemd="blau", hose="weiss", li=(-.32, -.02, 1.85), re=(.32, -.02, 1.85), s=1, **MANN)
@w("平衡木", 18, 12)
def _(): box(0, 0, .8, 3.0, .22, .2, R, .04); [(stab((k * 1.1, 0, .72), (k * 1.1, 0, .05), .07, "dgrau"), box(k * 1.1, 0, .04, .35, 1.0, .08, "dgrau", .02)) for k in (-1, 1)]; figur(0, 0, .9, .85, K=(.0, 1.66), S=(0, 1.12), H=(0, .64), A=(((.3, 1.15), (.65, 1.25)), ((-.3, 1.15), (-.65, 1.25))), B=(((.02, .36), (.02, .08)), ((-.4, .6), (-.8, .5))), hemd="blau", hose="blau", schuh="haut", stil="dutt", blick=55)
def podest(farben=("gold", "grau", "grau"), y=0): [(box(x, y, h / 2, .85, .8, h, f, .03), text(t, .4, "weiss", x, y - .42, h / 2, d=.02)) for x, h, f, t in ((0, 1.0, farben[0], "1"), (-.86, .7, farben[1], "2"), (.86, .5, farben[2], "3"))]
@w("比赛", 14, 10, 1)
def _(): 
    [(platte([(-.45, 0), (.45, 0), (.45, .95), (0, 1.15), (-.45, .95)], .06, f, k * .75, 0, -.2, rz=0, r=.03), text(t, .55, "weiss", k * .75, -.05, .25, d=.02)) for k, f, t in ((-1, R, "A"), (1, "blau", "B"))]; text("VS", .5, "gelb", 0, -.1, .25, d=.05); fussball(0, -.2, -.6, .32)
@w("赢", 14, 10, 1)
def _(): mensch(0, 0, 0, hemd=R, li=(-.5, -.1, 1.95), re=(.35, -.1, 1.95), mund="froh", augen="froh", **MANN); pokal(.35, -.12, 2.25, .5)
@w("输", 14, 10, 1)
def _(): mensch(-.35, 0, 0, 20, hemd="grau", neig=18, mund="traurig", brauen="sorge", augen="zu", **MANN); pokal_liegt(.75, -.1, .35)
def pokal_liegt(x, y, z):
    with T(x, y, z, ry=100, s=.6): 
        with blass(): pokal(0, 0, -.4, 1)
@w("参加", 14, 12, 1)
def _(): [mensch(x, .5, 0, hemd="grau", s=.85, haut_="hgrau", hose="grau", haar="dgrau", stil="kurz") for x in (-.2, .55, 1.3)]; mensch(-.95, -.2, 0, 25, hemd=R, bein=((-.05, -.25), (.05, .28)), re=(.35, -.3, 1.95), mund="froh", s=.95, **MANN); pfeil((-.6, -.55, .35), (.3, -.35, .35), R, .07, .21)
@w("教练", 14, 10)
def _(): 
    from w_p1ball import pfeife
    from w_b3berufe import muetze
    mensch(0, 0, 0, hemd=R, hose="schwarz", li=(-.32, -.42, 1.02), re=(.42, -.3, 1.35), **MANN); muetze(0, 0, 1.76, "schwarz"); rohr([(-.2, -.2, 1.22), (0, -.33, .95), (.2, -.2, 1.22)], .02, "gelb", weich=True); pfeife(0, -.36, .9, .16, "gelb"); brett_(-.32, -.48, 1.1, .36, 3, False)
@w("观众", 14, 12)
def _(): [mensch(-1.1 + .55 * i + .27 * (j % 2), -.6 + .5 * j, .3 * j - .3, hemd=(R, "blau", "gelb", "gruen", "orange", "lila")[(i * 2 + j * 3) % 6], s=.72, li=(-.35, -.1, 1.75) if (i + j) % 2 else (-.42, -.15, .68), re=(.35, -.1, 1.75), mund="froh", augen="froh" if i % 2 else "auf", **(FRAU if (i + j) % 3 == 0 else MANN)) for j in range(3) for i in range(5 - (j % 2))]
@w("冠军", 14, 10)
def _(): podest(); mensch(0, 0, 1.0, hemd=R, s=.85, li=(-.45, -.1, 1.9), re=(.45, -.1, 1.9), mund="froh", augen="froh", **MANN); medaille(0, -.28, 1.68, .2)
@w("金牌", 14, 10)
def _(): medaille()
@w("奥运会", 14, 10)
def _(): box(0, .12, 0, 3.0, .08, 1.5, "weiss", .08); ringe(0, 0, 0, .95)
@w("运动员", 14, 10)
def _(): mensch(0, 0, 0, hemd=R, hose="weiss", li=(-.42, -.2, .75), re=(.42, -.2, .75), **MANN); text("7", .34, "weiss", 0, -.31, .92, d=.02); ring(0, 0, 1.78, .375, .05, "weiss"); fussball(.72, -.15, .24, .24)
@w("平局", 14, 10, 1)
def _(): box(0, 0, 0, 2.5, .2, 1.4, "schwarz", .08); [(box(k * .62, -.09, .02, .85, .06, .95, f, .05), text("2", .75, "weiss", k * .62, -.14, .02, d=.02)) for k, f in ((-1, R), (1, "blau"))]; [box(0, -.12, z, .26, .06, .08, "gelb", .02) for z in (-.08, .12)]
@w("决赛", 14, 10, 1)
def _(): 
    pokal(0, 0, .35, .8); l = lambda p, q: stab(p, q, .035, "grau"); [(l((k * .62, 0, .1), (k * .95, 0, .1)), l((k * .95, 0, .55), (k * .95, 0, -.35)), l((k * .95, 0, .55), (k * 1.2, 0, .55)), l((k * .95, 0, -.35), (k * 1.2, 0, -.35)), box(k * 1.42, 0, .55, .5, .14, .3, R if k < 0 else "blau", .05), box(k * 1.42, 0, -.35, .5, .14, .3, "grau", .05)) for k in (-1, 1)]
def stoppuhr(x, y, z, r, f=R): uhr(x, y, z, r, 12, 2, f); stab((x, y, z + r), (x, y, z + r * 1.25), r * .1, f); zyl(x, y, z + r * 1.3, r * .16, r * .14, f); stab((x + r * .72, y, z + r * .72), (x + r * .88, y, z + r * .88), r * .08, f)
@w("纪录", 14, 10, 1)
def _(): stoppuhr(-.15, .1, 0, .95); pokal(.85, -.4, -.65, .5)
