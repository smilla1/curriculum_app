from leute import *
from w_m5gefuehle import wolke, daumen, note, ruf
from w_m2beziehungen import blase_
from w_m3feste import geschenk, strauss
R = "rot"
def grau(*a, **k):
    with blass(): mensch(*a, **k)
def birne(x, y, z, s=.5): kugel(x, y, z, .5 * s, "leucht:gelb"); zyl(x, y, z - .55 * s, .22 * s, .3 * s, "stahl"); [stab((x + .75 * s * math.cos(a), y, z + .75 * s * math.sin(a)), (x + 1.0 * s * math.cos(a), y, z + 1.0 * s * math.sin(a)), .05 * s, "leucht:orange") for a in [math.pi / 4 * k for k in range(5)]]
@w("聪明", 12, 6, 1)
def _(): kopf(brille="schwarz", mund="lach"); birne(0, 0, 1.75, .95)
@w("热情", 12, 8, 1)
def _(): mensch(0, 0, 0, hemd=R, li=(-.75, -.3, 1.2), re=(.75, -.3, 1.2), mund="froh", augen="froh", wangen=True, **FRAU); herz(-.75, -.3, 1.75, .22); herz(.75, -.3, 1.75, .22)
@w("认真", 16, 14, 1)
def _(): tisch(0, -.5, 0, 1.6, .7, .9); mensch(0, .1, .05, hemd="blau", li=(-.3, -.5, 1.0), re=(.3, -.5, 1.0), neig=10, brille="schwarz", mund="gerade", **MANN); box(0, -.6, .92, .55, .4, .03, "weiss", .01); stab((.22, -.62, .98), (.34, -.62, 1.3), .03, R)
@w("努力", 14, 10, 1)
def _():
    platte([(-1.6, 0), (1.5, 0), (1.5, 1.336)], 1.0, "grau", 0, .2, 0)
    with T(-1.6, 0, 0, ry=-23.31):  # auf der Schräge: x läuft bergauf
        kugel(2.27, 0, .565, .55, "dgrau"); mensch(.92, 0, .015, rz=75, s=.85, hemd=R, neig=28, li=(-.2, -.62, 1.15), re=(.2, -.62, 1.15), bein=((0, -.16), (0, .3)), mund="gerade", brauen="sorge", **MANN)
@w("耐心", 14, 10, 1)
def _():
    mensch(-.6, 0, 0, hemd=R, sitzt=True, li=(-.15, -.45, .75), re=(.15, -.45, .75), mund="lach", augen="zu", **MANN); box(-.6, .05, .25, .7, .6, .45, "holz")
    with T(.75, 0, 1.0, s=.8): [zyl(0, 0, k * .95, .6, .12, "holz") for k in (-1, 1)]; rot(rund([(.5, -.88), (.48, -.5), (.08, 0), (.48, .5), (.5, .88)]), "hblau"); rot([(0, -.86), (.42, -.86), (.0, -.4)], "gelb"); [stab((k * .55, 0, -.9), (k * .55, 0, .9), .04, "holz") for k in (-1, 1)]
@w("幽默", 14, 6, 1)
def _():
    kopf(mund="froh", augen="froh"); kugel(0, -1.1, -.08, .24, R)
    with T(.15, .05, .95, ry=8): zyl(0, 0, .05, .75, .1, "schwarz"); zyl(0, 0, .42, .48, .7, "schwarz"); zyl(0, 0, .18, .49, .16, R)
@w("礼貌", 14, 10, 1)
def _():
    mensch(-.55, 0, 0, rz=50, hemd=R, neig=25, li=(-.12, -.32, .85), re=(.12, -.32, .85), augen="zu", **MANN); grau(.85, .1, 0, rz=-50, **OMA)
@w("诚实", 12, 6, 1)
def _():
    from handmodell import hand3, SCHWUR
    mensch(0, 0, 0, hemd=R, li=(-.42, -.15, .68), re=(.66, -.2, 1.42), faeuste=(True, False), **MANN); kugel(.67, -.2, 1.43, .125, R); hand3(h=SCHWUR, spiegel=True, x=.755, y=-.2, z=1.65, rz=180, ry=-22, s=.5, dick=.03, aermel=None)
@w("勇敢", 14, 6, 1)
def _():
    tuch(lambda u, v: ((u - .5) * (.6 + 1.1 * v), .25 + .35 * v + .06 * math.sin(u * 14) * v, 1.25 - 1.1 * v), "gelb", 40, 16, .05); mensch(0, 0, 0, hemd=R, li=(-.42, -.1, .78), re=(.42, -.1, .78), bein=((-.12, 0), (.12, 0)), mund="schief", brauen="wut", **MANN); platte([((.2 if i % 2 == 0 else .085) * math.sin(math.pi * i / 5), (.2 if i % 2 == 0 else .085) * math.cos(math.pi * i / 5)) for i in range(10)], .06, "gelb", 0, -.33, .95)
@w("友好", 12, 8, 1)
def _(): mensch(-.5, 0, 0, hemd=R, re=(.55, -.4, .95), mund="froh", augen="froh", **MANN); grau(.65, 0, 0, li=(-.55, -.4, .95), **FRAU)
@w("活泼", 12, 6, 1)
def _(): mensch(0, 0, .3, hemd="gelb", rock=R, li=(-.55, -.1, 1.6), re=(.6, -.1, 1.25), bein=((-.25, .1), (.2, -.15)), mund="froh", augen="froh", **MAED); note(-.85, 0, 1.2, .8); note(.85, 0, 1.35, .7, "orange")
@w("自信", 12, 4, 1)
def _(): mensch(0, 0, 0, hemd=R, li=(-.3, -.12, .72), re=(.3, -.12, .72), bein=((-.1, 0), (.1, 0)), mund="schief", **MANN); [stab((k * .3, 0, 1.12), (k * .62, .05, .92), .085, R) for k in (-1, 1)]; [stab((k * .62, .05, .92), (k * .3, -.12, .72), .085, R) for k in (-1, 1)]; funkel(.8, 0, 1.9, .22)
@w("善良", 14, 10, 1)
def _():
    mensch(-.4, 0, 0, rz=30, hemd=R, neig=10, li=(-.1, -.45, .8), re=(.35, -.5, .75), augen="froh", **FRAU)
    with T(.5, -.5, 0, s=.45): kugel(0, .2, .5, .5, "orange", (.8, 1.1, .9)); kugel(0, -.2, 1.15, .42, "orange"); [platte([(-.14, 0), (.14, 0), (0, .35)], .1, "orange", k * .25, -.2, 1.45) for k in (-1, 1)]; [kugel(k * .16, -.58, 1.2, .06, "schwarz") for k in (-1, 1)]; kugel(0, -.62, 1.08, .05, "rosa"); rohr([(.3, .6, .3), (.8, .7, .4), (.9, .6, 1.0)], .1, "orange", weich=True)
    herz(.1, -.1, 2.25, .22)
@w("谦虚", 12, 8, 1)
def _(): mensch(0, 0, 0, hemd=R, neig=10, augen="zu", li=(-.42, -.15, .68), re=(.0, -.42, 1.0), **MANN); platte([(-.5, 0), (.5, 0), (.5, .35), (-.5, .35)], .5, "grau", .95, .1, 0); rot([(0, 0), (.2, 0), (.06, .08), (.06, .2), (.2, .35), (.24, .6), (0, .55)], "gold", .95, .1, .38)
@w("大方", 14, 8, 1)
def _(): mensch(-.6, 0, 0, rz=35, hemd=R, li=(-.2, -.5, .9), re=(.35, -.5, .95), mund="froh", **MANN); [geschenk(-.1 + .25 * i, -.55, .75 + .32 * j, .28, f, "weiss") for i, j, f in ((0, 0, "blau"), (0, 1, "gelb"), (1, .0, "gruen"))]; grau(1.05, .1, 0, rz=-40, s=.9, li=(-.3, -.4, .95), re=(.3, -.4, .95), mund="froh", **JUNGE)
@w("懒", 14, 16)
def _():
    with blass():
        with T(s=(1.55, 1.2, 1.2)): sofa(0, 0, 0, 0, 1)
    with T(-1.17, -.3, 1.14, ry=90): mensch(0, 0, 0, rz=0, hemd=R, s=1.15, augen="zu", mund="o", li=(-.2, -.36, .8), re=(.12, -.44, 1.1), **MANN)
@w("笨", 10, 6, 1)
def _():
    kopf(mund="traurig", brauen="hoch"); text("?", 1.5, R, 0, -.1, 1.75, d=.12)
@w("粗心", 12, 10, 1)
def _():
    mensch(-.45, 0, 0, rz=28, hemd=R, li=(-.3, -.42, 1.05), re=(.3, -.42, 1.05), mund="traurig", augen="unten", brauen="sorge", rx=20, **MANN)
    for x, z, a, von, bis in ((.55, .12, 0, 95, 200), (1.2, .12, 0, -20, 80), (.78, -.22, 0, 205, 262), (1.12, -.26, 0, 275, 335)):
        with T(x, -.55 - z * .5, z + .3, rx=-38):
            zack = [(.1, .06), (-.03, .16)] if von == 95 else [(.02, .0)]; platte(kreis(.5, 14, 0, 0, von, bis) + zack, .07, "weiss", r=.015); rohr([(.46 * math.cos(math.radians(t)), -.045, .46 * math.sin(math.radians(t))) for t in range(von + 3, bis - 2, 6)], .035, "blau")
@w("骄傲", 14, 6, 1)
def _(): mensch(0, 0, 0, hemd=R, augen="zu", mund="schief", li=(-.15, -.36, .98), re=(.15, -.36, .9), neig=-8, **MANN); rot([(.3, 0), (.36, .02), (.4, .3), (.36, .3), (.3, .05)], "gold", 0, .22, 2.0); [stab((.36 * math.cos(a), .22 + .36 * math.sin(a), 2.28), (.42 * math.cos(a), .22 + .42 * math.sin(a), 2.5), .05, "gold", .02) for a in [math.pi / 3 * i for i in range(6)]]
@w("害羞", 12, 4, 1)
def _(): kopf(rx=10, augen="seite", mund="klein", stil="zopf"); [kugel(*auf(k * .55, -.25, .98), .24, "#ff5d5d", (1, .3, .7), rz=k * 33) for k in (-1, 1)]; [stab((-.12 + .24 * i, -1.35, -1.15), (-.03 + .06 * i, -1.35, -.85), .08, "haut") for i in range(2)]
@w("奇怪", 12, 6, 1)
def _(): 
    kopf(stil="", augen="", mund="welle", haut_="#9be07a"); [kugel(*auf(x, z, .98), .24, "weiss", (1, .5, 1)) for x, z in ((-.45, .1), (0, .38), (.45, .1))]; [kugel(*auf(x, z, 1.1), .1, "schwarz", (1, .5, 1)) for x, z in ((-.4, .06), (.05, .38), (.5, .14))]; [(stab((k * .35, 0, .9), (k * .6, 0, 1.5), .05, "gruen"), kugel(k * .6, 0, 1.55, .15, "gelb")) for k in (-1, 1)]
@w("脾气", 12, 6, 1)
def _(): kopf(mund="schrei", brauen="wut", haut_="#ff7a4a", stil="glatze"); [feuer(x, 0, z, s, ("orange", "gelb")) for x, z, s in ((-.5, .7, .9), (.5, .7, .9), (0, .85, 1.3))]
@w("自私", 14, 8, 1)
def _():
    mensch(-.55, 0, 0, hemd=R, li=(-.2, -.42, .95), re=(.25, -.42, 1.0), augen="seite", mund="schief", brauen="wut", **MANN); kugel(-.53, -.55, 1.0, .24, "gruen"); [kugel(-.85 + .32 * i, -.6, .72, .17, "gruen") for i in range(3)]
    grau(.85, .05, 0, li=(-.4, -.45, .9), re=(.4, -.45, .9), mund="traurig", **JUNGE)
@w("小气", 14, 8, 1)
def _():
    mensch(0, 0, 0, hemd=R, li=(-.28, -.45, .85), re=(.28, -.45, .85), augen="seite", mund="gerade", brauen="wut", **MANN)
    rot(rund([(.0, .5), (.3, .52), (.36, .7), (.22, .98), (.1, 1.05), (.18, 1.15)]), "holz", 0, -.6, 0); text("€", .24, "dbraun", 0, -.97, .65, d=.02); schloss(0, -1.02, 1.03, .56)
@w("性格", 12, 6, 1)
def _():
    kopf(stil="", mund="", augen="", nase=False, haut_="grau")
    for i, (x, z, c) in enumerate(((-.42, .42, R), (.42, .42, "gelb"), (-.42, -.4, "gruen"), (.42, -.4, "blau"))): haut(lambda u, v, x=x, z=z: auf(x + (u - .5) * .72, z + (v - .5) * .72, 1.02), c, 14, 14, .05)
    kopf(0, 0, 0, 1.04, stil="", ohren=False, nase=False, haut_=None)
@w("像", 8, 8, 1)
def _():
    [mensch(k * 1.0, 0, 0, hemd=R, stil="igel", haar="orange", wangen=True, s=s) for k, s in ((-1, 1), (1, .85))]; [box(0, -.1, z, .55, .16, .15, "gelb", .05) for z in (.95, 1.25)]
def plus(x, y, z, s, f, minus=False): box(x, y, z, 1.0 * s, .22 * s, .28 * s, f, .06 * s); minus or box(x, y, z, .28 * s, .22 * s, 1.0 * s, f, .06 * s)
@w("优点", 12, 8, 1)
def _(): mensch(-.35, 0, 0, hemd="blau", mund="froh", **MANN); plus(.75, -.3, 1.35, .9, "gruen")
@w("缺点", 12, 8, 1)
def _(): mensch(-.35, 0, 0, hemd="blau", mund="traurig", **MANN); plus(.75, -.3, 1.35, .9, R, True)
@w("样子", 14, 8, 1)
def _():
    box(.72, .3, 1.08, 1.35, .1, 2.3, "gold", .05); box(.72, .24, 1.08, 1.15, .04, 2.1, "#8fc4e6", .02)
    from modell import backen
    with T(.72, .1, 0): backen(lambda: mensch(0, 0, 0, rz=-22, hemd=R, rock=R, **FRAU), Matrix.Diagonal((1, .25, 1, 1)))
    mensch(-.75, .0, 0, rz=60, hemd=R, rock=R, **FRAU)
@w("态度", 12, 8, 1)
def _(): [mensch(x, 0, 0, hemd=f, **k) for x, f, k in ((-.75, "gruen", dict(mund="froh", re=(.5, -.25, 1.4), **MANN)), (.75, R, dict(mund="traurig", brauen="wut", li=(-.15, -.36, .98), re=(.15, -.36, .9), **MANN)))]; plus(-.75, -.1, 2.35, .4, "gruen"); plus(.75, -.1, 2.35, .4, R, True)
@w("内向", 14, 10, 1)
def _():
    mensch(-.95, -.2, 0, hemd=R, sitzt=True, s=.95, li=(-.15, -.42, .85), re=(.15, -.42, .85), augen="zu", mund="klein", **MANN); box(-.95, -.15, .24, .6, .55, .42, "holz"); offenbuch(-.95, -.72, .95, .36, "blau", rx=-58); [grau(x, .7, 0, mund="froh", rock="grau" if t is FRAU else None, **t) for x, t in ((.45, MANN), (1.2, FRAU))]
@w("外向", 12, 8, 1)
def _(): mensch(0, -.35, 0, hemd=R, li=(-.75, -.15, 1.35), re=(.75, -.15, 1.35), mund="froh", augen="froh", **MANN); [grau(x, .5, 0, mund="froh", rock="grau" if t is FRAU else None, **t) for x, t in ((-1.0, FRAU), (1.05, MANN))]
