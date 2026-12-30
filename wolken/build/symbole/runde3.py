"""Bausteine der Überarbeitung Ende Dezember 2026: bewegliche Sportfigur, Globus mit echten Kontinenten, Gehirn, Fuß, Käfer …"""
from modell import *
from handmodell import hand3, HOCH, ZEIG, FAUST, OFFEN
import random


def zu(mx, my, rz, p, s=1, mz=0):
    """Weltpunkt p im Koordinatensystem einer mit rz gedrehten Figur bei (mx, my, mz)."""
    a = math.radians(-rz); x, y = p[0] - mx, p[1] - my
    return ((x * math.cos(a) - y * math.sin(a)) / s, (x * math.sin(a) + y * math.cos(a)) / s, (p[2] - mz) / s)


def daumen_hoch(x, y, z, s=1, runter=False, aermel="blau", arm=.4):
    """Daumen hoch, Ärmel links; runter: Daumen nach unten, Ärmel rechts."""
    hand3(h=HOCH, spiegel=True, x=x, y=y, z=z, rz=180, ry=90 if runter else -90, s=s, dick=.03, arm=arm, aermel=aermel)


# ---------- Sportfigur: Gelenkwinkel statt Punkte, dadurch immer gleich lange Glieder ----------
OA, UA, OS, US, RUMPF, HALS = .33, .31, .42, .42, .56, .43
def ath(x=0, y=0, z=0, s=1, lean=0, arme=((-20, 20), (20, 50)), beine=((15, 5), (-15, -30)), hemd="rot", hose="weiss", lang=False, aermel=False, schuh="#3b3f58", socke="weiss", barfuss=False, oben=True,
        blick=62, neig=0, frei=False, arm=1, kufe=None, ry=0, boden=0, kopf_=True, kappe=None, **kw):
    """Figur von der Seite, schaut nach +x. Winkel in Grad: 0 = hängt nach unten, 90 = nach vorn, 180 = nach oben.
    Erster Arm/erstes Bein liegt zur Kamera. Arm: (Oberarm, Unterarm, Abstand Ellbogen, Abstand Hand). Bein: (Oberschenkel, Unterschenkel, Fußneigung).
    Der Fuß steht immer im rechten Winkel zum Unterschenkel, nach hinten gehobene Füße zeigen also nach unten. Liefert die Weltpunkte der Hände und Füße."""
    r = math.radians; ri = lambda a: Vector((math.sin(r(a)), 0, -math.cos(r(a)))); Y = lambda v, d: Vector((v.x, d, v.z)); punkte = {}
    H = Vector((0, 0, 0)); S = H + Vector((math.sin(r(lean)), 0, math.cos(r(lean)))) * RUMPF; K = S + Vector((math.sin(r(lean * .55 + neig)), 0, math.cos(r(lean * .55 + neig)))) * HALS
    bein = []
    for k, b in zip((-1, 1), beine):
        t, u = b[:2]; f = b[2] if len(b) > 2 else 0; h = Y(H, k * .115); g = h + ri(t) * OS; e = g + ri(u) * US; bein.append((k, h, g, e, Vector((math.cos(r(u + f)), 0, math.sin(r(u + f)))), ri(u)))
    if not frei: z = boden + s * (.13 - min(min(e.z, e.z + d.z * .24) for _, _, _, e, d, _ in bein))
    rumpf_f = hemd if oben else "haut"
    with T(x, y, z, ry=ry, s=s):
        def leib():
            for k in (-1, 1): stab(Y(H + (S - H) * .12, k * .07), Y(S - (S - H) * .08, k * .1), .185, rumpf_f, .165)
            for k, a in zip((-1, 1), arme):
                sch = Y(S, k * .2); e = sch + ri(a[0]) * OA * arm; e.y += k * (a[2] if len(a) > 2 else .05)
                stab(Y(S, k * .1), sch, .13, rumpf_f, .115); oben and stab(sch, sch + (e - sch) * (1 if aermel else .55), .105, rumpf_f, .1)
        guss(leib, rumpf_f, .022, 7)
        for k, a, n in zip((-1, 1), arme, ("hand_v", "hand_h")):
            sch = Y(S, k * .2); e = sch + ri(a[0]) * OA * arm; e.y += k * (a[2] if len(a) > 2 else .05); h = e + ri(a[1]) * UA * arm; h.y += k * (a[3] if len(a) > 3 else 0)
            f = hemd if aermel else "haut"
            guss(lambda: (stab(sch, e, .078, f, .07), stab(e, e + (h - e) * .9, .07, f, .055)), f, .016, 4)
            d = (h - e).normalized(); guss(lambda: (kugel(*(h + d * .03), .098, "haut"), stab(h, h + Vector((d.z * .06, 0, -d.x * .06)) + d * .1, .04, "haut")), "haut", .014, 4); punkte[n] = STAPEL[-1] @ (h + d * .05)
        def hosen():
            for k, h, g, e, fd, ud in bein:
                stab(Y(H, k * .06) + Vector((0, 0, .06)), h, .175, hose, .165); stab(h, h + (g - h) * (1 if lang else .62), .15, hose, .112 if lang else .135)
                if lang: stab(g, g + (e - g) * .86, .112, hose, .095)
        guss(hosen, hose, .02, 6)
        for (k, h, g, e, fd, ud), n in zip(bein, ("fuss_v", "fuss_h")):
            if not lang: guss(lambda: (stab(h, g, .11, "haut", .092), stab(g, g + (e - g) * .35, .09, "haut", .094), stab(g + (e - g) * .35, e, .094, "haut", .06)), "haut", .016, 5)
            if not lang and not barfuss: stab(g + (e - g) * .62, e, .088, socke, .072)
            f = "haut" if barfuss else schuh
            guss(lambda: (stab(e - ud * .02, e + ud * .03 - fd * .045, .085, f, .082), stab(e + ud * .045 - fd * .06, e + ud * .06 + fd * .2, .078, f, .068), stab(e, e + ud * .05 + fd * .13, .075, f, .065)), f, .014, 5)
            if kufe: a, b = e + ud * .185 - fd * .19, e + ud * .185 + fd * .33; stab(a, b, .022, kufe); [stab(e + ud * .1 + fd * q, e + ud * .185 + fd * q, .025, kufe) for q in (-.07, .17)]
            punkte[n] = STAPEL[-1] @ (e + fd * .15)
        if kopf_: kopf(K.x, 0, K.z, .33, rz=blick, **{**MANN, **kw})
        if kappe:  # Badekappe, sitzt wie das Haar
            with T(K.x, 0, K.z, rz=blick, s=.33):
                with T(0, .04, .06, rx=-30): rot([(0, 1.08)] + [(1.08 * math.sin(math.radians(a)), 1.08 * math.cos(math.radians(a))) for a in range(6, 97, 6)] + [(.88, -.1)], kappe)
        punkte.update(kopf=STAPEL[-1] @ K, brust=STAPEL[-1] @ (S * .6 + H * .4), hals=STAPEL[-1] @ S)
    return punkte
LAUFEN = dict(lean=13, arme=((-48, 48), (42, 128)), beine=((66, -6), (-24, -88)))


# ---------- Erdkugel mit echten Kontinenten ----------
def erdball(x=0, y=0, z=0, s=1, lon=95, kipp=14):
    """Blick auf Asien (lon = Länge in der Bildmitte)."""
    from w_y2karten import K as KARTE
    from w_y1weltraum import flaeche
    with T(x, y, z, s=s, rx=kipp):
        kugel(0, 0, 0, 1, "#3f9df0")
        def p(a, b, r=1.012): a = math.radians(a - lon); b = math.radians(b); return (r * math.cos(b) * math.sin(a), -r * math.cos(b) * math.cos(a), r * math.sin(b))
        for k, rs in KARTE["welt"].items():
            for r in rs: flaeche(r, p, "weiss" if k == "ant" else "gruen")
def globus3(x=0, y=0, z=0, s=1):
    with T(x, y, z, s=s): erdball(0, 0, 0, .95); ring(0, 0, 0, 1.08, .05, "gold", "y"); stab((0, 0, -1.05), (0, 0, -1.4), .07, "gold"); zyl(0, 0, -1.42, .5, .1, "dbraun")


# ---------- Gehirn: Furchen folgen den Nulllinien zufälliger Wellen, das ergibt gewundene, gleich breite Wülste ----------
def gehirn3(x=0, y=0, z=0, s=1, f="#f28fae", tief="#c9567f", rz=0):
    q = random.Random(11); W = []
    for _ in range(26):
        v = Vector([q.gauss(0, 1) for _ in range(3)]).normalized() * q.uniform(8.6, 10.2); W.append((v, q.uniform(0, 6.283)))
    def welle(p): return sum(math.cos(v.dot(p) + a) for v, a in W) / math.sqrt(13)
    def furche(p):
        h = min(1, abs(welle(p)) * 2.1) ** .5
        l = p.z - (-.16 + .42 * (p.x + .55)); q_ = abs(l) * 9 if -.62 < p.x < .38 and p.y < 0 else 9; return min(h, max(.0, min(1, q_ ** .6)))  # seitliche Furche über dem Schläfenlappen
    def P(u, v):
        t, a = math.pi * (.002 + .996 * v), 6.28318 * u; p = Vector((math.sin(t) * math.cos(a), math.sin(t) * math.sin(a), math.cos(t))); r = 1 - .15 * (1 - furche(p))
        c = p.z if p.z > -.5 else -.5 + (p.z + .5) * .45; voll = 1 + .07 * math.cos(2 * (p.x + .2)); return (1.04 * p.x * r, .74 * p.y * r * voll, (.8 * c + .05 * (1 - p.x * p.x)) * r)
    with T(x, y, z, rz=rz, s=s):
        haut(P, f, 260, 150, .004)
        kugel(.62, .02, -.5, 1, tief, (.36, .42, .24), ry=14)
        for i in range(6): t = -.75 + .3 * i; c = math.sqrt(1 - t * t); rohr([(.62 + .4 * c * math.cos(a) + .05 * t, .02 + .47 * c * math.sin(a), -.5 + .24 * t - .1 * c * math.cos(a)) for a in [6.283 * j / 40 for j in range(40)]], .042, f, zu=True)
        guss(lambda: (stab((.22, 0, -.45), (.3, 0, -.78), .16, tief, .13), stab((.3, 0, -.78), (.38, 0, -1.08), .13, tief, .1)), "#e9a3b6", .025, 4)


# ---------- Fuß ----------
def fuss3(f="haut", x=0, y=0, z=0, s=1):
    """Fuß von der Seite, Zehen links. Knöchel bei (.5, -.3, .0)."""
    with T(x, y, z, s=s):
        def form():
            stab((.5, 0, 1.45), (.52, 0, .2), .34, f, .235)
            stab((.52, 0, .25), (.6, 0, -.2), .25, f, .27); kugel(.72, 0, -.3, .28, f, (1, .95, .95)); stab((.64, 0, -.34), (.0, .02, -.36), .235, f, .2)
            stab((.42, 0, .1), (-.38, .08, -.26), .27, f, .21); stab((.42, .05, .0), (-.25, -.16, -.34), .22, f, .17); stab((.0, .0, -.36), (-.45, .13, -.4), .2, f, .19); stab((.0, -.1, -.38), (-.3, -.2, -.42), .17, f, .15)
            for yz, l, r in ((.2, .95, .15), (.01, .95, .108), (-.12, .89, .102), (-.23, .81, .096), (-.31, .71, .09)): stab((-.4, yz * .85, -.36), (-l + .1, yz, -.42), r * 1.12, f, r)
            kugel(.5, -.235, -.02, .1, f, (1, .7, 1))
        guss(form, f, .02, 5)
        for yz, l, r in ((.2, .95, .15), (.01, .95, .108), (-.12, .89, .102), (-.23, .81, .096), (-.31, .71, .09)): kugel(-l + .03, yz, -.42 + r * .78, r * .55, "#ffe3b0", (1.05, .9, .35), ry=-28)


def kaefer(x, y, z, s=1, f="rot", punkt="schwarz", kopf_="schwarz", rz=0):
    """Marienkäfer von der Seite, Kopf links."""
    with T(x, y, z, rz=rz, s=s):
        for k in (-1, 1): [rohr([(a, k * .42, .16), (a - .02, k * .66, .2), (a - .04, k * .76, 0)], .045, kopf_, weich=True) for a in (-.42, 0, .42)]; rohr([(-.86, k * .12, .5), (-1.02, k * .2, .74), (-1.18, k * .24, .8)], .03, kopf_, weich=True); kugel(-1.18, k * .24, .8, .055, kopf_)
        kugel(-.76, 0, .33, .29, kopf_, (.9, 1.1, .95)); [kugel(-.95, k * .17, .42, .07, "weiss") for k in (-1, 1)]
        rot([(0, .82)] + [(.78 * math.sin(math.radians(a)), .1 + .72 * math.cos(math.radians(a))) for a in range(8, 91, 6)] + [(.74, .05), (0, .05)], f)
        P = lambda a, b, r=1.0: (.78 * r * math.sin(math.radians(a)) * math.cos(math.radians(b)), .78 * r * math.sin(math.radians(a)) * math.sin(math.radians(b)), .1 + .72 * r * math.cos(math.radians(a)))
        rohr([P(a, b, 1.0) for a, b in ((80, 180), (50, 180), (20, 180), (0, 0), (20, 0), (50, 0), (85, 0))], .022, kopf_, weich=True)
        for a, b in ((58, -58), (42, -125), (62, -98), (38, -35), (74, -145), (76, -32), (50, 60), (50, 120)):
            m = Vector(P(a, b)); n = Vector((m.x / .78 ** 2, m.y / .78 ** 2, (m.z - .1) / .72 ** 2)).normalized(); o = kugel(0, 0, 0, 1, punkt); o.matrix_world = STAPEL[-1] @ Matrix.Translation(m) @ n.to_track_quat("Z", "Y").to_matrix().to_4x4() @ Matrix.Diagonal((.13, .13, .03, 1))


def windlinien(x=0, y=0, z=0, s=1, f="hblau", r=.065):
    """Drei Böen: gerade Linie, die in einem runden Bogen ausläuft; die Bögen berühren sich nicht."""
    for a, l, R_, oben in ((.42, .35, .27, 1), (-.02, .95, .27, 1), (-.42, .25, .24, -1)):
        p = [(-1.3 + (l + 1.3) * i / 12, 0, a) for i in range(12)] + [(l + R_ * math.sin(t), 0, a + oben * (R_ - R_ * math.cos(t))) for t in [math.radians(250) * i / 24 for i in range(25)]]
        rohr([(x + s * b, y, z + s * d) for b, _, d in p], r * s, f, weich=True); [kugel(x + s * p[i][0], y, z + s * p[i][2], r * s, f) for i in (0, -1)]


def eisschlaeger(x=0, y=0, z=0, s=1, k=1, holz="#d9a25c"):
    """Eishockeyschläger: flacher Schaft, gebogene Kelle mit Band. k = Seite der Kelle; Ferse im Nullpunkt."""
    with T(x, y, z, s=(s * k, s, s)):
        a = math.radians(24); d = Vector((-math.sin(a), 0, math.cos(a))); q = Vector((d.z, 0, -d.x)); P = lambda l, w_: tuple((d * l + q * w_).xz)
        platte([P(.02, -.07), P(.02, .07), P(2.45, .07), P(2.45, -.07)], .1, holz, r=.025); platte([P(2.0, -.078), P(2.0, .078), P(2.47, .078), P(2.47, -.078)], .115, "schwarz", r=.03)
        kelle = kurve([(-.11, .16), (.12, .13), (.45, .15), (.78, .25), (.86, .16), (.8, .0), (.5, -.13), (.1, -.16), (-.08, -.1), (-.11, .16)], 6)[:-1]
        platte(kelle, .085, holz, r=.03); platte([p for p in kurve([(.3, .152), (.45, .16), (.78, .262), (.875, .165), (.812, -.01), (.5, -.142), (.3, -.158)], 6)], .1, "schwarz", r=.03)


def golfschlaeger(x=0, y=0, z=0, s=1, k=1, driver=False):
    """Schlägerkopf im Nullpunkt, Schaft geneigt. k = Seite des Kopfes."""
    a = math.radians(20); d = Vector((-math.sin(a), 0, math.cos(a))); n = lambda l: tuple(d * l)
    with T(x, y, z, s=(s * k, s, s)):
        stab(n(.12), n(2.1), .026, "metall", .034); stab(n(1.95), n(2.75), .05, "schwarz", .068); [stab(n(2.0 + .11 * i), n(2.012 + .11 * i), .058 + .0025 * i, "dgrau") for i in range(7)]; stab(n(.06), n(.3), .058, "schwarz" if driver else "stahl", .045)
        if driver:
            guss(lambda: (kugel(.3, .12, .02, 1, "schwarz", (.36, .36, .19)), kugel(.24, -.05, .0, 1, "schwarz", (.34, .2, .17)), kugel(.02, 0, .04, .1, "schwarz")), "#2f3350", .018, 6)
            platte(weichform_([(-.02, -.1), (.02, .1), (.28, .15), (.52, .09), (.52, -.07), (.26, -.14)]), .05, "stahl", 0, -.25, .0, r=.02); [stab((.1, -.28, h), (.42, -.28, h), .008, "dgrau") for h in (-.05, .0, .05)]
        else:
            platte(weichform_([(-.05, -.12), (-.05, .06), (.1, .1), (.42, .32), (.58, .3), (.62, .05), (.52, -.13), (.2, -.17)]), .1, "stahl", 0, 0, 0, r=.035); [stab((.12, -.055, h), (.44, -.055, h), .009, "dgrau") for h in (-.08, -.02, .04)]
def weichform_(p): from essen import weichform; return weichform(p)


def pistole(x, y, z, s=1, rz=0, f="#3a3f58"):
    """Zeigt nach -x."""
    with T(x, y, z, rz=rz, s=s): box(-.28, 0, .1, .85, .14, .2, f, .04); stab((-.7, 0, .12), (-.76, 0, .12), .05, "schwarz"); box(.06, 0, -.16, .2, .13, .42, f, .05, ry=-14); ring(-.13, 0, -.04, .09, .022, f, "y")


def brocken(x, y, z, r, f="#a9adbd", seed=1):
    """Runder Stein mit sanften Dellen."""
    q = random.Random(seed); W = [(Vector([q.gauss(0, 1) for _ in range(3)]).normalized() * q.uniform(1.4, 2.6), q.uniform(0, 6.28)) for _ in range(6)]
    def P(u, v):
        t, a = math.pi * (.002 + .996 * v), 6.28318 * u; p = Vector((math.sin(t) * math.cos(a), math.sin(t) * math.sin(a), math.cos(t))); k = 1 + .075 * sum(math.cos(w_.dot(p) + b) for w_, b in W); return (x + r * k * p.x * 1.08, y + r * k * p.y, z + r * k * p.z * .92)
    haut(P, f, 48, 28, .004)


def liegebaby(x, y, z, s=.4, kipp=-62, kz=30, **kw):
    """Weiß gewickeltes Baby, liegt im Arm, Kopf rechts, Gesicht nach oben. x, y, z = Körpermitte."""
    with T(x, y, z, rx=kipp, rz=-90): wickelbaby(0, 0, -1.05 * s, s=s, kz=kz, **{**dict(augen="zu", mund="klein"), **kw})


# ---------- Runde 4 ----------
def gabel4(x=0, y=0, z=0, s=1, rz=0, f="metall"):
    """Gabel aus einem Stück: flacher Umriss, verschmolzen, danach gebogen. Liegt in der x-y-Ebene, Zinken bei +y."""
    zx = (-.279, -.093, .093, .279)
    R_ = kurve([(-1.62, .15), (-1.3, .142), (-.9, .105), (-.5, .072), (-.15, .062), (.05, .085), (.2, .17), (.34, .28), (.48, .335), (.62, .342)], 8)
    def form():
        ende = [(.15 * math.cos(w), -1.62 + .13 * math.sin(w)) for w in [math.radians(a) for a in range(180, 361, 15)]]
        platte(ende + [(b, a) for a, b in R_[1:]] + [(-b, a) for a, b in R_[:0:-1]], .1, f, rx=0, r=.03)
        for m in zx: platte([(m - .063, .5), (m + .063, .5), (m * 1.0 + .058, 1.0), (m * .98 + .036, 1.5), (m * .98 + .014, 1.55), (m * .98 - .014, 1.55), (m * .98 - .036, 1.5), (m - .058, 1.0)], .1, f, rx=0, r=.03)
    with T(0, 0, 0): o = guss(form, f, .0135, 5)
    o = [q for q in bpy.data.objects if q.type == "MESH"][-1]
    bpy.context.view_layer.update(); ev = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); m = ev.to_mesh(); M = STAPEL[-1].inverted() @ o.matrix_world
    v = [M @ p.co for p in m.vertices]; fl = [tuple(p.vertices) for p in m.polygons]; ev.to_mesh_clear(); bpy.data.objects.remove(o)
    def bieg(p):
        a, b, c = p; k = max(0, min(1, (b + .1) / .5)); k = k * k * (3 - 2 * k); hoch = .16 * math.sin(math.pi * max(0, min(1, (b + 1.6) / 1.9))) ** 2
        kopf_ = -.13 * math.sin(math.pi * max(0, min(1, (b + .1) / 1.6))) ** 2 + .16 * max(0, b - .7) ** 2
        return (a, b, c * (1 - .25 * k) + hoch + kopf_ + .5 * a * a * k * math.exp(-max(0, b - .4) ** 2 * 2.2))
    with T(x, y, z, rz=rz, s=s): o = fertig(netz([bieg(p) for p in v], fl), f)
    for p in o.data.polygons: p.use_smooth = True
    return o


def huelle(punkte, f, fase=.03):
    """Kantiger Fels: konvexe Hülle um die Punkte, Kanten leicht gebrochen."""
    import bmesh
    b = bmesh.new(); [b.verts.new(p) for p in punkte]; r = bmesh.ops.convex_hull(b, input=b.verts); bmesh.ops.delete(b, geom=list({g for g in r["geom_interior"] + r["geom_unused"] if isinstance(g, bmesh.types.BMVert)}), context="VERTS")
    bmesh.ops.dissolve_limit(b, angle_limit=math.radians(9), verts=b.verts, edges=b.edges); b.verts.index_update()
    v = [tuple(p.co) for p in b.verts]; fl = [tuple(p.index for p in q.verts) for q in b.faces]; b.free(); return flach(fertig(netz(v, fl), f, kante=fase))
def flach(o):
    for p in o.data.polygons: p.use_smooth = False
    for m in [m for m in o.modifiers if m.type in ("SUBSURF", "WEIGHTED_NORMAL", "SMOOTH")]: o.modifiers.remove(m)
    return o
def felsstein(x, y, z, r, seed=1, f="#9a9298"):
    q = random.Random(seed); P = []
    while len(P) < 13:
        v = Vector([q.gauss(0, 1) for _ in range(3)]).normalized()
        if all((v - w_).length > .62 for w_ in P): P.append(v)
    huelle([(x + r * v.x * 1.12, y + r * v.y, z + r * v.z * .92) for v in P], f, r * .07)
def felswand(f="#8f7f76"):
    """Berg aus Haupt- und Nebengipfel mit Graten, rechts steil. Unregelmäßige Ringe, flach schattiert."""
    def gipfel(cx, cy, h1, r1, seed, n=13, m=7):
        q = random.Random(seed); v, fl = [], []; ph = [q.uniform(.86, 1.16) for _ in range(n)]
        for j in range(m):
            t = j / m; h = -1.0 + (h1 + 1.0) * t; r = r1 * (1 - t) ** .85
            for i in range(n):
                a = 2 * math.pi * (i + .5 * (j % 2)) / n; k = r * ph[i] * q.uniform(.9, 1.1); c = math.cos(a)
                v.append((cx + k * c * (.72 if c > 0 else 1.0), cy + k * .7 * math.sin(a), h + (q.uniform(-.09, .09) if j else 0)))
        v += [(cx + .04, cy, h1), (cx, cy, -1.0)]
        for j in range(m - 1):
            for i in range(n):
                a, b, c, d = j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i; fl += [(a, b, d), (b, c, d)] if j % 2 == 0 else [(a, b, c), (a, c, d)]
        e = (m - 1) * n; fl += [(e + i, e + (i + 1) % n, m * n) for i in range(n)] + [((i + 1) % n, i, m * n + 1) for i in range(n)]
        flach(fertig(netz(v, fl), f, kante=.018))
    gipfel(-.95, .35, 1.4, 1.35, 3); gipfel(-1.75, .15, .55, 1.0, 8); gipfel(-.62, -.05, .25, .85, 5)


def fluchtdieb(x, y, s=.86, **kw):
    """Dieb mit dickem Bauch läuft nach rechts weg, Geldsack auf dem Rücken, Blick zurück nach links. Liefert die Kopfmitte."""
    from w_n1hilfe import maskeband, sack_
    p = ath(x, y, 0, s, **{**LAUFEN, "arme": ((52, 206, .2, -.08), (58, 112, .18, .1))}, hemd="weiss", hose="schwarz", lang=True, aermel=True, schuh="dgrau", blick=-52, **{"haar": "schwarz", **kw}); K, H, B, S = p["kopf"], p["hand_v"], p["brust"], p["hals"]
    with T(K.x, K.y, K.z, rz=-52, s=.33 * s / .37): maskeband(0, 0, 0)
    c = B + Vector((.03, 0, -.12)) * s; a, b, h = .375, .37, .4
    with T(c.x, c.y, c.z, ry=13, s=s):
        kugel(0, 0, 0, 1, "weiss", (a, b, h))
        for q in (-.17, 0, .17): k = math.sqrt(1 - (q / h) ** 2); ring(0, 0, q, a * k, .036, "schwarz", "z")
    with T(S.x - .56 * s, S.y - .04, S.z - .3 * s, ry=42, s=s): sack_(0, 0, 0, 1.0)
    stab((S.x - .38 * s, S.y - .06, S.z - .1 * s), tuple(H), .055 * s, "#a07848"); return K


def strichpfeil(p, q, f="rot", r=.05, k=.17, n=4):
    """Gestrichelter Pfeil von p nach q."""
    p, q = Vector(p), Vector(q); d = q - p; l = d.length; d = d / l; e = l - k * 1.5; t = e / (n - .4)
    for i in range(n - 1): stab(p + d * t * i, p + d * t * (i + .55), r, f)
    pfeil(p + d * t * (n - 1), q, f, r, k)


def wutaugen(x, y, z, s=1, rz=0):
    """Schräge Lider über den Augen der Diebesmaske, k = innen tief."""
    with T(x, y, z, rz=rz, s=s):
        with T(0, 0, 1.63, s=.37): [rohr([auf_(k * a, b, 1.09) for a, b in ((.17, .17), (.36, .25), (.56, .35))], .055, "schwarz", weich=True) for k in (-1, 1)]
def auf_(a, b, r):
    from leute import auf
    return auf(a, b, r)


def stand(teile, f, g, x, y, z, luft=.1, d=.08):
    """Zeichen nebeneinander, sichtbarer Abstand immer gleich."""
    from werkzeug import text
    O = [text(t, g, f, 0, y, z, d=d) for t in teile]; bpy.context.view_layer.update(); w = []
    for o in O: c = [(o.matrix_world @ Vector(b)).x for b in o.bound_box]; w.append((min(c), max(c)))
    X = x - (sum(b - a for a, b in w) + luft * (len(O) - 1)) / 2
    for o, (a, b) in zip(O, w): o.matrix_world = Matrix.Translation((X - a, 0, 0)) @ o.matrix_world; X += b - a + luft
