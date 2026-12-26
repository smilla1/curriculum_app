"""Bausteine für Sport: bewegliche Figur (Seitenansicht), Bälle, Tore, Netze, Schläger, Felder."""
from dinge import *
from w_b4bewerbung import BLASS
def figur(x=0, y=0, z=0, s=1, rz=0, ry=0, K=(0, 1.66), S=(0, 1.1), H=(0, .62), A=(((.2, .85), (.42, .75)), ((-.2, .85), (-.35, .65))), B=(((.02, .34), (0, .08)), ((-.02, .34), (0, .08))), hemd=R, hose="dblau", blick=65, schuh="dgrau", haut_="haut", barfuss=False, kurz=False, breit=.24, **kw):
    """Figur aus Gelenkpunkten (x, z) von der Seite. A = zwei Arme, B = zwei Beine, je (Gelenk, Ende); erster Eintrag vorn. blick dreht den Kopf (90 = nach rechts)."""
    with T(x, y, z, ry=ry, rz=rz, s=s):
        V = lambda p, o: (p[0], o, p[1])
        stab(V(H, 0), V(S, 0), .27, hemd, .24); kugel(H[0], 0, H[1], .26, hose, (1, 1, .85)); kugel(S[0], 0, S[1], .25, hemd)
        for k, (g, e) in zip((-1, 1), B):
            o = k * .15; ober = hose; unter = haut_ if kurz or barfuss else hose
            stab(V(H, o), V(g, o), .125, ober, .115); stab(V(g, o), V(e, o), .1, unter, .09); d = (.09 if blick > 0 else -.09)
            kugel(e[0] + d * .7, o, e[1] - .02, .13, haut_ if barfuss else schuh, (1.35, .95, .65))
        for k, (g, e) in zip((-1, 1), A):
            o = k * breit; stab(V(S, o * .85), V(g, o), .085, hemd); stab(V(g, o), V(e, o), .08, haut_ if kurz else hemd); kugel(e[0], o, e[1], .115, haut_)
        kopf(K[0], 0, K[1], .37, rz=blick, haut_=haut_, **{**MANN, **kw})
LAUF = dict(K=(.2, 1.68), S=(.12, 1.12), H=(0, .64), A=(((-.2, .95), (-.12, .68)), ((.42, .92), (.62, 1.12))), B=(((.36, .52), (.42, .12)), ((-.12, .3), (-.52, .3))))
def ico():
    p = (1 + 5 ** .5) / 2; n = math.hypot(1, p); return [Vector(v) / n for a in (-1, 1) for b in (-p, p) for v in ((0, a, b), (a, b, 0), (b, 0, a))]
def fussball(x=0, y=0, z=0, r=1, f2="schwarz", rx=12, rz=20):
    with T(x, y, z, rx=rx, rz=rz, s=r):
        kugel(0, 0, 0, 1, "weiss"); I = ico()
        for d in I:
            nb = sorted(I, key=lambda q: (q - d).length)[1:6]; e1 = (nb[0] - d * nb[0].dot(d)).normalized(); e2 = d.cross(e1)
            def fl(u, v, d=d, e1=e1, e2=e2):
                t = 2 * math.pi * u; w_ = math.pi / 5; q = math.cos(w_) / math.cos((t % (2 * w_)) - w_); return tuple((d + (e1 * math.cos(t) + e2 * math.sin(t)) * .36 * q * v).normalized() * 1.004)
            haut(fl, f2, 30, 4, .02)
            for n in nb:
                if tuple(n) > tuple(d): rohr([tuple((d + (n - d) * t).normalized() * 1.0) for t in (.33, .42, .5, .58, .67)], .018, "dgrau")
def naht(r=1, a=.75, b=.25, n=48): c = 2 * math.sqrt(a * b); return [(r * (a * math.cos(t) + b * math.cos(3 * t)), r * (a * math.sin(t) - b * math.sin(3 * t)), r * c * math.sin(2 * t)) for t in [2 * math.pi * i / n for i in range(n)]]
def tennisball(x=0, y=0, z=0, r=1, f="#d7f03a", l="weiss"):
    with T(x, y, z, rx=25, ry=20, rz=30, s=r): kugel(0, 0, 0, 1, f); rohr(naht(1.0), .045, l, zu=True)
def baseball(x=0, y=0, z=0, r=1):
    with T(x, y, z, rx=25, ry=20, rz=30, s=r): kugel(0, 0, 0, 1, "weiss"); rohr(naht(1.0), .02, R, zu=True); q = naht(1.005, n=72); [stab(tuple(Vector(p) + d * .07), tuple(Vector(p) - d * .07), .014, R) for i, p in enumerate(q) if i % 2 == 0 for d in [(Vector(q[(i + 1) % 72]) - Vector(q[i - 1])).normalized().cross(Vector(p)).normalized()]]
def basketball(x=0, y=0, z=0, r=1, f="orange"):
    with T(x, y, z, rx=15, ry=20, rz=25, s=r): kugel(0, 0, 0, 1, f); ring(0, 0, 0, 1, .022, "schwarz", "z"); ring(0, 0, 0, 1, .022, "schwarz", "x"); [rohr([tuple(Vector((k * (.78 - .35 * math.cos(t) ** 2), -math.cos(t) * .95, math.sin(t))).normalized()) for t in [2 * math.pi * i / 40 for i in range(40)]], .022, "schwarz", zu=True) for k in (-1, 1)]
def volleyball(x=0, y=0, z=0, r=1, f="weiss", l="#8f9ab8"):
    with T(x, y, z, rx=20, ry=15, rz=25, s=r):
        kugel(0, 0, 0, 1, f)
        for a, b, c in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
            for k in (-1, 1):
                for h in (-.24, .24):
                    p = []
                    for i in range(13): t = -1 + 2 * i / 12; v = [0, 0, 0]; v[a] = k; v[b] = t; v[c] = h * (1 + .2 * abs(t)); p.append(tuple(Vector(v).normalized() * 1.002))
                    rohr(p, .026, l)
        for a, b, c in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
            for i in (-1, 1):
                for j in (-1, 1):
                    p = []
                    for q in range(13): v = [0, 0, 0]; v[a] = i; v[b] = j; v[c] = -1 + q / 6; p.append(tuple(Vector(v).normalized() * 1.002))
                    rohr(p, .026, l)
def handball_(x=0, y=0, z=0, r=1):
    fussball(x, y, z, r, "blau")
def netz_(x, z0, z1, b, n=14, m=7, y=0, f="weiss", r=.012, ax="x"):
    P = (lambda a, h: (x + a, y, h)) if ax == "x" else (lambda a, h: (x, y + a, h)); [stab(P(-b / 2 + b * i / n, z0), P(-b / 2 + b * i / n, z1), r, f) for i in range(n + 1)]; [stab(P(-b / 2, z0 + (z1 - z0) * j / m), P(b / 2, z0 + (z1 - z0) * j / m), r, f) for j in range(m + 1)]
def tor(x=0, y=0, z=0, s=1, f="weiss", netz="#dfe3ee", b=2.6, h=1.5, t=.8):
    with T(x, y, z, s=s):
        rohr([(-b / 2, 0, 0), (-b / 2, 0, h), (b / 2, 0, h), (b / 2, 0, 0)], .06, f); [rohr([(k * b / 2, 0, h), (k * b / 2, t * .4, h), (k * b / 2, t, 0), (k * b / 2, 0, 0)], .025, "grau") for k in (-1, 1)]; g = lambda u, v: (-b / 2 + b * u, t * .4 + t * .6 * (1 - v), h * v)
        [stab(g(i / 14, 0), g(i / 14, 1), .01, netz) for i in range(15)]; [stab(g(0, j / 8), g(1, j / 8), .01, netz) for j in range(9)]; [stab((-b / 2 + b * i / 14, 0, h), (-b / 2 + b * i / 14, t * .4, h), .01, netz) for i in range(15)]
def schlaeger(x=0, y=0, z=0, s=1, ry=0, rz=0, f=R, a=.5, b=.66, griff=.75, hals=.35, gr="schwarz", bes="weiss", rx=0):
    """Tennis- oder Badmintonschläger, Kopf oben, Nullpunkt Kopfmitte."""
    with T(x, y, z, rx, ry, rz, s=s):
        rohr([(a * math.cos(t), 0, b * math.sin(t)) for t in [2 * math.pi * i / 36 for i in range(36)]], .055, f, zu=True)
        for i in range(-4, 5): u = i / 5; [stab((a * u, 0, -b * math.sqrt(1 - u * u)), (a * u, 0, b * math.sqrt(1 - u * u)), .009, bes), stab((-a * math.sqrt(1 - u * u), 0, b * u), (a * math.sqrt(1 - u * u), 0, b * u), .009, bes)]
        if a > .45: [stab((k * .28, 0, -b * .84), (0, 0, -b - hals), .045, f) for k in (-1, 1)]
        else: stab((0, 0, -b), (0, 0, -b - hals), .03, f)
        stab((0, 0, -b - hals), (0, 0, -b - hals - griff), .075, gr)
def federball(x=0, y=0, z=0, s=1, rx=0, ry=0):
    with T(x, y, z, rx, ry, s=s):
        kugel(0, 0, 0, .28, "weiss", (1, 1, .95)); ring(0, 0, .12, .25, .05, R)
        for i in range(14): a = 2 * math.pi * i / 14; haut(lambda u, v, a=a: (lambda r, w_: (r * math.cos(a + w_), r * math.sin(a + w_), .12 + .95 * v - .12 * v * (2 * u - 1) ** 2))(.2 + .36 * v + .012 * (i % 2), (u - .5) * (.3 + .25 * v)), "weiss", 6, 8, .02)
        [ring(0, 0, .12 + .95 * v, .2 + .37 * v, .014, "#9d9aac") for v in (.3, .5)]
def feld(b=3.4, t=1.9, f="gruen", l="weiss"): box(0, 0, -.05, b, t, .1, f, .02); linie([(-b / 2 + .12, -t / 2 + .12), (b / 2 - .12, -t / 2 + .12), (b / 2 - .12, t / 2 - .12), (-b / 2 + .12, t / 2 - .12)], True, l)
def linie(p, zu=False, f="weiss", r=.018): rohr([(a, b, .005) for a, b in p], r, f, zu=zu)
def gras_(b=2.6, t=1.2, z=0, x=0, y=0): box(x, y, z - .05, b, t, .1, "#6cc04a", .03)
def medaille(x=0, y=0, z=0, s=1, f="gold", zahl="1", band=(R, "weiss")):
    with T(x, y, z, s=s): [platte([(k * .06, -.05), (k * .3, .0), (k * .62, 1.3), (k * .28, 1.3)], .05, R if k < 0 else "#c9282f", 0, .06 * k, .42, r=.01) for k in (-1, 1)]; ring(0, 0, .52, .1, .035, f, "y"); zyl(0, 0, -.1, .58, .14, f, "y"); zyl(0, -.05, -.1, .46, .12, "#ffd86a" if f == "gold" else "weiss", "y"); text(zahl, .6, "#c98a10", 0, -.13, -.1, d=.02)
def wasser_(b=3.0, t=1.4, z=0): meer(b, t, z)
def pferd(x=0, y=0, z=0, s=1, f="#a5673f", m="dbraun", lauf=True):
    with T(x, y, z, s=s):
        kugel(0, 0, 1.15, .5, f, (1.55, .8, .85)); stab((.55, 0, 1.25), (1.0, 0, 1.85), .26, f, .19); kugel(1.13, 0, 1.92, .23, f, (1.1, .8, .95)); stab((1.15, 0, 1.9), (1.5, 0, 1.68), .17, f, .13); [kugel(1.18, k * .15, 1.98, .045, "schwarz") for k in (-1, 1)]; [stab((1.02, k * .1, 2.08), (1.0, k * .13, 2.28), .06, f, .015) for k in (-1, 1)]; [kugel(1.58, k * .08, 1.69, .03, "schwarz") for k in (-1, 1)]
        rohr([(1.02, 0, 2.15), (.82, 0, 1.95), (.65, 0, 1.68), (.45, 0, 1.5)], .1, m, weich=True); rohr([(-.75, 0, 1.3), (-1.05, 0, 1.2), (-1.12, 0, .8), (-1.05, 0, .55)], .1, m, weich=True)
        L = (((.5, 1.0), (.85, .72), (.72, .32)), ((.45, 1.0), (.5, .55), (.45, .08)), ((-.5, 1.05), (-.75, .6), (-1.0, .25)), ((-.45, 1.05), (-.4, .55), (-.3, .08))) if lauf else (((.5, 1), (.5, .55), (.5, .08)), ((.42, 1), (.42, .55), (.42, .08)), ((-.5, 1.05), (-.55, .55), (-.5, .08)), ((-.42, 1.05), (-.45, .55), (-.4, .08)))
        for i, (a, b, c) in enumerate(L): o = -.18 if i % 2 == 0 else .18; stab((a[0], o, a[1]), (b[0], o, b[1]), .15, f, .1); stab((b[0], o, b[1]), (c[0], o, c[1]), .09, f, .075); kugel(c[0], o, c[1], .1, "dbraun", (1.1, 1, .8))
def reiter(x, y, z, s=1, **k): 
    figur(x, y, z, s, K=(.12, 1.6), S=(.05, 1.05), H=(-.05, .58), A=(((.25, .85), (.5, .8)), ((.25, .85), (.5, .8))), B=(((.3, .42), (.18, .05)), ((.3, .42), (.18, .05))), hose="weiss", schuh="schwarz", blick=75, breit=.24, **k); rot(rund([(0, .36), (.25, .3), (.39, .1), (.4, 0), (0, 0)]), "schwarz", x + .12 * s, y, z + 1.68 * s)
