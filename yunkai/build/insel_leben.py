"""Bewegte Inselstücke, in Ebenen zerlegt: Teile, die sich bewegen, werden einzeln gerendert, leben.js bewegt sie mit voller Bildrate.
gruppe() benennt Teile, pkt() merkt Punkte für leben.js. P = Stelle in der Schleife (0 bis 1), LICHT = Bild nur mit den Lampen der Nacht.
Gerendert über insel.py ORDNER --leben, gepackt über leben_packen.py."""
import math, bpy, contextlib
from teile import *
from leute import *
from w_y5tiere import kopf_t, blatt_

P, LICHT = 0, False
# id: {Bild: sichtbare Gruppen}. "-a b" = alles außer a und b, "n" = Licht der Nacht (Zahl = Bilder je Runde)
EBENEN = dict(wohnung=dict(t="-"), innenstadt=dict(t="-tropfen", tropfen="tropfen"), schiff=dict(t="-"),
              spiele=dict(t="-speichen g0 g1 g2 g3", speichen="speichen", g0="g0", g1="g1", g2="g2", g3="g3", ring="ring", vorn="vorn"),
              tiere=dict(t="-kopf auge lid arm", kopf="kopf auge", kopfzu="kopf lid", arm="arm"))
NACHT = dict(wohnung=1, innenstadt=1, schiff=36, spiele=1, tiere=1)
LEUTE, WINKEN = ("mutter", "opa", "oma", "matrose", "maedchen", "junge", "mann", "aerztin", "koch", "sportlerin"), 24
w2 = lambda n=1, v=0: math.sin(2 * math.pi * (P * n + v))


@contextlib.contextmanager
def gruppe(name):
    vor = set(bpy.data.objects); yield
    for q in set(bpy.data.objects) - vor:
        if "g" not in q: q["g"] = name


def waehle_teile(C, M):
    """Teile nach Lage und Material benennen, Lampen setzen."""
    from types import SimpleNamespace as N; bpy.context.view_layer.update(); inv = M.inverted()
    for q in list(bpy.data.objects):
        if q.type not in ("MESH", "CURVE", "FONT") or "g" in q or q.hide_render or not q.data.materials: continue
        e = [inv @ q.matrix_world @ Vector(b) for b in q.bound_box]; lo, hi = ([f(p[k] for p in e) for k in range(3)] for f in (min, max)); o = N(x=(lo[0] + hi[0]) / 2, y=(lo[1] + hi[1]) / 2, z=(lo[2] + hi[2]) / 2, m=q.data.materials[0].name, g=max(hi[k] - lo[k] for k in range(3)))
        for n, f in C.get("teile", []):
            if f(o): q["g"] = n; break
    for x, y, z, w, f in C.get("li", []): punkt(x, y, z, w * 2.4, f)


def pkt(name, x, y, z):
    q = bpy.data.objects.new("pkt", None); bpy.context.collection.objects.link(q); q["p"] = name; q.matrix_world = STAPEL[-1] @ Matrix.Translation((x, y, z))


def punkt(x, y, z, watt=8, f=(1, .72, .35), r=.12):
    """Lampe, leuchtet nur im Nachtbild."""
    if not LICHT: return
    l = bpy.data.lights.new("p", "POINT"); l.energy = watt; l.color = f; l.shadow_soft_size = r; o = bpy.data.objects.new("p", l); bpy.context.collection.objects.link(o); o.matrix_world = STAPEL[-1] @ Matrix.Translation((x, y, z))


def wohnung():
    pkt("rauch", .45, .35, 2.1)
    haus(glas="leucht:#ffcf5a" if LICHT else "hblau")
    for k in (-.52, .52): punkt(k, -1.0, .6, 7)
    punkt(0, -.95, .95, 5)


def innenstadt():
    rot([(0, 0), (1.1, 0), (1.2, .1), (1.2, .4), (1.05, .4), (1.05, .28), (0, .28)], "beton"); zyl(0, 0, .3, 1.04, .04, "wasser"); zyl(0, 0, .65, .14, .8, "beton"); rot([(0, 1.0), (.2, 1.0), (.6, 1.2), (.62, 1.27), (.55, 1.25), (0, 1.2)], "beton"); zyl(0, 0, 1.23, .5, .05, "wasser")
    with gruppe("strahl"): stab((0, 0, 1.2), (0, 0, 1.75), .07, "wasser")
    def strahl(n, p, r):
        with gruppe("strahl"): rohr(p, r, "wasser", weich=True)
        for i, q in enumerate(kurve_(p)): pkt(f"s{n:02d}.{i}", *q)
    for i in range(7): a = 2 * math.pi * i / 7; strahl(i, [(0, 0, 1.72), (.22 * math.cos(a), .22 * math.sin(a), 1.9), (.45 * math.cos(a), .45 * math.sin(a), 1.3)], .035)
    for i in range(9): a = 2 * math.pi * i / 9; strahl(7 + i, [(.58 * math.cos(a), .58 * math.sin(a), 1.25), (.78 * math.cos(a), .78 * math.sin(a), 1.1), (.86 * math.cos(a), .86 * math.sin(a), .32)], .04)
    with gruppe("tropfen"): kugel(0, -.7, 2.1, .075, "#d8f2ff")
    pkt("tropfen", 0, -.7, 2.1)
    for i in range(6): a = 2 * math.pi * i / 6; punkt(.7 * math.cos(a), .7 * math.sin(a), .5, 3.5, (.2, .75, 1), .05)
    punkt(0, 0, 1.55, 3, (.3, .8, 1), .05); punkt(0, -.1, 2.1, 4, (.5, .85, 1), .05)


def kurve_(p, n=9):
    a, b, c = p; f = lambda t: tuple(2 * (t - .5) * (t - 1) * a[k] - 4 * t * (t - 1) * b[k] + 2 * t * (t - .5) * c[k] for k in range(3)); return [f(i / (n - 1)) for i in range(n)]


def schiff():
    pkt("lampe", 0, 0, 2.52)
    kugel(0, 0, -.1, .95, "#8d8896", (1.3, 1.0, .4)); [rot([(0, 0), (.52 - .055 * i, 0), (.52 - .055 * (i + 1), .42), (0, .42)], "rot" if i % 2 == 0 else "weiss", 0, 0, .15 + .42 * i) for i in range(5)]
    # die Strahlen selbst zeichnet leben.js, sie reichen über die Nachbarn
    zyl(0, 0, 2.3, .4, .08, "schwarz"); zyl(0, 0, 2.52, .19, .38, "leucht:gelb"); rot([(0, .32), (.3, 0), (0, 0)], "rot", 0, 0, 2.7); kugel(0, 0, 3.06, .06, "gold")
    with T(0, 0, 2.52, rz=180 * P):
        for k in (-1, 1):
            punkt(1.15 * k, 0, -1.2, 9, (1, .85, .5), .3); punkt(.45 * k, 0, -.05, 1.5, (1, .85, .5))


def spiele():
    ring(0, .1, .35, 1.25, .055, "grau", "y")
    with gruppe("ring"): ring(0, -.15, .35, 1.25, .055, "grau", "y")
    for n, p in dict(c=(0, 0), ex=(1.25, 0), ez=(0, 1.25)).items(): pkt(n, p[0], -.03, .35 + p[1]); pkt("b" + n, p[0], -.22, .35 + p[1])
    with gruppe("speichen"): [stab((0, 0, .35), (1.25 * math.sin(math.pi * i / 4), 0, .35 + 1.25 * math.cos(math.pi * i / 4)), .03, "grau") for i in range(8)]
    for i, f in enumerate(("rot", "gelb", "blau", "gruen")):  # Gondeln an ihrem Platz, leben.js verschiebt sie
        a = math.pi * i / 4
        with gruppe(f"g{i}"), T(1.25 * math.sin(a), -.03, .35 + 1.25 * math.cos(a)): box(0, 0, -.28, .36, .34, .22, f, .07); rot([(0, .14), (.24, 0), (0, 0)], f, 0, 0, -.03); [stab((k * .14, 0, -.2), (k * .14, 0, 0), .015, "weiss") for k in (-1, 1)]
    [stab((k * .75, .25, -1.4), (0, .25, .35), .065, "dgrau") for k in (-1, 1)]; box(.3, -.2, -1.45, 3.2, 1.8, .1, "gruen", .03)
    with gruppe("vorn"):
        zyl(0, 0, .35, .16, .45, "dgrau", "y"); [stab((k * .75, -.3, -1.4), (0, -.3, .35), .065, "dgrau") for k in (-1, 1)]
        zyl(1.25, -.55, -1.05, .5, .7, "weiss"); haut(lambda u, v: ((.62 * (1 - v) + .001) * math.cos(6.283 * u) + 1.25, (.62 * (1 - v) + .001) * math.sin(6.283 * u) - .55, -.72 + .62 * v), "rot", 32, 6, .03); stab((1.25, -.55, -.1), (1.25, -.55, .2), .025, "dgrau")
        platte([(0, 0), (.14, .045), (.28, .09), (.14, .135), (0, .18)], .03, "gelb", 1.25, -.55, .02, r=.005); box(1.2, -1.05, -1.12, .3, .06, .55, "leucht:#ffb84a" if LICHT else "dbraun", .02)
    punkt(1.2, -1.45, -1.1, 6); punkt(0, -.75, .35, 9, (1, .7, .4)); punkt(-.6, -.6, -.9, 6, (1, .55, .35)); punkt(.3, -.8, -1.0, 4)


def tiere():
    kugel(0, .1, -.45, .68, "weiss", (1, .9, 1)); [kugel(k * .45, -.5, -.92, .24, "schwarz", (1, 1.3, .9)) for k in (-1, 1)]; kugel(-.5, -.3, -.15, .2, "schwarz", (.9, .9, 1.7), ry=35)
    pkt("kopf", 0, -.02, .12); pkt("arm", .5, -.3, .05)
    with gruppe("kopf"), T(0, -.05, .45):
        r = .56; kugel(0, 0, 0, r, "weiss"); kugel(0, -r * 1.07, -r * .1, r * .13, "schwarz", (1.2, .8, .8))
        for k in (-1, 1): kugel(k * r * .72, 0, r * .72, r * .32, "schwarz", (1, .6, 1)); kugel(k * r * .22, -r * .85, -r * .28, r * .28, "weiss", (1, .7, .8)); kugel(k * .235, -.46, .1, .15, "schwarz", (1, .5, 1.25), ry=k * 25)
        for k in (-1, 1):
            with gruppe("auge"): kugel(k * .22, -.55, .13, .045, "weiss")
            with gruppe("lid"): rohr([(k * .22 - .06, -.545, .12), (k * .22, -.56, .09), (k * .22 + .06, -.545, .12)], .011, "weiss", weich=True)
    with gruppe("arm"), T(.5, -.3, .05):  # Arm mit Bambus
        kugel(0, 0, -.2, .2, "schwarz", (.9, .9, 1.7), ry=-35); stab((-.15, -.38, -.65), (.22, -.42, .3), .05, "gruen"); [blatt_(.22 + a, -.42, .3 + c, .35, .1, ry=d) for a, c, d in ((0, 0, -40), (-.05, -.1, 200))]


def zusatz(id, leuchten=0):
    """Laternen auf der Scholle, in Schollenmaß."""
    def laterne(x, y, h=.78):
        zyl(x, y, .03, .07, .06, "dgrau"); stab((x, y, 0), (x, y, h), .022, "dgrau"); kugel(x, y, h + .07, .085, "leucht:#ffd98a" if LICHT else "creme"); rot([(0, .07), (.1, 0), (0, 0)], "dgrau", x, y, h + .12); punkt(x, y - .2, h - .06, 7, r=.05)
    for x, y in ((-.95, -.83), (.95, -.83))[:leuchten]:  # niedrige Gartenlampe
        zyl(x, y, .07, .025, .14, "dgrau"); kugel(x, y, .18, .062, "leucht:#ffd98a" if LICHT else "creme"); punkt(x, y - .12, .16, 1.6, r=.04)
    if id == "innenstadt": laterne(-1.02, -.55); laterne(1.02, -.55)
    if id == "tiere":
        stab((.98, -.42, 0), (.98, -.42, .8), .025, "braun"); stab((.98, -.42, .78), (.74, -.42, .84), .022, "braun"); kugel(.75, -.42, .64, .13, "leucht:#ff5a3a" if LICHT else "rot", (1, 1, .85)); [zyl(.75, -.42, .64 + k * .11, .055, .03, "gold") for k in (-1, 1)]; stab((.75, -.42, .75), (.75, -.42, .84), .01, "gold"); stab((.75, -.42, .53), (.75, -.42, .43), .014, "gelb"); punkt(.7, -.7, .6, 11, (1, .5, .28)); punkt(.3, -1.25, .7, 8, (1, .66, .4))


def bewohner(id):
    """Figur, die winkt und spricht."""
    h = 1.75 + .1 * w2(); x = .62 + .16 * w2(); arm = dict(re=(x, -.12, h), li=(-.42, -.12, .72), mund="froh" if int(P * 6) % 2 else "lach")
    if id == "mutter": mensch(hemd="gelb", rock="gelb", **{**FRAU, **arm})
    elif id == "opa": mensch(hemd="gruen", hose="braun", **{**OPA, **arm}); stab((-.45, -.2, .05), (-.44, -.18, .75), .035, "dbraun")
    elif id == "oma": mensch(hemd="lila", rock="lila", **{**OMA, **arm})
    elif id == "matrose": mensch(hemd="weiss", hose="dblau", **{**MANN, **arm}); [ring(0, 0, z, .315, .02, "blau") for z in (.75, .88, 1.01)]; zyl(0, .0, 1.99, .27, .13, "weiss"); zyl(0, 0, 1.93, .29, .05, "dblau"); kugel(0, -.27, 1.94, .035, "gold")
    elif id == "maedchen": mensch(hemd="rosa", rock="rosa", **{**MAED, **arm})
    elif id == "junge": mensch(hemd="orange", hose="gruen", **{**JUNGE, **arm})
    elif id == "mann": mensch(hemd="blau", hose="dgrau", brille="dgrau", **{**MANN, **arm})
    elif id == "aerztin": mensch(hemd="weiss", hose="hblau", **{**FRAU, **arm}); box(.13, -.3, .95, .13, .03, .04, "rot", .005); box(.13, -.3, .95, .04, .03, .13, "rot", .005)
    elif id == "koch": from w_b3berufe import kochmuetze; mensch(hemd="weiss", hose="dgrau", **{**MANN, **arm}); kochmuetze(0, 0, 1.92)
    elif id == "sportlerin": mensch(hemd="rot", hose="schwarz", **{**dict(FRAU, stil="zopf"), **arm}); ring(0, 0, 1.78, .355, .035, "weiss")
