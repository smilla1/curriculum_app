"""Englische Fassung: liest src/en/*.txt und src/en/zeichen.tsv und liefert die Aussprachehilfe für englische Leser.

Übersetzt wird je Wolke. Eine Wolke erscheint in en.html, sobald sie in src/en/ steht; sie muss dann vollständig sein.
"""
import glob, os, re, sys

# Pinyin → englische Umschrift, Gegenstück zu aussprache() in zeichen/build/src/pinyin_tools.py
INIT = {"j": "j", "q": "ch", "x": "sh", "zh": "j", "z": "dz", "c": "ts"}   # übrige Anlaute wie im Pinyin
FIN = {"a": "ah", "o": "waw", "e": "uh", "ai": "igh", "ei": "ay", "ao": "ow", "ou": "oh", "an": "ahn", "en": "un", "ang": "ahng",
       "eng": "ung", "ong": "oong", "er": "ar", "i": "ee", "ia": "yah", "ie": "yeh", "iao": "yow", "iu": "yoh", "ian": "yen", "in": "in",
       "iang": "yahng", "ing": "ing", "iong": "yoong", "u": "oo", "ua": "wah", "uo": "waw", "uai": "wigh", "ui": "way", "uan": "wahn",
       "un": "wun", "uang": "wahng", "ueng": "wung", "ü": "ew", "üe": "yweh", "üan": "ywen", "ün": "ewn"}
GANZ = {"zi": "dz", "ci": "ts", "si": "sz", "zhi": "jr", "chi": "chr", "shi": "shr", "ri": "r",
        "yi": "ee", "yin": "yin", "ying": "ying", "yu": "yew", "yue": "yweh", "yuan": "ywen", "yun": "yewn", "you": "yoh", "yong": "yoong",
        "yan": "yen", "ye": "yeh", "wu": "woo", "wo": "waw"}


def aussprache(py, P):
    def silbe(m):
        ini, fin = m[1] or "", m[2].replace("v", "ü")
        if ini + fin in GANZ: return GANZ[ini + fin]
        if ini in ("j", "q", "x") and fin[0] == "u": fin = "ü" + fin[1:]
        return INIT.get(ini, ini) + FIN[fin]
    woerter = []
    for w in py.replace("nǚér", "nǚ'ér").split():   # ohne Apostroph im Bestand; dort nicht ändern, am Pinyin hängt der Lernstand
        w, silben, i = P._plain(re.sub("[ǖǘǚǜ]", "ü", w)), [], 0   # _plain verliert sonst die Punkte
        while i < len(w):
            if w[i] in "'-": i += 1; continue
            m = P.SILBE.match(w, i)
            if not m: silben.append(w[i:]); break
            silben.append(silbe(m) + (m[3] or "")); i = m.end()
        woerter.append("-".join(silben))
    return " ".join(woerter)


def glossen(src):
    return dict(z.rstrip("\n").split("\t") for z in open(os.path.join(src, "en", "zeichen.tsv"), encoding="utf-8") if z.strip() and not z.startswith("#"))


def lade(src):
    """→ (Titel je Kennung, {Wolke: [(Gruppentitel, {中文: Englisch})]})"""
    titel, wolken, t = {}, {}, None
    for f in sorted(glob.glob(os.path.join(src, "en", "*.txt"))):
        for nr, z in enumerate(open(f, encoding="utf-8"), 1):
            z = z.strip()
            if not z: continue
            if z.startswith("#"):
                i, en = [x.strip() for x in z.lstrip("#").split("|")]
                t = ("b-" if z.startswith("## ") else "t-") + i
                titel[t] = en
                if t.startswith("t-"): wolken[t] = []
            elif z.startswith("== "): wolken[t].append((z[3:], {}))
            elif " = " in z:
                zh, en = z.split(" = ", 1)
                wolken[t][-1][1][zh] = en
            else: sys.exit(f"{f}:{nr}: „ = “ fehlt: {z}")
    return titel, wolken


def uebersetze(bereiche, src):
    """Bereiche und Wolken wie im Deutschen, aber nur die übersetzten und mit Englisch statt Deutsch."""
    titel, wolken = lade(src)
    unbekannt = set(titel) - {x["id"] for b in bereiche for x in [b, *b["themen"]]}
    if unbekannt: sys.exit(f"src/en: unbekannte Kennungen {sorted(unbekannt)}")
    def gruppe(t, g, name, en):
        soll = [w[0] for w in g["w"]] + ["> " + b[0] for b in g["b"]]
        if set(soll) != set(en): sys.exit(f"src/en, {t['id']}, „{name}“: fehlt {sorted(set(soll) - set(en))}, zu viel {sorted(set(en) - set(soll))}")
        return {"t": name, "w": [(hz, py, en[hz]) for hz, py, _ in g["w"]], "b": [(hz, en["> " + hz]) for hz, _ in g["b"]]}
    o = []
    for b in bereiche:
        themen = []
        for t in b["themen"]:
            if t["id"] not in wolken: continue
            if len(wolken[t["id"]]) != len(t["gruppen"]): sys.exit(f"src/en, {t['id']}: {len(t['gruppen'])} Untergruppen erwartet")
            themen.append({**t, "de": titel[t["id"]], "gruppen": [gruppe(t, g, *e) for g, e in zip(t["gruppen"], wolken[t["id"]])]})
        if themen: o.append({**b, "de": titel[b["id"]], "themen": themen})
    return o
