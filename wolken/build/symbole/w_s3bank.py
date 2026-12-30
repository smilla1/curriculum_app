from verkehr import *
from w_s1stadt import tempelbau, stern
from w_e5kochen import haken
def schein(x=0, y=0, z=0, s=1, f="#7fc98a", w_="€", rx=90, ry=0, rz=0, d=.05):
    """Geldschein, steht aufrecht (rx=90) oder liegt (rx=0)."""
    with T(x, y, z, rx - 90, ry, rz, s): box(0, 0, 0, 1.6, d, .8, f, .02); box(0, -d / 2, 0, 1.4, .06, .62, "#eef7e8", .01); platte(kreis(.24, 40), .07, f, 0, -d / 2 - .012, 0, r=.004); text(w_, .3, "weiss", 0, -d / 2 - .045, 0, d=.02); [box(k * .55, -d / 2 - .01, k * .18, .16, .06, .1, f, .005) for k in (-1, 1)]
def coin(x=0, y=0, z=0, r=.4, w_="€", f="gold", rx=0, rz=0, ry=0):
    with T(x, y, z, rx, ry, rz): zyl(0, 0, 0, r, r * .22, f, "y"); zyl(0, -r * .04, 0, r * .82, r * .2, "#ffd86a" if f == "gold" else "hgrau", "y"); text(w_, r * 1.15, "#c98a10" if f == "gold" else "dgrau", 0, -r * .14, 0, d=.02)
def stapel_(x, y, z, n, r=.3, f="gold"): [zyl(x + .015 * (-1) ** i, y, z + r * .28 * (i + .5), r, r * .27, f if i % 2 else "#ffd86a") for i in range(n)]
def karte(x=0, y=0, z=0, s=1, f="blau", name="BANK", ry=-14):
    with T(x, y, z, ry=ry, s=s): box(0, 0, 0, 1.7, .08, 1.08, f, .04); box(-.5, -.04, .08, .3, .04, .24, "gold", .03); [stab((-.62 + .13 * i, -.06, .02 + .06 * (i % 2)), (-.55 + .13 * i, -.06, .02 + .06 * (i % 2)), .008, "dbraun") for i in range(3)]; [box(-.62 + .34 * i, -.045, -.2, .24, .03, .09, "weiss", .01) for i in range(4)]; name and text(name, .2, "weiss", .4, -.05, .34, d=.015)
def bankhaus(s=1, x=0, y=0, z=0):
    with T(x, y, z, s=s): tempelbau(lambda x, y, z: coin(x, y, z + .02, .24))
@w("银行", 18, 12)
def _(): bankhaus()
@w("信用卡", 16, 12)
def _(): karte(f=R, name=""); [zyl(.38 + .2 * i, -.12, .3, .17, .04, f, "y", ry=0) for i, f in enumerate(("orange", "gelb"))]
@w("银行卡", 16, 12)
def _(): karte(f="blau", name="BANK")
def automat(): box(0, .2, 1.1, 1.3, .8, 2.2, "blau", .08); box(0, -.2, 1.5, .85, .06, .55, "#a9dcfa", .04); box(0, -.32, 1.0, 1.05, .3, .1, "stahl", .03); [box(-.28 + .13 * i, -.36 , 1.06 + .0, .1, .08, .03, "weiss", .01) for i in range(4)]; box(0, -.2, .65, .8, .06, .16, "schwarz", .03); box(0, -.05, 2.0, 1.32, .5, .3, R, .05); text("ATM", .24, "weiss", 0, -.32, 2.0, d=.02); box(.38, -.21, 1.18, .24, .05, .05, "schwarz", .01)
@w("取款机", 20, 12)
def _(): automat(); schein(0, -.42, .62, .4, rx=40)
@w("取钱", 20, 12, 1)
def _():
    with blass(): automat()
    schein(0, -.55, .6, .55, rx=25); pfeil((0, -.8, .35), (0, -1.0, -.35), R, .07, .21)
@w("存钱", 20, 12, 1)
def _(): sparschwein(); coin(0, 0, 1.45, .3); pfeil((.6, 0, 1.75), (.6, 0, 1.0), R, .06, .19)
def sparschwein(f="#ff9fb8"): kugel(0, 0, .3, .8, f, (1.15, .9, .88)); box(0, 0, 1.0, .5, .1, .04, "#b0405e", .01); zyl(.95, 0, .3, .25, .25, "#ff7f9f", "x"); [kugel(1.08, k * .09, .32, .045, "#b0405e") for k in (-1, 1)]; [platte([(-.18, 0), (.18, 0), (.05, .32)], .1, "#ff7f9f", .45, k * .35, .85, rz=30 * k) for k in (-1, 1)]; [kugel(.72, k * .42, .55, .06, "schwarz") for k in (-1, 1)]; [zyl(a, b, -.4, .16, .35, "#ff7f9f") for a in (-.45, .45) for b in (-.35, .35)]; rohr([(-.88, 0, .4), (-1.05, .05, .5), (-1.0, .1, .62), (-1.12, .05, .7)], .04, "#ff7f9f", weich=True)
@w("账户", 16, 12, 1)
def _():
    box(0, 0, 0, 1.2, .16, 2.0, "schwarz", .12); box(0, -.06, 0, 1.05, .08, 1.8, "weiss", .06); zyl(0, -.11, .55, .22, .04, "blau", "y"); kugel(0, -.13, .61, .08, "weiss", (1, .4, 1)); platte([(-.13, -.1), (.13, -.1), (.08, .02), (-.08, .02)], .03, "weiss", 0, -.14, .5); text("888 €", .24, "gruen", 0, -.11, .12, d=.02); [(stab((-.38, -.11, -.18 - .2 * i), (.05, -.11, -.18 - .2 * i), .025, "grau"), text(t, .16, f, .32, -.11, -.18 - .2 * i, d=.01)) for i, (t, f) in enumerate((("+50", "gruen"), ("-20", R), ("+30", "gruen")))]
@w("转账", 16, 14, 1)
def _(): bankhaus(.5, -1.15); bankhaus(.5, 1.15); coin(0, -.6, 1.75, .28); pfeil((-1.0, -.6, 1.35), (1.05, -.6, 1.35), R, .07, .22)
@w("利息", 16, 12, 1)
def _(): [stapel_(-.9 + .7 * i, 0, 0, 2 + 3 * i) for i in range(3)]; text("%", .75, R, -.75, 0, 1.25, d=.06); [zyl(.5, 0, .3 * .28 * (8.5 + i), .3, .08, R) for i in range(2)]
@w("贷款", 16, 12, 1)
def _(): bankhaus(.62, -.75, .1); mensch(1.15, -.1, 0, s=.95, hemd=R, li=(-.5, -.4, 1.05), **MANN); schein(.35, -.55, .95, .4); pfeil((-.3, -.6, 1.5), (.7, -.6, 1.5), "gelb", .055, .18)
@w("钱", 16, 16)
def _(): [schein(0 + .08 * i, .1 - .12 * i, .55 + .0 * i, 1.0, ry=-8 + 9 * i) for i in range(3)]; stapel_(-.55, -.75, 0, 4); stapel_(.15, -.85, 0, 6); stapel_(.8, -.7, 0, 3)
@w("元", 14, 10, 1)
def _(): schein(0, 0, 0, 1.25, "#e0565a", "¥")
@w("块", 14, 10, 1)
def _(): coin(0, 0, 0, 1.0, "¥", "stahl")
@w("角", 14, 10, 1)
def _(): coin(-.6, .1, 0, .65, "¥", "stahl"); text("=", .5, "weiss", .28, 0, 0, d=.05); [coin(.75 + .33 * (i % 4) - .05 * (i // 4), -.1 - .05 * i, .4 - .4 * (i // 4), .17, "1") for i in range(10)]
@w("现金", 16, 16)
def _(): [schein(-.3 + .25 * i, .1 * -i, .5, .85, f, ry=-20 + 20 * i) for i, f in enumerate(("#7fc98a", "#e0a05a", "#7fa8e0"))]; [coin(x, -.7, z, .24, rx=0) for x, z in ((-.35, -.35), (.15, -.4), (.65, -.32))]
@w("零钱", 22, 52)
def _():
    from handmodell import hand3
    hand3(h=dict(zeige=(12, 16, 10, 2), mittel=(12, 16, 10, 0), ring=(13, 16, 10, -2), klein=(16, 18, 12, -5), daumen=(6, -14, 0, 4, 4)), rx=90, rz=90, dick=.03, s=1.25, arm=.45)
    for x, y, z, f in ((-.1, .02, .285, "weiss"), (.22, -.08, .26, "#9ea3b5"), (.12, .24, .275, "weiss"), (.08, .05, .335, "#9ea3b5")): zyl(x, y, z, .15, .05, f, b=.015); ring(x, y, z + .025, .115, .01, "dgrau" if f != "weiss" else "grau", "z")
def hand_offen(x=0, y=0, z=0, s=1, rz=0):
    with T(x, y, z, rz=rz, s=s): box(0, 0, 0, 1.0, 1.0, .28, "haut", .13); [stab((-.36 + .24 * i, .45, .02), (-.4 + .27 * i, 1.0 - .08 * abs(i - 1.5), .14), .12, "haut") for i in range(4)]; stab((.42, -.2, .02), (.82, .2, .16), .13, "haut"); stab((0, -.5, 0), (0, -1.0, -.05), .33, "haut"); zyl(0, -1.1, -.05, .42, .5, "blau", "y")
@w("人民币", 16, 14, 1)
def _(): [schein(.05 * i, .15 * i, .25 * i, 1.0, f, "¥", ry=-5) for i, f in enumerate(("#e0565a", "#5fb57a", "#5f8fd0"))][::-1]; flagge_cn(1.15, -.35, .1, .85)
def flagge_cn(x, y, z, s=1):
    with T(x, y, z, s=s): stab((-.6, 0, -.7), (-.6, 0, .62), .035, "stahl"); platte([(-.57, .6), (.6, .6), (.6, -.2), (-.57, -.2)], .05, R, r=.01); stern(-.32, -.04, .36, .17); [stern(-.05, -.04, .5 - .12 * i, .05) for i in range(3)]
@w("硬币", 16, 12)
def _(): coin(-.35, .15, .1, .75); coin(.65, -.35, -.25, .5, "1", "stahl")
@w("纸币", 16, 12)
def _(): schein(-.1, .15, .2, 1.1, ry=-10); schein(.2, -.15, -.35, 1.1, "#e0a05a", ry=6)
def waehrung(z_, f, fz): schein(-.2, .2, .25, 1.05, f, z_, ry=-10); coin(.75, -.35, -.35, .5, z_)
@w("欧元", 16, 12)
def _(): waehrung("€", "#7fa8e0", 0)
@w("美元", 16, 12)
def _(): waehrung("$", "#7fc98a", 0)
@w("汇率", 14, 10, 1)
def _(): coin(-.85, 0, 0, .6, "€"); coin(.85, 0, 0, .6, "¥", "stahl"); text("=", .7, R, 0, -.05, 0, d=.05); text("1", .45, "weiss", -.85, 0, .95, d=.04); text("8", .45, "weiss", .85, 0, .95, d=.04)
@w("换钱", 14, 10, 1)
def _(): schein(-.95, 0, 0, .75, "#7fa8e0", "€"); schein(.95, 0, 0, .75, "#e0565a", "¥"); tausch(.62)
def tausch(z=.6, b=.75): rohr([(-b, 0, z), (0, 0, z + .4), (b * .7, 0, z + .15)], .06, "gelb", weich=True); pfeil((b * .55, 0, z + .24), (b * 1.05, 0, z - .06), "gelb", .06, .19); rohr([(b, 0, -z), (0, 0, -z - .4), (-b * .7, 0, -z - .15)], .06, "gelb", weich=True); pfeil((-b * .55, 0, -z - .24), (-b * 1.05, 0, -z + .06), "gelb", .06, .19)
@w("付款", 16, 12, 1)
def _(): 
    from w_s4kaufen import kasse
    kasse(0, .1, 0, .9); karte(1.15, -.75, 1.0, .5, "blau", "", ry=-25); hand(1.55, -.7, .8, ry=-60, s=.5, aermel=R)
def leih(rueck):
    from runde3 import zu
    mensch(-1.0, 0, 0, rz=58, hemd=R, re=(.3, -.3, .75), li=zu(-1.0, 0, 58, (-.4, -.35, 1.1)), **MANN)
    with blass(): mensch(1.0, 0, 0, rz=-58, li=(-.3, -.3, .75), re=zu(1.0, 0, -58, (.4, -.35, 1.1)), rock="grau", **FRAU)
    buch(0, -.35, 1.25, s=.42, f="blau"); pfeil((.5, -.5, 2.1), (-.5, -.5, 2.1), "gelb", .06, .2) if not rueck else pfeil((-.55, -.5, 1.85), (.55, -.5, 1.85), "gelb", .06, .2)
@w("借", 14, 10, 1)
def _(): leih(False)
def ellpfeil(a, b, von, bis, f="gelb", r=.07, k=.22, y=0, z=0):
    """Pfeil auf einer Ellipse, Winkel in Grad."""
    P = lambda t: (a * math.cos(math.radians(t)), y, z + b * math.sin(math.radians(t))); n = 40; s = 1 if bis > von else -1
    rohr([P(von + (bis - von) * i / n) for i in range(n + 1)], r, f); kugel(*P(von), r, f); p, q = Vector(P(bis)), Vector(P(bis + s * 9)); d = (q - p).normalized(); o = rot([(0, 0), (k * .85, 0), (k, .03), (.02, k * 1.6), (0, k * 1.62)], f); o.matrix_world = STAPEL[-1] @ Matrix.Translation(p - d * .04) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4()
def gegenueber(ware, links=True, pf=1, x=.86, fp="gelb"):
    """Zwei Figuren sehen sich an, ware in der Mitte; links/rechts farbig, Pfeil pf=1 nach rechts, -1 nach links."""
    l = lambda: mensch(-x, 0, 0, rz=62, hemd=R, li=(-.12, -.58, 1.12), **MANN); r = lambda: mensch(x, 0, 0, rz=-62, hemd=R, re=(.12, -.58, 1.12), **FRAU)
    with blass(): (r if links else l)()
    (l if links else r)(); ware(); pf and pfeil((-.62 * pf, -.3, 2.3), (.62 * pf, -.3, 2.3), fp, .08, .24)
@w("还", 8, 8, 1)
def _():
    gegenueber(lambda: buch(0, -.42, 1.2, s=.52, f="blau"))
@w("换", 10, 6, 1)
def _():
    with T(-1.0, 0, 0, s=.72): kugel(0, 0, 0, .75, R); stiel_()
    with T(1.0, 0, 0, s=.72): kugel(0, 0, 0, .75, "orange")
    ellpfeil(1.25, 1.05, 140, 48); ellpfeil(1.25, 1.05, -40, -132)
def stiel_(): rohr([(0, 0, .7), (.02, 0, .85), (.1, 0, 1.05)], .05, "dbraun", weich=True)
@w("赚", 14, 12, 1)
def _(): mensch(-.5, 0, 0, hemd=R, mund="froh", augen="froh", li=(-.55, -.2, 1.5), re=(.55, -.2, 1.5), **MANN); sack_geld(.75, -.3, 0, .75); pfeil((1.55, -.2, .3), (1.55, -.2, 1.6), "gruen", .08, .24)
def sack_geld(x, y, z, s=1, w_="€"):
    with T(x, y, z, s=s): rot(rund([(0, 0), (.55, 0), (.78, .4), (.6, .85), (.25, 1.1), (.35, 1.35), (.3, 1.35)]), "#c9a06a"); ring(0, 0, 1.1, .27, .05, "dbraun"); text(w_, .7, "dgruen", 0, -.76, .5, d=.04)
@w("存", 14, 16, 1)
def _(): box(0, 0, 0, 1.5, 1.0, 1.0, "dgrau", .06); box(0, -.5, 0, 1.3, .08, .8, "hgrau", .04); zyl(0, -.58, 0, .22, .1, "metall", "y"); [stab((0, -.64, 0), (.28 * math.cos(a), -.64, .28 * math.sin(a)), .03, "metall") for a in (.4, 2.0, 3.55, 5.1)]; box(0, 0, .52, .7, .12, .05, "schwarz", .01); schein(0, 0, .95, .42, rz=0); pfeil((.75, 0, 1.45), (.75, 0, .7), R, .06, .19)
@w("节约", 14, 14, 1)
def _(): sparschwein(); [coin(x, y, z, .16) for x, y, z in ((-.1, 0, 1.25), (.12, 0, 1.55))]; haken(1.4, -.4, 1.5, .8)
@w("免费", 14, 10, 1)
def _(): platte([(-1.0, -.42), (.75, -.42), (1.1, 0), (.75, .42), (-1.0, .42)], .1, "gruen", r=.03); zyl(.78, -.05, 0, .08, .08, "weiss", "y"); text("0 €", .55, "weiss", -.2, -.07, 0, d=.03); rohr([(.78, 0, 0), (1.2, 0, .25), (1.35, 0, .6)], .025, "creme", weich=True)
@w("收入", 14, 12, 1)
def _(): 
    box(0, 0, 0, 1.7, .22, 1.05, "dbraun", .08); box(.62, -.12, 0, .5, .1, .32, "braun", .05); zyl(.52, -.18, 0, .07, .05, "gold", "y"); schein(-.1, .0, .8, .62, ry=5); pfeil((-.85, -.05, 1.75), (-.85, -.05, .75), "gruen", .08, .24)
@w("花钱", 14, 12, 1)
def _(): box(0, 0, 0, 1.7, .22, 1.05, "dbraun", .08); box(.62, -.12, 0, .5, .1, .32, "braun", .05); zyl(.52, -.18, 0, .07, .05, "gold", "y"); [schein(x, 0, z, .5, ry=r) for x, z, r in ((-.45, .85, -15), (.25, 1.15, 10), (.9, 1.55, 28))]; pfeil((-.95, -.05, .75), (-.95, -.05, 1.75), R, .08, .24)
@w("发票", 14, 12)
def _(): box(0, 0, 0, 1.35, .05, 1.85, "weiss", .02); box(0, -.03, .72, 1.35, .04, .4, "blau", .01); text("RECHNUNG", .19, "weiss", 0, -.06, .72, d=.01); [(stab((-.5, -.04, .3 - .22 * i), (.1, -.04, .3 - .22 * i), .025, "grau"), stab((.32, -.04, .3 - .22 * i), (.52, -.04, .3 - .22 * i), .025, "grau")) for i in range(4)]; ring(.3, -.05, -.62, .22, .035, R, "y"); platte([((.13 if i % 2 == 0 else .055) * math.sin(math.pi * i / 5), (.13 if i % 2 == 0 else .055) * math.cos(math.pi * i / 5)) for i in range(10)], .03, R, .3, -.05, -.62, r=.003)
@w("退钱", 8, 8, 1)
def _():
    gegenueber(lambda: schein(0, -.42, 1.2, .46), pf=-1)
    with blass(): box(.33, .12, .42, .42, .6, .84, "grau", .04)
def qr_echt(x, y, z, b, d=.02):
    """QR-Code mit 21 Feldern und drei sauberen Ecken."""
    n = 21; c = b / n; q = random.Random(11); m = [[0] * n for _ in range(n)]
    for j in range(n):
        for i in range(n):
            if (i < 8 and j < 8) or (i > 12 and j < 8) or (i < 8 and j > 12): continue
            m[j][i] = q.random() < .5
    for j in range(n):
        i = 0
        while i < n:
            k = i
            while k < n and m[j][k]: k += 1
            if k > i: box(x - b / 2 + c * (i + k) / 2, y, z + b / 2 - c * (j + .5), c * (k - i), d, c * 1.02, "#1b1920", .0005); i = k
            else: i += 1
    for a, e in ((-1, 1), (1, 1), (-1, -1)): [box(x + a * 7 * c, y - .022 * i, z + e * 7 * c, w_ * c, d, w_ * c, f, .0005) for i, (w_, f) in enumerate(((7, "#1b1920"), (5, "weiss"), (3, "#1b1920")))]
@w("扫码", 14, 8, 1)
def _():
    box(-.5, .25, .1, 1.9, .08, 1.9, "weiss", .05); qr_echt(-.5, .2, .1, 1.6)
    with T(.75, -.6, -.35, rz=0):
        box(0, 0, 0, .95, .12, 1.75, "schwarz", .11); box(0, -.08, 0, .83, .04, 1.56, "#dff1fb", .05)
        with T(0, -.115, .12, s=.4): qr_echt(0, 0, 0, 1.6)
        box(0, -.14, .12, .76, .03, .045, "leucht:rot", .01)
        [stab((-.52, .02, -.3 - .2 * i), (-.4, -.12, -.3 - .2 * i), .095, "haut") for i in range(3)]; stab((.56, .05, -.75), (.42, -.14, -.28), .12, "haut"); stab((.1, .22, -.75), (.32, .3, -1.35), .26, "haut"); zyl(.36, .32, -1.45, .33, .3, "blau", ry=-14)
def qr(x, y, z, b):
    n = 11; c = b / n; q = random.Random(7)
    def ecke(i, j): return (i < 3 or i > 7) and (j > 7) or i < 3 and j < 3
    [box(x + (i - 5) * c, y, z + (j - 5) * c, c, .02, c, "schwarz", .001) for i in range(n) for j in range(n) if not (ecke(i, j) or ecke(min(10, i + 1), j) and i > 5 and j > 7) and q.random() < .48]; [(box(x + a * 4 * c, y, z + b_ * 4 * c, 3 * c, .02, 3 * c, "schwarz", .001), box(x + a * 4 * c, y - .008, z + b_ * 4 * c, 1.9 * c, .02, 1.9 * c, "weiss", .001), box(x + a * 4 * c, y - .016, z + b_ * 4 * c, c, .02, c, "schwarz", .001)) for a, b_ in ((-1, 1), (1, 1), (-1, -1))]
