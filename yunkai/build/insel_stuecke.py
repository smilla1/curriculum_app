"""Leben für die übrigen Stücke. Je Stück:
teile   [(Name, Auswahl)] erste passende Auswahl gilt. Auswahl bekommt q mit x, y, z (Mitte im Motiv), m (Material), g (größtes Maß). Rest bleibt im Grundbild. Name "weg" = nie zeigen.
S       diese Teile werfen im Grundbild ihren Schatten (ganze Motive); H = Verdecktes ausschneiden (Teile, die in anderen stecken)
glueh   Materialien, die nachts leuchten: {Name: Farbe}; li = Lampen (x, y, z, Watt, Farbe) im Motiv
leuchte Zahl der Gartenlampen vorn auf der Scholle
netze   diese Teile werden echte 3D-Netze (drehen, wehen, abschneiden), leben.js beleuchtet sie mit Kugelbildern; ihr Schatten am Boden nur mit S; maske = was sie verdeckt, gew = Gewicht 0 bis 1 je Punkt fürs Verformen
fein    Höchstzahl der Dreiecke je Teil, sonst 3200
hoch    um so viel angehoben wirft das Teil seinen Schatten ins Grundbild: weicher Schatten statt schwarzem Fleck unter Hüpfendem
fenster (Auswahl der Materialien, Farbe): leuchtende Kopien der Scheiben als Teil "lf", leben.js blendet sie nachts ein; durch = Teile, die "lf" nicht verdecken
matt    diese Materialien ohne Glanzlicht (sonst wandert der Glanz beim Drehen über das Netz)
pkt("q…") = Lampe, leben.js gibt ihr nachts einen Schein
randlos Nachtlicht der Teile ohne Schein darum, für Teile, die an andere Flächen grenzen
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
from teile import WORT, bluete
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


def koerperinnen():
    """Skelett, der rechte Arm hängt, der linke ist ein gerades Stück, leben.js streckt ihn nach vorn und winkt aus der Schulter (rechts und links vom Betrachter aus)."""
    from mathutils import Matrix, Vector
    WORT["骨骼"][0](); bpy.context.view_layer.update(); M = L.STAPEL[-1]; inv = M.inverted(); S = Vector((.455, 0, .7)); haengt = M @ Matrix.Translation(S) @ Matrix.Rotation(math.radians(11), 4, "Y") @ Matrix.Translation(-S) @ inv
    for q in list(bpy.data.objects):
        if q.type not in ("MESH", "CURVE"): continue
        e = [inv @ q.matrix_world @ Vector(b) for b in q.bound_box]; x, z = (sum(p[k] for p in e) / 8 for k in (0, 2))
        if abs(x) < .4 or z < -.65: continue
        if x < 0: q["g"] = "arm"
        else: q.matrix_world = haengt @ q.matrix_world


def bad():
    WORT["浴缸"][0]()
    with frei("blase"): kugel(0, 0, 0, .16, "#cfeeff")


def fahrzeuge():
    WORT["公共汽车"][0](); box(1.38, -.59, .95, .4, .06, 1.08, "#24304a", .02); [box(x, 0, 1.38, .08, 1.23, .57, "rot", .01) for x in (-.7, 0, .7)]; richtung()


def ferien():
    WORT["帐篷"][0]()
    with frei("kopf"): kopf(0, 0, 0, .33, mund="froh")
    with gruppe("zu"), T(0, 0, -.6, s=1.1):  # Klappe mit Reißverschluss, nur nachts
        platte([(-.47, .01), (.47, .01), (.16, .75), (0, 1.27), (-.16, .75)], .03, "#ff8488", 0, -.875, 0, r=.005)
        stab((0, -.9, .03), (0, -.9, 1.08), .014, "weiss"); kugel(0, -.915, .1, .035, "gold", (.8, .8, 1.5))


def kueche():
    from teile import feuer
    WORT["炉子"][0]()
    with frei("lf"):  # Licht im Backofen, darin ein Blech mit Brot
        box(0, -.665, .56, .88, .02, .4, "leucht:#ff9f2e", .008); [box(0, -.68, z, .88, .02, .018, "#8a4a1c", .003) for z in (.46, .62)]; platte([(-.2, 0), (.2, 0), (.19, .07), (.1, .12), (-.1, .12), (-.19, .07)], .02, "#b5651f", 0, -.685, .47, r=.008)
    with frei("flamme"): feuer(0, 0, 0, .24, ("#2a62ff", "gelb"))
    pkt("fl", 0, 0, 0)
    for k, (x, y) in enumerate(((-.37, .3), (-.37, -.28), (.37, -.28))):
        for i in range(8): a = math.pi * i / 4; pkt(f"f{k}{i}", x + .2 * math.cos(a), y + .2 * math.sin(a), 1.6)


def musik():
    WORT["钢琴"][0]()
    x, y = .93, -.52  # Kerzenhalter neben den Tasten, die Flamme brennt nachts
    rot(rund([(0, 1.11), (.1, 1.115), (.09, 1.15), (.035, 1.18), (.03, 1.3), (.085, 1.34), (.085, 1.37), (0, 1.37)], 4), "gold", x, y); stab((x, y, 1.38), (x, y, 1.62), .05, "creme"); stab((x, y, 1.66), (x, y, 1.72), .009, "dgrau"); pkt("docht", x, y, 1.69); pkt("fl", 0, 0, 0); punkt(x - .05, y - .5, 1.85, 4, (1, .62, .28), .05)
    with frei("flamme"): __import__("teile").feuer(0, 0, 0, .36, ("#ff9a2a", "#ffe88a"))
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
    f, d = "#c98a4b", "#8a5a2f"  # zusammengerollt, Kopf auf den Pfoten
    with frei("schlaf"):
        kugel(.08, .05, .13, .3, f, (1.15, .88, .58)); kugel(.29, -.1, .11, .15, f, (1, 1, .85)); kugel(-.12, -.24, .17, .155, f, (1.05, 1, .88)); stab((-.2, -.31, .13), (-.29, -.38, .1), .078, f, .066); kugel(-.335, -.41, .125, .034, "schwarz")
        kugel(.0, -.34, .15, .085, d, (.7, .55, 1.25), ry=-25); kugel(-.17, -.1, .21, .085, d, (.9, .6, 1.1), rx=-50); rohr([(-.16, -.375, .19), (-.125, -.395, .175), (-.09, -.385, .195)], .012, "schwarz", weich=True); rohr([(-.265, -.28, .215), (-.245, -.31, .215), (-.215, -.325, .225)], .012, "schwarz", weich=True)
        rohr([(.4, .05, .08), (.44, -.16, .06), (.28, -.32, .055), (.08, -.36, .05)], .045, f, weich=True); [stab((-.02, -.27 - .05 * k, .05), (-.2, -.33 - .07 * k, .04), .048, f) for k in (0, 1)]; ring(-.02, -.17, .17, .135, .024, "rot", "x", rz=40)


def schlaefrig(**k):
    from teile import person
    vor = set(bpy.data.objects); person(0, 0, 0, 0, "gelb", "gruen", **k); bpy.context.view_layer.update(); M = L.STAPEL[-1].inverted()
    for o in set(bpy.data.objects) - vor:  # ohne offene Augen und Mund
        if o.data.materials[0].name in ("schwarz", "dbraun") and 1.4 < (M @ o.matrix_world.translation).z < 1.64: bpy.data.objects.remove(o)


def einkaufen():
    from teile import tuch
    WORT["市场"][0]()
    with frei("tuch"):  # Nachtvorhang, führt die Streifen des Dachs fort
        for i in range(9): tuch(lambda u, v, i=i: ((x := -1.35 + .3 * (i + u)), -.66 - .035 * math.cos(x * 2 * math.pi / .3) * (.35 + .65 * v), 1.74 - 1.62 * v), "rot" if i % 2 else "weiss", 12, 10, .025)


def landschaft():
    """Wasserfall wie im Symbol, aber zwischen kantigen Felsen statt Quadern."""
    import random, bmesh
    from w_p4winter import tanne
    from teile import baum
    from werkzeug import netz, fertig
    vor = set(bpy.data.objects); WORT["瀑布"][0](); bpy.context.view_layer.update(); q = random.Random(11)
    for o in set(bpy.data.objects) - vor:
        e = [o.matrix_world @ __import__("mathutils").Vector(b) for b in o.bound_box]; lang = max(p.z for p in e) - min(p.z for p in e) > 1
        if o.data.materials[0].name in ("#8d95a8", "#7c8498", "#6cc04a", "#5fb8f5") or o.data.materials[0].name == "weiss" and lang: bpy.data.objects.remove(o)
    L_haut = __import__("teile").tuch; L_haut(lambda u, v: ((u - .5) * .92, .55 - .62 * min(1, v * 3.2) - .012 * math.sin(u * 19) * (v > .3), .87 - 1.75 * max(0, v - .25) / .75), "#5fb8f5", 40, 30, .06)
    def fels(x, y, z, a, b, c, f, oben=False):
        """Hülle um Zufallspunkte: kantiger Block mit Bruchflächen."""
        bm = bmesh.new()
        for _ in range(22):
            w, h = q.uniform(0, 6.283), q.uniform(-1, 1); r = (1 - abs(h) ** 4) ** .25 * q.uniform(.86, 1.04); bm.verts.new((x + a * r * math.cos(w), y + b * r * math.sin(w), z + c * (h if not oben else max(-1, min(.8, h)))))
        e = bmesh.ops.convex_hull(bm, input=bm.verts); bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS"); v = [tuple(p.co) for p in bm.verts]; bm.verts.index_update(); fl = [tuple(p.index for p in g.verts) for g in bm.faces]; bm.free(); fertig(netz(v, fl), f, glatt=False, kante=.025, seg=2)
    G_ = ("#8b90a0", "#9a9aa8", "#7d8292", "#a39f9f", "#878c9b")
    for x, y, z, a, b, c, i in ((-.98, .25, -.45, .58, .58, .62, 0), (-.9, .3, .35, .5, .5, .58, 1), (-1.32, .05, -.68, .34, .42, .38, 2), (-.66, -.12, -.72, .22, .3, .3, 3), (-1.25, .3, .05, .32, .42, .5, 4), (-.6, .25, .2, .22, .42, .62, 2),
                                (1.0, .25, -.4, .6, .58, .68, 1), (.95, .3, .42, .48, .5, .58, 0), (1.36, .0, -.7, .32, .4, .34, 3), (.68, -.1, -.74, .2, .3, .28, 4), (1.28, .3, .1, .34, .42, .46, 2), (.62, .25, .25, .2, .42, .62, 4), (0, .62, -.1, .8, .34, .9, 2)): fels(x, y, z, a, b, c, G_[i])
    for x, y, z, g in ((-1.12, .42, .82, .5), (-.72, .5, .8, .4), (-.92, .1, .84, .34), (-1.42, .1, -.34, .36), (1.16, .42, .9, .52), (.76, .5, .88, .42), (.98, .1, .9, .32), (1.46, .08, -.42, .38)): tanne(x, y, z, g) if int(g * 100) % 4 else baum(x, y, z, g * 1.35)  # Bäume auf den Felsen
    for x, y, r in ((-1.05, -.62, .13), (1.02, -.66, .15), (.72, -.98, .1), (-.62, -1.0, .09)): fels(x, y, -.93, r * 1.2, r, r * .8, G_[int(r * 100) % 5])


def schwangerschaft():
    """Mutter mit gewickeltem Baby auf dem Arm."""
    from runde3 import liegebaby
    mensch(0, 0, 0, hemd="rot", hose="dblau", li=(-.4, -.5, .84), re=(.44, -.48, .88), mund="lach", wangen=True, rz=10, **{**FRAU, "stil": "pony"}); liegebaby(.02, -.47, .92, .36)


def zahnarzt():
    """Der Zahnarzt sieht den Zahn an und hält den Spiegel hin."""
    from w_g3geburt import doktor
    from w_g5arzt import maske_
    from w_g6zahn import spiegel, zahn
    with gruppe("doktor"): doktor(-.45, 0, 0, stetho_=False, re=None, hemd="weiss", mund=None, rz=0)
    bpy.context.view_layer.update(); M = L.STAPEL[-1]; inv = M.inverted(); from mathutils import Matrix, Vector
    for q in list(bpy.data.objects):  # nur den Kopf drehen
        if q.get("g") != "doktor": continue
        e = [inv @ q.matrix_world @ Vector(b) for b in q.bound_box]; z = sum(p.z for p in e) / 8; x = sum(p.x for p in e) / 8; del q["g"]
        if z > 1.36 and abs(x + .45) < .45: q.matrix_world = M @ Matrix.Translation((-.45, 0, 0)) @ Matrix.Rotation(math.radians(50), 4, "Z") @ Matrix.Translation((.45, 0, 0)) @ inv @ q.matrix_world
    maske_(-.45, 0, 1.63, rz=50); 
    with gruppe("arm"): stab((-.2, 0, 1.12), (.22, -.38, 1.34), .085, "weiss"); kugel(.22, -.38, 1.34, .115, "haut"); spiegel(.524, -.42, 1.4, .36, 78)
    zahn(1.05, -.2, .85, .55)


FLUG = (.1, 0, 1.45, 46, 60)  # Mitte, Neigung nach vorn und Drehung des fliegenden Helden


def flug_(x, y, z):
    """Gewicht des Umhangs: 0 an der Schulter, 1 am Saum, gemessen gegen die Flugrichtung."""
    a, b, c, n, d = FLUG; n, d = math.radians(n), math.radians(d)
    return max(0, min(1, (.5 - ((x - a) * math.sin(d) * math.sin(n) - (y - b) * math.cos(d) * math.sin(n) + (z - c) * math.cos(n))) / 1.7))


def persoenlichkeit():
    """Fliegender Held: ein Arm nach vorn gestreckt, der andere am Körper, Beine lang, Umhang im Fahrtwind. Die Körperachse ist z, der Rücken liegt bei +y."""
    from teile import tuch
    a, b, c, n, d = FLUG
    with T(a, b, c, rx=n, rz=d):
        rot([(0, -.3), (.2, -.28), (.27, -.16), (.29, .1), (.33, .38), (.3, .56), (.17, .68), (0, .71)], "rot")
        ring(0, 0, -.1, .265, .045, "gelb")
        stab((.27, 0, .5), (.46, -.2, 1.55), .1, "rot"); kugel(.48, -.21, 1.66, .15, "haut")
        stab((-.28, 0, .5), (-.42, .02, .12), .1, "rot"); stab((-.42, .02, .12), (-.35, -.04, -.26), .095, "rot"); kugel(-.34, -.05, -.34, .125, "haut")
        for k, l in ((-1, 0), (1, .1)):
            stab((k * .14, 0, -.22), (k * .13, .02 + l, -.95), .135, "blau", .11); stab((k * .13, .02 + l, -.86), (k * .125, .03 + l, -1.12), .125, "dgrau", .115); kugel(k * .125, .0 + l, -1.2, .125, "dgrau", (.9, .9, 1.5))
        kopf(0, -.06, .98, .37, rx=-52, mund="lach", brauen="wut", **MANN)
        platte([((.2 if i % 2 == 0 else .085) * math.sin(math.pi * i / 5), (.2 if i % 2 == 0 else .085) * math.cos(math.pi * i / 5)) for i in range(10)], .06, "orange", 0, -.33, .32)
        tuch(lambda u, v: ((u - .5) * (.56 + .75 * v), .3 - .1 * (2 * u - 1) ** 2 * (1 - v) + .24 * v + .05 * math.sin(u * 12) * v, .55 - 1.7 * v), "gelb", 40, 24, .05)


def kleidung():
    """Tags das Qipao, abends und nachts ein Abendkleid."""
    from teile import tuch
    R_ = [(.11, 1.27), (.125, 1.16), (.2, 1.08), (.37, 1.0), (.42, .88), (.41, .66), (.345, .38), (.295, .1), (.345, -.14), (.43, -.4)]; flach = .66
    def vorn(x, z, h=.012):  # Ort auf der Vorderseite
        r = next(a[0] + (b[0] - a[0]) * (a[1] - z) / (a[1] - b[1]) for a, b in zip(R_, R_[1:]) if b[1] <= z <= a[1]) if z > -.4 else float(np.interp(-z, zz, rr)); return x, -flach * math.sqrt(max(0, r * r - x * x)) - h, z
    import numpy as np
    K = rund(R_ + [(.425, -.7), (.39, -1.05), (.365, -1.4)], 8); zz, rr = [-p[1] for p in K], [p[0] for p in K]
    with T(s=(1, flach, 1)): zyl(0, 0, 1.2, .135, .13, "rot"); ring(0, 0, 1.265, .125, .016, "gold")
    def rock(u, v):  # ein Stück vom Kragen bis zum Saum, Schlitz vorn rechts ab der Hüfte
        z = 1.25 - 2.65 * v; w = .5 * max(0, -.45 - z) ** .8; a = -1.0 + w / 2 + u * (2 * math.pi - w); r = float(np.interp(-z, zz, rr)); return r * math.cos(a), flach * r * math.sin(a), z
    tuch(rock, "rot", 72, 60, .035); [rohr([rock(u, .645 + .355 * i / 8) for i in range(9)], .018, "gold", weich=True) for u in (0, 1)]; rohr([rock(i / 40, 1) for i in range(41)], .018, "gold", weich=True)
    for k in (-1, 1): kugel(k * .43, 0, .88, .185, "rot", (1.1, .82, .88), ry=k * 32); ring(k * .535, 0, .795, .12, .016, "gold", "x", ry=k * 38)
    saum = [vorn(x, z) for x, z in ((0, 1.13), (.07, 1.02), (.2, .9), (.33, .74))]; rohr(saum, .024, "gold", weich=True); [kugel(*vorn(x, z, .03), .035, "gold") for x, z in ((.01, 1.1), (.13, .96), (.27, .82))]
    for x, z, g in ((-.16, .5, .46), (.14, -.22, .4), (-.14, -.85, .42)): bluete(*vorn(x, z, .02), g, "gold", "rosa", 5, rx=86, rz=x * 95)
    f = "#7b2ff0"
    with frei("abend"):
        from teile import tuch
        glocke = lambda v: .06 * v + .52 * v ** 2.2; herz_ = lambda c, si: .1 * max(0, 1 - abs(abs(c) - .5) * 2.4) if si < 0 else -.16 * si
        def mieder(u, v):  # Taille, Brust, herzförmiger Ausschnitt
            c, si = math.cos(6.283 * u), math.sin(6.283 * u); w = math.sin(min(1, v / .62) * math.pi / 2) ** 2 - .12 * max(0, v - .62); return ((.185 + .155 * w) * c, (.14 + (.13 if si < 0 else .05) * w) * si, .05 + v * (.72 + herz_(c, si)))
        tuch(mieder, f, 72, 20, .03); tuch(lambda u, v: ((.185 + .13 * min(1, v * 5) * (1 - v) + glocke(v) + .035 * v * math.cos(u * 6.283 * 9)) * math.cos(6.283 * u), (.14 + .1 * min(1, v * 5) * (1 - v) + .85 * glocke(v) + .035 * v * math.cos(u * 6.283 * 9)) * math.sin(6.283 * u) + .1 * v ** 3, .07 - 1.47 * v), f, 108, 22, .03)
        tuch(lambda u, v: (.205 * math.cos(6.283 * u), .16 * math.sin(6.283 * u), .09 - .07 * v), "gold", 40, 3, .03); [rohr([(k * .19, -.22, .82), (k * .21, -.14, 1.0), (k * .2, .03, 1.04), (k * .17, .15, .66)], .022, "gold", weich=True) for k in (-1, 1)]; kugel(0, -.175, .055, .05, "#ffffff")
        [kugel(r * math.cos(w), r * math.sin(w), z, .022, "#ffe9a0") for r, w, z in [((.2 + .12 * (1 - v) + glocke(v) * .93 + .03 * v), 2.4 * i, .07 - 1.47 * v) for i, v in enumerate([.08 + .034 * j for j in range(26)])]]


def feste():
    """Drachentanz: Der Drache ist eine Kette aus Gliedern, leben.js lässt ihn zwischen den Laternen hindurch der Perle nachjagen."""
    from w_m3feste import haut
    G_, B_, O = "gruen", "#ffd97a", "rot"
    for k in (-1, 1):
        zyl(k * 1.3, .1, .05, .17, .1, "dgrau"); stab((k * 1.3, .1, 0), (k * 1.3, .1, 2.15), .055, "rot"); stab((k * 1.3, .1, 2.1), (k * .82, .1, 2.2), .042, "rot"); kugel(k * 1.3, .1, 2.2, .085, "gold"); stab((k * .88, .1, 2.18), (k * .88, .1, 1.98), .012, "gold")
        kugel(k * .88, .1, 1.76, .23, "rot", (1, 1, .84)); [zyl(k * .88, .1, 1.76 + j * .18, .11, .05, "gold") for j in (-1, 1)]; stab((k * .88, .1, 1.56), (k * .88, .1, 1.38), .022, "gelb", .03); pkt(f"q{k + 1}", k * .88, -.05, 1.76); punkt(k * .75, -.3, 1.7, 5, (1, .45, .25))
        with frei("lf"): kugel(k * .88, .09, 1.76, .232, "leucht:#ff5a2e", (1, 1, .84))
    with frei("glied"): kugel(0, 0, 0, .2, G_, (1.25, 1, 1)); kugel(0, 0, -.07, .165, B_, (1.25, .86, .95)); platte([(-.13, 0), (.09, 0), (-.13, .21)], .05, O, 0, 0, .16, r=.015)
    with frei("bein"): stab((0, 0, 0), (.06, -.2, -.14), .085, G_, .06); stab((.06, -.2, -.14), (-.06, -.27, -.3), .06, G_, .05); [stab((-.06, -.27, -.3), (-.06 + .12 * math.cos(a), -.29 + .05 * math.sin(a), -.38), .03, "gold", .008) for a in (-.7, 0, .7, 3.1)]
    with frei("flosse"): [platte([(0, -.07), (0, .07), (-.55, .16 * k + .03)], .06, O, 0, 0, 0, rx=90, ry=-k * 12, r=.015) for k in (-1.6, -.6, .6, 1.6)]
    with frei("perle"): kugel(0, 0, 0, .15, "gold")
    with frei("kopf"), T(0, 0, 0, rz=90, s=.68):  # Gesicht nach +x
        [stab((.25 * math.cos(a), .25, .1 + .3 * math.sin(a)), (.95 * math.cos(a), .55, .1 + .85 * math.sin(a)), .17, O, .03) for a in [math.radians(d) for d in range(-50, 231, 28)]]
        kugel(0, 0, .1, .5, G_, (1.05, .9, .95)); kugel(0, -.5, 0, .36, G_, (1.1, 1.1, .6)); kugel(0, -.42, -.34, .28, G_, (1.0, 1.15, .4), rx=14); kugel(0, -.5, -.17, .27, "#7a1f2b", (1.0, 1.0, .6)); platte([(-.07, 0), (.07, 0), (.05, -.3), (0, -.38), (-.05, -.3)], .05, "rot", 0, -.75, -.24, rx=8, r=.015)
        for k in (-1, 1): kugel(k * .16, -.86, .08, .09, G_); kugel(k * .16, -.94, .08, .04, "schwarz"); kugel(k * .24, -.36, .42, .17, "weiss"); kugel(k * .25, -.5, .44, .085, "schwarz"); rohr([(k * .08, -.45, .58), (k * .27, -.5, .66), (k * .44, -.33, .56)], .06, O, weich=True); rohr([(k * .2, .05, .5), (k * .32, .25, .85), (k * .5, .5, 1.0), (k * .46, .75, 1.2)], .075, "gold", weich=True, spitz=True); rohr([(k * .26, -.78, .02), (k * .6, -.8, .12), (k * .85, -.5, -.05), (k * 1.0, -.15, .1)], .035, "gold", weich=True); rot([(0, 0), (.05, .13), (0, .14)], "weiss", k * .2, -.8, -.27, rx=180)
    for i, y in ((0, 0), (1, 1)): pkt("c" if not i else "ex", y, 0, 0)


def familie():
    from teile import person
    with gruppe("f0"): person(-.42, .1, 0, 8, "blau", "dblau", li=(-.42, -.1, .62), re=(.36, -.16, .6))
    with gruppe("f1"): person(.42, .1, 0, -8, "rot", "rot", lang=True, li=(-.36, -.16, .6), re=(.42, -.1, .62))
    with gruppe("f2"): person(0, -.42, 0, 0, "gelb", "gruen", s=.62)
    zu = lambda: [rohr([(k * .135 - .06, -.345, 1.665), (k * .135, -.365, 1.645), (k * .135 + .06, -.345, 1.665)], .016, "schwarz", weich=True) for k in (-1, 1)]
    with frei("f2m"), T(0, -.42, 0, s=.62): schlaefrig(); zu(); rohr([(-.05, -.355, 1.51), (0, -.36, 1.5), (.05, -.355, 1.51)], .013, "dbraun", weich=True)
    with frei("f2g"), T(0, -.42, 0, s=.62): schlaefrig(); zu(); kugel(0, -.33, 1.53, .088, "#7a1f2b", (1, .5, 1.3)); kugel(0, -.365, 1.475, .045, "rot", (1.1, .4, .7))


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
        with frei("kern"): kugel(0, 0, 0, .955, "blau")
        with gruppe("buegel"): ring(0, 0, 0, 1.07, .055, "gold"); ring(0, 0, 0, 1.07, .04, "gold", "y", 180, 360)  # Ring liegt um die Mitte, der Bogen trägt ihn
        stab((0, 0, -1.05), (0, 0, -1.4), .07, "gold"); zyl(0, 0, -1.42, .5, .1, "dbraun")


def strasse():
    WORT["桥"][0]()
    with gruppe("boot"), T(-.55, -.62, -.31, s=.72): platte([(-.2, .1), (.2, .1), (.13, -.05), (-.13, -.05)], .42, "gelb", r=.03); platte([(-.02, .12), (.02, .12), (.02, .5), (-.02, .5)], .03, "holz", r=.005); platte([(.03, .16), (.24, .16), (.03, .48)], .02, "weiss", r=.005)
    for k in (-1, 1):  # nachts Lämpchen auf den Pfosten
        for i in range(9):
            x, z = -1.6 + 3.2 * i / 8, .6 + .72 * math.sin(math.pi * (.03 + .94 * i / 8)); pkt(f"q{k + 1}{i}", x, k * .4, z); i % 2 == 0 and punkt(x, k * .4 - .12, z + .02, 1.1, WARM, .04)
            with frei("lf"): kugel(x, k * .4, z, .068, "leucht:#ffd27a")
    richtung()


def ballsport():
    korbstaender()
    with gruppe("ball"): kugel(0, 0, .75, .25, "orange"); [ring(0, 0, .75, .25, .012, "schwarz", a) for a in "xyz"]
    pkt("c", 0, 0, .15); pkt("ez", 0, 0, 1.15); pkt("vorn", -.9, -1.5, -.9)


def zimmer(): WORT["双层床"][0]()


def richtung(n=1.0): pkt("c", 0, 0, 0); pkt("ex", n, 0, 0)


EIGEN = dict(familie=["f0", "f1", "f2", "f2m", "f2g"], zahl=["z0", "z1", "z2"], sprechen=["k0", "k1", "b0", "b1"], uhrzeit=["hh", "mm", "nabe"], kalender=[f"t{i}" for i in range(1, 32)], weltkarte=["erde", "buegel"], strasse=["boot"], ballsport=["ball"])
STUECKE = dict(
    weltraum=dict(teile=[("m", alles)], S="m", li=[(-.45, -.3, -1.0, 7, (1, .6, .25)), (.3, -1, .3, 3, KALT)]),
    landschaft=dict(teile=[(f"c{i}", lambda q, i=i: q.m == "weiss" and q.z < -.7 and i == min(range(4), key=lambda k: abs(q.x - (-.4, -.15, .12, .38)[k]))) for i in range(4)], li=[(0, -.6, -.3, 7, (.3, .7, 1)), (0, -.5, .5, 4, (.4, .75, 1))]),
    wetter=dict(teile=[("w0", lambda q: q.m == "weiss" and q.x < 0), ("w1", lambda q: q.m == "weiss")], S="w0 w1", glueh={k: None for k in ("rot", "orange", "gelb", "gruen", "blau", "lila")}, staerke=.35, li=[(0, -.6, -.4, 3, KALT)]),
    pflanzen=dict(teile=[("krone", aus("#ffb3d1", "#ff9cc4", "#ffe3ee", "gelb"))], S="krone", li=[(-.5, -.8, .5, 8, WARM), (.5, -.9, .9, 5, (1, .6, .8))]),
    weltkarte=dict(li=[(-.6, -1.3, -.6, 9, KALT), (.7, -1.3, -1.3, 5, WARM)], teile=[("kern", None)], netze="erde buegel kern"),
    gefahr=dict(fein=7000, teile=[("m", alles)], netze="m", li=[(0, -1.1, 0, 8, WARM)], leuchte=2), hilfe=dict(li=[(-.7, -1.1, .3, 8, WARM)], leuchte=2, pk=lambda: (pkt("l", -.68, 0, .2), pkt("v", 0, -.72, .1), pkt("r", .68, 0, .2), pkt("br", 1.35, -.1, -1.08), pkt("bl", -1.35, -.1, -1.08), pkt("bv", -.05, -1.45, -1.08))),
    koerper=dict(teile=[("kopf", lambda q: q.z > 1.34 and abs(q.x) < .46)], netze="kopf", fein=8000, maske=lambda q: q.g > .5, li=[(-.5, -1.1, 1, 8, WARM)], leuchte=2), koerperinnen=dict(teile=[("arm", None)], netze="arm", ecken=.72, li=[(-.5, -1.1, 0, 7, (.55, 1, .8))], leuchte=1, passung=1.04),
    arzt=dict(teile=[("weg", lambda q: q.z > 2.7 and q.m == "weiss"), ("kreuz", lambda q: q.z > 2.7 and q.m == "rot")], netze="kreuz", glueh={"#a9dcfa": FENSTER, "hblau": FENSTER}, li=[(0, -1.1, .5, 6, WARM), (0, -1, 2.3, 4, (1, .4, .35))]), krankheiten=dict(teile=[("z", lambda q: q.m == "hblau" and q.x > .5), ("weg", aus("hblau"))], li=[(-.9, -.6, 1.2, 8, WARM)], leuchte=1, pk=lambda: pkt("mund", -.05, .4, .62)),
    schwangerschaft=dict(teile=[("m", alles)], S="m", li=[(-.6, -1.1, .3, 8, WARM)], leuchte=2), zahnarzt=dict(teile=[("zahn", lambda q: q.x > .6), ("arm", None)], S="zahn arm", netze="arm", ecken=.8, maske=lambda q: q.x < .3 and q.g > .2, li=[(.2, -1.1, 1.4, 9, (.8, .92, 1))], leuchte=1),
    schule=dict(teile=[("weg", lambda q: q.m == "rot" and q.z > 2.7), ("fahne", None)], netze="fahne", gew=dict(fahne=lambda x, y, z: max(0, min(1, (x - .03) / .62))), glueh={"#a9dcfa": FENSTER}, li=[(-1, -.6, .7, 4, WARM), (1, -.6, .7, 4, WARM), (0, -.8, .9, 4, WARM)]), uni=dict(teile=[("hut", lambda q: q.z > 1.9 and q.m not in ("weiss", "creme", "hgrau", "beton"))], li=[(-.6, -1.0, .6, 5, WARM), (.6, -1.0, .6, 5, WARM), (0, -.5, 1, 4, WARM)]),
    berufe=dict(teile=[("a0", lambda q: q.x < -1.13 and q.z > .95 and q.g < 1.1 and (q.m != "haut" or q.x < -1.4)), ("a1", lambda q: q.x > 1.13 and q.z > .95 and q.g < 1.1 and (q.m != "haut" or q.x > 1.4))], netze="a0 a1", maske=lambda q: q.g > .6 and abs(q.x) > .5, passung=1.08, li=[(-.6, -1.2, 1.2, 7, WARM), (.6, -1.2, 1.2, 7, WARM)], leuchte=1), bewerbung=dict(hoch=.16, teile=[("m", lambda q: q.m != "dbraun")], S="m", li=[(-.6, -1.1, .9, 8, WARM), (.7, -1, 1.6, 5, (1, .85, .5))], leuchte=2),
    buero=dict(teile=[("stuhl", lambda q: abs(q.x + .5) < .42 and q.y < -.25 and q.g < 1.2), ("pflanze", lambda q: q.x > .9 and q.y < .85 and q.z < 1.6 and q.g < 1)], S="stuhl pflanze", netze="stuhl", li=[(-.45, -.15, .95, 3, KALT), (.6, .2, 1.8, 8, WARM)]),
    computer=dict(teile=[("maus", lambda q: q.x > .65 and q.x < 1.2 and q.y < -.4), ("kabel", lambda q: q.g < .6 and q.m == "dgrau" and q.x > .8 and q.x < 1.1)], netze="maus kabel", gew=dict(kabel=lambda x, y, z: max(0, min(1, (-.17 - y) / .38)) ** 1.6), li=[(-.15, -.3, .5, 7, (.4, .7, 1))], leuchte=1), internet=dict(teile=[(f"i{j}{i}", lambda q, i=i, j=j: q.g < .3 and q.y < -.09 and abs(q.x + .3 - .3 * i) < .1 and abs(q.z - .55 + .33 * j) < .1) for j in range(4) for i in range(3)], glueh={"#a9dcfa": "#8fd0ff"}, staerke=.7, li=[(0, -.8, 0, 6, KALT)]),
    medien=dict(teile=[("licht", aus("leucht:rot"))], li=[(-.6, -1.2, 1.4, 9, WARM)], leuchte=1), post=dict(teile=[("weg", lambda q: q.m in ("weiss", "hgrau", "rot")), ("brief", None)], netze="brief", maske=aus("blau"), li=[(-.6, -1.1, .3, 8, WARM)], leuchte=2),
    sprechen=dict(S="k0 k1", li=[(0, -1.1, .3, 9, WARM)], leuchte=2, pk=lambda: pkt("hoch", -.75, -.2, 2.3)), hotel=dict(teile=[(f"s{i}", lambda q, i=i: q.z > 3.02 and abs(q.x + .45 - .3 * i) < .1) for i in range(4)], glueh={"#fff0b0": FENSTER, "gelb": "#ffd84a"}, li=[(0, -.8, .5, 5, WARM), (0, -.4, 2.9, 4, WARM)]),
    bank=dict(li=[(-.7, -.9, .5, 5, WARM), (.7, -.9, .5, 5, WARM), (0, -.6, 1.1, 5, WARM)]), einkaufen=dict(teile=[(f"o{i}", lambda q, i=i: q.g < .34 and .5 < q.z < 1.5 and q.m not in ("holz", "braun") and i == min(2, max(0, int((q.x + 1.2) / .8)))) for i in range(3)] + [("tuch", None)], netze="tuch", fein=4000, gew=dict(tuch=lambda x, y, z: max(0, min(1, (1.74 - z) / 1.62))), li=[(-.6, -.7, 1.35, 5, WARM), (.6, -.7, 1.35, 5, WARM)]),
    sehenswertes=dict(teile=[("lf", None)], H="lf", fenster=(lambda m: m == "#ffe9a0", "#ffb52e"), glueh={"#ffe9a0": "#ffc860"}, li=[(-.7, -.9, .5, 5, WARM), (0, -.8, 1.6, 4, (1, .5, .3))], leuchte=1),
    auto=dict(teile=[("m", alles)], S="m", glueh={"leucht:#ffe9a0": None}, staerke=2, li=[(1.75, -.3, .45, 6, WARM), (1.75, .35, .45, 6, WARM), (-1.6, -.2, .5, 2, (1, .2, .15)), (0, -1.2, 1.2, 4, WARM)], pk=richtung), fahrzeuge=dict(teile=[("tuer", lambda q: q.m == "#a9dcfa" and q.y < -.4), ("m", alles), ("lf", None)], H="lf", durch="tuer", fenster=(lambda m: m in ("#33475f", "#24304a"), "#ffc85a"), S="tuer m", glueh={"dblau": "#ffdf9a", "#56658f": "#ffdf9a", "leucht:#ffe9a0": None}, li=[(2.1, -.3, .5, 6, WARM), (2.1, .3, .5, 6, WARM), (0, -1.1, 1.3, 5, WARM)], pk=richtung),
    zug=dict(fein=7000, teile=[("m", lambda q: q.z > .22)], netze="m", li=[(-.6, -1.2, 1.2, 6, WARM), (2.1, -.1, .6, 7, WARM)], pk=richtung), flugzeug=dict(teile=[("m", alles), ("lf", None)], S="m", H="lf", fenster=(lambda m: m == "#33475f", "#ffc23a"), li=[(.4, -.9, -.3, 6, WARM), (1.8, -.2, 0, 4, (.9, .95, 1))], leuchte=2),
    wohnzimmer=dict(fein=4500, teile=[("hund", None), ("schlaf", None)], netze="hund schlaf", matt=("#c98a4b", "#8a5a2f", "schwarz", "rot"), maske=alles, gew=dict(hund=lambda x, y, z: max(0, min(1, (-.21 - x) / .2))), li=[(-.8, -.7, 1.3, 9, WARM)], leuchte=2), kueche=dict(teile=[("deckel", lambda q: q.z > 2.04 and q.x > 0), ("weg", lambda q: q.z > 1.6 and q.m in ("leucht:#2a62ff", "leucht:gelb") and abs(q.x) + abs(q.y) > 0), ("flamme", None), ("lf", None)], H="lf", glueh={"#56658f": "#ff9a3c", "leucht:#2a62ff": None, "leucht:gelb": None}, li=[(0, -.9, .6, 5, (1, .6, .25)), (-.2, -.3, 1.9, 4, (.5, .6, 1)), (.4, -1.2, 1.4, 4, WARM)]),
    bad=dict(teile=[("weg", lambda q: q.z > .77 and q.m in ("weiss", "#cfeeff") and q.g < .5), ("ente", lambda q: q.z > .9 and q.m in ("gelb", "orange")), ("blase", None)], netze="ente blase", maske=lambda q: q.g > 1.5, li=[(-.6, -.9, 1.1, 8, WARM), (.5, -.9, .9, 5, KALT)], leuchte=1), putzen=dict(teile=[("klammern", lambda q: q.m == "holz"), ("s0", lambda q: q.m not in ("braun", "weiss") and q.x < -.35), ("s1", lambda q: q.m not in ("braun", "weiss") and q.x < .5), ("s2", lambda q: q.m not in ("braun", "weiss"))], S="s0 s1 s2", netze="s0 s1 s2", li=[(0, -1.1, 1.2, 9, WARM)], leuchte=2),
    werkstatt=dict(teile=[("hammer", lambda q: q.x < -.3 and q.z > .75 and q.m in ("holz", "stahl") and q.y < -.05), ("schrauber", lambda q: abs(q.x - .1) < .15 and q.z > .7 and q.m in ("gelb", "metall")), ("schluessel", lambda q: q.x > .3 and q.m == "metall")], netze="hammer schrauber schluessel", maske=lambda q: q.m == "rot" or q.m == "stahl" and q.g > 1.5, li=[(0, -1.1, 1.0, 9, WARM)], leuchte=1), garten=dict(li=[(-.5, 0, .9, 6, WARM), (.5, 0, .9, 6, WARM), (0, -1.1, .5, 4, (.8, 1, .6))]),
    beziehungen=dict(teile=[("m", alles)], S="m", li=[(0, -1.1, .9, 8, WARM)], leuchte=2), feste=dict(teile=[("lf", None), ("glied", None), ("bein", None), ("flosse", None), ("perle", None), ("kopf", None)], H="lf", netze="glied bein flosse perle kopf", fein=dict(glied=420, bein=420, flosse=200, perle=300, kopf=6000), maske=alles, li=[(-.8, -1.1, .8, 7, (1, .6, .3)), (.8, -1, .8, 7, (1, .7, .35))], leuchte=2), familie=dict(S="f0 f1 f2 f2m f2g", li=[(0, -1.2, 1.1, 9, WARM)], leuchte=2),
    aussehen=dict(fein=5000, teile=[("m", alles)], S="m", netze="m", li=[(-.6, -1, .2, 8, WARM)], leuchte=2), gefuehle=dict(teile=[("h1", aus("rosa")), ("h0", alles)], S="h0 h1", glueh={"rot": "#ff2a2a", "rosa": "#ff6ab0"}, staerke=.35, li=[(0, -1, 0, 6, (1, .4, .4))], leuchte=1), persoenlichkeit=dict(passung=1.18, ecken=.6, fein=dict(m=16000, cape=5000), teile=[("cape", lambda q: q.m == "gelb" and q.g > .9), ("m", alles)], S="cape m", netze="cape m", gew=dict(cape=flug_), li=[(-.5, -1.2, 1, 9, WARM)], leuchte=2),
    kleidung=dict(fein=dict(m=24000, abend=20000), teile=[("m", alles), ("abend", None)], netze="m abend", li=[(-.5, -1, .3, 8, WARM)], leuchte=2), accessoires=dict(teile=[("m", alles)], S="m", netze="m", li=[(-.4, -.9, 1, 8, WARM)], leuchte=2), koerperpflege=dict(teile=[("weg", aus("hblau")), ("ball", lambda q: q.m == "rot" and q.x > .9)], S="ball", li=[(-.5, -1, .3, 7, (1, .6, .8))], leuchte=2, pk=lambda: (pkt("ball", .84, 0, .37), pkt("duese", -.27, 0, .57))),
    fleisch=dict(teile=[(n, lambda q, a=a, b=b: a < q.x < b and q.z > 1.05 and q.g < .6) for n, a, b in (("s0", -1.4, -1.08), ("s1", -1.08, -.8), ("s2", .8, 1.08), ("s3", 1.08, 1.4))], netze="s0 s1 s2 s3", li=[(0, -1.3, .8, 9, WARM)], leuchte=2), gemuese=dict(teile=[("m", alles)], S="m", li=[(-.5, -1.1, .4, 8, WARM)], leuchte=2), vorraete=dict(teile=[("loeffel", lambda q: q.x > .5)], S="loeffel", li=[(0, -1.2, .4, 9, (1, .75, .3))], leuchte=1), getraenke=dict(hoch=.16, teile=[("m", alles)], S="m", li=[(-.5, -1.1, .4, 8, WARM)], leuchte=2),
    kochen=dict(teile=[("weg", lambda q: q.m == "weiss" and q.z > 1.25)], li=[(-.4, -1.1, 1.3, 9, WARM)], leuchte=1), mahlzeiten=dict(teile=[("weg", lambda q: q.m == "weiss" and q.z > .4), ("feuer", lambda q: q.z < -.5 and q.m not in ("gold",)), ("b", lambda q: .1 < q.z < .3 and q.g < .4 and q.m not in ("gold",))], H="b feuer", glueh={"leucht:orange": None, "leucht:gelb": None, "orange": None}, li=[(0, -.7, -1.1, 6, (1, .5, .15)), (0, -1.0, .8, 6, WARM)]),
    restaurant=dict(teile=[("kanne", lambda q: q.z > 1.45 and q.m in ("rot", "gold"))], S="kanne", glueh={"#a9dcfa": FENSTER}, li=[(-.7, -.8, .8, 6, WARM), (.7, -.8, .8, 6, WARM), (0, -.8, 1.7, 3, (1, .4, .3))]),
    zahl=dict(hoch=.14, S="z0 z1 z2", li=[(0, -1.2, .8, 9, WARM)], leuchte=2), uhrzeit=dict(li=[(-.3, -1.1, .3, 9, WARM)], leuchte=1), kalender=dict(li=[(-.4, -1.1, 1.0, 9, WARM)], leuchte=1), masse=dict(teile=[("schale", aus("stahl")), ("zeiger", aus("schwarz"))], S="schale", li=[(0, -1.2, .3, 8, WARM)], leuchte=2, pk=lambda: pkt("c", 0, -.68, -.52)),
    ballsport=dict(teile=[("netz", lambda q: q.y < .45 and q.m in ("rot", "weiss") and q.g < 1.2)], S="netz", li=[(-.5, -1, 1, 9, (.9, .95, 1)), (.4, -.8, -.8, 5, WARM)], leuchte=1), schlaeger=dict(teile=[("ball", aus("orange"))], li=[(0, -.6, 2.0, 10, (.9, .95, 1))], leuchte=1, pk=lambda: (pkt("a", -1.15, -.35, .93), pkt("b", 1.15, .35, .93), pkt("ho", -1.15, -.35, 1.93))),
    wassersport=dict(teile=[("surfer", lambda q: q.m not in ("#2f8fe0", "#e8f2fb")), ("schaum", aus("#e8f2fb"))], glueh={"#2f8fe0": "#1f7be0"}, staerke=.25, li=[(0, -1.1, .6, 7, KALT)], leuchte=1, pk=lambda: (pkt("c", -.38, .2, .58), pkt("ex", .29, .2, 1.32))), wintersport=dict(teile=[("ski", lambda q: abs(q.x + .1) < .6 and q.y < -.3 and q.g < 1 and q.m not in ("weiss", "gruen", "dgruen", "braun"))], S="ski", li=[(-.4, -1.1, .8, 7, WARM), (.6, -.8, 1, 5, KALT)], leuchte=1),
    fitness=dict(teile=[("m", alles)], S="m", li=[(0, -1.2, .8, 9, WARM)], leuchte=1), musik=dict(teile=[("tw", None), ("ts", None), ("flamme", None), ("weg", lambda q: abs(q.y + .75) < .06 and q.g < .4 and q.z > .97)], netze="tw ts", maske=lambda q: q.m == "schwarz" and q.y < -.6 and q.g > 1.5, li=[(-.3, -1.2, 1.7, 10, WARM)], leuchte=2), kino=dict(teile=[("m", alles)], S="m", li=[(-.5, -1.3, .4, 8, WARM)], leuchte=2), kunst=dict(teile=[("pinsel", lambda q: q.x > .8 and q.y < -.5 and q.m in ("holz", "metall", "rot"))], li=[(-.3, -.9, 1.0, 9, WARM)], leuchte=1, pk=lambda: (pkt("spitze", .79, -.55, -.75), pkt("c", -.15, .0, .2), pkt("ex", .85, .0, .2), pkt("ez", -.15, .0, 1.2))),
    ferien=dict(teile=[("kopf", None), ("zu", None)], S="zu", randlos=1, netze="kopf", maske=lambda q: q.m in ("rot", "#ff8488", "#c9303a"), glueh={"rot": "#ff5a2a", "#ff8488": "#ff8a4a"}, staerke=.3, li=[(0, -.2, -.1, 9, WARM), (0, -1.5, -.2, 2.5, WARM)]), zimmer=dict(li=[(-.4, -1.0, 1.5, 6, WARM), (-.2, -.3, 1.4, 4, WARM)], leuchte=1),
    strasse=dict(teile=[("lf", None)], H="lf", li=[(-.9, -.9, .6, 5, WARM), (.9, -.9, .6, 5, WARM), (0, -.7, 0, 4, KALT)]),
)
