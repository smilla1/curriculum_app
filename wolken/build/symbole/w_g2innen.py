from koerper import *
from w_b2uni import gehirn
from w_g1koerper import profil
from w_k1computer import virus
from w_p5fitness import hantel
from mehr import *
@w("肌肉", 8, 6)
def _():
    kugel(-1.05, .05, -.35, .5, "haut", (1.05, .9, 1.0)); stab((-1.0, 0, -.42), (.62, 0, -.5), .36, "haut", .3); kugel(.68, 0, -.48, .31, "haut"); stab((.7, 0, -.42), (.42, -.05, .72), .3, "haut", .2)
    kugel(-.18, -.06, -.02, .52, R, (1.1, .85, .85), ry=4); box(.36, -.1, 1.02, .56, .5, .5, "haut", .17); [rohr([(.12 + .15 * i, -.34, 1.2), (.12 + .15 * i, -.42, 1.02), (.12 + .15 * i, -.32, .86)], .08, "haut", weich=True) for i in range(4)]; rohr([(.6, -.3, .95), (.4, -.48, .92), (.18, -.47, .98)], .075, "haut", weich=True)
@w("腹肌", 14, 6)
def _(): rumpf(); [box(k * .23, -.0, .12 - .33 * i, .42, .26, .29, R, .11) for k in (-1, 1) for i in range(3)]; [rohr([(k * .85, .05, .25), (k * .45, .02, .32), (k * .06, .05, .42)], .03, "grau", weich=True) for k in (-1, 1)]
@w("二头肌", 14, 8)
def _(): muskelarm()
@w("抽筋", 16, 10, 1)
def _(): fuss(z=-.55, s=.9); kugel(.66, -.1, .45, .3, R, (.75, 1, 1.5)); blitz(1.3, -.1, .75, .55)
@w("肌腱", 16, 10)
def _(): fuss("sehne"); pfeil((1.55, 0, .45), (.98, 0, .42), "gelb", .05, .15)
@w("力气", 14, 8, 1)
def _(): mensch(0, 0, 0, hemd=R, li=(-.75, -.1, 1.95), re=(.75, -.1, 1.95), mund="zaehne", brauen="wut", **MANN); stab((-1.35, -.1, 2.05), (1.35, -.1, 2.05), .05, "metall"); [zyl(k * a, -.1, 2.05, r, .16, "schwarz", "x") for k in (-1, 1) for a, r in ((1.0, .42), (1.2, .32))]
@w("骨头", 14, 10)
def _(): knochen((-.75, 0, -.5), (.75, 0, .5), .24)
@w("骨骼", 14, 6)
def _(): skelett()
@w("头骨", 18, 8)
def _(): schaedel()
@w("脊椎", 14, 6)
def _(): skelett("wirbel", grund=G)
@w("肋骨", 14, 6)
def _(): skelett("rippe", grund=G)
@w("骨盆", 14, 6)
def _(): skelett("becken", grund=G)
@w("关节", 14, 8)
def _(): stab((-.55, 0, 1.1), (-.05, 0, .28), .22, "weiss"); stab((-.05, 0, -.28), (.55, 0, -1.05), .2, "weiss"); [kugel(-.05 + k * .2, 0, .2, .27, "weiss") for k in (-1, 1)]; [kugel(-.05 + k * .19, 0, -.22, .25, "weiss") for k in (-1, 1)]; ring(-.05, 0, 0, .42, .12, R); kugel(-.05, 0, 0, .4, R, (1, .8, .3))
@w("心脏", 14, 6)
def _(): herz_o(0, 0, 0, 1.3)
@w("肺", 14, 4)
def _(): rumpf(); lunge(0, 0, .3, .82)
@w("胃", 14, 4)
def _(): rumpf(); magen(.02, 0, -.1, .85)
@w("肝", 14, 4)
def _(): rumpf(); platte(weichform([(-.68, .15), (-.4, .32), (.2, .22), (.48, .1), (.3, -.05), (-.1, -.2), (-.42, -.42), (-.66, -.3)], 6), .32, R, 0, .0, .0, r=.12)
@w("肾", 14, 4)
def _(): rumpf(); [niere(k * .36, 0, -.1, .62, k) for k in (-1, 1)]
@w("肠子", 14, 4)
def _(): rumpf(); darm(0, 0, -.35, .92)
@w("大脑", 12, 8)
def _():
    gehirn2()
@w("膀胱", 10, 6)
def _():
    [(niere(k * .75, .02, 1.0, .75, k, "grau"), rohr([(k * .8, 0, 1.0), (k * .55, 0, .3), (k * .5, 0, -.35), (k * .28, 0, -.75)], .065, "grau", weich=True)) for k in (-1, 1)]
    rot(rund([(0, .1), (.35, .05), (.68, -.25), (.72, -.62), (.45, -1.05), (.17, -1.3), (.12, -1.62), (0, -1.62)]), R, 0, 0, 0)
@w("血", 12, 26)
def _():
    blutstropfen(0, 0, .45, .95); platte(weichform([(-1.15, .05), (-.7, .42), (0, .36), (.65, .5), (1.15, .12), (.8, -.35), (.15, -.5), (-.6, -.42)], 6), .1, R, 0, 0, -.95, rx=0, r=.05); [kugel(x, y, -.93, r, R, (1, 1, .45)) for x, y, r in ((1.35, -.35, .13), (-1.3, -.35, .1))]
def blutzelle(x, y, z, r=.2, rx=60, ry=0): ring(x, y, z, r * .72, r * .34, R, "z", rx=rx, ry=ry); kugel(x, y, z, r * .75, "#d42a35", (1, 1, .3), rx=rx, ry=ry)
@w("血管", 20, 14)
def _(): 
    haut(lambda u, v: (-1.4 + 2.8 * u, .5 * math.cos(math.radians(215 + 235 * v)), .5 * math.sin(math.radians(215 + 235 * v))), "#ff8a8d", 30, 30, .09); [blutzelle(x, y, z, .21, a, b) for x, y, z, a, b in ((-1.05, -.05, -.05, 50, 20), (-.5, .02, .02, 80, -20), (.02, -.05, -.06, 30, 30), (.55, .0, .03, 70, 10), (1.1, -.05, -.03, 45, -25))]
@w("神经", 14, 8)
def _(): 
    f = "gelb"; kugel(-.75, 0, .35, .33, f); [(rohr([(-.75, 0, .35), (-.75 + .5 * math.cos(a), .1 * math.sin(3 * a), .35 + .5 * math.sin(a)), (-.75 + .8 * math.cos(a + .2), 0, .35 + .8 * math.sin(a + .2))], .07, f, weich=True, ), stab((-.75 + .5 * math.cos(a), 0, .35 + .5 * math.sin(a)), (-.75 + .72 * math.cos(a - .35), 0, .35 + .72 * math.sin(a - .35)), .05, f, .02)) for a in [math.radians(q) for q in (60, 115, 170, 225, 275)]]; kugel(-.75, -.28, .38, .13, R); rohr([(-.6, 0, .25), (0, 0, .1), (.5, 0, -.4), (1.05, 0, -.55)], .08, f, weich=True); [kugel(x, 0, z, .15, "weiss", (1.5, .9, .9), ry=r) for x, z, r in ((-.28, .2, 12), (.12, .02, 32), (.45, -.32, 40), (.8, -.53, 10))]; [stab((1.05, 0, -.55), (1.05 + .35 * math.cos(a), 0, -.55 + .35 * math.sin(a)), .045, f) for a in (-.9, -.2, .5)]
@w("呼吸", 8, 4)
def _(): 
    with T(.35, 0, 0): profil(); 
    pfeil((-1.55, -.1, .1), (-.75, -.1, .1), "hblau", .07, .22)
    rohr([(-.3, -.24, .05), (.2, -.24, -.02), (.55, -.24, -.4), (.6, -.24, -1.1)], .08, "hblau", weich=True)
@w("消化", 14, 4)
def _(): rumpf(); rohr([(.08, 0, 1.2), (.08, 0, .4)], .08, R); magen(.02, 0, .08, .6); darm(0, 0, -.62, .66, "orange", "orange"); pfeil((1.35, -.1, .8), (1.35, -.1, -.8), "gelb", .06, .2)
@w("免疫系统", 14, 8, 1)
def _(): leib(z=-1.3, s=.85); schildw(-.0, -.55, -.05, .62); [virus(x, -.3, z, .22) for x, z in ((-1.1, .75), (1.1, .55), (1.0, -.65))]
def schildw(x, y, z, s, f=R):
    p = weichform([(-1, .95), (-.5, .9), (0, 1.12), (.5, .9), (1, .95), (.95, -.1), (.6, -.75), (0, -1.15), (-.6, -.75), (-.95, -.1)], 5)
    with T(x, y, z, s=s): platte(p, .2, "weiss", r=.06); platte([(a * .82, b * .82) for a, b in p], .1, f, 0, -.12, 0, r=.03); plus(0, -.2, 0, .9, "weiss")
@w("血液循环", 14, 4)
def _(): 
    rumpf(); herz_o(.05, -.15, .32, .42, R, False)
    [(rohr([(.05 + k * .12, -.05, .35 + .1 * 1), (k * .5, -.05, .75), (k * .68, -.05, .2), (k * .42, -.05, -.4), (k * .4, -.05, -.95), (k * .12, -.05, -.95), (k * .08, -.05, .1)], .06, f, weich=True)) for k, f in ((-1, "blau"), (1, R))]
@w("细胞", 8, 8)
def _():
    platte(weichform([(1.05 * (1 + .05 * math.sin(3 * a)) * math.cos(a), .95 * (1 + .05 * math.sin(3 * a)) * math.sin(a)) for a in [2 * math.pi * i / 14 for i in range(14)]]), .2, "#cfeaff", 0, 0, 0, r=.06)
    rohr([(1.05 * (1 + .05 * math.sin(3 * a)) * math.cos(a), -.04, .95 * (1 + .05 * math.sin(3 * a)) * math.sin(a)) for a in [2 * math.pi * i / 48 for i in range(48)]], .085, "#4f9ff0", zu=True)
    kugel(-.05, -.1, .02, .4, R, (1, .35, 1)); kugel(.05, -.23, .1, .14, "#a81822", (1, .5, 1)); [kugel(x, -.11, z, .15, f, (1.35, .5, .75), ry=r) for x, z, f, r in ((.62, .35, "gruen", 40), (-.62, -.32, "gruen", 40), (.42, -.55, "gelb", 0), (-.5, .52, "gelb", -20))]
