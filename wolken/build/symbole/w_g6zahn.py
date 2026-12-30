from koerper import *
from w_g1koerper import auge
from w_g3geburt import doktor
from w_g5arzt import maske_
from w_m8accessoires import brille
def spiegel(x, y, z, s=1, ry=0):
    with T(x, y, z, ry=ry, s=s): stab((0, 0, -.9), (0, 0, .25), .055, "metall"); zyl(0, -.03, .5, .26, .08, "metall", "y"); zyl(0, -.08, .5, .21, .03, "hblau", "y")
def bohrer(x, y, z, s=1, ry=0, f="metall"):
    with T(x, y, z, ry=ry, s=s): stab((0, 0, .15), (0, 0, 1.2), .12, f); stab((0, 0, .15), (-.18, 0, 0), .1, f); stab((-.18, 0, 0), (-.25, 0, -.25), .035, "gold", .015)
@w("牙医", 14, 10)
def _(): doktor(-.35, 0, 0, stetho_=False, re=(.55, -.35, 1.35), hemd="weiss", mund=None); maske_(-.35, 0, 1.63); spiegel(.22, -.42, 1.55, .32, 8); zahn(1.0, -.2, .85, .55)
@w("牙疼", 14, 8)
def _(): zahn(-.15, 0, 0, 1.1); blitz(.95, -.2, .65, .62, R)
@w("蛀牙", 14, 8)
def _(): zahn(0, 0, 0, 1.1); platte(weichform([(-.25, .1), (.0, .25), (.25, .12), (.2, -.15), (-.1, -.22), (-.28, -.1)]), .1, "schwarz", .1, -.38, .5, r=.03); kugel(-.3, -.38, .25, .08, "schwarz", (1, .4, 1))
@w("补牙", 14, 8)
def _(): zahn(-.2, 0, -.1, 1.05); platte(weichform([(-.25, .1), (.0, .25), (.25, .12), (.2, -.15), (-.1, -.22), (-.28, -.1)]), .12, R, -.1, -.37, .4, r=.03); bohrer(.4, -.6, .75, .85, 40)
@w("拔牙", 14, 8)
def _(): 
    zahn(0, 0, -.45, .8); [(rohr([(k * .06, -.42, .6), (k * .5, -.42, .25), (k * .42, -.42, -.05)], .09, "metall", weich=True), rohr([(k * .06, -.42, .6), (-k * .15, -.42, 1.0), (-k * .32, -.42, 1.65)], .1, R, weich=True)) for k in (-1, 1)]; zyl(0, -.46, .62, .15, .22, "metall", "y")
@w("牙套", 12, 6)
def _(): platte(oval(1.25, .72), .2, R, r=.1); platte(oval(1.03, .5), .1, "#5a1622", 0, -.08, 0, r=.02); [(box(-.75 + .3 * i, -.2, 0, .28, .16, .74 - .05 * (i - 2.5) ** 2, "weiss", .07), box(-.75 + .3 * i, -.31, 0, .13, .06, .13, "stahl", .02)) for i in range(6)]; stab((-.88, -.35, 0), (.88, -.35, 0), .022, "metall")
@w("牙线", 14, 10)
def _(): box(0, 0, -.25, 1.05, .45, 1.25, "weiss", .2); box(0, -.05, .3, 1.07, .46, .22, R, .05); zahn(0, -.27, -.4, .3, "hblau"); rohr([(.1, 0, .4), (.25, -.1, .85), (.8, -.1, .9), (1.05, -.1, .45), (1.3, -.1, .55)], .028, "weiss", weich=True)
@w("假牙", 14, 16)
def _(): [(haut(lambda u, v, k=k: ((.95 + .1 * v) * math.cos(math.pi * (1 + u)), (1.0 + .1 * v) * math.sin(math.pi * (1 + u)) + .4, k * (.28 + .32 * v)), "#ff8a8f", 30, 8, .2), [box(.98 * math.cos(math.pi * (1.06 + .088 * i)), 1.03 * math.sin(math.pi * (1.06 + .088 * i)) + .4, k * .2, .25, .18, .34, "weiss", .06, rz=math.degrees(math.pi * (1.06 + .088 * i)) + 90) for i in range(11)]) for k in (-1, 1)]
@w("洗牙", 14, 8)
def _(): zahn(-.15, 0, 0, 1.05); funkel(.6, -.45, .85, .3); funkel(-.75, -.45, -.35, .2); from_b(.55, -.6, -.3)
def from_b(x, y, z): 
    with T(x, y, z, ry=-60, s=.6): stab((0, 0, -1.4), (0, 0, .3), .09, R); [stab((-.05, 0, .1 + .1 * i), (-.4, 0, .1 + .1 * i), .045, "weiss") for i in range(4)]
@w("视力", 14, 8)
def _(): box(-.5, .1, .1, 1.4, .08, 2.1, "weiss", .03); [text(t, g, "schwarz", -.5, .04, z, d=.01) for t, g, z in (("E", .62, .72), ("F P", .4, .2), ("T O Z", .28, -.2), ("L P E D", .18, -.52))]; augek(.75, -.35, -.55)
def augek(x, y, z): 
    with T(x, y, z, s=.52): auge(R)
def sehen():
    kopf(-.85, 0, 0, .8, rz=50, augen="strich", mund="klein", brille="schwarz")
@w("近视", 14, 8, 1)
def _(): from runde3 import kaefer; sehen(); kaefer(.78, -.3, -.6, .6); baum_blass(2.15, .5, -.8)
def baum_blass(x, y, z): 
    with blass(): baum(x, y, z, 1.35)
@w("远视", 14, 8, 1)
def _():
    from runde3 import kaefer
    sehen(); baum(2.15, .5, -.8, 1.35); kaefer(.78, -.3, -.6, .6, "#8b8fa3", "#4a4e63", "#4a4e63")
def linse(x, y, z, s=1, rx=0, f="#8fd0ff"):
    with T(x, y, z, s=s, rx=rx): haut(lambda u, v: (lambda a: (.75 * math.sin(a) * math.cos(6.283 * u), .75 * math.sin(a) * math.sin(6.283 * u), .75 - .75 * math.cos(a)))(v * 1.25 + .001), f, 48, 16, .03)
@w("隐形眼镜", 14, 10)
def _(): from handmodell import hand3, ZEIG; hand3(h=ZEIG, x=0, y=0, z=-.4, rz=180, s=1.5, dick=.02, arm=.35, aermel=R); linse(.18, -.06, .74, .5, 0)
@w("镜片", 14, 8)
def _(): 
    brille(R, G)
@w("镜框", 14, 8)
def _(): rahmen_()
def rahmen_(f=R, d=.08): [(ring(k * .52, 0, 0, .41, d, f, "y"), rohr([(k * .93, 0, .1), (k * 1.02, .15, .1), (k * 1.02, 1.0, .1), (k * 1.02, 1.25, -.12)], d * .85, f, weich=True)) for k in (-1, 1)]; rohr([(-.13, 0, .08), (0, -.02, .16), (.13, 0, .08)], d, f, weich=True)
@w("老花镜", 14, 8)
def _():
    kopf(mund="lach", brille=R, **{**OPA, "augen": "unten"})
    from mehr import buch_v as b_
    with T(0, -1.3, -1.0, rx=18): b_(0, 0, 0, .72, "blau")
def buch_v(): offenbuch(0, -1.2, -1.1, .6, "blau", 60)
@w("度数", 14, 8, 1)
def _(): 
    with T(0, 0, .35, s=.85): brille("#bfe3ff", "schwarz")
    text("−2,5", .5, R, 0, -.1, -.6, d=.04)
@w("眼镜盒", 14, 26)
def _(): etui()
def etui():
    haut(lambda u, v: (1.25 * math.cos(6.283 * u) * abs(math.cos(6.283 * u)) ** -.35 * (.75 + .25 * v) if abs(math.cos(6.283 * u)) > 1e-6 else 0, .5 * math.sin(6.283 * u) * (.75 + .25 * v), -.55 + .42 * v), R, 60, 8, .06); box(0, 0, -.52, 1.9, .7, .08, R, .03); box(0, .52, .22, 2.35, .16, .85, R, .07, rx=-15); box(0, .42, .24, 2.1, .06, .65, "#ffb3b5", .05, rx=-15)
    with T(0, -.02, -.08, rx=-55, s=.62): brille("#bfe3ff", "schwarz")
