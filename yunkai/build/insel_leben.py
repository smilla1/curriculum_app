"""Bewegte Inselstücke. Jedes Motiv wird je Bild neu gebaut: P = Stelle in der Schleife (0 bis 1), LICHT = Bild nur mit den Lampen der Nacht.
Gerendert über insel.py ORDNER --leben, gepackt über leben_packen.py."""
import math, bpy
from teile import *
from leute import *
from w_y5tiere import kopf_t, blatt_

P, LICHT = 0, False
# id: (Bilder, Bilder je Sekunde, Lichtbilder)
LEBEN = dict(wohnung=(1, 1, 1), innenstadt=(16, 12, 16), schiff=(1, 12, 36), spiele=(48, 10, 48), tiere=(32, 10, 1))
LEUTE, WINKEN = ("wohnung", "innenstadt", "schiff", "spiele", "tiere"), 8
w2 = lambda n=1, v=0: math.sin(2 * math.pi * (P * n + v))


def punkt(x, y, z, watt=8, f=(1, .72, .35), r=.12):
    """Lampe, leuchtet nur im Nachtbild."""
    if not LICHT: return
    l = bpy.data.lights.new("p", "POINT"); l.energy = watt; l.color = f; l.shadow_soft_size = r; o = bpy.data.objects.new("p", l); bpy.context.collection.objects.link(o); o.matrix_world = STAPEL[-1] @ Matrix.Translation((x, y, z))


def wohnung():
    haus(glas="leucht:#ffcf5a" if LICHT else "hblau")
    for k in (-.52, .52): punkt(k, -1.0, .6, 7)
    punkt(0, -.95, .95, 5)


def innenstadt():
    rot([(0, 0), (1.1, 0), (1.2, .1), (1.2, .4), (1.05, .4), (1.05, .28), (0, .28)], "beton"); zyl(0, 0, .3, 1.04, .04, "wasser"); zyl(0, 0, .65, .14, .8, "beton"); rot([(0, 1.0), (.2, 1.0), (.6, 1.2), (.62, 1.27), (.55, 1.25), (0, 1.2)], "beton"); zyl(0, 0, 1.23, .5, .05, "wasser"); stab((0, 0, 1.2), (0, 0, 1.75 + .05 * w2()), .07, "wasser")
    def strahl(p, r, n, v):
        rohr(p, r, "wasser", weich=True); q = kurve_(p)
        for i in range(n): t = (P + i) / n; a = min(len(q) - 1.001, ((t + v) % 1) * (len(q) - 1)); j = int(a); u = a - j; kugel(*[q[j][k] + (q[j + 1][k] - q[j][k]) * u for k in range(3)], r * 1.75, "#c9ecff", (1, 1, 1.25))
    for i in range(7): a = 2 * math.pi * i / 7; h = .07 * w2(1, i / 7); strahl([(0, 0, 1.72), (.22 * math.cos(a), .22 * math.sin(a), 1.9 + h), (.45 * math.cos(a), .45 * math.sin(a), 1.3)], .035, 2, i / 14)
    for i in range(9): a = 2 * math.pi * i / 9; strahl([(.58 * math.cos(a), .58 * math.sin(a), 1.25), (.78 * math.cos(a), .78 * math.sin(a), 1.1 + .03 * w2(1, i / 9)), (.86 * math.cos(a), .86 * math.sin(a), .32)], .04, 3, i / 9)
    for i in range(9):  # Ringe im Wasser
        a = 2 * math.pi * i / 9; t = (P + i / 9) % 1; ring(.84 * math.cos(a), .84 * math.sin(a), .325, .03 + .11 * t, .016 * (1 - t) + .002, "#d9f2ff")
    for i in range(6): a = 2 * math.pi * i / 6; punkt(.7 * math.cos(a), .7 * math.sin(a), .5, 3.5, (.2, .75, 1), .05)
    punkt(0, 0, 1.55, 3, (.3, .8, 1), .05); punkt(0, -.1, 2.1, 4, (.5, .85, 1), .05)


def kurve_(p, n=9):
    a, b, c = p; f = lambda t: tuple(2 * (t - .5) * (t - 1) * a[k] - 4 * t * (t - 1) * b[k] + 2 * t * (t - .5) * c[k] for k in range(3)); return [f(i / (n - 1)) for i in range(n)]


def schiff():
    kugel(0, 0, -.1, .95, "#8d8896", (1.3, 1.0, .4)); [rot([(0, 0), (.52 - .055 * i, 0), (.52 - .055 * (i + 1), .42), (0, .42)], "rot" if i % 2 == 0 else "weiss", 0, 0, .15 + .42 * i) for i in range(5)]
    # die Strahlen selbst zeichnet leben.js, sie reichen über die Nachbarn
    zyl(0, 0, 2.3, .4, .08, "schwarz"); zyl(0, 0, 2.52, .19, .38, "leucht:gelb"); rot([(0, .32), (.3, 0), (0, 0)], "rot", 0, 0, 2.7); kugel(0, 0, 3.06, .06, "gold")
    with T(0, 0, 2.52, rz=180 * P):
        for k in (-1, 1):
            punkt(1.15 * k, 0, -1.2, 9, (1, .85, .5), .3); punkt(.45 * k, 0, -.05, 1.5, (1, .85, .5))


def spiele():
    [ring(0, y, .35, 1.25, .055, "grau", "y") for y in (-.15, .1)]; zyl(0, 0, .35, .16, .45, "dgrau", "y")
    for i in range(8):
        a = 2 * math.pi * i / 8 + .2 + math.pi * P; x, z = 1.25 * math.sin(a), .35 + 1.25 * math.cos(a); f = ("rot", "gelb", "blau", "gruen")[i % 4]
        stab((0, 0, .35), (x, 0, z), .03, "grau")
        with T(x, -.03, z, ry=7 * w2(2, i / 4)): box(0, 0, -.28, .36, .34, .22, f, .07); rot([(0, .14), (.24, 0), (0, 0)], f, 0, 0, -.03); [stab((k * .14, 0, -.2), (k * .14, 0, 0), .015, "weiss") for k in (-1, 1)]
    for i in range(24):  # Lichterkette
        a = 2 * math.pi * i / 24 + math.pi * P; an = (i + int(P * 24)) % 2 == 0; kugel(1.25 * math.sin(a), -.22, .35 + 1.25 * math.cos(a), .045 if not LICHT or not an else .06, ("leucht:#ffd35a" if an else "leucht:#ff7a5a") if LICHT else "creme")
    [stab((k * .75, y, -1.4), (0, y, .35), .065, "dgrau") for k in (-1, 1) for y in (-.3, .25)]; box(.3, -.2, -1.45, 3.2, 1.8, .1, "gruen", .03)
    zyl(1.25, -.55, -1.05, .5, .7, "weiss"); haut(lambda u, v: ((.62 * (1 - v) + .001) * math.cos(6.283 * u) + 1.25, (.62 * (1 - v) + .001) * math.sin(6.283 * u) - .55, -.72 + .62 * v), "rot", 32, 6, .03); stab((1.25, -.55, -.1), (1.25, -.55, .2), .025, "dgrau")
    platte([(0, 0), (.14, .045 + .03 * w2()), (.28, .09 + .05 * w2(1, -.15)), (.14, .135 + .03 * w2()), (0, .18)], .03, "gelb", 1.25, -.55, .02, r=.005); box(1.2, -1.05, -1.12, .3, .06, .55, "leucht:#ffb84a" if LICHT else "dbraun", .02)
    punkt(1.2, -1.45, -1.1, 6); punkt(0, -.75, .35, 9, (1, .7, .4)); punkt(-.6, -.6, -.9, 6, (1, .55, .35)); punkt(.3, -.8, -1.0, 4)


def tiere():
    b = w2(2); kn = w2(4) * (.5 - .5 * math.cos(2 * math.pi * P)); zu = abs(P - .3) < .035 or abs(P - .86) < .035  # atmen, kauen, blinzeln
    kugel(0, .1, -.45, .68, "weiss", (1 + .012 * b, .9 + .015 * b, 1)); [kugel(k * .45, -.5, -.92, .24, "schwarz", (1, 1.3, .9), ry=5 * w2(1, .25 * k)) for k in (-1, 1)]
    kugel(-.5, -.3, -.15, .2, "schwarz", (.9, .9, 1.7), ry=35 + 5 * w2())
    with T(0, -.02, .08 + .012 * b, rx=2.5 * kn, ry=6 * w2(), rz=5 * w2(1, .2)):
        with T(0, -.03, .37):
            r = .56; kugel(0, 0, 0, r, "weiss")
            for k in (-1, 1): kugel(k * r * .72, 0, r * .72, r * .32, "schwarz", (1, .6, 1), ry=(6 * w2(8) if .55 < P < .68 else 0)); kugel(k * r * .22, -r * .85, -r * .28 - .012 * kn, r * .28, "weiss", (1, .7, .8)); kugel(k * .235, -.46, .1, .15, "schwarz", (1, .5, 1.25), ry=k * 25)
            for k in (-1, 1): kugel(k * .22 + .02 * w2(), -.55, .13, .045 if not zu else .012, "weiss")
            kugel(0, -r * 1.07, -r * .1, r * .13, "schwarz", (1.2, .8, .8))
    with T(.5, -.3, .05, ry=-9 * (.5 - .5 * math.cos(2 * math.pi * P)) - 1.5 * kn, rx=0):  # Arm mit Bambus
        kugel(0, 0, -.2, .2, "schwarz", (.9, .9, 1.7), ry=-35); stab((-.15, -.38, -.65), (.22, -.42, .3), .05, "gruen"); [blatt_(.22 + a, -.42, .3 + c, .35, .1, ry=d) for a, c, d in ((0, 0, -40 + 8 * w2(3)), (-.05, -.1, 200 + 8 * w2(3)))]


def zusatz(id):
    """Laternen auf der Scholle, in Schollenmaß."""
    def laterne(x, y, h=.78):
        zyl(x, y, .03, .07, .06, "dgrau"); stab((x, y, 0), (x, y, h), .022, "dgrau"); kugel(x, y, h + .07, .085, "leucht:#ffd98a" if LICHT else "creme"); rot([(0, .07), (.1, 0), (0, 0)], "dgrau", x, y, h + .12); punkt(x, y - .2, h - .06, 7, r=.05)
    if id == "innenstadt": laterne(-1.02, -.55); laterne(1.02, -.55)
    if id == "tiere":
        stab((.98, -.42, 0), (.98, -.42, .8), .025, "braun"); stab((.98, -.42, .78), (.74, -.42, .84), .022, "braun"); kugel(.75, -.42, .64, .13, "leucht:#ff5a3a" if LICHT else "rot", (1, 1, .85)); [zyl(.75, -.42, .64 + k * .11, .055, .03, "gold") for k in (-1, 1)]; stab((.75, -.42, .75), (.75, -.42, .84), .01, "gold"); stab((.75, -.42, .53), (.75, -.42, .43), .014, "gelb"); punkt(.7, -.7, .6, 11, (1, .5, .28)); punkt(.3, -1.25, .7, 8, (1, .66, .4))


def bewohner(id):
    """Figur, die winkt und spricht."""
    h = 1.75 + .1 * w2(); x = .62 + .16 * w2(); m = "froh" if int(P * WINKEN) % 2 else "lach"; arm = dict(re=(x, -.12, h), li=(-.42, -.12, .72), mund=m)
    if id == "wohnung": mensch(hemd="gelb", rock="gelb", **{**FRAU, **arm})
    elif id == "innenstadt": mensch(hemd="gruen", hose="braun", **{**OPA, **arm}); stab((-.45, -.2, .05), (-.44, -.18, .75), .035, "dbraun")
    elif id == "schiff": mensch(hemd="weiss", hose="dblau", **{**MANN, **arm}); [ring(0, 0, z, .315, .02, "blau") for z in (.75, .88, 1.01)]; zyl(0, .0, 1.99, .27, .13, "weiss"); zyl(0, 0, 1.93, .29, .05, "dblau"); kugel(0, -.27, 1.94, .035, "gold")
    elif id == "spiele": mensch(hemd="rosa", rock="rosa", **{**MAED, **arm})
    elif id == "tiere": mensch(hemd="orange", hose="gruen", **{**JUNGE, **arm})
