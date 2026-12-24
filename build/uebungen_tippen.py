"""Übungen zum Tippen: baut aus uebungen in lektionen/lNN.yaml und den Zusatzdaten uebungen_hsk3/4.txt die
Aufgaben für die App (uebungen.js). Prüft dabei, dass Kärtchen, Lücken und Lösungen zusammenpassen."""
import functools, itertools, os, re, sys, yaml

HERE = os.path.dirname(os.path.abspath(__file__))
DATEI = {"": "uebungen_hsk3.txt", "h4-": "uebungen_hsk4.txt"}
TYPEN = {"satzbau": "S", "fehler": "F", "luecke": "L"}
HAN = re.compile(r"[\u3400-\u9fff]")
KERN = re.compile(r"[^\u3400-\u9fffA-Za-z0-9]")
kern = lambda s: KERN.sub("", s)  # Satz ohne Satzzeichen: Vergleich und Schlüssel für den Ton


def fehler(wo, was):
    sys.exit(f"Tipp-Übungen {wo}: {was}")


@functools.lru_cache(None)
def zusatz(pfx):
    """{lektion: {"S": [...], "F": [...], "L": (wörter, [...])}}, jede Zeile als Liste der |-Felder"""
    d, L, art = {}, None, None
    for z in open(os.path.join(HERE, DATEI[pfx]), encoding="utf-8"):
        z = z.strip()
        if not z or z.startswith("#"):
            continue
        if z[0] == "@":
            L = d.setdefault(int(z[1:]), {"S": [], "F": [], "L": [], "W": []})
        elif z in ("S", "F"):
            art = z
        elif z.startswith("L "):
            art = "L"
            for w in z[2:].split(" ; "):
                name, hinweis = w.strip().split("=", 1)
                m = re.match(r"(.+?)\{(.+)\}$", name)
                L["W"].append([m[1], m[2], hinweis] if m else [name, None, hinweis])
        else:
            L[art].append([x.strip() for x in z.split("|")])
    return d


# Lesungen, die pinyin_tools im Zusammenhang nicht trifft
VOKAL = tuple("aāáǎàeēéěèoōóǒò")
KORR = {"长得": ["zhǎng", "de"], "长什么样": ["zhǎng", "shén", "me", "yàng"], "离不开": ["lí", "bu", "kāi"],
        "说不出": ["shuō", "bu", "chū"], "考不上": ["kǎo", "bu", "shàng"], "日本": ["Rì", "běn"]}
SATZZ = str.maketrans("，。？！；：、", ",.?!;:,")


class Pinyin:
    def __init__(self, tools, wo):
        self.py, self.silben, self.wo = tools.pinyin, tools._silben, wo

    def wort(self, w):
        """Pinyin eines Kärtchens"""
        for k, v in KORR.items():
            if k in w or (w == "长" and k == "长什么样"):
                return " ".join(p for _, p in self.woerter(w)) if k in w else v[0]
        return self.py(w)

    def satz(self, text):
        """Pinyin eines ganzen Satzes aus denselben Wörtern wie woerter()"""
        o = ""
        for h, p in self.woerter(text.replace("—— ", "")):
            vorn, hinten = re.match(r"[^\u3400-\u9fff]*", h)[0], re.search(r"[^\u3400-\u9fff]*$", h)[0]
            if vorn == h:
                hinten = ""
            if not o or o[-1] in ".?!“" or o[-2:-1] in (".", "?", "!"):
                p = p[:1].upper() + p[1:]
            o += (" " if o and p else "") + vorn.translate(SATZZ) + p + hinten.translate(SATZZ)
        return o

    def zeichen(self, text):
        """Je Zeichen (Silbe, Wort-Nr.). Satzzeichen gehören zum Wort davor."""
        erg, nr = [], 0
        for teil in re.findall(r"[\u3400-\u9fff]+|[^\u3400-\u9fff]+", text):
            if not HAN.match(teil):
                erg += [("", nr + (c in "“《")) for c in teil]
                continue
            i = 0
            for w in self.py(teil).split():
                nr += 1
                for s in self.silben(w) or fehler(self.wo, f"Pinyin nicht lesbar: {w}"):
                    if i >= len(teil):
                        fehler(self.wo, f"Pinyin passt nicht: {teil} / {self.py(teil)}")
                    erg.append((s, nr))
                    i += 1
                    if i < len(teil) and teil[i] == "儿" and s.endswith("r") and s not in ("ér", "er"):
                        erg.append(("", nr))
                        i += 1
            if i != len(teil):
                fehler(self.wo, f"Pinyin passt nicht: {teil} / {self.py(teil)}")
        for k, v in KORR.items():
            for m in re.finditer(k, text):
                erg[m.start():m.end()] = [(x, erg[m.start()][1] if k == "日本" else y[1]) for x, y in zip(v, erg[m.start():m.end()])]
        return erg

    def woerter(self, text, grenzen=()):
        """Text -> [[Hanzi, Pinyin], …]; an den Grenzen (Zeichenpositionen) wird immer getrennt."""
        z, o = self.zeichen(text), []
        for i, c in enumerate(text):
            if o and z[i][1] == z[i - 1][1] and i not in grenzen:
                o[-1][0] += c
                o[-1][1] += ("'" if o[-1][1] and z[i][0][:1] in VOKAL else "") + z[i][0]
            else:
                o.append([c, z[i][0]])
        return o


def lektion(L, pfx, tools):
    """-> Liste der Aufgaben. t: gesprochene Sätze {Kern: Text für die Stimme}"""
    n, Z = L["nr"], zusatz(pfx)[L["nr"]]
    aufg = []
    for ui, u in enumerate(L["uebungen"], 1):
        art = TYPEN.get(u["typ"])
        if not art:
            continue
        if len(Z[art]) != len(u["items"]):
            fehler(f"{pfx}l{n:02d} {art}", f"{len(Z[art])} Zusatzzeilen, {len(u['items'])} Aufgaben")
        for i, ((a, b), z) in enumerate(zip(u["items"], Z[art])):
            wo = f"{pfx}l{n:02d} {art}{i + 1}"
            P = Pinyin(tools, wo)
            A = {"id": f"{art}{i + 1}", "u": ui, "typ": art, "de": z[0]}
            auto = lambda s: P.wort(kern(s)) if HAN.search(s) else ""
            if art == "S":
                teile = [x.strip() for x in (z[3] if len(z) > 3 else a).split("/")]
                saetze = [b] + [x.strip() for x in (z[2] if len(z) > 2 else "").split(";") if x.strip()]
                for s in saetze:
                    if not any("".join(p) == kern(s) for p in moeglich(tuple(teile), kern(s))):
                        fehler(wo, f"Kärtchen {teile} ergeben nicht: {s}")
                A |= {"tipp": z[1], "teile": [[t, auto(t)] for t in teile], "ok": [kern(s) for s in saetze], "zh": b}
                sprech = saetze
            elif art == "F":
                extra = dict(x.split("=", 1) for x in z[2:])
                satz = extra.get("satz", a)
                stimmt = extra["neu"] == "-" if "neu" in extra else b.startswith(("richtig", "passt"))
                neu = satz if stimmt else extra.get("neu") or re.split(r"\s*/\s*", b.split(": ", 1)[1])[0].split("（")[0]
                if re.search("[（(）)]", satz + neu) or (not stimmt and kern(neu) == kern(satz)):
                    fehler(wo, f"unklare Lösung: {satz} -> {neu}")
                A |= {"warum": z[1], "satz": P.woerter(satz), "stimmt": stimmt, "zh": neu}
                if not stimmt:
                    A["neu"] = P.woerter(neu)
                if "Antwort" in u["titel"]:
                    A["antw"] = 1
                sprech = [neu]
            else:
                zahl = "___" not in a
                if zahl:
                    a = a.replace(" ", "\u00a0") + " = ___"
                k = a.count("___")
                antw = [x for x in re.split(r"\s*…\s*", b) if x]
                alt = [[y.strip() for y in x.split(",") if y.strip()] for x in (z[1] if len(z) > 1 else "").split(";")]
                alt += [[]] * (k - len(alt))
                if len(antw) != k or len(alt) != k:
                    fehler(wo, f"{k} Lücken, Lösung {antw}, Varianten {alt}")
                wahl = {w[0] for w in Z["W"]}
                if fehlt := set(antw + sum(alt, [])) - wahl:
                    fehler(wo, f"nicht in der Auswahl: {fehlt}")
                stuecke = a.split("___")
                voll, grenzen, start = stuecke[0], set(), {}
                for w, s in zip(antw, stuecke[1:]):
                    start[len(voll)] = w
                    grenzen |= {len(voll), len(voll) + len(w)}
                    voll += w + s
                satz, pos, l = [], 0, []
                for w in P.woerter(voll, grenzen):
                    if pos in start:
                        ziel, bis = len(l), pos + len(start[pos])
                        l.append([start[pos], "", alt[ziel]])
                        satz.append(0)
                    if l and pos < bis:
                        rest = w[0][bis - pos:]
                        l[-1][1] += (" " if l[-1][1] else "") + w[1]
                        if rest:  # Satzzeichen direkt hinter der Lücke
                            satz.append([rest, ""])
                    else:
                        satz.append(w)
                    pos += len(w[0])
                eigen = {w[0]: w[1] for w in Z["W"]}
                for x in l:
                    x[1] = eigen[x[0]] or x[1]
                A |= {"satz": satz, "l": l, "zh": b if zahl else voll}
                sprech = []
                for wahl_ in itertools.product(*[[x[0]] + x[2] for x in l]):
                    s = stuecke[0] + "".join(w + t for w, t in zip(wahl_, stuecke[1:]))
                    sprech.append(wahl_[0] if zahl else s)
            A["py"] = P.satz(A["zh"])
            A["t"] = {kern(s): s.replace("—— ", "") for s in sprech}
            aufg.append(A)
    P = Pinyin(tools, f"{pfx}l{n:02d} Wörter")
    return {"w": [[w, p or P.wort(w), h] for w, p, h in Z["W"]], "a": aufg}


def moeglich(teile, ziel):
    """Reihenfolgen der Kärtchen, die den Zielsatz ergeben"""
    if not teile:
        return [()] if not ziel else []
    return [(t,) + r for i, t in enumerate(teile) if t not in teile[:i] and ziel.startswith(t)
            for r in moeglich(teile[:i] + teile[i + 1:], ziel[len(t):])]
