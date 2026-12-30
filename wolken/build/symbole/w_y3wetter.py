from koerper import *
from w_y1weltraum import sonne3, wolke_w, vulkan
from w_n2gefahr import flocke, fl
from w_p4winter import muetze2, tanne, schneeberg
from mehr import *
def regen(xs, z0=-.55, l=.32, f="blau", s=1): [stab((x, -.05, z), (x - .1, -.05, z - l), .045 * s, f) for x, z in xs]
REG = [(-.55, -.5), (-.1, -.5), (.35, -.5), (-.35, -.95), (.1, -.95), (.55, -.95)]
@w("天气", 10, 6)
def _():
    sonne3(-.85, 0, .75, .62); wolke_w(.85, 0, .75, .8, "#d5dae6")
    wolke_w(-.85, 0, -.6, .8, "#a9b2c6"); regen([(-1.15 + .32 * i, -.95) for i in range(3)], l=.3, f="blau")
    wolke_w(.85, 0, -.6, .8, "#7d859b"); blitz(.85, -.2, -1.15, .45)
@w("云", 14, 8)
def _(): wolke_w(0, 0, 0, 1.3)
@w("下雨", 14, 8)
def _(): wolke_w(0, 0, .25, 1.2, "hgrau"); regen(REG)
@w("下雪", 14, 8)
def _(): wolke_w(0, 0, .35, 1.2); [flocke(x, -.05, z, .2) for x, z in ((-.55, -.4), (.0, -.6), (.55, -.35), (-.3, -1.0), (.35, -1.05))]
def wind(x=0, z=0, s=1, f="hblau"): [rohr([(x - 1.2 * s, 0, z + a * s), (x + b * s, 0, z + a * s), (x + (b + .28) * s, 0, z + (a + .16) * s), (x + (b + .12) * s, 0, z + (a + .36) * s), (x + (b - .12) * s, 0, z + (a + .24) * s)], .07 * s, f, weich=True) for a, b in ((.25, .35), (-.15, .75), (-.55, .1))]
@w("刮风", 14, 8)
def _(): from runde3 import windlinien; windlinien(-.45, 0, .05, .85, "hblau", .075); baum_wind(.95, 0, -.95)
def baum_wind(x, y, z): rohr([(x, y, z), (x + .05, y, z + .6), (x + .3, y, z + 1.1)], .09, "braun", weich=True); [kugel(x + a, y + b, z + c, r, "gruen") for a, b, c, r in ((.35, 0, 1.3, .38), (.65, 0, 1.45, .3), (.55, -.1, 1.15, .3))]
@w("晴", 14, 8, 1)
def _(): box(0, .4, 0, 2.6, .1, 2.0, "#6bbcf5", .06); sonne3(0, .1, 0, .8)
@w("阴", 14, 8, 1)
def _(): box(0, .4, 0, 2.6, .1, 2.0, "#9aa7b5", .06); wolke_w(-.35, .15, .3, .8, "hgrau"); wolke_w(.4, -.05, -.25, .95, "grau")
def schirm(x=0, y=0, z=0, s=1, f=R): 
    with T(x, y, z, s=s, ry=12):
        for i in range(8):
            a0 = 2 * math.pi * i / 8; haut(lambda u, v: (lambda r, a: (r * math.cos(a), r * math.sin(a), .85 * math.cos(u * 1.4) - .06 * u ** 3 * abs(math.sin(4 * (a - a0)))))(1.1 * math.sin(u * 1.4) / .985, a0 + v * math.pi / 4), f if i % 2 else "#ff6a6e", 14, 8, .03)
        stab((0, 0, 1.0), (0, 0, -.85), .045, "dgrau"); rohr([(0, 0, -.8), (0, 0, -1.02), (.14, 0, -1.12), (.26, 0, -.98)], .07, "holz", weich=True)
@w("雨伞", 14, 6)
def _(): schirm()
def thermometer(x=0, y=0, z=0, s=1, h=.6, f=R, rx=0):
    with T(x, y, z, s=s): stab((0, .05, -.75), (0, .05, 1.05), .27, "weiss"); kugel(0, .0, -.85, .4, "weiss"); kugel(0, -.18, -.85, .3, f); stab((0, -.22, -.8), (0, -.22, -.8 + 1.75 * h), .1, f); [stab((.14, -.25, -.3 + .2 * i), (.24, -.22, -.3 + .2 * i), .018, "dgrau") for i in range(7)]
@w("温度", 14, 8)
def _(): thermometer(h=.65)
@w("度", 14, 8, 1)
def _(): thermometer(-.6, h=.55); text("20°", .85, R, .65, 0, .1, d=.06)
@w("雾", 14, 10)
def _(): [tanne(x, .5, -.9, s) for x, s in ((-.8, 1.2), (0, 1.45), (.85, 1.15))]; [stab((-1.4 + a, -.15 - .1 * i, -.75 + .36 * i), (1.2 + a, -.15 - .1 * i, -.75 + .36 * i), .115, "weiss") for i, a in enumerate((0, .2, -.1, .15))]
@w("闪电", 14, 8)
def _(): wolke_w(0, .1, .5, 1.1, "dgrau"); blitz(.0, -.1, -.45, 1.1)
@w("打雷", 14, 8, 1)
def _(): wolke_w(-.35, .1, .35, 1.0, "dgrau"); blitz(-.35, -.1, -.45, .8); [ring(.55, 0, .1, r, .06, R, "y", von=-40, bis=40) for r in (.35, .6, .85)]
@w("彩虹", 14, 8)
def _(): [ring(0, 0, -.6, 1.3 - .13 * i, .068, f, "y", von=0, bis=180) for i, f in enumerate((R, "orange", "gelb", "gruen", "blau", "lila"))]; [wolke_w(k * 1.0, -.1, -.65, .5) for k in (-1, 1)]
@w("冰雹", 14, 8)
def _(): wolke_w(0, 0, .35, 1.2, "grau"); [kugel(x, -.05, z, r, "#dff1ff") for x, z, r in ((-.6, -.3, .12), (-.2, -.5, .15), (.25, -.3, .11), (.6, -.55, .14), (-.45, -.85, .15), (.05, -1.0, .12), (.45, -.98, .13))]
@w("冷", 14, 8, 1)
def _(): kopf(-.25, 0, 0, .9, haut_="#9cc9f0", mund="zaehne", brauen="sorge", stil=None); muetze2(-.25, 0, .15, "blau", "weiss", .95); flocke(1.05, -.2, .6, .38)
@w("热", 14, 8, 1)
def _(): kopf(-.2, 0, -.1, .9, haut_="#ff7a55", mund="o", brauen="sorge"); [tropfen(*p, .4) for p in ((-.75, -.75, .25), (.3, -.85, .4))]; sonne3(1.0, .1, .95, .5)
@w("暖和", 14, 8, 1)
def _(): thermometer(-.55, h=.6, f="orange"); sonne3(.6, 0, .15, .72)
@w("凉快", 14, 8, 1)
def _(): thermometer(-.75, h=.35, f="blau"); wind(.65, .0, .62)
@w("干燥", 14, 16, 1)
def _(): riss(); verd_()
def riss(): [platte([(x + a * .3, y + b * .3) for a, b in ((-1, -.6), (0, -1), (1, -.55), (.95, .6), (.05, 1), (-1, .55))], .14, "#d9a566", 0, 0, -.6, rx=0, r=.03) for x, y in [(-1.0 + .66 * i + .33 * (j % 2), -.55 + .5 * j) for i in range(4) for j in range(3)]]
def verd_(): rohr([(.1, 0, -.55), (.12, 0, 0), (.3, 0, .35), (.55, 0, .3), (.65, 0, .05)], .045, "#8a6a3a", weich=True); [kugel(x, 0, z, .13, "#a5813f", (1.5, .4, .7), ry=r) for x, z, r in ((-.02, -.1, 40), (.3, .1, -40))]; kugel(.67, 0, -.02, .15, "#a5813f", (1, .7, 1.1))
@w("湿润", 14, 8, 1)
def _():
    from modell import guss
    S = "#ffd23a"; q = random.Random(3)  # nasser Schwamm: tropft, steht in einer Pfütze
    box(0, 0, .25, 1.9, .95, .72, S, .16); [kugel(q.uniform(-.78, .78), -.472, q.uniform(.02, .48), q.uniform(.035, .075), "#d99a16", (1.2, .3, 1)) for _ in range(20)]; [kugel(q.uniform(-.75, .75), q.uniform(-.35, .35), .61, q.uniform(.04, .075), "#d99a16", (1.2, 1, .25)) for _ in range(12)]
    [guss(lambda: (kugel(x, -.44, z, r, "wasser", (1, .55, 1)), stab((x, -.47, z), (x, -.47, z - l), r * .75, "wasser", r * .95)), "wasser", .02, 5) for x, z, r, l in ((-.6, .0, .1, .22), (.1, .05, .12, .34), (.66, .02, .09, .18))]
    [tropfen(x, -.4, z, .42) for x, z in ((-.58, -.72), (.1, -.86), (.62, -.68))]; platte(weichform([(-1.1, .0), (-.75, -.45), (.1, -.55), (.85, -.4), (1.15, .05), (.6, .4), (-.4, .45)]), .06, "wasser", 0, -.1, -1.05, rx=0, r=.025)
def blatt_gross(f="gruen", ader="dgruen", x=0, z=0, s=1): platte([(x + s * a, z + s * b) for a, b in weichform([(0, 1.1), (.45, .6), (.58, 0), (.35, -.55), (0, -.9), (-.35, -.55), (-.58, 0), (-.45, .6)], 6)], .14 * s, f, r=.05); stab((x, -.09 * s, z + .95 * s), (x, -.09 * s, z - 1.0 * s), .03 * s, ader); [stab((x, -.09 * s, z + (b - .25) * s), (x + k * .38 * s * (1 - abs(b) * .5), -.09 * s, z + b * s), .018 * s, ader) for k in (-1, 1) for b in (-.4, -.05, .3, .62)]
@w("闷热", 14, 8, 1)
def _(): kopf(-.45, 0, -.1, .8, haut_="#ff8a5c", mund="welle", augen="strich"); [tropfen(*p, .35) for p in ((-.95, -.65, .2), (.0, -.75, .35))]; wolke_w(.75, .2, .75, .6, "grau"); sonne3(1.05, .6, 1.1, .4); blutstropfen(.95, -.2, -.2, .22, "wasser"); blutstropfen(1.2, -.2, .05, .15, "wasser")
@w("舒服", 14, 10, 1)
def _(): sessel(); mensch(0, .05, .0, sitzt=True, hemd="blau", augen="zu", wangen=True, li=(-.55, -.12, .85), re=(.55, -.12, .85), **MANN)
def sessel(f=R): box(0, .25, .25, 1.2, .9, .42, f, .16); box(0, .62, .78, 1.2, .28, 1.3, f, .16); [box(k * .62, .15, .45, .24, .85, .58, f, .1) for k in (-1, 1)]
def jahrbaum(x, z, s, art):
    f = dict(f="#ff9ec4", s="gruen", h="orange", w=None)[art]
    with T(x, 0, z, s=s):
        stab((0, 0, -.9), (0, 0, .05), .13, "braun", .1); [stab((0, 0, -.1), p, .07, "braun", .035) for p in ((-.42, 0, .42), (.42, 0, .45), (.05, -.05, .65), (-.2, .1, .55))]
        if f: [kugel(a, b, c, r, f) for a, b, c, r in ((-.42, 0, .4, .4), (.42, 0, .42, .4), (0, -.05, .72, .46), (0, .1, .35, .42))]
        if art == "f": [kugel(a, -.42, c, .07, "weiss") for a, c in ((-.5, .5), (-.2, .75), (.15, .5), (.45, .6), (.0, 1.0), (.3, .2))]
        if art == "s": [kugel(a, -.42, c, .1, R) for a, c in ((-.45, .45), (.0, .75), (.4, .4), (.12, .28))]
        if art == "h": [kugel(a, b, c, .09, g, (1.3, .7, .4), ry=q) for a, b, c, g, q in ((-.6, -.2, -.85, "orange", 0), (.45, -.3, -.88, R, 0), (.7, 0, -.86, "gelb", 0), (.55, -.3, -.25, R, 40), (-.6, -.2, -.35, "gelb", -30))]
        if art == "w": [kugel(a, 0, c, .13, "weiss", (1.4, .8, .55)) for a, c in ((-.45, .48), (.45, .52), (.05, .72), (-.2, .62))]
        rot(rund([(0, .1), (.6, .06), (.9, -.05), (0, -.05)]), "weiss" if art == "w" else "gruen", 0, 0, -.93)
@w("季节", 14, 8)
def _(): [jahrbaum(x, z, .62, a) for x, z, a in ((-.62, .72, "f"), (.62, .72, "s"), (-.62, -.72, "h"), (.62, -.72, "w"))]
@w("春天", 14, 8)
def _(): jahrbaum(0, 0, 1, "f")
@w("夏天", 14, 8)
def _(): jahrbaum(-.2, 0, 1, "s"); sonne3(.95, .3, .95, .4)
@w("秋天", 14, 8)
def _(): jahrbaum(0, 0, 1, "h")
@w("冬天", 14, 8)
def _(): jahrbaum(0, 0, 1, "w"); [kugel(x, -.4, z, .05, "weiss") for x, z in ((-.9, .8), (-.7, .1), (.85, .3), (.95, .95), (.6, -.3), (-.95, -.4))]
@w("自然灾害", 14, 10, 1)
def _(): tornado(-.75, 0, -.8, .72); vulkan(True, .85, .2, -.15, .62)
def tornado(x=0, y=0, z=0, s=1): 
    with T(x, y, z, s=s): [ring(.12 * math.sin(i * .8) + .03 * i, 0, .12 * i, .1 + .062 * i, .06 + .004 * i, "grau" if i % 2 else "hgrau", "z", rx=6 * math.sin(i)) for i in range(16)]
@w("台风", 14, 34)
def _(): taifun()
def taifun(): zyl(0, 0, -.12, 1.5, .1, "#3f9df0"); [[kugel((.25 + 1.0 * t) * math.cos(o + 3.6 * t), (.25 + 1.0 * t) * math.sin(o + 3.6 * t), .05, .2 * (1.15 - .75 * t), "weiss", (1, 1, .6)) for t in [i / 20 for i in range(21)]] for o in (0, 2.09, 4.19)]
@w("洪水", 14, 12)
def _(): haus(0, .1, -1.0, .95, dach=R, wand="hgrau"); box(0, 0, -.62, 3.0, 1.9, .7, "#3f9df0", .05); [rohr([(x - .2, y, -.26), (x, y, -.21), (x + .2, y, -.26)], .025, "weiss", weich=True) for x, y in ((-1.0, -.5), (.9, -.6), (1.1, .3), (-.2, -.8))]
@w("干旱", 14, 16, 1)
def _(): riss(); verd_(); sonne3(-.85, .4, .7, .5)
@w("龙卷风", 14, 8)
def _(): tornado(0, 0, -.95, 1.05); rot(rund([(0, .08), (.9, .05), (1.2, -.03), (0, -.03)]), "gruen", 0, 0, -1.0)
@w("暴雨", 14, 8)
def _(): wolke_w(-.4, .1, .45, .9, "dgrau"); wolke_w(.4, 0, .4, 1.0, "dgrau"); regen([(-.95 + .3 * i + .1 * (j % 2), -.05 - .42 * j) for i in range(7) for j in range(3)], s=1.1)
@w("海啸", 14, 12)
def _(): 
    p = [(-1.5, -.9), (.75, -.9), (.55, -.45), (.4, .05), (.5, .45), (.72, .55), (.9, .4), (1.05, .55), (.9, .95), (.45, 1.15), (-.1, .95), (-.7, .4), (-1.5, .05)]; platte(weichform(p, 5), 1.2, "#2f8fe0", -.25, .1, 0, r=.07); [kugel(a - .25, -.3, b, r, "weiss") for a, b, r in ((1.0, .5, .14), (1.02, .72, .16), (.88, .95, .17), (.62, 1.1, .16), (.32, 1.13, .13))]; box(1.15, 0, -.93, 1.2, 1.3, .08, "#f5d690", .03); haus(1.2, 0, -.88, .42, dach=R, wand="hgrau")
@w("森林火灾", 14, 12)
def _(): [tanne(x, .3, -.9, s) for x, s in ((-1.0, 1.1), (-.35, 1.35), (.35, 1.25), (1.0, 1.05))]; [feuer(x, -.25, z, s) for x, z, s in ((-.95, -.9, .85), (-.35, -.9, 1.15), (.3, -.9, 1.3), (.95, -.9, .95), (.0, .2, .6))]
@w("山体滑坡", 14, 12)
def _(): 
    platte([(-1.6, -.9), (1.6, -.9), (1.0, -.7), (-.35, .45), (-.9, 1.1), (-1.6, 1.1)], 1.1, "gruen", 0, .2, 0, r=.05); q = random.Random(4); [kugel(-.65 + 1.75 * t + q.uniform(-.08, .08), -.38 + q.uniform(-.15, .15), .95 - 1.65 * t + q.uniform(-.02, .15), .14 + .15 * t, "#7a4a2e") for t in [i / 32 for i in range(33)]]; haus(1.2, -.35, -.75, .4, dach=R, wand="hgrau")
