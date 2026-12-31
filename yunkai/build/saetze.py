"""Eigene Beispielsätze von Yúnkāi: saetze/*.txt, "# wolke", danach je Zeile "中文|Deutsch|Englisch".
Ein Satz gilt für alle Wörter seiner Wolke, die darin vorkommen und in der Wortwolken-App noch keinen Satz haben.
`python3 saetze.py` prüft: fehlende und unbenutzte Sätze, dazu die Pinyin-Durchsicht nach /tmp/saetze_pruef.txt."""
import glob, json, os, re, sys
HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, "..", "..", "zeichen", "build", "src"))


def lade():
    aus = {}; t = None
    for f in sorted(glob.glob(os.path.join(HIER, "saetze", "*.txt"))):
        for z in open(f, encoding="utf-8"):
            z = z.strip()
            if not z: continue
            if z[0] == "#": t = aus.setdefault(z[1:].strip(), []); continue
            s = z.split("|"); assert len(s) == 3 and all(s), z; t.append(s)
    return aus


def teile(satz, alle):  # längste Wörter zuerst, damit 背 nicht in 背包 gefunden wird
    i, aus = 0, []
    while i < len(satz):
        w = next((satz[i:i + n] for n in range(6, 0, -1) if satz[i:i + n] in alle), satz[i]); aus.append(w); i += len(w)
    return aus


def zuordnen(themen):
    """themen: [(id, [(wort, hat_schon_satz)])] -> {(id, wort): Satz}, fehlende Wörter, unbenutzte Sätze"""
    alle = {w for _, l in themen for w, _ in l}; eigene = lade(); aus, fehlt, benutzt = {}, [], set()
    for id, l in themen:
        ks = [(s, teile(s[0], alle)) for s in eigene.get(id, [])]
        for w, da in l:
            if da: continue
            k = [s for s, t in ks if w in t] or [s for s, _ in ks if w in s[0]]
            if k: s = min(k, key=lambda s: (sum(x[0] == s[0] for x in aus.values()), len(s[0]))); aus[id, w] = s; benutzt.add(s[0])
            else: fehlt.append((id, w))
    return aus, fehlt, [s[0] for l in eigene.values() for s in l if s[0] not in benutzt]


def pinyin(woerter=()):
    """Pinyin-Funktion mit dem Lexikon der Wortwolken und den Ergänzungen in saetze_pinyin.txt."""
    import pinyin_tools as P
    for f in (os.path.join(HIER, "..", "..", "wolken", "build", "src", "pinyin.txt"), os.path.join(HIER, "saetze_pinyin.txt")):
        if os.path.exists(f): P.LEX.update(z.rstrip("\n").split("\t", 1) for z in open(f, encoding="utf-8") if "\t" in z and z[0] != "#")
    for w, silben in woerter:  # Wörter der App mit ihrer geprüften Lesung
        if w not in P.LEX: P.LEX[w] = silben[0] + "".join(("'" if x[0] in "aāáǎàeēéěèoōóǒò" else "") + x for x in silben[1:])
    P.MAXL = max(map(len, P.LEX)); return lambda s: re.sub(r"(?<=\w) (zhe|men)\b", r"\1", P.pinyin(s).replace("T xù", "T-xù"))
