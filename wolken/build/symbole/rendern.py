"""Symbole rendern: python3 rendern.py ZIEL [--px 512] [--proben 28] [--nur 门,墙] [--bogen bogen.png]"""
import sys, os, argparse, subprocess, glob
hier = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, hier)
a = argparse.ArgumentParser(); a.add_argument("ziel"); a.add_argument("--px", type=int, default=512); a.add_argument("--proben", type=int, default=28); a.add_argument("--nur"); a.add_argument("--datei"); a.add_argument("--teil", type=int); a.add_argument("--bogen"); o = a.parse_args()
N = 4
KLAR = "车灯 够 超过 冰块 酒杯 水 杯子 眼镜 温室 量杯 搅拌机 冰箱 淋浴 试管 化学 实验 实验室 放大镜 研究生".split()  # durchsichtig: mehr Proben gegen Rauschen
if o.teil is None:
    os.makedirs(o.ziel, exist_ok=True)
    ps = [subprocess.Popen([sys.executable] + sys.argv + ["--teil", str(i)], stdout=open(f"/tmp/r{i}.log", "w"), stderr=subprocess.STDOUT) for i in range(N)]
    [p.wait() for p in ps]
    for i in range(N): print("".join(l for l in open(f"/tmp/r{i}.log") if l.startswith("!")), end="")
import importlib, traceback
import teile, leute, essen, verkehr
for f in sorted(glob.glob(hier + "/w_*.py")):
    if not o.datei or o.datei in f: importlib.import_module(os.path.basename(f)[:-3])
W = [k for k in teile.WORT if not o.nur or k in o.nur.split(",")]
if o.teil is not None:
    for k in W[o.teil::N]:
        f, az, el, d = teile.WORT[k]; teile.leer(); teile.bpy.context.scene.render.threads_mode = "FIXED"; teile.bpy.context.scene.render.threads = 1
        try: f(); teile.bild(f"{o.ziel}/{k}.png", az, el, o.proben * (5 if k in KLAR else 1), o.px)
        except Exception as e: print("!", k, repr(e), traceback.format_exc().splitlines()[-4:], flush=True)
elif o.bogen:
    from PIL import Image, ImageDraw, ImageFont
    s, sp = 190, 8; B = Image.new("RGB", (s * sp, (s + 22) * -(-len(W) // sp)), "#2f2820"); D = ImageDraw.Draw(B); F = ImageFont.truetype("/tmp/han.ttf", 17)
    for i, k in enumerate(W):
        x, y = i % sp * s, i // sp * (s + 22); p = f"{o.ziel}/{k}.png"
        if os.path.exists(p): im = Image.open(p).resize((s - 14, s - 14)); B.paste(im, (x + 7, y + 5), im)
        D.text((x + s / 2, y + s + 6), k, font=F, fill="#fff", anchor="mm")
    B.save(o.bogen)
