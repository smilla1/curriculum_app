"""Leben für die übrigen Stücke. Je Stück:
teile   [(Name, Auswahl)] erste passende Auswahl gilt. Auswahl bekommt q mit x, y, z (Mitte im Motiv), m (Material), g (größtes Maß). Rest bleibt im Grundbild. Name "weg" = nie zeigen.
S       diese Teile werfen im Grundbild ihren Schatten (ganze Motive); H = Verdecktes ausschneiden (Teile, die in anderen stecken)
glueh   Materialien, die nachts leuchten: {Name: Farbe}; li = Lampen (x, y, z, Watt, Farbe) im Motiv
leuchte Zahl der Gartenlampen vorn auf der Scholle
Eigene Bauweise steht unten als Funktion mit dem Namen der Wolke. Die Bewegungen dazu stehen in leben.js."""
import math
from insel_motive import *
import insel_leben as L
from insel_leben import gruppe, pkt, punkt
from w_b3berufe import bauhelm, kochmuetze
from w_m2beziehungen import blase_
from runde3 import erdball
from w_m6person import plus
from teile import WORT

WARM, KALT = (1, .74, .4), (.55, .8, 1); FENSTER = "#ffd071"
alles = lambda q: True
aus = lambda *m: (lambda q: q.m in m)


def berufe():
    with gruppe("f0"): mensch(-.85, 0, 0, hemd="orange", hose="orange", **MANN); bauhelm(-.85, 0, 1.8)
    with gruppe("f1"): mensch(0, -.15, 0, hemd="weiss", hose="weiss", **FRAU); plus(0, -.47, .95, .24, "rot")
    with gruppe("f2"): mensch(.85, 0, 0, hemd="weiss", hose="dgrau", **MANN); kochmuetze(.85, 0, 1.92)


def familie():
    from teile import person
    with gruppe("f0"): person(-.42, .1, 0, 8, "blau", "dblau", li=(-.42, -.1, .62), re=(.36, -.16, .6))
    with gruppe("f1"): person(.42, .1, 0, -8, "rot", "rot", lang=True, li=(-.36, -.16, .6), re=(.42, -.1, .62))
    with gruppe("f2"): person(0, -.42, 0, 0, "gelb", "gruen", s=.62)


def zahl():
    for i, (z, f) in enumerate((("1", "rot"), ("2", "gelb"), ("3", "blau"))):
        with gruppe(f"z{i}"): text(z, 1.5, f, -.72 + .72 * i, -.1 * i, .55, rz=(-10, 0, 10)[i], d=.16)


def sprechen():
    with gruppe("k0"): kopf(-.95, 0, 0, .8, rz=30, mund="froh")
    with gruppe("k1"): kopf(.95, 0, 0, .8, rz=-30, stil="lang")
    with gruppe("b0"): blase_(-.75, -.2, 1.3, .85, "hblau", 1)
    with gruppe("b1"): blase_(.8, -.2, 1.45, .85, "weiss")


def uhrzeit():
    zuhr_ = __import__("w_z2zeit").zuhr; zuhr_(0, 0, rand="rot", zeiger=(None, None))
    with gruppe("hh"): stab((0, -.18, 0), (0, -.18, .42), .05, "schwarz")
    with gruppe("mm"): stab((0, -.21, 0), (0, -.21, .64), .038, "schwarz")
    with gruppe("nabe"): kugel(0, -.22, 0, .07, "schwarz")
    for n, p in dict(c=(0, 0), ex=(1, 0), ez=(0, 1)).items(): pkt(n, p[0], -.2, p[1])


def kalender():
    box(0, 0, .85, 1.35, .22, 1.5, "weiss", .06); box(0, -.02, 1.5, 1.4, .26, .36, "rot", .06)
    for i in range(1, 32):
        with gruppe(f"t{i}"): text(str(i), .82, "schwarz", 0, -.13, .72)
    for k in (-.4, .4): ring(k, -.02, 1.72, .1, .035, "stahl", "x")


def weltkarte():
    with T(0, 0, -.9, s=1.3):
        with gruppe("erde"), T(rz=360 * L.P): erdball(0, 0, 0, .95)
        with gruppe("buegel"): ring(0, 0, 0, 1.08, .05, "gold", "y")
        stab((0, 0, -1.05), (0, 0, -1.4), .07, "gold"); zyl(0, 0, -1.42, .5, .1, "dbraun")


def strasse():
    WORT["桥"][0]()
    with gruppe("boot"), T(-.55, -.62, -.31, s=.72): platte([(-.2, .1), (.2, .1), (.13, -.05), (-.13, -.05)], .42, "gelb", r=.03); platte([(-.02, .12), (.02, .12), (.02, .5), (-.02, .5)], .03, "holz", r=.005); platte([(.03, .16), (.24, .16), (.03, .48)], .02, "weiss", r=.005)
    richtung()


def ballsport():
    korbstaender()
    with gruppe("ball"): kugel(0, 0, .75, .25, "orange"); [ring(0, 0, .75, .25, .012, "schwarz", a) for a in "xyz"]
    pkt("c", 0, 0, .15); pkt("ez", 0, 0, 1.15); pkt("vorn", -.9, -1.5, -.9)


def zimmer(): WORT["双层床"][0]()


def richtung(n=1.0): pkt("c", 0, 0, 0); pkt("ex", n, 0, 0)


EIGEN = dict(berufe=["f0", "f1", "f2"], familie=["f0", "f1", "f2"], zahl=["z0", "z1", "z2"], sprechen=["k0", "k1", "b0", "b1"], uhrzeit=["hh", "mm", "nabe"], kalender=[f"t{i}" for i in range(1, 32)], weltkarte=["erde", "buegel"], strasse=["boot"], ballsport=["ball"])
STUECKE = dict(
    weltraum=dict(teile=[("m", alles)], S="m", li=[(-.45, -.3, -1.0, 7, (1, .6, .25)), (.3, -1, .3, 3, KALT)]),
    landschaft=dict(teile=[("schaum", lambda q: q.m == "weiss" and q.z < -.7)], li=[(0, -.6, -.3, 7, (.3, .7, 1)), (0, -.5, .5, 4, (.4, .75, 1))]),
    wetter=dict(teile=[("w0", lambda q: q.m == "weiss" and q.x < 0), ("w1", lambda q: q.m == "weiss")], S="w0 w1", glueh={k: None for k in ("rot", "orange", "gelb", "gruen", "blau", "lila")}, staerke=.35, li=[(0, -.6, -.4, 3, KALT)]),
    pflanzen=dict(teile=[("krone", aus("#ffb3d1", "#ff9cc4", "#ffe3ee", "gelb"))], S="krone", li=[(-.5, -.8, .5, 8, WARM), (.5, -.9, .9, 5, (1, .6, .8))]),
    weltkarte=dict(li=[(-.6, -1.3, -.6, 9, KALT), (.7, -1.3, -1.3, 5, WARM)], bilder=("erde", 60)),
    gefahr=dict(teile=[("m", alles)], S="m", li=[(0, -1.1, 0, 8, WARM)], leuchte=2), hilfe=dict(teile=[("m", alles)], S="m", li=[(-.7, -1.1, .3, 8, WARM)], leuchte=2),
    koerper=dict(teile=[("m", alles)], S="m", li=[(-.5, -1.1, 1, 8, WARM)], leuchte=2), koerperinnen=dict(teile=[("m", alles)], S="m", li=[(-.5, -1.1, 0, 7, (.55, 1, .8))], leuchte=1),
    arzt=dict(glueh={"#a9dcfa": FENSTER, "hblau": FENSTER}, li=[(0, -1.1, .5, 6, WARM), (0, -1, 2.3, 4, (1, .4, .35))]), krankheiten=dict(teile=[("z", aus("hblau"))], li=[(-.9, -.6, 1.2, 8, WARM)], leuchte=1),
    schwangerschaft=dict(teile=[("m", alles)], S="m", li=[(-.6, -1.1, .3, 8, WARM)], leuchte=2), zahnarzt=dict(teile=[("zahn", lambda q: q.x > .6)], S="zahn", li=[(.2, -1.1, 1.4, 9, (.8, .92, 1))], leuchte=1),
    schule=dict(teile=[("fahne", lambda q: q.m == "rot" and q.z > 2.7)], glueh={"#a9dcfa": FENSTER}, li=[(-1, -.6, .7, 4, WARM), (1, -.6, .7, 4, WARM), (0, -.8, .9, 4, WARM)]), uni=dict(teile=[("hut", lambda q: q.z > 1.9 and q.m not in ("weiss", "creme", "hgrau", "beton"))], li=[(-.6, -1.0, .6, 5, WARM), (.6, -1.0, .6, 5, WARM), (0, -.5, 1, 4, WARM)]),
    berufe=dict(S="f0 f1 f2", li=[(-.6, -1.2, 1.2, 7, WARM), (.6, -1.2, 1.2, 7, WARM)], leuchte=1), bewerbung=dict(teile=[("m", alles)], S="m", li=[(-.6, -1.1, .9, 8, WARM), (.7, -1, 1.6, 5, (1, .85, .5))], leuchte=2),
    buero=dict(teile=[("stuhl", lambda q: abs(q.x + .5) < .42 and q.y < -.25 and q.g < 1.2), ("pflanze", lambda q: q.x > .9 and q.y < .85 and q.z < 1.6 and q.g < 1)], S="stuhl pflanze", li=[(-.45, -.15, .95, 3, KALT), (.6, .2, 1.8, 8, WARM)]),
    computer=dict(teile=[("maus", lambda q: q.x > .65 and q.x < 1.2 and q.y < -.4)], S="maus", li=[(-.15, -.3, .5, 7, (.4, .7, 1))], leuchte=1), internet=dict(teile=[(f"i{j}{i}", lambda q, i=i, j=j: q.g < .3 and q.y < -.09 and abs(q.x + .3 - .3 * i) < .1 and abs(q.z - .55 + .33 * j) < .1) for j in range(4) for i in range(3)], glueh={"#a9dcfa": "#8fd0ff"}, staerke=.7, li=[(0, -.8, 0, 6, KALT)]),
    medien=dict(teile=[("frau", lambda q: q.x < 0)], S="frau", li=[(-.6, -1.2, 1.4, 9, WARM)], leuchte=1), post=dict(teile=[("m", alles)], S="m", li=[(-.6, -1.1, .3, 8, WARM)], leuchte=2),
    sprechen=dict(S="k0 k1", li=[(0, -1.1, .3, 9, WARM)], leuchte=2), hotel=dict(teile=[("sterne", lambda q: q.z > 3.02)], glueh={"#fff0b0": FENSTER, "gelb": "#ffd84a"}, li=[(0, -.8, .5, 5, WARM), (0, -.4, 2.9, 4, WARM)]),
    bank=dict(li=[(-.7, -.9, .5, 5, WARM), (.7, -.9, .5, 5, WARM), (0, -.6, 1.1, 5, WARM)]), einkaufen=dict(teile=[(f"o{i}", lambda q, i=i: q.g < .34 and .5 < q.z < 1.5 and q.m not in ("holz", "braun") and i == min(2, max(0, int((q.x + 1.2) / .8)))) for i in range(3)], li=[(-.6, -.7, 1.35, 5, WARM), (.6, -.7, 1.35, 5, WARM)]),
    sehenswertes=dict(glueh={"#ffe9a0": "#ffc860"}, li=[(-.7, -.9, .5, 5, WARM), (0, -.8, 1.6, 4, (1, .5, .3))], leuchte=1),
    auto=dict(teile=[("m", alles)], S="m", glueh={"leucht:#ffe9a0": None}, staerke=2, li=[(1.75, -.3, .45, 6, WARM), (1.75, .35, .45, 6, WARM), (-1.6, -.2, .5, 2, (1, .2, .15)), (0, -1.2, 1.2, 4, WARM)], pk=richtung), fahrzeuge=dict(teile=[("m", alles)], S="m", glueh={"dblau": "#ffdf9a", "#56658f": "#ffdf9a", "leucht:#ffe9a0": None}, li=[(2.1, -.3, .5, 6, WARM), (2.1, .3, .5, 6, WARM), (0, -1.1, 1.3, 5, WARM)], pk=richtung),
    zug=dict(teile=[("m", lambda q: q.z > .22)], S="m", li=[(-.6, -1.2, 1.2, 6, WARM), (2.1, -.1, .6, 7, WARM)], pk=richtung), flugzeug=dict(teile=[("m", alles)], S="m", li=[(.4, -.9, -.3, 6, WARM), (1.8, -.2, 0, 4, (.9, .95, 1))], leuchte=2),
    wohnzimmer=dict(teile=[("m", alles)], S="m", li=[(-.8, -.7, 1.3, 9, WARM)], leuchte=2), kueche=dict(teile=[("topf", lambda q: q.z > 1.6 and q.x > 0 and q.y > .05 and q.m not in ("#2a62ff", "gelb")), ("flammen", lambda q: q.z > 1.59 and q.m != "dgrau")], S="topf", glueh={"#56658f": "#ff9a3c", "#2a62ff": None, "gelb": None, "leucht:#2a62ff": None, "leucht:gelb": None}, li=[(0, -.9, .6, 5, (1, .6, .25)), (-.2, -.3, 1.9, 4, (.5, .6, 1)), (.4, -1.2, 1.4, 4, WARM)]),
    bad=dict(teile=[("ente", lambda q: q.z > .9 and q.m in ("gelb", "orange"))], li=[(-.6, -.9, 1.1, 8, WARM), (.5, -.9, .9, 5, KALT)], leuchte=1), putzen=dict(teile=[("klammern", lambda q: q.m == "holz"), ("s0", lambda q: q.m not in ("braun", "weiss") and q.x < -.35), ("s1", lambda q: q.m not in ("braun", "weiss") and q.x < .5), ("s2", lambda q: q.m not in ("braun", "weiss"))], S="s0 s1 s2", li=[(0, -1.1, 1.2, 9, WARM)], leuchte=2),
    werkstatt=dict(teile=[("hammer", lambda q: q.x < -.3 and q.z > .75 and q.m in ("holz", "stahl") and q.y < -.05), ("schrauber", lambda q: abs(q.x - .1) < .15 and q.z > .7 and q.m in ("gelb", "metall")), ("schluessel", lambda q: q.x > .3 and q.m == "metall"), ("griff", lambda q: q.m == "stahl" and q.g > 1.5)], li=[(0, -1.1, 1.0, 9, WARM)], leuchte=1), garten=dict(li=[(-.5, 0, .9, 6, WARM), (.5, 0, .9, 6, WARM), (0, -1.1, .5, 4, (.8, 1, .6))]),
    beziehungen=dict(teile=[("m", alles)], S="m", li=[(0, -1.1, .9, 8, WARM)], leuchte=2), feste=dict(teile=[("kopf", lambda q: q.x < 0 and q.z > .5 and q.y < .12)], li=[(-.8, -1.3, .8, 8, (1, .6, .3)), (.8, -1, 0, 6, (1, .7, .35))], leuchte=2), familie=dict(S="f0 f1 f2", li=[(0, -1.2, 1.1, 9, WARM)], leuchte=2),
    aussehen=dict(teile=[("m", alles)], S="m", li=[(-.6, -1, .2, 8, WARM)], leuchte=2), gefuehle=dict(teile=[("h1", aus("rosa")), ("h0", alles)], S="h0 h1", glueh={"rot": "#ff2a2a", "rosa": "#ff6ab0"}, staerke=.35, li=[(0, -1, 0, 6, (1, .4, .4))], leuchte=1), persoenlichkeit=dict(teile=[("cape", lambda q: q.m == "gelb" and q.y > .1), ("m", alles)], S="cape m", li=[(-.5, -1.2, 1, 9, WARM)], leuchte=2),
    kleidung=dict(teile=[("m", alles)], S="m", li=[(-.5, -1, .3, 8, WARM)], leuchte=2), accessoires=dict(teile=[("m", alles)], S="m", li=[(-.4, -.9, 1, 8, WARM)], leuchte=2), koerperpflege=dict(teile=[("weg", aus("hblau")), ("ball", lambda q: q.m == "rot" and q.x > .9)], S="ball", li=[(-.5, -1, .3, 7, (1, .6, .8))], leuchte=2),
    fleisch=dict(teile=[("m", alles)], S="m", li=[(0, -1.3, .8, 9, WARM)], leuchte=2), gemuese=dict(teile=[("m", alles)], S="m", li=[(-.5, -1.1, .4, 8, WARM)], leuchte=2), vorraete=dict(teile=[("loeffel", lambda q: q.x > .5)], S="loeffel", li=[(0, -1.2, .4, 9, (1, .75, .3))], leuchte=1), getraenke=dict(teile=[("m", alles)], S="m", li=[(-.5, -1.1, .4, 8, WARM)], leuchte=2),
    kochen=dict(teile=[("weg", lambda q: q.m == "weiss" and q.z > 1.25)], li=[(-.4, -1.1, 1.3, 9, WARM)], leuchte=1), mahlzeiten=dict(teile=[("weg", lambda q: q.m == "weiss" and q.z > .4), ("feuer", lambda q: q.z < -.5 and q.m not in ("gold",)), ("b", lambda q: .1 < q.z < .3 and q.g < .4 and q.m not in ("gold",))], H="b feuer", glueh={"leucht:orange": None, "leucht:gelb": None, "orange": None}, li=[(0, -.7, -1.1, 6, (1, .5, .15)), (0, -1.0, .8, 6, WARM)]),
    restaurant=dict(teile=[("kanne", lambda q: q.z > 1.45 and q.m in ("rot", "gold"))], S="kanne", glueh={"#a9dcfa": FENSTER}, li=[(-.7, -.8, .8, 6, WARM), (.7, -.8, .8, 6, WARM), (0, -.8, 1.7, 3, (1, .4, .3))]),
    zahl=dict(S="z0 z1 z2", li=[(0, -1.2, .8, 9, WARM)], leuchte=2), uhrzeit=dict(li=[(-.3, -1.1, .3, 9, WARM)], leuchte=1), kalender=dict(li=[(-.4, -1.1, 1.0, 9, WARM)], leuchte=1), masse=dict(teile=[("schale", aus("stahl")), ("zeiger", aus("schwarz"))], S="schale", li=[(0, -1.2, .3, 8, WARM)], leuchte=2, pk=lambda: pkt("c", 0, -.68, -.52)),
    ballsport=dict(teile=[("netz", lambda q: q.y < .45 and q.m in ("rot", "weiss") and q.g < 1.2)], S="netz", li=[(-.5, -1, 1, 9, (.9, .95, 1)), (.4, -.8, -.8, 5, WARM)], leuchte=1), schlaeger=dict(teile=[("ball", aus("orange"))], li=[(0, -.6, 2.0, 10, (.9, .95, 1))], leuchte=1, pk=lambda: (pkt("a", -1.15, -.35, .93), pkt("b", 1.15, .35, .93), pkt("ho", -1.15, -.35, 1.93))),
    wassersport=dict(teile=[("surfer", lambda q: q.m not in ("#2f8fe0", "#e8f2fb")), ("schaum", aus("#e8f2fb"))], S="surfer", glueh={"#2f8fe0": "#1f7be0"}, staerke=.25, li=[(0, -1.1, .6, 7, KALT)], leuchte=1), wintersport=dict(teile=[("ski", lambda q: abs(q.x + .1) < .6 and q.y < -.3 and q.g < 1 and q.m not in ("weiss", "gruen", "dgruen", "braun"))], S="ski", li=[(-.4, -1.1, .8, 7, WARM), (.6, -.8, 1, 5, KALT)], leuchte=1),
    fitness=dict(teile=[("m", alles)], S="m", li=[(0, -1.2, .8, 9, WARM)], leuchte=1), musik=dict(teile=[("m", alles)], S="m", li=[(-.3, -1.2, 1.7, 10, WARM)], leuchte=2), kino=dict(teile=[("m", alles)], S="m", li=[(-.5, -1.3, .4, 8, WARM)], leuchte=2), kunst=dict(teile=[("pinsel", lambda q: q.x > .8 and q.y < -.5 and q.m in ("holz", "metall", "rot"))], S="pinsel", li=[(-.3, -.9, 1.0, 9, WARM)], leuchte=1),
    ferien=dict(teile=[("m", lambda q: q.m != "dgrau")], S="m", glueh={"rot": "#ff5a2a", "#ff8488": "#ff8a4a"}, staerke=.3, li=[(0, -.2, -.1, 9, WARM), (0, -1.4, -.3, 5, WARM)]), zimmer=dict(teile=[("k1", lambda q: q.z > 1.7 and q.m in ("weiss", "creme") and q.g < 1), ("k0", lambda q: q.z < 1.3 and q.m in ("weiss", "creme") and q.g < 1)], H="k0 k1", li=[(-.4, -1.0, 1.5, 6, WARM), (-.2, -.3, 1.4, 4, WARM)], leuchte=1),
    strasse=dict(li=[(-.9, -.9, .6, 5, WARM), (.9, -.9, .6, 5, WARM), (0, -.7, 0, 4, KALT)]),
)
