#!/usr/bin/env python3
"""Zeichen & Wortfamilien: baut die Web-App aus src/themen/*.yaml.

Pro Zeichen: Herkunft (bild / geschichte / heute / merke), Wortgruppen mit Pinyin, deutscher Umschrift,
HSK-Stufe und Beispielsätzen. Audio: Microsoft Xiaoxiao über Azure (-15 %), pro Zeichen eine MP3 mit allen Clips
(Sprite, Offsets im HTML), abgespielt über Web Audio.

Aufruf: python3 -I build_zeichen.py [--ohne-audio]
Ausgabe: dist/ (index.html, app.css, app.js, fonts/, a/) und Zeichen_App.zip
"""
import asyncio, glob, hashlib, html, json, os, re, shutil, subprocess, sys, unicodedata
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "src")
DIST = os.path.join(HERE, "dist")
CACHE = os.path.join(HERE, "cache_audio")
FONTS = os.path.join(HERE, "..", "lehrbuch", "src", "fonts")
sys.path.insert(0, SRC)
import yaml
import pinyin_tools as P
sys.path.insert(0, os.path.join(HERE, "..", "..", "build"))
from azure_tts import sprich

STIMME, TEMPO = "zh-CN-XiaoxiaoNeural", "-15%"
DE_STIMME, DE_TEMPO = "de-DE-AmalaNeural", "-10%"   # wie im Lehrbuch (Wahl Thomas 19.12.2026)
DE = "DE|"                                          # Präfix: deutscher Clip für den Trainer
EN = "EN|"                                          # Präfix: englischer Clip (english.html)
EN_STIMME, EN_TEMPO = "en-US-AvaNeural", "-10%"
ZH = "ZH|"                                          # Präfix: Chinesisch als Muttersprache, normales Tempo (en.html)
GESCH = "GESCH|"                                    # Präfix: Geschichten der Wortwolken, 80 % des Lerntempos (Wunsch Thomas 28.12.2026)
GESCH_EN = "GESCHEN|"                               # dasselbe auf Englisch (en.html)
AUSSPRACHE = {}   # Text → SAPI-Pinyin („huan 2“) für Zeichen, bei denen die Stimme sonst die falsche Lesung rät
SR = 24000
PAUSE = 0.45
HZ = re.compile(r"[\u3400-\u9fff\u2e80-\u2fdf]+")
E = html.escape


# ---------- Stammdaten ----------
def tsv(name, n):
    t = {}
    for z in open(os.path.join(SRC, name), encoding="utf-8"):
        if z.startswith("#") or not z.strip(): continue
        f = z.rstrip("\n").split("\t")
        t[f[0]] = f[1:n + 1]
    return t

HSK = tsv("hsk_stufen.tsv", 2)
STRICHE = {k: int(v[0]) for k, v in tsv("striche.tsv", 1).items()}
GLOSSE = {k: v[0] for k, v in tsv("zeichen_de.tsv", 1).items()}       # 字 → kurze deutsche Bedeutung
HERLEITUNG = {k: v[0] for k, v in tsv("herleitung.tsv", 1).items()}   # Wort → wörtliche Herleitung

def trad(z):
    from opencc import OpenCC
    return OpenCC("s2t").convert(z)

def hsk_badge(wort):
    alt, neu = HSK.get(wort, ("", ""))
    if alt:
        ziel = " ziel" if alt in ("3", "4") else ""
        return f'<span class="hsk{ziel}" title="HSK 2.0, Stufe {alt}">HSK {alt}</span>'
    if neu:
        return f'<span class="hsk neu" title="nur in HSK 3.0, Stufe {neu}">3.0·{neu}</span>'
    return '<span class="hsk leer" title="in keiner HSK-Liste">–</span>'


def normal(e):
    """Kurze und lange Schlüssel vereinheitlichen."""
    g = lambda *ks, d=None: next((e[k] for k in ks if k in e), d)
    n = {"z": g("z", "zeichen"), "py": g("py"), "grund": g("grund", "de"), "teile": g("teile", d=""),
         "bild": g("bild", "text", d=""), "geschichte": g("geschichte", d=""), "heute": g("heute", d=""),
         "merke": g("merke", d=""), "trad": g("trad")}
    n["gruppen"] = []
    for gr in g("gruppen", d=[]):
        gg = lambda *ks, d=None: next((gr[k] for k in ks if k in gr), d)
        n["gruppen"].append({"t": gg("t", "titel"), "x": gg("x", "text", d=""),
                             "w": gg("w", "woerter", d=[]), "b": gg("b", "beispiele", d=[])})
    if not n["trad"]: n["trad"] = trad(n["z"])
    return n


# ---------- Audio ----------
class Clips:
    """Sammelt pro Zeichen die Texte in Abspielreihenfolge."""
    def __init__(self): self.pro = {}
    def ref(self, zid, text):
        L = self.pro.setdefault(zid, [])
        if text not in L: L.append(text)
        return f"{zid}:{L.index(text)}"

CLIPS = Clips()

def stimme(text):
    if text.startswith(DE): return DE_STIMME, DE_TEMPO, text[len(DE):]
    if text.startswith(EN): return EN_STIMME, EN_TEMPO, text[len(EN):]
    if text.startswith(ZH): return STIMME, "+0%", text[len(ZH):]
    if text.startswith(GESCH_EN): return EN_STIMME, "-28%", text[len(GESCH_EN):]
    if text.startswith(GESCH): return STIMME, "-32%", text[len(GESCH):]
    return STIMME, TEMPO, text

def cache_pfad(text):
    st, te, t = stimme(text)
    return os.path.join(CACHE, hashlib.md5((st + te + t + AUSSPRACHE.get(text, "")).encode()).hexdigest()[:12] + ".wav")

def de_sprech(de):
    """Deutsche Bedeutung so, wie sie vorgelesen wird: ohne Klammern und Auslassungszeichen."""
    t = re.sub(r"\s*\([^)]*\)", "", de).replace(";", ",").replace("…", "").replace("~", "")
    return re.sub(r"\s+", " ", t).strip(" ,")

def lesungen(themen):
    """Kopfzeichen mit mehreren Lesungen: der Stimme die Lesung der App vorgeben (长 cháng, nicht zhǎng)."""
    from pypinyin import pinyin, Style
    for z in (z for t in themen for z in t[2]):
        p = unicodedata.normalize("NFD", z["py"]); ton = [n for c in p for n, m in enumerate("\u0304\u0301\u030c\u0300", 1) if c == m]
        silbe = re.sub("[^a-z]", "", p)
        if len(ton) == 1 and "\u0308" not in p and " " not in p.strip() and len(pinyin(z["z"], heteronym=True, style=Style.TONE3)[0]) > 1:
            AUSSPRACHE[z["z"]] = f"{silbe} {ton[0]}"

async def tts_alle(texte):
    offen = {cache_pfad(t): t for t in texte if not os.path.exists(cache_pfad(t))}
    with ThreadPoolExecutor(10) as pool:   # Azure Speech, Tarif S0 (Rechte für den Verkauf), Technik in build/azure_tts.py
        list(pool.map(lambda x: sprich(stimme(x[1])[2], x[0], *stimme(x[1])[:2], AUSSPRACHE.get(x[1])), offen.items()))

def pcm(p):
    import numpy as np
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", p, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                       capture_output=True, check=True)
    x = np.frombuffer(r.stdout, dtype=np.int16)
    idx = np.where(np.abs(x) > 300)[0]
    return x[max(0, idx[0] - 240): idx[-1] + 1200] if len(idx) else x

def sprites():
    """Pro Zeichen eine MP3; gibt {zid: [[start, dauer], ...]} zurück."""
    import numpy as np
    os.makedirs(CACHE, exist_ok=True); os.makedirs(os.path.join(DIST, "a"), exist_ok=True)
    alle = sorted({t for L in CLIPS.pro.values() for t in L})
    asyncio.run(tts_alle(alle))
    offs = {}
    stille = np.zeros(int(SR * PAUSE), dtype=np.int16)
    for zid, L in CLIPS.pro.items():
        teile, pos, o = [], 0, []
        for t in L:
            x = pcm(cache_pfad(t))
            o.append([round(pos / SR, 3), round(len(x) / SR, 3)])
            teile += [x, stille]; pos += len(x) + len(stille)
        roh = np.concatenate(teile).tobytes()
        ziel = os.path.join(DIST, "a", zid + ".mp3")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-",
                        "-c:a", "libmp3lame", "-b:a", "48k", ziel], input=roh, check=True)
        offs[zid] = o
    return offs


# ---------- HTML ----------
def py_bunt(py):
    o = []
    for teil in re.split(r"(\s+)", py):
        if not teil.strip(): o.append(teil); continue
        m = re.match(r"^([(“„]*)(.*?)([.,!?;:…“”)]*)$", teil)
        vor, wort, nach = m.groups()
        sil = P._silben(wort) if wort else None
        if not sil: o.append(E(teil)); continue
        o.append(E(vor)); rest = wort
        for s in sil:
            i = rest.find(s)
            o.append(E(rest[:i]) + f'<span class="t{P.ton(s)}">{E(s)}</span>'); rest = rest[i + len(s):]
        o.append(E(rest + nach))
    return "".join(o)

def hz_mark(text, k):
    return "".join(f'<span class="k">{E(c)}</span>' if c == k else E(c) for c in text)

def prosa(text):
    t = E(str(text).strip())
    t = re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)
    # 字{pīnyīn} = Pinyin von Hand vorgeben (Mehrfachlesungen im Fließtext)
    def ers(m):
        hz = m.group(1); py = m.group(2) or P.pinyin(hz).rstrip(".")
        return f'<span class="zh">{hz}</span><span class="pyi">{E(py)}</span>'
    return re.sub("(" + HZ.pattern + r")(?:\{([^}]+)\})?", ers, t)

PLAY = '<svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg>'

def zid(k): return f"z-{ord(k):x}"

def silben_je_zeichen(wort, py):
    """Pinyin-Silbe zu jedem Zeichen des Worts (Lesung im Wortzusammenhang)."""
    hz = [c for c in wort if HZ.match(c)]
    roh = re.sub(r"[\s'’\-.,!?，。]", "", py)
    sil = P._silben(roh.lower()) or []
    if len(sil) == len(hz): return dict(zip(range(len(hz)), sil))
    if hz and hz[-1] == "儿" and len(sil) == len(hz) - 1 and sil and sil[-1].endswith("r"):
        sil = sil[:-1] + [sil[-1][:-1], "r"]
        return dict(zip(range(len(hz)), sil))
    return {i: P.pinyin(c).rstrip(".").lower() for i, c in enumerate(hz)}

LESUNG = re.compile(r"\s*\(([a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü]+)\)\s*$")

def glosse(c, silbe):
    """Kurzbedeutung passend zur Lesung im Wort: Teile mit (pīnyīn) nur, wenn die Silbe passt."""
    g = GLOSSE.get(c, "?")
    teile = [t.strip() for t in g.split(";")]
    mit = [(LESUNG.search(t), t) for t in teile]
    treffer = [LESUNG.sub("", t) for m, t in mit if m and m.group(1) == silbe]
    if treffer: return "; ".join(treffer)
    ohne = [t for m, t in mit if not m]
    return "; ".join(ohne) if ohne else "; ".join(LESUNG.sub("", t) for t in teile)

def zerlegung(wort, py, k):
    """Aufklappzeile unter einem Wort: jedes Zeichen mit Lesung und Kurzbedeutung, ggf. Herleitung."""
    hz = [c for c in wort if HZ.match(c)]
    if len(hz) < 2: return ""
    sil = silben_je_zeichen(wort, py)
    teile = []
    for i, c in enumerate(hz):
        kl = "zt k" if c == k else "zt"
        teile.append(f'<span class="{kl}"><span class="zh">{E(c)}</span> <span class="py">{py_bunt(sil[i])}</span> '
                     f'<span class="zg">{E(glosse(c, sil[i]))}</span></span>')
    o = '<span class="plus">+</span>'.join(teile)
    her = HERLEITUNG.get(wort)
    if her: o += f'<span class="herl">→ {E(her)}</span>'
    return f'<div class="zerl" hidden>{o}</div>'

def zeichen_html(z, vor, nach, thema):
    k = z["z"]; zi = zid(k)
    o = [f'<section class="view zk" id="v-{zi}" data-titel="{E(k)} {E(z["py"])}" data-z="{E(k)}" data-py="{E(z["py"])}" hidden>']
    trad = f' · Langzeichen <span class="zh">{E(z["trad"])}</span>' if z["trad"] != k else " · keine Langform"
    o.append(f'<div class="kopf"><button class="gross" data-a="{CLIPS.ref(zi, k)}" aria-label="{E(k)} abspielen">'
             f'<span class="zh">{E(k)}</span></button><div class="kinfo">'
             f'<div class="kthema">{E(thema)}</div>'
             f'<div class="kpy">{py_bunt(z["py"])}</div><div class="kgrund">{E(z["grund"])}</div>'
             f'<div class="kmeta">{hsk_badge(k)} · {STRICHE.get(k, "?")} Striche{trad}</div></div></div>')
    o.append('<div class="box erkl"><h3>Zeichen erklärt <span class="zh">汉字故事</span></h3>')
    if z["teile"]: o.append(f'<p class="teile">{prosa(z["teile"])}</p>')
    for feld, titel in [("bild", "Bild und Bedeutung"), ("geschichte", "Geschichte"), ("heute", "Heute")]:
        if not z[feld]: continue
        o.append(f"<h4>{titel}</h4>")
        o += [f"<p>{prosa(a)}</p>" for a in str(z[feld]).strip().split("\n") if a.strip()]
    if z["merke"]: o.append(f'<p class="merke">{prosa(z["merke"])}</p>')
    o.append("</div>")
    o.append(f'<h2><span class="zh">词语</span><span class="h2de">Wortfamilie von {E(k)}</span></h2>')
    for g in z["gruppen"]:
        refs = [CLIPS.ref(zi, w[0]) for w in g["w"]]
        o.append(f'<div class="gruppe"><div class="gkopf"><h3>{prosa(g["t"])}</h3>'
                 f'<button class="alle" data-liste="{" ".join(refs)}">{PLAY}<span>alle hören</span></button></div>')
        if g["x"]: o.append(f'<p class="gtext">{prosa(g["x"])}</p>')
        o.append('<ul class="vok">')
        for w in g["w"]:
            py = w[3] if len(w) > 3 and w[3] else P.pinyin(w[0])
            hinweis = f'<span class="wa">{prosa(w[2])}</span>' if len(w) > 2 and w[2] else ""
            zl = zerlegung(w[0], py, k)
            vz = (f'<button class="vz zh auf" aria-expanded="false" aria-label="Zeichen von {E(w[0])} erklären">'
                  f'{hz_mark(w[0], k)}</button>') if zl else f'<span class="vz zh">{hz_mark(w[0], k)}</span>'
            o.append(f'<li data-a="{CLIPS.ref(zi, w[0])}" data-d="{CLIPS.ref(zi + "-de", DE + de_sprech(w[1]))}">{vz}'
                     f'<span class="vm"><span class="py">{py_bunt(py)}</span><span class="aus">{E(P.aussprache(py))}</span></span>'
                     f'<span class="vd">{E(w[1])}{hinweis}</span>{hsk_badge(w[0])}'
                     f'<button class="spiel" aria-label="Abspielen: {E(w[0])}">{PLAY}</button>{zl}</li>')
        o.append("</ul>")
        if g["b"]:
            o.append('<ul class="bsp">')
            for b in g["b"]:
                o.append(f'<li class="dz" data-a="{CLIPS.ref(zi, b[0])}"><div class="satz"><span class="zh">{hz_mark(b[0], k)}</span>'
                         f'<span class="py dpy">{py_bunt(P.pinyin(b[0]))}</span><span class="de">{E(b[1])}</span></div></li>')
            o.append("</ul>")
        o.append("</div>")
    o.append(f'<a class="ueben" href="#trainer" data-ueben="{zi}"><b>Vokabeln trainieren</b><span>{sum(len(g["w"]) for g in z["gruppen"])} Wörter</span></a>')
    nav = ['<span></span>' if not vor else f'<a class="nb" href="#{zid(vor["z"])}">← <span class="zh">{E(vor["z"])}</span> {E(vor["py"])}</a>',
           '<a class="nb mitte" href="#start">Übersicht</a>',
           '<span></span>' if not nach else f'<a class="nb" href="#{zid(nach["z"])}"><span class="zh">{E(nach["z"])}</span> {E(nach["py"])} →</a>']
    o.append(f'<nav class="zeichennav">{"".join(nav)}</nav></section>')
    return "".join(o)


def lade():
    themen = []
    for f in sorted(glob.glob(os.path.join(SRC, "themen", "*.yaml"))):
        d = yaml.safe_load(open(f, encoding="utf-8"))
        themen.append((d["thema"], d.get("thema_zh", ""), [normal(e) for e in d["zeichen"]]))
    return themen


def seite(themen):
    flach = [(z, t) for t, _, zs in themen for z in zs]
    doppelt = {z["z"] for z, _ in flach if sum(1 for y, _ in flach if y["z"] == z["z"]) > 1}
    if doppelt: sys.exit(f"Doppelte Zeichen: {doppelt}")
    uebersicht = []
    for t, tzh, zs in themen:
        kach = "".join(f'<a class="kachel" href="#{zid(z["z"])}" data-such="{E(z["z"] + " " + P._plain(z["py"]) + " " + z["py"] + " " + z["grund"].lower())}">'
                       f'<span class="zh">{E(z["z"])}</span><span class="kp">{E(z["py"])}</span>'
                       f'<span class="kd">{E(z["grund"].split(",")[0])}</span></a>' for z in zs)
        uebersicht.append(f'<section class="thema"><h2><span class="zh">{E(tzh)}</span><span class="h2de">{E(t)} · {len(zs)}</span></h2>'
                          f'<nav class="kacheln">{kach}</nav></section>')
    inhalt = "".join(zeichen_html(z, flach[i - 1][0] if i else None, flach[i + 1][0] if i + 1 < len(flach) else None, t)
                     for i, (z, t) in enumerate(flach))
    tpl = open(os.path.join(HERE, "web", "index.tpl.html"), encoding="utf-8").read()
    tpl = re.sub(r"\[\[(.*?)¦.*?\]\]", r"\1", tpl, flags=re.S)   # [[Deutsch¦Englisch]], Englisch baut zeichen_en.py
    return (tpl.replace("{{UEBERSICHT}}", "".join(uebersicht)).replace("{{INHALT}}", inhalt)
               .replace("{{ANZAHL}}", str(len(flach)))), len(flach)


def fonts(text):
    from fontTools import subset
    import schriften   # liegt neben diesem Skript
    out = os.path.join(DIST, "fonts"); os.makedirs(out, exist_ok=True)
    zeichen = set(text) | set(chr(c) for c in range(0x20, 0x250)) | set("·–—…“”„‘’←→↑✓✗、。，！？：；（）")
    zeichen = "".join(sorted(c for c in zeichen if ord(c) >= 0x20))
    for w, name in [(300, "Light"), (400, "Normal"), (700, "Bold")]:
        opt = subset.Options(); opt.flavor = "woff2"; opt.layout_features = ["*"]
        f = subset.load_font(os.path.join(FONTS, f"SourceHanSansCN-{name}.otf"), opt)
        s = subset.Subsetter(opt); s.populate(text=zeichen); s.subset(f)
        subset.save_font(f, os.path.join(out, f"shs-{w}.woff2"), opt); schriften.verschmelze(os.path.join(out, f"shs-{w}.woff2"))
    schriften.handschriften(out, FONTS)
    opt = subset.Options(); opt.flavor = "woff2"
    f = subset.load_font(os.path.join(FONTS, "NotoSans.ttf"), opt)
    s = subset.Subsetter(opt); s.populate(text="‚‘’„“”–—…"); s.subset(f)
    subset.save_font(f, os.path.join(out, "zitat.woff2"), opt)


def main():
    ohne_audio = "--ohne-audio" in sys.argv
    if os.path.isdir(DIST): shutil.rmtree(DIST)
    os.makedirs(DIST)
    themen = lade()
    lesungen(themen)
    h, n = seite(themen)
    if P.FEHLEND: print("PINYIN-FALLBACK:", " ".join(sorted(P.FEHLEND)))
    offs = {} if ohne_audio else sprites()
    h = h.replace("{{AUDIO}}", json.dumps(offs, separators=(",", ":")))
    open(os.path.join(DIST, "index.html"), "w", encoding="utf-8").write(h)
    for f in ("app.css", "app.js"):
        shutil.copy(os.path.join(HERE, "web", f), DIST)
    fonts(h)
    zipf = os.path.join(HERE, "Zeichen_App.zip")
    if os.path.exists(zipf): os.remove(zipf)
    shutil.make_archive(zipf[:-4], "zip", DIST)
    print(f"fertig: {n} Zeichen, {sum(len(v) for v in CLIPS.pro.values())} Clips -> {DIST}")


if __name__ == "__main__":
    main()
