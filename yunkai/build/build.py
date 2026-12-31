#!/usr/bin/env python3
"""云开 · Yúnkāi: Daten, Sternbilder und Schriften erzeugen.

    python3 build.py --schriften ORDNER --medians ORDNER   # alles (braucht fonttools, brotli, skia-pathops)
    python3 build.py                                        # nur daten.js und sw.js

Quelle der Wörter ist die fertige Wortwolken-App (../../wolken/index.html, english.html).
Die Clips nimmt vertonen.py über Azure auf. Bilder kommen direkt aus ../wolken/b/.
--medians: entpacktes npm-Paket hanzi-writer-data (Strichmittellinien, Arphic Public License), nur bei neuen Sternbild-Zeichen nötig.
"""
import argparse, hashlib, html, json, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
HIER = os.path.dirname(os.path.abspath(__file__)); APP = os.path.dirname(HIER); WOLKEN = os.path.join(APP, "..", "wolken")

# Hängt an jeder Clip-Adresse. Nach dem Neuaufnehmen vorhandener Clips erhöhen, sonst spielen Geräte die gespeicherten alten.
TON = "?v=2"

# Sternbild je Wolke: ein Zeichen, dessen Striche die Sterne (= Wörter) tragen
ZEICHEN = dict(z.split("=") for z in """familie=家 beziehungen=友 feste=喜 aussehen=美 gefuehle=心 persoenlichkeit=性 kleidung=衣 accessoires=鞋
koerperpflege=洗 wohnung=房 wohnzimmer=厅 kueche=厨 zimmer=床 bad=浴 putzen=净 werkstatt=工 garten=园 fleisch=鱼 gemuese=菜 vorraete=米
getraenke=茶 kochen=火 mahlzeiten=饭 restaurant=吃 strasse=路 auto=车 fahrzeuge=骑 zug=站 flugzeug=飞 schiff=船 innenstadt=城 hotel=住
bank=钱 einkaufen=买 sehenswertes=塔 schule=校 uni=学 berufe=业 bewerbung=职 buero=办 computer=电 internet=网 medien=报 post=信 sprechen=说
ballsport=球 schlaeger=拍 wassersport=水 wintersport=雪 fitness=力 musik=音 kino=影 kunst=书 spiele=玩 ferien=海 koerper=身 koerperinnen=骨
schwangerschaft=生 krankheiten=病 arzt=医 zahnarzt=牙 hilfe=急 gefahr=险 weltraum=星 weltkarte=国 wetter=云 landschaft=山 tiere=马 pflanzen=花
zahl=数 uhrzeit=时 kalender=日 masse=尺""".split())

# In der Wolken-App ohne trennbare Silben (Apostroph fehlt) oder mit lateinischem Buchstaben
PINYIN = {"可爱": [["kě", 3], ["ài", 4]], "骄傲": [["jiāo", 1], ["ào", 4]], "T恤": [["T-xù", 4]]}

txt = lambda s: html.unescape(re.sub(r"<[^>]+>", "", s)).strip()
silben = lambda s: [[m[2], int(m[1])] for m in re.finditer(r'<span class="t([1-5])">([^<]*)</span>', s)]


def lies(datei):
    s = open(os.path.join(WOLKEN, datei), encoding="utf-8").read()
    audio = json.JSONDecoder().raw_decode(s, s.index("window.AUDIO = ") + 15)[0]
    themen = []
    for t in re.split(r'(?=<section class="view zk")', s)[1:]:
        a = lambda n: html.unescape(re.search(rf'data-{n}="([^"]*)"', t)[1])
        o = {"id": re.search(r'id="v-t-([^"]+)"', t)[1], "zh": a("z"), "name": a("de"), "b": a("bn"), "bz": a("bz"), "w": [], "s": {}}
        o["py"] = txt(re.search(r'<h1>.*?class="pyi">(.*?)</span>', t)[1])
        for li in re.findall(r'<li data-a=.*?(?=<li|</ul>)', t, re.S):
            g = lambda n: (re.search(rf'^<li[^>]* data-{n}="([^"]*)"', li) or [None, None])[1]
            st = txt(re.search(r'<span class="hsk[^>]*>(.*?)</span>', li)[1])
            o["w"].append({"z": txt(re.search(r"<(?:button|span) class=\"vz[^>]*>(.*?)</(?:button|span)>", li)[1]), "p": silben(re.search(r'<span class="py">(.*?)</span><span class="aus"', li)[1]),
                           "d": txt(re.search(r'<span class="vd">(.*?)</span>', li)[1]), "h": int(st[-1]) if st[-1].isdigit() else 0, "i": g("i"), "a": g("a"), "b": g("b")})
        for li in re.findall(r'<li class="dz" data-a=.*?</li>', t, re.S):
            m = re.search(r'data-a="([^"]*)".*?<span class="zh">(.*?)</span><span class="py dpy">(.*)</span><span class="de">(.*?)</span></div>', li, re.S)
            if m: o["s"].setdefault(m[1], [txt(m[2]), txt(m[3]), txt(m[4])])
        for w in o["w"]: w["p"] = PINYIN.get(w["z"], w["p"])
        themen.append(o)
    return themen, audio


def kennung(z, p): return hashlib.sha1((z + "|" + p).encode()).hexdigest()[:8]


def schrift(ordner, quelle, ziel, cps):
    """Auszug bilden und überlappende Striche verschmelzen: sonst zeichnet das iPhone an den Kreuzungen dunkle Nähte."""
    pfad = os.path.join(ordner, quelle)
    if not os.path.exists(pfad): return print("übersprungen, fehlt:", quelle)
    from fontTools.ttLib import TTFont, removeOverlaps
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(["pyftsubset", pfad, "--unicodes=" + ",".join(f"{c:x}" for c in cps), "--layout-features=kern,palt,halt", "--no-hinting", "--desubroutinize", f"--output-file={t}/a"], check=True)
        f = TTFont(f"{t}/a"); removeOverlaps.removeOverlaps(f, ignoreErrors=True); fehlt = [chr(c) for c in cps if 0x3400 <= c < 0xa000 and c not in f.getBestCmap()]
        for n in f["name"].names:  # geänderte Fassung, darf den geschützten Namen nicht tragen (OFL)
            if n.nameID in (1, 3, 4, 6, 16): n.string = "Yunkai-" + ziel
        f.flavor = "woff2"; f.save(f"{APP}/fonts/{ziel}.woff2"); print(ziel, os.path.getsize(f"{APP}/fonts/{ziel}.woff2") // 1024, "KB", "fehlt: " + "".join(fehlt) if fehlt else "")


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--schriften"); ap.add_argument("--medians"); arg = ap.parse_args()
    de, audio = lies("index.html"); en, _ = lies("english.html")
    alt = {}
    sb = os.path.join(HIER, "sternbilder.json")
    if os.path.exists(sb): alt = json.load(open(sb, encoding="utf-8"))
    for z in ZEICHEN.values():
        if z in alt: continue
        if not arg.medians: sys.exit(f"Strichdaten für {z} fehlen, bitte --medians angeben")
        alt[z] = json.load(open(os.path.join(arg.medians, z + ".json"), encoding="utf-8"))["medians"]
    json.dump(alt, open(sb, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))

    themen, saetze, clips, schluessel = [], {}, {}, set()
    alle_s = {k: v for t in de for k, v in t["s"].items()}; alle_e = {k: v for t in en for k, v in t["s"].items()}
    for t, u in zip(de, en):
        assert t["id"] == u["id"] and len(t["w"]) == len(u["w"]), t["id"]
        ws = []
        for w, x in zip(t["w"], u["w"]):
            assert w["z"] == x["z"] and w["p"], w
            k = kennung(w["z"], "".join(p for p, _ in w["p"])); assert k not in schluessel, w; schluessel.add(k)
            clips[k] = w["a"]; sk = 0
            if w["b"] and w["b"] in alle_s:
                s = alle_s[w["b"]]; sk = "s" + kennung(s[0], ""); clips[sk] = w["b"]; saetze[sk] = [*s, alle_e[w["b"]][2]]
            ws.append([k, w["z"], " ".join(p for p, _ in w["p"]), "".join(str(n) for _, n in w["p"]), w["d"], x["d"], w["h"], w["i"], x["i"] if x["i"] != w["i"] else 0, sk])
        themen.append({"id": t["id"], "zh": t["zh"], "py": t["py"], "de": t["name"], "en": u["name"], "b": t["b"], "be": u["b"], "bz": t["bz"], "c": ZEICHEN[t["id"]],
                       "m": [[[x, 900 - y] for x, y in s] for s in alt[ZEICHEN[t["id"]]]], "w": ws})
    # eigene Sätze (saetze/*.txt) für Wörter, die in der Wortwolken-App keinen haben
    import saetze as eigene
    zu, ohne, uebrig = eigene.zuordnen([(t["id"], [(w[1], bool(w[9])) for w in t["w"]]) for t in themen]); py = eigene.pinyin([(w[1], w[2].split()) for t in themen for w in t["w"] if len(w[1]) > 1])
    if ohne: print("ohne Satz:", ohne)
    if uebrig: print("Satz ohne Wort:", uebrig)
    for t in themen:
        for w in t["w"]:
            if (t["id"], w[1]) in zu: s = zu[t["id"], w[1]]; w[9] = "s" + kennung(s[0], ""); saetze[w[9]] = [s[0], py(s[0]), s[1], s[2]]
    stumm = [k for k in saetze if not os.path.exists(os.path.join(APP, "a", k + ".mp3"))]  # noch nicht aufgenommen: App zeigt keinen Lautsprecher
    for k in stumm: saetze[k] = [*saetze[k][:4], 0]
    if stumm: print(len(stumm), "Sätze ohne Aufnahme, bitte vertonen.py und danach build.py laufen lassen")
    fehlt = {n for t in themen for w in t["w"] for n in (w[7], w[8]) if n and not os.path.exists(os.path.join(WOLKEN, "b", n + ".webp"))}
    if fehlt: sys.exit(f"Bilder fehlen: {fehlt}")
    js = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":"))
    open(os.path.join(APP, "daten.js"), "w", encoding="utf-8").write(f"// Erzeugt von build/build.py aus der Wortwolken-App\nwindow.THEMEN={js(themen)};\nwindow.SAETZE={js(saetze)};\nwindow.TONSTAND={js(TON)};\n")
    print(len(themen), "Wolken,", len(schluessel), "Wörter,", len(saetze), "Sätze")

    fehlt = [k for k in clips if not os.path.exists(os.path.join(APP, "a", k + ".mp3"))]
    if fehlt: print(len(fehlt), "Clips fehlen, bitte aufnehmen: python3 vertonen.py")

    if arg.schriften:
        roh = "".join(open(os.path.join(APP, f), encoding="utf-8").read() for f in ("daten.js", "app.js", "welt.js", "index.html"))
        cps = {ord(c) for c in roh if ord(c) > 0x2000} | set(range(0x20, 0x7f)) | set(range(0xa0, 0x180)) | set(range(0x1cd, 0x1dd)) | {0x2013, 0x2014, 0x201c, 0x201d, 0x201e, 0x2026}
        han = {c for c in cps if 0x3400 <= c < 0xa000 or c in (0x3001, 0x3002, 0xff0c, 0xff01, 0xff1f, 0xff1a, 0xff1b)}
        list(ThreadPoolExecutor(5).map(lambda a: schrift(arg.schriften, *a), [("SourceHanSansCN-Light.otf", "shs-300", cps), ("SourceHanSansCN-Normal.otf", "shs-400", cps), ("SourceHanSansCN-Bold.otf", "shs-700", cps),
             ("LXGWWenKaiGB-Regular.ttf", "hand", han), ("LongCang-Regular.ttf", "notiz", han)]))

    dateien = ["index.html", "app.css", "app.js", "himmel.js", "sicherung.js", "insel.js", "lebendaten.js", "leben.js", "welt.js", "zeichen.js", "daten.js", "manifest.json", "icon-180.png", "icon-192.png", "icon-512.png"] + [f"fonts/{g}.woff2" for g in ("shs-300", "shs-400", "shs-700", "hand", "notiz")]
    if all(os.path.exists(os.path.join(APP, d)) for d in dateien):
        stand = hashlib.sha1(b"".join(open(os.path.join(APP, d), "rb").read() for d in dateien) + open(os.path.join(HIER, "sw.tpl.js"), "rb").read()).hexdigest()[:8]
        sw = open(os.path.join(HIER, "sw.tpl.js"), encoding="utf-8").read().replace("{{STAND}}", stand).replace("{{TON}}", TON).replace("{{DATEIEN}}", js(["./"] + dateien))
        open(os.path.join(APP, "sw.js"), "w", encoding="utf-8").write(sw); print("sw.js", stand)


main()
