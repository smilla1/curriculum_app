#!/usr/bin/env python3
"""Wortwolken: baut die Web-App aus src/themen/*.txt nach ../ (index.html, app.css, app.js, fonts/, a/).

Pinyin, HSK-Stufen, Wortzerlegung, Audio-Sprites und Schrift-Teilmengen kommen aus dem Build der Zeichen-App
(../../zeichen/build). Eigene Ergänzungen: src/pinyin.txt (Wort<TAB>Pinyin) und src/zeichen_de.tsv.

Aufruf: python3 build_wolken.py --schriften ORDNER [--cache ORDNER] [--ohne-audio]
  --schriften  Ordner mit SourceHanSansCN-{Light,Normal,Bold}.otf und NotoSans.ttf (lehrbuch/src/fonts)
  --cache      Ordner für die einzelnen Sprachclips (Vorgabe: ./cache_audio)
  --ohne-audio Audio und a/ unverändert lassen, vorhandene Offsets aus index.html und en.html übernehmen
  --neues-audio nur Tondateien erzeugen, die noch fehlen (z. B. nach einer neu übersetzten Wolke)

Deutsch steht in index.html, Englisch in en.html (Übersetzungen: src/en/, siehe englisch.py). app.js, app.css und Bilder sind gemeinsam.
"""
import argparse, asyncio, glob, json, os, re, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ZEI = os.path.join(HERE, "..", "..", "zeichen", "build")
SRC, WEB, ZIEL = (os.path.join(HERE, "src"), os.path.join(HERE, "web"), os.path.abspath(os.path.join(HERE, "..")))
sys.path.insert(0, ZEI)
import build_zeichen as Z
from offline import offline
import englisch
P, E, CLIPS = Z.P, Z.E, Z.CLIPS


EN = False   # welche Fassung thema_html & Co. gerade schreiben

def L(de, en): return en if EN else de


def vorlage(text):
    """[[Deutsch¦Englisch]] in index.tpl.html auflösen."""
    return re.sub(r"\[\[(.*?)¦(.*?)\]\]", lambda m: m[2 if EN else 1], text, flags=re.S)


def zeilen(name):
    for z in open(os.path.join(SRC, name), encoding="utf-8"):
        if z.strip() and not z.startswith("#"): yield z.rstrip("\n").split("\t")

WORTSCHATZ = set(P.LEX)   # vor den eigenen Ergänzungen, die auch Satzstücke enthalten
P.LEX.update({k: v for k, v in zeilen("pinyin.txt")})
P.MAXL = max(map(len, P.LEX))
Z.GLOSSE.update({k: v for k, v in zeilen("zeichen_de.tsv")})


def zusammen(wort):
    """Pinyin für Wörter, die in keiner Liste stehen: bis drei Zeichen zusammengeschrieben (菜刀 càidāo)."""
    if wort in P.LEX or len(wort) > 3: return
    o = ""
    for silbe in P.pinyin(wort).split():
        o += ("'" if o and P._plain(silbe)[0] in "aeo" else "") + silbe
    P.LEX[wort] = o


def lade():
    """Format: „## id | 中文 | Deutsch“ = Bereich, „# id | 中文 | Deutsch“ = Wolke, „== Gruppe“,
    „词 [pinyin] = Deutsch“, „> Satz = Übersetzung“. Ergebnis: Bereiche mit ihren Wolken (themen)."""
    bereiche, wo = [], {}
    for f in sorted(glob.glob(os.path.join(SRC, "themen", "*.txt"))):
        for nr, z in enumerate(open(f, encoding="utf-8"), 1):
            z = z.strip()
            if not z: continue
            if z.startswith("#"):
                i, zh, de = [x.strip() for x in z.lstrip("#").split("|")]
                if z.startswith("## "): bereiche.append({"id": "b-" + i, "zh": zh, "de": de, "themen": []})
                else: bereiche[-1]["themen"].append({"id": "t-" + i, "zh": zh, "de": de, "gruppen": []})
                continue
            t = bereiche[-1]["themen"][-1]
            if z.startswith("== "): t["gruppen"].append({"t": z[3:], "w": [], "b": []}); continue
            if " = " not in z: sys.exit(f"{f}:{nr}: „ = “ fehlt: {z}")
            hz, de = z.split(" = ", 1)
            if hz.startswith(">"): t["gruppen"][-1]["b"].append((hz[1:].strip(), de)); continue
            m = re.fullmatch(r"(\S+)(?:\s+\[(.+)\])?", hz)
            if m[1] in wo: sys.exit(f"{f}:{nr}: {m[1]} steht schon in „{wo[m[1]]}“")
            wo[m[1]] = t["de"]
            if not m[2]: zusammen(m[1])
            t["gruppen"][-1]["w"].append((m[1], m[2] or P.pinyin(m[1]), de))
    P.MAXL = max(map(len, P.LEX))
    zu_viele = [t["de"] for b in bereiche for t in b["themen"] if len(t["gruppen"]) > 5]
    if zu_viele: sys.exit(f"Mehr als 5 Untergruppen (nur 5 Farben): {zu_viele}")
    return bereiche


def sprites(vorhanden):
    """Wie Z.sprites, aber Clips parallel dekodiert; räumt MP3s entfallener Wolken weg. Dateien in „vorhanden“ (Offsets) bleiben, wie sie sind."""
    for f in glob.glob(os.path.join(ZIEL, "a", "*.mp3")):
        if os.path.basename(f)[:-4] not in CLIPS.pro: os.remove(f)
    CLIPS.pro = {z: x for z, x in CLIPS.pro.items() if z not in vorhanden}
    os.makedirs(Z.CACHE, exist_ok=True)
    pfade = sorted({Z.cache_pfad(x) for L in CLIPS.pro.values() for x in L})
    asyncio.run(Z.tts_alle(sorted({x for L in CLIPS.pro.values() for x in L})))
    with ThreadPoolExecutor() as pool: roh = dict(zip(pfade, pool.map(Z.pcm, pfade)))
    Z.pcm = roh.__getitem__
    return {**vorhanden, **Z.sprites()}


def alte_offsets():
    o = {}
    for f in ("index.html", "en.html"):
        f = os.path.join(ZIEL, f)
        m = os.path.exists(f) and re.search(r"window\.AUDIO = (\{.*?\});", open(f, encoding="utf-8").read())
        if m: o.update(json.loads(m[1]))
    return o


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


def bilder(bereiche):
    """src/bilder.txt → Wort: (Bildname, eindeutig). Format steht im Kopf der Datei."""
    name = lambda e: e if e in ("grau", "rosa") else "-".join(f"{ord(c):04x}" for c in e if c != "\ufe0f")
    themen, eigen, gruppe, frei, t = {x["id"][2:]: x for b in bereiche for x in b["themen"]}, {}, {}, {}, None
    for z in open(os.path.join(SRC, "bilder.txt"), encoding="utf-8"):
        z = z.strip()
        if re.fullmatch(r"# [a-z]+", z): t = z[2:]; continue
        if not z or z.startswith("#"): continue
        if z.startswith("g:"): gruppe[t] = [name(e) for e in z[2:].split()]; continue
        for x in z.split():
            w, art, e = re.fullmatch(r"([^=~]+)([=~])(.+)", x).groups()
            if not any(w == v[0] for g in themen[t]["gruppen"] for v in g["w"]): sys.exit(f"bilder.txt: {w} steht nicht in „{t}“")
            if e == "3d": eigen[w] = ("s-" + "-".join(f"{ord(c):04x}" for c in w), art == "="); continue   # eigenes Symbol aus symbole/
            if art == "=" and frei.setdefault(name(e), w) != w: sys.exit(f"bilder.txt: {e} steht mit „=“ bei {frei[name(e)]} und {w}")
            eigen[w] = (name(e), art == "=")
    o = {}
    for k, x in themen.items():
        if len(gruppe.get(k, [])) != len(x["gruppen"]): sys.exit(f"bilder.txt: „{k}“ braucht {len(x['gruppen'])} Gruppenbilder")
        for g, p in zip(x["gruppen"], gruppe[k]): o.update({v[0]: eigen.get(v[0], (p, False)) for v in g["w"]})
    fehlt = {b for b, _ in o.values() if not os.path.exists(os.path.join(ZIEL, "b", b + ".webp"))}
    if fehlt: sys.exit(f"Bilder fehlen, zuerst bilder.js laufen lassen: {' '.join(sorted(fehlt))}")
    print(f"Bilder: {sum(e for _, e in o.values())} Wörter nur mit Bild, {sum(not e for _, e in o.values())} mit deutschem Wort darunter")
    return o


def hoeren(x, text):
    return f'<div class="hf" data-hf="{x["id"]}"></div><a class="hoer" href="#hoeren" data-hoeren="{x["id"]}">{Z.PLAY}<b>{text}</b><span></span></a>'


def hsk_badge(wort):
    o = Z.hsk_badge(wort)
    if EN:
        for de, en in (("Stufe", "level"), ("nur in HSK", "only in HSK"), ("in keiner HSK-Liste", "not on any HSK list")): o = o.replace(de, en)
    return o


def thema_html(t, vor, nach, bereich, bsp, bild):
    ti, n = t["id"], sum(len(g["w"]) for g in t["gruppen"])
    heben = 4 - max(groesse(w[0]) for g in t["gruppen"] for w in g["w"])   # Fachwolken ohne Grundwörter nicht winzig setzen
    o = [f'<section class="view zk" id="v-{ti}" data-titel="{E(t["de"])}" data-z="{E(t["zh"])}" data-de="{E(t["de"])}" data-b="{bereich["id"]}" data-bz="{E(bereich["zh"])}" data-bn="{E(bereich["de"])}" hidden>',
         f'<div class="tkopf"><a class="pfad" href="#{bereich["id"]}"><span class="zh">{E(bereich["zh"])}</span> {E(bereich["de"])}</a><h1><span class="zh">{E(t["zh"])}</span> <span class="pyi">{E(P.pinyin(t["zh"]))}</span></h1>'
         f'<p>{E(t["de"])} · {n} {L("Wörter", "words")}</p></div>',
         hoeren(t, L("Wolke anhören", "Listen to this cloud")),
         f'<a class="ueben" href="#trainer" data-ueben="{ti}"><b>{L("Vokabeln trainieren", "Practice vocabulary")}</b><span>{n} {L("Wörter", "words")}</span></a>',
         f'<div class="sicht" role="group" aria-label="{L("Ansicht", "View")}"><button data-sicht="wolke">{L("Wolke", "Cloud")}</button><button data-sicht="liste">{L("Liste", "List")}</button><button data-sicht="mosaik">{L("Mosaik", "Mosaic")}</button></div>',
         f'<div class="chips" role="group" aria-label="{L("Gruppe hervorheben", "Highlight group")}">']
    o += [f'<button class="chip g{i}" data-chip="{i}" aria-pressed="false">{E(g["t"])}</button>' for i, g in enumerate(t["gruppen"], 1)]
    o.append('</div><div class="wolke"></div><div class="mosaik"></div><div class="liste">')
    for i, g in enumerate(t["gruppen"], 1):
        refs = [CLIPS.ref(ti, w[0]) for w in g["w"]]
        o.append(f'<div class="gruppe" data-g="{i}"><div class="gkopf"><h3 class="g{i}">{E(g["t"])}</h3>'
                 f'<button class="alle" data-liste="{" ".join(refs)}">{Z.PLAY}<span>{L("alle hören", "play all")}</span></button></div><ul class="vok">')
        for (hz, py, de), ref in zip(g["w"], refs):
            zl = Z.zerlegung(hz, py, "")
            vz = (f'<button class="vz zh auf" aria-expanded="false" aria-label="{L(f"Zeichen von {E(hz)} erklären", f"Explain the characters of {E(hz)}")}">{E(hz)}</button>'
                  if zl else f'<span class="vz zh">{E(hz)}</span>')
            o.append(f'<li data-a="{ref}" data-d="{CLIPS.ref(ti + L("-de", "-en"), L(Z.DE, Z.EN) + Z.de_sprech(de))}" data-s="{groesse(hz) + heben}" data-i="{bild[hz][0]}"' + (" data-iu" if bild[hz][1] else "")
                     + (f' data-b="{CLIPS.ref(*bsp[ti, hz])}"' if (ti, hz) in bsp else "") + f'>{vz}'
                     f'<span class="vm"><span class="py">{Z.py_bunt(py)}</span><span class="aus">{E(englisch.aussprache(py, P) if EN else P.aussprache(py))}</span></span>'
                     f'<span class="vd">{E(de)}</span>{hsk_badge(hz)}'
                     f'<button class="spiel" aria-label="{L("Abspielen", "Play")}: {E(hz)}">{Z.PLAY}</button>{zl}</li>')
        o.append('</ul><ul class="bsp">')
        for hz, de in g["b"]:
            o.append(f'<li class="dz" data-a="{CLIPS.ref(ti, hz)}"><div class="satz"><span class="zh">{E(hz)}</span>'
                     f'<span class="py dpy">{Z.py_bunt(P.pinyin(hz))}</span><span class="de">{E(de)}</span></div></li>')
        o.append("</ul></div>")
    o.append("</div>")
    nb = lambda x, text: f'<a class="nb" href="#{x["id"]}">{text}</a>' if x else "<span></span>"
    o.append('<nav class="zeichennav">' + nb(vor, f'← <span class="zh">{E(vor["zh"])}</span>' if vor else "")
             + f'<a class="nb mitte" href="#{bereich["id"]}">{E(bereich["de"])}</a>'
             + nb(nach, f'<span class="zh">{E(nach["zh"])}</span> →' if nach else "") + "</nav></section>")
    return "".join(o)


def seite(bereiche, bild, umfang=""):
    """index.html oder (EN) en.html ohne die Tondaten."""
    themen = [t for b in bereiche for t in b["themen"]]
    zu = {t["id"]: b for b in bereiche for t in b["themen"]}
    bsp = beispiele(themen)
    inhalt = "".join(thema_html(t, themen[i - 1] if i else None, themen[i + 1] if i + 1 < len(themen) else None, zu[t["id"]], bsp, bild)
                     for i, t in enumerate(themen))
    kachel = lambda x, unter="": (f'<a class="tk" href="#{x["id"]}"><span class="mini" aria-hidden="true"></span><span class="tkt"><b class="zh">{E(x["zh"])}</b>'
                                  f'<span>{E(x["de"])}</span>{unter}</span><span class="tkb"><i></i></span><small></small></a>')
    wolken = lambda n: f"{n} " + L("Wolken", "cloud" if n == 1 else "clouds")
    kacheln = "".join(kachel(b, f'<em>{wolken(len(b["themen"]))}</em>') for b in bereiche)
    bereich_html = "".join(
        f'<section class="view bk" id="v-{b["id"]}" data-titel="{E(b["de"])}" data-z="{E(b["zh"])}" data-de="{E(b["de"])}" hidden>'
        f'<div class="tkopf"><h1><span class="zh">{E(b["zh"])}</span> <span class="pyi">{E(P.pinyin(b["zh"]))}</span></h1><p>{E(b["de"])}</p></div>{hoeren(b, L("Ganzen Bereich anhören", "Listen to the whole topic"))}'
        f'<a class="ueben" href="#trainer" data-ueben="{b["id"]}"><b>{L("Ganzen Bereich üben", "Practice the whole topic")}</b><span></span></a>'
        f'<nav class="tks">{"".join(kachel(t) for t in b["themen"])}</nav></section>' for b in bereiche)
    woerter = {w[0] for t in themen for g in t["gruppen"] for w in g["w"]}
    print(f"{L('Deutsch', 'Englisch')}: {len(bereiche)} Bereiche, {len(themen)} Wolken, {len(woerter)} Wörter, davon {len(bsp)} mit Beispielsatz")
    h = vorlage(open(os.path.join(WEB, "index.tpl.html"), encoding="utf-8").read())
    for k, v in {"KACHELN": kacheln, "INHALT": bereich_html + inhalt, "UMFANG": umfang, "BEREICHE": str(len(bereiche)), "THEMEN": str(len(themen)), "WOERTER": str(len(woerter)),
                 "HELL": json.dumps(open(os.path.join(SRC, "bilder_hell.txt"), encoding="utf-8").read().split())}.items():
        h = h.replace("{{" + k + "}}", v)
    return h


def seite_en(bereiche, bild):
    global EN
    EN, Z.GLOSSE, Z.HERLEITUNG = True, englisch.glossen(SRC), {}
    en = englisch.uebersetze(bereiche, SRC)
    themen = [t for b in en for t in b["themen"]]
    fehlt = {c for t in themen for g in t["gruppen"] for w in g["w"] if len(w[0]) > 1 for c in w[0] if Z.HZ.match(c)} - set(Z.GLOSSE)
    if fehlt: sys.exit("src/en/zeichen.tsv, ohne Kurzbedeutung: " + "".join(sorted(fehlt)))
    n = sum(len(g["w"]) for t in themen for g in t["gruppen"])
    ganz = len(themen) == sum(len(b["themen"]) for b in bereiche)
    return themen, seite(en, bild, f"{n} words in {len(en)} topics and {len(themen)} clouds." if ganz else
                         f"Preview: {n} words, {len(themen)} of {sum(len(b['themen']) for b in bereiche)} clouds translated so far.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--schriften", required=True); ap.add_argument("--cache", default=os.path.join(HERE, "cache_audio"))
    ap.add_argument("--ohne-audio", action="store_true"); ap.add_argument("--neues-audio", action="store_true")
    a = ap.parse_args()
    Z.DIST, Z.CACHE, Z.FONTS = ZIEL, a.cache, a.schriften
    bereiche = lade()
    themen, bild = [t for b in bereiche for t in b["themen"]], bilder(bereiche)
    seiten = {"index.html": seite(bereiche, bild)}   # zuerst Deutsch: legt die Reihenfolge der Mandarin-Clips fest
    if P.FEHLEND: print("PINYIN-FALLBACK (prüfen, ggf. in src/pinyin.txt):", " ".join(sorted(P.FEHLEND)))
    fehlt = {c for t in themen for g in t["gruppen"] for w in g["w"] if len(w[0]) > 1 for c in w[0] if Z.HZ.match(c)} - set(Z.GLOSSE)
    if fehlt: print("OHNE KURZBEDEUTUNG (src/zeichen_de.tsv):", "".join(sorted(fehlt)))
    themen_en, seiten["en.html"] = seite_en(bereiche, bild)
    clips = {z: len(x) for z, x in CLIPS.pro.items()}
    offs = alte_offsets()
    if not a.ohne_audio:
        da = {z: o for z, o in offs.items() if clips.get(z) == len(o) and os.path.exists(os.path.join(ZIEL, "a", z + ".mp3"))}
        offs = sprites(da if a.neues_audio else {})
    falsch = [z for z, n in clips.items() if len(offs.get(z, [])) != n]
    if falsch: print("TON FEHLT ODER PASST NICHT, mit --neues-audio bauen:", " ".join(falsch))
    ton = {"index.html": [t["id"] + x for t in themen for x in ("", "-de")], "en.html": [t["id"] + x for t in themen_en for x in ("", "-en")]}
    for name, h in seiten.items():
        h = seiten[name] = h.replace("{{AUDIO}}", json.dumps({z: offs[z] for z in ton[name] if z in offs}, separators=(",", ":")))
        open(os.path.join(ZIEL, name), "w", encoding="utf-8").write(h)
    css = open(os.path.join(ZEI, "web", "app.css"), encoding="utf-8").read() + open(os.path.join(WEB, "wolken.css"), encoding="utf-8").read()
    open(os.path.join(ZIEL, "app.css"), "w", encoding="utf-8").write(css)
    js = open(os.path.join(WEB, "app.js"), encoding="utf-8").read()
    open(os.path.join(ZIEL, "app.js"), "w", encoding="utf-8").write(js)
    Z.fonts("".join(seiten.values()) + js)
    offline(ZIEL)
    print(f"fertig: {sum(clips.values())} Clips -> {ZIEL}")


if __name__ == "__main__":
    main()
