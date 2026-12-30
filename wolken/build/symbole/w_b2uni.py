from dinge import *
from w_m5gefuehle import daumen
from mehr import *
@w("大学", 16, 12)
def _(): tempelbau(); doktorhut(0, -.1, 2.35, .75)
@w("教授", 14, 10)
def _(): tafel(.35, .7, 1.45, 2.0, 1.2); text("E=mc²", .4, "weiss", .55, .6, 1.5, d=.01); mensch(-.75, 0, 0, hemd="braun", hose="dbraun", re=(.55, -.1, 1.35), **{**OPA, "brille": "dgrau"})
@w("专业", 14, 14, 1)
def _(): [buch(0, 0, -.45 + .27 * i, rx=90, rz=r, s=.95, f=f) for i, (f, r) in enumerate((("grau", 8), ("grau", -6), (R, 5)))]; doktorhut(0, -.0, .5, .62)
@w("毕业", 14, 10, 1)
def _(): mensch(0, 0, 0, hemd="schwarz", hose="schwarz", rock="schwarz", li=(-.55, -.15, 1.65), mund="froh", augen="froh", **FRAU); doktorhut(0, 0, 1.93, .5); rolle(-.55, -.2, 1.8, .5)
def rolle(x, y, z, s=1): 
    with T(x, y, z, ry=70, s=s): zyl(0, 0, 0, .16, 1.2, "creme"); zyl(0, 0, 0, .175, .14, R)
@w("大学生", 14, 10)
def _(): mensch(0, 0, 0, hemd=R, li=(-.35, -.42, 1.05), **FRAU); [buch(-.25, -.45 - .1 * i, 1.12, s=.38, f=f, d=.2) for i, f in enumerate(("blau", "gelb"))]; box(0, .33, 1.0, .5, .25, .6, "dgrau", .1); [rohr([(k * .2, .2, 1.25), (k * .22, -.1, 1.28), (k * .22, -.28, .95)], .035, "dgrau", weich=True) for k in (-1, 1)]; doktorhut(0, 0, 1.93, .45)
@w("研究生", 14, 10, 1)
def _(): mensch(-.35, 0, 0, hemd=R, re=(.4, -.45, 1.2), brille="dgrau", **MANN); lupe(.3, -.55, 1.55, .42, "blau", 0); doktorhut(-.35, 0, 1.93, .45); [buch(.85, 0, .12 + .2 * i, rx=90, rz=r, s=.6, f=f) for i, (f, r) in enumerate((("blau", 8), ("gelb", -6), ("gruen", 5), ("lila", -4)))]
@w("学位", 14, 10, 1)
def _(): urkunde(0, 0, 0, 1); doktorhut(-.75, -.35, .75, .42)
def urkunde(x, y, z, s, siegel=R):
    with T(x, y, z, s=s): box(0, 0, 0, 2.0, .06, 1.45, "gold", .03); box(0, -.03, 0, 1.82, .05, 1.27, "creme", .02); [stab((-.55 + a, -.07, .32 - .22 * i), (.55 - a, -.07, .32 - .22 * i), .028, "dgrau") for i, a in enumerate((.1, 0, .15))]; zyl(.55, -.08, -.38, .2, .06, siegel, "y"); [platte([(-.05, 0), (.07, 0), (.03 + k * .1, -.32), (-.07 + k * .1, -.28)], .03, siegel, .55, -.06, -.5, r=.005) for k in (-1, 1)]
@w("论文", 14, 12, 1)
def _(): [blatt(-.12 + .1 * i, .16 - .1 * i, .06 - .05 * i, 1.35, 1.85, 6) for i in range(3)]; box(.08, -.1, .6, .95, .04, .16, R, .02); kuli((1.05, -.6, .55), (.35, -.3, -.55), .07)
@w("讲座", 14, 14)
def _(): 
    box(.35, 1.0, 1.6, 1.8, .06, 1.1, "weiss", .02); [box(-.1 + .35 * i, .95, 1.25 + h / 2, .22, .04, h, f, .01) for i, (h, f) in enumerate(((.35, "blau"), (.55, "gelb"), (.75, R)))]; box(-.95, .35, .5, .7, .5, 1.0, "holz", .04); mensch(-.95, .75, .1, hemd=R, re=(.5, .1, 1.4), **MANN); [mensch(-.75 + .75 * i, -.75, -.25, 180, hemd="grau", s=.8, **t) for i, t in enumerate((MANN, FRAU, MANN))]
@w("学期", 14, 10, 1)
def _(): box(0, 0, 0, 1.9, .14, 1.7, "weiss", .06); box(0, -.03, .68, 1.9, .12, .42, R, .04); [stab((k * .55, -.05, .8), (k * .55, -.05, 1.05), .05, "stahl") for k in (-1, 1)]; [box(-.6 + .3 * (i % 5), -.08, .25 - .28 * (i // 5), .22, .04, .2, "blau" if 1 <= i <= 12 else "hgrau", .02) for i in range(20)]; doktorhut(.85, -.4, -.6, .45)
@w("奖学金", 14, 12, 1)
def _(): sack_geld(-.25, .1, -.8, .95); doktorhut(-.25, .1, .55, .55); [coin(.75 + .25 * (i % 2), -.5 - .1 * i, -.6 + .0 * i, .22) for i in range(2)]
@w("宿舍", 20, 14)
def _(): etagenbett(); box(.95, .2, .5, .6, .7, .06, "holz", .02); [stab((x, y, 0), (x, y, .5), .035, "holz") for x in (.7, 1.2) for y in (-.1, .5)]; lampe(.95, .35, .53, .45, .45); buch(.95, 0, .57, rx=90, s=.25, f=R)
def etagenbett():
    [stab((x, y, 0), (x, y, 1.75), .05, "blau") for x in (-1.3, .35) for y in (-.4, .5)]
    for z, f in ((.35, R), (1.2, R)): box(-.47, .05, z, 1.65, .9, .08, "blau", .02); box(-.47, .05, z + .11, 1.55, .82, .15, "weiss", .05); box(-.2, .05, z + .17, 1.05, .86, .13, f, .05); box(-1.07, .05, z + .22, .32, .6, .12, "weiss", .05)
    [stab((-.0, -.47, .4 + .22 * i), (.3, -.47, .4 + .22 * i), .025, "stahl") for i in range(5)]; [stab((x, -.47, .1), (x, -.47, 1.5), .03, "stahl") for x in (0, .3)]
@w("留学", 14, 12, 1)
def _():
    from w_b1schule import globus
    globus(-.3, .4, 0, 1, False); flugzeug(.4, -.75, .65, .42, 0, -20, 20); doktorhut(-.35, .3, .95, .55)
@w("书", 20, 12)
def _(): buch(0, 0, 0, s=1.2, f=R)
@w("词典", 20, 12)
def _(): buch(0, 0, 0, s=1.25, f=R, d=.6); box(0, -.48, .32, 1.0, .06, .42, "gelb", .02); text("A-Z", .34, R, 0, -.53, .32, d=.01)
@w("铅笔", 14, 10)
def _(): stift((-.85, 0, .85), (.85, 0, -.85), .17, R)
@w("本子", 16, 14)
def _(): box(0, 0, 0, 1.45, .16, 1.9, R, .05); box(.03, -.0, 0, 1.4, .12, 1.8, "weiss", .02); box(.1, -.1, .35, .9, .04, .45, "weiss", .03); [stab((-.2, -.13, .43 - .15 * i), (.4, -.13, .43 - .15 * i), .02, "grau") for i in range(2)]; [ring(-.72, 0, -.75 + .25 * i, .1, .025, "dgrau", "z") for i in range(7)]
@w("作业", 14, 26, 1)
def _(): 
    with T(-.1, 0, -.3): offenbuch(0, 0, 0, 1, "blau", 40); 
    stift((1.1, -.5, .95), (.35, -.7, -.15), .08, R); haken(-.95, -.6, .65, .75)
@w("圆珠笔", 14, 10)
def _(): kuli((-.8, 0, .8), (.85, 0, -.85), .15, "blau")
@w("橡皮", 18, 20)
def _(): 
    with T(ry=-14): box(0, 0, 0, 1.7, .75, .5, "weiss", .1); box(.3, 0, 0, 1.15, .79, .54, "blau", .03); box(-.83, 0, 0, .1, .6, .4, "rosa", .05) 
    [kugel(-.95 + .13 * i, -.55 - .05 * (i % 2), -.42, .04, "weiss") for i in range(4)]
@w("书包", 18, 10)
def _(): ranzen()
@w("笔记", 14, 14, 1)
def _(): box(-.1, 0, 0, 1.45, .1, 1.8, "gelb", .03); box(-.1, -.03, .8, 1.45, .1, .22, "orange", .02); [rohr([(-.65 + .1 * j, -.07, .45 - .3 * i + .035 * (-1) ** j) for j in range(10 if i < 3 else 5)], .025, "blau", weich=True) for i in range(4)]; hand(.95, -.45, -.55, ry=-50, s=.62, aermel=R); stift((.95, -.75, .4), (.2, -.2, -.45), .06, R)
@w("课本", 18, 12)
def _(): buch(0, .1, 0, s=1.25, f="blau", d=.4); box(0, -.26, .25, 1.0, .06, .6, "weiss", .02); text("1", .5, "blau", 0, -.31, .25, d=.02); [stab((-.4, -.24, -.45 - .18 * i), (.4 - .3 * i, -.24, -.45 - .18 * i), .03, "weiss") for i in range(2)]
@w("生词", 14, 10, 1)
def _():
    from w_b1schule import zeichen_
    [box(-.3 + .12 * i, .3 - .14 * i, .15 - .06 * i, 1.35, .05, 1.55, f, .05) for i, f in enumerate(("hgrau", "weiss"))]; box(-.02, -.12, .0, 1.35, .05, 1.55, "weiss", .05); zeichen_("中", .95, R, -.02, -.16, .05); stern(.7, -.3, .8, .32)
@w("学习", 14, 14, 1)
def _(): box(0, -.4, .75, 2.0, .9, .1, "holz", .03); [stab((x, y, 0), (x, y, .72), .05, "holz") for x in (-.85, .85) for y in (-.75, -.05)]; mensch(0, .3, 0, hemd=R, li=(-.4, -.55, .92), re=(.4, -.55, .92), neig=0, brille=None, **MANN); offenbuch(0, -.6, .88, .42, "blau", 25); [buch(.72, -.35, .85 + .1 * i, rx=90, s=.32, f=f) for i, f in enumerate(("gelb", "gruen"))]
def lern(fn): offenbuch(0, 0, -.35, .95, R, 50); fn()
@w("复习", 14, 14, 1)
def _(): lern(lambda: kreispfeil(0, -.3, .85, .45))
def kreispfeil(x, y, z, r, f="gelb"): bogenpfeil(x, y, z, r, 20, 165, f, .06, .18); bogenpfeil(x, y, z, r, 200, 345, f, .06, .18)
@w("预习", 14, 14, 1)
def _(): lern(lambda: (uhr(-.35, -.2, .85, .42, 7, 0, "blau"), pfeil((.25, -.2, .85), (1.05, -.2, .85), "gelb", .06, .19)))
@w("练习", 14, 12, 1)
def _(): box(-.15, 0, 0, 1.55, .08, 1.9, "weiss", .03); [text("Aa", .42, "grau", -.45, -.06, .6 - .52 * i, d=.02) for i in range(3)]; [text("Aa", .42, "blau" if i < 2 else "hgrau", .3, -.06, .6 - .52 * i, d=.02) for i in range(2)]; stift((1.15, -.6, .45), (.2, -.15, -.5), .08, R)
@w("考试", 14, 12, 1)
def _(): box(-.1, 0, 0, 1.5, .08, 1.95, "weiss", .03); text("TEST", .36, R, -.1, -.06, .72, d=.02); [(text("ABC"[i], .24, "dgrau", -.62, -.06, .3 - .4 * i, d=.01), [ring(-.25 + .33 * j, -.05, .3 - .4 * i, .11, .025, "dgrau", "y") for j in range(3)], zyl(-.25 + .33 * (1, 2, 0)[i], -.06, .3 - .4 * i, .09, .04, "blau", "y")) for i in range(3)]; uhr(.85, -.35, .75, .38, 10, 12); stift((1.2, -.6, .1), (.5, -.2, -.6), .06)
@w("成绩", 14, 12, 1)
def _(): box(0, 0, 0, 1.5, .08, 1.95, "weiss", .03); text("1+", .75, R, 0, -.07, .35, d=.03); [stab((-.5, -.05, -.25 - .2 * i), (.5 - .3 * (i == 2), -.05, -.25 - .2 * i), .025, "grau") for i in range(3)]; stern(.65, -.2, .9, .32)
@w("水平", 14, 12, 1)
def _(): [box(-1.0 + .5 * i, 0, .2 + .2 * i, .4, .4, .4 + .4 * i, R if i < 3 else "hgrau", .04) for i in range(5)]; pfeil((-.0 , -.35, 1.95), (-.0, -.35, 1.35), "gelb", .06, .2)
@w("提高", 14, 12, 1)
def _(): [box(-.95 + .6 * i, 0, .25 + .25 * i, .46, .46, .5 + .5 * i, ("grau", "grau", "grau", R)[i], .04) for i in range(4)]; pfeil((-1.15, -.35, 1.0), (.55, -.35, 2.45), "gruen", .08, .24)
def gehirn(x, y, z, s=1, f="rosa", f2="#f7a0c4"):
    """Gehirn von der Seite: gewundene Wülste auf einem Ellipsoid, Kleinhirn und Stamm."""
    def P(a, c): r = max(.02, 1 - a * a - c * c); return (.72 * a, -.45 * math.sqrt(r), .55 * c)
    with T(x, y, z, s=s):
        kugel(0, 0, 0, 1, "#d9608f", (.7, .42, .53))
        for i in range(7):
            c = -.84 + .28 * i; w_ = math.sqrt(1 - c * c) * .97; n = max(6, int(w_ * 26)); rohr([P(-w_ + 2 * w_ * t / n, max(-.98, min(.98, c + .075 * math.sin(t * 1.15 + i * 2.1)))) for t in range(n + 1)], .088, f if i % 2 else f2, weich=True)
        kugel(.42, .02, -.5, .26, f, (1.25, .9, .75)); [rohr([(.42 + .3 * t, -.24, -.42 - .09 * j + .04 * t * t) for t in (-.8, -.3, .3, .8)], .03, "#d9608f", weich=True) for j in range(3)]; stab((.12, 0, -.45), (.2, 0, -.88), .11, f2)
@w("记住", 12, 8, 1)
def _():
    from runde3 import gehirn3; gehirn3(0, 0, .1, 1.1); haken(.78, -1.0, -.75, .95)
def birne(x, y, z, s=1): 
    with T(x, y, z, s=s): kugel(0, 0, .15, .55, "leucht:gelb"); rot(rund([(0, -.65), (.22, -.65), (.24, -.4), (.42, -.1), (0, -.1)]), "leucht:gelb"); zyl(0, 0, -.7, .22, .3, "metall"); kugel(0, 0, -.88, .1, "dgrau"); [stab((.78 * math.cos(a), 0, .15 + .78 * math.sin(a)), (1.0 * math.cos(a), 0, .15 + 1.0 * math.sin(a)), .05, "gelb") for a in [math.radians(q) for q in (0, 45, 90, 135, 180)]]
@w("忘记", 14, 10, 1)
def _(): kopf(0, 0, 0, 1, mund="schief", brauen="sorge", augen="oben"); [text("?", g, R, x, -.2, z, ry=r, d=.05) for x, z, g, r in ((-.95, 1.05, .8, -15), (.0, 1.55, 1.0, 0), (.95, 1.05, .8, 15))]
@w("理解", 14, 10, 1)
def _(): kopf(0, 0, 0, 1, mund="froh", augen="auf", brauen="hoch"); birne(0, 0, 1.95, .72)
@w("答案", 14, 10, 1)
def _(): sprech(-.45, .1, .45, 1.3, .95, "grau", -1); text("?", .75, "weiss", -.45, .0, .45, d=.03); sprech(.45, -.25, -.55, 1.3, .95, "gruen", 1); rohr([(.18, -.36, -.52), (.38, -.36, -.75), (.75, -.36, -.3)], .07, "weiss")
@w("及格", 14, 12, 1)
def _(): box(-.1, 0, 0, 1.5, .08, 1.95, "weiss", .03); text("TEST", .32, "dgrau", -.1, -.06, .72, d=.02); [stab((-.6, -.05, .3 - .25 * i), (.35, -.05, .3 - .25 * i), .025, "grau") for i in range(5)]; haken(.45, -.25, -.4, 1.4)
@w("错误", 14, 12, 1)
def _(): box(0, .1, 0, 1.6, .08, 1.7, "weiss", .03); text("1+1=3", .4, "dgrau", 0, .03, .4, d=.02); [stab((k * -.45, -.12, -.1), (k * .45, -.12, -.75), .1, R) for k in (-1, 1)]; rohr([(-.05 + .5 * math.cos(a) * .55 + .52, -.02, .4 + .3 * math.sin(a)) for a in [2 * math.pi * i / 16 for i in range(16)]], .035, R, zu=True, weich=True)
@w("分数", 14, 12, 1)
def _(): box(0, 0, 0, 1.6, .08, 1.6, "weiss", .03); text("100", .72, R, 0, -.07, .15, d=.03); [stab((-.45, -.06, -.3 - .1 * i), (.45, -.06, -.27 - .1 * i), .035, R) for i in range(2)]
