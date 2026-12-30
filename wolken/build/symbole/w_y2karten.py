"""Landkarten: Umrisse aus Natural Earth (world-atlas, gemeinfrei), Flaggen aus flag-icons (MIT)."""
import json, os
from koerper import *
from w_b1schule import globus
HIER = os.path.dirname(os.path.abspath(__file__)); K = json.load(open(HIER + "/karten.json"))
MEER = "#a9d8f5"; LANDF = "#aab0bd"
def fahne(c, x, y, z, s=1): stab((x, y, z), (x, y, z + 1.0 * s), .028 * s, "holz"); kugel(x, y, z + 1.0 * s, .05 * s, "gold"); bildflaeche(f"{HIER}/flaggen/{c}.png", x + .36 * s, y, z + .72 * s, .68 * s, .5 * s, .035 * s)
def land(c, fx=.42, fz=.35, fs=.95):
    """Land rot auf der Karte, Nachbarn grau, dazu die Flagge."""
    k = K[c]; box(0, .1, 0, 2.06, .12, 2.06, MEER, .05); [platte(r, .08, LANDF, 0, .02, 0, r=.004) for r in k["um"]]; [platte(r, .2, R, 0, -.02, 0, r=.012) for r in k["land"]]
    fahne(c, fx, -.2, fz, fs)
def schneide(r, a, b):
    for v, gr in ((a, 1), (b, 0)):
        o = []; ok = lambda p: p[0] >= v if gr else p[0] <= v
        for i, p in enumerate(r):
            q = r[(i + 1) % len(r)]
            if ok(p): o.append(p)
            if ok(p) != ok(q): o.append([v, p[1] + (v - p[0]) / (q[0] - p[0]) * (q[1] - p[1])])
        r = o
        if len(r) < 3: return []
    return r
def welt(rot_=(), mitte=11, ozean=None, grund=LANDF, ant=False):
    s = 1.5 / 180; box(0, .1, -.05, 3.1, .12, 1.62, MEER, .06); w_ = lambda a, b: ((a - mitte) * s, (b - 17) * s * 1.12)
    if ozean: [platte([w_(*p) for p in o], .04, R, 0, .02, 0, r=.005) for o in ozean]
    for n, rs in K["welt"].items():
        if n == "ant" and not ant: continue
        for r in rs:
            for d in (-360, 0, 360):
                q = schneide([[a + d, b] for a, b in r], mitte - 179, mitte + 179)
                if len(q) > 2: platte([w_(a, max(-54 if not ant else -80, b)) for a, b in q], .14 if n in rot_ else .08, R if n in rot_ else grund, 0, -.0, 0, r=.003)
@w("世界", 14, 12)
def _(): from runde3 import globus3; globus3(0, 0, -.9, 1.3)
@w("国家", 14, 8, 1)
def _(): k = K["de"]; box(0, .1, 0, 2.06, .12, 2.06, MEER, .05); [platte(r, .08, LANDF, 0, .02, 0, r=.004) for r in k["um"]]; [platte(r, .2, R, 0, -.02, 0, r=.012) for r in k["land"]]
@w("大陆", 14, 8, 1)
def _(): welt(("af", "sa", "na", "oz", "eu", "as"))
for _w, _k in (("欧洲", "eu"), ("亚洲", "as"), ("非洲", "af"), ("北美洲", "na"), ("南美洲", "sa"), ("大洋洲", "oz")): w(_w, 14, 8)(lambda k=_k: welt((k,)))
@w("太平洋", 14, 8)
def _(): welt(mitte=190, ozean=[[(125, 40), (150, 58), (190, 62), (225, 58), (250, 25), (285, 5), (290, -20), (286, -52), (150, -52), (150, -10), (125, 0)]])
@w("大西洋", 14, 8)
def _(): welt(mitte=-30, ozean=[[(-60, 62), (0, 64), (0, 45), (-5, 20), (12, 0), (20, -35), (20, -52), (-68, -52), (-50, -20), (-35, -5), (-60, 8), (-98, 20), (-95, 30), (-70, 42)]])
@w("印度洋", 14, 8)
def _(): welt(mitte=80, ozean=[[(40, 12), (60, 26), (95, 24), (98, 2), (115, -10), (125, -35), (125, -50), (25, -50), (28, -30)]])
@w("首都", 14, 8, 1)
def _(): k = K["de"]; box(0, .1, 0, 2.06, .12, 2.06, MEER, .05); [platte(r, .08, LANDF, 0, .02, 0, r=.004) for r in k["um"]]; [platte(r, .2, "weiss", 0, -.02, 0, r=.012) for r in k["land"]]; stern(.42, -.2, .3, .26, R); text("Berlin", .26, R, .38, -.16, -.06, d=.02)
@w("边境", 14, 34, 1)
def _():
    for k, f in ((-1, "#f2c94c"), (1, "#7fc96b")): box(k * .82, .1, -.95, 1.6, 2.0, .16, f, .03)
    [box(0, -.72 + .41 * i, -.85, .13, .25, .06, R, .02) for i in range(5)]; [(stab((0, y, -.9), (0, y, -.3), .07, "weiss"), zyl(0, y, -.48, .077, .14, R)) for y in (-.8, .1, 1.0)]; [fahne(c, x, .35, -.9, 1.6) for c, x in (("de", -1.35), ("fr", .35))]
for _w, _c, _a in (("德国", "de", {}), ("奥地利", "at", dict(fx=-.75, fz=.05)), ("瑞士", "ch", dict(fx=-.95, fz=.1)), ("法国", "fr", dict(fx=-.98, fz=.1)), ("英国", "gb", dict(fx=.2, fz=.1)), ("意大利", "it", dict(fx=.2, fz=.1)), ("西班牙", "es", dict(fx=.2, fz=-.95)), ("荷兰", "nl", dict(fx=-.95, fz=.05)), ("波兰", "pl", dict(fx=-.98, fz=-.95)), ("希腊", "gr", dict(fx=.25, fz=.1)), ("俄罗斯", "ru", dict(fx=-.4, fz=-.98)), ("瑞典", "se", dict(fx=-.95, fz=.0)),
                   ("中国", "cn", dict(fx=-.95, fz=-1.0)), ("日本", "jp", dict(fx=-.9, fz=.1)), ("韩国", "kr", dict(fx=.25, fz=-.95)), ("印度", "in", dict(fx=.2, fz=-1.0)), ("泰国", "th", dict(fx=.25, fz=-.98)), ("越南", "vn", dict(fx=-.95, fz=-.95)), ("新加坡", "sg", dict(fx=.2, fz=-.95)), ("印度尼西亚", "id", dict(fx=-.95, fz=-1.0)), ("蒙古", "mn", dict(fx=.2, fz=-1.0)), ("土耳其", "tr", dict(fx=-.95, fz=.15)), ("台湾", "tw", dict(fx=-.95, fz=.05)), ("香港", "hk", dict(fx=.2, fz=-.98))):
    w(_w, 14, 8)(lambda c=_c, a=_a: land(c, **a))
