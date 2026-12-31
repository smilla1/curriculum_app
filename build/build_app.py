"""Lehrbuch als mobile Web-App (PWA) bauen.
Aufruf: python3 -I build_app.py [AUSGABE]   (Standard: ./dist neben diesem Skript)
Liest je Band: ../<ordner>/src (buch.yaml, lektionen/lNN.yaml, pinyin_tools.py) und ../<ordner>/audio/LNN.
Braucht: pyyaml, pypinyin, fonttools, brotli, skia-pathops, pillow, ffmpeg.
Bände und Lektionen: Liste BAENDE."""
import os, re, sys, functools, json, html, shutil, subprocess, hashlib, yaml

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import uebungen_tippen
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, "lehrbuch", "src")  # Fonts kommen aus Band 1
WEB = os.path.join(HERE, "web")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "dist")
# (Band-Nr., Quellordner, Kurzname, View-Präfix, Audio-Unterordner, Lektionen)
BAENDE = [
    (1, "lehrbuch", "HSK 3", "", "audio", list(range(1, 26))),
    (2, "lehrbuch_hsk4", "HSK 4", "h4-", "audio/hsk4", list(range(1, 21))),
]
# Siegelzeichen für das Stempelheft: ein Zeichen je Lektion, aus dem Lektionstitel, in Lektionsreihenfolge
SIEGEL = {
    "": "家天买饭季友约病爱节旅路题工语网影城文梦穿学楼郊国",
    "h4-": "健厨钱购宠心朋婚代礼考赛房车科闻史山成望",
}
# Suchwörter je Grammatikthema: Begriffe, nach denen man sucht, die im Text aber nicht (so) stehen.
# Schlüssel: View-Präfix + Lektion + "." + Nummer des Themas (s = Kasten „Satzbau“). Bei neuen Lektionen ergänzen.
STICHWORTE = {
    "1.1": "ba-Satz Objekt Wortstellung", "1.2": "gerade eben Vergangenheit Zeitadverb", "1.s": "Ortsangabe Präposition Ortswort",
    "2.1": "gleichzeitig während Gleichzeitigkeit", "2.2": "Reihenfolge zuerst danach", "2.s": "Zeitangabe Wortstellung",
    "3.1": "Vergleich Komparativ Steigerung", "3.2": "Vergleich Gleichheit genauso", "3.s": "Preis Mengenangabe Zählwort",
    "4.1": "Resultativ Ergebniskomplement Komplement", "4.2": "Zählwort Zähleinheitswort Mengenangabe", "4.s": "Resultativkomplement Verneinung",
    "5.1": "Steigerung immer mehr", "5.2": "je desto Steigerung", "5.s": "Zustandsänderung Partikel Veränderung",
    "6.1": "sowohl als auch", "6.2": "aussehen scheinen",
    "7.1": "Bedingungssatz Konditionalsatz Bedingung falls", "7.2": "Ausnahme außerdem",
    "8.1": "Passivsatz bei-Satz Leideform", "8.2": "Zeitdauer Zeitangabe wie oft wie lange",
    "9.1": "Richtungsergänzung Komplement hin her", "9.2": "Richtungskomplement anfangen beginnen weitermachen", "9.s": "Zeitdauer Dauer",
    "10.1": "Betonung Hervorhebung Vergangenheit", "10.2": "Kausalsatz Begründung Ursache weil deshalb Zweck", "10.s": "Betonung Hervorhebung",
    "11.1": "Möglichkeitskomplement Komplement können", "11.2": "Potentialkomplement Möglichkeitskomplement Komplement", "11.s": "Potentialkomplement Wortstellung",
    "12.1": "Abstand entfernt Präposition", "12.2": "von bis nach Präposition",
    "13.1": "Vergangenheit Perfekt Aspekt Partikel Erfahrung", "13.2": "Zeitdauer Partikel", "13.s": "Zustandsänderung Partikel Veränderung",
    "14.1": "Bedingungssatz Bedingung solange", "15.1": "Konzessivsatz Gegensatz Einräumung obwohl",
    "16.2": "Präposition Thema", "16.s": "Verdopplung Reduplikation",
    "17.1": "Kausativ veranlassen", "17.2": "meinen finden glauben Meinung",
    "18.1": "Konzessivsatz Einräumung", "18.2": "Bedingung egal", "18.s": "Vergleich Komparativ",
    "19.1": "Höflichkeit Höflichkeitsform", "19.2": "Höflichkeit Höflichkeitsform", "19.s": "Höflichkeit",
    "20.1": "Zukunft Futur Absicht vorhaben", "20.2": "Bedingungssatz Konditionalsatz Bedingung", "20.s": "Futur",
    "21.1": "Verdopplung Reduplikation", "21.2": "Verdopplung Reduplikation", "21.s": "Zähleinheitswort anziehen tragen",
    "22.1": "erst schon Zeitadverb", "22.2": "wieder nochmal Wiederholung",
    "23.1": "Existenzsatz Ortsangabe", "23.2": "Ortsangabe Himmelsrichtung Lage Position", "23.s": "Ordnungszahl Etage",
    "24.1": "Zukunft Futur bald", "24.2": "Verneinung Negation", "24.s": "Zähleinheitswort",
    "25.1": "Alternative Auswahl entweder", "25.2": "Zahlwort Zehntausend Million Milliarde",
    "h4-1.1": "Bedingungssatz Bedingung", "h4-1.2": "Bedingung ansonsten", "h4-1.s": "ungefähr Mengenangabe",
    "h4-2.1": "ba-Satz Resultativkomplement", "h4-2.2": "Reihenfolge Aufzählung zuerst danach",
    "h4-3.1": "Bedingung", "h4-3.2": "Verneinung Negation", "h4-3.s": "Prozent Bruch Bruchzahl",
    "h4-4.1": "Passivsatz Leideform", "h4-4.2": "Gegensatz Verneinung", "h4-4.s": "Resultativkomplement Ergebniskomplement",
    "h4-5.1": "Kausativ veranlassen", "h4-5.2": "Verlaufsform Aspekt Partikel Dauer", "h4-5.s": "Zähleinheitswort",
    "h4-6.1": "Komplement Steigerung sehr extrem", "h4-6.s": "Komplement Partikel",
    "h4-7.1": "Fragesatz", "h4-7.2": "ursprünglich eigentlich", "h4-7.s": "Verneinung Negation",
    "h4-8.2": "Konzessivsatz Gegensatz Einräumung", "h4-8.s": "Reduplikation", "h4-9.1": "Präposition", "h4-9.2": "Gegensatz",
    "h4-9.s": "Fragepronomen", "h4-11.1": "Notwendigkeit Verneinung", "h4-11.s": "Verneinung Negation",
    "h4-13.1": "Bedingungssatz Bedingung außer wenn", "h4-13.2": "Fragepronomen Indefinitpronomen",
    "h4-14.1": "Kausalsatz Begründung Ursache wegen weil", "h4-14.2": "Folge", "h4-16.2": "Vermutung scheinen",
    "h4-17.1": "Zeitangabe", "h4-17.2": "Temporalsatz Nebensatz Zeitangabe", "h4-18.1": "Vergleich Vorschlag lieber",
    "h4-20.1": "Aufzählung", "h4-20.2": "Zusammenfassung",
}
# wird von band_setzen() je Band belegt
PY = aussprache = None
FEHLEND = set()
PFX = ""
LEKTIONEN = []
LISTE = "lektionen"


def band_setzen(ordner, pfx, lektionen):
    """Pinyin-Werkzeuge des Bandes laden (jeder Band hat sein eigenes Lexikon)."""
    global PY, aussprache, PFX, LEKTIONEN, LISTE
    import importlib.util
    src = os.path.join(ROOT, ordner, "src")
    spec = importlib.util.spec_from_file_location(f"pinyin_tools_{ordner}", os.path.join(src, "pinyin_tools.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    PY, aussprache = m.pinyin, m.aussprache
    FEHLEND.update(m.FEHLEND)
    m.FEHLEND = FEHLEND
    PFX, LEKTIONEN = pfx, lektionen
    LISTE = "lektionen" + ("-" + pfx.rstrip("-") if pfx else "")
    return m

E = html.escape
HZ = r"[\u3400-\u9fff][\u3400-\u9fff\u3000-\u303f\uff00-\uffef…]*"
PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>'
PYW = re.compile(r"^\s*\(?\s*[A-Za-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü' ]*[āáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ]")


def md(s, py=True):
    """**fett**, *kursiv*, Absätze; Hanzi-Läufe bekommen Pinyin dahinter (außer es steht schon da)."""
    s = E(s.strip())
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\*(.+?)\*", r"<i>\1</i>", s)

    def rep(m):
        z = m.group(0)
        rest = re.sub(r"^(</[bi]>)+", "", m.string[m.end():])
        rest = re.sub(r"^-[^\s(]*\s*(?=\()", "", rest)  # „把-Satz (bǎ)“: Pinyin steht schon in Klammern
        p = "" if (not py or PYW.match(rest)) else f'<span class="pyi">{E(PY(z))}</span>'
        return f'<span class="zh">{z}</span>{p}'
    s = re.sub(HZ, rep, s)
    return "".join(f"<p>{p}</p>" for p in s.split("\n\n")) if "\n\n" in s else s


def zhb(s, cls=""):
    """Hanzi-Zeile mit Pinyin-Zeile darunter."""
    return f'<span class="zl {cls}"><span class="zh">{E(s)}</span><span class="py">{E(PY(s))}</span></span>'


def ist_zh(c):
    return bool(re.match(HZ, c.strip()) or re.match(r"^[✗✓]\s*[\u3400-\u9fff]", c.strip()))


def zelle(c):
    return zhb(c) if ist_zh(c) else md(c)


def saetze(text):
    return [x for x in re.findall(r"[^。！？]+[。！？]?", text.strip()) if x.strip()]


# ---------- Audio-Zeitmarken (Satzanfänge über Stille-Erkennung) ----------
@functools.lru_cache(None)
def stille(mp3, min_pause):
    """Anfänge und Enden aller Pausen in Sekunden."""
    r = subprocess.run(["ffmpeg", "-i", mp3, "-af", f"silencedetect=n=-40dB:d={min_pause}", "-f", "null", "-"],
                       capture_output=True, text=True)
    return tuple([float(x) for x in re.findall(rf"silence_{w}: (-?[0-9.]+)", r.stderr)] for w in ("start", "end"))


def satzanfaenge(mp3, n, min_pause, schritt=1, max_n=None):
    ends = stille(mp3, min_pause)[1]
    if len(ends) < n * schritt or (max_n and len(ends) > max_n):
        print(f"WARNUNG {os.path.basename(mp3)}: {len(ends)} Pausen gefunden, {n} erwartet – keine Satzsprünge")
        return None
    # 0,35 s Vorlauf: liegt noch in der Pause davor (mind. 0,7 s), fängt aber Anlaufzeit und Seek-Toleranz ab
    return [round(max(0, t - VORLAUF), 2) for t in ends[::schritt][:n]]


VORLAUF = 0.35


def cbr(src, ziel):
    """MP3 mit konstanter Bitrate neu kodieren. Bei VBR-MP3s springt Safari/iOS über die grobe
    Xing-Tabelle (1-%-Schritte) und landet bis zu ~1 s daneben; bei CBR ist Zeit = Byteposition."""
    if os.path.exists(ziel) and os.path.getmtime(ziel) >= os.path.getmtime(src):
        return  # schon kodiert: nicht neu erzeugen (sonst ändern sich alle MP3s im Repo bei jedem Build)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-map", "0:a", "-map_metadata", "0",
                    "-codec:a", "libmp3lame", "-b:a", "48k", "-ar", "24000", "-ac", "1", ziel], check=True)


# ---------- Vokabeltrainer: Wörter als Byte-Bereiche der Vokabel-MP3 ----------
RAHMEN, RAHMEN_S = 144, 576 / 24000  # 48 kbit/s CBR, 24 kHz mono: jeder MP3-Rahmen 144 Byte = 24 ms


def wortbytes(mp3, n):
    """Je Wort (Deutsch von, bis, Mandarin von, bis) als Byte-Positionen. Der Trainer lädt nur diese Stücke
    und dekodiert sie einzeln; so gibt es kein Springen im Audio, das auf iOS Wortanfänge verschluckt."""
    b = open(mp3, "rb").read()
    kopf = 0
    if b[:3] == b"ID3":
        kopf = 10 + (b[6] << 21 | b[7] << 14 | b[8] << 7 | b[9])
    info = b"Info" in b[kopf:kopf + 60]
    kopf += 192  # LAME-Info-Rahmen überspringen (enthält keinen Ton)
    rahmen = (len(b) - kopf) // RAHMEN
    if not info or any(b[kopf + i * RAHMEN] != 0xFF or b[kopf + i * RAHMEN + 1] & 0xE0 != 0xE0 for i in range(rahmen)):
        sys.exit(f"{mp3}: kein CBR mit 48 kbit/s / 24 kHz mono – Trainer kann die Wörter nicht ausschneiden")
    starts, ends = stille(mp3, 1.3)
    if starts and ends and starts[0] < ends[0]:
        starts = starts[1:]  # Stille vor dem ersten Wort
    if len(ends) < 3 * n or len(starts) < 3 * n - 1:
        sys.exit(f"{mp3}: {len(ends)} Pausen, {3 * n} erwartet – Trainer braucht alle Wörter")
    # ffmpeg zieht 1105 Samples Encoder-Vorlauf ab
    pos = lambda t: kopf + RAHMEN * min(rahmen, max(0, int((t + 1105 / 24000) / RAHMEN_S)))
    return [[p for j in (0, 1) for p in (pos(ends[3 * k + j] - 0.25), pos(starts[3 * k + j] + 0.3))] for k in range(n)]


# ---------- Lektion rendern ----------
def hoerteil(L):
    if L.get("hoerteil"):
        return L["hoerteil"]
    hu = next((u for u in L["uebungen"] if u["typ"] == "hoeren"), None)
    nr = next((i for i, u in enumerate(L["uebungen"], 1) if u["typ"] == "hoeren"), 4)
    return ([{"track": d["track"], "titel": f"Dialog {i}: {d['titel'].split('：')[-1]}"} for i, d in enumerate(L["dialoge"], 1)]
            + [{"track": 3, "titel": "Vokabeln zum Nachsprechen"}, {"track": L["lesetext"]["track"], "titel": f"Lesetext: {L['lesetext']['titel']}"},
               {"track": 5, "titel": "Grammatik: Beispielsätze zum Nachsprechen"},
               {"track": hu["track"] if hu else 6, "titel": f"Hörübung (Übung {nr})"}])


def lektion(L, tracks, tipp):
    n = L["nr"]
    sek = []  # (id, label, html)

    def h2(zh, de, track=None):
        b = f'<button class="tbtn" data-track="{track}" aria-label="Audio abspielen">{PLAY}</button>' if track else ""
        return f'<h2>{zhb(zh)}<span class="h2de">{E(de)}</span>{b}</h2>'

    # Kopf
    ziele = "".join(f"<li>{md(z)}</li>" for z in L["lernziele"])
    kopf = f"""<header class="lkopf"><div class="lk">Lektion {n} · {E(L['block'])}</div>
<h1 class="zh">{E(L['titel_zh'])}</h1><div class="py">{E(L['titel_py'])}</div><div class="de">{E(L['titel_de'])}</div>
<div class="ziele"><b>Lernziele</b><ul>{ziele}</ul></div></header>"""

    # Dialoge
    for i, d in enumerate(L["dialoge"], 1):
        t = d["track"]
        zeiten = tracks.get(t, {}).get("zeilen")
        o = [h2(d["titel"].split("：")[-1], d["titel_de"], t), f'<p class="situation">{E(d["situation"])}</p><ol class="dialog">']
        for j, (spk, z, py, de) in enumerate(d["zeilen"]):
            ts = f' data-track="{t}" data-t="{zeiten[j]}"' if zeiten else ""
            o.append(f'<li class="dz"{ts}><span class="spk"><span class="zh">{E(spk)}</span><span class="py">{E(L["sprecher"][spk]["py"])}</span></span>'
                     f'<span class="satz"><span class="zh">{E(z)}</span><span class="py dpy">{E(py)}</span><span class="de">{E(de)}</span></span></li>')
        o.append("</ol>")
        sek.append((f"dialog{i}", f"Dialog {i}", "".join(o)))

    # Wortschatz: Lupe + Zeichen + Satzbau + Kultur
    w = L["wortschatz_box"]
    o = [h2("词语", w["titel"])]
    o += [f'<div class="lupe"><div class="lw">{zhb(e["wort"])}</div><div>{md(e["text"])}</div></div>' for e in w["eintraege"]]
    if L.get("zeichen"):
        zz = L["zeichen"]
        o.append(f'<div class="box"><h3>{E(zz["titel"])} {md("汉字故事")}</h3>')
        for e in zz["eintraege"]:
            o.append(f'<div class="zeichen"><div class="gz"><span class="zh">{E(e["zeichen"])}</span><span class="py">{E(e["py"])}</span></div>'
                     f'<div><div class="teile">{md(e["teile"])}</div><p>{md(e["text"])}</p><p class="klein">{md(e["woerter"])}</p></div></div>')
        o.append("</div>")
    k = L.get("kultur")
    if k:
        o.append(f'<div class="box kultur"><h3>{md(k["titel"])}</h3>{md(k["text"])}</div>')
    sek.append(("wortschatz", "Wortschatz", "".join(o)))

    # Grammatik
    t5 = tracks.get(5, {}).get("zeilen")
    bi = 0
    stich = lambda i: f' data-w="{E(STICHWORTE[k])}"' if (k := f"{PFX}{n}.{i}") in STICHWORTE else ""  # nur für die Suche
    o = [h2("语法", "Grammatik", 5)]
    for i, g in enumerate(L["grammatik"], 1):
        o.append(f'<h3 class="gt"{stich(i)}>G{i} · {md(g["titel"])}</h3>{md(g["text"])}')
        if g.get("formel"):
            o.append(f'<div class="formel">{md(g["formel"])}</div>')
        if g.get("tabelle"):
            tb = g["tabelle"]
            o.append('<div class="scroll"><table><tr>' + "".join(f"<th>{md(h)}</th>" for h in tb["kopf"]) + "</tr>")
            o += ["<tr>" + "".join(f"<td>{zelle(c)}</td>" for c in r) + "</tr>" for r in tb["zeilen"]]
            o.append("</table></div>")
        if g.get("regeln"):
            o.append('<ul class="regeln">' + "".join(f"<li>{md(r)}</li>" for r in g["regeln"]) + "</ul>")
        if g.get("muster"):
            o.append('<div class="muster">' + "".join(
                f'<div class="mu"><div class="mf">{zelle(a)}</div><div class="mb">{md(b)}</div><div>{zelle(c)}</div></div>' for a, b, c in g["muster"]) + "</div>")
        li = []
        for z, p, d in g["beispiele"]:
            ts = f' data-track="5" data-t="{t5[bi]}"' if t5 else ""
            bi += 1
            li.append(f'<li class="dz"{ts}><span class="satz"><span class="zh">{E(z)}</span><span class="py">{E(p)}</span><span class="de">{E(d)}</span></span></li>')
        o.append('<ol class="bsp">' + "".join(li) + "</ol>")
    s = L["satzbau"]
    o.append(f'<div class="box"><h3{stich("s")}>{md(s["titel"])}</h3>{md(s["text"])}<div class="orte">')
    o += [f'<div class="ort">{zhb(a) if not b else f"<span class=zl><span class=zh>{E(a)}</span><span class=py>{E(b)}</span></span>"}'
          f'<span class="de">{E(c)}</span><span class="klein">{md(dd)}</span></div>' for a, b, c, dd in s["zeilen"]]
    o.append(f'</div><p>{md(s["hinweis"])}</p></div>')
    sek.append(("grammatik", "Grammatik", "".join(o)))

    # Lesetext
    lt = L["lesetext"]
    o = [h2(lt["titel"], "Lesetext", lt["track"]), '<div class="lesetext">']
    o += [f'<span class="ls">{zhb(x)}</span>' for x in saetze(lt["text"])]
    o.append(f'</div><p class="de lde">{E(lt["uebersetzung"])}</p><h3>Fragen zum Text</h3><ol class="fragen">')
    o += [f'<li><span class="zl"><span class="zh">{E(f)}</span><span class="py">{E(p)}</span></span><div class="loes">{zhb(a)}</div></li>' for f, p, a in lt["fragen"]]
    o.append("</ol>")
    sek.append(("lesetext", "Lesetext", "".join(o)))

    # Übungen
    zahl = lambda k: f"{k} Aufgabe" + ("n" if k != 1 else "")
    je = {u: sum(a["u"] == u for a in tipp["a"]) for u in {a["u"] for a in tipp["a"]}}  # Aufgaben je Übung
    o = [h2("练习", "Übungen"), f'<button class="tippen" data-tippen="{PFX}l{n:02d}"><b>Übungen tippen</b><span>{zahl(len(tipp["a"]))}</span></button>']
    loes = []
    for i, u in enumerate(L["uebungen"], 1):
        tb = f' <button class="tbtn klein" data-track="{u["track"]}" aria-label="Audio abspielen">{PLAY}</button>' if u.get("track") else ""
        kn = f' <button class="tippen1" data-tippen="{PFX}l{n:02d}" data-u="{i}">Tippen</button>' if i in je else ""
        o.append(f'<div class="ueb" id="{PFX}l{n}-u{i}"><h3><span class="un">Ü{i}</span>{md(u["titel"])}{tb}{kn}</h3>')
        lz = []
        if u["typ"] == "schreiben":
            o.append(f'<p>{md(u["aufgabe"])}</p><div class="loes">{zhb(u["muster"])}</div>')
            lz.append(f'<p class="klein">Musterlösung</p>{zhb(u["muster"])}')
        else:
            o.append("<ol>")
            for a, b in u["items"]:
                if u["typ"] == "uebersetzen":
                    frage, antw = f'<span class="frde">{E(a)}</span>', zelle(b)
                elif u["typ"] == "hoeren":
                    frage, antw = zhb(a), f'<b>{E(b)}</b>'
                elif u["typ"] == "luecke":
                    frage, antw = zhb(a), zhb(b)
                else:
                    frage, antw = zhb(a), zelle(b)
                o.append(f'<li>{frage}<div class="loes">{antw}</div></li>')
                lz.append(antw)
            o.append("</ol>")
        if u["typ"] == "hoeren":
            lz.append(f'<details><summary>Hörtext</summary>{zhb(u["hoertext"])}<p class="de">{E(u["hoertext_de"])}</p></details>')
        o.append("</div>")
        if u["typ"] == "schreiben":
            loes.append(f'<div class="lb"><h3>Ü{i}</h3>{"".join(lz)}</div>')
        else:
            loes.append(f'<div class="lb"><h3>Ü{i}</h3><ol>' + "".join(f"<li>{x}</li>" for x in lz if not x.startswith("<details"))
                        + "</ol>" + "".join(x for x in lz if x.startswith("<details")) + "</div>")
    sek.append(("uebungen", "Übungen", "".join(o)))

    # Hören
    o = [h2("听力", "Hörteil"), '<ul class="tracks">']
    for t in hoerteil(L):
        o.append(f'<li><button class="trk" data-track="{t["track"]}"><span class="tn">{t["track"]:02d}</span>'
                 f'<span class="tt">{md(t["titel"], py=False)}</span><span class="td">{tracks[t["track"]]["dauer"]}</span></button></li>')
    o.append("</ul>")
    sek.append(("hoeren", "Hören", "".join(o)))

    # Vokabeln
    o = [h2("生词", "Vokabeln", 3), '<ul class="vok">']
    t3 = tracks.get(3, {}).get("zeilen")
    wb = tracks[3]["bytes"]
    n_vok = len(L["vokabeln"])
    o.insert(1, f'<a class="ueben" href="#trainer" data-ueben="{PFX}l{n:02d}"><b>Diese Lektion üben</b><span>{n_vok} Wörter</span></a>')
    for k, v in enumerate(L["vokabeln"]):
        ts = f' data-b="{",".join(map(str, wb[k]))}"' + (f' data-track="3" data-t="{t3[k]}"' if t3 else "")
        o.append(f'<li{ts}><span class="vz zh">{E(v[0])}</span><span class="vm"><span class="py">{E(v[1])}</span>'
                 f'<span class="aus">{E(aussprache(v[1]))}</span></span><span class="vd">{E(v[3])}<span class="wa">{E(v[2])}</span></span></li>')
    o.append("</ul>")
    sek.append(("vokabeln", "Vokabeln", "".join(o)))

    # Lösungen
    o = [h2("答案", "Lösungen"), '<div class="lb"><h3>Fragen zum Lesetext</h3><ol>']
    o += [f"<li>{zhb(a)}</li>" for f, p, a in lt["fragen"]]
    o.append("</ol></div>")
    o += loes
    sek.append(("loesungen", "Lösungen", "".join(o)))

    nav = "".join(f'<a href="#" data-sek="{PFX}l{n}-{i}">{E(lab)}</a>' for i, lab, _ in sek)
    # Abschluss: Inhalt (Abschnitte, Stempel) zeichnet app.js nach dem gespeicherten Lernstand
    if n + 1 in LEKTIONEN:
        weiter = f'<a class="naechste" href="#{PFX}l{n + 1:02d}">Weiter zu Lektion {n + 1} →</a>'
    else:
        weiter = f'<a class="naechste" href="#{LISTE}">Zur Lektionsliste</a>'
    sek.append(("abschluss", "Abschluss", f'<div class="abschluss" aria-live="polite"></div>{weiter}'))
    nav += f'<a href="#" data-sek="{PFX}l{n}-abschluss">Abschluss</a>'
    body = kopf + "".join(f'<section id="{PFX}l{n}-{i}" data-label="{E(lab)}">{h}</section>' for i, lab, h in sek)
    return nav, body


def lektionsliste(B, fertig):
    o = []
    for b in B["bloecke"]:
        o.append(f'<h2 class="blk">{E(b["name"])}</h2><ul class="lliste">')
        for nr, zh, de, gr in b["lektionen"]:
            if nr in fertig:
                o.append(f'<li><a class="lle" href="#{PFX}l{nr:02d}"><span class="siegel" data-s="{PFX}l{nr:02d}" aria-hidden="true">{SIEGEL[PFX][nr - 1]}</span><span class="lt"><span class="zh">{E(zh)}</span>'
                         f'<span class="py">{E(PY(zh))}</span><span class="lgde">{nr}. {E(de)}</span><span class="lgr">{md(gr, py=False)}</span>'
                         f'<span class="lfort" data-f="{PFX}l{nr:02d}"></span></span></a></li>')
            else:
                o.append(f'<li><span class="lle aus"><span class="lnr">{nr}</span><span class="lt"><span class="zh">{E(zh)}</span>'
                         f'<span class="lgde">{E(de)}</span><span class="lgr">folgt in der App</span></span></span></li>')
        o.append("</ul>")
    return "".join(o)


def stempelseite(B, kurz):
    """Ein Band im Stempelheft: je Block eine Reihe Siegel."""
    o = [f'<div class="sband" data-pfx="{PFX}" data-kurz="{E(kurz)}">']
    for b in B["bloecke"]:
        name = re.sub(r"\s*\(HSK.*\)$", "", b["name"])
        o.append(f'<h2 class="blk">{E(name)}<span class="bz"></span></h2><div class="reihe">')
        for nr, zh, de, _ in b["lektionen"]:
            if nr in LEKTIONEN:
                o.append(f'<button class="siegel" data-s="{PFX}l{nr:02d}" data-nr="{nr}" data-zh="{E(zh)}" data-py="{E(PY(zh))}" data-de="{E(de)}">{SIEGEL[PFX][nr - 1]}</button>')
        o.append("</div>")
    return "".join(o) + "</div>"


# ---------- Fonts ----------
def fonts(text, out):
    from fontTools import subset
    hier = os.path.dirname(os.path.abspath(__file__))   # schriften.py: im Repo zeichen/build, im Projektordner zeichen_app
    sys.path[:0] = [os.path.join(hier, "../zeichen/build"), os.path.join(hier, "../zeichen_app")]
    import schriften
    os.makedirs(out, exist_ok=True)
    zeichen = set(text) | set(chr(c) for c in range(0x20, 0x250)) | set("·–—…“”„‘’▶❚⏸↺↻✓✗←→·、。，！？：；（）《》「」")
    zeichen = "".join(sorted(c for c in zeichen if ord(c) >= 0x20))
    for w, name in [(300, "Light"), (400, "Normal"), (700, "Bold")]:
        opt = subset.Options()
        opt.flavor = "woff2"
        opt.layout_features = ["*"]
        opt.name_IDs = ["*"]
        f = subset.load_font(os.path.join(SRC, "fonts", f"SourceHanSansCN-{name}.otf"), opt)
        s = subset.Subsetter(opt)
        s.populate(text=zeichen)
        s.subset(f)
        subset.save_font(f, os.path.join(out, f"shs-{w}.woff2"), opt); schriften.verschmelze(os.path.join(out, f"shs-{w}.woff2"))
    schriften.handschriften(out, os.path.join(SRC, "fonts"))


def icons(out):
    from PIL import Image, ImageDraw, ImageFont
    fnt = os.path.join(SRC, "fonts", "SourceHanSansCN-Bold.otf")
    for sz in (180, 192, 512):
        im = Image.new("RGB", (sz, sz), "#16130f")
        d = ImageDraw.Draw(im)
        f = ImageFont.truetype(fnt, int(sz * 0.62))
        d.text((sz / 2, sz / 2), "学", font=f, fill="#e8604c", anchor="mm")
        im.save(os.path.join(out, f"icon-{sz}.png"))


def dauer(mp3):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp3], capture_output=True, text=True)
    s = float(r.stdout.strip())
    return s, f"{int(s // 60)}:{int(s % 60):02d}"


def band(nr, ordner, kurz, pfx, aud, lektionen):
    werkzeug = band_setzen(ordner, pfx, lektionen)
    B = yaml.safe_load(open(os.path.join(ROOT, ordner, "src", "buch.yaml"), encoding="utf-8"))
    os.makedirs(os.path.join(OUT, aud), exist_ok=True)
    navs, bodies, trackdata, tippen = {}, {}, {}, {}
    for n in LEKTIONEN:
        L = yaml.safe_load(open(os.path.join(ROOT, ordner, "src", "lektionen", f"l{n:02d}.yaml"), encoding="utf-8"))
        tracks = {}
        adir = os.path.join(ROOT, ordner, "audio", f"L{n:02d}")
        for f in sorted(os.listdir(adir)):
            m = re.match(r"L\d+_T(\d+)_(\w+)\.mp3", f)
            if not m:
                continue
            t = int(m.group(1))
            ziel = f"{aud}/{f}"
            cbr(os.path.join(adir, f), os.path.join(OUT, ziel))
            sek, txt = dauer(os.path.join(adir, f))
            tracks[t] = {"datei": ziel, "dauer": txt}
        titel = {t["track"]: t["titel"] for t in hoerteil(L)}
        for t in tracks:
            tracks[t]["titel"] = f"{kurz} · L{n} · " + titel.get(t, f"Track {t}")
        for d in L["dialoge"]:
            tracks[d["track"]]["zeilen"] = satzanfaenge(os.path.join(OUT, tracks[d["track"]]["datei"]), len(d["zeilen"]), 0.5)
        nb = sum(len(g["beispiele"]) for g in L["grammatik"])
        tracks[5]["zeilen"] = satzanfaenge(os.path.join(OUT, tracks[5]["datei"]), nb, 0.9)
        # Vokabel-Track: je Wort Deutsch – Pause – Mandarin – Pause – Mandarin – Pause (alle Pausen >= 1,6 s)
        nv = len(L["vokabeln"])
        tracks[3]["zeilen"] = satzanfaenge(os.path.join(OUT, tracks[3]["datei"]), nv, 1.3, schritt=3, max_n=3 * nv + 1)
        tracks[3]["bytes"] = wortbytes(os.path.join(OUT, tracks[3]["datei"]), nv)
        tipp = tippen[f"{pfx}l{n:02d}"] = uebungen_tippen.lektion(L, pfx, werkzeug)
        navs[n], bodies[n] = lektion(L, tracks, tipp)
        trackdata[f"{pfx}{n}"] = {t: {"datei": v["datei"], "titel": v["titel"]} for t, v in tracks.items()}

    liste = (f'<div class="view" id="v-{LISTE}" data-titel="Band {nr} · {E(kurz)}" hidden><div class="inhalt">'
             f'<h1 class="seitent">Band {nr} · {E(kurz)}</h1>{lektionsliste(B, set(LEKTIONEN))}</div></div>')
    lek_html = "".join(
        f'<div class="view lektion" id="v-{pfx}l{n:02d}" data-l="{pfx}{n}" data-nr="{n}" data-band="{E(kurz)}" data-liste="{LISTE}" hidden>'
        f'<nav class="sekbar" aria-label="Abschnitte">{navs[n]}</nav><div class="inhalt">{bodies[n]}</div></div>' for n in LEKTIONEN)
    return B, liste + lek_html, trackdata, stempelseite(B, kurz), tippen


def main():
    os.makedirs(OUT, exist_ok=True)
    views, tracks, stempel, tippen = "", {}, "", {}
    for b in BAENDE:
        B, v, t, st, ti = band(*b)
        tippen.update(ti)
        stempel += st
        if b[0] == 1:
            B1 = B
            titel_py = PY(B["titel_zh"])
        views += v
        tracks.update(t)
    tpl = open(os.path.join(WEB, "index.tpl.html"), encoding="utf-8").read()
    html_out = (tpl.replace("{{BUCH_ZH}}", E(B1["titel_zh"])).replace("{{BUCH_PY}}", E(titel_py))
                .replace("{{N1}}", str(len(BAENDE[0][5]))).replace("{{N2}}", str(len(BAENDE[1][5])))
                .replace("{{STEMPEL}}", stempel).replace("{{VIEWS}}", views)
                .replace("{{TRACKS}}", json.dumps(tracks, ensure_ascii=False)))
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(html_out)
    for f in ("app.css", "app.js", "manifest.json"):
        shutil.copy(os.path.join(WEB, f), os.path.join(OUT, f))

    # Tipp-Übungen: je Satz die Byte-Position in audio/uebungen/<lektion>.mp3 (siehe vertonen.py)
    ton = json.load(open(os.path.join(HERE, "uebungen_ton.json"), encoding="utf-8"))
    for l, d in tippen.items():
        if not os.path.exists(os.path.join(OUT, "audio", "uebungen", l + ".mp3")):
            sys.exit(f"audio/uebungen/{l}.mp3 fehlt – vertonen.py ausführen")
        for a in d["a"]:
            if fehlt := [k for k in a["t"] if k not in ton[l]]:
                sys.exit(f"{l} {a['id']}: ohne Ton {fehlt} – vertonen.py ausführen")
            a["t"] = {k: ton[l][k] for k in a["t"]}
    ueb_js = "window.UEBUNGEN = {\n" + ",\n".join(f'"{l}": ' + json.dumps(d, ensure_ascii=False, separators=(",", ":")) for l, d in tippen.items()) + "\n};\n"
    open(os.path.join(OUT, "uebungen.js"), "w", encoding="utf-8").write(ueb_js)

    fonts(html_out + ueb_js + open(os.path.join(WEB, "app.js"), encoding="utf-8").read(), os.path.join(OUT, "fonts"))
    icons(OUT)

    # Service Worker mit Dateiliste + Versions-Hash (für Offline-Nutzung bei eigenem Hosting)
    dateien = []
    for d, _, fs in os.walk(OUT):
        for f in fs:
            if f != "sw.js":
                dateien.append(os.path.relpath(os.path.join(d, f), OUT).replace(os.sep, "/"))
    dateien.sort()
    h = hashlib.sha1()
    for f in dateien:
        h.update(open(os.path.join(OUT, f), "rb").read())
    sw = open(os.path.join(WEB, "sw.tpl.js"), encoding="utf-8").read()
    sw = sw.replace("{{VERSION}}", h.hexdigest()[:10]).replace("{{DATEIEN}}", json.dumps(["./"] + dateien))
    open(os.path.join(OUT, "sw.js"), "w", encoding="utf-8").write(sw)
    if FEHLEND:
        print("PINYIN-FALLBACK:", "".join(sorted(FEHLEND)))
    print("fertig:", OUT, len(dateien) + 1, "Dateien")


if __name__ == "__main__":
    main()
