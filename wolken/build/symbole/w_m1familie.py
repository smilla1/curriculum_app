from leute import *
R = "rot"
def grau(*a, **k):
    with blass(): mensch(*a, **k)
@w("爸爸", 12, 8, 1)
def _(): mensch(0, 0, 0, hemd=R, re=(.5, -.1, .72), **MANN); grau(.9, -.05, 0, li=(-.55, -.1, .98), **JUNGE)
@w("妈妈", 12, 8, 1)
def _(): mensch(0, 0, 0, hemd=R, rock=R, re=(.5, -.1, .72), **FRAU); grau(.9, -.05, 0, li=(-.55, -.1, .98), **MAED)
@w("父亲", 12, 8, 1)
def _(): mensch(0, 0, 0, hemd=R, re=(.62, -.1, .85), **{**MANN, "bart": "dbraun"}); grau(.95, .05, 0, li=(-.4, -.1, .8), rock="grau", **FRAU); grau(.45, -.6, 0, s=.8, **JUNGE)
@w("母亲", 12, 8, 1)
def _(): mensch(.95, 0, 0, hemd=R, rock=R, **FRAU); grau(0, .05, 0, **{**MANN, "bart": "dbraun"}); grau(.45, -.6, 0, s=.8, **MAED)
def geschw(a, b, wer):
    for i, (t, x, s) in enumerate(((a, 0, 1.12), (b, .95, .8))): (mensch if i == wer else grau)(x, 0, 0, s=s, hemd=R, rock=R if t is MAED else None, **t)
@w("哥哥", 12, 8, 1)
def _(): geschw(JUNGE, MAED, 0)
@w("姐姐", 12, 8, 1)
def _(): geschw(MAED, JUNGE, 0)
@w("弟弟", 12, 8, 1)
def _(): geschw(MAED, JUNGE, 1)
@w("妹妹", 12, 8, 1)
def _(): geschw(JUNGE, MAED, 1)
def eltkind(t):
    grau(-.75, .1, 0, **MANN); grau(.75, .1, 0, rock="grau", **FRAU); mensch(0, -.35, 0, hemd=R, rock=R if t is MAED else None, li=(-.6, 0, .95), re=(.6, 0, .95), **t)
@w("儿子", 10, 8, 1)
def _(): eltkind(JUNGE)
@w("女儿", 10, 8, 1)
def _(): eltkind(MAED)
@w("孩子", 10, 8)
def _():
    grau(-.95, .5, 0, **MANN); grau(.95, .5, 0, rock="grau", **FRAU)
    mensch(-.42, -.4, 0, hemd=R, re=(.42, -.15, .68), li=(-.5, -.2, 1.45), mund="froh", **JUNGE); mensch(.42, -.4, 0, hemd=R, rock=R, re=(.5, -.2, 1.45), mund="froh", **MAED)
@w("父母", 10, 8)
def _(): mensch(-.42, .1, 0, hemd=R, **MANN); mensch(.42, .1, 0, hemd=R, rock=R, **FRAU); grau(0, -.6, 0, s=.85, **JUNGE)
@w("兄弟", 10, 8)
def _():
    [mensch(x, y, 0, s=s, hemd=R, mund=m, **{**JUNGE, "stil": st}) for x, y, s, m, st in ((-.82, 0, 1.2, "lach", "igel"), (.05, -.1, 1.0, "froh", "kurz"), (.8, -.2, .8, "lach", "igel"))]
@w("姐妹", 10, 8)
def _():
    [mensch(x, y, 0, s=s, hemd=R, rock=R, mund=m, **{**MAED, "stil": st}) for x, y, s, m, st in ((-.95, 0, 1.2, "lach", "zopf"), (.05, -.1, 1.0, "froh", "bob"), (.95, -.2, .8, "lach", "zopf"))]
@w("双胞胎", 12, 8)
def _(): [mensch(k * .45, 0, 0, hemd=R, li=(-.42, -.15, .68), **JUNGE) for k in (-1, 1)]

O1, O2, V, M, I = (-.6, 2.2), (.6, 2.2), (0, .6), (1.3, .6), (.65, -1.05)
def baumchen(wer, seite="v", typ=None, was="eltern"):
    """Kleiner Stammbaum: Großeltern, Elterngeneration, ich."""
    z = lambda n, t: t + ((R,) if n == wer else (None,))
    k, li = {}, []
    if was == "gross":
        e = (MANN if seite == "v" else FRAU); k = dict(opa=(-.6, 2.3, OPA, None), oma=(.6, 2.3, OMA, None), e=(0, .7, e, None), ich=(0, -.85, JUNGE, None)); li = [("=", "opa", "oma"), (("opa", "oma"), "e"), ("e", "ich")]
    if was == "tante":
        e = (MANN if seite == "v" else FRAU); k = dict(opa=(-.6, 2.3, OPA, None), oma=(.6, 2.3, OMA, None), e=(-.7, .7, e, None), x=(.7, .7, typ, None), ich=(-.7, -.85, JUNGE, None)); li = [("=", "opa", "oma"), (("opa", "oma"), "e"), (("opa", "oma"), "x"), ("e", "ich")]
    if was == "enkel": k = dict(ich=(-.75, 2.35, OPA, None), oma=(.75, 2.35, OMA, None), e=(0, .7, MANN, None), x=(0, -.85, typ, None)); li = [("=", "ich", "oma"), (("ich", "oma"), "e"), ("e", "x")]
    if was == "vetter": k = dict(opa=(-.6, 2.3, OPA, None), oma=(.6, 2.3, OMA, None), e=(-.7, .7, FRAU, None), t=(.7, .7, FRAU, None), ich=(-.7, -.85, JUNGE, None), x=(.7, -.85, typ, None)); li = [("=", "opa", "oma"), (("opa", "oma"), "e"), (("opa", "oma"), "t"), ("e", "ich"), ("t", "x")]
    if was == "neffe": k = dict(v=(0, 2.3, MANN, None), ich=(-.7, .7, MANN, None), b=(.7, .7, MANN, None), x=(.7, -.85, typ, None)); li = [("v", "ich"), ("v", "b"), ("b", "x")]
    k[wer] = k[wer][:3] + (R,); stammbaum(k, li, .5)
@w("爷爷", 8, 6, 1)
def _(): baumchen("opa", "v", was="gross")
@w("奶奶", 8, 6, 1)
def _(): baumchen("oma", "v", was="gross")
@w("外公", 8, 6, 1)
def _(): baumchen("opa", "m", was="gross")
@w("外婆", 8, 6, 1)
def _(): baumchen("oma", "m", was="gross")
@w("叔叔", 8, 6, 1)
def _(): baumchen("x", "v", MANN, "tante")
@w("姑姑", 8, 6, 1)
def _(): baumchen("x", "v", FRAU, "tante")
@w("舅舅", 8, 6, 1)
def _(): baumchen("x", "m", MANN, "tante")
@w("阿姨", 8, 6, 1)
def _(): baumchen("x", "m", FRAU, "tante")
@w("孙子", 8, 6, 1)
def _(): baumchen("x", typ=JUNGE, was="enkel")
@w("孙女", 8, 6, 1)
def _(): baumchen("x", typ=MAED, was="enkel")
@w("表弟", 8, 6, 1)
def _(): baumchen("x", typ=JUNGE, was="vetter")
@w("侄子", 8, 6, 1)
def _(): baumchen("x", typ=JUNGE, was="neffe")
@w("亲戚", 10, 10, 1)
def _():
    mensch(-1.3, .4, 0, hemd="lila", **OPA); mensch(-.45, .4, 0, hemd="orange", rock="orange", **OMA); mensch(.45, .4, 0, hemd="gruen", **{**MANN, "bart": "dbraun"}); mensch(1.3, .4, 0, hemd="blau", rock="blau", **FRAU); mensch(-.85, -.4, 0, hemd=R, **JUNGE); mensch(0, -.4, 0, hemd="gelb", rock="gelb", **MAED); mensch(.85, -.4, 0, hemd="tuerkis", **JUNGE)
@w("家谱", 8, 6)
def _(): stammbaum(dict(a=(-.6, 2.3, OPA, "blau"), b=(.6, 2.3, OMA, R), c=(-1.3, .7, MANN, "blau"), d=(0, .7, MANN, "blau"), e=(1.3, .7, FRAU, R), f=(-.65, -.85, JUNGE, "blau"), g=(.65, -.85, MAED, R)), [("=", "a", "b"), (("a", "b"), "c"), (("a", "b"), "d"), (("a", "b"), "e"), ("d", "f"), ("d", "g")], .5)

def ringe(x=0, y=0, z=0, s=1, stein=False):
    with T(x, y, z, s=s): ring(-.28, 0, 0, .5, .09, "gold", "y"); ring(.28, .02, -.02, .5, .09, "gelb", "y", ry=0, rx=8)
def schleier(x, z, s=.37):
    with T(x, 0, z, s=s): tuch(lambda u, v: ((1.2 + .5 * v) * math.sin((u - .5) * 3.6), (1.2 + .3 * v) * math.cos((u - .5) * 3.6), 1.0 - 3.0 * v), "weiss", dicke=.08); ring(0, .1, .85, .7, .09, "rosa", rx=-20)
@w("丈夫", 10, 8, 1)
def _(): mensch(-.42, 0, 0, hemd=R, re=(.45, -.1, .75), **MANN); grau(.5, 0, 0, rock="grau", li=(-.45, -.1, .75), **FRAU); ringe(.04, -.55, 2.25, .42)
@w("妻子", 10, 8, 1)
def _(): grau(-.42, 0, 0, re=(.45, -.1, .75), **MANN); mensch(.5, 0, 0, hemd=R, rock=R, li=(-.45, -.1, .75), **FRAU); ringe(.04, -.55, 2.25, .42)
@w("男朋友", 10, 8, 1)
def _(): mensch(-.42, 0, 0, hemd=R, re=(.45, -.1, .75), **{**MANN, "stil": "igel"}); grau(.5, 0, 0, rock="grau", li=(-.45, -.1, .75), **{**FRAU, "stil": "schwanz"}); herz(.04, -.4, 2.25, .3)
@w("女朋友", 10, 8, 1)
def _(): grau(-.42, 0, 0, re=(.45, -.1, .75), **{**MANN, "stil": "igel"}); mensch(.5, 0, 0, hemd=R, rock=R, li=(-.45, -.1, .75), **{**FRAU, "stil": "schwanz"}); herz(.04, -.4, 2.25, .3)
def paar():
    mensch(-.45, 0, 0, hemd="schwarz", hose="schwarz", re=(.45, -.1, .8), **MANN); platte([(-.1, .1), (.1, .1), (.05, -.35), (-.05, -.35)], .05, "weiss", -.45, -.3, 1.1); mensch(.5, 0, 0, hemd="weiss", rock="weiss", li=(-.45, -.1, .8), **FRAU); schleier(.5, 1.63)
@w("结婚", 12, 8)
def _(): paar(); ringe(.03, -.5, 2.35, .5)
@w("离婚", 12, 8)
def _():
    ring(-.85, 0, 0, .55, .1, "gold", "y"); ring(.85, 0, 0, .55, .1, "gold", "y"); platte([(.25, 1.05), (-.3, .0), (.0, .0), (-.2, -1.05), (.34, .24), (.02, .24)], .2, "leucht:rot", 0, -.1, 0)
@w("爱情", 12, 6)
def _(): herz(0, 0, 0, 1.3); herz(1.15, .2, .85, .5, "rosa")
@w("约会", 14, 14)
def _():
    tisch(0, 0, 0, 1.2, .9, .95, "weiss"); mensch(-1.0, 0, 0, rz=70, hemd="blau", li=(-.3, -.45, 1.0), re=(.3, -.45, 1.0), sitzt=True, **MANN); mensch(1.0, 0, 0, rz=-70, hemd=R, rock=None, li=(-.3, -.45, 1.0), re=(.3, -.45, 1.0), sitzt=True, **FRAU); rot([(0, 0), (.1, 0), (.07, .25), (0, .25)], "blau", 0, 0, .95); stab((0, 0, 1.2), (0, 0, 1.45), .02, "gruen"); kugel(0, 0, 1.52, .11, "rot"); herz(0, 0, 2.15, .28)
@w("夫妻", 12, 8)
def _(): mensch(-.42, 0, 0, hemd="blau", re=(.45, -.1, .75), **MANN); mensch(.5, 0, 0, hemd=R, rock=R, li=(-.45, -.1, .75), **FRAU); ringe(.04, -.55, 2.25, .42)
@w("恋爱", 10, 8, 1)
def _():
    kopf(-1.05, 0, 0, 1, rz=20, augen="froh", wangen=True); kopf(1.15, 0, 0, 1, rz=-20, augen="froh", wangen=True, stil="lang"); [herz(x, -.6, z, s) for x, z, s in ((.05, 1.45, .55), (-.85, 1.65, .34), (.95, 1.65, .34))]
@w("单身", 12, 10, 1)
def _():
    mensch(0, 0, 0, hemd=R, **MANN)
    with blass(): herz(1.35, .3, 2.3, .3); [mensch(x, .5, 0, s=.95, rock=None if t is MANN else "grau", **t) for x, t in ((1.0, MANN), (1.7, FRAU))]
