from koerper import *
from w_b3berufe import muetze
from w_g4krank import unterarm, pflaster
from w_g5arzt import pille
from verkehr import SCH
from mehr import *
GRAU = dict(haut_="hgrau", hemd="grau", hose="dgrau", haar="dgrau", schuh="dgrau")
def koffer_e(x=0, y=0, z=0, s=1, f=R): 
    with T(x, y, z, s=s): box(0, 0, 0, 2.0, .7, 1.4, f, .14); rohr([(-.35, 0, .68), (-.32, 0, .95), (.32, 0, .95), (.35, 0, .68)], .08, "dgrau"); zyl(0, -.34, 0, .48, .06, "weiss", "y"); plus(0, -.38, 0, .62, f); [box(k * .7, -.35, .45, .22, .06, .16, "metall", .02) for k in (-1, 1)]
def liegt_(x=0, y=0, z=0, s=1, **k):
    """Figur liegt auf dem Rücken, Kopf links."""
    with T(x, y, z, s=s, ry=-90): 
        with T(rz=-70): mensch(0, 0, -.9, **{**dict(li=(-.45, 0, .7), re=(.45, 0, .7)), **MANN, **k})
def polizist(x=0, y=0, z=0, s=1, rz=0, stern_f=True, **k):
    with T(x, y, z, s=s, rz=rz): mensch(0, 0, 0, **{**dict(hemd="blau", hose="dblau"), **MANN, **k}); muetze(0, 0, 1.78, "dblau"); stern(0, -.41, 1.93, .08); stern(.12, -.32, 1.0, .1); box(0, 0, .56, .55, .5, .08, "schwarz", .03)
def dieb(x=0, y=0, z=0, s=1, rz=0, sack=True, **k):
    with T(x, y, z, s=s, rz=rz): mensch(0, 0, 0, **{**dict(hemd="weiss", hose="schwarz", re=(.45, .1, 1.25)), **MANN, "haar": "schwarz", **k}); [ring(0, 0, h, r, .04, "schwarz", "z") for h, r in ((.72, .3), (.88, .3), (1.04, .275))]; maskeband(0, 0, 1.63); sack and sack_(.55, .3, 1.2)
def maskeband(x, y, z): 
    with T(x, y, z, s=.37): haut(lambda u, v: auf((u - .5) * 1.75, .3 - .36 * v, 1.045), "schwarz", 24, 6, .03); [(kugel(*auf(k * .36, .12, 1.09), .14, "weiss", (1, .4, 1)), kugel(*auf(k * .36, .12, 1.15), .07, "schwarz", (1, .5, 1))) for k in (-1, 1)]
def sack_(x, y, z, s=1): kugel(x, y, z - .15 * s, .36 * s, "#a07848", (1, .9, 1.05)); zyl(x, y, z + .25 * s, .11 * s, .16 * s, "#a07848"); text("$", .3 * s, "schwarz", x, y - .34 * s, z - .15 * s, d=.01)
@w("急救", 14, 10)
def _(): koffer_e()
@w("救命", 14, 8, 1)
def _(): kopf(-.35, 0, 0, .9, mund="schrei", augen="weit", brauen="sorge"); sprech(1.0, -.1, .95, 1.5, .75, R); text("Hilfe!", .42, "weiss", 1.0, -.2, .95, d=.03)
@w("绷带", 18, 12)
def _(): zyl(-.35, 0, .1, .75, .7, "weiss", "y"); [ring(-.35, -.35, .1, r, .02, "hgrau", "y") for r in (.6, .45, .3, .15)]; haut(lambda u, v: (-.35 + 1.9 * u, -.33 + .66 * v, -.67 + .04 * math.sin(6 * u)), "weiss", 24, 6, .06); plus(-.35, -.4, .1, .5, R)
@w("急救箱", 14, 14)
def _(): box(0, 0, -.35, 2.2, .9, .9, R, .12); box(0, .5, .55, 2.2, .16, .95, R, .1, rx=-12); plus(0, -.45, -.35, .55, "weiss"); zyl(-.6, -.05, .2, .24, .5, "weiss"); pflaster(.05, -.1, .3, .3, 20); medf(.65, -.05, .15)
def medf(x, y, z): zyl(x, y, z + .1, .2, .45, "orange"); zyl(x, y, z + .4, .21, .16, "weiss")
@w("人工呼吸", 8, 10)
def _():
    box(.3, 0, -1.02, 3.6, 1.4, .08, "hgrau", .03)
    with T(-.2, 0, -.5, rx=-90, rz=90): kopf(0, 0, 0, .46, augen="zu", mund="", haut_="#b9c6e6", haar="dbraun")
    stab((.45, 0, -.62), (1.25, 0, -.66), .34, "blau", .3); stab((1.2, -.16, -.75), (2.1, -.16, -.8), .16, "dgrau"); stab((1.2, .16, -.75), (2.1, .16, -.8), .16, "dgrau"); stab((.5, -.34, -.72), (1.2, -.42, -.85), .1, "blau")
    with T(-.2, 0, .43, rx=90, rz=90): kopf(0, 0, 0, .46, augen="zu", mund="kuss", haar="dbraun")
    stab((-.78, 0, .42), (-1.45, 0, -.1), .32, R, .3); stab((-1.4, -.15, -.25), (-.95, -.2, -.82), .17, "dblau"); stab((-.95, -.2, -.85), (-1.75, -.2, -.85), .14, "dblau"); stab((-.85, -.28, .3), (-.75, -.5, -.3), .1, R); stab((-.75, -.5, -.3), (-.42, -.42, -.55), .09, R); kugel(-.38, -.42, -.52, .13, "haut")
def beatmen(): 
    box(0, 0, -.98, 3.0, 1.2, .08, "hgrau", .03); kopf(-.75, 0, -.5, .45, rx=0, ry=-80, rz=0, augen="zu", mund="o", haut_="#b8c8e8"); kugel(.15, 0, -.62, .42, "blau", (1.35, 1, .7)); kopf(-.55, -.0, .48, .45, ry=95, augen="zu", mund="kuss", haar="dbraun") ; rohr([(-.15, 0, .5), (.5, .1, .55), (.75, .15, -.1), (.8, .15, -.75)], .27, R, weich=True)
@w("昏倒", 14, 14)
def _(): box(0, 0, -.45, 3.0, 1.3, .08, "hgrau", .03); liegt_(.0, 0, -.1, 1.0, hemd=R, augen="kreuz", mund="o"); [stern(-.95 + .42 * math.cos(a), -.05, .55 + .13 * math.sin(a), .13) for a in (0, 2.1, 4.2)]
@w("中毒", 14, 10, 1)
def _(): giftflasche(.75, -.1, -.2); kopf(-.65, 0, 0, .8, haut_="#a8cf5a", augen="kreuz", mund="welle")
def giftflasche(x, y, z): zyl(x, y, z - .15, .42, .95, "#4fae4a"); zyl(x, y, z + .5, .16, .35, "#4fae4a"); zyl(x, y, z + .75, .19, .18, "holz"); box(x, y - .2, z - .15, .66, .46, .62, "weiss", .04); schaedel(x, y - .48, z - .12, .22)
@w("消毒", 14, 10)
def _(): box(-.45, 0, -.35, .85, .5, 1.2, "#cfe8f7", .14); box(-.45, -.22, -.4, .62, .08, .7, "weiss", .03); plus(-.45, -.3, -.4, .42, R); zyl(-.45, 0, .36, .16, .25, "blau"); box(-.55, 0, .6, .62, .26, .26, "blau", .06); stab((-.75, 0, .45), (-.8, 0, .15), .05, "blau"); [kugel(-1.05 - .22 * i, -.05, .6 + q * i, .045 + .012 * i, "hblau") for i in range(1, 4) for q in (-.13, 0, .13)]; hand(.75, 0, -.35, s=.95, ry=8); funkel(.95, -.4, .55, .2)
@w("触电", 12, 8)
def _():
    box(1.0, .12, 1.4, .8, .14, .8, "#e6e8ef", .06); zyl(1.0, .04, 1.4, .29, .04, "grau", "y"); [zyl(1.0 + k * .13, .0, 1.4, .05, .04, "schwarz", "y") for k in (-1, 1)]; mensch(-.2, 0, 0, hemd="grau", hose="dgrau", mund="zaehne", augen="weit", li=(-.7, -.1, 1.6), re=(.92, -.14, 1.35), **{**MANN, "stil": "igel"}); blitz(.85, -.4, 2.1, .55, R)
@w("心脏病", 14, 8, 1)
def _(): herz_o(-.15, 0, 0, 1.15); blitz(1.05, -.2, .35, .75, "leucht:gelb")
@w("警察", 12, 8)
def _():
    polizei(li=(-.42, -.02, .65), re=(.5, -.35, 1.6), mund="lach")
@w("报警", 12, 10)
def _():
    handy(-.55, 0, .1, 1.05, bild="#1d2740", fn=lambda: (text("110", .48, "weiss", 0, -.13, .35, d=.02), zyl(0, -.12, -.5, .22, .08, "gruen", "y"))); polizei(.75, .1, -1.05, 1.0, rz=-25, mund="lach")
@w("小偷", 14, 10)
def _(): dieb()
@w("偷", 14, 10)
def _(): mensch(-.75, .1, 0, rz=-70, **{**FRAU, **GRAU}); tasche_(-.35, -.35, .7); dieb(.75, .0, 0, rz=0, sack=False, li=(-.85, -.3, .95), re=(.42, -.15, .68), augen="seite")
def tasche_(x, y, z, s=1): box(x, y, z - .1, .42 * s, .2, .34 * s, R, .06); rohr([(x - .13, y, z + .07), (x - .1, y, z + .28), (x + .1, y, z + .28), (x + .13, y, z + .07)], .025, R, weich=True)
@w("抢劫", 14, 10, 1)
def _():
    from runde3 import pistole, zu
    dieb(-1.0, 0, 0, rz=62, sack=False, re=(.35, -.1, .72), li=zu(-1.0, 0, 62, (-.42, -.3, 1.2)))
    with T(-.36, -.31, 1.32, rz=180): pistole(0, 0, 0, .52)
    mensch(1.0, .05, 0, rz=-42, hemd="gelb", augen="weit", mund="o", brauen="sorge", re=zu(1.0, .05, -42, (.66, -.4, 1.0)), li=zu(1.0, .05, -42, (.72, -.42, .92)), **FRAU); tasche_(.66, -.5, .72, 1.15)
@w("证人", 14, 10, 1)
def _():
    from runde3 import strichpfeil
    mensch(-.95, 0, 0, rz=48, hemd=R, li=(-.5, -.3, 1.15), re=(.5, -.3, 1.15), augen="weit", mund="o", brauen="hoch", **MANN); k = __import__("runde3").fluchtdieb(1.2, .1, 1.0, mund="o", brauen="sorge"); strichpfeil((-.42, -.05, 1.62), (k.x - .54, .05, k.z), R, .05, .17, 4)
@w("手铐", 14, 10)
def _(): [ring(k * .62, 0, 0, .45, .09, "metall", "y") for k in (-1, 1)]; [box(k * .62, 0, -.48, .34, .22, .24, "metall", .05) for k in (-1, 1)]; [ring(-.16 + .16 * i, 0, .02, .1, .03, "metall", "y" if i % 2 else "z") for i in range(3)]; [zyl(k * .62, -.12, -.46, .04, .03, "schwarz", "y") for k in (-1, 1)]
@w("证件", 14, 10)
def _(): 
    with T(ry=-8): box(0, 0, 0, 2.2, .08, 1.4, "weiss", .08); box(0, -.03, .52, 2.2, .07, .34, R, .06); text("AUSWEIS", .2, "weiss", 0, -.08, .52, d=.01); box(-.65, -.04, -.13, .65, .05, .78, "hblau", .03); kopf(-.65, -.18, -.12, .24, **MANN); [stab((-.12, -.05, .12 - .2 * i), (.88 - .2 * (i % 2), -.05, .12 - .2 * i), .03, "grau") for i in range(4)]
@w("罚款", 14, 10)
def _(): box(-.3, .05, 0, 1.4, .06, 2.0, "weiss", .03); text("STRAFE", .24, R, -.3, 0, .7, d=.02); [stab((-.75, 0, .35 - .22 * i), (.15 - .2 * (i % 2), 0, .35 - .22 * i), .025, "grau") for i in range(3)]; text("50 €", .36, R, -.3, 0, -.6, d=.02); [muenze(.75 + a, -.3, b, .3) for a, b in ((0, -.65), (.3, -.25))]
@w("犯罪", 14, 10, 1)
def _():
    from runde3 import zu
    box(.95, .35, 1.1, 1.25, .16, 2.2, "hgrau", .03); box(.95, .26, 1.05, 1.0, .1, 1.95, "braun", .03); kugel(1.3, .17, 1.0, .06, "gold"); [box(.95, .2, z, .7, .04, .6, "#7a4a2c", .02) for z in (.62, 1.45)]
    g = lambda p: zu(-.55, -.25, 56, p)
    dieb(-.55, -.25, 0, rz=56, sack=False, mund="traurig", brauen="wut", li=g((.05, -.35, .95)), re=g((.28, -.05, 1.12))); __import__("runde3").wutaugen(-.55, -.25, 0, rz=56); stab((-.25, -.42, .78), (.42, .14, 1.27), .045, R); stab((.42, .14, 1.27), (.52, .24, 1.27), .045, R, .03)
    [stab((.36 + .12 * a, .12, 1.3 + .12 * b), (.36 + .28 * a, .1, 1.3 + .28 * b), .025, "leucht:gelb") for a, b in ((-.5, .87), (.3, .95), (-1, .2))]
def gitter(): 
    with T(0, .3, -1.0): dieb(0, 0, 0, 1.0, sack=False, li=(-.35, -.4, 1.2), re=(.35, -.4, 1.2), mund="traurig")
    [stab((-.9 + .45 * i, -.25, -1.0), (-.9 + .45 * i, -.25, 1.15), .05, "dgrau") for i in range(5)]; [box(0, -.25, z, 2.1, .16, .12, "dgrau", .03) for z in (-1.0, 1.15)]
def feuerhelm(x, y, z, f=R): rot(rund([(0, .42), (.25, .36), (.4, .15), (.41, .02), (.58, -.04), (.56, -.09), (0, -.04)]), f, x, y, z); platte(weichform([(-.13, .0), (.13, .0), (.15, .25), (0, .32), (-.15, .25)]), .05, "gold", x, y - .43, z + .02, r=.01); box(x, y, z + .4, .07, .55, .08, f, .03)
def feuermann(x=0, y=0, z=0, s=1, rz=0, **k):
    with T(x, y, z, s=s, rz=rz): mensch(0, 0, 0, **{**dict(hemd="dblau", hose="dblau", schuh="schwarz"), **MANN, **k}); feuerhelm(0, 0, 1.72); [ring(0, 0, h, r, .03, "gelb") for h, r in ((.62, .295), (.95, .3))]
@w("消防员", 14, 10)
def _(): feuermann(-.1, re=(.5, -.4, 1.05), li=(-.05, -.5, .9)); stab((.0, -.55, .95), (.95, -.6, 1.15), .07, "metall", .05); rohr([(.0, -.55, .95), (-.5, -.6, .6), (-.7, -.5, .06), (-1.1, -.3, .06)], .06, R, weich=True)
def flammen(l, s=1): [feuer(x, y, z, s * k) for x, y, z, k in l]
@w("着火", 16, 12)
def _(): haus(0, 0, -.8, 1, dach="grau", wand="hgrau", schorn="grau"); flammen([(-.45, -.1, .35, .9), (.1, -.1, .55, 1.15), (.6, -.1, .3, .75)])
@w("灭火器", 16, 8)
def _(): loescher()
def loescher(x=0, y=0, z=0, s=1): 
    with T(x, y, z, s=s): rot(rund([(0, .72), (.2, .7), (.42, .48), (.45, .3), (.45, -.95), (.4, -1.02), (0, -1.02)]), R); zyl(0, 0, .82, .13, .22, "schwarz"); box(.12, 0, 1.0, .55, .14, .08, "schwarz", .03, ry=-10); box(.14, 0, .88, .5, .12, .06, "schwarz", .02, ry=6); rohr([(-.1, 0, .85), (-.5, 0, .8), (-.65, -.05, .2), (-.62, -.1, -.45)], .055, "schwarz", weich=True); stab((-.62, -.1, -.4), (-.62, -.1, -.75), .07, "schwarz", .12); box(0, -.3, -.2, .55, .34, .65, "weiss", .05); feuer(0, -.5, -.42, .35)
@w("火灾", 18, 12)
def _(): box(0, 0, .3, 1.5, 1.0, 2.2, "hgrau", .03); [box(-.42 + .42 * i, -.51, -.35 + .5 * j, .24, .04, .3, "leucht:#ff8a2a" if (i + j) % 2 else "schwarz", .01) for i in range(3) for j in range(4)]; flammen([(-.4, -.2, 1.35, 1.0), (.1, -.2, 1.4, 1.35), (.55, -.2, 1.35, .85), (.42, -.65, .75, .5)])
@w("烟", 14, 10)
def _(): [kugel(x, y, z, r, f) for x, y, z, r, f in ((0, 0, -.6, .22, "hgrau"), (.12, 0, -.3, .3, "hgrau"), (-.08, 0, .05, .38, "grau"), (.2, .05, .45, .45, "grau"), (-.25, 0, .55, .4, "hgrau"), (.05, 0, .95, .5, "grau"), (.55, 0, .95, .33, "hgrau"))]; stab((-.35, -.1, -1.2), (.15, -.1, -.85), .1, "weiss"); stab((-.55, -.1, -1.34), (-.33, -.1, -1.19), .105, "orange"); kugel(.17, -.1, -.84, .1, R)
@w("警报", 14, 12)
def _(): zyl(0, 0, -.75, .75, .3, "dgrau"); rot(rund([(0, .7), (.35, .62), (.52, .35), (.55, -.6), (0, -.6)]), "leucht:#ff3b44"); [stab((r * math.cos(a), 0, .1 + r * math.sin(a)), ((r + .38) * math.cos(a), 0, .1 + (r + .38) * math.sin(a)), .06, "gelb") for r in (.95,) for a in [math.radians(q) for q in (10, 50, 90, 130, 170)]]
@w("紧急出口", 14, 8)
def _(): box(0, 0, 0, 2.6, .12, 1.4, "gruen", .06); box(.72, -.07, -.05, .75, .04, 1.1, "weiss", .01); laeufer(-.1, -.1, -.02, "weiss"); pfeil((-1.1, -.1, .0), (-.62, -.1, .0), "weiss", .05, .17)
def laeufer(x, y, z, f): kugel(x + .12, y, z + .42, .12, f, (1, .4, 1)); stab((x + .05, y, z + .2), (x - .08, y, z - .12), .1, f); [stab(p, q, .05, f) for p, q in (((x + .05, y, z + .22), (x + .3, y, z + .08)), ((x + .3, y, z + .08), (x + .42, y, z + .22)), ((x + .05, y, z + .22), (x - .2, y, z + .15)), ((x - .2, y, z + .15), (x - .28, y, z - .05)), ((x - .08, y, z - .12), (x + .18, y, z - .25)), ((x + .18, y, z - .25), (x + .15, y, z - .5)), ((x - .08, y, z - .12), (x - .2, y, z - .38)), ((x - .2, y, z - .38), (x - .45, y, z - .4)))]
@w("消防栓", 16, 10)
def _(): rot(rund([(0, 1.1), (.12, 1.08), (.14, .98), (.38, .8), (.42, .6), (.36, .55), (.36, -.85), (.5, -.88), (.5, -1.05), (0, -1.05)]), R); [zyl(k * .42, 0, .2, .2, .3, R, "x") for k in (-1, 1)]; [zyl(k * .6, 0, .2, .23, .1, "gelb", "x") for k in (-1, 1)]; zyl(0, -.4, .1, .24, .3, R, "y"); zyl(0, -.58, .1, .27, .1, "gelb", "y"); box(0, -.65, .1, .12, .08, .12, "gelb", .02)
