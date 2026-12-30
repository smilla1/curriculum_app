from koerper import *
from w_g3geburt import liegebett, liegende, sofa_s, stetho, doktor
from w_k1computer import virus
from w_m5gefuehle import wolke
from mehr import *
def thermo(p, q, r=.07, f=R): P, Q = Vector(p), Vector(q); stab(p, q, r, "weiss"); stab(p, tuple(P + (Q - P) * .12), r * 1.05, f); d = Vector((0, -r * .8, 0)); stab(tuple(P + d), tuple(P + (Q - P) * .75 + d), r * .4, f)
def rotnase(): kugel(0, -1.05, -.08, .17, "#ff5a4a")
def schal(f="blau"): ring(0, 0, -.98, .62, .22, f); box(.3, -.62, -1.45, .32, .16, .8, f, .07, ry=-8)
@w("生病", 14, 8, 1)
def _(): kopf(mund="traurig", brauen="sorge", haut_="#c9d66b", nase=True); thermo((.15, -1.0, -.5), (1.0, -1.45, -.35)); 
@w("感冒", 14, 8, 1)
def _(): kopf(0, 0, .2, .9, mund="welle", brauen="sorge"); kugel(0, -.96, .13, .16, "#ff5a4a"); schal2()
def schal2(): 
    with T(0, 0, .2, s=.9): schal(R)
@w("发烧", 14, 8, 1)
def _(): kopf(mund="traurig", brauen="sorge", haut_="#ff7a55", wangen=False); thermo((1.35, -.3, -.75), (1.35, -.3, .85), .13); kugel(1.35, -.3, -.8, .22, R); [tropfen(*p, .5) for p in ((-.75, -.85, .35),)]
@w("咳嗽", 14, 8, 1)
def _(): kopf(-.3, 0, 0, .95, mund="o", augen="strich", brauen="sorge", rz=20); hand(.12, -1.15, -.82, ry=-35, s=.62); [kugel(x, -.9, z, r, "weiss") for x, z, r in ((1.0, -.35, .1), (1.2, -.6, .13), (1.35, -.25, .09), (1.05, -.75, .07))]
@w("疼", 14, 8, 1)
def _(): kopf(mund="zaehne", augen="strich", brauen="sorge", traenen=1); blitz(1.15, -.2, .75, .6, R)
@w("累", 14, 10, 1)
def _(): tisch_k()
def tisch_k(): box(0, -.1, -.75, 2.4, 1.2, .14, "holz", .04); stab((-.8, -.35, -.55), (.8, -.35, -.55), .17, "blau"); kopf(0, -.35, -.02, .68, rx=22, augen="zu", mund="gerade", brauen="sorge", **MANN)
@w("困", 14, 8, 1)
def _(): kopf(mund="o", augen="zu"); [text("z", g, "hblau", x, -.2, z, d=.05) for g, x, z in ((.4, 1.0, .55), (.55, 1.25, .95), (.7, 1.6, 1.4))]
@w("头疼", 14, 8)
def _(): kopf(mund="traurig", augen="strich", brauen="sorge"); [hand(k * 1.02, -.42, .35, rx=0, ry=-k * 28, s=.6) for k in (-1, 1)]; blitz(0, -.75, 1.25, .62, R); [blitz(k * .55, -.6, 1.3, .42, R) for k in (-1, 1)]
@w("肚子疼", 10, 8)
def _():
    mensch(0, 0, 0, hemd="hgrau", hose="grau", li=(-.36, -.42, .86), re=(.36, -.42, .86), mund="traurig", augen="strich", brauen="sorge", neig=8, traenen=1, **MANN); kugel(0, -.31, .88, .2, R, (1.05, .45, 1.05)); [blitz(k * .72, -.35, .95, .42, R) for k in (1,)]
@w("流鼻涕", 14, 6, 1)
def _(): kopf(mund="traurig", brauen="sorge"); kugel(0, -1.03, -.06, .16, "#ff5a4a"); stab((.07, -1.12, -.18), (.08, -1.12, -.42), .055, "#8fd46a", .085)
@w("打喷嚏", 8, 6, 1)
def _():
    kopf(-.75, 0, 0, .95, rz=58, mund="schrei", augen="strich", brauen="wut", **MANN); q = random.Random(4)
    [kugel(.35 + 1.35 * t, -.5, -.42 + (t * 1.15 + .08) * h, .06 + .07 * t, "#4fb4ee", (1.3, .8, .9), ry=-40 * h) for t, h in [(t + q.uniform(-.05, .05), h + q.uniform(-.08, .08)) for t, H in ((.05, (0,)), (.3, (-.35, .35)), (.6, (-.5, 0, .5)), (.95, (-.6, -.2, .2, .6))) for h in H]]
@w("恶心", 14, 8, 1)
def _(): kopf(haut_="#a8cf5a", mund="welle", augen="auf", brauen="sorge", nase=True)
@w("呕吐", 14, 10, 1)
def _(): kopf(0, 0, .35, .85, haut_="#a8cf5a", mund="o", augen="strich", brauen="sorge"); haut(lambda u, v: ((u - .5) * (.26 + .1 * v), -.86 - .18 * math.sin(v * 1.6), -.12 - .72 * v), "#7fb53a", 10, 12, .1); rot([(.5, -.45), (.62, .15), (.68, .15), (.68, .22), (.56, .22), (.44, -.4), (0, -.4), (0, -.45)], "blau", 0, -.75, -.95)
@w("拉肚子", 14, 12, 1)
def _(): klo(0, .15, 0, 1.15, 0); mensch(0, 0, .12, sitzt=True, hemd="blau", li=(-.18, -.42, .85), re=(.18, -.42, .85), mund="traurig", augen="strich", brauen="sorge", **MANN); blitz(.75, -.3, .95, .45, R)
@w("头晕", 14, 10, 1)
def _(): kopf(augen="kreuz", mund="welle"); ring(0, 0, 1.15, .95, .035, "gelb", "z", rx=10); [stern(.95 * math.cos(a), .95 * math.sin(a), 1.15 - .16 * math.sin(a), .22) for a in (-2.5, -1.5, -.5, .8, 2.2)]
@w("流感", 14, 8, 1)
def _(): kopf(-.25, 0, 0, .95, mund="traurig", brauen="sorge", haut_="#ff9a62"); thermo((-.1, -.95, -.48), (.55, -1.5, -.4), .065); virus(1.15, -.1, .65, .36)
@w("传染", 14, 8, 1)
def _(): kopf(-.95, 0, 0, .55, rz=35, haut_="#a8cf5a", mund="o", augen="strich", **MANN); kopf(.95, 0, 0, .55, rz=-35, mund="traurig", **FRAU); [virus(x, -.3, z, r) for x, z, r in ((-.2, -.12, .13), (.15, .08, .13))]; pfeil((-.45, -.3, -.55), (.4, -.3, -.55), R, .05, .17)
@w("糖尿病", 14, 12, 1)
def _(): [box(x, y, z, .55, .55, .55, "weiss", .06, rz=r) for x, y, z, r in ((-.85, .1, -.6, 15), (-.25, .2, -.6, -10), (-.55, .1, -.05, 25))]; box(.75, -.1, 0, .85, .25, 1.5, "blau", .14); box(.75, -.24, .3, .62, .05, .5, "#dff0df", .03); text("9,8", .32, R, .75, -.28, .3, d=.01); zyl(.75, -.24, -.3, .14, .05, "weiss", "y"); blutstropfen(.75, -.2, -1.05, .22)
def manschette(x, y, z, s=1): 
    with T(x, y, z, s=s): stab((-.6, 0, .0), (1.1, 0, .0), .2, "haut"); faust_h(1.3, 0, 0); zyl(-.1, 0, 0, .33, .8, "blau", "x"); rohr([(-.1, -.3, -.2), (.0, -.5, -.7), (.35, -.5, -.85)], .04, "schwarz", weich=True)
def faust_h(x, y, z): box(x, y, z, .42, .36, .4, "haut", .13)
def skala(x, y, z, r, rotab=True): zyl(x, y, z, r, .2, "schwarz", "y"); zyl(x, y - .08, z, r * .88, .1, "weiss", "y"); [ring(x, y - .14, z, r * .7, r * .08, f, "y", von=a, bis=b) for f, a, b in (("gruen", 110, 200), ("gelb", 60, 105), (R, -20, 55))]; stab((x, y - .17, z), (x + r * .62 * math.cos(.35), y - .17, z + r * .62 * math.sin(.35)), r * .05, "schwarz"); zyl(x, y - .17, z, r * .1, .05, "schwarz", "y")
@w("高血压", 14, 14, 1)
def _():
    box(.35, 0, 0, 1.9, .7, 1.45, "#dfe3ee", .14); box(.35, -.33, .12, 1.55, .08, .95, "#22303a", .05); text("180", .62, "leucht:#ff4a4a", .35, -.4, .32, d=.02); text("110", .42, "leucht:#ff4a4a", .35, -.4, -.15, d=.02); zyl(.35, -.36, -.54, .1, .06, R, "y")
    stab((-1.15, .2, -.75), (-1.15, .2, 1.2), .3, "haut", .34); zyl(-1.15, .2, .45, .43, .85, "blau"); rohr([(-1.0, -.25, .2), (-.85, -.45, -.4), (-.6, -.3, -.55), (-.5, 0, -.45)], .045, "schwarz", weich=True)
@w("受伤", 12, 8, 1)
def _():
    mensch(0, 0, 0, hemd="blau", hose="grau", li=(.12, -.42, .98), mund="traurig", brauen="sorge", **MANN); ring(0, 0, 1.82, .37, .085, "#f1efe8", "z", rx=6); kugel(.17, -.42, 1.84, .075, R, (1, .5, 1))
    stab((-.42, -.12, .92), (.06, -.43, .98), .145, "#f1efe8", .13); rohr([(-.36, -.2, .95), (-.2, -.25, 1.25), (.02, .0, 1.42), (.18, -.1, 1.36), (.2, -.32, 1.1), (.08, -.42, .98)], .045, R, weich=True)
    stab((.62, -.3, 0), (.55, -.15, 1.0), .04, "holz"); stab((.4, -.15, 1.02), (.7, -.15, 1.02), .06, "dgrau")
def pflaster(x, y, z, s, ry, f="#f0b98a"): 
    with T(x, y, z, ry=ry, s=s): box(0, 0, 0, 2.0, .14, .68, f, .06); box(0, -.06, 0, .62, .12, .6, "#fbe0c6", .03); [kugel(k * .7 + a, -.08, b, .035, "#d99a6a") for k in (-1, 1) for a in (-.12, .12) for b in (-.14, .14)]
def unterarm(): stab((-1.4, 0, -.15), (.75, 0, .05), .36, "haut", .27); hand(1.25, 0, .1, ry=83, s=.95, aermel="haut")
@w("伤口", 14, 12)
def _(): unterarm(); platte(weichform([(-.5, 0), (-.15, .12), (.4, .06), (.55, 0), (.2, -.1), (-.3, -.1)]), .1, R, -.35, -.3, .02, rx=80, r=.03); [stab((-.65 + .2 * i, -.38, -.12), (-.62 + .2 * i, -.38, .16), .02, "#a51c26") for i in range(4)]
@w("流血", 14, 12)
def _(): unterarm(); platte(weichform([(-.35, .02), (0, .1), (.35, .02), (0, -.08)]), .1, R, -.3, -.3, .0, rx=85, r=.03); rohr([(-.3, -.36, 0), (-.28, -.37, -.2), (-.3, -.3, -.42)], .06, R, weich=True); blutstropfen(-.3, -.3, -.75, .24); blutstropfen(-.22, -.3, -1.2, .16)
@w("骨折", 14, 10)
def _(): knochen_h((-1.15, 0, -.35), (-.12, 0, .12), 1); knochen_h((1.15, 0, -.35), (.12, 0, .02), 1); blitz(0, -.2, .85, .62, R)
def knochen_h(p, q, k): P, Q = Vector(p), Vector(q); d = (Q - P).normalized(); o = Vector((-d.z, 0, d.x)); stab(p, q, .2, "weiss"); [kugel(*(P + o * m * .2), .29, "weiss") for m in (-1, 1)]; [stab(q, tuple(Q + d * l + o * a), .08, "weiss", .01) for l, a in ((.22, .12), (.14, -.02), (.24, -.13))]
@w("扭伤", 14, 10)
def _():
    from runde3 import fuss3
    fuss3(); kugel(.5, -.13, .0, 1, R, (.3, .2, .29)); bogenpfeil(.35, -.8, .1, .85, 200, 330, "blau", .06, .2)
@w("烫伤", 14, 10)
def _(): hand(-.1, 0, -.1, s=1.25, aermel="blau"); kugel(-.1, -.13, -.1, .22, R, (1, .5, 1)); feuer(1.0, -.2, -.75, 1.3)
@w("肿", 14, 8)
def _(): handd(z=0, grund="haut"); [stab((-.55, -.02, .1), (-.68, -.02, .42), .24, R, .2)]
@w("摔倒", 14, 8)
def _(): figur_sturz()
def figur_sturz(): 
    with T(-.1, 0, .0, ry=62): mensch(0, 0, -.9, hemd=R, li=(-.75, -.2, 1.45), re=(.7, -.2, 1.5), mund="o", augen="weit", bein=((-.25, -.3), (.3, .1)), **MANN)
    platte(weichform([(-.55, .1), (.0, .22), (.6, .1), (.5, -.12), (-.4, -.14)]), .06, "hblau", -1.0, 0, -1.05, rx=0, r=.01)
@w("健康", 14, 10, 1)
def _(): kopf(-.2, .1, .1, .9, mund="froh", wangen=True); apfel(.85, -.55, -.6, .42)
def apfel(x, y, z, r): kugel(x, y, z, r, R, (1.05, 1, .95)); stab((x, y, z + r * .8), (x + .06, y, z + r * 1.3), .035, "braun"); blatt_(x + .05, y, z + r * 1.15, .3, .12, ry=-25)
@w("休息", 14, 12, 1)
def _(): sofa(0, .2, 0, s=1.05); mensch(-.35, .05, .0, sitzt=True, hemd="blau", augen="zu", **MANN); mug(.75, -.3, .78)
def mug(x, y, z): zyl(x, y, z, .16, .3, R); ring(x + .18, y, z, .09, .03, R, "y"); dampf(x, y, z + .25, .4)
@w("睡觉", 14, 24)
def _(): bett(0, 0, -.6, 25, 1.0, decke=R); schlafkopf()
def schlafkopf():
    with T(0, 0, -.6, rz=25): kopf(0, .62, .98, .34, rx=-62, augen="zu", mund="klein"); [text("z", g, "hblau", x, .4, z, d=.03, rz=0) for g, x, z in ((.25, .45, 1.35), (.35, .62, 1.62), (.45, .85, 1.95))]
@w("习惯", 14, 10, 1)
def _(): 
    from w_t4spiele import kalender_
    kalender_([], "grau"); [rohr([(-.84 + .28 * i - .08, -.12, .3 - .32 * j), (-.84 + .28 * i - .02, -.12, .3 - .32 * j - .07), (-.84 + .28 * i + .09, -.12, .3 - .32 * j + .08)], .028, R) for i in range(7) for j in range(4)]
@w("戒烟", 14, 8)
def _(): stab((-.7, .05, -.15), (.3, .05, .05), .13, "weiss"); stab((-.95, .05, -.2), (-.65, .05, -.14), .135, "orange"); kugel(.36, .05, .06, .13, "grau"); dampf(.45, .05, .2, .5, "hgrau"); verbot(0, -.15, 0, 1.15, .13)
@w("体检", 14, 10)
def _(): brett_(0, .1, 0); stetho(.45, -.4, -.45, 1.5)
@w("预防", 14, 8, 1)
def _(): 
    from w_g2innen import schildw
    schildw(-.1, 0, 0, .85); [virus(x, -.1, z, .22) for x, z in ((1.25, .75), (1.4, -.05), (1.15, -.75))]
