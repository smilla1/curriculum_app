"""Bausteine aus Runde 2: Schulkind mit Mütze, Gehirn mit Windungen, Daumen, zwei Figuren im Gespräch, Kletterer usw."""
from dinge import *
from essen import weichform
import werkzeug as wz

def kappe_(x, y, z, r, f="#ffc400", schild="#f0343c"):
    """Schulmütze: runde Kappe mit Schirm nach vorn und Knopf."""
    rot(rund([(0, r * .8), (r * .6, r * .68), (r * .97, r * .28), (r, 0), (r * .98, -r * .06)]) + [(0, -r * .06)], f, x, y, z); kugel(x, y, z + r * .8, r * .1, schild)
    haut(lambda u, v: (x + (r * (.98 + .38 * v)) * math.sin((u - .5) * 1.75), y - (r * (.98 + .38 * v * math.cos((u - .5) * 2.2))) * math.cos((u - .5) * 1.75), z + r * (.02 - .05 * v)), schild, 24, 6, .035)
def schulkind(x=0, y=0, z=0, rz=0, s=1, hemd="weiss", ranzen=False, **k):
    """Schulkind mit gelber Mütze und rotem Halstuch."""
    with T(x, y, z, rz=rz, s=s):
        mensch(0, 0, 0, hemd=hemd, kind=True, **{**dict(stil="kurz"), **k}); kappe_(0, .0, 1.42, .355)
        ring(0, -.01, .87, .15, .045, R); [platte([(-.05, 0), (.05, 0), (.1, -.24), (-.04, -.22)], .03, R, a, -.2, .86, ry=b, rx=80, r=.01) for a, b in ((-.03, 14), (.04, -16))]
        if ranzen: box(0, .28, .66, .5, .26, .58, "blau", .1); [rohr([(k_ * .16, .2, .92), (k_ * .17, -.12, .95), (k_ * .2, -.23, .72), (k_ * .2, .05, .45)], .035, "blau", weich=True) for k_ in (-1, 1)]
def gehirn2(x=0, y=0, z=0, s=1, f="#f58fb0", tief="#c2527c", rz=0):
    """Gehirn von der Seite, Stirn links: breite Windungen mit schmalen Furchen."""
    def fur(a, b, c):
        w1 = 5.2 * a + 1.5 * math.sin(4.1 * c + 1.1 + 1.2 * b) + .9 * math.sin(6.3 * b); w2 = 6.4 * c + 1.6 * math.sin(4.3 * a + .4) + .8 * math.sin(5 * b + 1)
        return min(1, abs(math.sin(w1 + .8 * math.sin(w2))) * 1.5) ** .55
    def P(u, v, k0=0):
        t, p = math.pi * v, 2 * math.pi * u; a, b, c = math.sin(t) * math.cos(p), math.sin(t) * math.sin(p), math.cos(t)
        r = k0 or 1 + .2 * (fur(a, b, c) - 1); cc = c if c > -.45 else -.45 + (c + .45) * .35
        return (1.0 * a * r * (1 + .06 * c), .68 * b * r, .8 * cc * r + .04 * math.cos(2.2 * a))
    with T(x, y, z, rz=rz, s=s):
        haut(P, f, 170, 96, .012); haut(lambda u, v: P(u, v, .915), tief, 60, 40, .012)
        haut(lambda u, v: (lambda t, p: (.55 + .42 * math.sin(t) * math.cos(p) * (1 + .06 * math.sin(26 * t)), .42 * math.sin(t) * math.sin(p), -.52 + .27 * math.cos(t) * (1 + .03 * math.sin(26 * t))))(math.pi * v, 2 * math.pi * u), tief, 40, 70, .012)
        rot(rund([(0, -.95), (.12, -.95), (.15, -.6), (.2, -.3), (0, -.25)]), f, .22, 0, 0, ry=-8)
def daumen2(x=0, y=0, z=0, s=1, runter=False, f="haut", aermel="blau"):
    """Kräftige Faust mit Daumen, Finger zeigen zur Kamera."""
    with T(x, y, z, rx=180 if runter else 0, s=s):
        v = 1 if runter else -1
        box(.12, 0, -.12, .95, .62, 1.0, f, .24)
        for i, l in enumerate((.44, .5, .48, .4)): zz = .25 - .245 * i; rohr([(.38, v * .3, zz), (.02, v * .42, zz), (-l * .75, v * .36, zz), (-l * .95, v * .1, zz)], .135, f, weich=True)
        rot(rund([(0, -.42), (.24, -.36), (.27, -.05), (.2, .22), (.185, .45), (.2, .66), (.15, .86), (0, .93)]), f, .02, 0, .58, ry=-7);
        zyl(.78, 0, -.12, .42, .34, "weiss", "x", b=.05); zyl(1.12, 0, -.12, .46, .5, aermel, "x", b=.07)
def paar_(l, r, x=.8, fl=R, fr="blau", wl=62, wr=-62):
    mensch(-x, 0, 0, rz=wl, hemd=fl, **l); mensch(x, 0, 0, rz=wr, hemd=fr, **r)
def pinselschrift(s, g, f, x=0, y=0, z=0, d=.02):
    """Schriftzeichen in Pinselschrift (Ma Shan Zheng, OFL, nur die benötigten Zeichen)."""
    import bpy, os
    o = text(s, g, f, x, y, z, d=d); o.data.font = bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "schrift", "MaShanZheng-Auswahl.ttf"), check_existing=True); return o
def buch_v(x, y, z, s=1, f="blau", auf_=16):
    """Aufgeklapptes Buch, Einband zur Kamera: die Figur dahinter liest."""
    with T(x, y, z, s=s):
        for k in (-1, 1):
            with T(rz=k * auf_): box(k * .5, 0, 0, 1.0, .07, 1.35, f, .03); box(k * .48, .08, 0, .9, .1, 1.22, "weiss", .02)
        zyl(0, -.03, 0, .075, 1.35, f); box(.5, -.18, .2, .5, .03, .12, "weiss", .01, rz=auf_)
def rand_(b, h, y, f="schwarz", r=.09): rohr([(x, y, z) for x, z in ((-b, h * .5), (-b * .75, h), (b * .75, h), (b, h * .5), (b, -h * .5), (b * .75, -h), (-b * .75, -h), (-b, -h * .5))], r, f, zu=True, weich=True)
def polizei(x=0, y=0, z=0, s=1, rz=0, **k):
    """Polizist mit Schirmmütze, Abzeichen, Funkgerät."""
    with T(x, y, z, s=s, rz=rz):
        mensch(0, 0, 0, **{**dict(hemd="#2f6fd6", hose="#1d2f63"), **MANN, **k}); D = "#1d2f63"
        rot([(0, .26), (.35, .25), (.52, .19), (.53, .13), (.4, 0), (0, 0)], D, 0, 0, 1.86); zyl(0, 0, 1.86, .405, .12, "weiss"); haut(lambda u, v: ((.4 + .2 * v) * math.sin((u - .5) * 2.0), -(.4 + .2 * v * math.cos((u - .5) * 2.4)) * math.cos((u - .5) * 2.0), 1.81 - .05 * v), "schwarz", 20, 5, .03)
        zyl(0, -.44, 2.0, .085, .05, "gold", "y"); zyl(0, 0, .6, .285, .09, "schwarz"); box(0, -.29, .6, .13, .04, .1, "gold", .015); zyl(.13, -.27, 1.02, .065, .05, "gold", "y"); box(-.15, -.27, 1.0, .1, .08, .2, "schwarz", .02)
def stiefel(x=0, y=0, z=0, s=1, rz=0, f="#a5673f", sohle="#23222b", band=R):
    """Bergstiefel, Spitze nach links."""
    with T(x, y, z, rz=rz, s=s):
        L = [(-1.02, .12, .14), (-.98, .27, .3), (-.8, .36, .42), (-.45, .37, .5), (-.1, .32, .68), (.2, .3, .78), (.5, .32, .78), (.7, .3, .7), (.8, .2, .6), (.86, .04, .3)]
        def P(u, v):
            t = v * (len(L) - 1); i = min(int(t), len(L) - 2); q = t - i; a = [L[i][j] + (L[i + 1][j] - L[i][j]) * q for j in range(3)]; w_ = math.pi * 2 * u; c, d = math.cos(w_), math.sin(w_)
            return (a[0], a[1] * abs(c) ** .7 * (1 if c > 0 else -1), max(0, a[2] * abs(d) ** .75) if d > 0 else 0)
        haut(P, f, 40, 32, .02); haut(lambda u, v: (.33 + (.4 + .03 * v) * math.cos(6.283 * u) - .04 * v, .29 * math.sin(6.283 * u), .5 + .85 * v), f, 36, 10, .07); ring(.29, 0, 1.36, .37, .085, "dgrau", "z")
        platte(weichform([(-1.1, 0), (-.75, .38), (-.1, .32), (.5, .36), (.88, .2), (.88, -.2), (.5, -.36), (-.1, -.32), (-.75, -.38)], 5), .16, sohle, 0, 0, -.06, rx=0, r=.04); [box(-.85 + .24 * i, 0, -.17, .13, .56, .12, sohle, .03) for i in range(8)]
        platte(weichform([(-1.04, .0), (-.8, .33), (-.45, .37), (-.45, -.37), (-.8, -.33)], 4), .16, "#4a4754", 0, 0, .08, rx=0, r=.05)
        for i in range(5): a, b = -.42 + .09 * i, .53 + .17 * i; rohr([(a + .05, -.24, b - .06), (a - .05, 0, b + .02), (a + .05, .24, b - .06)], .035, band, weich=True)
def verschmelzen(fn, f, voxel=.028, glaetten=10):
    """Alles, was fn() baut, zu einer glatten Form verschmelzen (Voxel-Remesh)."""
    import bpy, bmesh
    vor = set(bpy.data.objects); fn(); neu = [o for o in bpy.data.objects if o not in vor]; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); bm = bmesh.new()
    for o in neu:
        e = o.evaluated_get(dg); m = e.to_mesh(); m.transform(o.matrix_world); bm.from_mesh(m); e.to_mesh_clear()
    me = bpy.data.meshes.new("eins"); bm.to_mesh(me); bm.free(); [bpy.data.objects.remove(o) for o in neu]
    o = bpy.data.objects.new("eins", me); bpy.context.collection.objects.link(o); me.materials.clear(); me.materials.append(wz.mat(f))
    r = o.modifiers.new("r", "REMESH"); r.mode = "VOXEL"; r.voxel_size = voxel; r.use_smooth_shade = True; g = o.modifiers.new("g", "SMOOTH"); g.factor = .5; g.iterations = glaetten; return o
def daumenhand(runter=False, f="haut", aermel="blau"):
    """Anatomische Faust mit Daumen: Handballen, vier gebeugte Finger mit Gelenken, Daumen mit zwei Gliedern."""
    k = -1 if runter else 1; Z = lambda p: (p[0], p[1], k * p[2])
    def bau():
        g = lambda p, q, r, r2=None: stab(Z(p), Z(q), r, f, r2)
        g((-.3, .12, .3), (.5, .05, .12), .27, .3); g((-.32, .12, .02), (.5, .05, -.08), .27, .3); g((-.26, .12, -.32), (.5, .05, -.22), .24, .27)
        g((.45, .02, -.03), (1.05, .02, -.06), .33, .3)
        g((.42, -.1, -.05), (.2, -.2, .32), .27, .24); g((.2, -.18, .3), (.06, -.14, .8), .23, .19); g((.06, -.14, .8), (-.0, -.1, 1.08), .19, .195); g((-.0, -.1, 1.08), (-.05, -.06, 1.27), .195, .15); kugel(*Z((.06, -.14, .8)), .205, f)
        for z, r, l in ((.3, .15, .0), (.02, .158, .06), (-.26, .15, .03), (-.51, .128, -.06)):
            a, b, c, d = (-.38, .12, z), (-.72 - l, -.1, z - .01), (-.5 - l * .5, -.4, z - .02), (.02, -.36, z - .03)
            g(a, b, r * 1.02, r); g(b, c, r * 1.03, r * .97); g(c, d, r * .97, r * .84)
    verschmelzen(bau, f, .022, 5)
    zyl(1.02, .02, k * -.06, .37, .2, "weiss", "x", b=.05); zyl(1.32, .02, k * -.06, .42, .5, aermel, "x", b=.07)
def feuerball(x, y, z, s=1, seed=2):
    """Explosion: Flammenzungen in alle Richtungen, heller Kern, Rauchballen und Trümmer."""
    q = random.Random(seed)
    with T(x, y, z, s=s):
        for n, l0, l1, r, f, yy in ((13, 1.0, 1.42, .3, R, .12), (11, .72, 1.05, .27, "orange", -.08), (9, .45, .72, .24, "gelb", -.3)):
            for i in range(n): a = 2 * math.pi * (i + q.uniform(-.25, .25)) / n; l = q.uniform(l0, l1); stab((.18 * math.cos(a), yy, .18 * math.sin(a)), (l * math.cos(a), yy - .12, l * math.sin(a)), r, f, .012)
        kugel(0, -.42, 0, .36, "#ffe98a", (1, .6, 1))
        for a, d, r in ((-160, 1.0, .3), (-135, .98, .36), (-108, .95, .33), (-75, .95, .34), (-48, 1.0, .37), (-22, 1.02, .28)): a = math.radians(a); kugel(d * math.cos(a), -.18, d * .8 * math.sin(a), r, "#565262"); kugel(d * 1.12 * math.cos(a) + .1, -.05, d * .8 * math.sin(a) + .2, r * .7, "#74707f")
