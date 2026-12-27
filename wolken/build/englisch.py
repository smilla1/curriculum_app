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
            if os.path.exists(os.path.join(ordner, "b", "en-" + name + ".webp")): name = "en-" + name   # Fassung ohne deutsche Beschriftung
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


def sprech(zh):
    """Chinesische Bedeutung zum Vorlesen: ohne Klammern, mit Pausen zwischen den Bedeutungen."""
    return re.sub(r"[；、]", "，", re.sub(r"（[^）]*）", "", zh))


def niveau(stufe):
    return f'<span class="hsk" title="CEFR {stufe}">{stufe}</span>'
