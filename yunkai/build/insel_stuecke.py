"""Leben für die übrigen Stücke. Je Stück:
teile   [(Name, Auswahl)] erste passende Auswahl gilt. Auswahl bekommt q mit x, y, z (Mitte im Motiv), m (Material), g (größtes Maß). Rest bleibt im Grundbild. Name "weg" = nie zeigen.
S       diese Teile werfen im Grundbild ihren Schatten (ganze Motive); H = Verdecktes ausschneiden (Teile, die in anderen stecken)
glueh   Materialien, die nachts leuchten: {Name: Farbe}; li = Lampen (x, y, z, Watt, Farbe) im Motiv
leuchte Zahl der Gartenlampen vorn auf der Scholle
netze   diese Teile werden echte 3D-Netze (drehen, wehen, abschneiden), leben.js beleuchtet sie mit Kugelbildern; ihr Schatten am Boden nur mit S; maske = was sie verdeckt, gew = Gewicht 0 bis 1 je Punkt fürs Verformen
fein    Höchstzahl der Dreiecke je Teil, sonst 3200
hoch    um so viel angehoben wirft das Teil seinen Schatten ins Grundbild: weicher Schatten statt schwarzem Fleck unter Hüpfendem
passung Faktor auf die eingepasste Größe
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
import bpy, contextlib

WARM, KALT = (1, .74, .4), (.55, .8, 1); FENSTER = "#ffd071"
alles = lambda q: True
aus = lambda *m: (lambda q: q.m in m)


@contextlib.contextmanager
def frei(name):
    """Zusatzteil, das leben.js selbst setzt: zählt nicht für die Größe des Stücks und fehlt im Grundbild."""
    vor = set(bpy.data.objects)
    with gruppe(name): yield
    for q in set(bpy.data.objects) - vor: q["frei"] = 1


def berufe():
    mensch(-.85, 0, 0, hemd="orange", hose="orange", li=(-.68, -.1, 1.72), **MANN); bauhelm(-.85, 0, 1.8)
    mensch(0, -.15, 0, hemd="weiss", hose="weiss", **FRAU); plus(0, -.47, .95, .24, "rot")
    mensch(.85, 0, 0, hemd="weiss", hose="dgrau", re=(.68, -.1, 1.72), **MANN); kochmuetze(.85, 0, 1.92)


ARM = lambda q: q.x > .5 and q.z > .74  # erhobener Unterarm des Skeletts


def koerperinnen():
    """Skelett, ein Arm ist erhoben und winkt."""
    from mathutils import Matrix, Vector
    WORT["骨骼"][0](); bpy.context.view_layer.update(); M = L.STAPEL[-1]; inv = M.inverted()
    um = lambda p, w: Matrix.Translation(p) @ Matrix.Rotation(math.radians(w), 4, "Y") @ Matrix.Translation(-p); schulter, ellbogen = Vector((.455, 0, .7)), Vector((.585, 0, .17))
    for q in list(bpy.data.objects):
        e = [inv @ q.matrix_world @ Vector(b) for b in q.bound_box]; x, z = (sum(p[k] for p in e) / 8 for k in (0, 2))
        if x < .4 or z < -.65: continue
        d = um(schulter, -62) @ (um(ellbogen, -104) if z < .15 else Matrix()); q.matrix_world = M @ d @ inv @ q.matrix_world


def bad():
    WORT["浴缸"][0]()
    with frei("blase"): kugel(0, 0, 0, .16, "#cfeeff")


def fahrzeuge():
    WORT["公共汽车"][0](); box(1.38, -.59, .95, .4, .06, 1.08, "#24304a", .02); richtung()


def ferien():
    WORT["帐篷"][0]()
    with frei("kopf"): kopf(0, 0, 0, .33, mund="froh")


def kueche():
    from teile import feuer
    WORT["炉子"][0]()
    with frei("flamme"): feuer(0, 0, 0, .24, ("#2a62ff", "gelb"))
    pkt("fl", 0, 0, 0)
    for k, (x, y) in enumerate(((-.37, .3), (-.37, -.28), (.37, -.28))):
        for i in range(8): a = math.pi * i / 4; pkt(f"f{k}{i}", x + .2 * math.cos(a), y + .2 * math.sin(a), 1.6)


def musik():
    WORT["钢琴"][0]()
    with frei("tw"): box(0, -.17, 0, .125, .34, .07, "weiss", .012)
    with frei("ts"): box(0, -.1, 0, .075, .21, .07, "schwarz", .012)


def post():
    briefkasten()
    with frei("brief"): box(0, 0, 0, .85, .54, .035, "weiss", .012); platte([(-.4, .25), (0, -.03), (.4, .25)], .02, "hgrau", 0, 0, .022, rx=0, r=.008); kugel(0, 0, .035, .065, "rot", (1, 1, .4))


def schule():
    from teile import tuch
    WORT["学校"][0]()
    with frei("fahne"): tuch(lambda u, v: (.03 + .62 * u, .3, 2.76 + .36 * v), "rot", 30, 8, .02)


def wohnzimmer():
    from w_y5tiere import hund_
    WORT["沙发"][0]()
    with frei("hund"): hund_(s=.34)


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


EIGEN = dict(familie=["f0", "f1", "f2"], zahl=["z0", "z1", "z2"], sprechen=["k0", "k1", "b0", "b1"], uhrzeit=["hh", "mm", "nabe"], kalender=[f"t{i}" for i in range(1, 32)], weltkarte=["erde", "buegel"], strasse=["boot"], ballsport=["ball"])
STUECKE = dict(
    weltraum=dict(teile=[("m", alles)], S="m", li=[(-.45, -.3, -1.0, 7, (1, .6, .25)), (.3, -1, .3, 3, KALT)]),
    landschaft=dict(teile=[(f"c{i}", lambda q, i=i: q.m == "weiss" and q.z < -.7 and i == min(range(4), key=lambda k: abs(q.x - (-.4, -.15, .12, .38)[k]))) for i in range(4)], li=[(0, -.6, -.3, 7, (.3, .7, 1)), (0, -.5, .5, 4, (.4, .75, 1))]),
    wetter=dict(teile=[("w0", lambda q: q.m == "weiss" and q.x < 0), ("w1", lambda q: q.m == "weiss")], S="w0 w1", glueh={k: None for k in ("rot", "orange", "gelb", "gruen", "blau", "lila")}, staerke=.35, li=[(0, -.6, -.4, 3, KALT)]),
    pflanzen=dict(teile=[("krone", aus("#ffb3d1", "#ff9cc4", "#ffe3ee", "gelb"))], S="krone", li=[(-.5, -.8, .5, 8, WARM), (.5, -.9, .9, 5, (1, .6, .8))]),
    weltkarte=dict(li=[(-.6, -1.3, -.6, 9, KALT), (.7, -1.3, -1.3, 5, WARM)], netze="erde"),
    gefahr=dict(fein=7000, teile=[("m", alles)], netze="m", li=[(0, -1.1, 0, 8, WARM)], leuchte=2), hilfe=dict(li=[(-.7, -1.1, .3, 8, WARM)], leuchte=2, pk=lambda: (pkt("l", -.68, 0, .2), pkt("v", 0, -.72, .1), pkt("bl", -1.35, -.1, -1.08), pkt("bv", -.05, -1.45, -1.08))),
    koerper=dict(li=[(-.5, -1.1, 1, 8, WARM)], leuchte=2), koerperinnen=dict(teile=[("arm", lambda q: ARM(q))], netze="arm", li=[(-.5, -1.1, 0, 7, (.55, 1, .8))], leuchte=1, passung=1.04),
    arzt=dict(teile=[("weg", lambda q: q.z > 2.7 and q.m == "weiss"), ("kreuz", lambda q: q.z > 2.7 and q.m == "rot")], netze="kreuz", glueh={"#a9dcfa": FENSTER, "hblau": FENSTER}, li=[(0, -1.1, .5, 6, WARM), (0, -1, 2.3, 4, (1, .4, .35))]), krankheiten=dict(teile=[("z", lambda q: q.m == "hblau" and q.x > .5), ("weg", aus("hblau"))], li=[(-.9, -.6, 1.2, 8, WARM)], leuchte=1, pk=lambda: pkt("mund", -.05, .4, .62)),
    schwangerschaft=dict(teile=[("m", alles)], S="m", li=[(-.6, -1.1, .3, 8, WARM)], leuchte=2), zahnarzt=dict(teile=[("zahn", lambda q: q.x > .6)], S="zahn", li=[(.2, -1.1, 1.4, 9, (.8, .92, 1))], leuchte=1),
    schule=dict(teile=[("weg", lambda q: q.m == "rot" and q.z > 2.7), ("fahne", None)], netze="fahne", gew=dict(fahne=lambda x, y, z: max(0, min(1, (x - .03) / .62))), glueh={"#a9dcfa": FENSTER}, li=[(-1, -.6, .7, 4, WARM), (1, -.6, .7, 4, WARM), (0, -.8, .9, 4, WARM)]), uni=dict(teile=[("hut", lambda q: q.z > 1.9 and q.m not in ("weiss", "creme", "hgrau", "beton"))], li=[(-.6, -1.0, .6, 5, WARM), (.6, -1.0, .6, 5, WARM), (0, -.5, 1, 4, WARM)]),
    berufe=dict(teile=[("a0", lambda q: q.x < -1.13 and q.z > .95 and q.g < 1.1 and (q.m != "haut" or q.x < -1.4)), ("a1", lambda q: q.x > 1.13 and q.z > .95 and q.g < 1.1 and (q.m != "haut" or q.x > 1.4))], netze="a0 a1", maske=lambda q: q.g > .6 and abs(q.x) > .5, passung=1.08, li=[(-.6, -1.2, 1.2, 7, WARM), (.6, -1.2, 1.2, 7, WARM)], leuchte=1), bewerbung=dict(hoch=.16, teile=[("m", lambda q: q.m != "dbraun")], S="m", li=[(-.6, -1.1, .9, 8, WARM), (.7, -1, 1.6, 5, (1, .85, .5))], leuchte=2),
    buero=dict(teile=[("stuhl", lambda q: abs(q.x + .5) < .42 and q.y < -.25 and q.g < 1.2), ("pflanze", lambda q: q.x > .9 and q.y < .85 and q.z < 1.6 and q.g < 1)], S="stuhl pflanze", netze="stuhl", li=[(-.45, -.15, .95, 3, KALT), (.6, .2, 1.8, 8, WARM)]),
    computer=dict(teile=[("maus", lambda q: q.x > .65 and q.x < 1.2 and q.y < -.4), ("kabel", lambda q: q.g < .6 and q.m == "dgrau" and q.x > .8 and q.x < 1.1)], netze="maus kabel", gew=dict(kabel=lambda x, y, z: max(0, min(1, (-.17 - y) / .38)) ** 1.6), li=[(-.15, -.3, .5, 7, (.4, .7, 1))], leuchte=1), internet=dict(teile=[(f"i{j}{i}", lambda q, i=i, j=j: q.g < .3 and q.y < -.09 and abs(q.x + .3 - .3 * i) < .1 and abs(q.z - .55 + .33 * j) < .1) for j in range(4) for i in range(3)], glueh={"#a9dcfa": "#8fd0ff"}, staerke=.7, li=[(0, -.8, 0, 6, KALT)]),
    medien=dict(teile=[("licht", aus("leucht:rot"))], li=[(-.6, -1.2, 1.4, 9, WARM)], leuchte=1), post=dict(teile=[("weg", lambda q: q.m in ("weiss", "hgrau", "rot")), ("brief", None)], netze="brief", maske=aus("blau"), li=[(-.6, -1.1, .3, 8, WARM)], leuchte=2),
    sprechen=dict(S="k0 k1", li=[(0, -1.1, .3, 9, WARM)], leuchte=2, pk=lambda: pkt("hoch", -.75, -.2, 2.3)), hotel=dict(teile=[(f"s{i}", lambda q, i=i: q.z > 3.02 and abs(q.x + .45 - .3 * i) < .1) for i in range(4)], glueh={"#fff0b0": FENSTER, "gelb": "#ffd84a"}, li=[(0, -.8, .5, 5, WARM), (0, -.4, 2.9, 4, WARM)]),
    bank=dict(li=[(-.7, -.9, .5, 5, WARM), (.7, -.9, .5, 5, WARM), (0, -.6, 1.1, 5, WARM)]), einkaufen=dict(teile=[(f"o{i}", lambda q, i=i: q.g < .34 and .5 < q.z < 1.5 and q.m not in ("holz", "braun") and i == min(2, max(0, int((q.x + 1.2) / .8)))) for i in range(3)], li=[(-.6, -.7, 1.35, 5, WARM), (.6, -.7, 1.35, 5, WARM)]),
    sehenswertes=dict(glueh={"#ffe9a0": "#ffc860"}, li=[(-.7, -.9, .5, 5, WARM), (0, -.8, 1.6, 4, (1, .5, .3))], leuchte=1),
    auto=dict(teile=[("m", alles)], S="m", glueh={"leucht:#ffe9a0": None}, staerke=2, li=[(1.75, -.3, .45, 6, WARM), (1.75, .35, .45, 6, WARM), (-1.6, -.2, .5, 2, (1, .2, .15)), (0, -1.2, 1.2, 4, WARM)], pk=richtung), fahrzeuge=dict(teile=[("tuer", lambda q: q.m == "#a9dcfa" and q.y < -.4), ("m", alles)], S="tuer m", glueh={"dblau": "#ffdf9a", "#56658f": "#ffdf9a", "leucht:#ffe9a0": None}, li=[(2.1, -.3, .5, 6, WARM), (2.1, .3, .5, 6, WARM), (0, -1.1, 1.3, 5, WARM)], pk=richtung),
    zug=dict(fein=7000, teile=[("m", lambda q: q.z > .22)], netze="m", li=[(-.6, -1.2, 1.2, 6, WARM), (2.1, -.1, .6, 7, WARM)], pk=richtung), flugzeug=dict(teile=[("m", alles)], S="m", li=[(.4, -.9, -.3, 6, WARM), (1.8, -.2, 0, 4, (.9, .95, 1))], leuchte=2),
    wohnzimmer=dict(fein=4500, teile=[("hund", None)], netze="hund", maske=alles, gew=dict(hund=lambda x, y, z: max(0, min(1, (-.21 - x) / .2))), li=[(-.8, -.7, 1.3, 9, WARM)], leuchte=2), kueche=dict(teile=[("deckel", lambda q: q.z > 2.04 and q.x > 0), ("weg", lambda q: q.z > 1.6 and q.m in ("leucht:#2a62ff", "leucht:gelb") and abs(q.x) + abs(q.y) > 0), ("flamme", None)], glueh={"#56658f": "#ff9a3c", "leucht:#2a62ff": None, "leucht:gelb": None}, li=[(0, -.9, .6, 5, (1, .6, .25)), (-.2, -.3, 1.9, 4, (.5, .6, 1)), (.4, -1.2, 1.4, 4, WARM)]),
    bad=dict(teile=[("weg", lambda q: q.z > .77 and q.m in ("weiss", "#cfeeff") and q.g < .5), ("ente", lambda q: q.z > .9 and q.m in ("gelb", "orange")), ("blase", None)], netze="ente blase", maske=lambda q: q.g > 1.5, li=[(-.6, -.9, 1.1, 8, WARM), (.5, -.9, .9, 5, KALT)], leuchte=1), putzen=dict(teile=[("klammern", lambda q: q.m == "holz"), ("s0", lambda q: q.m not in ("braun", "weiss") and q.x < -.35), ("s1", lambda q: q.m not in ("braun", "weiss") and q.x < .5), ("s2", lambda q: q.m not in ("braun", "weiss"))], S="s0 s1 s2", netze="s0 s1 s2", li=[(0, -1.1, 1.2, 9, WARM)], leuchte=2),
    werkstatt=dict(teile=[("hammer", lambda q: q.x < -.3 and q.z > .75 and q.m in ("holz", "stahl") and q.y < -.05), ("schrauber", lambda q: abs(q.x - .1) < .15 and q.z > .7 and q.m in ("gelb", "metall")), ("schluessel", lambda q: q.x > .3 and q.m == "metall")], netze="hammer schrauber schluessel", maske=lambda q: q.m == "rot" or q.m == "stahl" and q.g > 1.5, li=[(0, -1.1, 1.0, 9, WARM)], leuchte=1), garten=dict(li=[(-.5, 0, .9, 6, WARM), (.5, 0, .9, 6, WARM), (0, -1.1, .5, 4, (.8, 1, .6))]),
    beziehungen=dict(teile=[("m", alles)], S="m", li=[(0, -1.1, .9, 8, WARM)], leuchte=2), feste=dict(teile=[("kopf", lambda q: q.x < 0 and q.z > .5 and q.y < .12)], li=[(-.8, -1.3, .8, 8, (1, .6, .3)), (.8, -1, 0, 6, (1, .7, .35))], leuchte=2), familie=dict(S="f0 f1 f2", li=[(0, -1.2, 1.1, 9, WARM)], leuchte=2),
    aussehen=dict(fein=5000, teile=[("m", alles)], S="m", netze="m", li=[(-.6, -1, .2, 8, WARM)], leuchte=2), gefuehle=dict(teile=[("h1", aus("rosa")), ("h0", alles)], S="h0 h1", glueh={"rot": "#ff2a2a", "rosa": "#ff6ab0"}, staerke=.35, li=[(0, -1, 0, 6, (1, .4, .4))], leuchte=1), persoenlichkeit=dict(teile=[("cape", lambda q: q.m == "gelb" and q.y > .1), ("m", alles)], S="cape m", netze="cape", gew=dict(cape=lambda x, y, z: max(0, min(1, (1.2 - z) / 1.05))), li=[(-.5, -1.2, 1, 9, WARM)], leuchte=2),
    kleidung=dict(fein=9000, teile=[("m", alles)], netze="m", li=[(-.5, -1, .3, 8, WARM)], leuchte=2), accessoires=dict(teile=[("m", alles)], S="m", netze="m", li=[(-.4, -.9, 1, 8, WARM)], leuchte=2), koerperpflege=dict(teile=[("weg", aus("hblau")), ("ball", lambda q: q.m == "rot" and q.x > .9)], S="ball", li=[(-.5, -1, .3, 7, (1, .6, .8))], leuchte=2, pk=lambda: (pkt("ball", .84, 0, .37), pkt("duese", -.27, 0, .57))),
    fleisch=dict(teile=[(n, lambda q, a=a, b=b: a < q.x < b and q.z > 1.05 and q.g < .6) for n, a, b in (("s0", -1.4, -1.08), ("s1", -1.08, -.8), ("s2", .8, 1.08), ("s3", 1.08, 1.4))], netze="s0 s1 s2 s3", li=[(0, -1.3, .8, 9, WARM)], leuchte=2), gemuese=dict(teile=[("m", alles)], S="m", li=[(-.5, -1.1, .4, 8, WARM)], leuchte=2), vorraete=dict(teile=[("loeffel", lambda q: q.x > .5)], S="loeffel", li=[(0, -1.2, .4, 9, (1, .75, .3))], leuchte=1), getraenke=dict(hoch=.16, teile=[("m", alles)], S="m", li=[(-.5, -1.1, .4, 8, WARM)], leuchte=2),
    kochen=dict(teile=[("weg", lambda q: q.m == "weiss" and q.z > 1.25)], li=[(-.4, -1.1, 1.3, 9, WARM)], leuchte=1), mahlzeiten=dict(teile=[("weg", lambda q: q.m == "weiss" and q.z > .4), ("feuer", lambda q: q.z < -.5 and q.m not in ("gold",)), ("b", lambda q: .1 < q.z < .3 and q.g < .4 and q.m not in ("gold",))], H="b feuer", glueh={"leucht:orange": None, "leucht:gelb": None, "orange": None}, li=[(0, -.7, -1.1, 6, (1, .5, .15)), (0, -1.0, .8, 6, WARM)]),
    restaurant=dict(teile=[("kanne", lambda q: q.z > 1.45 and q.m in ("rot", "gold"))], S="kanne", glueh={"#a9dcfa": FENSTER}, li=[(-.7, -.8, .8, 6, WARM), (.7, -.8, .8, 6, WARM), (0, -.8, 1.7, 3, (1, .4, .3))]),
    zahl=dict(S="z0 z1 z2", li=[(0, -1.2, .8, 9, WARM)], leuchte=2), uhrzeit=dict(li=[(-.3, -1.1, .3, 9, WARM)], leuchte=1), kalender=dict(li=[(-.4, -1.1, 1.0, 9, WARM)], leuchte=1), masse=dict(teile=[("schale", aus("stahl")), ("zeiger", aus("schwarz"))], S="schale", li=[(0, -1.2, .3, 8, WARM)], leuchte=2, pk=lambda: pkt("c", 0, -.68, -.52)),
    ballsport=dict(teile=[("netz", lambda q: q.y < .45 and q.m in ("rot", "weiss") and q.g < 1.2)], S="netz", li=[(-.5, -1, 1, 9, (.9, .95, 1)), (.4, -.8, -.8, 5, WARM)], leuchte=1), schlaeger=dict(teile=[("ball", aus("orange"))], li=[(0, -.6, 2.0, 10, (.9, .95, 1))], leuchte=1, pk=lambda: (pkt("a", -1.15, -.35, .93), pkt("b", 1.15, .35, .93), pkt("ho", -1.15, -.35, 1.93))),
    wassersport=dict(teile=[("surfer", lambda q: q.m not in ("#2f8fe0", "#e8f2fb")), ("schaum", aus("#e8f2fb"))], glueh={"#2f8fe0": "#1f7be0"}, staerke=.25, li=[(0, -1.1, .6, 7, KALT)], leuchte=1, pk=lambda: (pkt("c", -.38, .2, .58), pkt("ex", .29, .2, 1.32))), wintersport=dict(teile=[("ski", lambda q: abs(q.x + .1) < .6 and q.y < -.3 and q.g < 1 and q.m not in ("weiss", "gruen", "dgruen", "braun"))], S="ski", li=[(-.4, -1.1, .8, 7, WARM), (.6, -.8, 1, 5, KALT)], leuchte=1),
    fitness=dict(teile=[("m", alles)], S="m", li=[(0, -1.2, .8, 9, WARM)], leuchte=1), musik=dict(teile=[("tw", None), ("ts", None), ("weg", lambda q: abs(q.y + .75) < .06 and q.g < .4 and q.z > .97)], netze="tw ts", maske=lambda q: q.m == "schwarz" and q.y < -.6 and q.g > 1.5, li=[(-.3, -1.2, 1.7, 10, WARM)], leuchte=2), kino=dict(teile=[("m", alles)], S="m", li=[(-.5, -1.3, .4, 8, WARM)], leuchte=2), kunst=dict(teile=[("pinsel", lambda q: q.x > .8 and q.y < -.5 and q.m in ("holz", "metall", "rot"))], li=[(-.3, -.9, 1.0, 9, WARM)], leuchte=1, pk=lambda: (pkt("spitze", .79, -.55, -.75), pkt("c", -.15, .0, .2), pkt("ex", .85, .0, .2), pkt("ez", -.15, .0, 1.2))),
    ferien=dict(teile=[("kopf", None)], netze="kopf", maske=lambda q: q.m in ("rot", "#ff8488", "#c9303a"), glueh={"rot": "#ff5a2a", "#ff8488": "#ff8a4a"}, staerke=.3, li=[(0, -.2, -.1, 9, WARM), (0, -1.4, -.3, 5, WARM)]), zimmer=dict(li=[(-.4, -1.0, 1.5, 6, WARM), (-.2, -.3, 1.4, 4, WARM)], leuchte=1),
    strasse=dict(li=[(-.9, -.9, .6, 5, WARM), (.9, -.9, .6, 5, WARM), (0, -.7, 0, 4, KALT)]),
)
