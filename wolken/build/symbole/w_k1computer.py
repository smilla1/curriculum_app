from dinge import *
from w_b4bewerbung import BLASS
TASTEN = lambda x, y, z, b, t, n, m, f="weiss": [box(x + (i - (n - 1) / 2) * b / n, y + (j - (m - 1) / 2) * t / m, z, b / n * .82, t / m * .8, .08, f, .02) for i in range(n) for j in range(m)]
def tastatur(x=0, y=0, z=0, s=1, f=R, rz=0):
    with T(x, y, z, rz=rz, s=s): box(0, 0, 0, 2.4, .9, .12, f, .05); TASTEN(0, .1, .08, 2.25, .62, 12, 4); box(0, -.32, .08, 1.1, .13, .08, "weiss", .02); [box(k * .85, -.32, .08, .5, .13, .08, "weiss", .02) for k in (-1, 1)]
def maus(x=0, y=0, z=0, s=1, f=R, rz=0):
    with T(x, y, z, rz=rz, s=s): kugel(0, 0, 0, 1, f, (.42, .65, .34)); box(0, -.38, .27, .015, .5, .1, "dgrau", .005, rx=25); zyl(0, -.32, .3, .08, .06, "dgrau", "x"); rohr([(0, .6, .05), (.1, 1.0, .0), (-.15, 1.4, .1), (.1, 1.8, .2)], .03, "dgrau", weich=True)
def turm(x=0, y=0, z=0, s=1, f=R):
    with T(x, y, z, s=s): box(0, 0, 0, .8, 1.4, 1.9, f, .06); box(0, -.7, 0, .68, .05, 1.75, "dgrau", .03); [box(0, -.73, .65 - .2 * i, .55, .04, .12, "schwarz", .01) for i in range(2)]; zyl(0, -.74, .1, .09, .05, "leucht:gruen", "y"); [box(0, -.73, -.35 - .11 * i, .45, .03, .04, "schwarz", .005) for i in range(4)]
@w("电脑", 20, 14)
def _(): rechner_(-.15, .3, .25, 1); tastatur(-.25, -.75, -.82, .72, "hgrau"); maus(.95, -.75, -.8, .32, "hgrau"); turm(1.5, .4, -.2, .75, "dgrau")
@w("屏幕", 18, 12)
def _(): rechner_(rahmen=R)
@w("键盘", 20, 34)
def _(): tastatur()
@w("鼠标", 24, 28)
def _(): maus()
@w("主机", 28, 14)
def _(): turm()
@w("笔记本电脑", 20, 16)
def _(): laptop(0, 0, 0, 1.3)
def an(x, y, z, r, f): ring(x, y, z, r, r * .2, f, "y", 118, 422); stab((x, y, z + r * .25), (x, y, z + r * 1.1), r * .2, f)
@w("开机", 16, 10, 1)
def _(): rechner_(0, 0, 0, 1, lambda: an(0, -.14, 0, .36, "gruen"), "leucht:#dff5ff")
@w("关机", 16, 10, 1)
def _(): rechner_(0, 0, 0, 1, lambda: an(0, -.14, 0, .36, R), "#1b1a22")
@w("打印机", 20, 16)
def _(): box(0, 0, 0, 1.7, 1.0, .6, R, .1); box(0, .25, .55, 1.0, .06, .8, "weiss", .005, rx=-15); box(0, -.5, -.02, 1.2, .1, .14, "schwarz", .02); box(0, -.85, -.1, 1.0, .75, .03, "weiss", .005, rx=12); box(.6, -.45, .2, .2, .16, .08, "leucht:gruen", .02)
@w("扫描仪", 20, 22)
def _(): box(0, 0, 0, 1.9, 1.35, .28, "dgrau", .06); box(0, 0, .15, 1.6, 1.1, .03, "leucht:#bff3ff", .01); box(-.1, -.05, .19, 1.0, .75, .02, "weiss", .005); box(.35, 0, .18, .07, 1.1, .04, "leucht:gruen", .01); box(0, .82, .68, 1.9, .14, 1.3, R, .05, rx=-22)
@w("硬盘", 18, 40)
def _(): box(0, 0, 0, 1.5, 2.0, .3, "dgrau", .06); zyl(0, .25, .17, .66, .06, "metall"); zyl(0, .25, .22, .18, .06, "dgrau"); stab((.5, -.75, .24), (.12, -.05, .24), .06, R); zyl(.5, -.75, .22, .16, .14, R); [zyl(a, b, .15, .05, .04, "metall") for a in (-.65, .65) for b in (-.9, .9)]
@w("内存", 14, 14)
def _(): box(0, 0, 0, 2.6, .07, .75, "dgruen", .02); [box(-1.05 + .3 * i + (.0 if i < 4 else 0), -.05, .1, .22, .06, .4, "schwarz", .02) for i in range(8)]; [box(-1.22 + .1 * i, -.03, -.32, .06, .04, .12, "gold", .003) for i in range(25) if i != 14]
@w("处理器", 24, 34)
def _(): box(0, 0, 0, 1.6, 1.6, .12, "dgruen", .02); box(0, 0, .12, 1.15, 1.15, .16, "metall", .05); text("CPU", .38, R, 0, 0, .21, rx=0, d=.01); [stab(p, q, .03, "gold") for i in range(9) for a in [-.64 + .16 * i] for p, q in (((a, -.78, -.02), (a, -1.0, -.1)), ((a, .78, -.02), (a, 1.0, -.1)), ((-.78, a, -.02), (-1.0, a, -.1)), ((.78, a, -.02), (1.0, a, -.1)))]
def luefter(x, y, z, r): zyl(x, y, z, r, .1, "schwarz", "y"); ring(x, y - .05, z, r, .04, "dgrau", "y"); [platte([(0, 0), (r * .85 * math.cos(a), r * .85 * math.sin(a)), (r * .9 * math.cos(a + .45), r * .9 * math.sin(a + .45))], .03, "grau", x, y - .07, z, r=.003) for a in [2 * math.pi * i / 7 for i in range(7)]]; zyl(x, y - .09, z, r * .28, .08, "dgrau", "y")
@w("显卡", 18, 12)
def _(): box(0, 0, 0, 2.5, .4, 1.1, R, .08); [luefter(k * .6, -.22, 0, .44) for k in (-1, 1)]; box(-1.3, .1, .0, .06, .5, 1.35, "metall", .01); [box(-.6 + .1 * i, .05, -.6, .06, .05, .15, "gold", .003) for i in range(14)]
@w("优盘", 18, 14)
def _():
    with T(ry=-28): box(-.3, 0, 0, 1.4, .3, .62, R, .1); box(.62, 0, 0, .5, .2, .44, "metall", .02); [box(.7, -.1, k * .1, .1, .03, .1, "schwarz", .005) for k in (-1, 1)]; zyl(-.82, 0, 0, .1, .34, "schwarz", "y")
@w("数据线", 16, 20)
def _(): rohr([(-.85, 0, .55), (-.75, 0, -.1), (-.3, 0, -.5), (.15, 0, -.1), (-.2, 0, .3), (-.55, 0, -.1), (0, 0, -.65), (.6, 0, -.4), (.85, 0, .4)], .06, R, weich=True); [(box(x, 0, z + .15, .3, .18, .4, "dgrau", .05), box(x, 0, z + .45, .2, .11, .25, "metall", .02)) for x, z in ((-.86, .55), (.86, .5))]
@w("摄像头", 18, 12)
def _(): kugel(0, 0, .3, .62, R); zyl(0, -.5, .3, .36, .25, "schwarz", "y"); zyl(0, -.62, .3, .22, .06, "#4a8fd8", "y"); kugel(-.07, -.66, .37, .04, "weiss"); stab((0, 0, -.3), (0, 0, -.6), .1, "dgrau"); box(0, .05, -.68, .9, .6, .14, "dgrau", .05); kugel(.0, -.52, .72, .035, "leucht:gruen")
@w("路由器", 18, 18)
def _(): box(0, 0, 0, 1.9, 1.0, .32, R, .1); [stab((k * .75, .4, .1), (k * .85, .5, 1.1), .06, "schwarz") for k in (-1, 0, 1)]; [kugel(-.6 + .18 * i, -.51, 0, .04, "leucht:gruen") for i in range(5)]
@w("软件", 16, 10, 1)
def _(): [app(x, 0, z, .85, f, fn) for x, z, f, fn in ((-.5, .5, R, lambda: haken_(0, 0)), (.5, .5, "blau", lambda: umschlag(0, -.13, 0, .38)), (-.5, -.5, "gruen", lambda: note_(0, 0)), (.5, -.5, "gelb", lambda: sprech(0, -.12, .03, .6, .38, "weiss")))]
def haken_(x, z, s=1): rohr([(x - .24 * s, -.12, z), (x - .06 * s, -.12, z - .18 * s), (x + .26 * s, -.12, z + .2 * s)], .06 * s, "weiss")
def note_(x, z): 
    from w_m5gefuehle import note
    note(x, -.14, z - .1, .45, "weiss")
@w("程序", 16, 10, 1)
def _(): seite_(0, 0, 0, 2.0, 1.4, "#1d2740", "grau"); [box(-.8 + e + l / 2, -.05, .35 - .2 * i, l, .04, .08, f, .01) for i, (e, l, f) in enumerate(((0, .6, R), (.2, .9, "gelb"), (.4, .7, "gruen"), (.4, .9, "hblau"), (.2, .5, "gelb"), (0, .4, R)))]
def diskette(x=0, y=0, z=0, s=1, f="blau"):
    with T(x, y, z, s=s): platte([(-.8, -.8), (.8, -.8), (.8, .6), (.6, .8), (-.8, .8)], .14, f, r=.04); box(0, -.06, -.35, 1.2, .06, .8, "weiss", .02); [stab((-.45, -.1, -.2 - .18 * i), (.45, -.1, -.2 - .18 * i), .02, "grau") for i in range(3)]; box(0, -.06, .52, .9, .06, .5, "metall", .02); box(.2, -.09, .52, .2, .04, .36, "dgrau", .01)
@w("保存", 16, 10, 1)
def _(): diskette(s=1.2)
def datei(x, y, z, s=1, f=R): 
    with T(x, y, z, s=s): platte([(-.5, -.7), (.5, -.7), (.5, .4), (.2, .7), (-.5, .7)], .06, "weiss", r=.02); platte([(.2, .4), (.5, .4), (.2, .7)], .05, "hgrau", 0, -.04, 0, r=.005); box(-.05, -.04, .15, .6, .04, .14, f, .01); [stab((-.32, -.04, -.1 - .18 * i), (.32, -.04, -.1 - .18 * i), .022, "grau") for i in range(3)]
@w("删除", 16, 12, 1)
def _(): papierkorb(0, 0, -.6, 1)
@w("复制", 16, 10, 1)
def _(): datei(-.25, .2, .2, 1, "grau"); datei(.25, -.15, -.2, 1, R)
@w("粘贴", 16, 10, 1)
def _(): box(-.15, .1, 0, 1.4, .1, 1.8, "braun", .06); box(-.15, .04, .85, .55, .14, .2, "metall", .04); datei(.2, -.15, -.25, 1.0, R)
@w("打字", 18, 26, 1)
def _(): tastatur(0, 0, -.3, .95, "grau"); [hand(k * .5, -.55, -.02, rx=-70, ry=k * 8, s=.55, aermel=R) for k in (-1, 1)]
@w("点击", 14, 10, 1)
def _(): box(-.1, .1, .25, 1.7, .16, .65, "blau", .15); text("OK", .42, "weiss", -.1, 0, .25, d=.02); zeiger_(.25, -.2, .1, 1.1, "weiss")
@w("安装", 16, 12, 1)
def _(): karton_o(0, 0, -.55); app(0, 0, .75, .7, "blau", lambda: haken_(0, 0)); pfeil((.75, -.1, 1.25), (.75, -.1, .35), R, .07, .21)
def karton_o(x, y, z): box(x, y, z, 1.4, 1.0, .9, "#d9a45f", .02); box(x, y, z + .44, 1.25, .85, .04, "dbraun", .01); [box(x + k * .9, y, z + .5, .55, 1.0, .05, "#e8b975", .01, ry=k * 25) for k in (-1, 1)]
@w("死机", 16, 10, 1)
def _(): rechner_(0, 0, 0, 1, lambda: (gesicht_()), "#2456c8")
def gesicht_(): [kugel(k * .3, -.11, .2, .1, "weiss", (1, .4, 1)) for k in (-1, 1)]; rohr([(-.4, -.11, -.35), (-.2, -.11, -.18), (0, -.11, -.13), (.2, -.11, -.18), (.4, -.11, -.35)], .055, "weiss", weich=True)
def virus(x, y, z, r, f="gruen"):
    kugel(x, y, z, r, f)
    for i in range(22): 
        t = math.acos(1 - 2 * (i + .5) / 22); a = 2.4 * i; d = (math.sin(t) * math.cos(a), math.sin(t) * math.sin(a), math.cos(t)); stab((x + d[0] * r * .9, y + d[1] * r * .9, z + d[2] * r * .9), (x + d[0] * r * 1.3, y + d[1] * r * 1.3, z + d[2] * r * 1.3), r * .07, f); kugel(x + d[0] * r * 1.34, y + d[1] * r * 1.34, z + d[2] * r * 1.34, r * .14, R)
@w("病毒", 16, 10)
def _(): rechner_(0, .3, 0, 1, None, "#1d2740"); virus(.15, -.35, .05, .5)
