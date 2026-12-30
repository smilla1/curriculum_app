"""Anatomische Hand mit beweglichen Gelenken (Netz: handnetz.json, MIT, Quelle steht in der Datei).

Rechte Hand, Finger nach +z, Handrücken nach -y, Daumen bei -x; spiegel=True ergibt die linke Hand.
Haltung: zeige/mittel/ring/klein = (Grund-, Mittel-, Endgelenk, Spreizung) in Grad, Beugen zur Handfläche positiv.
daumen = (rx, ry, rz des ganzen Daumens, Beugung Mitte, Beugung Ende)."""
import json, os
from modell import *
from mathutils import Quaternion
_N = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "handnetz.json"), encoding="utf-8")); _G = list(_N["gelenke"])
FN = dict(zeige="index-finger", mittel="middle-finger", ring="ring-finger", klein="pinky-finger")
OFFEN = dict(zeige=(2, 6, 4, 0), mittel=(2, 6, 4, 0), ring=(4, 8, 4, 0), klein=(6, 8, 4, 0), daumen=(0, 0, 0, 0, 0))


def _stellung(h):
    """Je Gelenk die Matrix von der Ruhe- in die gewünschte Haltung."""
    P = {k: Vector(v) for k, v in _N["gelenke"].items()}; M = {k: Matrix() for k in P}; innen = Vector((0, 1, 0))
    um = lambda p, q: Matrix.Translation(p) @ q.to_matrix().to_4x4() @ Matrix.Translation(-p)
    for n, eng in FN.items():
        a, b, c, sp = h[n]; g = [f"{eng}-{t}" for t in ("phalanx-proximal", "phalanx-intermediate", "phalanx-distal", "tip")]; A = Matrix()
        for i, w_ in enumerate((a, b, c)):
            d = (P[g[i + 1]] - P[g[i]]).normalized(); q = Quaternion(d.cross(innen).normalized(), math.radians(w_))
            if i == 0: q = q @ Quaternion(innen, math.radians(sp))
            A = A @ um(P[g[i]], q); M[g[i]] = A
        M[g[3]] = A
    rx, ry, rz, b, c = h["daumen"]; g = ["thumb-metacarpal", "thumb-phalanx-proximal", "thumb-phalanx-distal", "thumb-tip"]
    A = um(P[g[0]], Euler([math.radians(w_) for w_ in (rx, ry, rz)]).to_quaternion()); M[g[0]] = A
    for i, w_ in ((1, b), (2, c)):
        d = (P[g[i + 1]] - P[g[i]]).normalized(); A = A @ um(P[g[i]], Quaternion(d.cross(Vector((1, .35, -.2))).normalized(), math.radians(w_))); M[g[i]] = A
    M[g[3]] = A
    return [M[k] for k in _G]


def handform(h=None, dick=0.0, spiegel=False, handgelenk=.5):
    """Punkte und Flächen der gebeugten Hand."""
    M = _stellung({**OFFEN, **(h or {})}); v = []
    for p, w_ in zip(_N["punkte"], _N["gewichte"]):
        q = Vector((0, 0, 0)); s = sum(x for _, x in w_) or 1
        for i, x in w_: q += (M[i] @ Vector(p)) * (x / s)
        v.append(q)
    if dick:  # etwas fleischiger, passend zum Stil
        n = [Vector((0, 0, 0)) for _ in v]
        for f in _N["flaechen"]:
            m = (v[f[1]] - v[f[0]]).cross(v[f[2]] - v[f[0]])
            for i in f: n[i] += m
        v = [p + m.normalized() * dick for p, m in zip(v, n)]
    if spiegel: v = [Vector((-p.x, p.y, p.z)) for p in v]
    return v, [f[::-1] if spiegel else f for f in _N["flaechen"]]


def hand3(f="haut", h=None, spiegel=False, dick=.012, x=0, y=0, z=0, rx=0, ry=0, rz=0, s=1, aermel="blau", bund="weiss", arm=.5):
    """Hand zeichnen. aermel=None: nur die Hand."""
    with T(x, y, z, rx, ry, rz, s):
        v, fl = handform(h, dick, spiegel); o = fertig(netz([tuple(p) for p in v], fl), f)
        m = o.modifiers.new("u", "SUBSURF"); m.levels = m.render_levels = 2
        if aermel:
            with T(0, .02, -.45): aermel_(aermel, arm, bund)
    return o


def _nachbarn(n, fl):
    N = [set() for _ in range(n)]
    for f in fl:
        for a, b in zip(f, f[1:] + f[:1]): N[a].add(b); N[b].add(a)
    return N
def beruehren(A, fa, B, fb, runden=22, luft=.012):
    """Zwei Körper weich auseinanderdrücken, bis sie sich nur noch berühren (wie Haut, die nachgibt)."""
    from mathutils.bvhtree import BVHTree
    Na, Nb = _nachbarn(len(A), fa), _nachbarn(len(B), fb); tief = 0
    for r in range(runden):
        ta, tb = BVHTree.FromPolygons(A, fa), BVHTree.FromPolygons(B, fb); neu = []; tief = 0
        for v, t, N in ((A, tb, Na), (B, ta, Nb)):
            D = [Vector((0, 0, 0)) for _ in v]
            for i, p in enumerate(v):
                q, no, _, d = t.find_nearest(p)
                if q is None: continue
                t_ = (q - p).dot(no)  # > 0: Punkt liegt im anderen Körper
                if -luft < t_ < .3 and d < .3:
                    D[i] = no * (t_ + luft) * .55; tief = max(tief, t_)
            if r < runden - 3:
                for _ in range(3): D = [(D[i] + sum((D[j] for j in N[i]), Vector((0, 0, 0)))) / (1 + len(N[i])) for i in range(len(v))]
            neu.append([p + d for p, d in zip(v, D)])
        A, B = neu
    return A, B, tief


SCHLAG = dict(zeige=(8, 20, 12, 0), mittel=(12, 22, 12, -2.8), ring=(16, 26, 14, -8.4), klein=(22, 28, 16, -16.8), daumen=(-14, 8, 0, 15, 15))
def handschlag(f1="blau", f2="rot", h=SCHLAG, kipp=24, dx=.14, dy=.15, heben=16, dick=.022, l=.45):
    """Handschlag zweier rechter Hände: Handflächen aneinander, Daumen oben, Finger um die Handkante."""
    v, fl = handform(h, dick); M1 = Matrix.Translation((-dx, -dy, 0)) @ dreh(ry=90 + kipp); M2 = dreh(rz=180) @ M1
    A, B, t = beruehren([M1 @ p for p in v], fl, [M2 @ p for p in v], fl)
    for v_, c, f, M in ((A, "haut", f1, M1), (B, HAUT2, f2, M2)):
        o = fertig(netz([tuple(p) for p in v_], fl), c); m = o.modifiers.new("u", "SUBSURF"); m.levels = m.render_levels = 2
        werkzeug.STAPEL.append(werkzeug.STAPEL[-1] @ M)
        with T(0, .02, -.42, ry=-heben): aermel_(f, l)
        werkzeug.STAPEL.pop()
    return t
def aermel_(f, l=.5, bund="weiss"):
    """Manschette und runder Ärmel, vom Handgelenk nach -z."""
    rot(rund([(0, .03), (.2, .03), (.245, 0), (.245, -.09), (.2, -.12), (0, -.12)], 5), bund, n=40)
    rot([(0, -.08), (.2, -.08), (.255, -.11), (.27, -.16)] + [(.27 + .02 * (1 - math.cos(a)) - .29 * (1 - math.cos(a)), -l - .2 * math.sin(a)) for a in [math.pi / 2 * i / 8 for i in range(9)]], f, n=40)


FAUST = dict(zeige=(80, 95, 50, 0), mittel=(82, 98, 50, 0), ring=(84, 98, 50, 0), klein=(86, 95, 50, 0))
HOCH = {**FAUST, "daumen": (0, -38, 0, 0, 0)}                       # Daumen hoch
ZEIG = {**FAUST, "zeige": (4, 6, 4, 0), "daumen": (-35, 25, 0, 35, 40)}  # Zeigefinger ausgestreckt
SCHWUR = {**ZEIG, "mittel": (4, 6, 4, 0), "zeige": (4, 6, 4, -5), "daumen": (-45, 35, 0, 40, 45)}  # Zeige- und Mittelfinger gestreckt
