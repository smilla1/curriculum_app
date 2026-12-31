"""Eigene Motive für die Insel, die es in den Symbolen der Wortwolken nicht gibt. In insel.py mit *name angesprochen."""
import math, random
from w_m8accessoires import *
from sport import figur
from essen import weichform
from modell import kurve
from w_k3medien import filmkamera, mik


def krankenbett():
    """Krankenbett mit weißem Laken, Patient und Infusionsständer."""
    W, F_ = "#f1f3f8", "metall"
    for x in (-.72, .72):
        for y in (-1.08, 1.08): stab((x, y, .16), (x, y, .5 if y < 0 else .55), .05, F_); kugel(x, y, .1, .1, "dgrau", (.6, 1, 1))
        stab((x, -1.08, .42), (x, 1.08, .42), .06, F_)
    for y, h in ((-1.1, .95), (1.12, 1.35)):
        rohr([(-.72, y, .4), (-.72, y, h - .12), (-.6, y, h), (.6, y, h), (.72, y, h - .12), (.72, y, .4)], .055, F_); box(0, y, (h + .5) / 2, 1.24, .05, h - .62, "#a9d8f2", .03)
    box(0, 0, .56, 1.4, 2.08, .24, W, .09); box(0, .74, .78, 1.02, .5, .22, "#ffffff", .1, rx=14)
    # Laken: fällt an den Seiten weich herunter, oben umgeschlagen
    def laken(u, v):
        a = (u - .5) * 2; y = .22 - 1.27 * v; s = min(1, abs(a) / .72); k = max(0, (abs(a) - .72) / .28)
        return (math.copysign(.74 * s + .05 * math.sin(math.pi * k * .5), a), y, .72 + .2 * math.cos(math.pi * .5 * s) ** .8 * (1 - .35 * v) - .4 * k - (.02 + .022 * k) * math.sin(y * 11 + a) * (.3 + k) + .035 * math.sin(4 * a + 5 * v))
    tuch(laken, W, 60, 50, .05); tuch(lambda u, v: (lambda p: (p[0] * 1.02, p[1] + .02, p[2] + .035))(laken(u, v * .2)), "#dfe9f7", 60, 12, .05)
    kopf(0, .66, 1.12, .36, rx=-52, mund="traurig", brauen="sorge", wangen=True); rohr([(.03, .33, .98), (.24, .1, 1.12)], .028, "#ffffff"); kugel(.25, .09, 1.13, .045, "rot")
    # Arm auf dem Laken mit Zugang
    stab((.42, .42, .84), (.6, -.02, .92), .1, "#a9d8f2", .095); stab((.6, -.02, .92), (.5, -.38, .97), .085, "haut", .075); kugel(.48, -.47, .98, .11, "haut"); box(.55, -.2, 1.03, .17, .13, .05, "weiss", .02, rz=-15)
    # Infusion
    x, y, h = 1.12, .35, 2.45; stab((x, y, .1), (x, y, h), .045, F_); stab((x - .3, y, h), (x + .3, y, h), .04, F_)
    for a in range(5): w = math.radians(72 * a + 20); stab((x, y, .14), (x + .32 * math.cos(w), y + .32 * math.sin(w), .09), .04, F_); kugel(x + .32 * math.cos(w), y + .32 * math.sin(w), .05, .06, "dgrau")
    box(x - .24, y - .03, h - .42, .42, .16, .66, "#d9f0ff", .08); box(x - .24, y - .06, h - .52, .35, .15, .4, "#4aa8f0", .06); stab((x - .24, y - .03, h - .74), (x - .24, y - .03, h - .9), .045, "#d9f0ff")
    rohr([(x - .24, y - .03, h - .9), (x - .24, y - .1, 1.2), (x - .12, y - .35, .86), (.78, -.3, .98), (.56, -.2, 1.06)], .025, "#4aa8f0", weich=True)


def welle(w_=80, sx=-.85, sy=-.05, sz_=.2, srz=-95):
    """Brechende Welle über die ganze Scholle, darin ein Wellenreiter."""
    with T(rz=w_): _welle(sx, sy, sz_, srz)


def _welle(sx, sy, sz_, srz):
    p = kurve([(-1.45, .0), (-1.0, .05), (-.55, .16), (-.12, .42), (.2, .85), (.34, 1.35), (.3, 1.78), (.08, 2.05), (-.22, 2.08), (-.42, 1.86)], 7); r = kurve([(-.42, 1.86), (-.36, 2.2), (-.05, 2.42), (.35, 2.32), (.7, 1.85), (.95, 1.15), (1.18, .45), (1.5, .0)], 7)
    def lage(x, z, v):  # v: 0 vorn, 1 hinten; vorn läuft die Welle flach aus
        y = -1.05 + 2.1 * v; t = min(1, v * 1.35); g = .03 + .97 * t * t * (3 - 2 * t); k = 1 - .3 * (max(0, v - .7) / .3) ** 2
        return (x * (.88 + .12 * g) + .1 * (1 - g) - .1, y, z * g * k)
    def flaeche(q, f, von=0, bis=1, d=.05, ab=0):
        n = len(q) - 1
        def fn(u, v):
            s = (von + (bis - von) * u) * n; j = min(n - 1, int(s)); t = s - j; a, b = q[j], q[j + 1]; nx, nz = -(b[1] - a[1]), b[0] - a[0]; l = math.hypot(nx, nz) or 1
            return lage(a[0] + (b[0] - a[0]) * t + nx / l * ab, a[1] + (b[1] - a[1]) * t + nz / l * ab, v)
        return tuch(fn, f, 60, 40, d)
    flaeche(p, "#38a5f5"); flaeche(r, "#1f7fdc")
    for a, b in ((.3, .335), (.44, .475), (.58, .61), (.72, .745)): flaeche(p, "#9bdcff", a, b, .03, .03)
    R = random.Random(4)
    for i in range(34):  # Schaumkrone
        v = i / 33; x, y, z = lage(-.4 + R.uniform(-.06, .06), 1.92 + R.uniform(-.1, .12), v); kugel(x, y, z, R.uniform(.09, .15) * (.5 + .5 * min(1, 2 * v)), "#f4f8ff")
    for i in range(26): v = i / 25; x, y, z = lage(-1.3 + R.uniform(-.1, .1), .02, v); kugel(x, y, z + .02, R.uniform(.05, .11), "#f4f8ff", (1.2, 1, .6))
    for i in range(12): x, y, z = lage(R.uniform(.9, 1.35), .05, i / 11); kugel(x, y, z + .02, R.uniform(.05, .09), "#f4f8ff", (1.2, 1, .6))
    for x, y, z, g in ((-.7, .75, 2.0, .06), (-.85, .5, 1.7, .05), (-.75, .3, 2.05, .045)): kugel(x, y, z, g, "#cdeeff")
    with T(sx, sy, sz_, ry=-10, rx=-12, rz=srz):
        platte([(1.0 * math.cos(t) * (1 if math.cos(t) > 0 else .9), .25 * math.sin(t) * (1 - .22 * math.cos(t))) for t in [2 * math.pi * i / 40 for i in range(40)]], .09, "#ffd23e", 0, 0, 0, rx=0, r=.03); platte([(.85 * math.cos(t), .045 * math.sin(t)) for t in [2 * math.pi * i / 30 for i in range(30)]], .1, "rot", 0, 0, .004, rx=0, r=.01)
        figur(0, 0, .03, .92, K=(.16, 1.42), S=(.08, .94), H=(-.1, .52), A=(((.42, 1.08), (.76, 1.1)), ((-.3, 1.06), (-.62, 1.24))), B=(((.3, .44), (.42, .1)), ((-.36, .42), (-.44, .1))), hemd="rot", hose="dblau", barfuss=True, kurz=True, blick=60, mund="froh")


def hutschuh():
    """Sonnenhut auf dem Ständer, davor rote Schuhe."""
    zyl(-.45, .35, .06, .42, .12, "braun"); stab((-.45, .35, .1), (-.45, .35, 1.35), .07, "braun")
    with T(-.45, .32, 1.35, rx=14, ry=-6): rot(rund([(0, .52), (.36, .5), (.47, .38), (.5, .02), (.98, -.06), (1.02, -.1), (.98, -.13), (0, -.1)]), "#ffd98a"); zyl(0, 0, .1, .515, .17, "blau")
    def einer(): s = Schuh(); s.huelle("rot"); s.sohle("weiss"); s.oeffnung("rot"); s.schnuere(4)
    with T(.45, -.55, .42, rz=-28, s=.85): paar(einer, .78, .22)


def reporter():
    """Reporterin mit Mikrofon vor der Fernsehkamera."""
    mensch(-.8, 0, 0, rz=40, s=1.1, hemd="rot", li=(-.08, -.42, 1.2), mund="o", **FRAU); mik((-.56, -.42, 1.3), (-.42, -.42, 1.6)); filmkamera(.95, -.1, 1.5, .95)


def etagenbett():
    """Etagenbett mit Teddy."""
    from teile import WORT
    WORT["双层床"][0]()
    from w_4zimmer import baer
    with T(-.55, 0, 1.86, rz=10): baer(0, 0, 0, .42)
