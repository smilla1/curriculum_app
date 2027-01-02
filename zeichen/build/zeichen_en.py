#!/usr/bin/env python3
"""Englische Fassung der Zeichen-App: schreibt ../english.html und ../manifest-english.json und frischt den Rahmen von ../index.html auf.

Aufruf im Repo:  AZURE_ZAEHLER=… python3 zeichen/build/zeichen_en.py [--ohne-audio]     danach: python3 zeichen/build/offline.py zeichen

Grundlage ist die veröffentlichte index.html: Pinyin, Tonfarben, HSK-Stufen und Mandarin-Ton werden unverändert übernommen (am Pinyin hängt
der gemeinsame Lernstand), nur das Deutsche wird ersetzt. Deshalb braucht dieses Skript weder Lehrbuch noch Mandarin-Aufnahmen.
Den Rahmen (Startseite, Trainer, Umschalter) liefert web/index.tpl.html, zweisprachig als [[Deutsch¦Englisch]].

Übersetzungen in src/en/: eine Datei je Thema, dieselbe Reihenfolge der Zeichen wie in src/themen/:
    @ Themenname
    # 字 | Bedeutung | Teile
    B: Bild   G: Geschichte   H: Heute   M: Merke          (¶ = neuer Absatz, *kursiv* und 字{pīnyīn} wie im Deutschen, Pinyin kommt sonst von selbst)
    == Gruppentitel ## Gruppentext
    中文 = Englisch %% Hinweis
    > 中文句子。 = Übersetzung
zeichen.tsv: Kurzbedeutung je Zeichen, herleitung.tsv: wörtliche Herleitung je Wort. Fehlt etwas, bricht das Skript ab.
ton.json: Prüfsumme und Zeitmarken je englischer Tondatei; nur Dateien mit geändertem Text werden neu aufgenommen.
"""
import glob, hashlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.join(HERE, "..", "..")
APP = os.path.join(HERE, "..")
SRC = os.path.join(HERE, "src", "en")
sys.path.insert(0, HERE)
sys.path.append(os.path.join(REPO, "wolken", "build"))
import build_zeichen as Z
from mandarin_en import aussprache

E, P = Z.E, Z.P
STIMME = (Z.EN_STIMME, Z.EN_TEMPO)


def lies(*p):
    with open(os.path.join(*p), encoding="utf-8") as f: return f.read()

def schreibe(text, *p):
    with open(os.path.join(*p), "w", encoding="utf-8", newline="\n") as f: f.write(text)

def tabelle(name): return dict(z.split("\t") for z in lies(SRC, name).splitlines() if z.strip())

def vorlage(teil):
    """[[Deutsch¦Englisch]] auflösen: teil 0 oder 1."""
    return re.sub(r"\[\[(.*?)¦(.*?)\]\]", lambda m: m[teil + 1], lies(HERE, "web", "index.tpl.html"), flags=re.S)


def lade():
    """→ {字: {thema, grund, teile, B, G, H, M, gruppen: [{t, x, w: {中文: (en, hinweis)}, b: {句: en}}]}}"""
    alle, thema, z = {}, None, None
    for f in sorted(glob.glob(os.path.join(SRC, "*.txt"))):
        for nr, l in enumerate(lies(f).splitlines(), 1):
            if not l.strip(): continue
            if l.startswith("@ "): thema = l[2:]
            elif l.startswith("# "):
                k, grund, teile = l[2:].split(" | ")
                z = alle[k] = {"thema": thema, "grund": grund, "teile": teile, "gruppen": []}
            elif l[:3] in ("B: ", "G: ", "H: ", "M: "): z[l[0]] = l[3:]
            elif l.startswith("== "):
                t, _, x = l[3:].partition(" ## ")
                z["gruppen"].append({"t": t, "x": x, "w": {}, "b": {}})
            elif " = " in l:
                a, b = l.split(" = ", 1); g = z["gruppen"][-1]
                if a.startswith("> "): g["b"][a[2:]] = b
                else: en, _, h = b.partition(" %% "); g["w"][a] = (en, h)
            else: sys.exit(f"{f}:{nr}: nicht verstanden: {l}")
    return alle


OHNE = re.compile(r"<[^>]+>")
ZHPY = re.compile(r'<span class="zh">([^<]+)</span><span class="pyi">([^<]+)</span>')
GLOSSE, HERLEITUNG = tabelle("zeichen.tsv"), tabelle("herleitung.tsv")
Z.GLOSSE = GLOSSE   # Z.glosse() wählt die Bedeutung passend zur Lesung
geraten = []


def prosa(text, *deutsch):
    """Wie Z.prosa, aber das Pinyin stammt aus der deutschen Seite: erst derselbe Absatz, dann der Rest des Zeichens."""
    vorrat = {}
    for d in deutsch:
        neu = {}
        for hz, py in ZHPY.findall(d): neu.setdefault(hz, []).append(py)
        for hz, L in neu.items(): vorrat.setdefault(hz, L)
    def ers(m):
        hz, py = m[1], m[2]
        if not py:
            L = vorrat.get(hz)
            if L: py = L.pop(0) if len(L) > 1 else L[0]
            else: py = E(P.pinyin(hz).rstrip(".")); geraten.append(f"{hz} {py}")
        return f'<span class="zh">{hz}</span><span class="pyi">{py}</span>'
    t = re.sub(r"\*(.+?)\*", r"<em>\1</em>", E(text.strip()))
    return re.sub("(" + Z.HZ.pattern + r")(?:\{([^}]+)\})?", ers, t)


def eins(muster, neu, s, n=1):
    """Ersetzt genau n Fundstellen, sonst Abbruch: Die deutsche Seite ist anders aufgebaut als erwartet."""
    s, k = re.subn(muster, (lambda m: neu) if isinstance(neu, str) else neu, s, flags=re.S)
    if k != n: sys.exit(f"{k}× statt {n}× gefunden: {muster}")
    return s


def zeichen(s, z):
    """Abschnitt eines Zeichens (HTML) ins Englische."""
    k = re.search(r'data-z="(.)"', s)[1]; zi = Z.zid(k)
    def fehlt(was): sys.exit(f"src/en, {k}: {was}")
    s = eins(r'aria-label="(.) abspielen"', lambda m: f'aria-label="Play {m[1]}"', s)
    s = eins(r'(<div class="kthema">).*?</div>', lambda m: m[1] + E(z["thema"]) + "</div>", s)
    s = eins(r'(<div class="kgrund">).*?</div>', lambda m: m[1] + E(z["grund"]) + "</div>", s)
    s = eins(r" · (\d+) Striche · (?:Langzeichen|keine Langform)", lambda m: f" · {m[1]} stroke{'s' * (m[1] != '1')} · " + ("traditional" if "Langz" in m[0] else "same in traditional"), s)
    # Erklärung
    box = re.search(r'<div class="box erkl">.*?</div>', s, re.S)[0]
    ab = dict(re.findall(r"<h4>(.*?)</h4>(.*?)(?=<h4>|<p class=\"merke\"|</div>)", box, re.S))
    merke = re.search(r'<p class="merke">.*?</p>', box)
    teile = re.search(r'<p class="teile">.*?</p>', box)
    o = ['<div class="box erkl"><h3>About the character <span class="zh">汉字故事</span></h3>']
    if z["teile"]: o.append(f'<p class="teile">{prosa(z["teile"], teile[0] if teile else "", s)}</p>')
    for feld, de, en in (("B", "Bild und Bedeutung", "Picture and meaning"), ("G", "Geschichte", "History"), ("H", "Heute", "Today")):
        if (feld in z) != (de in ab): fehlt(de)
        if feld in z: o.append(f"<h4>{en}</h4><p>" + re.sub(r"\s*¶\s*", "</p><p>", prosa(z[feld], ab[de], s)) + "</p>")
    if ("M" in z) != bool(merke): fehlt("Merke")
    if merke: o.append(f'<p class="merke">{prosa(z["M"], merke[0], s)}</p>')
    s = s.replace(box, "".join(o) + "</div>")
    s = eins(r'<span class="h2de">Wortfamilie von .</span>', f'<span class="h2de">Word family of {k}</span>', s)
    # Wortgruppen
    teil = re.split(r'(?=<div class="gruppe">|<a class="ueben")', s)
    if len(teil) - 2 != len(z["gruppen"]): fehlt(f"{len(teil) - 2} Gruppen erwartet")
    for i, g in enumerate(z["gruppen"], 1):
        teil[i] = gruppe(teil[i], g, k, zi, s, fehlt)
    s = "".join(teil)
    s = eins(r"<b>Vokabeln trainieren</b><span>(\d+) Wörter</span>", lambda m: f"<b>Practice vocabulary</b><span>{m[1]} words</span>", s)
    s = eins(r'href="#start">Übersicht</a>', 'href="#start">Overview</a>', s)
    return hsk(s)


def hsk(s):
    s = re.sub(r'title="HSK 2\.0, Stufe (\d)"', r'title="HSK 2.0, level \1"', s)
    s = re.sub(r'title="nur in HSK 3\.0, Stufe ([\w–-]+)"', r'title="only in HSK 3.0, level \1"', s)
    return s.replace('title="in keiner HSK-Liste"', 'title="not on any HSK list"')


def gruppe(s, g, k, zi, ganz, fehlt):
    s = eins(r'(<div class="gkopf"><h3>)(.*?)</h3>', lambda m: m[1] + prosa(g["t"], m[2], ganz) + "</h3>", s)
    s = eins(r"<span>alle hören</span>", "<span>play all</span>", s)
    if ('<p class="gtext">' in s) != bool(g["x"]): fehlt(f"Gruppentext „{g['t']}“")
    if g["x"]: s = eins(r'<p class="gtext">(.*?)</p>', lambda m: f'<p class="gtext">{prosa(g["x"], m[1], ganz)}</p>', s)
    worte, saetze = dict(g["w"]), dict(g["b"])
    def wort(m):
        li = m[0]
        zh = OHNE.sub("", re.search(r'<(button|span) class="vz zh.*?</\1>', li)[0])
        if zh not in worte: fehlt(f"{zh} nicht übersetzt")
        en, hinweis = worte.pop(zh)
        py = OHNE.sub("", re.search(r'<span class="vm"><span class="py">(.*?)</span><span class="aus">', li)[1])
        li = eins(r'data-d="[^"]*"', f'data-d="{Z.CLIPS.ref(zi + "-en", Z.EN + Z.de_sprech(en))}"', li)
        li = li.replace(f'aria-label="Zeichen von {zh} erklären"', f'aria-label="Explain the characters of {zh}"')
        li = eins(r'aria-label="Abspielen: [^"]*"', f'aria-label="Play: {zh}"', li)
        li = eins(r'(<span class="aus">).*?</span>', lambda x: x[1] + E(aussprache(py, P)) + "</span>", li)
        alt = re.search(r'<span class="vd">(.*?)</span>(?=<span class="hsk)', li)[1]
        if ('class="wa"' in alt) != bool(hinweis): fehlt(f"Hinweis bei {zh}")
        h = f'<span class="wa">{prosa(hinweis, alt, ganz)}</span>' if hinweis else ""
        li = eins(r'<span class="vd">.*?</span>(?=<span class="hsk)', f'<span class="vd">{E(en)}{h}</span>', li)
        def zg(x):
            if x[2] not in GLOSSE: fehlt(f"{x[2]} fehlt in zeichen.tsv")
            return x[1] + E(Z.glosse(x[2], OHNE.sub("", x[3]))) + "</span>"
        li = re.sub(r'(<span class="zt[^"]*"><span class="zh">(.)</span> <span class="py">((?:<span class="t\d">[^<]*</span>|[^<])*)</span> <span class="zg">)[^<]*</span>', zg, li)
        if 'class="herl"' in li:
            if zh not in HERLEITUNG: fehlt(f"{zh} fehlt in herleitung.tsv")
            li = eins(r'<span class="herl">.*?</span>', f'<span class="herl">→ {E(HERLEITUNG[zh])}</span>', li)
        return li
    s = re.sub(r'<li data-a="[^"]*" data-d=.*?</li>', wort, s, flags=re.S)
    def satz(m):
        zh = OHNE.sub("", re.search(r'<div class="satz"><span class="zh">(.*?)</span><span class="py dpy">', m[0])[1])
        if zh not in saetze: fehlt(f"{zh} nicht übersetzt")
        return eins(r'(<span class="de">).*?</span>', lambda x: x[1] + E(saetze.pop(zh)) + "</span>", m[0])
    s = re.sub(r'<li class="dz".*?</li>', satz, s, flags=re.S)
    if worte or saetze: fehlt(f"zu viel: {list(worte) + list(saetze)}")
    return s


def uebersicht(s, alle):
    erste = iter(dict.fromkeys(z["thema"] for z in alle.values()))
    s = re.sub(r'(<span class="h2de">).*?( · \d+</span>)', lambda m: m[1] + E(next(erste)) + m[2], s)
    def kachel(m):
        z = alle[m[2]]
        py = re.search(r'<span class="kp">(.*?)</span>', m[0])[1]
        t = eins(r'data-such="[^"]*"', f'data-such="{m[2]} {P._plain(py)} {py} {E(z["grund"].lower())}"', m[0])
        return eins(r'(<span class="kd">).*?</span>', lambda x: x[1] + E(re.split("[,;]", z["grund"])[0]) + "</span>", t)
    return re.sub(r'<a class="kachel"[^>]*data-such="([^"]*)"><span class="zh">(.)</span>.*?</a>', kachel, s)


def ton(ohne):
    """Englische Tondateien: nur Zeichen mit geändertem Text neu aufnehmen."""
    p = os.path.join(SRC, "ton.json")
    alt = json.loads(lies(p)) if os.path.exists(p) else {}
    summe = {z: hashlib.md5(json.dumps([STIMME, L], ensure_ascii=False).encode()).hexdigest()[:12] for z, L in Z.CLIPS.pro.items()}
    neu = [z for z in summe if alt.get(z, [None])[0] != summe[z] or not os.path.exists(os.path.join(APP, "a", z + ".mp3"))]
    if neu and ohne: print(f"{len(neu)} Tondateien veraltet oder nicht da (--ohne-audio)")
    elif neu:
        Z.DIST = APP
        Z.CACHE = os.environ.get("TON_CACHE", "/tmp/zeichen_en_ton")
        Z.CLIPS.pro = {z: Z.CLIPS.pro[z] for z in neu}
        for z, o in Z.sprites().items(): alt[z] = [summe[z], o]
        alt = {z: alt[z] for z in summe}
        schreibe("{\n" + ",\n".join(f'"{z}":{json.dumps(v, separators=(",", ":"))}' for z, v in sorted(alt.items())) + "\n}\n", p)
        print(f"{len(neu)} englische Tondateien aufgenommen")
    return {z: alt[z][1] for z in summe if z in alt}


def main():
    de = lies(APP, "index.html")
    i = de.index('<section class="thema">'); ueb = de[i:de.index("\n", i)]
    i = de.index('<section class="view zk"'); inhalt = de[i:de.index("\n", i)]
    audio = json.loads(re.search(r"window\.AUDIO = (.*);", de)[1])
    alle = lade()
    teile = re.findall(r'<section class="view zk".*?</section>', inhalt, re.S)
    folge = [re.search(r'data-z="(.)"', t)[1] for t in teile]
    if folge != list(alle): sys.exit("src/en: andere Zeichen oder andere Reihenfolge als in index.html")
    en = "".join(zeichen(t, alle[k]) for t, k in zip(teile, folge))
    if geraten: print("Pinyin nicht aus der deutschen Seite:", "; ".join(dict.fromkeys(geraten)))
    offs = {z: o for z, o in audio.items() if not z.endswith("-de")} | ton("--ohne-audio" in sys.argv)
    for teil, name, u, h, a in ((0, "index.html", ueb, inhalt, audio), (1, "english.html", uebersicht(ueb, alle), en, offs)):
        schreibe(vorlage(teil).replace("{{UEBERSICHT}}", u).replace("{{INHALT}}", h).replace("{{ANZAHL}}", str(len(alle)))
                 .replace("{{AUDIO}}", json.dumps(a, separators=(",", ":"))), APP, name)
    m = json.loads(lies(APP, "manifest.json"))
    m.update(name="汉字 – Characters & Word Families", start_url="english.html", lang="en")
    schreibe(json.dumps(m, ensure_ascii=False, indent=2), APP, "manifest-english.json")
    for d in ("app.js", "app.css"): schreibe(lies(HERE, "web", d), APP, d)
    print(f"fertig: {len(alle)} Zeichen, {sum(len(L) for L in Z.CLIPS.pro.values())} englische Clips")


if __name__ == "__main__":
    main()
