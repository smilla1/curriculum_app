"""Tiere: Vierbeiner blicken entlang +x und werden zum Betrachter gedreht."""
from koerper import *
from essen import fisch, tierkopf
from sport import pferd
from w_n2gefahr import fl
from w_y1weltraum import wolke_w
from w_y4land import schmett, kaktus, GR
from mehr import *
def tier(f, l=.75, h=.42, b=.36, bein=.6, br=.12, hals=(.75, .55), hr=.2, k=.34, kf=None, schn=(.26, .17), sf=None, ohr="spitz", of=None, schwanz="lang", bauch=None, huf=None, fn=None, x=0, y=0, z=-.9, s=1, rz=-38, nase="schwarz", auge_=.05, kx=0):
    """l h b: halbe Rumpfmaße; hals: Kopfmitte über der Schulter; schn: Länge und Radius der Schnauze."""
    with T(x, y, z, s=s, rz=rz):
        Z = bein + h * .8; kf = kf or f; of = of or kf; kugel(0, 0, Z, 1, f, (l, b, h))
        if bauch: kugel(0, 0, Z - .05, 1, bauch, (l * .85, b * .9, h * .97))
        for i in (-1, 1):
            for j in (-1, 1): stab((i * l * .62, j * b * .55, Z - h * .3), (i * l * .66, j * b * .58, br * .9), br * 1.15, f, br); kugel(i * l * .66 + .03, j * b * .58, br * .6, br * 1.15, huf or f, (1.15, 1, .65))
        K = Vector((l * .6 + hals[0] * .55 + kx, 0, Z + hals[1])); stab((l * .6, 0, Z + h * .2), tuple(K), hr * 1.25, f, hr); kugel(*K, k, kf, (1, .95, 1))
        if schn: S = K + Vector((k * .75 + schn[0] * .4, 0, -k * .28)); stab(tuple(K + Vector((k * .4, 0, -k * .2))), tuple(S), schn[1] * 1.15, sf or kf, schn[1]); nase and kugel(S.x + schn[1] * .85, 0, S.z + schn[1] * .35, schn[1] * .42, nase, (.7, 1.2, .8))
        for j in (-1, 1):
            kugel(K.x + k * .72, j * k * .52, K.z + k * .28, auge_, "schwarz", (.8, .8, 1.2)); kugel(K.x + k * .72 + auge_ * .6, j * k * .52, K.z + k * .28 + auge_ * .5, auge_ * .3, "weiss")
            if ohr == "spitz": rot([(0, k * .75), (k * .32, 0), (0, 0)], of, K.x - k * .1, j * k * .55, K.z + k * .72, rx=-j * 14)
            elif ohr == "rund": kugel(K.x - k * .1, j * k * .72, K.z + k * .72, k * .36, of, (.5, 1, 1))
            elif ohr == "lang": kugel(K.x - k * .25, j * k * .4, K.z + k * 1.55, k * .28, of, (.6, .9, 3.0), rx=-j * 8)
            elif ohr == "haeng": kugel(K.x - k * .05, j * k * 1.0, K.z + k * .05, k * .36, of, (.8, .45, 1.5), rx=j * 10)
            elif ohr == "seite": kugel(K.x - k * .2, j * k * 1.15, K.z + k * .35, k * .3, of, (.5, 1.5, .8), rx=j * 15)
        E = (-l * .92, 0, Z + h * .15)
        if schwanz == "lang": rohr([E, (E[0] - .25, 0, E[2] + .05), (E[0] - .42, 0, E[2] + .3), (E[0] - .38, 0, E[2] + .6)], .06, f, weich=True)
        elif schwanz == "kurz": kugel(E[0] - .04, 0, E[2] + .08, .13, f)
        elif schwanz == "busch": kugel(E[0] - .3, 0, E[2] + .12, .2, f, (2.2, .9, .95), ry=28); 
        elif schwanz == "quaste": rohr([E, (E[0] - .2, 0, E[2]), (E[0] - .25, 0, E[2] - .5)], .035, f, weich=True); kugel(E[0] - .25, 0, E[2] - .55, .085, huf or "dbraun", (1, 1, 1.5))
        elif schwanz == "ringel": ring(E[0] - .08, 0, E[2] + .1, .11, .035, f, "x", rx=20)
        if fn: fn(K, Z)
def ruecken(l, b, h, Z, u, a, r=1.015): 
    """Punkt auf dem Rumpf: u längs -1..1, a Winkel quer."""
    c = math.sqrt(max(0, 1 - u * u)); return (l * u * r, b * c * math.sin(a) * r, Z + h * c * math.cos(a) * r)
def streifen_(l, b, h, Z, us, f, r=.035, von=-1.7, bis=1.7): [rohr([ruecken(l, b, h, Z, u + .05 * math.sin(3 * a), a, 1.01) for a in [von + (bis - von) * i / 10 for i in range(11)]], r, f, weich=True) for u in us]
def flecken(l, b, h, Z, n, f, r, seed=1): q = random.Random(seed); [(lambda p, a: kugel(*p, r * q.uniform(.7, 1.2), f, (1, .9, .9)))(ruecken(l, b, h, Z, q.uniform(-.8, .8), a, .96), a) for a in [q.uniform(-1.9, 1.9) for _ in range(n)]]
def hund_(**k): tier("#c98a4b", l=.62, h=.32, b=.3, bein=.5, br=.1, hals=(.55, .5), k=.33, ohr="haeng", of="#8a5a2f", schwanz="lang", fn=lambda K, Z: (ring(K.x - .16, 0, K.z - .3, .23, .045, R, "z", ry=35), kugel(K.x + .42, 0, K.z - .28, .07, R, (1, .8, .4))), **k)
def katze(f="#f0993c", **k): tier(f, l=.55, h=.27, b=.25, bein=.42, br=.075, hals=(.5, .42), hr=.15, k=.32, schn=(.06, .13), sf="weiss", nase="rosa", ohr="spitz", schwanz="lang", fn=lambda K, Z: (streifen_(.55, .25, .27, Z, (-.5, -.15, .2), "#c96f1c", .03), [stab((K.x + .3, j * .1, K.z - .08), (K.x + .3, j * .42, K.z - .06 + m), .009, "weiss") for j in (-1, 1) for m in (-.06, .06)]), **k)
@w("动物", 14, 14, 1)
def _(): hund_(x=-.65, y=.3, s=.8); katze(x=.75, y=.3, s=.8); vogel(.05, -.65, -.55, .42)
@w("狗", 14, 12)
def _(): hund_()
@w("猫", 14, 12)
def _(): katze()
def vogel(x=0, y=0, z=0, s=1, f="blau", b="weiss", flug=False, rz=-35):
    with T(x, y, z, s=s, rz=rz):
        kugel(0, 0, 0, .55, f, (1.2, .85, .9), ry=-15); kugel(.12, 0, -.08, .5, b, (1.0, .82, .82)); kugel(.55, 0, .5, .36, f); stab((.82, 0, .47), (1.1, 0, .42), .1, "orange", .01); [kugel(.78, j * .19, .6, .055, "schwarz") for j in (-1, 1)]; platte([(-.55, .12), (-1.25, .35), (-1.3, .05), (-.55, -.12)], .3, f, 0, 0, 0, r=.05)
        if flug: [haut(lambda u, v, j=j: (.3 - .75 * v - .25 * u, j * (.35 + 1.15 * u), .2 + .75 * u - .15 * v), f, 10, 6, .1) for j in (-1, 1)]
        else: [kugel(-.15, j * .45, .02, .42, "#1d6fd6", (1.15, .25, .62), ry=-12) for j in (-1, 1)]; [(stab((.0, j * .18, -.4), (.03, j * .18, -.8), .04, "orange"), [stab((.03, j * .18, -.8), (.03 + .18 * math.cos(a), j * .18 + .18 * math.sin(a), -.82), .03, "orange") for a in (-.6, 0, .6)]) for j in (-1, 1)]
@w("鸟", 14, 10)
def _(): vogel()
@w("马", 14, 8)
def _(): pferd(lauf=False)
def hoerner(K, f="creme", b=.28, h=.32): [rohr([(K.x - .02, j * .18, K.z + .25), (K.x, j * (.18 + b), K.z + .32), (K.x + .02, j * (.2 + b), K.z + .32 + h)], .055, f, weich=True) for j in (-1, 1)]
@w("牛", 14, 10)
def _(): tier("weiss", l=.85, h=.48, b=.42, bein=.52, br=.12, hals=(.6, .35), hr=.26, k=.34, schn=(.25, .24), sf="#ffb9b0", nase=None, ohr="seite", of="schwarz", schwanz="quaste", huf="schwarz", fn=lambda K, Z: (kuhflecken(Z), spitzhorn(K), kugel(-.35, 0, Z - .45, .17, "#ffb9b0"), [kugel(K.x + .56, j * .09, K.z - .06, .035, "#b0606a") for j in (-1, 1)]))
def spitzhorn(K): [rohr([(K.x - .02, j * .16, K.z + .24), (K.x, j * .3, K.z + .33), (K.x + .03, j * .4, K.z + .46), (K.x + .06, j * .4, K.z + .64)], .085, "creme", weich=True, spitz=True) for j in (-1, 1)]
def kuhflecken(Z):
    """Flecken als dünne Schicht auf dem Rumpf statt aufgesetzter Kugeln."""
    q = random.Random(3)
    for u, a, r in ((-.55, .75, .34), (.1, 1.15, .3), (-.2, -.2, .32), (.45, .2, .26), (-.75, 1.7, .2), (-.3, -1.3, .32), (.4, -1.2, .28)):
        ph = q.uniform(0, 6)
        def P(s_, t): w_ = 6.28318 * s_; k = r * t * (1 + .16 * math.sin(2 * w_ + ph) + .1 * math.sin(3 * w_ + 2 * ph)); return ruecken(.85, .42, .48, Z, max(-.97, min(.97, u + k * 1.15 * math.cos(w_))), a + k * 2.0 * math.sin(w_), 1.012)
        haut(P, "schwarz", 40, 8, .02)
@w("羊", 14, 10)
def _(): tier("weiss", l=.6, h=.42, b=.42, bein=.42, br=.085, hals=(.55, .3), hr=.2, k=.28, kf="#4a4452", schn=(.2, .15), nase=None, ohr="seite", schwanz="kurz", huf="schwarz", fn=wolle_)
def wolle_(K, Z): q = random.Random(2); [kugel(*ruecken(.6, .42, .42, Z, u, a, .95), .17, "weiss") for u in (-.95, -.7, -.35, 0, .35, .7, .92) for a in [2 * math.pi * i / 9 for i in range(9)]]; [kugel(K.x - .08 + .1 * math.cos(a), .16 * math.sin(a), K.z + .26, .13, "weiss") for a in (0, 1.6, 3.1, 4.7)]
@w("猪", 14, 10)
def _(): tier("#ff9fb8", l=.72, h=.46, b=.44, bein=.32, br=.11, hals=(.55, .15), hr=.3, k=.36, schn=(.22, .17), sf="#ff7f9f", nase=None, ohr="spitz", of="#ff7f9f", schwanz="ringel", huf="#b0506e", fn=lambda K, Z: [kugel(K.x + .56, j * .07, K.z - .08, .035, "#a83a5c") for j in (-1, 1)])
def huhn(x=0, y=0, z=0, s=1, f="weiss", hahn=False, rz=-38):
    with T(x, y, z, s=s, rz=rz):
        kugel(0, 0, 0, .55, f, (1.15, .85, .9)); stab((.35, 0, .15), (.55, 0, .75), .28, f, .22); kugel(.57, 0, .82, .24, f); stab((.75, 0, .8), (.95, 0, .76), .08, "gelb", .01); [kugel(.55 + .1 * i, 0, 1.06 + .05 * (1 - abs(i)) + (.08 if hahn else 0), .1 + (.05 if hahn else 0), R, (1, .5, 1.2)) for i in (-1, 0, 1)]; kugel(.8, 0, .6, .09, R, (.7, .7, 1.5)); [kugel(.71, j * .15, .88, .04, "schwarz") for j in (-1, 1)]
        [kugel(-.05, j * .46, .05, .38, "hgrau" if f == "weiss" else "#8a3b1c", (1.2, .25, .7), ry=10) for j in (-1, 1)]; [(stab((.05, j * .2, -.4), (.05, j * .2, -.78), .04, "orange"), [stab((.05, j * .2, -.78), (.05 + .2 * math.cos(a), j * .2 + .2 * math.sin(a), -.8), .03, "orange") for a in (-.6, 0, .6)]) for j in (-1, 1)]
        if hahn: [rohr([(-.45, .06 * i, .1), (-.9, .1 * i, .75 - .1 * abs(i)), (-1.25, .14 * i, .6 - .22 * abs(i)), (-1.35, .16 * i, .1 - .1 * abs(i))], .11, c, weich=True) for i, c in ((-2, "dgruen"), (-1, "dblau"), (0, "dgruen"), (1, "dblau"), (2, "dgruen"))]
        else: [kugel(-.6, .1 * i, .3, .22, f, (1, .5, 1.4), ry=-35) for i in (-1, 0, 1)]
@w("鸡", 14, 10)
def _(): huhn()
@w("公鸡", 14, 10)
def _(): huhn(f="#c8592a", hahn=True)
def hase(x=0, y=0, z=0, s=1, f="#c9a27c"):
    with T(x, y, z, s=s): kugel(0, .1, -.45, .52, f, (.95, 1, 1)); kugel(0, -.35, -.5, .33, "weiss", (.9, .5, 1.1)); kopf_t(0, -.1, .3, .42, f, ("lang",)); [kugel(k * .3, -.45, -.88, .17, f, (.9, 1.5, .6)) for k in (-1, 1)]; [kugel(k * .2, -.5, -.35, .11, f, (.8, .9, 1.3)) for k in (-1, 1)]
def kopf_t(x, y, z, r, f, ohr=(), sf="weiss", nase="rosa"):
    """Tierkopf von vorn."""
    kugel(x, y, z, r, f); [kugel(x + k * r * .22, y - r * .85, z - r * .28, r * .28, sf, (1, .7, .8)) for k in (-1, 1)]; kugel(x, y - r * 1.07, z - r * .1, r * .13, nase, (1.2, .8, .8)); [kugel(x + k * r * .4, y - r * .85, z + r * .2, r * .13, "schwarz", (1, .6, 1.2)) for k in (-1, 1)]; [kugel(x + k * r * .4 + r * .04, y - r * .94, z + r * .25, r * .04, "weiss") for k in (-1, 1)]
    if "lang" in ohr: [(kugel(x + k * r * .42, y, z + r * 1.65, r * .27, f, (1, .6, 3.3), ry=k * 9), kugel(x + k * r * .42, y - r * .13, z + r * 1.65, r * .16, "rosa", (1, .5, 3.6), ry=k * 9)) for k in (-1, 1)]
    if "rund" in ohr: [(kugel(x + k * r * .75, y + r * .1, z + r * .72, r * .34, ohr[1] if len(ohr) > 1 else f, (1, .6, 1)), kugel(x + k * r * .75, y - r * .08, z + r * .72, r * .2, ohr[2] if len(ohr) > 2 else "rosa", (1, .5, 1))) for k in (-1, 1)]
@w("兔子", 14, 8)
def _(): hase()
@w("宠物", 14, 10, 1)
def _():
    from teile import haus
    haus(0, 1.6, -.95, 1.5, "hgrau", "grau", "grau", "hgrau", "grau"); katze(x=-.6, y=-.3, s=.85); hase(.6, -.6, -.2, .72)
@w("鸭子", 14, 12)
def _(): ente()
def ente(x=0, y=0, z=0, s=1, f="gelb", wasser=True):
    wasser and fl(2.6, 1.3)
    with T(x, y, z + .28, s=s, rz=-35): kugel(0, 0, 0, .6, f, (1.25, .85, .65)); rot([(0, .5), (.25, 0), (0, 0)], f, -.62, 0, .1, ry=-40); stab((.45, 0, .1), (.55, 0, .6), .2, f); kugel(.58, 0, .72, .3, f); kugel(.92, 0, .65, .17, "orange", (1.3, 1, .38)); [kugel(.78, j * .17, .82, .05, "schwarz") for j in (-1, 1)]; [kugel(-.1, j * .48, .08, .36, "#ffb01f", (1.2, .3, .6)) for j in (-1, 1)]
@w("金鱼", 14, 8)
def _(): fisch(0, 0, 0, 1, "orange", "#ffd08a", "#ff6a1a")
@w("仓鼠", 14, 8)
def _(): kugel(0, .1, -.4, .62, "#e0a05a", (1, .95, 1)); kugel(0, -.4, -.42, .4, "weiss", (1, .55, 1.15)); kopf_t(0, -.1, .32, .5, "#e0a05a", ("rund",)); [kugel(k * .32, -.42, .12, .24, "weiss") for k in (-1, 1)]; [kugel(k * .16, -.68, -.22, .1, "rosa") for k in (-1, 1)]; [kugel(k * .3, -.45, -.95, .15, "rosa", (1, 1.4, .6)) for k in (-1, 1)]; kugel(0, -.8, -.18, .12, "#8a5a2f", (.8, .7, 1.3))
@w("驴", 14, 10)
def _(): tier("#9a94a0", l=.72, h=.38, b=.33, bein=.68, br=.09, hals=(.6, .62), hr=.18, k=.28, schn=(.32, .18), sf="weiss", nase=None, ohr="lang", schwanz="quaste", huf="schwarz", fn=lambda K, Z: [kugel(K.x - .2 - .1 * i, 0, K.z + .22 - .14 * i, .1, "schwarz", (1, .6, 1.2)) for i in range(5)])
@w("乌龟", 14, 14)
def _():
    with T(0, 0, -.4, rz=-35): rot(rund([(0, .72), (.45, .6), (.8, .22), (.88, 0), (0, 0)]), "dgruen"); ring(0, 0, .02, .87, .07, "#7fbf4f"); [kugel(.5 * math.cos(a), .5 * math.sin(a), .52, .17, "#7fbf4f", (1, 1, .45), rx=-25 * math.sin(a), ry=25 * math.cos(a)) for a in [math.pi / 3 * i for i in range(6)]]; kugel(0, 0, .7, .2, "#7fbf4f", (1, 1, .35)); stab((.75, 0, .05), (1.1, 0, .22), .16, "#8fd05a"); kugel(1.2, 0, .32, .24, "#8fd05a"); [kugel(1.36, j * .13, .4, .045, "schwarz") for j in (-1, 1)]; [kugel(i * .55, j * .62, -.12, .2, "#8fd05a", (1.3, 1, .8)) for i in (-1, 1) for j in (-1, 1)]; stab((-.8, 0, 0), (-1.08, 0, -.05), .07, "#8fd05a", .02)
@w("熊猫", 14, 8)
def _(): 
    kugel(0, .1, -.45, .68, "weiss", (1, .9, 1)); [kugel(k * .5, -.3, -.15, .2, "schwarz", (.9, .9, 1.7), ry=-k * 35) for k in (-1, 1)]; [kugel(k * .45, -.5, -.92, .24, "schwarz", (1, 1.3, .9)) for k in (-1, 1)]; kopf_t(0, -.05, .45, .56, "weiss", ("rund", "schwarz", "schwarz"), nase="schwarz"); [kugel(k * .235, -.51, .55, .15, "schwarz", (1, .5, 1.25), ry=k * 25) for k in (-1, 1)]; [kugel(k * .22, -.6, .58, .045, "weiss") for k in (-1, 1)]
    stab((.35, -.68, -.6), (.72, -.72, .35), .05, "gruen"); [blatt_(.72 + a, -.72, .35 + b, .35, .1, ry=c) for a, b, c in ((0, 0, -40), (-.05, -.1, 200))]
@w("老虎", 14, 10)
def _(): tier("orange", l=.8, h=.36, b=.32, bein=.5, br=.12, hals=(.55, .35), hr=.24, k=.36, schn=(.1, .19), sf="weiss", nase="rosa", ohr="rund", schwanz="lang", fn=lambda K, Z: (streifen_(.8, .32, .36, Z, (-.7, -.42, -.14, .14, .42), "schwarz", .035), [stab((K.x + .24, j * .12, K.z + .27 + .0), (K.x + .06, j * .2, K.z + .36), .028, "schwarz") for j in (-1, 0, 1)]))
@w("狮子", 14, 10)
def _(): tier("#e0a03c", l=.8, h=.36, b=.32, bein=.5, br=.12, hals=(.55, .4), hr=.24, k=.36, schn=(.1, .19), sf="creme", nase="dbraun", ohr="rund", schwanz="quaste", fn=lambda K, Z: [kugel(K.x - .14, .43 * math.cos(a), K.z + .43 * math.sin(a), .21, "#8a4a1f", (.9, 1, 1)) for a in [2 * math.pi * i / 13 for i in range(13)]])
@w("猴子", 14, 8)
def _(): f = "#9a6236"; kugel(0, .1, -.5, .45, f, (.95, .85, 1.1)); kugel(0, -.25, -.5, .3, "hholz", (.9, .5, 1.15)); kugel(0, 0, .35, .5, f); [(kugel(k * .55, .05, .35, .2, f, (1, .5, 1)), kugel(k * .55, -.03, .35, .13, "hholz", (1, .5, 1))) for k in (-1, 1)]; [kugel(k * .16, -.36, .45, .2, "hholz", (1, .6, 1.1)) for k in (-1, 1)]; kugel(0, -.42, .18, .28, "hholz", (1.15, .6, .8)); [kugel(k * .16, -.5, .48, .06, "schwarz", (1, .6, 1.2)) for k in (-1, 1)]; rohr([(-.14, -.6, .15), (0, -.62, .08), (.14, -.6, .15)], .02, "dbraun", weich=True); [rohr([(k * .35, 0, -.25), (k * .75, -.15, -.5), (k * .55, -.35, -.85)], .09, f, weich=True) for k in (-1, 1)]; [kugel(k * .3, -.4, -1.0, .15, f, (1, 1.5, .6)) for k in (-1, 1)]; rohr([(.2, .3, -.85), (.9, .3, -.8), (1.05, .2, -.2), (.8, .2, .05), (.75, .2, -.25)], .06, f, weich=True)
@w("大象", 14, 10)
def _(): tier("#9aa3b5", l=.82, h=.58, b=.52, bein=.45, br=.19, hals=(.6, .22), hr=.35, k=.45, schn=None, ohr=None, schwanz="quaste", huf="#8089a0", fn=lambda K, Z: ([kugel(K.x - .12, j * .52, K.z + .02, .46, "#8790a5", (.25, .85, 1.05), rz=j * 30) for j in (-1, 1)], rohr([(K.x + .35, 0, K.z - .05), (K.x + .62, 0, K.z - .3), (K.x + .62, 0, K.z - .75), (K.x + .82, 0, K.z - .92)], .14, "#9aa3b5", weich=True), [stab((K.x + .32, j * .22, K.z - .22), (K.x + .7, j * .28, K.z - .3), .06, "weiss", .015) for j in (-1, 1)]))
@w("蛇", 14, 18)
def _(): f = "gruen"; rohr([(1.15, .3, -.75), (.6, .55, -.75), (-.2, .3, -.75), (.5, -.25, -.75), (-.4, -.4, -.72), (-.85, 0, -.55), (-.55, .1, .05), (-.35, -.05, .45)], .17, f, weich=True); kugel(-.3, -.12, .55, .27, f, (1.1, 1.2, .8), rz=20); [kugel(-.3 + k * .15, -.32, .65, .055, "schwarz") for k in (-1, 1)]; stab((-.28, -.4, .48), (-.26, -.68, .42), .02, R); [stab((-.26, -.68, .42), (-.26 + k * .07, -.8, .4), .016, R) for k in (-1, 1)]; [kugel(x, y, z, .07, "gelb", (1, 1, .5)) for x, y, z in ((.5, -.27, -.59), (.05, -.38, -.57), (-.45, -.42, -.55), (.6, .5, -.6))]
@w("老鼠", 14, 8)
def _(): f = "#a5a3b0"; kugel(0, .1, -.4, .5, f, (.9, 1, 1.05)); kugel(0, -.3, -.42, .3, "weiss", (.9, .5, 1.1)); kopf_t(0, -.1, .22, .38, f, ("gross",)); [(kugel(k * .42, 0, .58, .28, f, (1, .4, 1)), kugel(k * .42, -.08, .58, .19, "rosa", (1, .4, 1))) for k in (-1, 1)]; [kugel(k * .14, -.52, -.25, .08, "rosa") for k in (-1, 1)]; [kugel(k * .25, -.4, -.85, .12, "rosa", (1, 1.6, .5)) for k in (-1, 1)]; rohr([(.2, .4, -.8), (.8, .4, -.8), (.95, .3, -.4), (1.25, .3, -.35)], .045, "rosa", weich=True)
@w("动物园", 14, 12, 1)
def _(): [box(k * 1.15, 0, .0, .3, .4, 1.9, "holz", .05) for k in (-1, 1)]; box(0, -.02, 1.0, 2.9, .3, .45, R, .06); text("ZOO", .36, "weiss", 0, -.2, 1.0, d=.03); eleganz()
def eleganz(): tier("#9aa3b5", l=.82, h=.58, b=.52, bein=.45, br=.19, hals=(.6, .22), hr=.35, k=.45, schn=None, ohr=None, schwanz="quaste", huf="#8089a0", s=.72, y=.3, x=-.1, fn=lambda K, Z: ([kugel(K.x - .12, j * .52, K.z + .02, .46, "#8790a5", (.25, .85, 1.05), rz=j * 30) for j in (-1, 1)], rohr([(K.x + .35, 0, K.z - .05), (K.x + .62, 0, K.z - .3), (K.x + .62, 0, K.z - .75), (K.x + .82, 0, K.z - .92)], .14, "#9aa3b5", weich=True)))
@w("熊", 14, 10)
def _(): tier("#8a5a36", l=.8, h=.5, b=.45, bein=.42, br=.17, hals=(.55, .25), hr=.32, k=.38, schn=(.18, .18), sf="#c69a6d", ohr="rund", schwanz="kurz")
@w("狼", 14, 10)
def _(): tier("#7f8594", l=.7, h=.32, b=.28, bein=.55, br=.09, hals=(.55, .42), hr=.24, k=.31, schn=(.34, .13), sf="hgrau", ohr="spitz", schwanz="busch", bauch="hgrau")
@w("狐狸", 14, 10)
def _(): tier("#f07a2a", l=.62, h=.27, b=.24, bein=.42, br=.07, hals=(.5, .38), hr=.17, k=.29, schn=(.3, .1), sf="weiss", ohr="spitz", schwanz=None, huf="schwarz", fn=lambda K, Z: (kugel(-.95, 0, Z + .1, .22, "#f07a2a", (2.0, .9, .95), ry=25), kugel(-1.3, 0, Z + .27, .14, "weiss", (1.4, .9, .9), ry=25)))
@w("鹿", 14, 8)
def _(): tier("#b9763f", l=.65, h=.32, b=.27, bein=.75, br=.07, hals=(.45, .7), hr=.14, k=.25, schn=(.24, .13), sf="hholz", ohr="seite", schwanz="kurz", huf="dbraun", bauch="hholz", fn=lambda K, Z: [(rohr([(K.x - .05, j * .12, K.z + .18), (K.x - .12, j * .35, K.z + .5), (K.x - .1, j * .42, K.z + .95)], .04, "hholz", weich=True), stab((K.x - .1, j * .31, K.z + .45), (K.x + .15, j * .35, K.z + .7), .035, "hholz", .015), stab((K.x - .12, j * .39, K.z + .68), (K.x + .12, j * .5, K.z + .95), .035, "hholz", .015)) for j in (-1, 1)])
@w("长颈鹿", 14, 8)
def _(): tier("#f2c14e", l=.6, h=.34, b=.28, bein=.95, br=.075, hals=(.5, 1.45), hr=.12, k=.23, schn=(.24, .12), sf="hholz", ohr="seite", schwanz="quaste", huf="dbraun", fn=lambda K, Z: (flecken(.6, .28, .34, Z, 13, "#b5692a", .1, 5), [kugel(.36 + .275 * t, j * .13, Z + .07 + 1.38 * t, .075, "#b5692a", (1, .6, 1.2)) for t in (.15, .35, .55, .75) for j in (-1, 1)], [(stab((K.x - .05, j * .09, K.z + .15), (K.x - .07, j * .1, K.z + .4), .03, "#f2c14e"), kugel(K.x - .07, j * .1, K.z + .42, .055, "dbraun")) for j in (-1, 1)]))
@w("斑马", 14, 10)
def _(): tier("weiss", l=.72, h=.37, b=.32, bein=.65, br=.09, hals=(.6, .6), hr=.17, k=.27, schn=(.28, .16), sf="#4a4652", nase=None, ohr="spitz", schwanz="quaste", huf="schwarz", fn=lambda K, Z: (streifen_(.72, .32, .37, Z, (-.8, -.55, -.3, -.05, .2, .45), "schwarz", .035), [ring(.5 + .24 * t, 0, Z + .15 + .42 * t, .205 - .02 * t, .025, "schwarz", "z", ry=28) for t in (.25, .6, .95)], [ring(i * .47, j * .18, .3 + .16 * m, .1, .02, "schwarz") for i in (-1, 1) for j in (-1, 1) for m in range(2)], [kugel(K.x - .18 - .09 * i, 0, K.z + .24 - .13 * i, .09, "schwarz", (1, .5, 1.3)) for i in range(5)]))
def meertier(f, bauch, l=1.2, h=.42, finne=.45, maul="hai", x=0, z=0, s=1, ry=0):
    with T(x, 0, z, s=s, ry=ry): 
        g = lambda u: h * math.sin(math.pi * min(1, u ** .62)) ** .8 * (1 - .15 * u) + .03
        haut(lambda u, v: (-l + 2 * l * u, g(u) * .8 * math.cos(6.283 * v), g(u) * math.sin(6.283 * v)), f, 40, 30, .04); haut(lambda u, v: (-l + .06 + 1.5 * l * u, g(u * .75 + .02) * .83 * math.cos(math.pi + math.pi * v), g(u * .75 + .02) * 1.03 * math.sin(math.pi + math.pi * v) * .98), bauch, 30, 16, .04)
        finne and platte([(-.05, h * .8), (.4, h * .8), (.38, h * .8 + finne)], .1, f, r=.03); [platte([(l * .9, -.03), (l * 1.02, .04), (l * 1.38, k * .48), (l * 1.18, k * .02)], .1, f, r=.03) for k in (-1, 1)]; [platte([(-.45, -.1), (-.05, -.15), (.1, -.6)], .09, f, 0, j * h * .85, 0, rx=90 - j * 25, r=.02) for j in (-1, 1)]
        [kugel(-l * .62, j * g(.19) * .74, .1, .055, "schwarz") for j in (-1, 1)]
@w("鲨鱼", 14, 6)
def _(): meertier("#7d8ba3", "weiss", finne=.55); [stab((-.42 + .1 * i, -.36, .08), (-.4 + .1 * i, -.35, -.12), .012, "dgrau") for i in range(3)]; [rot([(0, 0), (.05, .1), (0, .1)], "weiss", -.98 + .08 * i, -.24 - .025 * i, -.18) for i in range(5)]
@w("鲸鱼", 14, 8)
def _(): 
    kugel(-.25, 0, 0, .8, "#3f7fd6", (1.25, .9, .9)); kugel(-.3, 0, -.12, .78, "weiss", (1.18, .88, .82)); rohr([(.4, 0, .05), (.95, 0, .15), (1.25, 0, .6)], .25, "#3f7fd6", weich=True); [kugel(1.3 + k * .25, 0, .82, .2, "#3f7fd6", (1.5, .7, .55), ry=-k * 30) for k in (-1, 1)]; kugel(-.8, -.6, .1, .06, "schwarz"); [stab((-1.1 + .16 * i, -.52 - .05 * i, -.32), (-1.0 + .16 * i, -.4 - .05 * i, -.5), .012, "hgrau") for i in range(5)]; kugel(.1, -.72, -.3, .25, "#3f7fd6", (1.2, .4, .7), ry=25)
    [rohr([(-.3, 0, .7), (-.3 + k * .05, 0, 1.0), (-.3 + k * .3, 0, 1.15), (-.3 + k * .42, 0, .95)], .06, "hblau", weich=True) for k in (-1, 1)]
@w("海豚", 14, 8)
def _(): meertier("#5f9fd6", "weiss", 1.05, .36, .35, ry=0, z=.1); stab((-1.0, 0, .06), (-1.32, 0, .02), .1, "#5f9fd6", .06)
@w("企鹅", 14, 8)
def _(): kugel(0, 0, -.2, .62, "schwarz", (.95, .85, 1.35)); kugel(0, -.16, -.25, .53, "weiss", (.9, .85, 1.3)); kugel(0, 0, .72, .4, "schwarz"); [kugel(k * .15, -.17, .7, .24, "weiss") for k in (-1, 1)]; rot([(0, .28), (.1, 0), (0, 0)], "orange", 0, -.36, .65, rx=90); [kugel(k * .15, -.4, .78, .05, "schwarz") for k in (-1, 1)]; [kugel(k * .62, 0, -.1, .22, "schwarz", (.4, .8, 2.3), ry=-k * 16) for k in (-1, 1)]; [kugel(k * .25, -.25, -1.02, .2, "orange", (1, 1.5, .45)) for k in (-1, 1)]
@w("鳄鱼", 14, 16)
def _():
    with T(-.1, 0, -.45, rz=-28): f = "#4f9a3f"; haut(lambda u, v: (-1.5 + 2.2 * u, (.06 + .3 * math.sin(math.pi * min(1, u * .9)) ** .7) * math.cos(6.283 * v), .22 + (.05 + .24 * math.sin(math.pi * min(1, u * .9)) ** .7) * math.sin(6.283 * v)), f, 40, 24, .04); box(1.0, 0, .32, .95, .42, .17, f, .08, ry=-12); box(1.0, 0, .1, .95, .4, .13, f, .06); [rot([(0, 0), (.035, .1), (0, .1)], "weiss", .7 + .13 * i, j * .18, .13 + .02 * i) for i in range(6) for j in (-1, 1)]; [(kugel(.62, j * .15, .52, .13, f), kugel(.7, j * .17, .55, .05, "schwarz")) for j in (-1, 1)]; [rot([(0, .16), (.07, 0), (0, 0)], "dgruen", -1.2 + .22 * i, 0, .32 + .15 * math.sin(math.pi * i / 8)) for i in range(8)]; [(stab((i, j * .3, .15), (i + .08, j * .48, -.12), .09, f), kugel(i + .13, j * .5, -.15, .1, f, (1.4, 1, .5))) for i in (-.75, .3) for j in (-1, 1)]
@w("青蛙", 14, 12)
def _(): f = "gruen"; kugel(0, 0, -.35, .62, f, (1.1, .95, .8)); kugel(0, -.3, -.42, .45, "#d9f2a0", (1.05, .7, .85)); kugel(0, -.12, .15, .5, f, (1.2, .9, .72)); [(kugel(k * .32, -.12, .5, .19, f), kugel(k * .32, -.27, .53, .12, "weiss"), kugel(k * .32, -.36, .53, .065, "schwarz")) for k in (-1, 1)]; rohr([(-.42, -.48, .12), (0, -.6, -.02), (.42, -.48, .12)], .025, "dgruen", weich=True); [(kugel(k * .68, .05, -.5, .3, f, (.7, 1.3, .9)), kugel(k * .62, -.42, -.82, .17, f, (1.4, 1.3, .4)), stab((k * .4, -.42, -.35), (k * .35, -.62, -.8), .09, f), kugel(k * .35, -.68, -.83, .12, f, (1.3, 1.2, .4))) for k in (-1, 1)]
@w("蝴蝶", 14, 8)
def _(): schmett(0, 0, 0, 1.1, R, 0)
def biene(x=0, y=0, z=0, s=1):
    with T(x, y, z, s=s, rz=-30): kugel(0, 0, 0, .5, "gelb", (1.35, 1, 1)); [ring(a, 0, 0, r, .085, "schwarz", "x") for a, r in ((-.32, .43), (0, .465), (.3, .43))]; kugel(.72, 0, .08, .34, "gelb"); [kugel(.94, j * .17, .16, .07, "schwarz") for j in (-1, 1)]; [rohr([(.8, j * .1, .38), (.9, j * .15, .62), (1.05, j * .2, .68)], .025, "schwarz", weich=True) for j in (-1, 1)]; [kugel(-.05, j * .38, .62, .34, "#dff1ff", (.75, .5, 1.3), rx=-j * 35) for j in (-1, 1)]; stab((-.65, 0, 0), (-.88, 0, -.02), .06, "schwarz", .005)
@w("蜜蜂", 14, 10)
def _(): biene()
@w("蜘蛛", 14, 24)
def _(): kugel(0, .25, 0, .5, "schwarz", (1, 1.1, .85)); kugel(0, -.38, -.05, .3, "schwarz"); [kugel(k * .1, -.65, .05, .07, "weiss") for k in (-1, 1)]; [kugel(k * .1, -.71, .05, .035, "schwarz") for k in (-1, 1)]; plusz(); [rohr([(k * .22, -.3 + .13 * i, -.05), (k * .85, -.75 + .42 * i, .42), (k * 1.25, -1.0 + .62 * i, -.45)], .045, "schwarz") for k in (-1, 1) for i in range(4)]
def plusz(): platte([(0, 0), (.16, .2), (-.16, .2)], .06, R, 0, .25, .42, rx=0, r=.01); platte([(0, 0), (-.16, -.2), (.16, -.2)], .06, R, 0, .25, .42, rx=0, r=.01)
@w("蚂蚁", 14, 14)
def _():
    with T(0, 0, 0, rz=-22): f = "#7a2f1f"; kugel(-.75, 0, .05, .42, f, (1.3, .9, .9)); kugel(0, 0, 0, .24, f, (1.3, .9, .9)); kugel(.55, 0, .1, .32, f); [kugel(.76, j * .17, .2, .06, "schwarz") for j in (-1, 1)]; [rohr([(.7, j * .1, .35), (.95, j * .2, .7), (1.2, j * .25, .6)], .03, f) for j in (-1, 1)]; [rohr([(-.18 + .18 * i, j * .15, -.05), (-.35 + .35 * i, j * .55, .25), (-.5 + .5 * i, j * .8, -.55)], .04, f) for i in range(3) for j in (-1, 1)]
@w("养", 14, 12, 1)
def _(): box(.75, .3, -.5, .95, .9, .75, "holz", .02); platte([(-.65, 0), (.65, 0), (0, .55)], 1.05, R, .75, .3, -.13, r=.03); platte(weichform([(-.22, -.35), (.22, -.35), (.22, .05), (0, .2), (-.22, .05)], 4), .05, "schwarz", .75, -.17, -.5, r=.01); hund_(x=-.55, y=-.2, s=.75)
@w("喂", 14, 12)
def _(): mensch(-.95, .1, -.9, s=.85, hemd="gelb", re=(.55, -.35, .75), **MAED); napf(-.05, -.25, -.85); tier("#c98a4b", l=.62, h=.32, b=.3, bein=.5, br=.1, hals=(.6, .1), k=.33, ohr="haeng", of="#8a5a2f", x=1.05, y=.15, s=.72, rz=-160)
def napf(x, y, z): rot([(0, 0), (.34, 0), (.26, .22), (.22, .22), (.2, .12), (0, .12)], R, x, y, z); [kugel(x + .1 * math.cos(a), y + .1 * math.sin(a), z + .2, .07, "#8a5a2f") for a in range(6)]
@w("飞", 14, 6)
def _(): vogel(0, 0, 0, 1, flug=True); wolke_w(-1.3, .8, -.9, .45); wolke_w(1.3, .9, .95, .4)
@w("游", 14, 10)
def _(): box(0, .5, 0, 2.8, .1, 1.7, "#6bbcf5", .06); fisch(-.1, 0, 0, .75, "orange", "#ffd08a", "#ff6a1a"); [ring(-1.05 - .12 * i, -.1, .25 + .28 * i, .07 + .03 * i, .02, "weiss", "y") for i in range(3)]
@w("跑", 14, 8)
def _(): pferd(lauf=True)
@w("咬", 14, 10)
def _(): tier("#c98a4b", l=.62, h=.32, b=.3, bein=.5, br=.1, hals=(.55, .42), k=.33, ohr="haeng", of="#8a5a2f", fn=lambda K, Z: (stab((K.x + .42, -.5, K.z - .26), (K.x + .42, .5, K.z - .26), .06, "weiss"), [kugel(K.x + .42 + a, j * .52, K.z - .26, .085, "weiss") for j in (-1, 1) for a in (-.06, .06)]))
@w("叫", 14, 10)
def _(): hund_(x=-.35); [ring(.62, -.75, .12, r, .05, R, "y", von=-38, bis=38) for r in (.3, .52, .74)]
@w("爬", 14, 10)
def _(): stab((.35, 0, -1.2), (.35, 0, 1.4), .2, "braun"); [kugel(.35 + a, .1, 1.4 + b, r, "gruen") for a, b, r in ((-.4, .15, .42), (.35, .2, .42), (0, .5, .45))]; affe_k(-.15, -.1, 0)
def affe_k(x, y, z): f = "#9a6236"; kugel(x, y, z - .15, .32, f, (.9, .9, 1.25)); kugel(x, y - .02, z + .5, .32, f); [kugel(x + k * .33, y, z + .52, .12, f) for k in (-1, 1)]; kugel(x - .02, y - .25, z + .46, .2, "hholz", (1.1, .6, 1)); [kugel(x + k * .09, y - .33, z + .55, .04, "schwarz") for k in (-1, 1)]; [stab((x + .1, y - .1, z + .15), (x + .62, y - .12, z + .55), .08, f), stab((x + .1, y + .1, z + .1), (x + .65, y - .15, z + .2), .08, f), stab((x + .1, y - .1, z - .4), (x + .62, y - .15, z - .35), .09, f), stab((x + .05, y, z - .45), (x + .6, y - .15, z - .7), .09, f)]; rohr([(x - .2, y + .1, z - .45), (x - .6, y + .1, z - .5), (x - .75, y, z - .05), (x - .55, y, z + .1)], .05, f, weich=True)
@w("抓", 14, 8)
def _(): katze(x=-.35, y=.1, s=.95); maus_k(1.0, -.65, -.75)
def maus_k(x, y, z): kugel(x, y, z, .2, "#a5a3b0", (1.4, .9, .9)); [kugel(x + .2, y + j * .12, z + .17, .09, "rosa", (.5, 1, 1)) for j in (-1, 1)]; kugel(x + .3, y, z, .04, "rosa"); rohr([(x - .25, y, z), (x - .45, y - .05, z + .1), (x - .62, y - .05, z)], .025, "rosa", weich=True); [kugel(x + .23, y + j * .08, z + .06, .025, "schwarz") for j in (-1, 1)]
