"""Bausteine für eigene 3D-Symbole (Blender als Python-Modul: pip install bpy).

Maße grob in einem Würfel von -1 bis 1, z zeigt nach oben, die Vorderseite nach -y. Die Kamera sieht von vorn rechts oben
und passt den Ausschnitt selbst an. Farben: Namen aus F oder "#rrggbb"; Zusätze: "glas", "wasser", "leucht:#rrggbb", "metall".
"""
import math, bpy
from contextlib import contextmanager
from mathutils import Matrix, Vector, Euler

F = dict(rot="#f0343c", orange="#ff8a1f", gelb="#ffc928", gruen="#3cc25c", dgruen="#1f8f4a", tuerkis="#22c3c0", blau="#2f8bff", hblau="#8fd0ff", dblau="#2456c8",
         lila="#8f5bea", rosa="#ff7fb2", braun="#a5673f", dbraun="#6d432c", holz="#d99a5b", hholz="#efc48c", weiss="#e6e4ee", creme="#fff0d6", grau="#b4b2be", hgrau="#c6c4d0",
         dgrau="#6b6877", schwarz="#33303d", haut="#ffc83d", stahl="#c9ced9", gold="#f7b733", erde="#7a4a2e", beton="#a9a7b0", ziegel="#d4583c")
MAT, STAPEL = {}, [Matrix()]


def lin(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c] + [1]


def mat(f):
    if f in MAT: return MAT[f]
    m = bpy.data.materials.new(f); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"].inputs
    b["Roughness"].default_value = .38
    if f.startswith("bild:"):
        t = m.node_tree.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(f[5:]); m.node_tree.links.new(t.outputs["Color"], b["Base Color"])
    elif f == "klar":
        b["Base Color"].default_value = lin("#d8f0ff"); b["Alpha"].default_value = .1; b["Roughness"].default_value = .05
    elif f == "eis":
        b["Base Color"].default_value = lin("#a8dcf8"); b["Alpha"].default_value = .45; b["Roughness"].default_value = .12; b["Emission Color"].default_value = lin("#8fd0ff"); b["Emission Strength"].default_value = .35
    elif f == "strahl":
        b["Base Color"].default_value = lin("#ffd84a"); b["Alpha"].default_value = .4; b["Emission Color"].default_value = lin("#ffcf30"); b["Emission Strength"].default_value = .7
    elif f == "glas":
        b["Base Color"].default_value = lin("#bfe6ff"); b["Alpha"].default_value = .32; b["Roughness"].default_value = .08
    elif f == "wasser":
        b["Base Color"].default_value = lin("#3fb0ff"); b["Roughness"].default_value = .12; b["Emission Color"].default_value = lin("#2f9bff"); b["Emission Strength"].default_value = .25
    elif f == "metall":
        b["Base Color"].default_value = lin("#d3d7e2"); b["Metallic"].default_value = .55; b["Roughness"].default_value = .3
    elif f.startswith("leucht:"):
        h = F.get(f[7:], f[7:]); b["Base Color"].default_value = lin(h); b["Emission Color"].default_value = lin(h); b["Emission Strength"].default_value = .9
    else: b["Base Color"].default_value = lin(F.get(f, f))
    MAT[f] = m
    return m


@contextmanager
def T(x=0, y=0, z=0, rx=0, ry=0, rz=0, s=1):
    """Alles im Block verschieben, drehen (Grad), skalieren."""
    s = s if isinstance(s, tuple) else (s, s, s)
    STAPEL.append(STAPEL[-1] @ Matrix.LocRotScale(Vector((x, y, z)), Euler([math.radians(a) for a in (rx, ry, rz)]), Vector(s)))
    try: yield
    finally: STAPEL.pop()

GRAU = [None]
@contextmanager
def blass(farbe=True):
    """Alles im Block in Grau: für Beiwerk, damit der gemeinte Teil heraussticht."""
    alt, GRAU[0] = GRAU[0], farbe
    try: yield
    finally: GRAU[0] = alt


def fertig(o, f, lok=Matrix(), glatt=True, kante=0, seg=3):
    o.matrix_world = STAPEL[-1] @ lok
    if GRAU[0] and f not in ("glas", "klar", "eis"):
        h = F.get(f.split(":")[-1], f if f[0] == "#" else "#c9ced9"); l = sum(int(h[i:i + 2], 16) * k for i, k in ((1, .3), (3, .59), (5, .11))) / 255
        g = int(105 + 78 * l); f = "#%02x%02x%02x" % (g, g, min(255, g + 7))
    o.data.materials.append(mat(f))
    if kante:
        m = o.modifiers.new("b", "BEVEL"); m.width = kante; m.segments = seg; m.limit_method = "ANGLE"; m.angle_limit = math.radians(40)
    if glatt and o.type == "MESH":
        for p in o.data.polygons: p.use_smooth = True
        if kante: o.modifiers.new("n", "WEIGHTED_NORMAL")
    return o


def netz(v, fl):
    m = bpy.data.meshes.new("m"); m.from_pydata(v, [], fl); m.update(); m.validate()
    o = bpy.data.objects.new("o", m); bpy.context.collection.objects.link(o); return o


def loch(o, schnitt):
    """Schneidet den Körper schnitt aus o heraus; schnitt wird nicht gerendert."""
    m = o.modifiers.new("loch", "BOOLEAN"); m.operation = "DIFFERENCE"; m.solver = "EXACT"; m.object = schnitt; schnitt.hide_render = True
    return o


def dreh(rx=0, ry=0, rz=0): return Euler([math.radians(a) for a in (rx, ry, rz)]).to_matrix().to_4x4()


ZAEHL = [0]
def box(x, y, z, a, b, c, f, r=.05, rx=0, ry=0, rz=0):
    """Quader: Mitte und Kantenlängen."""
    ZAEHL[0] += 1; e = .0025 * (ZAEHL[0] % 7)  # nie zwei Flächen genau aufeinander, sonst schwarze Flecken
    a, b, c = a / 2 + e, b / 2 + e, c / 2 + e
    v = [(i * a, j * b, k * c) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]
    o = netz(v, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
    return fertig(o, f, Matrix.Translation((x, y, z)) @ dreh(rx, ry, rz), kante=min(r, a * .95, b * .95, c * .95))


def rund(p, n=8):
    """Profil zu einer runden Kurve verfeinern (Catmull-Rom)."""
    q = [p[0]] + p + [p[-1]]; e = []
    for a, b, c, d in zip(q, q[1:], q[2:], q[3:]):
        for i in range(n): t = i / n; e.append(tuple(max(0, .5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3)) if k == 0 else .5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)))
    e = [e[0]] + [x for x in e[1:] if x[0] > 1e-4]
    return e + [p[-1]]


def rot(profil, f, x=0, y=0, z=0, rx=0, ry=0, rz=0, n=48, kante=0, ecken=False):
    """Drehkörper um z aus [(Radius, Höhe), …]; Radius 0 schließt."""
    v, fl, ringe = [], [], []
    for r, h in profil:
        if r <= 1e-5: ringe.append([len(v)]); v.append((0, 0, h))
        else:
            ringe.append(list(range(len(v), len(v) + n)))
            v += [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), h) for i in range(n)]
    for p, q in zip(ringe, ringe[1:]):
        for i in range(n):
            j = (i + 1) % n
            if len(p) == 1 and len(q) > 1: fl.append((p[0], q[j], q[i]))
            elif len(q) == 1 and len(p) > 1: fl.append((p[i], p[j], q[0]))
            elif len(p) > 1: fl.append((p[i], p[j], q[j], q[i]))
    return fertig(netz(v, fl), f, Matrix.Translation((x, y, z)) @ dreh(rx, ry, rz), kante=kante, glatt=not ecken)


ACHSE = {"z": (0, 0, 0), "y": (90, 0, 0), "x": (0, 90, 0)}
def zyl(x, y, z, r, h, f, ax="z", r2=None, b=.03, n=48, rx=0, ry=0, rz=0):
    """Zylinder oder Kegelstumpf (r2 = Radius am oberen Ende), Mitte im Punkt, Achse x, y oder z."""
    r2 = r if r2 is None else r2; b = min(b, h * .45, max(r, r2) * .6); h /= 2
    b1, b2 = min(b, r * .9), min(b, r2 * .9)
    bo = lambda R, zz, k, bb: [(R - bb + bb * math.sin(t), zz + k * (-bb + bb * math.cos(t))) for t in [math.pi / 2 * i / 4 for i in range(5)]]
    p = [(0, -h)] + bo(r, -h, -1, b1) + bo(r2, h, 1, b2)[::-1] + [(0, h)]
    a = ACHSE[ax]
    return rot(p, f, x, y, z, a[0] + rx, a[1] + ry, a[2] + rz, n=n)


def kugel(x, y, z, r, f, s=(1, 1, 1), rx=0, ry=0, rz=0):
    p = [(math.sin(math.pi * i / 20), -math.cos(math.pi * i / 20)) for i in range(21)]
    p[0], p[-1] = (0, -1), (0, 1)
    with T(x, y, z, rx, ry, rz, tuple(r * k for k in s)): return rot(p, f)


def ring(x, y, z, R, r, f, ax="z", von=0, bis=360, rx=0, ry=0, rz=0):
    """Reifen oder Bogen (Grad)."""
    n = 40; zu = bis - von >= 360; a = ACHSE[ax]
    p = [(R * math.cos(math.radians(von + (bis - von) * i / n)), R * math.sin(math.radians(von + (bis - von) * i / n)), 0) for i in range(n + (not zu))]
    with T(x, y, z, a[0] + rx, a[1] + ry, a[2] + rz): return rohr(p, r, f, zu)


def rohr(p, r, f, zu=False, weich=False, spitz=False):
    """Schlauch durch die Punkte; weich = runde Kurve."""
    c = bpy.data.curves.new("c", "CURVE"); c.dimensions = "3D"; c.bevel_depth = r; c.bevel_resolution = 5; c.use_fill_caps = True; c.resolution_u = 14
    if weich:
        s = c.splines.new("BEZIER"); s.bezier_points.add(len(p) - 1)
        for q, k in zip(p, s.bezier_points): k.co = q; k.handle_left_type = k.handle_right_type = "AUTO"
    else:
        s = c.splines.new("POLY"); s.points.add(len(p) - 1)
        for q, k in zip(p, s.points): k.co = (*q, 1)
    if spitz:
        pk = s.bezier_points if weich else s.points
        for i, k in enumerate(pk): k.radius = 1 - .93 * i / (len(pk) - 1)
    s.use_cyclic_u = zu
    o = bpy.data.objects.new("r", c); bpy.context.collection.objects.link(o)
    return fertig(o, f)


def stab(p, q, r, f, r2=None):
    """Runder Stab mit Kugelenden von p nach q."""
    p, q = Vector(p), Vector(q); d = q - p; r2 = r if r2 is None else r2
    k = [math.pi / 2 * i / 6 for i in range(7)]; L = d.length
    prof = [(r * math.sin(t), -r * math.cos(t)) for t in k] + [(r2 * math.cos(t), L + r2 * math.sin(t)) for t in k]
    prof[0], prof[-1] = (0, -r), (0, L + r2)
    o = rot(prof, f, n=24)
    o.matrix_world = STAPEL[-1] @ Matrix.Translation(p) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4()
    return o


def platte(p, d, f, x=0, y=0, z=0, rx=90, ry=0, rz=0, r=.03):
    """Umriss [(x, z), …] mit Dicke d. Standard: steht aufrecht, zeigt nach vorn."""
    n = len(p); fl = sum(p[i][0] * p[(i + 1) % n][1] - p[(i + 1) % n][0] * p[i][1] for i in range(n))
    if fl < 0: p = p[::-1]
    v = [(a, b, -d / 2) for a, b in p] + [(a, b, d / 2) for a, b in p]
    o = netz(v, [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)])
    return fertig(o, f, Matrix.Translation((x, y, z)) @ dreh(rx, ry, rz), kante=min(r, d * .45))


def kreis(r, n=40, x=0, z=0, von=0, bis=360):
    return [(x + r * math.cos(math.radians(von + (bis - von) * i / n)), z + r * math.sin(math.radians(von + (bis - von) * i / n))) for i in range(n + (bis - von < 360))]


def bildflaeche(pfad, x, y, z, b, h, welle=0, n=24):
    """Aufrechte Bildfläche (Flagge), leicht gewellt."""
    v = [(x + b * (i / n - .5), y + welle * math.sin(i / n * 7), z + h * (j / 6 - .5)) for j in range(7) for i in range(n + 1)]; k = n + 1
    fl = [(j * k + i, j * k + i + 1, (j + 1) * k + i + 1, (j + 1) * k + i) for j in range(6) for i in range(n)]
    o = netz(v, fl); uv = o.data.uv_layers.new().data
    for p in o.data.polygons:
        for li in p.loop_indices: q = o.data.loops[li].vertex_index; uv[li].uv = (q % k / n, q // k / 6)
    return fertig(o, "bild:" + pfad)


def text(s, g, f, x=0, y=0, z=0, rx=90, ry=0, rz=0, d=.03):
    c = bpy.data.curves.new("t", "FONT"); c.body = s; c.size = g; c.extrude = d; c.align_x = c.align_y = "CENTER"; c.offset = g * .02 if g > .3 else 0
    o = bpy.data.objects.new("t", c); bpy.context.collection.objects.link(o)
    return fertig(o, f, Matrix.Translation((x, y, z)) @ dreh(rx, ry, rz))


def pfeil(p, q, f="rot", r=.05, k=.17):
    """Pfeil von p nach q."""
    p, q = Vector(p), Vector(q); d = (q - p).normalized()
    stab(p, q - d * k * 1.3, r, f)
    o = rot([(0, 0), (k * .85, .0), (k, .03), (.02, k * 1.6), (0, k * 1.62)], f)
    o.matrix_world = STAPEL[-1] @ Matrix.Translation(q - d * k * 1.6) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4()


def bild(datei, az=28, el=20, proben=28, px=512, rand=1.06, persp=0):
    """Kamera einpassen und rendern."""
    sz = bpy.context.scene; bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    a, e = math.radians(az), math.radians(el)
    hin = Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)))
    q = hin.to_track_quat("Z", "Y"); inv = q.inverted(); pk = []
    for o in sz.objects:
        if o.type in ("MESH", "CURVE", "FONT"):
            ev = o.evaluated_get(dg); m = ev.to_mesh()
            pk += [inv @ (o.matrix_world @ v.co) for v in m.vertices]; ev.to_mesh_clear()
    lo = [min(p[i] for p in pk) for i in range(3)]; hi = [max(p[i] for p in pk) for i in range(3)]
    mitte = q @ Vector([(lo[i] + hi[i]) / 2 for i in range(3)]); weite = max(hi[0] - lo[0], hi[1] - lo[1]) * rand
    cam = bpy.data.objects.new("k", bpy.data.cameras.new("k")); sz.collection.objects.link(cam); sz.camera = cam
    cam.data.type = "ORTHO"; cam.data.ortho_scale = weite; cam.location = mitte + hin * 30; cam.rotation_euler = q.to_euler()
    def licht(ri, staerke, gr, farbe):
        l = bpy.data.lights.new("l", "AREA"); l.energy = staerke * weite ** 2; l.size = gr * weite; l.color = farbe
        o = bpy.data.objects.new("l", l); sz.collection.objects.link(o); v = q @ Vector(ri).normalized()
        o.location = mitte + v * weite * 2.2; o.rotation_euler = v.to_track_quat("Z", "Y").to_euler()
    licht((-1, 1.3, 1.6), 80, 1.3, (1, .97, .92)); licht((1.6, .2, 1.2), 22, 1.6, (.86, .88, 1)); licht((.6, 1, -1.4), 30, 1, (1, .8, .95))
    sz.render.filepath = datei; sz.render.resolution_x = sz.render.resolution_y = px; sz.cycles.samples = proben
    bpy.ops.render.render(write_still=True)


def leer():
    bpy.ops.wm.read_factory_settings(use_empty=True); MAT.clear(); STAPEL[:] = [Matrix()]; GRAU[0] = None
    sz = bpy.context.scene; r = sz.render; r.engine = "CYCLES"; r.film_transparent = True
    r.image_settings.file_format = "PNG"; r.image_settings.color_mode = "RGBA"
    sz.cycles.use_denoising = True; sz.cycles.denoising_prefilter = "FAST"; sz.cycles.denoising_quality = "BALANCED"; sz.cycles.max_bounces = 5; sz.view_settings.view_transform = "Standard"
    w = bpy.data.worlds.new("w"); sz.world = w; w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (.82, .82, 1, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .5
