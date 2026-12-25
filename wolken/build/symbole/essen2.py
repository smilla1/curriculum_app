"""Essen, zweite Runde: genauere Formen und gedämpftes Weiß/Gelb, damit nichts ausbrennt."""
from essen import *
from mathutils import noise
REIS, REIS_D, NUDEL, NUDEL_D, PORZ, HOLZ_D = "#d2cdc2", "#aca69a", "#dc9f35", "#bb7f28", "#d3d0da", "#b98a4e"
def gedimmt(ev=-.8):
    """Belichtung für helle Motive senken, damit Weiß und Gelb Zeichnung behalten."""
    import bpy; bpy.context.scene.view_settings.exposure = ev
def eiform(x=0, y=0, z=0, s=1, f="#dba577", rx=0, ry=0):
    p = [(0, -.8)] + [(.6 * math.sin(t) * (1 + .13 * math.cos(t)), -.8 * math.cos(t) if t < math.pi / 2 else -.95 * math.cos(t)) for t in [math.pi * i / 40 for i in range(1, 40)]] + [(0, .95)]
    rot([(a * s, b * s) for a, b in p], f, x, y, z, rx, ry, n=64)
def salatblatt(a, L=1.0, W=.55, k=45, f="#4cb648", z=0, r0=.05, rippe="#cdeb9c", roll=.35, seed=0):
    """Krauses Blatt: a Richtung, k Neigung gegen die Senkrechte, roll biegt die Spitze nach außen."""
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); K = math.radians(k)
    def p(u, v, hub=0):
        t = K + roll * v * v; q = 2 * u - 1; w = W * math.sin(math.pi * (.12 + .74 * v ** .8)) ** .8
        kraus = (.02 + .1 * abs(q) ** 2 + .07 * v ** 3) * math.sin(9 * q * (1 if q > 0 else -1) + 17 * v + seed) + .03 * math.sin(23 * q + seed)
        r = r0 + L * v * math.sin(t) + kraus * math.cos(t) - .22 * q * q * w * math.cos(t) + hub * -math.cos(t); h = L * v * math.cos(t) + .25 * q * q * w + kraus * math.sin(t) + hub * math.sin(t); l = q * w * (1 + .06 * math.sin(30 * v + seed))
        return (r * c - l * s, r * s + l * c, z + h)
    haut(p, f, 34, 26, .035); rohr([p(.5, v, .03) for v in (.02, .2, .4, .6, .8)], .035, rippe, weich=True, spitz=True)
def teetasse2(drin, x=0, y=0, z=0, s=1, f=PORZ):
    """Flache, weite Teetasse mit Fuß, ausgestelltem Rand und Ohrhenkel auf Untertasse."""
    with T(x, y, z, s=s):
        rot(rund([(0, 0), (.45, 0), (.5, .04), (.95, .13), (1.12, .22), (1.12, .26), (.9, .19), (.45, .08), (0, .08)], 5), f, n=64); ring(0, 0, .245, 1.1, .02, "blau")
        rot(rund([(0, .08), (.3, .08), (.27, .17), (.42, .27), (.68, .5), (.78, .8), (.86, .95), (.83, .965), (.75, .83), (.7, .72)], 6) + [(0, .72)], f, n=64); ring(0, 0, .955, .85, .022, "blau"); zyl(0, 0, .79, .755, .04, drin, b=.005, n=64)
        rohr([(.76, 0, .8), (.98, 0, .93), (1.17, 0, .8), (1.08, 0, .55), (.86, 0, .43), (.6, 0, .42)], .055, f, weich=True)
def straenge(f, dunkel, x=0, y=0, z=0, b=.8, h=.4, n=60, r=.05, seed=4):
    """Nudelhaufen: gebogene Stränge auf einer Kuppel, dunkler Grund trennt sie."""
    q = random.Random(seed); kugel(x, y, z, 1, dunkel, (b * .95, b * .95, h * .93))
    for i in range(n):
        a = q.uniform(0, 6.283); k = b * .97 * math.sqrt(q.random()); X, Y = k * math.cos(a), k * math.sin(a); w = q.uniform(0, 6.283); kr = q.uniform(-1.6, 1.6); hub = q.uniform(0, .05); pt = []
        for j in range(16):
            d = math.hypot(X, Y)
            if d > b * .98: w = math.atan2(-Y, -X) + q.uniform(-.9, .9); X *= b * .97 / d; Y *= b * .97 / d; d = b * .97
            pt.append((x + X, y + Y, z + h * math.sqrt(max(0, 1 - (d / b) ** 2)) + hub)); X += .1 * math.cos(w); Y += .1 * math.sin(w); w += kr * .13
        rohr(pt, r, f, weich=True)
def koernig(f, dunkel, x=0, y=0, z=0, b=.8, h=.5, n=300, r=.05, l=2.0, seed=1):
    """Reiskörner auf dunklerer Kuppel."""
    q = random.Random(seed); kugel(x, y, z, 1, dunkel, (b * .95, b * .95, h * .93))
    for i in range(n):
        a = i * 2.39996; k = math.sqrt((i + .5) / n); c = math.sqrt(max(0, 1 - k * k)); kugel(x + b * k * math.cos(a), y + b * k * math.sin(a), z + h * c + q.uniform(-.01, .03), r, f, (l, 1, 1), 0, q.uniform(-35, 35), q.uniform(0, 360))
def karaffe(f, x=0, y=0, z=0, s=1, korken="holz"):
    """Essig-/Ölkaraffe mit Ausgießer und Henkel."""
    with T(x, y, z, s=s):
        rot(rund([(0, -1.0), (.42, -1.0), (.5, -.9), (.47, -.45), (.3, .1), (.17, .45), (.14, .62), (0, .62)], 6), f, n=64); rot(rund([(.145, .6), (.145, .85), (.22, .98), (.2, .99), (.12, .87), (0, .87)], 5), "#b9d3df"); zyl(0, 0, 1.02, .12, .26, korken)
        rohr([(.14, 0, .78), (.45, 0, .8), (.56, 0, .45), (.5, 0, .05), (.38, 0, -.1)], .05, "#b9d3df", weich=True)
def staender():
    """Menagen-Gestell für zwei Karaffen."""
    with blass(): box(0, 0, -1.08, 2.4, 1.05, .1, "stahl", .04); stab((0, 0, -1.0), (0, 0, 1.05), .045, "stahl"); ring(0, 0, 1.2, .16, .04, "stahl", "y"); [ring(k * .58, 0, -.6, .55, .035, "stahl") for k in (-1, 1)]
def chip(x, y, z, rx=0, ry=0, rz=0, s=.4):
    with T(x, y, z, rx, ry, rz): haut(lambda u, v: (s * v * math.cos(u * 6.283) * 1.3, s * v * math.sin(u * 6.283), (.38 * v * v * math.cos(u * 12.566) + .035 * math.sin(v * 9 + 5 * u * 6.283) * v) * s), "#dc9a2a", 36, 10, .035); rohr([(s * math.cos(a) * 1.3, s * math.sin(a), (.38 * math.cos(2 * a) + .035 * math.sin(9 + 5 * a)) * s) for a in [math.pi / 15 * i for i in range(30)]], .022, "#a8661a", True)
def nussschale(x=0, y=0, z=0, s=1, f="#b98147"):
    """Walnuss mit Naht und Furchen."""
    def p(u, v):
        a, b = u * 6.28318, (v - .5) * math.pi; o = Vector((math.cos(b) * math.cos(a), math.cos(b) * math.sin(a), math.sin(b) * .7)); r = 1 - .22 * abs(noise.noise(o * 2.6)) - .1 * abs(noise.noise(o * 5.5)) + .1 * math.exp(-(math.sin(a) / .09) ** 2)
        return (.95 * r * math.cos(b) * math.cos(a), .85 * r * math.cos(b) * math.sin(a), 1.05 * r * math.sin(b) + .06 * math.sin(b) ** 9)
    with T(x, y, z, rx=8, rz=-62, s=s): haut(p, f, 110, 60, .02)
