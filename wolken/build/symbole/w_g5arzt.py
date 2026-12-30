from koerper import *
from w_g3geburt import liegebett, liegende, stetho, doktor, haube_
from w_g4krank import thermo, manschette, skala, pflaster, unterarm
from w_t4spiele import kalender_
def pille(x, y, z, s=1, ry=35, f=R, g="weiss"):
    with T(x, y, z, ry=ry, s=s): stab((0, 0, 0), (0, 0, .32), .2, f); stab((0, 0, 0), (0, 0, -.32), .2, g); zyl(0, 0, .01, .205, .03, f)
def tablette(x, y, z, r=.3, f="weiss", rx=20): zyl(x, y, z, r, .16, f, "y", b=.05, rz=0); box(x, y - .085, z, r * 1.5, .02, .035, "grau", .005)
def packung(x, y, z, f, titel="", fn=None, b=1.3, h=1.0): box(x, y, z, b, .45, h, "weiss", .03); box(x, y - .21, z - h * .34, b + .01, .06, h * .3, f, .01); titel and text(titel, .2, f if f != "gelb" else "schwarz", x, y - .24, z + h * .28, d=.01); fn and fn()
def sitzp(x=0, y=0, z=0, rz=0, **k):
    with T(x, y, z, rz=rz): box(0, .1, .25, .8, .7, .42, "hgrau", .06); mensch(0, .05, .0, sitzt=True, **{**dict(hemd="gelb"), **MANN, **k})
@w("医生", 14, 10)
def _(): doktor()
@w("检查", 14, 10)
def _(): dok_unt()
def dok_unt():
    with T(-.8, 0, 0, rz=55): doktor(0, 0, 0, stetho_=False, re=(.3, -.75, 1.05))
    with T(.75, 0, 0, rz=-40): mensch(0, 0, 0, hemd="gelb", **JUNGE)
    zyl(.28, -.32, 1.0, .1, .06, "metall", "x"); rohr([(.2, -.32, 1.0), (-.1, -.45, .8), (-.5, -.35, 1.1), (-.75, -.25, 1.3)], .03, "schwarz", weich=True)
@w("看病", 14, 10)
def _(): 
    with T(-.75, 0, 0, rz=25): doktor(0, 0, 0)
    with T(.7, 0, 0, rz=-25): mensch(0, 0, 0, hemd="gelb", mund="traurig", brauen="sorge", li=(-.2, -.42, .85), re=(.2, -.42, .85), **FRAU)
@w("病人", 14, 10)
def _(): mensch(0, 0, 0, hemd="hblau", hose="hblau", mund="traurig", re=(.55, -.25, 1.1), li=(-.2, -.4, 1.0), **{**MANN}); ring(0, .02, 1.83, .345, .06, "weiss", "z", rx=6); infstaender(.85, -.2)
def infstaender(x, y, z=0, h=2.2): stab((x, y, z + .06), (x, y, z + h), .035, "metall"); stab((x - .22, y, z + h), (x + .22, y, z + h), .03, "metall"); [stab((x, y, z + .1), (x + .28 * math.cos(a), y + .28 * math.sin(a), z + .04), .035, "metall") for a in (.5, 2.6, 4.7)]; beutel(x - .2, y - .02, z + h - .4)
def beutel(x, y, z): box(x, y, z, .34, .12, .55, "#cfe8f7", .06); box(x, y - .03, z - .1, .28, .1, .3, "#7cc4f0", .04)
@w("预约", 14, 10, 1)
def _(): kalender_([(3, 1)], "grau"); ring(-.84 + .28 * 3, -.12, .3 - .32, .24, .045, R, "y"); plus(.9, -.3, -.7, .55, R); 
@w("量体温", 14, 8)
def _(): kopf(mund="traurig", brauen="sorge"); thermo((.12, -.95, -.52), (1.25, -1.5, -.3), .095)
@w("听诊器", 14, 8)
def _(): rohr([(-.45, 0, 1.15), (-.5, 0, .6), (-.35, 0, .1), (0, 0, -.1), (.35, 0, .1), (.5, 0, .6), (.45, 0, 1.15)], .06, "metall", weich=True); [kugel(k * .42, 0, 1.18, .1, "schwarz") for k in (-1, 1)]; rohr([(0, 0, -.1), (0, 0, -.6), (.35, 0, -1.1), (.85, 0, -.85), (.85, -.05, -.35)], .075, R, weich=True); zyl(.85, -.05, -.12, .27, .16, "metall", "y"); zyl(.85, -.14, -.12, .2, .05, "weiss", "y")
@w("血压", 14, 10)
def _(): manschette(-.4, 0, .15); skala(.15, -.5, -.85, .42)
def roehrchen(x, y, z, ry=0, f=R):
    with T(x, y, z, ry=ry): stab((0, 0, -.7), (0, 0, .45), .2, f); zyl(0, 0, .62, .2, .35, "#e8f3fb"); zyl(0, 0, .85, .25, .28, "lila"); box(0, -.19, -.05, .28, .05, .55, "weiss", .02); [stab((-.08, -.225, .1 - .12 * i), (.08, -.225, .1 - .12 * i), .012, "dgrau") for i in range(3)]
@w("验血", 14, 10)
def _(): roehrchen(-.45, 0, 0, -10); roehrchen(.2, .1, -.05, 8) ; blutstropfen(.95, -.1, -.45, .42)
def praxis(x=0, y=0, z=0, s=1, b=2.0, h=1.5, stock=2, t="", kreuz_=True):
    with T(x, y, z, s=s): 
        box(0, 0, h / 2, b, 1.0, h, "weiss", .04); box(0, 0, h + .04, b + .12, 1.1, .1, "hgrau", .03); n = max(2, int(b / .55))
        [box(-b / 2 + b / (n + 1) * (i + 1), -.5, .85 + .55 * j, .3, .05, .32, "hblau", .02) for i in range(n) for j in range(stock - 1)]; box(0, -.5, .28, .55, .06, .55, "hblau", .02); stab((0, -.54, .02), (0, -.54, .52), .012, "weiss")
        if kreuz_: box(0, -.35, h + .35, .62, .1, .62, "weiss", .06); plus(0, -.42, h + .35, .5, R)
@w("诊所", 16, 12)
def _(): praxis(b=1.7, h=1.25); box(0, -.6, .68, .8, .12, .07, R, .02)
@w("医院", 18, 12)
def _(): praxis(b=2.6, h=2.6, stock=4); box(0, -.75, .66, 1.0, .6, .08, R, .02); [stab((k * .42, -.98, 0), (k * .42, -.98, .64), .03, "hgrau") for k in (-1, 1)]
@w("护士", 14, 10)
def _(): mensch(0, 0, 0, hemd="hblau", hose="hblau", li=(-.3, -.45, 1.0), **{**FRAU, "stil": "dutt"}); haube_(0, 0, 1.63); brettk(-.15, -.55, 1.02)
def brettk(x, y, z): brett_(x, y, z, .3)
def spritze(x=0, y=0, z=0, s=1, ry=0, f=R):
    with T(x, y, z, ry=ry, s=s): zyl(0, 0, 0, .22, 1.1, "#e3f1fa"); zyl(0, 0, -.18, .225, .72, f); zyl(0, 0, .58, .32, .08, "weiss"); stab((0, 0, .6), (0, 0, 1.0), .06, "weiss"); zyl(0, 0, 1.05, .24, .08, "weiss"); zyl(0, 0, -.62, .12, .18, "weiss", r2=.16); stab((0, 0, -.7), (0, 0, -1.3), .022, "metall", .008); [stab((-.12, -.2, .1 - .15 * i), (.02, -.225, .1 - .15 * i), .012, "schwarz") for i in range(4)]
@w("打针", 14, 10)
def _(): mensch(-.4, 0, 0, hemd="hblau", mund="traurig", augen="strich", **{**JUNGE, "kind": False}); spritze(.62, -.25, 1.18, .75, 65)
@w("住院", 14, 14)
def _(): liegebett(); kopf(-.92, -.05, 1.22, .34, rx=-72, rz=90, augen="zu", mund="klein", **MANN); kugel(-.42, 0, .87, .3, "hblau", (1.2, 1.2, .7)); infstaender(-.7 + 2.0, .55, 0, 2.1)
@w("出院", 14, 10)
def _(): 
    with T(.75, .6, 0): praxis(s=.95, b=1.7, h=1.5)
    mensch(-.6, -.4, 0, -35, s=.75, hemd="blau", mund="froh", bein=((0, -.18), (0, .18)), re=(.5, -.1, 1.6), **MANN); koffer(-1.15, -.45, 0, .42)
@w("手术", 14, 10)
def _(): op()
def op(): 
    for x, k in ((-.62, 1), (.62, -1)): mensch(x, .35, 0, k * 18, hemd="gruen", li=(-.25, -.5, 1.0), re=(.25, -.5, 1.0), haut_="haut", mund=None, **{**MANN, "haar": "gruen"}); maske_(x, .35, 1.63, .37, k * 18)
    box(0, -.25, .6, 2.6, .8, .14, "hgrau", .04); box(0, -.25, .82, 2.3, .85, .32, "#7ccf8a", .13); platte(weichform([(-.25, -.12), (.25, -.12), (.25, .12), (-.25, .12)]), .06, R, 0, -.4, 1.0, rx=20, r=.01); box(0, -.25, .3, .4, .5, .6, "grau", .05); skalpell(.35, -.55, 1.25)
def skalpell(x, y, z): stab((x, y, z), (x - .22, y, z - .22), .025, "metall", .01); stab((x, y, z), (x + .25, y, z + .25), .035, "stahl")
def maske_(x, y, z, k=.37, rz=0, f="hblau"):
    with T(x, y, z, rz=rz, s=k): haut(lambda u, v: auf((u - .5) * 1.25, -.12 - .62 * v, 1.09), f, 20, 12, .06); [rohr([auf(j * .62, zz, 1.08), (j * .95, -.25, zz + .1), (j * 1.03, .05, .0)], .025, "weiss", weich=True) for j in (-1, 1) for zz in (-.15, -.6)]; [rohr([auf(xx, zz, 1.14) for xx in (-.45, 0, .45)], .015, "#8fc6e8", weich=True) for zz in (-.3, -.45)]
@w("急诊室", 14, 8)
def _(): tuerr("NOTFALL", R)
def tuerr(t, f): box(0, .15, 0, 2.3, .14, 2.3, "weiss", .04); [box(k * .5, .06, -.15, .95, .1, 1.95, "hblau", .03) for k in (-1, 1)]; [stab((k * .12, -.03, -.35), (k * .12, -.03, .05), .04, "metall") for k in (-1, 1)]; box(0, 0, 1.25, 2.0, .16, .55, f, .06); text(t, .3, "weiss", 0, -.1, 1.25, d=.02); [plus(k * .5, 0, .35, .4, R) for k in (-1, 1)]
@w("病房", 14, 16)
def _(): box(0, .75, 1.1, 3.1, .08, 2.2, "creme", .02); box(0, -.05, -.05, 3.1, 1.7, .1, "hgrau", .02); box(.75, .7, 1.45, .8, .06, .75, "hblau", .02); liegebett(s=.85); plus(-.8, .68, 1.65, .4, R)
@w("轮椅", 25, 10)
def _(): rollstuhl()
def rollstuhl():
    [(ring(x, .15, .55, .55, .06, "schwarz", "x"), [stab((x, .15, .55), (x, .15 + .52 * math.cos(a), .55 + .52 * math.sin(a)), .012, "metall") for a in [math.pi * i / 4 for i in range(8)]], ring(x, -.62, .16, .13, .05, "schwarz", "x"), stab((x * .9, -.62, .2), (x * .9, -.5, .6), .035, "metall"), stab((x * .9, .5, .6), (x * .9, .55, 1.6), .04, "metall"), stab((x * .9, .55, 1.55), (x * .9, .8, 1.6), .055, "schwarz"), box(x * .92, .0, .98, .1, .75, .08, "schwarz", .03), stab((x * .9, -.35, .65), (x * .9, -.35, .95), .03, "metall")) for x in (-.55, .55)]
    box(0, 0, .65, .95, .95, .13, R, .05); box(0, .5, 1.15, .95, .12, .9, R, .05); box(0, -.85, .18, .8, .3, .05, "dgrau", .02); [stab((k * .3, -.5, .6), (k * .3, -.8, .2), .035, "metall") for k in (-1, 1)]
@w("拐杖", 14, 8)
def _(): [kruecke(x, r) for x, r in ((-.4, -9), (.4, 9))]
def kruecke(x, r):
    with T(x, 0, 0, ry=r): stab((0, 0, -1.3), (0, 0, .3), .06, "metall"); [stab((0, 0, .1), (k * .17, 0, .55), .045, "metall") for k in (-1, 1)]; [stab((k * .17, 0, .5), (k * .17, 0, 1.3), .045, "metall") for k in (-1, 1)]; box(0, 0, 1.33, .55, .18, .16, R, .07); stab((-.17, 0, .8), (.17, 0, .8), .06, R); zyl(0, 0, -1.32, .1, .14, "schwarz")
@w("输液", 14, 10)
def _(): infstaender(-.8, 0, -1.0, 2.7); rohr([(-1.0, -.05, 1.0), (-1.0, -.1, .2), (-.5, -.3, -.4), (.2, -.35, .0), (.45, -.3, -.35)], .03, "#7cc4f0", weich=True); stab((-.2, 0, -.75), (.75, 0, -.55), .24, "haut", .18); hand(1.1, 0, -.48, ry=82, s=.68, aermel="haut"); pflaster(.42, -.22, -.62, .2, -12, "weiss")
@w("挂号", 14, 10)
def _(): 
    box(0, 0, .45, 2.5, .8, .9, "weiss", .05); box(0, 0, .93, 2.6, .9, .08, "holz", .03); mensch(-.15, .6, .1, hemd="hblau", s=.95, li=(-.35, -.5, 1.0), re=(.35, -.5, 1.0), **{**FRAU, "stil": "dutt"}); box(0, -.42, .45, 1.5, .04, .42, R, .02); text("ANMELDUNG", .19, "weiss", 0, -.46, .45, d=.01); plus(.95, -.42, .47, .3, R); laptop(.75, .1, .97, .42, 155)
@w("药", 14, 14)
def _(): medflasche(-.45, .1, -.8); pille(.5, -.3, -.35, 1.1); tablette(1.0, -.4, -.65, .28)
def medflasche(x, y, z, f="orange"): zyl(x, y, z + .55, .48, 1.1, f); zyl(x, y, z + 1.25, .5, .32, "weiss"); box(x, y - .3, z + .5, .75, .4, .62, "weiss", .05); plus(x, y - .52, z + .5, .38, R)
@w("药片", 14, 22)
def _(): [(zyl(x, y, z, .48, .24, f, b=.08), box(x, y, z + .125, .82, .05, .02, "grau", .005)) for x, y, z, f in ((-.4, .2, -.1, "weiss"), (.45, -.3, -.1, R), (.55, .5, -.1, "weiss"))]
@w("药方", 14, 10)
def _(): blattpapier(); text("Rezept", .3, R, 0, -.06, .72, d=.02); pille(.55, -.2, -.7, .7)
def blattpapier(b=1.7, h=2.2): box(0, 0, 0, b, .05, h, "weiss", .02); [stab((-.6, -.04, .3 - .24 * i), (.6 - .3 * (i % 2), -.04, .3 - .24 * i), .025, "grau") for i in range(4)]
@w("止疼药", 14, 12)
def _(): packung(-.15, .1, 0, R, "", lambda: (blitz(-.15, -.18, .12, .3, R),), 1.7, 1.3); verbotk(-.15, -.25, .12, .4); pille(1.05, -.35, -.5, .7)
def verbotk(x, y, z, r): ring(x, y, z, r, .05, "dgrau", "y"); stab((x - r * .7, y, z + r * .7), (x + r * .7, y, z - r * .7), .045, "dgrau")
@w("感冒药", 14, 12)
def _(): packung(-.2, .1, 0, "blau", "", lambda: kopf(-.2, -.35, .15, .36, mund="traurig", brauen="sorge"), 1.7, 1.4); kugel(-.2, -.72, .13, .065, R); saft(1.0, -.2, -.72)
def saft(x, y, z): zyl(x, y, z + .32, .26, .64, "#8a3b1c"); zyl(x, y, z + .72, .13, .18, "#8a3b1c"); zyl(x, y, z + .86, .17, .16, "weiss"); box(x, y - .15, z + .3, .4, .24, .34, "weiss", .03)
@w("创可贴", 14, 10)
def _(): pflaster(0, 0, 0, 1.0, -28)
@w("药膏", 14, 10)
def _(): 
    with T(-.15, 0, 0, ry=62): salbentube()
    rohr([(-.98, 0, -.43), (-1.2, 0, -.62), (-1.35, 0, -.5), (-1.55, 0, -.72)], .1, "weiss", weich=True)
def salbentube(): haut(lambda u, v: ((.4 + .04 * v) * math.cos(u * 6.283), .3 * (1 - v ** 1.5 * .93) * math.sin(u * 6.283), -.55 + 1.6 * v), "weiss", 48, 16, .03); box(0, 0, 1.08, .92, .06, .18, R, .02); zyl(0, 0, -.72, .22, .34, R); plus(0, -.32, -.0, .42, R)
@w("眼药水", 14, 6)
def _(): from_auge(); tropff(.0, -.3, 1.45); blutstropfen(.0, -.35, .72, .17, "wasser")
def from_auge(): from w_g1koerper import auge; auge("schwarz")
def tropff(x, y, z): 
    with T(x + .15, y, z, ry=200, s=.75): zyl(0, 0, .1, .3, .75, "weiss"); zyl(0, 0, .1, .31, .3, R); zyl(0, 0, .58, .12, .3, "weiss", r2=.05); kugel(0, 0, -.28, .28, "weiss", (1, 1, .4))
@w("抗生素", 14, 10)
def _(): [pille(x, y, z, 1.0, r, R, "gelb") for x, y, z, r in ((-.75, .1, .2, 30),)]; from_bak(.55, 0, .05)
def from_bak(x, y, z): stab((x - .32, y, z - .15), (x + .32, y, z + .15), .24, "gruen"); [rohr([(x + a, y, z + b), (x + a * 1.25, y, z + b * 1.7)], .03, "gruen") for a, b in ((-.3, .2), (0, .32), (.25, .4), (-.2, -.4), (.05, -.3), (.35, -.18))]; verbot(x, y - .32, z, .72, .09)
@w("副作用", 14, 10, 1)
def _(): pille(-.95, 0, 0, 1.0, 25); pfeil((-.5, 0, 0), (.0, 0, 0), "gelb", .06, .2); kopf(.85, 0, 0, .68, haut_="#a8cf5a", mund="welle", brauen="sorge")
@w("口罩", 14, 6)
def _(): kopf(mund=None, nase=False); maske_(0, 0, 0, 1, f="#6db8ee")
@w("中药", 14, 28)
def _(): schale(-.35, 0, -.45, 1.1, "blau", "blau"); zyl(-.35, 0, .12, .92, .08, "#5a2f16"); dampf(-.35, 0, .3, .6); wurzel(.95, -.35, -.35); [kugel(x, y, -.42, .11, R, (1.3, 1, .8), rz=r) for x, y, r in ((.65, .45, 20), (.95, .35, -30), (.85, .6, 70))]
def wurzel(x, y, z): f = "#e3bd7c"; stab((x, y, z), (x - .1, y - .15, z + .02), .16, f); [rohr([(x, y, z), p, q], .055, f, weich=True) for p, q in (((x - .25, y - .3, z), (x - .45, y - .35, z)), ((x - .05, y - .35, z), (x + .05, y - .55, z)), ((x - .2, y - .1, z), (x - .4, y - .05, z)))]; rohr([(x + .05, y + .1, z), (x + .2, y + .2, z + .1)], .07, f)
