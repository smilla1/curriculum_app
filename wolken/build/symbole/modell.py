"""Weich modellierte Formen: verschmolzene Körper (Hände, Socken), Schuhe aus Querschnitten, gewickeltes Baby."""
from leute import *
import werkzeug
HAUT2 = "#f0a53a"  # zweite Hautfarbe, damit sich zwei Hände voneinander abheben


def guss(fn, f, voxel=.022, glatt=8, staerke=.5):
    """Alles, was fn zeichnet, zu einem nahtlosen Körper verschmelzen und glätten."""
    alt = set(bpy.data.objects); fn(); neu = [o for o in bpy.data.objects if o not in alt]
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); inv = werkzeug.STAPEL[-1].inverted(); v, fl = [], []
    for o in neu:
        ev = o.evaluated_get(dg); m = ev.to_mesh(); n = len(v); M = inv @ o.matrix_world
        v += [tuple(M @ p.co) for p in m.vertices]; fl += [tuple(n + i for i in p.vertices) for p in m.polygons]; ev.to_mesh_clear()
    for o in neu: bpy.data.objects.remove(o)
    o = fertig(netz(v, fl), f)
    m = o.modifiers.new("r", "REMESH"); m.mode = "VOXEL"; m.voxel_size = voxel; m.use_smooth_shade = True
    m = o.modifiers.new("g", "SMOOTH"); m.factor = staerke; m.iterations = glatt
    return o


def backen(fn, M):
    """Zeichnet fn und verformt das Ergebnis mit der Matrix M (Objektmatrizen allein können nicht scheren)."""
    alt = set(bpy.data.objects); fn(); neu = [o for o in bpy.data.objects if o not in alt]
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); S = werkzeug.STAPEL[-1]; inv = S.inverted()
    for o in neu:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(S @ M @ inv @ o.matrix_world); mt = o.data.materials[0]
        n = bpy.data.objects.new("b", me); me.materials.clear(); me.materials.append(mt); bpy.context.collection.objects.link(n); bpy.data.objects.remove(o)


def kurve(p, n=10):
    """Catmull-Rom durch beliebig lange Tupel."""
    q = [p[0]] + list(p) + [p[-1]]; e = []
    for a, b, c, d in zip(q, q[1:], q[2:], q[3:]):
        for i in range(n):
            t = i / n; e.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in range(len(b))))
    return e + [tuple(p[-1])]


def kette(p, r, f="haut"):
    """Finger: Glieder durch die Punkte, Radius je Punkt."""
    for i in range(len(p) - 1): stab(p[i], p[i + 1], r[i], f, r[i + 1])


# ---------- Hände: Finger nach +z, Handrücken nach -y, Daumen bei -x; k=-1 spiegelt ----------
def _balg(f, oben=.24):
    kugel(-.02, 0, 0, 1, f, (.27, .13, .3)); stab((-.17, 0, .14), (.17, 0, .1), .115, f); stab((-.02, 0, -.12), (0, 0, -.36), .16, f, .145)
def offene(x=0, y=0, z=0, rx=0, ry=0, rz=0, s=1, k=1, f="haut", aermel="blau"):
    """Offene Hand mit leicht gespreizten Fingern."""
    with T(x, y, z, rx, ry, rz, (k * s, s, s)):
        def form():
            _balg(f); stab((-.14, -.01, -.14), (-.3, -.02, .06), .1, f, .085); stab((-.3, -.02, .06), (-.41, -.03, .25), .083, f, .066)
            for a, l, w_ in ((-.2, .36, -11), (-.07, .44, -3), (.07, .41, 4), (.195, .31, 13)):
                r = math.radians(w_); p = lambda d, b=0: (a + math.sin(r) * d, b, .18 + math.cos(r) * d)
                kette([p(0), p(l * .55, -.012), p(l, .02)], (.078, .068, .056), f)
        guss(form, f, .016, 5)
        if aermel: zyl(0, 0, -.5, .24, .32, aermel, b=.07); zyl(0, 0, -.36, .255, .08, "weiss", b=.035)
def schwurhand(x=0, y=0, z=0, s=1, k=1, f="haut", **kw):
    """Zeige- und Mittelfinger gestreckt, übrige eingeklappt, Daumen darüber (Handfläche nach vorn)."""
    with T(x, y, z, s=(k * s, s, s), **kw):
        def form():
            _balg(f)
            for a, w_, l in ((-.13, -7, .5), (.03, 5, .52)):
                r = math.radians(w_); kette([(a, 0, .16), (a + math.sin(r) * l * .55, 0, .16 + l * .55), (a + math.sin(r) * l, 0, .16 + l)], (.085, .077, .064), f)
        guss(form, f, .016, 5)
        for a in (.12, .25): guss(lambda: kette([(a, -.02, .17), (a, -.15, .17), (a, -.2, .04), (a, -.14, -.03)], (.08, .075, .07, .06), f), f, .016, 4)
        guss(lambda: kette([(-.2, -.02, -.1), (-.22, -.16, .0), (-.02, -.27, .06), (.1, -.285, .08)], (.1, .085, .075, .062), f), f, .016, 4)
def daumenhoch(x=0, y=0, z=0, s=1, k=1, f="haut", aermel="blau"):
    """Faust mit gestrecktem Daumen; Finger zum Betrachter, Ärmel bei +x."""
    with T(x, y, z, s=(k * s, s, s)):
        guss(lambda: (kugel(.05, .05, -.02, 1, f, (.31, .2, .33)), stab((.2, .04, -.02), (.42, .04, -.03), .2, f, .17), kette([(.06, 0, .16), (-.07, -.02, .36), (-.08, -.02, .56), (-.13, -.02, .76)], (.17, .125, .1, .088), f)), f, .018, 6)
        for i in range(4):
            q = .2 - .145 * i; e = (0, .02, .01, -.03)[i]
            guss(lambda: kette([(-.13 - e, .06, q), (-.27 - e, -.08, q), (-.17 - e, -.22, q), (.08, -.225, q - .01), (.14, -.17, q - .01)], (.078, .083, .08, .072, .06), f), f, .016, 4)
        zyl(.66, .04, -.03, .25, .34, aermel, "x", b=.07); zyl(.5, .04, -.03, .265, .08, "weiss", "x", b=.035)
def handschlag(f1="blau", f2="rot"):
    """Zwei rechte Hände: die linke liegt vorn, die rechte dahinter und greift herum. Nichts durchdringt sich."""
    a, b = "haut", HAUT2
    for k, f, y in ((-1, f1, -.13), (1, f2, .15)):
        stab((k * 1.45, y, -.14), (k * 1.12, y, -.07), .3, f, .28); zyl(k * .97, y, -.045, .275, .13, "weiss", "x", b=.05, ry=k * 10)
    def vorn():
        stab((-.95, -.13, -.04), (-.62, -.15, 0), .17, a, .19); kugel(-.3, -.17, 0, 1, a, (.4, .15, .33)); stab((-.1, -.19, .2), (-.12, -.19, -.2), .12, a)
        for z, l, dz in ((.215, .52, -.08), (.07, .6, -.1), (-.075, .56, -.1), (-.21, .44, -.08)): kette([(-.1, -.2, z), (.18, -.25, z - .01), (-.1 + l + .08, -.2, z + dz)], (.085, .078, .062), a)
    guss(vorn, a, .017, 5)
    guss(lambda: kette([(-.45, -.12, .2), (-.24, -.08, .4), (.02, .02, .47), (.2, .08, .42)], (.13, .1, .085, .07), a), a, .017, 5)
    def hinten():
        stab((.95, .15, -.04), (.62, .15, 0), .17, b, .19); kugel(.3, .15, 0, 1, b, (.42, .13, .34)); kugel(-.15, .14, -.08, 1, b, (.4, .1, .24))
    guss(hinten, b, .017, 5)
    # Fingerkuppen greifen unten um die vordere Hand
    for i in range(4): x = -.62 + .15 * i; guss(lambda: kette([(x + .1, .12, -.3), (x + .04, -.08, -.44), (x, -.3, -.4), (x - .02, -.385, -.25)], (.08, .078, .072, .062), b), b, .017, 4)


# ---------- Gewickeltes Baby ----------
TUCH, FALTE = "#dcdae8", "#b3b0c6"
def wickelbaby(x=0, y=0, z=0, s=1, rx=0, ry=0, rz=0, kz=0, kx=0, **kw):
    """Baby, ganz in ein weißes Tuch gewickelt, Unterkante bei z=0. kz/kx drehen den Kopf."""
    P = kurve([(0, 0), (.22, .02), (.4, .22), (.55, .62), (.6, 1.0), (.5, 1.36), (.3, 1.6)], 8)
    def R_(h):
        for (r0, h0), (r1, h1) in zip(P, P[1:]):
            if h <= h1: return r0 + (r1 - r0) * (h - h0) / max(1e-6, h1 - h0)
        return P[-1][0]
    with T(x, y, z, rx, ry, rz, s):
        rot(P + [(0, 1.62)], TUCH, 0, 0, 0)
        def bahn(seite, o, unten, oben):
            """Stoffbahn um den Körper; die Vorderkante läuft schräg."""
            kante = lambda v: math.radians(oben[1] + (unten[1] - oben[1]) * v ** .8); h = lambda v: oben[0] + (unten[0] - oben[0]) * v
            q = lambda a, v: (seite * (R_(h(v)) + o) * math.sin(a), -(R_(h(v)) + o) * math.cos(a), h(v))
            haut(lambda u, v: q(kante(v) - u * math.radians(200), v), TUCH, 50, 24, .035); rohr([q(kante(i / 14) + .02, i / 14) for i in range(15)], .026, FALTE, weich=True)
        bahn(-1, .02, (.12, 30), (1.42, -28)); bahn(1, .055, (.3, 75), (1.44, -25))
        rohr([(math.sin(a) * (R_(.62 - .1 * a) + .095), -math.cos(a) * (R_(.62 - .1 * a) + .095), .62 - .1 * a) for a in (-.35, 0, .4, .8)], .018, FALTE, weich=True)
        with T(0, -.02, 1.92, rx=kx, rz=kz):
            kopf(0, 0, 0, .52, **{**dict(stil="flaum", wangen=True, ohren=False), **kw})
            haut(lambda u, v: (lambda a, b: (.62 * math.sin(a) * math.cos(b), .04 + .6 * math.cos(a), .02 + .64 * math.sin(a) * math.sin(b)))(math.radians(4 + 108 * v), 6.2832 * u), TUCH, 60, 20, .07)
            ring(0, -.17, .02, .565, .075, TUCH, "y")


# ---------- Schuhe aus Querschnitten: (x, halbe Breite, Höhe über Sohle) ----------
HALB = [(-.9, 0, .12), (-.885, .12, .3), (-.8, .22, .56), (-.6, .265, .68), (-.3, .26, .68), (-.08, .255, .62), (.12, .265, .5), (.36, .295, .41), (.62, .31, .35), (.82, .25, .29), (.95, .12, .19), (.975, 0, .1)]
class Schuh:
    def __init__(self, st=HALB, zb=-.28): self.K = kurve(st, 10); self.zb = zb
    def bei(self, x):
        K = self.K
        for a, b in zip(K, K[1:]):
            if x <= b[0] and b[0] > a[0]: t = max(0, (x - a[0]) / (b[0] - a[0])); return a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t
        return K[-1][1:]
    def p(self, x, w_, h, t, auf=0):
        """Punkt der Oberfläche; t: 0 = Sohle rechts, 90 = oben, 180 = Sohle links."""
        c, s = math.cos(math.radians(t)), math.sin(math.radians(t))
        return (x, -(w_ + auf) * math.copysign(abs(c) ** .72, c), self.zb + (h + auf) * abs(s) ** .72)
    def pt(self, x, t, auf=.01): return self.p(x, *self.bei(x), t, auf)
    def huelle(self, f, von=-9, bis=9, auf=0):
        K = [k for k in self.K if von <= k[0] <= bis]; n = 40; v = []; fl = []
        for x, w_, h in K: v += [self.p(x, max(w_, .002), h, 180 * i / n, auf) for i in range(n + 1)]
        N = n + 1
        for j in range(len(K) - 1):
            fl += [(j * N + i, j * N + i + 1, (j + 1) * N + i + 1, (j + 1) * N + i) for i in range(n)] + [(j * N, (j + 1) * N, (j + 1) * N + n, j * N + n)]
        fl += [tuple(range(N)), tuple(range((len(K) - 1) * N, len(K) * N))[::-1]]
        return guss(lambda: fertig(netz(v, fl), f), f, .02, 5)
    def sohle(self, f, d=.12, auf=.035, z=None):
        o = [(x, w_ + auf) for x, w_, h in self.K if w_ > .05]; o = [(self.K[0][0] - auf, 0)] + o + [(self.K[-1][0] + auf, 0)]
        platte([(x, y) for x, y in o] + [(x, -y) for x, y in o[-2:0:-1]], d, f, 0, 0, (self.zb - d / 2 + .02) if z is None else z, rx=0, r=.05)
    def oeffnung(self, f, x=-.47, a=.29, b=.17, r=.045, ry=0):
        z = self.zb + self.bei(x)[1]
        with T(x, 0, z - .02, ry=ry): kugel(0, 0, .0, 1, "#3a2a2a", (a, b, .05)); rohr([(a * math.cos(t), b * math.sin(t), .025) for t in [6.2832 * i / 36 for i in range(36)]], r, f, True)
    def schnuere(self, n=4, f="weiss", x0=-.02, dx=.115, r=.03, w_=38): [rohr([self.pt(x0 + dx * i + .05 * (j / 6), 90 - w_ + 2 * w_ * j / 6, .022) for j in range(7)], r, f, weich=True) for i in range(n)]


def socke(f="rot", streif="weiss"):
    with T(s=(1, .82, 1)):
        guss(lambda: (stab((0, 0, .8), (0, 0, -.35), .32, f, .3), kugel(-.04, 0, -.55, .35, f), stab((.02, 0, -.56), (.62, 0, -.64), .32, f, .27)), f, .03, 14)
        rot([(0, .75), (.33, .75), (.355, .8), (.355, 1.1), (.33, 1.15), (.28, 1.15), (.26, 1.05), (0, 1.02)], f); [rot([(.3, z - .06), (.365, z - .045), (.375, z), (.365, z + .045), (.3, z + .06)], streif) for z in (.92, .68)]
def stiefel(f="#8a4b24", sohle="dbraun", fell="#dccbb0", riemen="gold"):
    st = Schuh([(-.8, 0, .2), (-.785, .14, .34), (-.7, .27, .5), (-.4, .32, .62), (-.05, .31, .55), (.3, .33, .43), (.62, .34, .37), (.86, .27, .31), (.99, .12, .2), (1.01, 0, .1)], -.45)
    guss(lambda: (st.huelle(f), rot([(0, -.42), (.33, -.42), (.33, -.1), (.35, .3), (.39, 1.05), (0, 1.05)], f, -.38, 0, 0), stab((-.3, 0, .0), (.1, 0, -.18), .27, f, .22)), f, .03, 14)
    st.sohle(sohle, .13); box(-.5, 0, -.6, .5, .6, .14, sohle, .06)
    rot(rund([(0, .92), (.42, .9), (.52, 1.0), (.52, 1.18), (.43, 1.28), (.33, 1.26), (.3, 1.12), (0, 1.1)]), fell, -.38, 0, 0)
    if riemen: ring(-.38, 0, .12, .36, .035, riemen, ry=-6); box(-.3, -.38, .13, .15, .06, .15, riemen, .03)
def pumps(f="rot", absatz="#a81822"):
    """Hoher Absatzschuh: Schale entlang der Fußwölbung, vorn geschlossen."""
    # x, Unterkante z, halbe Breite, Höhe, Öffnungswinkel (180 = geschlossen)
    K = kurve([(-.9, .42, .02, .1, 150), (-.88, .37, .13, .2, 128), (-.76, .33, .2, .24, 118), (-.5, .22, .2, .2, 104), (-.2, -.05, .19, .17, 92), (.1, -.33, .22, .15, 90), (.3, -.45, .25, .15, 100), (.42, -.48, .26, .15, 135), (.52, -.495, .26, .15, 176), (.64, -.5, .24, .145, 180), (.85, -.5, .16, .11, 180), (1.0, -.5, .06, .07, 180), (1.03, -.5, .01, .05, 180)], 8)
    def q(u, v):
        i = u * (len(K) - 1); j = min(len(K) - 2, int(i)); t = i - j; x, z, w_, h, m = (a + (b - a) * t for a, b in zip(K[j], K[j + 1])); a = math.radians(min(180, m) * (2 * v - 1)); c = math.cos(a)
        return (x, w_ * math.copysign(abs(math.sin(a)) ** .8, math.sin(a)), z + h * (1 - math.copysign(abs(c) ** .7, c)))
    guss(lambda: tuch(q, f, 88, 40, .05), f, .014, 6)
    rot([(0, -.6), (.05, -.6), (.055, -.52), (.05, -.3), (.075, .05), (.13, .25), (.17, .4), (0, .42)], absatz, -.72, 0, 0)
    tuch(lambda u, v: (lambda p: (p[0], p[1] * 1.05, p[2] - .035))(q(.55 + .43 * u, .5 + (v - .5) * .5)), absatz, 30, 10, .05)
