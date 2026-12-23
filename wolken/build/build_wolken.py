#!/usr/bin/env python3
"""Wortwolken: baut die Web-App aus src/themen/*.txt nach ../ (index.html, app.css, app.js, fonts/, a/).

Pinyin, HSK-Stufen, Wortzerlegung, Audio-Sprites und Schrift-Teilmengen kommen aus dem Build der Zeichen-App
(../../zeichen/build). Eigene Ergänzungen: src/pinyin.txt (Wort<TAB>Pinyin) und src/zeichen_de.tsv.

Aufruf: python3 build_wolken.py --schriften ORDNER [--cache ORDNER] [--ohne-audio]
  --schriften  Ordner mit SourceHanSansCN-{Light,Normal,Bold}.otf und NotoSans.ttf (lehrbuch/src/fonts)
  --cache      Ordner für die einzelnen Sprachclips (Vorgabe: ./cache_audio)
  --ohne-audio Audio und a/ unverändert lassen, vorhandene Offsets aus index.html übernehmen
"""
import argparse, glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ZEI = os.path.join(HERE, "..", "..", "zeichen", "build")
SRC, WEB, ZIEL = (os.path.join(HERE, "src"), os.path.join(HERE, "web"), os.path.abspath(os.path.join(HERE, "..")))
sys.path.insert(0, ZEI)
import build_zeichen as Z
P, E, CLIPS = Z.P, Z.E, Z.CLIPS


def zeilen(name):
    for z in open(os.path.join(SRC, name), encoding="utf-8"):
        if z.strip() and not z.startswith("#"): yield z.rstrip("\n").split("\t")

WORTSCHATZ = set(P.LEX)   # vor den eigenen Ergänzungen, die auch Satzstücke enthalten
P.LEX.update({k: v for k, v in zeilen("pinyin.txt")})
P.MAXL = max(map(len, P.LEX))
Z.GLOSSE.update({k: v for k, v in zeilen("zeichen_de.tsv")})


def lade():
    """Format: „# id | 中文 | Deutsch“, „== Gruppe“, „词 [pinyin] = Deutsch“, „> Satz = Übersetzung“."""
    themen = []
    for f in sorted(glob.glob(os.path.join(SRC, "themen", "*.txt"))):
        t = None
        for nr, z in enumerate(open(f, encoding="utf-8"), 1):
            z = z.strip()
            if not z: continue
            if z.startswith("# "):
                i, zh, de = [x.strip() for x in z[2:].split("|")]
                t = {"id": "w-" + i, "zh": zh, "de": de, "gruppen": []}
            elif z.startswith("== "): t["gruppen"].append({"t": z[3:], "w": [], "b": []})
            elif " = " not in z: sys.exit(f"{f}:{nr}: „ = “ fehlt: {z}")
            else:
                hz, de = z.split(" = ", 1)
                if hz.startswith(">"): t["gruppen"][-1]["b"].append((hz[1:].strip(), de)); continue
                m = re.fullmatch(r"(\S+)(?:\s+\[(.+)\])?", hz)
                t["gruppen"][-1]["w"].append((m[1], m[2] or P.pinyin(m[1]), de))
        woerter = [w[0] for g in t["gruppen"] for w in g["w"]]
        doppelt = {w for w in woerter if woerter.count(w) > 1}
        if doppelt: sys.exit(f"{f}: doppelte Wörter {doppelt}")
        themen.append(t)
    return themen


def groesse(wort):
    """Schriftgrad 1 (klein) bis 4 (groß): je grundlegender das Wort, desto größer."""
    alt, neu = Z.HSK.get(wort, ("", ""))
    if alt: return {"1": 4, "2": 4, "3": 3, "4": 2}.get(alt, 1)
    return {"1": 3, "2": 3, "3": 2}.get(neu, 1)


def woerter_in(satz, bekannt):
    """Satz in Wörter zerlegen (längste Übereinstimmung), damit 水 nicht in 水果 gefunden wird."""
    i, o = 0, set()
    while i < len(satz):
        n = next((n for n in range(6, 1, -1) if satz[i:i + n] in bekannt), 1)
        o.add(satz[i:i + n]); i += n
    return o


def beispiele(themen):
    """(Thema, Wort) → Clip eines Beispielsatzes; zuerst im eigenen Thema, sonst irgendwo (nur mehrsilbige Wörter)."""
    bekannt = WORTSCHATZ | {w[0] for t in themen for g in t["gruppen"] for w in g["w"]}
    saetze = [(t["id"], b[0], woerter_in(b[0], bekannt)) for t in themen for g in t["gruppen"] for b in g["b"]]
    o = {}
    for t in themen:
        for w in (w[0] for g in t["gruppen"] for w in g["w"]):
            passt = [(ti != t["id"], ti, s) for ti, s, teile in saetze if w in teile and (ti == t["id"] or len(w) > 1)]
            if passt: o[t["id"], w] = min(passt, key=lambda x: x[0])[1:]
    return o


def thema_html(t, vor, nach, bsp={}):
    ti, n = t["id"], sum(len(g["w"]) for g in t["gruppen"])
    o = [f'<section class="view zk" id="v-{ti}" data-titel="{E(t["de"])}" data-z="{E(t["zh"])}" data-de="{E(t["de"])}" hidden>',
         f'<div class="tkopf"><h1><span class="zh">{E(t["zh"])}</span> <span class="pyi">{E(P.pinyin(t["zh"]))}</span></h1>'
         f'<p>{E(t["de"])} · {n} Wörter</p></div>',
         '<div class="sicht" role="group" aria-label="Ansicht"><button data-sicht="wolke">Wolke</button><button data-sicht="liste">Liste</button></div>',
         '<div class="chips" role="group" aria-label="Gruppe hervorheben">']
    o += [f'<button class="chip g{i}" data-chip="{i}" aria-pressed="false">{E(g["t"])}</button>' for i, g in enumerate(t["gruppen"], 1)]
    o.append('</div><div class="wolke"></div><div class="liste">')
    for i, g in enumerate(t["gruppen"], 1):
        refs = [CLIPS.ref(ti, w[0]) for w in g["w"]]
        o.append(f'<div class="gruppe" data-g="{i}"><div class="gkopf"><h3 class="g{i}">{E(g["t"])}</h3>'
                 f'<button class="alle" data-liste="{" ".join(refs)}">{Z.PLAY}<span>alle hören</span></button></div><ul class="vok">')
        for (hz, py, de), ref in zip(g["w"], refs):
            zl = Z.zerlegung(hz, py, "")
            vz = (f'<button class="vz zh auf" aria-expanded="false" aria-label="Zeichen von {E(hz)} erklären">{E(hz)}</button>'
                  if zl else f'<span class="vz zh">{E(hz)}</span>')
            o.append(f'<li data-a="{ref}" data-d="{CLIPS.ref(ti + "-de", Z.DE + Z.de_sprech(de))}" data-s="{groesse(hz)}"'
                     + (f' data-b="{CLIPS.ref(*bsp[ti, hz])}"' if (ti, hz) in bsp else "") + f'>{vz}'
                     f'<span class="vm"><span class="py">{Z.py_bunt(py)}</span><span class="aus">{E(P.aussprache(py))}</span></span>'
                     f'<span class="vd">{E(de)}</span>{Z.hsk_badge(hz)}'
                     f'<button class="spiel" aria-label="Abspielen: {E(hz)}">{Z.PLAY}</button>{zl}</li>')
        o.append('</ul><ul class="bsp">')
        for hz, de in g["b"]:
            o.append(f'<li class="dz" data-a="{CLIPS.ref(ti, hz)}"><div class="satz"><span class="zh">{E(hz)}</span>'
                     f'<span class="py dpy">{Z.py_bunt(P.pinyin(hz))}</span><span class="de">{E(de)}</span></div></li>')
        o.append("</ul></div>")
    o.append(f'</div><a class="ueben" href="#trainer" data-ueben="{ti}"><b>Vokabeln trainieren</b><span>{n} Wörter</span></a>')
    nb = lambda x, text: f'<a class="nb" href="#{x["id"]}">{text}</a>' if x else "<span></span>"
    o.append('<nav class="zeichennav">' + nb(vor, f'← <span class="zh">{E(vor["zh"])}</span>' if vor else "")
             + '<a class="nb mitte" href="#start">Übersicht</a>'
             + nb(nach, f'<span class="zh">{E(nach["zh"])}</span> →' if nach else "") + "</nav></section>")
    return "".join(o)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--schriften", required=True); ap.add_argument("--cache", default=os.path.join(HERE, "cache_audio"))
    ap.add_argument("--ohne-audio", action="store_true")
    a = ap.parse_args()
    Z.DIST, Z.CACHE, Z.FONTS = ZIEL, a.cache, a.schriften
    themen = lade()
    bsp = beispiele(themen)
    inhalt = "".join(thema_html(t, themen[i - 1] if i else None, themen[i + 1] if i + 1 < len(themen) else None, bsp)
                     for i, t in enumerate(themen))
    kacheln = "".join(f'<a class="tk" href="#{t["id"]}"><span class="mini" aria-hidden="true"></span><span class="tkt"><b class="zh">{E(t["zh"])}</b>'
                      f'<span>{E(t["de"])}</span></span><span class="tkb"><i></i></span><small></small></a>' for t in themen)
    print(f"Beispielsatz für {len(bsp)} von {sum(len(g['w']) for t in themen for g in t['gruppen'])} Wörtern")
    if P.FEHLEND: print("PINYIN-FALLBACK (prüfen, ggf. in src/pinyin.txt):", " ".join(sorted(P.FEHLEND)))
    fehlt = {c for t in themen for g in t["gruppen"] for w in g["w"] if len(w[0]) > 1 for c in w[0]} - set(Z.GLOSSE)
    if fehlt: print("OHNE KURZBEDEUTUNG (src/zeichen_de.tsv):", "".join(sorted(fehlt)))
    index = os.path.join(ZIEL, "index.html")
    if a.ohne_audio:
        m = os.path.exists(index) and re.search(r"window\.AUDIO = (.*?);</script>", open(index, encoding="utf-8").read())
        offs = m[1] if m else "{}"
    else: offs = json.dumps(Z.sprites(), separators=(",", ":"))
    woerter = {w[0] for t in themen for g in t["gruppen"] for w in g["w"]}
    h = open(os.path.join(WEB, "index.tpl.html"), encoding="utf-8").read()
    for k, v in {"KACHELN": kacheln, "INHALT": inhalt, "THEMEN": str(len(themen)), "WOERTER": str(len(woerter)), "AUDIO": offs}.items():
        h = h.replace("{{" + k + "}}", v)
    open(index, "w", encoding="utf-8").write(h)
    css = open(os.path.join(ZEI, "web", "app.css"), encoding="utf-8").read() + open(os.path.join(WEB, "wolken.css"), encoding="utf-8").read()
    open(os.path.join(ZIEL, "app.css"), "w", encoding="utf-8").write(css)
    js = open(os.path.join(WEB, "app.js"), encoding="utf-8").read()
    open(os.path.join(ZIEL, "app.js"), "w", encoding="utf-8").write(js)
    Z.fonts(h + js)
    print(f"fertig: {len(themen)} Themen, {len(woerter)} Wörter, {sum(len(v) for v in CLIPS.pro.values())} Clips -> {ZIEL}")


if __name__ == "__main__":
    main()
