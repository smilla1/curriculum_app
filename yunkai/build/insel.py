#!/usr/bin/env python3
"""Schwebende Insel: je Wolke eine Sechseck-Scholle mit 3D-Motiv, alle mit derselben Kamera gerendert (pip install bpy pillow).

    python3 insel.py ORDNER [--nur familie,auto] [--proben 48]    # PNG rendern
    python3 insel.py ORDNER --webp                                # PNG nach ../insel/<VER>/*.webp wandeln, ../insel.js schreiben

Die Motive stammen aus den Symbolen der Wortwolken (../../wolken/build/symbole). Neue Bilder brauchen einen neuen
Unterordner (VER), weil Geräte die alten dauerhaft speichern.
"""
import sys, os, time, math, random, subprocess, argparse, json, glob, importlib, traceback
HIER = os.path.dirname(os.path.abspath(__file__)); APP = os.path.dirname(HIER); sys.path.insert(0, os.path.join(APP, "..", "wolken", "build", "symbole")); VER = "4"
a = argparse.ArgumentParser(); a.add_argument("ziel"); a.add_argument("--nur"); a.add_argument("--proben", type=int, default=48); a.add_argument("--teil", type=int); a.add_argument("--webp", action="store_true"); a.add_argument("--px", type=int, default=384); a.add_argument("--leben", action="store_true", help="bewegte Stücke aus insel_leben.py"); a.add_argument("--probe", help="Entwürfe statt der Liste: 'boden id=motiv,größe id2=…'"); o = a.parse_args()

# Bereiche von hinten nach vorn: (Boden, Wolken). Je Wolke: Wort im Symbolordner, dazu wahlweise Größe, Drehung, Höhe
BEREICHE = [
    ("wald", "weltraum=火箭,1.12 landschaft=瀑布 wetter=彩虹,1.1 tiere=熊猫 pflanzen=*kirsch weltkarte=世界"),
    ("fels", "gefahr=救生圈,.9 hilfe=消防栓,.9"),
    ("minze", "koerper=*koerper koerperinnen=骨骼 arzt=医院 krankheiten=*krankenbett,1.1,14 schwangerschaft=婴儿,.9 zahnarzt=牙医"),
    ("wiese", "schule=学校 uni=大学 berufe=职业 bewerbung=成功,.92 buero=办公室"),
    ("platten", "computer=电脑,.95 internet=手机,.9 medien=*reporter post=*briefkasten,.95,28 sprechen=聊天,.95"),
    ("platz", "innenstadt=喷泉 hotel=宾馆 bank=银行 einkaufen=市场 sehenswertes=塔,1.15"),
    ("strasse", "strasse=桥 auto=敞篷车 fahrzeuge=公共汽车 zug=高铁 flugzeug=飞机,1.1,0,.35 schiff=灯塔,1.1"),
    ("rasen", "wohnung=房子 wohnzimmer=沙发 kueche=炉子,.9 zimmer=双层床,1.05 bad=浴缸 putzen=晾衣服 werkstatt=工具 garten=温室"),
    ("blumen", "familie=*familie beziehungen=拥抱 feste=龙 aussehen=镜子 gefuehle=爱情,.95 persoenlichkeit=勇敢,1,-30 kleidung=旗袍 accessoires=*sonnenhut,.95 koerperpflege=香水,.95"),
    ("feld", "fleisch=螃蟹 gemuese=菠萝 vorraete=蜂蜜,.95 getraenke=奶茶,.95 kochen=蒸 mahlzeiten=火锅 restaurant=茶馆"),
    ("lavendel", "zahl=*zahlen uhrzeit=时间,.92 kalender=*kalender masse=秤,.92"),
    ("sport", "ballsport=*korbstaender,1.2 schlaeger=乒乓球台 wassersport=*welle,,12 wintersport=滑雪场 fitness=哑铃,.92"),
    ("sand", "musik=钢琴 kino=照相机,.92 kunst=画 spiele=游乐园,1.12 ferien=帐篷"),
]
R, EL, B, H, MITTE = 1.5, 40, 3.3, 4.6, .42  # Sechseck-Radius, Kamerahöhe, Bildausschnitt in Einheiten, Höhe der Bildmitte über dem Boden
LISTE = [(boden, *e.split("=")) for boden, l in BEREICHE for e in l.split()]


def raster():
    """73 Plätze: Sechsecke mit Spitze nach hinten, längliche Insel; reihenweise in Schlangenlinie an die Bereiche vergeben."""
    dx, dy = math.sqrt(3) * R, 1.5 * R
    alle = [((i + (j % 2) / 2) * dx, j * dy, i, j) for j in range(-9, 10) for i in range(-6, 7)]
    ax, ay = 1, .52; wahl = sorted(alle, key=lambda p: (p[0] * ax) ** 2 + (p[1] * ay) ** 2)[:len(LISTE)]; reihen = {}
    for p in wahl: reihen.setdefault(p[3], []).append(p)
    aus, vor = [], 1
    for j in sorted(reihen, reverse=True): aus += sorted(reihen[j])[::vor]; vor = -vor
    return [(round(x, 3), round(y, 3)) for x, y, _, _ in aus]


def kamera_licht(sz, mitte, hoehe):
    """Feste Kamera, festes Licht."""
    import bpy
    from mathutils import Vector
    e = math.radians(EL); hin = Vector((0, -math.cos(e), math.sin(e))); q = hin.to_track_quat("Z", "Y"); ziel_ = Vector(mitte); w = 3.4
    cam = bpy.data.objects.new("k", bpy.data.cameras.new("k")); sz.collection.objects.link(cam); sz.camera = cam; cam.data.type = "ORTHO"; cam.data.ortho_scale = hoehe; cam.location = ziel_ + hin * 30; cam.rotation_euler = q.to_euler()
    def licht(ri, st, g, farbe):
        l = bpy.data.lights.new("l", "AREA"); l.energy = st * w ** 2; l.size = g * w; l.color = farbe; b_ = bpy.data.objects.new("l", l); sz.collection.objects.link(b_); v = q @ Vector(ri).normalized(); b_.location = ziel_ + v * w * 2.2; b_.rotation_euler = v.to_track_quat("Z", "Y").to_euler()
    licht((-1, 1.2, 1.3), 84, .8, (1, .95, .87)); licht((1.6, .2, 1.2), 20, 1.6, (.84, .88, 1)); licht((.6, 1, -1.4), 26, 1, (1, .8, .95))


def sprite(id, boden, motiv, ziel, leben=None, sicht="-", art=""):
    import teile, leute, bpy
    from teile import T, box, kugel, zyl, rot, platte, stab, person, bluete, blume, gras, baum, text, ring, netz, fertig, kreis
    from mathutils import Matrix, Vector
    teile.leer(); sz = bpy.context.scene; sz.render.threads_mode = "FIXED"; sz.render.threads = 1; Z = random.Random(id)
    wort, gr, dreh, hoch = (motiv.split(",") + ["", "", ""])[:4]; gr = float(gr or 1); hoch = float(hoch or 0)
    def familie():
        person(-.42, .1, 0, 8, "blau", "dblau", li=(-.42, -.1, .62), re=(.36, -.16, .6)); person(.42, .1, 0, -8, "rot", "rot", lang=True, li=(-.36, -.16, .6), re=(.42, -.1, .62)); person(0, -.42, 0, 0, "gelb", "gruen", s=.62)
    def kirsch():
        stab((0, 0, 0), (.05, 0, .9), .15, "dbraun", .1); stab((.05, 0, .8), (-.4, 0, 1.3), .08, "dbraun", .05); stab((.05, 0, .8), (.5, .05, 1.35), .08, "dbraun", .05)
        for x, y, z, r in ((0, 0, 1.75, .55), (-.5, -.05, 1.45, .42), (.55, 0, 1.5, .45), (.2, -.35, 1.4, .36), (-.2, .3, 1.5, .4)): kugel(x, y, z, r, "#ffb3d1" if r > .4 else "#ff9cc4")
        for _ in range(16): w, h = Z.uniform(-2.6, -.5), Z.uniform(1.2, 2.1); bluete(.9 * math.cos(w) * .85, .62 * math.sin(w) - .05, h, .62, "#ffe3ee", "gelb", 5, 80, 0)
    def kalender():
        box(0, 0, .85, 1.35, .22, 1.5, "weiss", .06); box(0, -.02, 1.5, 1.4, .26, .36, "rot", .06); text("31", .82, "schwarz", 0, -.13, .72)
        for k in (-.4, .4): ring(k, -.02, 1.72, .1, .035, "stahl", "x")
    def zahlen():
        for i, (z, f) in enumerate((("1", "rot"), ("2", "gelb"), ("3", "blau"))): text(z, 1.5, f, -.72 + .72 * i, -.1 * i, .55, rz=(-10, 0, 10)[i], d=.16)
    eigen = dict(zahlen=zahlen, familie=familie, kirsch=kirsch, kalender=kalender)
    C = {}
    if leben and not hasattr(leben, id): import insel_stuecke as St; C = St.STUECKE[id]
    if leben and (C == {} or hasattr(St, id)): f, az = getattr(St if C else leben, id), (teile.WORT[wort][1] if wort in teile.WORT else 24)
    elif wort[0] == "*":
        import insel_motive; f, az = eigen.get(wort[1:]) or getattr(insel_motive, wort[1:]), 24
    else: f, az, _, _ = teile.WORT[wort]
    with T(rz=-(float(dreh) if dreh else az)):
        f(); C.get("pk", lambda: 0)()
        if C: leben.waehle_teile(C, teile.STAPEL[-1])
    # Motiv auf den Boden stellen und einpassen
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); pk = []
    for q in sz.objects:
        if q.type in ("MESH", "CURVE", "FONT") and not q.hide_render and "frei" not in q: ev = q.evaluated_get(dg); m = ev.to_mesh(); pk += [q.matrix_world @ v.co for v in m.vertices]; ev.to_mesh_clear()
    lo = [min(p[i] for p in pk) for i in range(3)]; hi = [max(p[i] for p in pk) for i in range(3)]
    gr *= C.get("passung", 1); s = gr * min(2.0 / (hi[0] - lo[0]), 1.9 / (hi[1] - lo[1]), 2.0 / (hi[2] - lo[2])); M = Matrix.Translation((0, .05, hoch + .015)) @ Matrix.Scale(s, 4) @ Matrix.Translation((-(lo[0] + hi[0]) / 2, -(lo[1] + hi[1]) / 2, -lo[2]))
    for q in list(sz.objects): q.matrix_world = M @ q.matrix_world
    breit = (hi[0] - lo[0]) * s / 2
    if leben: leben.zusatz(id, C.get("leuchte", 0))
    # Scholle
    sechs = lambda r: [(r * math.sin(math.radians(60 * i)), r * math.cos(math.radians(60 * i))) for i in range(6)]
    def scheibe(r, z0, z1, f, kante=.05):
        p = sechs(r); v = [(x, y, z0) for x, y in p] + [(x, y, z1) for x, y in p]; return fertig(netz(v, [tuple(range(6)), tuple(range(11, 5, -1))] + [(i, (i + 1) % 6, 6 + (i + 1) % 6, 6 + i)[::-1] for i in range(6)]), f, kante=kante)
    FA = dict(wald=("#3f9d57", "#2f7d46"), fels=("#a3a0ac", "#85828f"), minze=("#a9e3cf", "#7cc7ae"), wiese=("#7fcf62", "#5fae49"), platten=("#b9cdf3", "#92a9d8"), platz=("#eadfcb", "#c9b99c"), strasse=("#8b8c9a", "#6d6e7c"),
              rasen=("#93d86a", "#6db84d"), blumen=("#a5dd72", "#7bbb52"), feld=("#f0cf74", "#cfa94b"), lavendel=("#c3b1f2", "#9d87d6"), sport=("#55c46c", "#3da455"), sand=("#f8dfa2", "#dcbb74"))
    oben, rand = FA[boden]; scheibe(R + .012, -.16, 0, oben, .035); scheibe(R - .01, -.34, -.12, rand, .03); scheibe(R - .03, -.6, -.3, "#8a5a3c", .06)
    prof = [(1.36, -.55), (1.22, -.8), (.9, -1.08), (.5, -1.42), (.2, -1.68)]; k = 11; v = [(r_ * Z.uniform(.86, 1.06) * math.cos(2 * math.pi * (i + (t % 2) / 2) / k), r_ * Z.uniform(.86, 1.06) * math.sin(2 * math.pi * (i + (t % 2) / 2) / k), z + Z.uniform(-.07, .07)) for t, (r_, z) in enumerate(prof) for i in range(k)] + [(Z.uniform(-.1, .1), 0, -1.9)]
    fl = [d for t in range(len(prof) - 1) for i in range(k) for d in (((t * k + i, t * k + (i + 1) % k, (t + 1) * k + (i if t % 2 == 0 else (i + 1) % k)), ((t + 1) * k + i, t * k + ((i + 1) % k if t % 2 == 0 else i), (t + 1) * k + (i + 1) % k)))] + [((len(prof) - 1) * k + i, (len(prof) - 1) * k + (i + 1) % k, len(v) - 1) for i in range(k)]
    fertig(netz(v, fl), "#85573a", glatt=False)  # kantiger Fels
    for i in range(7): w = Z.uniform(3.4, 6.0); q = Z.uniform(.55, 1.0); rot([(0, -.5), (.6, -.3), (.8, .1), (.5, .5), (0, .6)], Z.choice(["#a29fad", "#96694a", "#6f4730"]), q * math.cos(w), q * math.sin(w), -.75 - (1.1 - q) * .7, Z.uniform(-30, 30), Z.uniform(-30, 30), n=6, ecken=True).scale = [Z.uniform(.3, .42)] * 3
    # Bodenmuster
    if boden in ("platten", "platz"):
        for i in range(-3, 4):
            for j in range(-3, 4):
                x, y = (i + (j % 2) / 2) * .62, j * .54
                if abs(x) < 1.12 and abs(y) + abs(x) * .58 < 1.25: box(x, y, .004, .56, .48, .03, "#cfdcfa" if boden == "platten" and (i + j) % 3 else "#dbe6ff" if boden == "platten" else "#f3ead9" if (i + j) % 3 else "#ddcfb4", .02)
    elif boden == "strasse":
        for k in (-1, 1): box(0, k * .93, .008, 1.9, .05, .02, "#e9e9f2", .005)
    elif boden == "sport":
        for i in (-1, 0, 1): box(i * .84, 0, .003, .42, 1.62, .016, "#68d47e", .005)
    elif boden == "feld":
        for i in range(-3, 4): box(0, i * .34, .004, 2.5 - abs(i) * .42 if abs(i) > 1 else 2.45, .13, .03, "#e2ba5a", .012)
    # Beiwerk am Rand, vorn niedrig, damit es das Motiv nicht verdeckt
    def rand_(k, vorn=False):
        for _ in range(60):
            w = Z.uniform(0, 6.28); r = Z.uniform(1.02, 1.24); x, y = r * math.sin(w), r * math.cos(w)
            if (abs(x) < breit + .08 and y > -.75 and not vorn) or (y < -.2 and not vorn) or any(math.hypot(x - p, y - q) < k for p, q in da): continue
            da.append((x, y)); return x, y
    da = []
    def streue(n, k, fn, vorn=True):
        for _ in range(n):
            p = rand_(k, vorn)
            if p: fn(*p)
    tann = lambda x, y: (zyl(x, y, .08, .04, .16, "dbraun"), [rot([(0, 0), (.21 - .05 * i, .0), (.02, .27), (0, .28)], "#2c7a45" if i % 2 else "#358a50", x, y, .13 + .15 * i, n=20) for i in range(3)])
    busch = lambda f: lambda x, y: (kugel(x, y, .09, .15, f), kugel(x + .11, y - .03, .07, .1, f), kugel(x - .1, y, .06, .1, f))
    stein = lambda f: lambda x, y: kugel(x, y, .03, Z.uniform(.07, .13), f, (1.2, 1, .75))
    halme = lambda f: lambda x, y: [stab((x + .03 * i, y, 0), (x + .06 * i, y - .01, Z.uniform(.1, .17)), .016, f, .004) for i in (-1, 0, 1)]
    bl = lambda x, y: (stab((x, y, 0), (x, y, .12), .012, "dgruen"), bluete(x, y, .14, .26, Z.choice(["#ff7fb2", "#ffffff", "#ffd23e", "#ff6a6e", "#b48bff"]), "gelb", 6, 35))
    if boden == "wald": streue(2, .4, tann, False); streue(4, .3, halme("#2c7a45"))
    elif boden == "fels": streue(7, .25, stein("#8f8c9a"))
    elif boden in ("wiese", "rasen"): streue(2, .4, busch("#4aa84e"), False); streue(5, .25, halme("#4f9f3f")); streue(2, .25, bl)
    elif boden == "blumen": streue(9, .22, bl); streue(3, .25, halme("#5da545"))
    elif boden == "minze": streue(2, .4, busch("#5fc3a2"), False); streue(3, .3, bl)
    elif boden in ("platten", "platz"): streue(2, .5, busch("#5cb65a"), False)
    elif boden == "strasse": streue(1, .5, lambda x, y: rot([(0, 0), (.1, 0), (.1, .02), (.06, .03), (.015, .22), (0, .22)], "orange", x, y, n=20), False)
    elif boden == "feld": streue(8, .2, lambda x, y: [(stab((x + .05 * i, y, 0), (x + .06 * i, y, .22), .012, "#d9a53a"), kugel(x + .062 * i, y, .26, .032, "#f7c948", (1, 1, 2))) for i in (-1, 0, 1)])
    elif boden == "lavendel": streue(9, .2, lambda x, y: [(stab((x + .05 * i, y, 0), (x + .07 * i, y, .12), .011, "gruen"), kugel(x + .075 * i, y, .19, .035, "#8f5bea", (1, 1, 2.1))) for i in (-1, 0, 1)])
    elif boden == "sport": streue(4, .3, halme("#3da455"))
    elif boden == "sand": streue(5, .3, stein("#f2efe6")); streue(1, .5, lambda x, y: (ring(x, y, .03, .07, .03, "#ff8a5c")), True)
    kamera_licht(sz, (0, 0, MITTE), H)
    if art == "netz": return leben.netze(sz, C, M, ziel)
    if leben and leben.LICHT: nur_lampen(sz, C)
    if art == "kugel": sz.cycles.samples = o.proben; return leben.kugelbilder(sz, C, ziel.rsplit("_", 1)[0] + "_netz.json", ziel, leben.LICHT)
    if leben: # nur die Gruppen dieser Ebene, der Rest fehlt ganz, sonst blieben an Schnittstellen schwarze Flecken
        w = set(sicht.strip("-").split()); schatten, frei = set(C.get("S", "").split()), set((C.get("H") or leben.VERDECKT.get(id, "")).split())
        for q in sz.objects:
            if q.type not in ("MESH", "CURVE", "FONT"): continue
            g = q.get("g")
            if sicht[0] == "-" and g in schatten: q.location.z += C.get("hoch", 0)
            if g == "weg": q.hide_render = True
            elif (g in w) == (sicht[0] == "-"):
                if sicht[0] == "-" and g not in schatten or sicht[0] != "-" and not w & (schatten | frei): q.hide_render = True
                elif sicht[0] != "-" and w & frei and "frei" not in q and g not in C.get("durch", "").split(): q.is_holdout = True
                elif sicht[0] != "-" and g is not None: q.hide_render = True
                else: q.visible_camera = False
        if ziel.endswith("_t.png"): punkte_(sz, ziel[:-6] + ".json")
    r = sz.render; r.filepath = ziel; r.resolution_x = o.px; r.resolution_y = round(o.px * H / B); sz.cycles.samples = o.proben; bpy.ops.render.render(write_still=True)


if o.probe: b_, *l_ = o.probe.split(); LISTE = [(b_, *e.split("=")) for e in l_]
def punkte_(sz, datei):
    """Gemerkte Punkte in Bildpunkten (384 breit) und ob die Kamera sie sieht (Strahlen und Tropfen verdecken nicht)."""
    import bpy
    from bpy_extras.object_utils import world_to_camera_view as sehe
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); hin = sz.camera.matrix_world.to_quaternion() @ __import__("mathutils").Vector((0, 0, 1)); aus = {}; sz.render.resolution_x, sz.render.resolution_y = 384, round(384 * H / B)
    for q in sz.objects:
        if "p" not in q: continue
        p = q.matrix_world.translation; v = sehe(sz, sz.camera, p); frei, von = 1, p + hin * .02
        for _ in range(40):
            t, ort, _n, _i, ob, _m = sz.ray_cast(dg, von, hin)
            if not t: break
            if ob.get("g") not in ("strahl", "tropfen"): frei = 0; break
            von = ort + hin * .004
        aus[q["p"]] = [round(v.x * 384, 1), round((1 - v.y) * 535, 1), frei]
    json.dump(aus, open(datei, "w"))


def nur_lampen(sz, C={}):
    """Nachtbild: Himmel und feste Lichter aus, nur Lampen und Leuchtendes."""
    import bpy
    sz.world.node_tree.nodes["Background"].inputs[1].default_value = 0
    for q in list(sz.objects):
        if q.type == "LIGHT" and q.data.type == "AREA": bpy.data.objects.remove(q)
    from werkzeug import lin
    for m in bpy.data.materials:
        b = m.node_tree.nodes["Principled BSDF"].inputs; b["Emission Strength"].default_value = 1.6 if m.name.startswith("leucht:") else .13 if m.name == "wasser" else .3 if m.name.startswith("#c9ecff") else 0
        if m.name in C.get("glueh", {}): b["Emission Strength"].default_value = C.get("staerke", 1.1); b["Emission Color"].default_value = lin(C["glueh"][m.name]) if C["glueh"][m.name] else b["Base Color"].default_value


PUFF = [[(0, 0, .42), (.42, -.08, .32), (-.42, -.06, .34), (.16, .3, .32), (-.2, .24, .28)], [(0, 0, .4), (.4, .02, .34), (-.36, -.1, .28), (-.08, .28, .34)], [(0, -.02, .38), (.36, -.1, .28), (-.4, 0, .33), (.1, .26, .33), (.62, -.16, .2)]]  # drei Wölkchen


def figur_(id, ziel, leben):
    """Bewohner, doppelt so fein wie die Schollen, 1,3 x 1,5 Einheiten, Füße 0,12 über dem unteren Rand."""
    import teile, bpy
    from mathutils import Vector
    teile.leer(); sz = bpy.context.scene; sz.render.threads_mode = "FIXED"; sz.render.threads = 1
    with teile.T(s=.52): leben.bewohner(id[4:]) if id[:4] != "puff" else [teile.kugel(x, 0, z + 1.2, g, "leucht:#ffffff") for x, z, g in PUFF[int(id[4])]]
    if id[:4] == "puff": bpy.data.materials["leucht:#ffffff"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .14
    kamera_licht(sz, (0, 0, .6), 1.5); r = sz.render; r.filepath = ziel; r.resolution_x, r.resolution_y = 300, 346; sz.cycles.samples = o.proben; bpy.ops.render.render(write_still=True)


W = [l for l in LISTE if not o.nur or l[1] in o.nur.split(",")]
if o.webp:
    from PIL import Image
    ziel = os.path.join(APP, "insel", VER); os.makedirs(ziel, exist_ok=True)
    for _, id, _ in LISTE: Image.open(f"{o.ziel}/{id}.png").save(f"{ziel}/{id}.webp", quality=84, alpha_quality=90, method=6)
    tief = [b for b, l in BEREICHE for _ in l.split()]
    open(os.path.join(APP, "insel.js"), "w", encoding="utf-8").write("// Erzeugt von build/insel.py\nwindow.INSEL=" + json.dumps({"ver": VER, "r": R, "el": EL, "b": B, "h": H, "mitte": MITTE, "platz": {id: [x, y] for (_, id, _), (x, y) in zip(LISTE, raster())}}, separators=(",", ":")) + ";\n")
    print(len(LISTE), "Schollen", sum(os.path.getsize(f) for f in glob.glob(ziel + "/*.webp")) // 1024, "KB")
elif o.teil is None:
    os.makedirs(o.ziel, exist_ok=True); ps = [subprocess.Popen([sys.executable] + sys.argv + ["--teil", str(i)], stdout=open(f"/tmp/insel{i}.log", "w"), stderr=subprocess.STDOUT) for i in range(4)]; [p.wait() for p in ps]
    for i in range(4): print("".join(l for l in open(f"/tmp/insel{i}.log") if l.startswith("!")), end="")
else:
    import teile, leute, essen, verkehr
    for f in sorted(glob.glob(os.path.dirname(teile.__file__) + "/w_*.py")): importlib.import_module(os.path.basename(f)[:-3])
    for boden, id, motiv in W[o.teil::4]:
        if o.leben: break
        try: sprite(id, boden, motiv, f"{o.ziel}/{id}.png")
        except Exception as e: print("!", id, n if o.leben else "", repr(e)[:200], traceback.format_exc().splitlines()[-3:], flush=True)
    if o.leben:
        import insel_leben as L_
        nur = o.nur.split(",") if o.nur else ["leute"]; auf = []; ORT_ = {id: (boden, motiv) for boden, id, motiv in LISTE}
        import insel_stuecke as St
        def ebenen(id): # Grundbild plus ein Bild je Teil
            if id in L_.EBENEN: return L_.EBENEN[id]
            C = St.STUECKE[id]; n = [t for t, _ in C.get("teile", []) if t != "weg"] + St.EIGEN.get(id, []); return dict(t="-" + " ".join(n), **{t: t for t in n if t not in C.get("netze", "").split()})
        for id in dict.fromkeys(list(L_.EBENEN) + list(St.STUECKE)):
            if o.nur and id not in nur: continue
            e = ebenen(id); auf += [(id, n, w, 0, 0) for n, w in e.items()] + [(id, f"n{i:02d}", e["t"], i / L_.NACHT.get(id, 1), 1) for i in range(L_.NACHT.get(id, 1))]
            if id not in L_.EBENEN:
                auf += [(id, "l_" + n, n, 0, 1) for n in St.STUECKE[id].get("S", "").split() if n not in St.STUECKE[id].get("netze", "").split()]
                if "netze" in St.STUECKE[id]: auf.insert(0, (id, "netz", "", 0, 3)); auf += [(id, "kt", "", 0, 4), (id, "kn", "", 0, 5)]
        if "leute" in nur: auf += [("wer_" + id, f"{i:02d}", "", i / L_.WINKEN, 2) for id in L_.LEUTE for i in range(L_.WINKEN)] + [(f"puff{i}", "", "", 0, 2) for i in range(3)]
        for id, n, sicht, L_.P, art in auf[o.teil::4]:
            ziel = f"{o.ziel}/{id}_{n}.{'json' if art == 3 else 'png'}"; L_.LICHT = art in (1, 5)
            if os.path.exists(ziel) or art > 3 and os.path.exists(ziel[:-4] + "00.png"): continue
            for _ in range(600):  # Kugelbilder brauchen das Netz, das vielleicht noch entsteht
                if art < 4 or os.path.exists(f"{o.ziel}/{id}_netz.json"): break
                time.sleep(.5)
            if art > 3: time.sleep(1); ziel = ziel[:-4]
            try: figur_(id, ziel, L_) if art == 2 else sprite(id, *ORT_[id], ziel, L_, sicht, {3: "netz", 4: "kugel", 5: "kugel"}.get(art, ""))
            except Exception as e: print("!", id, n if o.leben else "", repr(e)[:200], traceback.format_exc().splitlines()[-3:], flush=True)
