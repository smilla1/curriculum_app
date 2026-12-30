from dinge import *
from w_b4bewerbung import BLASS
from w_m5gefuehle import daumen
from w_b2uni import birne, gehirn
from mehr import *
def paar(l, r): kopf(-.85, 0, 0, .62, rz=22, **l); kopf(.85, 0, 0, .62, rz=-22, **r)
GR = dict(haut_="hgrau", haar="dgrau")
def blase_t(x, z, t, f=R, b=1.0, h=.65, seite=-1, tf="weiss", g=.42, y=-.2): sprech(x, y, z, b, h, f, seite); t and text(t, g, tf, x, y - .09, z, d=.02)
def punkte(x, z, y=-.32, f="weiss", d=.24, r=.07): [kugel(x + d * (i - 1), y, z, r, f) for i in range(3)]
@w("说", 14, 10, 1)
def _(): kopf(-.35, 0, 0, .95, mund="o", **MANN); sprech(1.05, -.2, .75, 1.1, .7, R, -1); punkte(1.05, .75)
@w("告诉", 14, 10, 1)
def _(): paar(dict(mund="o", **MANN), dict(**FRAU, **GR)); sprech(-.15, -.2, .95, 1.2, .6, R, -1); [stab((-.6, -.3, 1.05 - .2 * i), (.3 - .3 * i, -.3, 1.05 - .2 * i), .04, "weiss") for i in range(2)]
@w("问", 14, 10, 1)
def _(): paar(dict(mund="o", brauen="hoch", **MANN), dict(**FRAU, **GR)); blase_t(-.35, 1.0, "?", R, .85, .75, -1, g=.6)
@w("解释", 14, 10, 1)
def _(): mensch(-.85, 0, -1, hemd=R, re=(.6, -.2, 1.4), mund="o", **FRAU); tafel(.6, .4, .35, 1.6, 1.15); [zyl(.2 + .8 * i, .28, .6, .16, .05, f, "y") for i, f in enumerate(("gelb", R))]; pfeil((.42, .26, .6), (.78, .26, .6), "weiss", .03, .1); [stab((.1, .28, .2 - .17 * i), (1.1 - .3 * i, .28, .2 - .17 * i), .025, "weiss") for i in range(2)]
@w("讨论", 14, 12, 1)
def _(): [kopf(x, y, -.35, .48, rz=r, mund="o", **t) for x, y, r, t in ((-1.0, 0, 25, MANN), (0, .35, 0, FRAU), (1.0, 0, -25, OPA))]; [(sprech(x, .1, z, .75, .5, f, s), punkte(x, z, 0, "weiss", .18, .055)) for x, z, f, s in ((-.95, .65, R, -1), (.0, .95, "blau", 1), (.95, .65, "gruen", 1))]
@w("介绍", 8, 8, 1)
def _():
    mensch(-1.25, -.1, 0, rz=62, hemd="gelb", li=(-.12, -.5, 1.1), **MANN); mensch(1.25, -.1, 0, rz=-62, hemd="blau", re=(.12, -.5, 1.1), **{**MANN, "stil": "igel"})
    mensch(0, .55, 0, hemd=R, li=(-.7, -.25, 1.2), re=(.7, -.25, 1.2), mund="froh", **FRAU)
@w("翻译", 14, 10, 1)
def _(): 
    from w_b1schule import zeichen_
    blase_t(-.6, .4, "A", "blau", 1.05, .95, -1, g=.65); sprech(.6, -.2, -.35, 1.05, .95, R, 1); zeichen_("中", .62, "weiss", .6, -.32, -.33); rohr([(.1, -.2, .75), (.55, -.2, .75), (.75, -.2, .55)], .05, "gelb", weich=True); pfeil((.73, -.2, .57), (.8, -.2, .3), "gelb", .05, .17)
@w("普通话", 14, 10, 1)
def _():
    from w_b1schule import zeichen_
    kopf(-.5, 0, -.1, .85, mund="o", **MANN); sprech(.85, -.2, .55, 1.15, 1.0, R, -1); zeichen_("中", .72, "gelb", .85, -.32, .57)
@w("语言", 14, 10, 1)
def _():
    from w_b1schule import zeichen_
    blase_t(-.55, .5, "A", R, .95, .75, -1, g=.55); blase_t(.55, .5, "Ñ", "blau", .95, .75, 1, g=.5); blase_t(.55, -.5, "Я", "gelb", .95, .75, 1, g=.52); sprech(-.55, -.2, -.5, .95, .75, "gruen", -1); zeichen_("中", .5, "weiss", -.55, -.32, -.48)
def denker(fn, **k): kopf(-.25, 0, -.35, .85, **{**MANN, **k}); denk(.55, .1, 1.1, .95, nach=(-.55, -.62)); fn()
@w("想", 14, 10, 1)
def _(): denker(lambda: punkte(.55, 1.12, -.2, "dgrau", .26, .08), augen="seite", mund="klein")
@w("觉得", 14, 10, 1)
def _(): denker(lambda: herz(.55, -.18, 1.1, .32), mund="lach")
@w("认为", 14, 10, 1)
def _(): denker(lambda: (stab((.55, -.18, 1.38), (.55, -.18, 1.05), .07, R), kugel(.55, -.18, .85, .08, R)), brauen="hoch", mund="gerade")
@w("知道", 14, 10, 1)
def _(): denker(lambda: haken(.55, -.18, 1.12, .75), mund="lach", augen="froh")
@w("明白", 14, 10, 1)
def _(): kopf(-.15, 0, -.2, 1, mund="froh", brauen="hoch"); birne(-.15, 0, 1.55, .55); hand(1.15, -.5, -.55, s=.62, ry=12, zeig=True, aermel=R)
@w("相信", 14, 10, 1)
def _(): kopf(0, 0, .35, .95, augen="zu", mund="lach"); herz(0, -.55, -.95, .5); [hand(k * .5, -.75, -1.25, ry=-k * 32, s=.55, aermel="blau") for k in (-1, 1)]
@w("记得", 14, 10, 1)
def _():
    denker(lambda: (zyl(.55, -.2, 1.1, .46, .1, R, "y"), zyl(.55, -.25, 1.1, .38, .1, "weiss", "y"), stab((.55, -.34, 1.1), (.55, -.34, 1.38), .035, "schwarz"), stab((.55, -.34, 1.1), (.36, -.34, 1.0), .035, "schwarz")), augen="auf", mund="lach")
@w("怀疑", 14, 10, 1)
def _(): kopf(0, 0, 0, 1, augen="seite", mund="schief", brauen="wut"); text("?", .85, R, 1.15, -.2, .85, d=.06); text("?", .6, R, 1.55, -.2, .35, d=.05)
@w("意见", 14, 10, 1)
def _(): [mensch(-.95 + .95 * i, 0, -1, **({**MANN, "hemd": R} if i == 1 else {**MANN, **BLASS})) for i in range(3)]; sprech(.1, -.1, 1.45, 1.0, .6, R, -1); stab((.1, -.2, 1.6), (.1, -.2, 1.42), .055, "weiss"); kugel(.1, -.2, 1.28, .06, "weiss")
@w("同意", 8, 8, 1)
def _(): from runde3 import daumen_hoch; daumen_hoch(0, 0, 0, 1)
@w("反对", 8, 8, 1)
def _(): from runde3 import daumen_hoch; daumen_hoch(0, 0, 0, 1, True)
@w("建议", 14, 10, 1)
def _(): sprech(0, 0, 0, 1.9, 1.5, R, -1); birne(0, -.35, .15, .6)
@w("支持", 14, 10, 1)
def _(): mensch(.35, 0, 0, hemd="grau", hose="grau", haut_="hgrau", stil="kurz", haar="dgrau", neig=0); mensch(-.65, -.1, 0, hemd=R, re=(.6, -.15, 1.05), mund="lach", **MANN); [hand(.95, -.3, z, ry=-100, s=.4, aermel=R) for z in ()]; mensch(1.35, -.1, 0, hemd=R, li=(-.6, -.15, 1.05), **FRAU)
@w("拒绝", 14, 10, 1)
def _(): hand(0, 0, -.2, s=1.35, aermel=R); verb_k(.85, -.35, -.75, .42)
def verb_k(x, y, z, r): zyl(x, y, z, r, .14, R, "y"); [stab((x - r * .5, y - .1, z - k * r * .5), (x + r * .5, y - .1, z + k * r * .5), r * .13, "weiss") for k in (-1, 1)]
@w("决定", 6, 48, 1)
def _(): mensch(0, -.6, 0, 180, hemd=R, s=.85, **MANN); rohr([(0, .2, .01), (-.35, .7, .01), (-1.1, 1.3, .01)], .06, R, weich=True); pfeil((-.95, 1.18, .02), (-1.35, 1.5, .02), R, .07, .22); rohr([(0, .2, .01), (.35, .7, .01), (1.1, 1.3, .01)], .06, "gruen", weich=True); pfeil((.95, 1.18, .02), (1.35, 1.5, .02), "gruen", .07, .22); haken(1.35, 1.4, .85, .7); text("X", .55, R, -1.35, 1.4, .85, d=.07)
@w("原因", 14, 10, 1)
def _():
    from handmodell import hand3, ZEIG
    [box(-1.0 + .42 * i, 0, .0 + .0, .16, .5, 1.1, R if i == 0 else "grau", .03, ry=r) for i, r in enumerate((24, 16, 8, 0, 0, 0))]; hand3(h=ZEIG, x=-1.98, y=-.05, z=.32, ry=90, s=.95, dick=.03, arm=.35)
def zeig_(x, y, z): hand(x - .35, y, z - .1, ry=80, s=.5, zeig=True, aermel="blau")
@w("谢谢", 14, 10, 1)
def _(): mensch(0, 0, -1, hemd=R, li=(-.06, -.42, 1.12), re=(.06, -.42, 1.12), augen="froh", mund="lach", neig=10, **FRAU); herz(.75, -.2, 1.0, .28); herz(-.7, -.2, .75, .2)
@w("对不起", 14, 10, 1)
def _(): mensch(0, 0, -1, 35, hemd=R, neig=32, li=(-.3, -.2, .7), re=(.3, -.2, .7), augen="zu", mund="traurig", brauen="sorge", **MANN)
@w("没关系", 14, 10, 1)
def _(): from handmodell import hand3; kopf(-.35, 0, .15, .95, augen="froh", mund="lach"); hand3(x=1.42, y=-.45, z=-.3, rz=180, ry=10, s=1.15, dick=.03, arm=.35, aermel=R)
@w("道歉", 8, 8, 1)
def _():
    mensch(-.95, 0, -1, rz=62, hemd=R, li=(-.12, -.58, 1.1), neig=10, mund="traurig", brauen="sorge", **MANN); blume(-.33, -.32, -.32, .5, "rosa", .8); mensch(.85, 0, -1, rz=-62, mund="gerade", **{**FRAU, **BLASS})
@w("打扰", 12, 10, 1)
def _():
    from w_b4bewerbung import megafon
    from runde3 import zu
    mensch(-1.55, .1, -1, rz=70, hemd=R, li=zu(-1.55, .1, 70, (-.7, -.27, .27), 1, -1), mund="froh", **MANN); megafon(-.47, -.25, .52, .62, R, 8)
    pult(1.15, -.1, -1, 1.0); mensch(1.2, .45, -.9, rz=-25, hemd="grau", li=(-.42, -.05, 1.62), re=(.42, -.05, 1.62), brauen="wut", augen="strich", mund="traurig", **FRAU); offenbuch(1.15, -.15, -.18, .32, "blau")
@w("麻烦", 14, 10, 1)
def _(): kopf(0, 0, -.25, .95, mund="welle", brauen="sorge", augen="zu"); q = random.Random(4); rohr([(.55 * q.uniform(-1, 1), .3 * q.uniform(-1, 1), 1.44 + .42 * q.uniform(-1, 1)) for _ in range(26)], .045, R, weich=True)
@w("客气", 14, 10, 1)
def _(): mensch(-.0, 0, -1, 0, hemd="schwarz", hose="schwarz", li=(-.55, -.35, 1.35), re=(.2, -.35, 1.0), neig=8, mund="lach", augen="froh", **MANN); from_hut(-.62, -.42, .5)
def from_hut(x, y, z): 
    with T(x, y, z, ry=-15): zyl(0, 0, 0, .36, .05, "schwarz"); zyl(0, 0, .2, .23, .4, "schwarz"); zyl(0, 0, .08, .235, .09, R)
@w("批评", 14, 10, 1)
def _(): paar(dict(mund="schrei", brauen="wut", **MANN), dict(mund="traurig", brauen="sorge", **{**FRAU, **GR})); blase_t(-.3, 1.0, "!", R, .85, .7, -1, g=.55)
@w("表扬", 14, 10, 1)
def _(): from runde3 import daumen_hoch; paar(dict(mund="lach", **MANN), dict(mund="froh", augen="froh", wangen=True, **FRAU)); daumen_hoch(-.8, -.2, 1.02, .62, arm=.3); stern(.85, -.2, 1.1, .32)
