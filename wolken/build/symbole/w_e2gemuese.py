from essen import *
def tomate(x=0, y=0, z=0, s=1, f=R):
    with T(x, y, z, s=s): kugel(0, 0, 0, .8, f, (1.05, 1.05, .88)); [blatt_(0, 0, .68, .48, .1, "dgruen", rz=72 * i, ry=12) for i in range(5)]; stiel(0, 0, .68, .25, "dgruen")
def moehre(x=0, y=0, z=0, s=1, ry=0, f="orange", rz=0):
    with T(x, y, z, 0, ry, rz, s): rot(rund([(0, .62), (.26, .55), (.3, .35), (.2, -.4), (.06, -1.1), (0, -1.15)]), f); [ring(0, 0, z, r, .012, "#d96d10") for z, r in ((.2, .28), (-.1, .255), (-.45, .19))]; [rohr([(0, 0, .55), (.12 * k, .03, .95), (.28 * k, .05, 1.3)], .06, "gruen", weich=True, spitz=False) for k in (-1.4, -.5, .5, 1.4)]
def gurke(f="#2f9a45"): haut(lambda u, v: (lambda t, a: (1.25 * -math.cos(math.pi * t), .33 * math.sin(math.pi * t) ** .45 * math.cos(a), .33 * math.sin(math.pi * t) ** .45 * math.sin(a) + .18 * math.cos(math.pi * t) ** 2))(.001 + .998 * v, u * 6.283), f, 40, 40, .02)
def kohl(x=0, y=0, z=0, s=1, f="#9ddb6a", stamm="#fdfdf2"):
    with T(x, y, z, s=s):
        kugel(0, 0, -.1, .55, stamm, (.95, .85, 1.35))
        for ri, h, n, g in ((.32, 1.25, 5, "#e3f2a8"), (.5, 1.1, 7, f), (.62, .85, 8, "#5fbf4d")):
            for i in range(n):
                with T(rz=360 / n * i + ri * 90): haut(lambda u, v: ((.75 * ri + .32 * v * v) + .06 * math.cos((u - .5) * 3) , (u - .5) * (.35 + .75 * math.sin(math.pi * min(1, v * .75 + .1))) * 1.05, -.75 + (h + .75) * v - .25 * (2 * u - 1) ** 2 * v), g, 12, 14, .05)
def paprika(f):
    [kugel(.32 * math.cos(a), .32 * math.sin(a), 0, .5, f, (1, 1, 1.45)) for a in [math.pi / 2 * i + .5 for i in range(4)]]; kugel(0, 0, .62, .2, "dgruen", (1.4, 1.4, .5)); stiel(0, 0, .62, .42, "dgruen", .15, .08)
def zwiebel(x=0, y=0, z=0, s=1, f="#c9822f"):
    with T(x, y, z, s=s): rot(rund([(0, -.62), (.35, -.55), (.75, -.1), (.55, .35), (.15, .62), (.08, .95), (0, 1.0)]), f); [rohr([(r * math.sin(a), -r * math.cos(a), z) for r, z in ((.38, -.52), (.755, -.1), (.555, .36), (.16, .63))], .014, "#9c5a18", weich=True) for a in [-1.2, -.7, -.2, .3, .8, 1.3]]; [stab((.05 * k, 0, -.6), (.12 * k, 0, -.78), .02, "creme") for k in (-1, 0, 1)]
def mais(x=0, y=0, z=0, s=1):
    with T(x, y, z, s=s): kugel(0, 0, .15, .4, "#f0b010", (1, 1, 2.35)); [kugel(r * math.cos(a), r * math.sin(a), zz, .085, "gelb", (1, 1, .9)) for j in range(16) for zz in [-.6 + .1 * j] for r in [.4 * math.sqrt(max(0, 1 - ((zz - .15) / .94) ** 2)) + .02] for a in [2 * math.pi * (i + .5 * (j % 2)) / 16 for i in range(16)] if r > .1]; [haut(lambda u, v, k=k: (k * (.1 + .55 * math.sin(math.pi * v * .75) + .08), (u - .5) * .85 * math.sin(math.pi * (v * .85 + .12)) - .1, -.95 + 1.35 * v), "#5fbf4d", 12, 16, .05) for k in (-1, 1)]; stab((0, 0, -.85), (0, 0, -1.15), .1, "#8fbf5a")
def pilz(x=0, y=0, z=0, s=1, f="#c98a55"):
    with T(x, y, z, s=s): rot(rund([(0, -.8), (.26, -.78), (.3, -.5), (.22, 0), (.25, .1), (0, .1)]), "creme"); rot(rund([(0, .82), (.45, .72), (.82, .3), (.85, .05), (.75, -.05), (0, .05)]), f)
@w("西红柿", 14, 18)
def _(): tomate()
@w("土豆", 14, 20)
def _(): [(kugel(x, y, z, r, "#d6a45c", (1.3, .95, .9), ry=w_), [kugel(x + r * a, y - r * .85, z + r * b, .04, "#9c6f35") for a, b in ((-.4, .1), (.2, .3), (.5, -.2), (-.1, -.35))]) for x, y, z, r, w_ in ((-.35, .3, 0, .62, 15), (.5, -.35, -.1, .55, -12))]
@w("胡萝卜", 14, 10)
def _(): moehre(ry=35)
@w("黄瓜", 14, 22)
def _(): gurke(); [kugel(-.9 + .36 * i, -.3 - .02 * (i % 2), .12 + .1 * (i % 3), .035, "#8fd08a") for i in range(6)]; [(zyl(-.3 + .55 * i, -.85, -.18 + .02 * i, .33, .1, "#2f9a45", rx=20 * i), zyl(-.3 + .55 * i, -.85 - .02 * i, -.15 + .02 * i, .29, .1, "#d8f5b0", rx=20 * i)) for i in range(2)]
@w("白菜", 14, 14)
def _(): kohl()
@w("菠菜", 14, 14)
def _():
    for a, h, ry in ((-1.6, .9, -42), (-.8, 1.05, -20), (0, 1.15, 0), (.8, 1.05, 20), (1.6, .9, 42)):
        with T(0, .05 * abs(a), -.8, ry=ry): stab((0, 0, 0), (0, 0, h * .7), .06, "#9ed36a", .04); platte(weichform([(0, .45), (.3, .5), (.36, .85), (.2, 1.3), (0, 1.55), (-.2, 1.3), (-.36, .85), (-.3, .5)]), .09, "#238a3e", r=.04); stab((0, -.06, .5), (0, -.06, 1.35), .02, "#7fcf6a")
    kugel(0, -.02, -.8, .15, "#e0708a", (1.1, 1, .8))
@w("生菜", 14, 36)
def _(): [kugel(r * math.cos(a), r * math.sin(a), z, .42, f, (1.1, .5, .8), rz=math.degrees(a) + 90, rx=k) for r, z, n, f, k in ((.72, -.15, 9, "#4cb648", -40), (.5, .05, 7, "#7fd35c", -25), (.27, .2, 5, "#b8ea80", -10)) for a in [2 * math.pi * i / n + r for i in range(n)]]; kugel(0, 0, .25, .28, "#dcf5a8")
@w("茄子", 14, 10)
def _():
    with T(ry=32): rot(rund([(0, -1.0), (.4, -.88), (.56, -.45), (.4, .15), (.26, .6), (0, .72)]), "#5b2a8c"); kugel(0, 0, .62, .29, "gruen", (1, 1, .55)); [blatt_(0, 0, .72, .5, .1, "gruen", rz=72 * i + 20, ry=48) for i in range(5)]; stiel(0, 0, .7, .4, "gruen", .1, .08)
@w("青椒", 14, 18)
def _(): paprika("#35b04a")
@w("洋葱", 14, 14)
def _(): 
    zwiebel(-.35, .25, 0); 
    with T(.75, -.5, -.18, s=.62): [kugel(0, .0 - .0 * i, 0, r, f, (1, .5, 1)) for i, (r, f) in enumerate(((.75, "#c9822f"),))]; [zyl(0, -.3 - .02 * i, 0, r, .1, f, "y") for i, (r, f) in enumerate(((.68, "weiss"), (.55, "#cdbfe0"), (.47, "weiss"), (.35, "#cdbfe0"), (.27, "weiss"), (.14, "#cdbfe0")))]
@w("玉米", 14, 8)
def _():
    with T(ry=22): mais()
@w("南瓜", 14, 20)
def _(): [kugel(.42 * math.cos(a), .42 * math.sin(a), 0, .58, "orange" if i % 2 else "#f57a12", (1, 1, 1.12)) for i, a in enumerate([math.pi / 5 * i for i in range(10)])]; stiel(0, 0, .5, .45, "#6d8b2e", .18, .11)
@w("蘑菇", 14, 10)
def _(): pilz(-.2, 0, 0); pilz(.72, -.35, -.35, .55)
@w("豆子", 14, 34)
def _(): 
    platte(weichform([(-1.3, .15), (-.7, .4), (0, .32), (.7, .38), (1.3, .75), (.95, .1), (.3, -.28), (-.6, -.25)]), .3, "#3da04a", rx=0, r=.12); [kugel(-.72 + .36 * i, .05 + .045 * (i - 2) ** 2 * .6, .16, .19, "#8fdc62") for i in range(5)]; [kugel(x, y, 0, .19, "#8fdc62") for x, y in ((.7, -.55), (1.05, -.35), (.4, -.75))]
@w("西兰花", 14, 14)
def _(): rohr([(0, 0, -.9), (0, 0, -.1)], .24, "#9ed36a"); [stab((0, 0, -.4), (.5 * k, 0, .15), .15, "#9ed36a") for k in (-1, 1)]; haufen("#2f9a45", 0, 0, .15, .82, .72, 70, .19); [kugel(.55 * math.cos(a), .5 * math.sin(a), .1, .27, "#2a8c3e") for a in [2 * math.pi * i / 9 for i in range(9)]]
@w("蔬菜", 12, 14)
def _(): kohl(.45, .5, .35, .75); tomate(-.55, -.45, -.35, .5); moehre(.55, -.6, -.1, .72, 25); mais(-.75, .3, .25, .75)
def apfel(x=0, y=0, z=0, s=1, f=R):
    with T(x, y, z, s=s): rot(rund([(0, -.62), (.25, -.72), (.6, -.5), (.82, .1), (.62, .62), (.25, .68), (0, .5)]), f); stiel(0, 0, .5, .4, "dbraun", .1); blatt_(.05, 0, .75, .5, .16, "gruen", ry=-20)
def banane(x=0, y=0, z=0, s=1):
    with T(x, y, z, s=s): [(rohr([(-.85, .15 * k, .62), (-.55, .2 * k, -.1), (.05, .22 * k, -.45), (.75, .2 * k, -.35), (1.0, .2 * k, -.15)], .21 , "gelb", weich=True), kugel(1.02, .2 * k, -.13, .19, "gelb"), kugel(1.17, .2 * k, 0, .07, "dbraun")) for k in (-1, 1)]; stab((-.86, 0, .6), (-.9, 0, .92), .15, "#b8c030", .11); kugel(-.9, 0, .98, .1, "dbraun")
def trauben(x=0, y=0, z=0, s=1, f="#7b3fc4"):
    with T(x, y, z, s=s): [kugel(r * math.cos(a), r * math.sin(a), .55 - .27 * j, .19, f) for j, (r, n) in enumerate(((.42, 9), (.45, 9), (.36, 7), (.26, 5), (.12, 3), (0, 1))) for a in [2 * math.pi * i / n + j for i in range(n)]]; stiel(0, 0, .5, .6, "#6d8b2e", .1, .05); blatt_(.05, -.1, .85, .6, .28, "gruen", ry=-10, rz=-20)
def orange_(x=0, y=0, z=0, s=1, f="orange"):
    with T(x, y, z, s=s): kugel(0, 0, 0, .75, f); kugel(0, 0, .72, .09, "dgruen", (1, 1, .5)); blatt_(0, 0, .74, .5, .16, "gruen", ry=-15)
@w("水果", 14, 16)
def _(): schale(0, 0, -.75, 1.15, "hblau"); apfel(-.5, -.25, .42, .58); orange_(.42, -.3, .4, .62); banane(0, .42, .75, .8); trauben(.0, -.72, .42, .5)
@w("苹果", 14, 12)
def _(): apfel()
@w("香蕉", 14, 8)
def _(): banane()
@w("西瓜", 16, 12)
def _():
    p = lambda r: [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a in range(180, 361, 9)]
    with T(-.0, -.35, .35, ry=8): platte(p(1.12), .3, "#2f9a45", r=.05); platte(p(1.02), .32, "#e9f7c8", r=.02); platte(p(.94), .34, "#ff4655", r=.03); [kugel(.62 * math.cos(math.radians(a)) * k, -.18, .62 * math.sin(math.radians(a)) * k, .05, "schwarz", (.7, .4, 1.2)) for a, k in ((205, 1), (235, 1.1), (270, 1.15), (305, 1.1), (335, 1), (230, .45), (310, .45))]
    kugel(.35, .8, .35, .78, "#3da04a"); [rohr([(.35 + .79 * math.sin(b) * math.cos(a), .8 - .79 * math.sin(b) * math.sin(a), .35 + .79 * math.cos(b)) for b in [math.pi * j / 12 for j in range(13)]], .045, "#17652c", weich=True) for a in [math.pi / 6 * i for i in range(7)]]
@w("梨", 14, 10)
def _(): rot(rund([(0, -.9), (.4, -.82), (.68, -.35), (.5, .15), (.3, .55), (.18, .85), (0, .88)]), "#c3d83a"); stiel(0, 0, .85, .35, "dbraun"); blatt_(.05, 0, 1.0, .5, .16, "gruen", ry=-20)
@w("橙子", 14, 14)
def _(): orange_(-.35, .3, 0, 1); zyl(.6, -.45, -.18, .58, .2, "orange", "y"); zitrone(.6, -.54, -.18, .56, "orange")
@w("桃子", 14, 10)
def _(): kugel(-.13, 0, 0, .74, "#ff9f8a", (.95, 1, .98)); kugel(.2, .02, 0, .72, "#ff8573", (.95, 1, .98)); blatt_(.05, -.05, .68, .75, .2, "gruen", ry=-10); blatt_(.05, -.05, .68, .6, .18, "gruen", ry=-10, rz=170); stiel(.04, 0, .65, .25, "dbraun")
@w("葡萄", 14, 8)
def _(): trauben()
@w("草莓", 14, 10)
def _(): rot(rund([(0, -.95), (.2, -.8), (.6, -.05), (.62, .38), (.4, .6), (0, .62)]), R); [kugel(r * math.sin(a), -r * math.cos(a), z, .045, "gelb", (.7, .7, 1.3)) for z, r, n in ((.3, .64, 13), (.02, .61, 12), (-.26, .48, 10), (-.52, .35, 7), (-.75, .22, 5)) for a in [2 * math.pi * (i + (.5 if n % 2 else 0)) / n for i in range(n)]]; [blatt_(0, 0, .6, .58, .15, "gruen", rz=60 * i, ry=8) for i in range(6)]; stiel(0, 0, .6, .3, "gruen")
@w("樱桃", 14, 8)
def _(): [(kugel(x, y, z, .42, R), rohr([(x, y, z + .36), (x * .5 + .1, y, z + .95), (.15, 0, 1.35)], .035, "#6d8b2e", weich=True)) for x, y, z in ((-.5, 0, -.35), (.5, -.1, -.5))]; blatt_(.15, 0, 1.35, .75, .22, "gruen", ry=10)
@w("柠檬", 14, 12)
def _():
    with T(-.3, .3, .1, ry=70): rot(rund([(0, -1.0), (.1, -.92), (.3, -.75), (.62, -.2), (.62, .2), (.3, .75), (.1, .92), (0, 1.0)]), "gelb")
    zyl(.62, -.5, -.2, .5, .18, "gelb", "y"); zitrone(.62, -.58, -.2, .5)
@w("菠萝", 14, 8)
def _(): kugel(0, 0, -.2, .62, "#f0a41c", (1, 1, 1.35)); [kugel(r * math.cos(a), r * math.sin(a), z, .13, "#ffc23c", (1, 1, .85)) for j in range(9) for z in [-.88 + .175 * j] for r in [.62 * math.sqrt(max(0, 1 - ((z + .2) / .84) ** 2))] for a in [2 * math.pi * (i + .5 * (j % 2)) / 13 for i in range(13)] if r > .15]; [platte([(-.09, 0), (.09, 0), (.04, h * .7), (0, h)], .05, "gruen" if n % 2 else "dgruen", .1 * math.sin(a), -.1 * math.cos(a), .55, rx=90 + k * math.cos(a), ry=k * math.sin(a) * .9) for n, h, k in ((8, .75, 42), (7, .95, 24), (4, 1.1, 8)) for a in [2 * math.pi * i / n for i in range(n)]]
@w("芒果", 14, 14)
def _(): kugel(-.2, .2, .1, .72, "#ffab2e", (1.25, .9, .88), ry=-22); kugel(-.42, -.02, .22, .55, "#ff7a3a", (1.1, .9, .85), ry=-22); stiel(.4, .2, .55, .22, "dbraun", .05); blatt_(.42, .2, .6, .6, .18, "gruen", ry=-15); [box(.55 + .2 * i, -.7 + .02 * j, -.42 + .2 * j, .19, .3, .19, "gelb", .04, ry=0) for i in range(3) for j in range(3)]
@w("猕猴桃", 14, 16)
def _(): kugel(-.4, .3, 0, .62, "#8a6236", (1.2, .95, .95)); zyl(.55, -.35, -.08, .6, .25, "#8a6236", "y"); zyl(.55, -.42, -.08, .55, .2, "#8fd13c", "y"); zyl(.55, -.45, -.08, .2, .2, "#f1f7c8", "y"); [kugel(.55 + .3 * math.cos(a), -.53, -.08 + .3 * math.sin(a), .04, "schwarz", (1, .5, 1)) for a in [2 * math.pi * i / 14 for i in range(14)]]
@w("荔枝", 14, 12)
def _(): haufen("#e0405a", -.45, .2, -.05, .55, .55, 50, .1); haufen("#e0405a", -.45, .2, -.05, .55, -.55, 50, .1); stiel(-.45, .2, .5, .4, "dbraun"); blatt_(-.4, .2, .8, .55, .18, "gruen", ry=-10); kugel(.6, -.35, -.12, .48, "#f6f1fa"); rot(rund([(0, -.56), (.3, -.48), (.54, -.1), (.56, .0)]), "#e0405a", .6, -.35, -.12); [platte([(-.12, 0), (.12, 0), (0, .16)], .05, "#e0405a", .6 + .54 * math.sin(a), -.35 - .54 * math.cos(a), -.14, rz=math.degrees(a)) for a in [2 * math.pi * i / 13 for i in range(13)]]
@w("坚果", 14, 24)
def _():
    kugel(-.6, .15, .05, .52, "#c08850", (1.1, .95, .95)); rohr([(-.6 + .53 * 1.08 * math.cos(a), .12 - .5 * abs(math.sin(a)) * .9, .05 + .52 * math.sin(a) * .5) for a in [math.pi * i / 8 for i in range(9)]], .03, "#8a5a2a", weich=True); [rohr([(-.95 + .22 * i, -.32, .3 - .05 * i), (-.88 + .22 * i, -.36, .1), (-.92 + .22 * i, -.3, -.12)], .02, "#8a5a2a", weich=True) for i in range(4)]
    rot(rund([(0, -.42), (.3, -.35), (.4, 0), (.25, .32), (0, .5)]), "#a5602c", .4, .25, 0); rot(rund([(0, -.46), (.36, -.38), (.42, -.12), (.4, -.08)]), "#dcb27a", .4, .25, 0); rot(rund([(0, -.5), (.2, -.35), (.28, 0), (.12, .4), (0, .52)]), "#b56a35", .55, -.6, -.22, ry=70, rz=15); rohr([(-.45, -.7, -.2), (-.2, -.85, -.2), (0, -.7, -.15), (.05, -.55, -.15)], .14, "#f0d3a0", weich=True)
