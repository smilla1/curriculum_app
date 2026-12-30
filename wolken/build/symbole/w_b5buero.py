from dinge import *
from w_b3berufe import werkbank, rechner, schlips
from w_b4bewerbung import aktentasche, tuer_, kurve
from w_s3bank import karte
def drehstuhl(x=0, y=0, z=0, rz=0, s=1, f=R):
    with T(x, y, z, rz=rz, s=s): [(stab((0, 0, .15), (.45 * math.cos(a), .45 * math.sin(a), .1), .045, "dgrau"), kugel(.45 * math.cos(a), .45 * math.sin(a), .06, .075, "schwarz")) for a in [2 * math.pi * i / 5 for i in range(5)]]; stab((0, 0, .12), (0, 0, .6), .06, "metall"); box(0, 0, .68, .9, .85, .16, f, .08); box(0, .42, 1.3, .8, .14, .95, f, .08); stab((0, .4, .7), (0, .45, 1.0), .05, "dgrau"); [(stab((k * .48, .05, .68), (k * .52, .05, .95), .035, "dgrau"), box(k * .52, -.0, .98, .1, .5, .06, "schwarz", .03)) for k in (-1, 1)]
def schreibtisch(x=0, y=0, z=0, s=1, f=R):
    with T(x, y, z, s=s): box(0, 0, .95, 2.4, 1.1, .1, f, .02); box(.75, 0, .47, .75, .95, .85, f, .03); [(box(.75, -.49, .72 - .27 * i, .65, .05, .22, "weiss", .02), box(.75, -.53, .72 - .27 * i, .2, .04, .04, "dgrau", .01)) for i in range(3)]; box(-1.12, 0, .46, .08, .95, .9, f, .02)
def monitor(x, y, z, s=1, bild="leucht:hblau"):
    with T(x, y, z, s=s): box(0, .1, .03, .6, .35, .06, "dgrau", .02); stab((0, .1, .03), (0, .12, .4), .05, "dgrau"); box(0, .08, .75, 1.4, .08, .85, "schwarz", .04); box(0, .03, .75, 1.26, .03, .72, bild, .02)
@w("办公室", 22, 18)
def _(): box(0, 1.0, 1.1, 3.2, .1, 2.2, "creme", .02); box(0, 0, -.05, 3.2, 2.1, .1, "#c9ced9", .02); box(.75, .93, 1.4, 1.1, .05, .85, "#a9dcfa", .02); schreibtisch(-.3, .1, 0, .8, "holz"); monitor(-.45, .2, .8, .6); drehstuhl(-.5, -.6, 0, 180, .62); pflanze(1.25, .5, 0, .7); box(-1.3, .75, .65, .5, .4, 1.3, "grau", .03)
@w("办公桌", 22, 14)
def _(): schreibtisch(); monitor(-.3, .15, 1.0, .6, "hgrau"); 
@w("办公椅", 24, 12)
def _(): drehstuhl()
def aktenschrank(x=0, y=0, z=0, s=1, f=R, auf_=1):
    with T(x, y, z, s=s): 
        box(0, 0, 1.1, 1.1, 1.0, 2.2, f, .04)
        for i in range(3): dy = .45 if i == auf_ else 0; box(0, -.5 - dy / 2, .4 + .7 * i, .95, .08 + dy, .58, "#ff6a6e" if f == R else "hgrau", .03); box(0, -.57 - dy, .5 + .7 * i, .35, .06, .06, "metall", .02); box(0, -.55 - dy, .3 + .7 * i, .3, .03, .12, "weiss", .01)
        if auf_ is not None: [box(-.3 + .15 * i, -.75, .4 + .7 * auf_ + .22, .08, .35, .35, ("gelb", "blau", "gruen")[i % 3], .01, rz=0) for i in range(5)]
@w("文件柜", 24, 14)
def _(): aktenschrank()
def kopierer(x=0, y=0, z=0, s=1):
    with T(x, y, z, s=s): box(0, 0, .65, 1.5, 1.0, 1.3, "weiss", .06); [box(0, -.5, .25 + .32 * i, 1.3, .06, .26, "hgrau", .02) for i in range(2)]; box(0, .05, 1.4, 1.55, 1.05, .2, "dgrau", .05); box(.45, -.47, 1.32, .5, .14, .1, "leucht:hblau", .02, rx=20); box(0, -.45, .98, 1.0, .2, .12, "schwarz", .02); box(-.05, -.75, .96, .8, .6, .03, "weiss", .005, rx=10)
@w("复印机", 24, 16)
def _(): kopierer()
@w("碎纸机", 20, 14)
def _(): box(0, 0, .45, 1.1, .75, .9, "hgrau", .06); box(0, 0, 1.0, 1.2, .85, .25, R, .06); box(0, 0, 1.13, .9, .12, .03, "schwarz", .01); box(0, 0, 1.5, .75, .04, .8, "weiss", .005); [stab((-.25, -.02, 1.75 - .15 * i), (.25, -.02, 1.75 - .15 * i), .02, "grau") for i in range(3)]; box(0, -.38, .42, .85, .04, .6, "schwarz", .02); [rohr([(-.36 + .08 * i, -.42, .65), (-.38 + .08 * i, -.44, .5), (-.34 + .08 * i, -.44, .35), (-.36 + .08 * i, -.42, .18)], .022, "weiss", weich=True) for i in range(10)]
@w("饮水机", 20, 10)
def _(): box(0, 0, .85, .85, .8, 1.7, "weiss", .06); box(0, -.36, 1.2, .62, .14, .5, "hgrau", .03); [(box(k * .15, -.48, 1.32, .1, .14, .12, f, .02)) for k, f in ((-1, R), (1, "blau"))]; box(0, -.42, .97, .6, .22, .05, "dgrau", .01); rot(rund([(0, 0), (.16, 0), (.18, .12), (.42, .3), (.43, .95), (.38, 1.05), (0, 1.05)]), "#6fc4ff", 0, 0, 1.68); [ring(0, 0, 2.15 + .25 * i, .43, .025, "#4aa8f0") for i in range(3)]; glas(.15, -.45, .99, .22, "#5cc3ff", 1.0, .7)
@w("打印", 20, 16, 1)
def _(): box(0, 0, 0, 1.7, 1.0, .6, "dgrau", .1); box(0, .25, .55, 1.0, .06, .8, "weiss", .005, rx=-15); box(0, -.5, -.02, 1.2, .1, .14, "schwarz", .02); box(0, -.85, -.1, 1.0, .75, .03, "weiss", .005, rx=12); [stab((-.3, -.75 - .15 * i, -.05 - .035 * i), (.3, -.75 - .15 * i, -.05 - .035 * i), .02, "blau") for i in range(3)]; box(.6, -.45, .2, .2, .16, .08, "leucht:gruen", .02)
@w("复印", 14, 12, 1)
def _(): [(box(x, 0, 0, 1.0, .06, 1.35, "weiss", .02), box(x, -.05, .4, .7, .03, .14, R, .01), [stab((x - .32, -.04, .15 - .18 * i), (x + .32, -.04, .15 - .18 * i), .025, "grau") for i in range(4)]) for x in (-.9, .9)]; pfeil((-.28, -.1, 0), (.32, -.1, 0), "gelb", .06, .2)
@w("材料", 14, 22, 1)
def _(): [box(.02 * (-1) ** i, 0, -.4 + .07 * i, 1.25, 1.6, .045, "weiss", .005, rz=4 * (-1) ** i) for i in range(7)]; mappe_l(0, 0, .15)
def mappe_l(x, y, z): box(x, y, z, 1.3, 1.65, .06, R, .02, rz=-6); box(x, y - .1, z + .04, .7, .35, .03, "weiss", .01, rz=-6)
@w("文件夹", 16, 12)
def _(): mappe(0, 0, 0, 1.1, R)
@w("订书机", 20, 16)
def _(): 
    box(0, 0, -.4, 1.9, .42, .12, "dgrau", .05); box(.05, 0, -.18, 1.7, .3, .14, "metall", .03, ry=-6); rohr([(-.85, 0, -.2), (0, 0, .12), (.85, 0, .28)], .2, R, weich=True); box(-.8, 0, -.2, .25, .4, .35, "dgrau", .06); [rohr([(x, y, -.5), (x, y, -.38), (x + .22, y, -.38), (x + .22, y, -.5)], .02, "metall") for x, y in ((.55, -.6), (.95, -.5))]
@w("回形针", 14, 8)
def _():
    [box(.0 + .05 * i, .06 + .05 * i, -.62 + .04 * i, 1.75, .03, 1.5, f, .01) for i, f in ((2, "#b9bccb"), (1, "#d5d7e2"), (0, "weiss"))]
    B = lambda x, z, r, a, b: [(x + r * math.cos(math.radians(a + (b - a) * i / 14)), -.05, z + r * math.sin(math.radians(a + (b - a) * i / 14))) for i in range(15)]
    p = [(.34, -.05, -.55), (.34, -.05, .1)] + B(0, .72, .34, 0, 180) + [(-.34, -.05, .1), (-.34, -.05, -.45)] + B(-.09, -.72, .25, 180, 360) + [(.16, -.05, -.3), (.16, -.05, .2)] + B(-.0, .42, .16, 0, 180) + [(-.16, -.05, .1), (-.16, -.05, -.42)]
    with T(0, -.03, .08, ry=0): rohr(p, .06, R); [kugel(*p[i], .06, R) for i in (0, -1)]
@w("信封", 14, 10)
def _(): umschlag(0, 0, 0, 1.6)
@w("便利贴", 16, 14)
def _(): [box(.03 * i, .1 - .05 * i, -.0, 1.4, .045, 1.4, "gelb", .005) for i in range(4)]; haut(lambda u, v: (-.6 + 1.4 * u, -.13 - .35 * (1 - v) ** 3, -.7 + 1.4 * v), "#ffe066", 6, 16, .02); rohr([(-.35, -.2, .35), (-.1, -.2, .42), (.15, -.2, .32), (.45, -.2, .4)], .03, "blau", weich=True); rohr([(-.35, -.2, .1), (0, -.2, .17), (.3, -.2, .07)], .03, "blau", weich=True)
@w("计算器", 16, 12)
def _(): rechner(0, 0, 0, 1.2)
@w("印章", 18, 18)
def _(): 
    rot(rund([(0, 1.2), (.24, 1.12), (.28, .92), (.13, .62), (.13, .35), (.45, .28), (.45, .1), (0, .1)]), "holz", -.25, 0, 0); zyl(-.25, 0, .06, .46, .1, R); box(.1, 0, -.04, 2.4, 1.6, .04, "weiss", .01); platte(kreis(.36, 40), .015, R, .85, -.3, -.01, rx=0, r=.002); platte(kreis(.29, 40), .02, "weiss", .85, -.3, -.005, rx=0, r=.002); text("OK", .26, R, .85, -.3, .01, rx=0, d=.005)
@w("笔", 14, 10)
def _(): kuli((-.55, .1, .95), (.3, .1, -.95), .13, R); stift((.55, -.1, .95), (-.35, -.1, -.95), .12, "gelb")
@w("纸", 16, 14)
def _(): [box(.0 - .04 * i, .12 - .06 * i, .04 * i, 1.35, .03, 1.85, "weiss", .005) for i in range(3)]; haut(lambda u, v: (-.76 + 1.35 * u, -.1 - .3 * max(0, u + (1 - v) - 1.3) ** 1.5, -.85 + 1.85 * v), "weiss", 24, 24, .02)
def konferenz(farbig=(0, 1, 2, 3)):
    box(0, 0, .62, 2.3, .85, .1, "holz", .04); [stab((k * .8, 0, 0), (k * .8, 0, .6), .08, "dgrau") for k in (-1, 1)]
    for i, (x, y, r, t, f) in enumerate(((-.7, .72, 0, MANN, R), (.1, .75, 0, FRAU, "blau"), (.85, .72, 0, MANN, "gruen"))): mensch(x, y, 0, r, s=.8, hemd=f, li=(-.35, -.35, 1.0), re=(.35, -.35, 1.0), **t)
    [mensch(x, -.95, -.2, 180, s=.8, hemd=f, **t) for x, t, f in ((-.4, FRAU, "gelb"), (.5, MANN, "lila"))]; [box(x, y, .69, .3, .22, .02, "weiss", .005) for x, y in ((-.7, .2), (.1, .2), (.85, .2))]
@w("会议", 16, 22, 1)
def _(): konferenz()
@w("同事", 14, 10, 1)
def _(): mensch(-.48, 0, 0, hemd=R, re=(.55, -.1, 1.2), li=(-.4, -.35, 1.0), **MANN); mensch(.48, 0, 0, hemd="blau", li=(-.3, -.3, 1.0), **FRAU); aktentasche(-.98, -.3, .55, .4); laptop_zu(.35, -.38, 1.0)
def laptop_zu(x, y, z): box(x, y, z, .55, .06, .4, "stahl", .03)
@w("会议室", 24, 24)
def _(): box(0, 1.25, 1.0, 3.6, .1, 2.0, "creme", .02); box(0, 0, -.05, 3.6, 2.6, .1, "#c9ced9", .02); box(0, 1.17, 1.25, 1.5, .05, .85, "weiss", .02); box(0, 0, .55, 2.2, .8, .08, "holz", .03); [stab((k * .75, 0, 0), (k * .75, 0, .55), .07, "dgrau") for k in (-1, 1)]; [stuhl(-.8 + .8 * i, k * .72, 0, 0 if k > 0 else 180, .5, R) for i in range(3) for k in (-1, 1)]
@w("投影仪", 22, 16)
def _(): box(0, 0, 0, 1.6, 1.1, .5, "weiss", .1); zyl(-.35, -.58, 0, .28, .2, "dgrau", "y"); zyl(-.35, -.68, 0, .2, .08, "leucht:#fff6c0", "y"); [box(.3 + .12 * i, -.55, 0, .05, .04, .28, "dgrau", .01) for i in range(4)]; [kugel(.2 + .2 * i, .1, .25, .06, "dgrau", (1, 1, .5)) for i in range(3)]; [zyl(k * .6, -.35, -.3, .07, .12, "schwarz") for k in (-1, 1)]
@w("白板", 16, 10)
def _(): box(0, 0, 0, 2.5, .08, 1.6, "stahl", .04); box(0, -.03, 0, 2.35, .06, 1.45, "weiss", .02); rohr([(-.8, -.08, -.3), (-.3, -.08, .15), (.1, -.08, -.05), (.75, -.08, .45)], .035, R); [box(-.7 + .3 * i, -.12, -.84, .24, .08, .08, f, .03) for i, f in enumerate((R, "blau", "gruen"))]; box(0, -.1, -.89, 1.8, .16, .04, "stahl", .01)
@w("开会", 10, 34, 1)
def _():
    zyl(0, 0, .72, 1.15, .1, "holz"); zyl(0, 0, .36, .16, .68, "dgrau"); zyl(0, 0, .03, .5, .06, "dgrau")
    for a, t, f, m in ((90, FRAU, R, "o"), (30, MANN, "blau", "lach"), (150, MANN, "gruen", "lach"), (215, FRAU, "gelb", "lach"), (325, MANN, "lila", "lach")):
        w_ = math.radians(a); x, y = 1.5 * math.cos(w_), 1.5 * math.sin(w_); mensch(x, y, 0, math.degrees(math.atan2(-math.cos(w_), math.sin(w_))), s=.95, hemd=f, mund=m, li=(-.3, -.5, .85), re=(.3, -.5, .85), **t)
        box(x * .5, y * .5, .785, .34, .26, .02, "weiss", .004, rz=a + 90)
    sprech(.75, 1.4, 2.55, 1.0, .5, "weiss", -1); [kugel(.52 + .23 * i, 1.28, 2.55, .06, R) for i in range(3)]
@w("报告", 14, 12, 1)
def _(): box(0, 0, 0, 1.45, .06, 1.95, "weiss", .02); box(0, -.05, .72, 1.1, .04, .2, R, .02); [box(-.45 + .26 * i, -.05, .1 + h / 2 - .05, .18, .05, h, "blau", .01) for i, h in enumerate((.2, .32, .28, .48))]; [stab((-.5, -.04, -.2 - .18 * i), (.5 - .3 * (i == 3), -.04, -.2 - .18 * i), .025, "grau") for i in range(4)]
@w("日程", 14, 10, 1)
def _(): box(-.1, 0, 0, 1.7, .1, 1.9, "weiss", .04); box(-.1, -.03, .78, 1.7, .1, .36, R, .03); [stab((-.1 + k * .5, -.05, .85), (-.1 + k * .5, -.05, 1.1), .05, "stahl") for k in (-1, 1)]; [(text(t, .19, "dgrau", -.66, -.07, .38 - .36 * i, d=.01), box(.2, -.05, .38 - .36 * i, .9, .05, .24, f, .04)) for i, (t, f) in enumerate((("9", "blau"), ("11", "gelb"), ("14", "gruen"), ("16", "lila")))]; uhr(.9, -.35, -.65, .4, 9, 0)
def arbeitsplatz(**k):
    schreibtisch(0, -.1, 0, .85, "holz"); mensch(-.2, .5, .1, li=(-.3, -.5, 1.0), re=(.3, -.5, 1.0), **{**dict(hemd=R), **MANN, **k}); laptop(-.2, -.15, .86, .5, 180)
@w("工作", 16, 14)
def _(): arbeitsplatz()
def firma(x, y, s=1, f="grau"):
    with T(x, y, 0, s=s): box(0, 0, 1.0, 1.1, .8, 2.0, f, .03); fenster(-.5, .5, .6, 1.9, 3, 4, -.41, "hgrau"); box(0, -.4, .28, .36, .05, .55, "dgrau", .02)
@w("上班", 14, 10, 1)
def _(): firma(1.1, .3); mensch(-.7, -.1, 0, 45, hemd=R, bein=((-.05, -.28), (.05, .3)), **MANN); aktentasche(-1.1, -.3, .5, .42); pfeil((-.35, -.6, .9), (.45, -.6, .9), "gelb", .06, .2); 
@w("下班", 14, 10, 1)
def _(): 
    from w_e6mahlzeit import mond
    firma(-.9, .3); mensch(.7, -.1, 0, 45, hemd=R, bein=((-.05, -.28), (.05, .3)), mund="froh", augen="froh", **MANN); aktentasche(.3, -.3, .5, .42); pfeil((1.05, -.6, .9), (1.8, -.6, .9), "gelb", .06, .2)
@w("加班", 16, 14, 1)
def _(): 
    from w_e6mahlzeit import mond
    arbeitsplatz(augen="zu", mund="gerade"); uhr(.95, .4, 1.95, .38, 10, 0); mondsichel(-1.05, .5, 2.05, .36)
def mondsichel(x, y, z, r, f="gelb"): platte([(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a in range(50, 311, 13)] + [(r * .35 + r * .78 * math.cos(math.radians(a)), r * .78 * math.sin(math.radians(a))) for a in range(290, 69, -13)], .12, f, x, y, z, ry=-15, r=.02)
@w("请假", 14, 12, 1)
def _(): 
    box(0, .1, 0, 1.9, .1, 1.8, "weiss", .05); box(0, .07, .72, 1.9, .1, .38, R, .03); [box(-.64 + .32 * (i % 5), .03, .28 - .32 * (i // 5), .25, .04, .24, "hgrau" if i not in (6, 7, 8) else "gelb", .02) for i in range(15)]; palme(.75, -.35, -.95, .7)
def palme(x, y, z, s=1): 
    with T(x, y, z, s=s): rot(rund([(0, .22), (.4, .15), (.6, 0), (0, 0)]), "#f0d9a0"); rohr([(0, 0, .1), (.08, 0, .7), (.0, 0, 1.4)], .09, "braun", weich=True); [haut(lambda u, v, a=a: (u * .85 * math.cos(a) - (v - .5) * .3 * math.sin(a) * math.sin(math.pi * min(1, u + .12)), u * .85 * math.sin(a) + (v - .5) * .3 * math.cos(a) * math.sin(math.pi * min(1, u + .12)), 1.42 + .3 * math.sin(u * 2.6) - .4 * u * u - .1 * abs(v - .5)), "gruen", 12, 4, .04) for a in [2 * math.pi * i / 7 + .2 for i in range(7)]]
@w("出差", 14, 10, 1)
def _(): mensch(-.6, 0, 0, hemd="dblau", **MANN); schlips(-.6, 0); koffer(.05, -.2, 0, .75, R); flugzeug(.85, .3, 1.75, .42, 0, -20, 20)
@w("忙", 16, 14, 1)
def _(): 
    from w_s2hotel import telefon
    arbeitsplatz(mund="welle", brauen="sorge"); [box(x + .02 * (-1) ** i, -.1, .9 + .07 * i, .5, .6, .05, "weiss", .005, rz=5 * (-1) ** i) for x, n in ((-1.0, 12), (.75, 16)) for i in range(n)]
@w("完成", 14, 10, 1)
def _(): brett_(-.15, .1, 0, 1.1, 4, True); haken(.6, -.35, -.55, 1.15)
@w("负责", 14, 10, 1)
def _(): (mensch(0, 0, 0, hemd=R, re=(.0, -.42, 1.0), **MANN), [mensch(x, .75, 0, s=.72, haut_="hgrau", hemd="grau", hose="grau", haar="dgrau", stil="kurz") for x in (-.85, .85)]); pfeil((0, 0, 3.0), (0, 0, 2.25), "gelb", .08, .24)
@w("任务", 14, 10, 1)
def _(): brett_(0, 0, 0, 1.1, 4, False); haken(-.37, -.2, .44, .32); haken(-.37, -.2, .13, .32); stift((1.05, -.6, .55), (.3, -.15, -.25), .07, R)
@w("午休", 16, 14, 1)
def _(): 
    from w_e6mahlzeit import burger
    schreibtisch(0, -.1, 0, .85, "grau"); mensch(-.2, .5, .1, hemd=R, augen="zu", mund="lach", li=(-.35, -.45, 1.0), re=(.35, -.45, 1.0), **MANN); schale(-.2, -.15, .86, .28, "blau"); reis_(-.2, -.15, 1.02); uhr(.95, .35, 1.75, .42, 12, 0)
def reis_(x, y, z): rot(rund([(0, .16), (.15, .12), (.22, 0), (0, 0)]), "weiss", x, y, z)
@w("名片", 14, 12)
def _(): [box(-.05 + .1 * i, .12 - .1 * i, .06 - .08 * i, 1.8, .05, 1.1, "weiss", .02) for i in range(2)]; box(-.5, -.03, .05, .42, .04, .42, R, .05); kopf(-.5, -.09, .07, .13, ohren=False, nase=False); stab((-.1, -.02, .2), (.65, -.02, .2), .04, "dgrau"); [stab((-.1, -.02, .0 - .14 * i), (.5, -.02, .0 - .14 * i), .022, "grau") for i in range(3)]
@w("客户", 14, 10, 1)
def _(): 
    with blass(): mensch(-.75, .1, 0, hemd="grau", re=(.5, -.2, 1.05), **FRAU)
    mensch(.75, 0, 0, hemd="dblau", li=(-.5, -.2, 1.05), **MANN); schlips(.75, 0); aktentasche(1.3, -.15, .4, .42); stern(.75, -.1, 2.4, .2)
@w("合作", 14, 10, 1)
def _(): puzzle(-.42, 0, 0, R, 1); puzzle(.62, 0, 0, "blau", 0)
def puzzle(x, y, z, f, zapfen):
    p = [(-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5), (-.5, .13)] + [(-.33 + .22 * math.cos(math.radians(a)), .22 * math.sin(math.radians(a))) for a in range(143, -144, -20)] + [(-.5, -.13)]
    if zapfen: p = [(-.5, -.5), (.5, -.5), (.5, -.12)] + [(.67 + .2 * math.cos(math.radians(a)), .2 * math.sin(math.radians(a))) for a in range(-143, 144, 20)] + [(.5, .12), (.5, .5), (-.5, .5)]
    platte(p, .25, f, x, y, z, r=.03)
