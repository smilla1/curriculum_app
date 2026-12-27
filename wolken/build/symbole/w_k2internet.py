from dinge import *
from w_k1computer import haken_, an, tastatur, datei
from w_s3bank import qr
def netzkugel(x=0, y=0, z=0, r=1, f="blau", l="weiss"):
    kugel(x, y, z, r * .97, f); [ring(x, y, z + r * h, r * math.sqrt(1 - h * h), .022 * r, l) for h in (-.55, 0, .55)]; [ring(x, y, z, r, .022 * r, l, "x", rz=a) for a in (20, 65, 110, 155)]
@w("互联网", 14, 14)
def _(): netzkugel(); [(stab((.9 * a, -.35, .9 * b), (1.35 * a, -.35, 1.35 * b), .03, "grau"), kugel(1.4 * a, -.35, 1.4 * b, .14, R)) for a, b in ((.9, .5), (-.9, .5), (.75, -.75), (-.75, -.75), (0, 1.05))]
@w("上网", 14, 14, 1)
def _(): box(0, -.4, .75, 1.9, .8, .1, "holz", .03); [stab((x, y, 0), (x, y, .72), .05, "holz") for x in (-.8, .8) for y in (-.7, -.1)]; mensch(0, .3, 0, hemd=R, li=(-.35, -.4, .95), re=(.35, -.4, .95), **FRAU); laptop(0, -.35, .8, .5, 180); netzkugel(.95, .1, 1.75, .38)
@w("网站", 16, 10)
def _(): seite_(0, 0, 0, 2.2, 1.6); box(.25, -.05, .71, 1.4, .05, .1, "weiss", .04); text("www", .3, R, -.65, -.05, .38, d=.01) ; box(-.5, -.04, -.2, .95, .04, .6, "hblau", .02); [stab((.2, -.04, .12 - .16 * i), (.95 - .2 * (i % 2), -.04, .12 - .16 * i), .025, "grau") for i in range(5)]
@w("密码", 14, 10, 1)
def _(): box(0, 0, -.45, 2.2, .14, .55, "weiss", .1); [text("*", .5, "schwarz", -.8 + .32 * i, -.09, -.56, d=.02) for i in range(6)]; schloss(0, 0, .35, .75)
def wolken_(x, y, z, s, f="hblau"):
    from w_m5gefuehle import wolke
    wolke(x, y, z, s, f)
@w("下载", 14, 10, 1)
def _(): pfeil((0, 0, 1.0), (0, 0, -.35), R, .14, .4); rohr([(-.8, 0, -.15), (-.8, 0, -.65), (.8, 0, -.65), (.8, 0, -.15)], .11, "grau")
@w("上传", 14, 10, 1)
def _(): pfeil((0, 0, -.4), (0, 0, 1.0), R, .14, .4); rohr([(-.8, 0, -.15), (-.8, 0, -.65), (.8, 0, -.65), (.8, 0, -.15)], .11, "grau")
@w("搜索", 14, 10, 1)
def _(): box(0, .05, 0, 2.6, .16, .62, "weiss", .2); [rohr([(-.95 + .3 * i, -.05, -.05), (-.85 + .3 * i, -.05, .05), (-.75 + .3 * i, -.05, -.05)], .03, "grau", weich=True) for i in range(4)]; lupe(.85, -.3, .1, .62, R)
@w("无线网", 14, 10)
def _(): funk(0, 0, -.5, 1.3, R)
@w("视频", 16, 10)
def _(): box(0, 0, 0, 2.2, .16, 1.4, "schwarz", .12); box(0, -.05, .06, 2.0, .1, 1.1, "hblau", .04); zyl(0, -.12, .08, .38, .1, R, "y"); platte([(-.13, -.19), (.21, 0), (-.13, .19)], .08, "weiss", 0, -.19, .08, r=.02); stab((-.85, -.12, -.58), (.85, -.12, -.58), .03, "grau"); stab((-.85, -.13, -.58), (-.2, -.13, -.58), .035, R); kugel(-.2, -.14, -.58, .06, R)
def glied(x, z, ry, f):
    with T(x, 0, z, ry=ry): rohr([(-.42 + .22 * math.cos(math.radians(a)), 0, .22 * math.sin(math.radians(a))) for a in range(90, 271, 20)] + [(.42 + .22 * math.cos(math.radians(a)), 0, .22 * math.sin(math.radians(a))) for a in range(-90, 91, 20)], .09, f, zu=True)
@w("链接", 10, 12, 1)
def _():
    def g_(x, z, rx, f):
        with T(x, 0, z, ry=-35), T(rx=rx): rohr([(-.38 + .33 * math.cos(math.radians(a)), 0, .33 * math.sin(math.radians(a))) for a in range(90, 271, 12)] + [(.38 + .33 * math.cos(math.radians(a)), 0, .33 * math.sin(math.radians(a))) for a in range(-90, 91, 12)], .12, f, zu=True)
    g_(-.92, -.645, 20, "blau"); g_(0, 0, -70, R); g_(.92, .645, 20, "blau")
def formular(titel, zeilen, knopf, f): 
    box(0, .05, 0, 1.8, .12, 2.1, "weiss", .08); zyl(0, -.03, .68, .26, .06, f, "y"); kugel(0, -.07, .74, .1, "weiss", (1, .5, 1)); platte([(.17 * math.cos(math.radians(a)), .13 * math.sin(math.radians(a))) for a in range(0, 181, 20)], .05, "weiss", 0, -.07, .5, r=.005); [box(0, -.03, .22 - .34 * i, 1.4, .05, .24, "hgrau", .04) for i in range(zeilen)]; box(0, -.04, .22 - .34 * zeilen - .04, 1.4, .08, .28, f, .06); text(knopf, .19, "weiss", 0, -.1, .18 - .34 * zeilen, d=.01)
@w("用户名", 14, 10, 1)
def _(): box(0, 0, -.55, 2.2, .14, .5, "weiss", .1); text("Anna88", .34, "schwarz", -.25, -.09, -.55, d=.01); zyl(0, 0, .5, .62, .14, R, "y"); kugel(0, -.08, .65, .24, "weiss", (1, .5, 1)); platte([(.38 * math.cos(math.radians(a)), .3 * math.sin(math.radians(a))) for a in range(0, 181, 15)], .1, "weiss", 0, -.08, .08, r=.02)
@w("登录", 14, 10, 1)
def _(): formular("", 2, "LOGIN", "blau"); schluessel(.95, -.35, -.35, .6)
@w("注册", 14, 10, 1)
def _(): formular("", 2, "NEU", "gruen"); plus(.85, -.25, .75, .5, "gruen")
@w("社交媒体", 12, 8, 1)
def _():
    app(-1.1, 0, 0, 1.0, "#1877f2"); platte([(-.02, -.5), (.16, -.5), (.16, -.04), (.33, -.04), (.36, .13), (.16, .13), (.16, .22), (.2, .28), (.36, .28), (.36, .44), (.12, .44), (-.02, .3), (-.02, .13), (-.16, .13), (-.16, -.04), (-.02, -.04)], .06, "weiss", -1.13, -.11, 0, r=.01)
    app(0, 0, 0, 1.0, "#d6307f"); rohr([(.0 + a, -.1, b) for a, b in ((-.18, .3), (.18, .3), (.3, .18), (.3, -.18), (.18, -.3), (-.18, -.3), (-.3, -.18), (-.3, .18))], .045, "weiss", zu=True, weich=True); ring(0, -.1, 0, .145, .042, "weiss", "y"); kugel(.17, -.11, .17, .042, "weiss")
    app(1.1, 0, 0, 1.0, "weiss"); box(1.1, -.1, 0, .76, .08, .54, "#f0141e", .13); platte([(-.1, -.13), (.15, 0), (-.1, .13)], .05, "weiss", 1.1, -.16, 0, r=.01)
@w("网友", 14, 10, 1)
def _(): [handy(k * .85, 0, 0, .85, fn=lambda i=k: kopf(0, -.2, -.05, .36, ohren=False, stil="kurz" if i < 0 else "lang", mund="froh")) for k in (-1, 1)]; herz(0, -.25, .55, .22)
@w("手机", 18, 10)
def _(): handy(0, 0, 0, 1, rahmen=R, fn=lambda: [box(-.3 + .3 * i, -.1, .55 - .33 * j, .22, .04, .22, ("gelb", "blau", "gruen", "orange", "lila")[(i + j * 2) % 5], .05) for i in range(3) for j in range(4)])
@w("耳机", 18, 10)
def _(): rohr([(1.0 * math.cos(math.radians(a)), 0, 1.0 * math.sin(math.radians(a))) for a in range(0, 181, 12)], .11, R, weich=True); [(zyl(k * .98, 0, -.2, .42, .3, R, "x"), zyl(k * .78, 0, -.2, .4, .22, "schwarz", "x")) for k in (-1, 1)]
@w("充电器", 18, 12)
def _(): box(-.4, 0, .15, .85, .6, .85, R, .12); [stab((-.4 + k * .2, 0, .55), (-.4 + k * .2, 0, .95), .06, "metall") for k in (-1, 1)]; rohr([(-.4, 0, -.25), (-.4, 0, -.7), (.1, 0, -.9), (.5, 0, -.5), (.75, 0, .1)], .05, "weiss", weich=True); box(.78, 0, .25, .2, .14, .32, "weiss", .04); box(.8, 0, .5, .15, .08, .2, "metall", .02)
@w("平板电脑", 16, 10)
def _():
    box(0, 0, 0, 2.3, .12, 1.65, R, .1); box(0, -.05, 0, 2.05, .06, 1.42, "#a9dcfa", .04); [box(-.72 + .36 * i, -.09, .42 - .36 * j, .24, .04, .24, ("gelb", "blau", "gruen", "orange", "lila")[(i + j * 2) % 5], .05) for i in range(5) for j in range(3)]; zyl(1.09, -.07, 0, .04, .03, "weiss", "y")
@w("智能手表", 18, 12)
def _(): box(0, .1, .95, .72, .1, .8, R, .05, rx=-12); box(0, .1, -.95, .72, .1, .8, R, .05, rx=12); box(0, 0, 0, 1.15, .26, 1.3, "dgrau", .2); box(0, -.1, 0, .98, .1, 1.12, "schwarz", .12); text("10:08", .28, "leucht:gelb", 0, -.16, .2, d=.01); herz(-.22, -.16, -.22, .12); rohr([(-.05, -.16, -.22), (.05, -.16, -.22), (.12, -.16, -.08), (.2, -.16, -.36), (.27, -.16, -.22), (.38, -.16, -.22)], .02, "leucht:gruen"); zyl(.62, 0, .2, .1, .1, "metall", "x")
@w("充电宝", 18, 14)
def _(): box(-.3, 0, 0, 1.0, .36, 1.8, R, .12); [kugel(-.6 + .15 * i, -.19, .7, .04, "leucht:gruen") for i in range(4)]; blitz(-.3, -.2, -.1, .42); rohr([(-.3, 0, .9), (-.3, 0, 1.2), (.4, 0, 1.25), (.75, 0, .8)], .045, "weiss", weich=True); handy(.8, 0, -.05, .7, bild="#c9f5d2", fn=lambda: blitz(0, -.14, 0, .4, "gruen"))
@w("手机壳", 24, 14)
def _():
    handy(0, 0, .75, .92, bild="#dfeaf5", rahmen="dgrau")
    box(0, .12, -.3, 1.24, .08, 2.0, R, .04); [box(k * .6, -.02, -.3, .1, .34, 2.0, R, .045) for k in (-1, 1)]; box(0, -.02, -1.28, 1.28, .34, .1, R, .045); [box(k * .53, -.17, -.3, .1, .05, 1.95, "#c4232d", .02) for k in (-1, 1)]; box(0, -.17, -1.2, 1.15, .05, .1, "#c4232d", .02)
    pfeil((1.05, -.1, 1.55), (1.05, -.1, .5), "gelb", .08, .24)
@w("电池", 18, 12)
def _(): zyl(-.45, 0, 0, .38, 1.5, "schwarz"); zyl(-.45, 0, .5, .385, .5, "gold"); zyl(-.45, 0, .82, .14, .16, "metall"); text("+", .42, "schwarz", -.45, -.38, .5, d=.02); box(.65, 0, 0, 1.0, .2, 1.55, R, .06); box(.65, 0, .82, .4, .16, .1, "metall", .02); blitz(.65, -.12, -.05, .45)
@w("触摸屏", 16, 12, 1)
def _(): handy(-.2, .1, .1, 1, fn=lambda: [ring(.15, -.1, -.1, r, .025, "blau", "y") for r in (.14, .27)]); hand(.35, -.5, -.75, ry=-20, s=.75, zeig=True, aermel=R)
@w("应用", 14, 10, 1)
def _():
    handy(0, .1, 0, 1.1, bild="#e4eef6", rahmen="dgrau")
    F_ = ("blau", "gruen", "gelb", "lila", None, "orange", "tuerkis", "blau", "rosa")
    [F_[i + 3 * j] and app(-.33 + .33 * i, .0, .62 - .4 * j, .25, F_[i + 3 * j]) for i in range(3) for j in range(3)]
    app(0, -.35, .2, .78, R, lambda: herz(0, -.12, 0, .3, "weiss"))
@w("二维码", 14, 8)
def _(): box(0, 0, 0, 1.9, .08, 1.9, "weiss", .05); qr(0, -.05, 0, 1.6)
def hoerer(x, y, z, s=1, f=R, ry=0):
    """Telefonhörer, Bogen nach links offen."""
    with T(x, y, z, ry=ry, s=s): rohr([(-.75, 0, 0), (-.5, 0, .22), (.5, 0, .22), (.75, 0, 0)], .15, f, weich=True); [zyl(k * .72, 0, -.1, .25, .26, f) for k in (-1, 1)]; [zyl(k * .72, 0, -.24, .2, .05, "dgrau") for k in (-1, 1)]
@w("打电话", 14, 10, 1)
def _(): kopf(-.2, 0, 0, 1, mund="froh", stil="lang"); hoerer(.92, -.45, -.12, .62, R, 82)
@w("号码", 14, 10, 1)
def _(): [box(-.55 + .55 * i, 0, .75 - .5 * j, .46, .16, .42, "hgrau" if j < 4 else "gruen", .1) for i in range(3) for j in range(4)]; [text(t, .3, "schwarz", -.55 + .55 * (i % 3), -.1, .75 - .5 * (i // 3), d=.02) for i, t in enumerate("123456789*0#")]; box(0, 0, 1.3, 1.6, .14, .42, "schwarz", .06); text("0176 88", .27, "leucht:gruen", 0, -.09, 1.3, d=.01)
@w("短信", 16, 10)
def _(): handy(-.25, .1, 0, 1, bild="hgrau"); sprech(.0, -.3, .4, 1.15, .5, "blau", -1); sprech(.4, -.3, -.4, 1.15, .5, "gruen", 1); [stab((-.35, -.4, .48 - .16 * i), (.3 - .15 * i, -.4, .48 - .16 * i), .03, "weiss") for i in range(2)]; [stab((.05, -.4, -.32 - .16 * i), (.7 - .15 * i, -.4, -.32 - .16 * i), .03, "weiss") for i in range(2)]
@w("电话", 14, 12)
def _(): 
    from w_s2hotel import telefon
    telefon(0, 0, 0)
def apparat(hz, hr, pf, f):
    from w_s2hotel import telefon
    platte([(-.75, -.45), (.75, -.45), (.5, .2), (-.5, .2)], .9, "grau", 0, 0, -.35, r=.1); zyl(0, -.5, -.47, .3, .1, "weiss", "y", rx=-18); [box(k * .3, 0, -.08, .12, .3, .2, "dgrau", .03) for k in (-1, 1)]; hoerer(0, 0, hz, .95, R, hr); pfeil(*pf, f, .07, .21)
@w("接电话", 14, 12, 1)
def _(): apparat(.75, -14, ((1.05, -.1, .2), (1.05, -.1, 1.15)), "gruen")
@w("挂电话", 14, 12, 1)
def _(): apparat(.75, -14, ((1.05, -.1, 1.15), (1.05, -.1, .2)), R)
@w("占线", 14, 10, 1)
def _(): hoerer(0, 0, -.35, 1.15, R, 0); verb_(0, -.1, .65, .42)
def verb_(x, y, z, r): zyl(x, y, z, r, .12, R, "y"); box(x, y - .06, z, r * 1.25, .06, r * .32, "weiss", .02)
@w("留言", 14, 10, 1)
def _(): 
    [zyl(k * .5, 0, .55, .42, .18, "schwarz", "y") for k in (-1, 1)]; [zyl(k * .5, -.08, .55, .16, .1, "weiss", "y") for k in (-1, 1)]; box(0, .02, .16, 1.1, .16, .12, "schwarz", .02) ; sprech(0, -.05, -.55, 1.7, .75, R, 1); [stab((-.55 + .1 * i, -.14, -.55 - h), (-.55 + .1 * i, -.14, -.55 + h), .025, "weiss") for i, h in enumerate((.05, .12, .2, .1, .16, .22, .08, .18, .12, .2, .1, .05))]
@w("铃声", 14, 10, 1)
def _():
    from w_m5gefuehle import note
    handy(-.45, .1, 0, .9, bild="#1d2740", fn=lambda: glocke(0, -.2, 0, .48)); note(.35, -.1, .55, .8, R); note(1.0, -.1, .05, .8, R); note(.4, -.1, -.85, .8, R)
@w("信号", 14, 10, 1)
def _(): [box(-.75 + .5 * i, 0, -.6 + .25 * (i + 1) * .9, .36, .3, .45 * (i + 1), R if i < 3 else "hgrau", .04) for i in range(4)]
