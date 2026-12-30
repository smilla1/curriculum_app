from koerper import *
from w_t4spiele import kalender_
from w_y1weltraum import sonne3
from w_y3wetter import jahrbaum, flocke, regen, wolke_w
TAGE = ("Mo", "Di", "Mi", "Do", "Fr", "Sa", "So")
def fuenf(rot_, pf=None):
    """Fünf Tageskarten, heute in der Mitte weiß mit Punkt; der gemeinte Tag rot."""
    for i in range(-2, 3): x = .68 * i; f = i == rot_; box(x, 0, 0, .58, .12, .78, R if f else ("weiss" if i == 0 else G), .06); box(x, -.05, .27, .58, .1, .2, "#b51f2b" if f else "dgrau", .03); i == 0 and kugel(x, -.09, -.08, .1, "weiss" if f else "dgrau", (1, .5, 1))
    if rot_: k = 1 if rot_ > 0 else -1; X = .68 * rot_; rohr([(0, -.05, .55), (X / 2, -.05, .55 + .28 * abs(rot_)), (X, -.05, .72)], .045, "gelb", weich=True); rot([(0, 0), (.14, .27), (0, .27)], "gelb", X, -.05, .48)
@w("今天", 14, 10, 1)
def _(): fuenf(0); pfeil((0, -.05, 1.15), (0, -.05, .5), "gelb", .05, .17)
@w("明天", 14, 10, 1)
def _(): fuenf(1)
@w("昨天", 14, 10, 1)
def _(): fuenf(-1)
@w("后天", 14, 10, 1)
def _(): fuenf(2)
@w("前天", 14, 10, 1)
def _(): fuenf(-2)
def woche(rot_): 
    for i, t in enumerate(TAGE): x = -1.29 + .43 * i; f = i in rot_; box(x, -.06 if f else 0, 0, .39, .12, .9 if f else .72, R if f else G, .06); text(t, .2, "weiss" if f else "dgrau", x, -.15 if f else -.08, .16, d=.015)
@w("星期", 14, 8)
def _(): woche(range(7))
@w("每天", 14, 8, 1)
def _(): 
    for i, t in enumerate(TAGE): x = -1.29 + .43 * i; box(x, 0, 0, .39, .12, .85, G, .06); text(t, .2, "dgrau", x, -.08, .24, d=.015); rohr([(x - .1, -.1, -.15), (x - .02, -.1, -.24), (x + .12, -.1, -.03)], .035, R)
for _i, _w in enumerate("一二三四五六天"): w("星期" + _w, 14, 8)(lambda i=_i: woche((i,)))
def blattk(oben, gross, unten=None, f=R, g=.95):
    """Abreißkalender."""
    box(0, .06, -.08, 1.72, .2, 2.0, "hgrau", .05); box(0, 0, -.05, 1.7, .16, 2.0, "weiss", .05); box(0, -.03, .78, 1.7, .16, .42, f, .05); [ring(k * .45, -.05, 1.0, .1, .035, "dgrau", "x") for k in (-1, 1)]; text(oben, .25, "weiss", 0, -.13, .76, d=.015); text(gross, g, "schwarz", 0, -.09, -.1 if not unten else 0, d=.02); unten and text(unten, .22, "dgrau", 0, -.09, -.75, d=.01)
@w("日期", 14, 10)
def _(): blattk("Dezember", "25")
@w("月", 14, 8)
def _(): kalender_([(i, j) for i in range(7) for j in range(4)], "grau")
@w("年", 14, 8, 1)
def _(): box(0, .08, -.08, 2.7, .1, 2.2, "weiss", .06); box(0, .02, .86, 2.7, .1, .32, R, .04); [(box(-.98 + .65 * (i % 4), .0, .38 - .58 * (i // 4), .54, .04, .46, "hgrau", .02), box(-.98 + .65 * (i % 4), -.02, .38 - .58 * (i // 4) + .18, .54, .04, .1, R, .01)) for i in range(12)]
@w("世纪", 14, 8, 1)
def _(): text("100", 1.2, R, 0, 0, .35, d=.1); text("JAHRE", .5, "weiss", 0, 0, -.55, d=.05)
MON = ("Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember")
def motiv(m):
    x, y, z = .72, -.42, -.75
    if m == 1: flocke(x, y, z, .36)
    if m == 2: maskek(x, y, z)
    if m == 3: [(stab((x + a, y, z - .4), (x + a, y, z), .03, "gruen"), bluete(x + a, y, z + .08, .55, f, "orange", 6, rx=80)) for a, f in ((-.2, "gelb"), (.2, "lila"))]
    if m == 4: kugel(x, y, z, .3, R, (1, 1, 1.3)); [ring(x, y, z + k * .13, .285, .035, "gelb") for k in (-1, 1)]
    if m == 5: herz(x, y, z, .36, "rosa")
    if m == 6: erdb(x, y, z)
    if m == 7: sonne3(x, y, z, .38)
    if m == 8: eis(x, y, z)
    if m == 9: apfel_(x, y, z)
    if m == 10: kuerbis(x, y, z)
    if m == 11: wolke_w(x, y, z + .15, .42, "grau"); [stab((x + a, y, z - .1), (x + a - .05, y, z - .32), .03, "blau") for a in (-.18, .04, .26)]
    if m == 12: tannenb(x, y, z)
def maskek(x, y, z): platte(weichform([(-.42, .1), (-.2, .22), (0, .1), (.2, .22), (.42, .1), (.3, -.18), (.08, -.05), (-.08, -.05), (-.3, -.18)], 5), .1, "lila", x, y, z, r=.03); [kugel(x + k * .19, y - .06, z + .05, .08, "weiss", (1.3, .4, .8)) for k in (-1, 1)]; [kugel(x + a, y, z + .25 + b, .1, "gelb", (.6, .4, 1.5), ry=r) for a, b, r in ((-.12, .05, -15), (0, .1, 0), (.12, .05, 15))]
def erdb(x, y, z): rot(rund([(0, -.38), (.12, -.3), (.28, .02), (.26, .2), (0, .26)]), R, x, y, z); [kugel(x + .14 * math.cos(a), y + .1 * math.sin(a), z + .26, .1, "gruen", (1.3, .7, .4)) for a in range(6)]; [kugel(x + a, y - .24 + abs(b) * .15, z + b, .022, "gelb") for a, b in ((-.1, .1), (.1, .1), (0, -.03), (-.08, -.12), (.09, -.12))]
def eis(x, y, z): rot([(0, -.45), (.2, .05), (0, .05)], "holz", x, y, z); kugel(x, y, z + .14, .2, "rosa"); kugel(x, y, z + .36, .16, "creme")
def apfel_(x, y, z): kugel(x, y, z, .3, R); stab((x, y, z + .25), (x + .04, y, z + .42), .03, "braun"); blatt_(x + .04, y, z + .36, .22, .09, ry=-30)
def kuerbis(x, y, z): [kugel(x + .16 * math.cos(a), y + .16 * math.sin(a), z, .25, "orange", (1, 1, 1.05)) for a in [2 * math.pi * i / 7 for i in range(7)]]; stab((x, y, z + .2), (x + .05, y, z + .4), .05, "dgruen")
def tannenb(x, y, z): from w_p4winter import tanne; tanne(x, y, z - .5, .72); stern(x, y - .05, z + .55, .14); [kugel(x + a, y - b, z + c, .055, R) for a, b, c in ((-.15, .2, -.18), (.13, .22, -.05), (-.05, .15, .15))]
for _i, _w in enumerate("一月 二月 三月 四月 五月 六月 七月 八月 九月 十月 十一月 十二月".split(), 1): w(_w, 14, 8)(lambda m=_i: (blattk(MON[m - 1], str(m)), motiv(m)))
def jahre(k):
    """Drei Jahre als Kalender mit zwölf Monatsfeldern, ohne Jahreszahl, damit das Bild nicht veraltet. Mitte = dieses Jahr."""
    for i in (-1, 0, 1):
        f = i == k; x = i * 1.02; y = -.05 if f else 0; h = 1.0 if f else .85
        box(x, y, 0, .92, .14, h, R if f else ("weiss" if i == 0 else G), .06); box(x, y - .05, h / 2 - .09, .92, .1, .18, "#b51f2b" if f else "dgrau", .03)
        for m in range(12): ZAEHL[0] = 0; box(x - .285 + .19 * (m % 4), y - .075, .13 - .22 * (m // 4), .14, .03, .15, "weiss" if f else "#8f8d99", .02)  # ZAEHL: alle Felder gleich groß
    if k: rohr([(0, -.05, .58), (k * .51, -.05, .88), (k * .95, -.05, .75)], .045, "gelb", weich=True); rot([(0, 0), (.13, .25), (0, .25)], "gelb", k * 1.0, -.05, .53)
    else: pfeil((0, -.05, 1.2), (0, -.05, .6), "gelb", .05, .16)
@w("今年", 14, 8, 1)
def _(): jahre(0)
@w("明年", 14, 8, 1)
def _(): jahre(1)
@w("去年", 14, 8, 1)
def _(): jahre(-1)
