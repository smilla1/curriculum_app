"""Bewegte Inselstücke, in Ebenen zerlegt: Teile, die sich bewegen, werden einzeln gerendert, leben.js bewegt sie mit voller Bildrate.
gruppe() benennt Teile, pkt() merkt Punkte für leben.js. P = Stelle in der Schleife (0 bis 1), LICHT = Bild nur mit den Lampen der Nacht.
Gerendert über insel.py ORDNER --leben, gepackt über leben_packen.py."""
import math, bpy, contextlib
from teile import *
from leute import *
from w_y5tiere import kopf_t, blatt_

P, LICHT, MOTIV = 0, False, [None]
# id: {Bild: sichtbare Gruppen}. "-a b" = alles außer a und b, "n" = Licht der Nacht (Zahl = Bilder je Runde)
EBENEN = dict(wohnung=dict(t="-lf", lf="lf"), innenstadt=dict(t="-tropfen", tropfen="tropfen"), schiff=dict(t="-"),
              spiele=dict(t="-speichen g0 g1 g2 g3", speichen="speichen", g0="g0", g1="g1", g2="g2", g3="g3", ring="ring", vorn="vorn"),
              tiere=dict(t="-kopf auge lid kiefer arm", kopf="kopf auge", kopfzu="kopf lid", kiefer="kiefer", arm="arm"))
VERDECKT = dict(tiere="arm")  # Verdecktes ausschneiden, wie H in insel_stuecke
NACHT = dict(wohnung=1, innenstadt=1, schiff=36, spiele=1, tiere=1)
LEUTE, WINKEN = ("mutter", "opa", "oma", "matrose", "maedchen", "junge", "mann", "aerztin", "koch", "sportlerin"), 24
w2 = lambda n=1, v=0: math.sin(2 * math.pi * (P * n + v))


@contextlib.contextmanager
def gruppe(name):
    vor = set(bpy.data.objects); yield
    for q in set(bpy.data.objects) - vor:
        if "g" not in q: q["g"] = name


def waehle_teile(C, M):
    """Teile nach Lage und Material benennen, Lampen setzen."""
    from types import SimpleNamespace as N; bpy.context.view_layer.update(); inv = M.inverted()
    for q in list(bpy.data.objects):
        if q.type not in ("MESH", "CURVE", "FONT") or "g" in q or q.hide_render or not q.data.materials: continue
        e = [inv @ q.matrix_world @ Vector(b) for b in q.bound_box]; lo, hi = ([f(p[k] for p in e) for k in range(3)] for f in (min, max)); o = N(x=(lo[0] + hi[0]) / 2, y=(lo[1] + hi[1]) / 2, z=(lo[2] + hi[2]) / 2, m=q.data.materials[0].name, g=max(hi[k] - lo[k] for k in range(3)))
        for n, f in C.get("teile", []):
            if f and f(o): q["g"] = n; break
        if C.get("maske") and q.get("g") not in ("weg", *C["netze"].split()) and C["maske"](o): q["maske"] = 1
    if C.get("fenster"):  # nachts leuchtende Kopien der Scheiben, ein Hauch vor dem Original
        wahl, f = C["fenster"]; from werkzeug import mat
        for q in list(bpy.data.objects):
            if q.type != "MESH" or not q.data.materials or not wahl(q.data.materials[0].name): continue
            k = q.copy(); k.data = q.data.copy(); k.data.materials.clear(); k.data.materials.append(mat("leucht:" + f)); k["g"] = "lf"; k["frei"] = 1; bpy.context.collection.objects.link(k); k.matrix_world = Matrix.Translation((0, -.008, .006)) @ q.matrix_world
    MOTIV[0] = M.copy()
    for o in bpy.data.objects: o["motiv"] = 1
    for x, y, z, w, f in C.get("li", []): punkt(x, y, z, w * 2.4, f)


def netze(sz, C, M, datei):
    """Teile als Dreiecksnetze sichern, Punkte im Maß des Motivs. Je Punkt: Ort, Normale, Material, Gewicht zum Verformen, Verdeckung (Schatten in Ecken)."""
    import json
    import numpy as np
    from mathutils.bvhtree import BVHTree
    A = M @ MOTIV[0]; inv = A.inverted(); mats, aus, roh = [], {}, {}
    def fest(o):
        """Ausgewertetes Netz, Naht verschweißt, Flächen nach außen gedreht."""
        import bmesh
        bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); me.transform(inv @ o.matrix_world); b = bmesh.new(); b.from_mesh(me); bmesh.ops.remove_doubles(b, verts=b.verts, dist=1e-4); bmesh.ops.recalc_face_normals(b, faces=b.faces); bmesh.ops.triangulate(b, faces=b.faces); b.to_mesh(me); b.free(); return me
    def weniger(me, ziel):
        if len(me.polygons) > ziel * 1.1:
            t = bpy.data.objects.new("t", me); sz.collection.objects.link(t); d = t.modifiers.new("d", "DECIMATE"); d.ratio = ziel / len(me.polygons); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(t)
        me.calc_loop_triangles(); return me
    liste = C["netze"].split() + (["maske"] if C.get("maske") else [])
    for n in liste:
        P_, N_, X_ = [], [], []; da = [o for o in sz.objects if o.type in ("MESH", "CURVE", "FONT") and (o.get("maske") == 1 if n == "maske" else o.get("g") == n) and not o.hide_render]
        erde = n == "erde"; roh_ = [fest(o) for o in da]; zahlen = [len(m.polygons) for m in roh_]; voll = C.get("fein", 3200); voll = voll.get(n, 3200) if isinstance(voll, dict) else voll; soll = [min(z, max(700, voll // 3)) for z in zahlen]; eng = min(1, (900 if n == "maske" else 700 if n == "blase" else voll) / max(1, sum(soll)))  # Budget je Teil
        for o, me, zahl, ziel in zip(da, roh_, zahlen, soll):
            f = o.data.materials[0].name; me = weniger(me, (900 if zahl > 700 and f[0] == "#" else zahl) if erde else ziel if zahl < 61 else max(60, ziel * eng))
            if f not in mats and n != "maske": mats.append(f)
            m = mats.index(f) if n != "maske" else 0; cn = me.corner_normals; v = me.vertices
            for t in me.loop_triangles:
                for k, l in zip(t.vertices, t.loops): P_.append(v[k].co[:]); N_.append(cn[l].vector.normalized()[:]); X_.append(m)
        roh[n] = [np.array(a) for a in (P_, N_, X_)]
        if erde: m = (roh[n][0].min(0) + roh[n][0].max(0)) / 2; d = roh[n][0] - m; roh[n][1] = d / np.linalg.norm(d, axis=1)[:, None]
    frei = {o["g"] for o in sz.objects if "frei" in o and "g" in o}; baum_ = lambda l: BVHTree.FromPolygons([tuple(p) for n in l for p in roh[n][0]], [(i, i + 1, i + 2) for i in range(0, sum(len(roh[n][0]) for n in l), 3)])
    alle = baum_([n for n in liste if n != "maske" and n not in frei] or [liste[0]])  # Zusatzteile liegen alle im Ursprung und verdecken einander nicht
    R = random_dirs(24)
    for n in liste:
        P_, N_, X_ = roh[n]; key = np.concatenate([np.round(P_, 4), np.round(N_, 2), X_[:, None]], 1); _, i, j = np.unique(key, axis=0, return_index=True, return_inverse=True); P_, N_, X_ = P_[i], N_[i], X_[i]; ao = np.ones(len(P_))
        if n not in ("maske", "erde"):
            um_ = baum_([n]) if n in frei else alle
            for a, (p, q) in enumerate(zip(P_, N_)):
                p, q = Vector(p), Vector(q); treffer = 0
                for d in R:
                    d = d if d.dot(q) > 0 else -d; h = um_.ray_cast(p + q * .012, d, .7); treffer += d.dot(q) * (1 - h[3] / .7) if h[0] else 0
                ao[a] = max(C.get("ecken", 0), 1 - min(1, treffer / 12))
        g = C.get("gew", {}).get(n); w = np.array([g(*p) if g else 0 for p in P_]); aus[n] = dict(p=P_.round(5).tolist(), n=N_.round(3).tolist(), m=X_.tolist(), w=w.round(4).tolist(), a=ao.round(3).tolist(), i=np.asarray(j).reshape(-1).tolist())
    orte = {}
    for n in C["netze"].split():
        for m in set(aus[n]["m"]): orte.setdefault(m, (0, -.4, .9) if any(o.get("g") == n and "frei" in o for o in sz.objects) else (A @ Vector((np.array(aus[n]["p"]).min(0) + np.array(aus[n]["p"]).max(0)) / 2))[:])
    json.dump(dict(A=[list(z) for z in A][:3], mats=mats, orte=[orte[k] for k in range(len(mats))], netze=aus), open(datei, "w"))


def random_dirs(n):
    return [Vector((math.sqrt(1 - z * z) * math.cos(a), math.sqrt(1 - z * z) * math.sin(a), z)) for z, a in ((1 - 2 * (i + .5) / n, 2.39996 * i) for i in range(n))]


def kugelbilder(sz, C, datei, ziel, nacht):
    """Je Material eine Kugel an der Stelle des Teils: ihr Bild sagt, wie hell und bunt jede Richtung aussieht."""
    import json
    bpy.context.view_layer.update(); N = json.load(open(datei)); weg = set(C["netze"].split()); hin = sz.camera.matrix_world.to_quaternion() @ Vector((0, 0, 1)); r = sz.render; r.resolution_x = r.resolution_y = 96; rad = .28
    for q in sz.objects:
        if q.type in ("MESH", "CURVE", "FONT"):
            q.visible_camera = False
            if "motiv" in q: q.hide_render = True  # nur Boden und Himmel spiegeln und werfen Licht zurück
    STAPEL[:] = [Matrix()]
    for f in C.get("matt", ()):  # ohne Glanzlicht
        from werkzeug import mat
        b = mat(f).node_tree.nodes["Principled BSDF"].inputs; b["Roughness"].default_value = 1; b["Specular IOR Level"].default_value = 0
    for k, (f, ort) in enumerate(zip(N["mats"], N["orte"])):
        ort = Vector((ort[0], ort[1], max(ort[2], .7))); b = kugel(*ort, rad, f); sz.camera.location = ort + hin * 30; sz.camera.data.ortho_scale = rad * 2; r.filepath = f"{ziel}{k:02d}.png"; bpy.ops.render.render(write_still=True); bpy.data.objects.remove(b)


def pkt(name, x, y, z):
    q = bpy.data.objects.new("pkt", None); bpy.context.collection.objects.link(q); q["p"] = name; q.matrix_world = STAPEL[-1] @ Matrix.Translation((x, y, z))


def punkt(x, y, z, watt=8, f=(1, .72, .35), r=.12):
    """Lampe, leuchtet nur im Nachtbild."""
    if not LICHT: return
    l = bpy.data.lights.new("p", "POINT"); l.energy = watt; l.color = f; l.shadow_soft_size = r; o = bpy.data.objects.new("p", l); bpy.context.collection.objects.link(o); o.matrix_world = STAPEL[-1] @ Matrix.Translation((x, y, z))


def wohnung():
    pkt("rauch", .45, .35, 2.1)
    haus(glas="hblau")
    for k in (-.52, .52): punkt(k, -.95, .6, 2)
    with gruppe("lf"): [box(k, -.74, .65, .27, .03, .29, "leucht:#ffb43a", .01) for k in (-.52, .52)]; [(box(k, -.76, .65, .025, .03, .29, "creme", .005), box(k, -.76, .65, .27, .03, .025, "creme", .005)) for k in (-.52, .52)]
    lampen = [(-.29, -.8, .74, .05), (.29, -.8, .74, .05), (0, -.79, 1.3, .06)]  # Wandlampen neben der Tür und im Giebel
    for i, (x, y, z, r) in enumerate(lampen):
        stab((x, -.7, z + .06), (x, y, z + .06), .016, "dgrau"); rot([(0, .05), (r * 1.3, 0), (0, 0)], "dgrau", x, y, z + r * .8, n=24); kugel(x, y, z, r, "creme")
        with gruppe("lf"): kugel(x, y - .01, z, r * 1.06, "leucht:#ffe2a0")
        pkt(f"q{i}", x, y, z); punkt(x, y - .12, z - .03, 3.2, r=.04)
    punkt(0, -1.25, .5, 6)


def innenstadt():
    rot([(0, 0), (1.1, 0), (1.2, .1), (1.2, .4), (1.05, .4), (1.05, .28), (0, .28)], "beton"); zyl(0, 0, .3, 1.04, .04, "wasser"); zyl(0, 0, .65, .14, .8, "beton"); rot([(0, 1.0), (.2, 1.0), (.6, 1.2), (.62, 1.27), (.55, 1.25), (0, 1.2)], "beton"); zyl(0, 0, 1.23, .5, .05, "wasser")
    with gruppe("strahl"): stab((0, 0, 1.2), (0, 0, 1.75), .07, "wasser")
    def strahl(n, p, r):
        with gruppe("strahl"): rohr(p, r, "wasser", weich=True)
        for i, q in enumerate(kurve_(p)): pkt(f"s{n:02d}.{i}", *q)
    for i in range(7): a = 2 * math.pi * i / 7; strahl(i, [(0, 0, 1.72), (.22 * math.cos(a), .22 * math.sin(a), 1.9), (.45 * math.cos(a), .45 * math.sin(a), 1.3)], .035)
    for i in range(9): a = 2 * math.pi * i / 9; strahl(7 + i, [(.58 * math.cos(a), .58 * math.sin(a), 1.25), (.78 * math.cos(a), .78 * math.sin(a), 1.1), (.86 * math.cos(a), .86 * math.sin(a), .32)], .04)
    with gruppe("tropfen"): kugel(0, -.7, 2.1, .075, "#d8f2ff")
    pkt("tropfen", 0, -.7, 2.1)
    for i in range(6): a = 2 * math.pi * i / 6; punkt(.7 * math.cos(a), .7 * math.sin(a), .5, 3.5, (.2, .75, 1), .05)
    punkt(0, 0, 1.55, 3, (.3, .8, 1), .05); punkt(0, -.1, 2.1, 4, (.5, .85, 1), .05)


def kurve_(p, n=9):
    a, b, c = p; f = lambda t: tuple(2 * (t - .5) * (t - 1) * a[k] - 4 * t * (t - 1) * b[k] + 2 * t * (t - .5) * c[k] for k in range(3)); return [f(i / (n - 1)) for i in range(n)]


def schiff():
    pkt("lampe", 0, 0, 2.52)
    kugel(0, 0, -.1, .95, "#8d8896", (1.3, 1.0, .4)); [rot([(0, 0), (.52 - .055 * i, 0), (.52 - .055 * (i + 1), .42), (0, .42)], "rot" if i % 2 == 0 else "weiss", 0, 0, .15 + .42 * i) for i in range(5)]
    # die Strahlen selbst zeichnet leben.js, sie reichen über die Nachbarn
    zyl(0, 0, 2.3, .4, .08, "schwarz"); zyl(0, 0, 2.52, .19, .38, "leucht:gelb"); rot([(0, .32), (.3, 0), (0, 0)], "rot", 0, 0, 2.7); kugel(0, 0, 3.06, .06, "gold")
    with T(0, 0, 2.52, rz=180 * P):
        for k in (-1, 1):
            punkt(1.15 * k, 0, -1.2, 9, (1, .85, .5), .3); punkt(.45 * k, 0, -.05, 1.5, (1, .85, .5))


def spiele():
    ring(0, .1, .35, 1.25, .055, "grau", "y")
    with gruppe("ring"): ring(0, -.15, .35, 1.25, .055, "grau", "y")
    for n, p in dict(c=(0, 0), ex=(1.25, 0), ez=(0, 1.25)).items(): pkt(n, p[0], -.03, .35 + p[1]); pkt("b" + n, p[0], -.22, .35 + p[1])
    with gruppe("speichen"): [stab((0, 0, .35), (1.25 * math.sin(math.pi * i / 4), 0, .35 + 1.25 * math.cos(math.pi * i / 4)), .03, "grau") for i in range(8)]
    for i, f in enumerate(("rot", "gelb", "blau", "gruen")):  # Gondeln an ihrem Platz, leben.js verschiebt sie
        a = math.pi * i / 4
        with gruppe(f"g{i}"), T(1.25 * math.sin(a), -.03, .35 + 1.25 * math.cos(a)): box(0, 0, -.28, .36, .34, .22, f, .07); rot([(0, .14), (.24, 0), (0, 0)], f, 0, 0, -.03); [stab((k * .14, 0, -.2), (k * .14, 0, 0), .015, "weiss") for k in (-1, 1)]
    [stab((k * .75, .25, -1.4), (0, .25, .35), .065, "dgrau") for k in (-1, 1)]; box(.3, -.2, -1.45, 3.2, 1.8, .1, "gruen", .03)
    with gruppe("vorn"):
        zyl(0, 0, .35, .16, .45, "dgrau", "y"); [stab((k * .75, -.3, -1.4), (0, -.3, .35), .065, "dgrau") for k in (-1, 1)]
        zyl(1.25, -.55, -1.05, .5, .7, "weiss"); haut(lambda u, v: ((.62 * (1 - v) + .001) * math.cos(6.283 * u) + 1.25, (.62 * (1 - v) + .001) * math.sin(6.283 * u) - .55, -.72 + .62 * v), "rot", 32, 6, .03); stab((1.25, -.55, -.1), (1.25, -.55, .2), .025, "dgrau")
        platte([(0, 0), (.14, .045), (.28, .09), (.14, .135), (0, .18)], .03, "gelb", 1.25, -.55, .02, r=.005); box(1.2, -1.05, -1.12, .3, .06, .55, "leucht:#ffb84a" if LICHT else "dbraun", .02)
    punkt(1.2, -1.45, -1.1, 6); punkt(0, -.75, .35, 9, (1, .7, .4)); punkt(-.6, -.6, -.9, 6, (1, .55, .35)); punkt(.3, -.8, -1.0, 4)


def tiere():
    kugel(0, .1, -.45, .68, "weiss", (1, .9, 1)); [kugel(k * .45, -.5, -.92, .24, "schwarz", (1, 1.3, .9)) for k in (-1, 1)]; [kugel(k * .47, -.16, -.02, .19, "schwarz") for k in (-1, 1)]
    pkt("kopf", 0, -.02, .12); pkt("arm", 0, -.3, -.1); pkt("mund", -.04, -.74, .2)
    with gruppe("kopf"), T(0, -.05, .45):
        r = .56; kugel(0, 0, 0, r, "weiss"); kugel(0, -r * 1.07, -r * .1, r * .13, "schwarz", (1.2, .8, .8))
        for k in (-1, 1): kugel(k * r * .72, 0, r * .72, r * .32, "schwarz", (1, .6, 1)); kugel(k * r * .22, -r * .85, -r * .28, r * .28, "weiss", (1, .7, .8)); kugel(k * .235, -.46, .1, .15, "schwarz", (1, .5, 1.25), ry=k * 25)
        kugel(0, -.5, -.27, .1, "#6a2430", (1.25, .7, .8))
        for k in (-1, 1):
            with gruppe("auge"): kugel(k * .22, -.55, .13, .045, "weiss")
            with gruppe("lid"): rohr([(k * .22 - .06, -.545, .12), (k * .22, -.56, .09), (k * .22 + .06, -.545, .12)], .011, "weiss", weich=True)
    with gruppe("kiefer"): kugel(0, -.5, .08, .13, "weiss", (1.25, .75, .62))
    with gruppe("arm"):  # beide Pfoten halten den Bambus, das obere Ende steckt im Maul
        A, B = Vector((.3, -.98, -.78)), Vector((-.05, -.72, .2)); stab(A, B, .07, "gruen"); [zyl(*(A + (B - A) * t), .08, .03, "dgruen", ry=-19) for t in (.12, .38, .64, .88)]
        [blatt_(*(A + (B - A) * t), .36, .11, ry=w, rz=d) for t, w, d in ((.1, -35, 10), (.2, 25, -10), (.14, 205, 15), (.94, 200, -20))]
        for k, t in ((-1, .72), (1, .36)): q = A + (B - A) * t; stab((k * .47, -.2, -.04), (q.x + k * .1, q.y + .02, q.z), .17, "schwarz", .125); kugel(q.x + k * .02, q.y - .02, q.z, .14, "schwarz", (1.1, .95, .9))


def zusatz(id, leuchten=0):
    """Laternen auf der Scholle, in Schollenmaß."""
    def laterne(x, y, h=.78):
        zyl(x, y, .03, .07, .06, "dgrau"); stab((x, y, 0), (x, y, h), .022, "dgrau"); kugel(x, y, h + .07, .085, "leucht:#ffd98a" if LICHT else "creme"); rot([(0, .07), (.1, 0), (0, 0)], "dgrau", x, y, h + .12); punkt(x, y - .2, h - .06, 7, r=.05)
    for x, y in ((-.95, -.83), (.95, -.83))[:leuchten]:  # niedrige Gartenlampe
        zyl(x, y, .07, .025, .14, "dgrau"); kugel(x, y, .18, .062, "leucht:#ffd98a" if LICHT else "creme"); punkt(x, y - .12, .16, 1.6, r=.04)
    if id == "innenstadt": laterne(-1.02, -.55); laterne(1.02, -.55)
    if id == "tiere":
        stab((.98, -.42, 0), (.98, -.42, .8), .025, "braun"); stab((.98, -.42, .78), (.74, -.42, .84), .022, "braun"); kugel(.75, -.42, .64, .13, "leucht:#ff5a3a" if LICHT else "rot", (1, 1, .85)); [zyl(.75, -.42, .64 + k * .11, .055, .03, "gold") for k in (-1, 1)]; stab((.75, -.42, .75), (.75, -.42, .84), .01, "gold"); stab((.75, -.42, .53), (.75, -.42, .43), .014, "gelb"); punkt(.7, -.7, .6, 11, (1, .5, .28)); punkt(.3, -1.25, .7, 8, (1, .66, .4))


def bewohner(id):
    """Figur, die winkt und spricht."""
    h = 1.75 + .1 * w2(); x = .62 + .16 * w2(); arm = dict(re=(x, -.12, h), li=(-.42, -.12, .72), mund="froh" if int(P * 6) % 2 else "lach")
    if id == "mutter": mensch(hemd="gelb", rock="gelb", **{**FRAU, **arm})
    elif id == "opa": mensch(hemd="gruen", hose="braun", **{**OPA, **arm}); stab((-.45, -.2, .05), (-.44, -.18, .75), .035, "dbraun")
    elif id == "oma": mensch(hemd="lila", rock="lila", **{**OMA, **arm})
    elif id == "matrose": mensch(hemd="weiss", hose="dblau", **{**MANN, **arm}); [ring(0, 0, z, .315, .02, "blau") for z in (.75, .88, 1.01)]; zyl(0, .0, 1.99, .27, .13, "weiss"); zyl(0, 0, 1.93, .29, .05, "dblau"); kugel(0, -.27, 1.94, .035, "gold")
    elif id == "maedchen": mensch(hemd="rosa", rock="rosa", **{**MAED, **arm})
    elif id == "junge": mensch(hemd="orange", hose="gruen", **{**JUNGE, **arm})
    elif id == "mann": mensch(hemd="blau", hose="dgrau", brille="dgrau", **{**MANN, **arm})
    elif id == "aerztin": mensch(hemd="weiss", hose="hblau", **{**FRAU, **arm}); box(.13, -.3, .95, .13, .03, .04, "rot", .005); box(.13, -.3, .95, .04, .03, .13, "rot", .005)
    elif id == "koch": from w_b3berufe import kochmuetze; mensch(hemd="weiss", hose="dgrau", **{**MANN, **arm}); kochmuetze(0, 0, 1.92)
    elif id == "sportlerin": mensch(hemd="rot", hose="schwarz", **{**dict(FRAU, stil="zopf"), **arm}); ring(0, 0, 1.78, .355, .035, "weiss")
