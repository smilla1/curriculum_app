"""Englisch für Chinesen (en.html): liest src/en/*.txt. Gelernt wird Englisch, Übersetzung und Oberfläche sind chinesisch.

    ## menschen | People | 人物            Bereich: Kennung | englischer Titel | chinesischer Titel
    # familie | Family | 家庭              Wolke, Kennungen wie in src/themen/
    == 直系亲属                            Untergruppe
    dad /dæd/ A1 爸爸 = 爸爸               Wort /Lautschrift/ Niveau Bild = Übersetzung; „Bild“ ist das Wort aus src/themen/, dessen Bild gezeigt wird
    orange /ˈɔːrɪndʒ/ A1 橙子 #2 = 橙子    gleiches Wort in anderer Bedeutung: Nummer hinter dem Bild, bekommt eigenen Lernstand
    > My dad … = 我爸爸 …                  Beispielsatz

Wort, Lautschrift und Nummer möglichst nicht ändern, daran hängt der Lernstand (we-vok).
"""
import glob, os, re, sys

STUFEN = ["A1", "A2", "B1", "B2", "C1", "C2"]
WORT = re.compile(r"(.+?) /(.+?)/ (\S+) (\S+)(?: #(\d))?")


def lade(src, bereiche, bild, ordner):
    """→ Bereiche wie im Deutschen, w = (Englisch, Lautschrift, Chinesisch, Nummer); dazu {w: Niveau} und {w: (Bild, eindeutig)}."""
    bekannt = {x["id"] for b in bereiche for x in [b, *b["themen"]]}
    o, stufe, bilder, da = [], {}, {}, set()
    for f in sorted(glob.glob(os.path.join(src, "en", "*.txt"))):
        for nr, z in enumerate(open(f, encoding="utf-8"), 1):
            z = z.strip()
            if not z: continue
            wo = f"{os.path.basename(f)}:{nr}"
            if z.startswith("#"):
                i, en, zh = [x.strip() for x in z.lstrip("#").split("|")]
                bereich = z.startswith("## ")
                x = {"id": ("b-" if bereich else "t-") + i, "zh": en, "de": zh}
                if x["id"] not in bekannt: sys.exit(f"{wo}: unbekannte Kennung {i}")
                if bereich: o.append({**x, "themen": []})
                else: o[-1]["themen"].append({**x, "gruppen": []})
                continue
            gruppen = o[-1]["themen"][-1]["gruppen"]
            if z.startswith("== "): gruppen.append({"t": z[3:], "w": [], "b": []}); continue
            if " = " not in z: sys.exit(f"{wo}: „ = “ fehlt: {z}")
            en, zh = z.split(" = ", 1)
            if en.startswith("> "): gruppen[-1]["b"].append((en[2:], zh)); continue
            m = WORT.fullmatch(en)
            if not m or m[3] not in STUFEN or m[4] not in bild: sys.exit(f"{wo}: Lautschrift, Niveau oder Bild stimmt nicht: {z}")
            w = (m[1], m[2], zh, m[5] or "")
            if (m[1], w[3]) in da: sys.exit(f"{wo}: {m[1]} steht schon in einer Wolke, andere Bedeutung mit #2 kennzeichnen")
            da.add((m[1], w[3])); stufe[w] = m[3]
            name, eindeutig = bild[m[4]]
            for v in ("zh-", "en-"):   # Fassung mit chinesischer Beschriftung, sonst eine ohne deutsche
                if os.path.exists(os.path.join(ordner, "b", v + name + ".webp")): name = v + name; break
            bilder[w] = (name, eindeutig)
            gruppen[-1]["w"].append(w)
    return o, stufe, bilder


def beispiele(themen):
    """(Wolke, Wort) → (Wolke, Satz), zuerst aus der eigenen Wolke; auch Einzahl und Mehrzahl zählen als Treffer."""
    saetze = [(t["id"], b[0]) for t in themen for g in t["gruppen"] for b in g["b"]]
    o = {}
    for t in themen:
        for w in (w[0] for g in t["gruppen"] for w in g["w"]):
            muster = re.compile(rf"\b{re.escape(w[:-1] if w.endswith('s') else w)}s?\b", re.I)
            treffer = [s for s in saetze if muster.search(s[1])]
            if treffer: o[t["id"], w] = min(treffer, key=lambda s: s[0] != t["id"])
    return o


UNREGELMAESSIG = {x.split()[0]: x.split()[1:] for x in """
be am is are was were been being|become became|begin began begun|bite bit bitten|bleed bled|blow blew blown|break broke broken|bring brought|build built|burn burnt|buy bought
catch caught|choose chose chosen|come came|cost|cut|dig dug|do does did done|draw drew drawn|dream dreamt|drink drank drunk|drive drove driven|eat ate eaten|fall fell fallen|feed fed|feel felt
fight fought|find found|flee fled|fly flew flown|forget forgot forgotten|freeze froze frozen|get got gotten|give gave given|go goes went gone|grow grew grown|hang hung|have has had|hear heard|hide hid hidden|hit|hold held|hurt
keep kept|know knew known|lay laid|learn learnt|leave left|lend lent|let|lie lay lain lying|light lit|lose lost|make made|mean meant|meet met|pay paid|put|quit|read|ride rode ridden|ring rang rung|rise rose risen|run ran
say said|see saw seen|sell sold|send sent|set|sew sewn|shake shook shaken|shine shone|shoot shot|shut|sing sang sung|sink sank sunk|sit sat|sleep slept|speak spoke spoken|spend spent|spin spun|spread|stand stood|steal stole stolen
sweep swept|swim swam swum|take took taken|teach taught|tear tore torn|tell told|think thought|throw threw thrown|understand understood|wake woke woken|wear wore worn|win won|write wrote written|die dying|tie tying
child children|man men|woman women|person people|foot feet|tooth teeth|mouse mice|goose geese|knife knives|leaf leaves|shelf shelves|wolf wolves|half halves|calf calves|wife wives|life lives|scarf scarves|loaf loaves|thief thieves
good better best|bad worse worst|far farther farthest|little less least|many more most|much more most
""".replace("\n", "|").split("|") if x.strip()}
PLATZHALTER = {"your": "(?:my|your|his|her|its|our|their|[a-z]+'s)", "yourself": "(?:my|your|him|her|it|our|them)sel(?:f|ves)", "oneself": "(?:my|your|him|her|it|our|them)sel(?:f|ves)",
               "one's": "(?:my|your|his|her|its|our|their|[a-z]+'s)", "someone": "(?:someone|me|you|him|her|us|them|the [a-z]+)"}


def formen(wort):
    """Suchmuster für ein Wort samt gebeugter Formen (dog → dogs, run → ran, hang up → hung up)."""
    def beuge(w):
        if w.lower() in PLATZHALTER: return PLATZHALTER[w.lower()]
        o = {w, w + "s", w + "es", w + "ed", w + "ing", w + "er", w + "est", *UNREGELMAESSIG.get(w.lower(), [])}
        if w.endswith("e"): o |= {w + "d", w + "r", w + "st", w[:-1] + "ing"}
        if w.endswith("y"): o |= {w[:-1] + e for e in ("ies", "ied", "ier", "iest")}
        if re.search(r"[aeiou][bcdfgklmnprtvz]$", w): o |= {w + w[-1] + e for e in ("ed", "ing", "er", "est")}
        for t in ("man", "person", "foot", "tooth", "child", "shelf", "knife", "wife"):
            if w.endswith(t) and w != t: o |= {w[:-len(t)] + x for x in UNREGELMAESSIG[t]}
        return "(?:" + "|".join(sorted(map(re.escape, o), key=len, reverse=True)) + ")"
    if len(wort) < 2 or wort == "Go": return re.escape(wort)   # Go: das Brettspiel, nicht go/goes
    teile = wort.split(" ")
    # gebeugt werden erstes und letztes Wort einer Wendung: took a shower, bus stops
    return " ".join(beuge(t) if i in (0, len(teile) - 1) and t[-1:].isalpha() else PLATZHALTER.get(t) or re.escape(t) for i, t in enumerate(teile))


def markiere(satz, woerter):
    """Satz in (Text, Vokabel oder None) zerlegen, genaue und lange Treffer zuerst. „[ran|run]“ ordnet eine Form von Hand zu, „[ran|]“ verhindert die Markierung."""
    o = []
    for s in re.split(r"(\[[^\]]*\])", satz):
        if s.startswith("["):
            text, w = s[1:-1].split("|")
            if w and w not in woerter: sys.exit(f"Geschichte: {w} ist keine Vokabel dieser Wolke: {satz}")
            o.append((text, w or None)); continue
        muster = {w: re.compile(formen(w), 0 if w == "Go" else re.I) for w in woerter}
        reihe = sorted(woerter, key=len, reverse=True)
        i = 0
        while i < len(s):
            best = None
            if not (i and re.match(r"\w", s[i - 1])):
                for w in reihe:
                    m = muster[w].match(s, i)
                    if m and re.match(r"\w", s[m.end():m.end() + 1]): m = re.compile(formen(w) + r"\b", muster[w].flags).match(s, i)
                    if m and (not best or (m.end(), m[0].lower() == w.lower()) > (best[0], best[2])): best = (m.end(), w, m[0].lower() == w.lower())
            if best: o.append((s[i:best[0]], best[1])); i = best[0]
            else:
                if o and o[-1][1] is None: o[-1] = (o[-1][0] + s[i], None)
                else: o.append((s[i], None))
                i += 1
    return o


def ohne_zeichen(satz):
    """Geschichtensatz ohne die Zuordnungen von Hand: „[ran|run]“ → „ran“."""
    return re.sub(r"\[([^|\]]*)\|[^\]]*\]", r"\1", satz)


def geschichten(src, themen):
    """src/en_geschichten/*.txt: „# id | Titel | 中文“, danach je Zeile „Englisch = 中文“. Jede Vokabel der Wolke muss vorkommen.
    Ergebnis: Wolke → (Titel, Zeilen), jeweils als (Englisch, 中文)."""
    o, wolken = {}, {t["id"]: t for t in themen}
    for f in sorted(glob.glob(os.path.join(src, "en_geschichten", "*.txt"))):
        for nr, z in enumerate(open(f, encoding="utf-8"), 1):
            z = z.strip()
            if not z: continue
            teile = [x.strip() for x in (z[1:].split("|") if z.startswith("#") else z.split(" = "))]
            if z.startswith("#"):
                ti = "t-" + teile.pop(0)
                if ti not in wolken: sys.exit(f"{f}:{nr}: Wolke unbekannt")
                o[ti] = (teile, [])
            else: o[ti][1].append(teile)
            if len(teile) != 2: sys.exit(f"{f}:{nr}: zwei Teile erwartet")
    for ti, (_, zeilen) in o.items():
        woerter = {w[0] for g in wolken[ti]["gruppen"] for w in g["w"]}
        fehlt = woerter - {w for z in zeilen for _, w in markiere(z[0], woerter)}
        if fehlt: sys.exit(f"Geschichte {ti}: diese Vokabeln fehlen: {', '.join(sorted(fehlt))}")
    return o


def sprech(zh):
    """Chinesische Bedeutung zum Vorlesen: ohne Klammern, mit Pausen zwischen den Bedeutungen."""
    return re.sub(r"[；、]", "，", re.sub(r"（[^）]*）", "", zh))


def niveau(stufe):
    return f'<span class="hsk" title="CEFR {stufe}">{stufe}</span>'
