"""Pinyin-Automatik (Lexikon-basiert) und deutsche Aussprache-Umschrift."""
import os, re, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
TONE = {c: t for t, cs in enumerate(["āēīōūǖ", "áéíóúǘ", "ǎěǐǒǔǚ", "àèìòùǜ"], 1) for c in cs}
PUNKT = {"——": "—", "—": "—", "，": ",", "。": ".", "？": "?", "！": "!", "、": ",", "：": ":", "；": ";", "（": "(", "）": ")", "…": "…", "“": "“", "”": "”"}
FEHLEND = set()

def _lex():
    d = {}
    for z in open(os.path.join(HERE, "pinyin_lex.txt"), encoding="utf-8"):
        if z.startswith("#") or "\t" not in z: continue
        k, v = z.rstrip("\n").split("\t", 1); d[k] = v
    return d


def ton(silbe):
    for c in silbe:
        if c in TONE: return TONE[c]
    return 5

def _fallback(run):
    from pypinyin import pinyin as pp, Style
    from pypinyin.seg.mmseg import seg
    out = []
    for w in seg.cut(run):
        sy = [x[0] for x in pp(w, style=Style.TONE)]
        if len(sy) > 1 and sy[0] in ("yī", "bù") and w[1:2] not in "月号":
            n = ton(sy[1])
            if sy[0] == "bù" and n == 4: sy[0] = "bú"
            elif sy[0] == "yī": sy[0] = "yí" if n == 4 else "yì"
        out.append("".join(sy))
    return out

# Potential-/Gradkomplement: Verb + 不/得 + Komplement -> neutrales bu/de, Komplement mit festem Ton
_VERBEN = set("听看买吃拿进出去来睡打开做写找学说记穿洗关走跑爬上下回过用想认搬送带借查修受坐站放猜读念喝玩骑等搬关停叫答拉推爬跳飞")
_KOMP = {"上去": "shàngqu", "下去": "xiàqu", "进去": "jìnqu", "出去": "chūqu", "回去": "huíqu", "过去": "guòqu",
         "上来": "shànglai", "下来": "xiàlai", "进来": "jìnlai", "出来": "chūlai", "回来": "huílai", "过来": "guòlai", "起来": "qǐlai",
         "清楚": "qīngchu", "懂": "dǒng", "完": "wán", "到": "dào", "见": "jiàn", "了": "liǎo", "开": "kāi", "动": "dòng",
         "着": "zháo", "好": "hǎo", "起": "qǐ", "下": "xià", "上": "shàng", "住": "zhù", "会": "huì", "掉": "diào", "惯": "guàn",
         "及": "jí", "对": "duì", "错": "cuò", "饱": "bǎo", "干净": "gānjìng", "走": "zǒu"}
_RICHT = set("进出回上下过起")
NUMCH = "零一二两三四五六七八九十百千万"
_ZIFFER = {"零": "líng", "一": "yāo", "二": "èr", "三": "sān", "四": "sì", "五": "wǔ", "六": "liù", "七": "qī", "八": "bā", "九": "jiǔ"}

def _komplement(text, i):
    """Bei text[i] in 不/得: (partikel, komplement_pinyin, laenge) oder None."""
    if i == 0 or text[i] not in "不得一": return None
    v = text[i-1]
    if text[i] == "一" and i + 1 < len(text) and text[i+1] == v and v in _VERBEN | set("扫试想谈"):
        return ("yi", None, 1)  # V一V
    if text[i] == "不" and i + 1 < len(text) and text[i+1] == v and "\u3400" <= v <= "\u9fff":
        return ("bu", None, 1)  # A-不-A
    if v not in _VERBEN or text[i] == "一": return None
    for l in (2, 1):
        k = text[i+1:i+1+l]
        if len(k) == l and k in _KOMP:
            if l == 1 and k in "去来":
                continue
            return ("bu" if text[i] == "不" else "de", _KOMP[k], 1 + l)
        if l == 1 and k in ("去", "来") and v in _RICHT:
            return ("bu" if text[i] == "不" else "de", {"去": "qù", "来": "lái"}[k], 2)
    return None

_ZAHLPY = {"零": "líng", "一": "yī", "二": "èr", "两": "liǎng", "三": "sān", "四": "sì", "五": "wǔ", "六": "liù", "七": "qī",
           "八": "bā", "九": "jiǔ", "十": "shí", "百": "bǎi", "千": "qiān", "万": "wàn"}

def _zahl(run):
    """Zahlwort-Lauf -> ein Wort; reine Ziffernfolge (Zimmernummer) -> Einzelziffern."""
    if len(run) >= 3 and not any(c in "十百千万两" for c in run):
        return " ".join(_ZIFFER[c] for c in run)
    if len(run) >= 2 and any(c in "十百千万" for c in run):
        out = ""
        for k, c in enumerate(run):
            sy = _ZAHLPY[c]
            if c == "一" and k + 1 < len(run) and run[k+1] in "百千": sy = "yì"
            if c == "一" and k + 1 < len(run) and run[k+1] == "万": sy = "yí"
            if out and _plain(sy)[0] in "aeo": out += "'"
            out += sy
        return out
    return None

def pinyin(text):
    """Hanzi-Text -> Pinyin mit Wortgrenzen, Satzzeichen, 一/不-Sandhi, Großschreibung am Satzanfang."""
    toks, i = [], 0
    YB = set()  # Indizes echter 一/不 (nicht 部, 衣 …)
    while i < len(text):
        c = text[i]
        kp = _komplement(text, i) if "\u3400" <= c <= "\u9fff" else None
        if kp:
            toks.append(kp[0])
            if kp[1]: toks.append(kp[1])
            i += kp[2]; continue
        if c in NUMCH:
            j = i
            while j < len(text) and text[j] in NUMCH: j += 1
            z = _zahl(text[i:j])
            if z: toks.append(z); i = j; continue
        if "\u3400" <= c <= "\u9fff":
            for l in range(min(MAXL, len(text) - i), 0, -1):
                if text[i:i+l] in LEX:
                    toks.append(LEX[text[i:i+l]])
                    if text[i:i+l] in ("不", "一"): YB.add(len(toks) - 1)
                    i += l; break
            else:
                # Ersatz: unbekannten Lauf mit pypinyin (Wortsegmentierung), wird als FEHLEND gemeldet
                j = i + 1
                while j < len(text) and "\u3400" <= text[j] <= "\u9fff" and not any(text[j:j+l] in LEX for l in range(1, MAXL + 1)):
                    j += 1
                toks += _fallback(text[i:j]); FEHLEND.add(text[i:j]); i = j
        elif c == "—":
            while i < len(text) and text[i] == "—": i += 1
            toks.append("—")
        elif c in PUNKT: toks.append(PUNKT[c]); i += 1
        elif c in "＿_":
            j = i
            while j < len(text) and text[j] in "＿_": j += 1
            toks.append("___"); i = j
        elif c.isspace(): i += 1
        elif c.isalnum() and not ("\u3000" <= c <= "\u9fff"):
            j = i
            while j < len(text) and text[j].isalnum() and not ("\u3000" <= text[j] <= "\u9fff"): j += 1
            toks.append(text[i:j]); i = j
        else: toks.append(c); i += 1
    # Ortswörter 上 / 里 nach einem Nomen: neutraler Ton
    for k, t in enumerate(toks):
        if t in ("shàng", "lǐ") and k > 0 and toks[k-1][:1].isalpha() and toks[k-1] not in ("zài", "wǎng", "cóng", "bu", "de"):
            toks[k] = {"shàng": "shang", "lǐ": "li"}[t]
    # Sandhi für alleinstehendes 一 / 不
    for k, t in enumerate(toks):
        if k in YB and t in ("yī", "bù") and k + 1 < len(toks) and toks[k+1][:1].isalpha():
            n = ton(toks[k+1].split(" ")[0])
            if t == "bù" and n == 4: toks[k] = "bú"
            if t == "yī" and n in (1, 2, 3): toks[k] = "yì"
            if t == "yī" and n == 4: toks[k] = "yí"
    # Aspektpartikel 过 an das Verb hängen (qùguo)
    t2 = []
    for t in toks:
        if t == "guo" and t2 and t2[-1] in ("wǒ", "nǐ", "tā", "nín", "wǒmen", "nǐmen", "tāmen", "dàjiā", "méi", "zěnme"): t2.append("guò")
        elif t == "guo" and t2 and t2[-1][-1:].isalpha() and " " not in t2[-1]: t2[-1] += "guo"
        else: t2.append(t)
    toks = t2
    out = ""
    for t in toks:
        if t in (",", ".", "?", "!", ":", ";", ")", "…", "”") or not out or out.endswith("(") or out.endswith("“"): out += t
        else: out += " " + t
    if not re.search(r"[。？！]", text): return out.strip()
    out = re.sub(r"(^“?|[.?!:]\s*“|[.?!]”?\s+|—\s+)([a-zāáǎàēéěèīíǐìōóǒòūúǔù])", lambda m: m.group(1) + m.group(2).upper(), out.strip())
    return out

# ---------- Deutsche Aussprache-Umschrift ----------
FINALS = "iang iong uang ueng iao ian uai uan üan van uen ang eng ing ong ai ei ao ou an en in un ün vn ia ie iu ua uo ui üe ue ve er a o e i u ü v".split()
SILBE = re.compile(r"(zh|ch|sh|[bpmfdtnlgkhjqxrzcsyw])?(" + "|".join(FINALS) + r")(r)?(?=$|[^aeiouüv]|')")
INIT = {"b": "b", "p": "p", "m": "m", "f": "f", "d": "d", "t": "t", "n": "n", "l": "l", "g": "g", "k": "k", "h": "ch",
        "j": "dj", "q": "tch", "x": "ch", "zh": "dsch", "ch": "tsch", "sh": "sch", "r": "r", "z": "ds", "c": "ts", "s": "ss", "": ""}
FIN = {"a": "a", "o": "o", "e": "ö", "ai": "ai", "ei": "ej", "ao": "au", "ou": "ou", "an": "an", "en": "ön", "ang": "ang",
       "eng": "öng", "ong": "ung", "er": "ar", "i": "i", "ia": "ja", "ie": "jä", "iao": "jau", "iu": "jou", "ian": "jän", "in": "in",
       "iang": "jang", "ing": "ing", "iong": "jung", "u": "u", "ua": "ua", "uo": "uo", "uai": "uai", "ui": "uej", "uan": "uan",
       "un": "uen", "uang": "uang", "ueng": "uöng", "ü": "ü", "üe": "üä", "üan": "üän", "ün": "ün"}
SPEZIAL = {"zi": "dse", "ci": "tse", "si": "sse", "zhi": "dschr", "chi": "tschr", "shi": "schr", "ri": "rr"}

def _plain(s):
    s = s.replace("ü", "v").replace("Ü", "v")
    s = "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
    return s.lower().replace("v", "ü")

def aussprache(py):
    woerter = []
    for w in py.split():
        w = _plain(w); silben = []; i = 0
        while i < len(w):
            if w[i] in "'-": i += 1; continue
            m = SILBE.match(w, i)
            if not m: silben.append(w[i:]); break
            ini, fin, er = m.group(1) or "", m.group(2).replace("v", "ü"), m.group(3) or ""
            s = ini + fin
            if s in SPEZIAL: d = SPEZIAL[s]
            elif ini == "y":
                f = {"i": "i", "in": "in", "ing": "ing", "u": "ü", "ue": "üä", "uan": "üän", "un": "ün", "ou": "jou", "ong": "jung"}.get(fin)
                d = f if f else "j" + FIN.get(fin, fin)
            elif ini == "w":
                d = {"u": "u", "ei": "wej", "en": "wen", "eng": "wöng"}.get(fin, "w" + FIN.get(fin, fin))
            elif ini in ("j", "q", "x"):
                f = {"u": "ü", "ue": "üä", "uan": "üän", "un": "ün"}.get(fin, FIN.get(fin, fin))
                if f.startswith("j"): f = f[1:]
                d = INIT[ini] + (f if f[:1] in "iü" else "i" + f)
            else: d = INIT[ini] + FIN.get(fin, fin)
            silben.append(d + er); i = m.end()
        woerter.append("-".join(silben))
    return " ".join(woerter)

def _silben(wort):
    """Pinyin-Wort mit Tönen -> Liste von Silben (Töne bleiben erhalten)."""
    plain = _plain(wort); out = []; i = 0
    while i < len(plain):
        if plain[i] in "'-": i += 1; continue
        m = SILBE.match(plain, i)
        if not m: return None
        out.append(wort[i:m.end()]); i = m.end()
    return out

def _paare(L):
    P = []
    for d in L.get("dialoge", []):
        P += [(z[1], z[2]) for z in d["zeilen"]]
    for g in L.get("grammatik", []):
        P += [(b[0], b[1]) for b in g.get("beispiele", [])]
    P += [(f[0], f[1]) for f in L.get("lesetext", {}).get("fragen", [])]
    P += [(v[0], v[1]) for v in L.get("vokabeln", [])]
    P += [(z[0], z[1]) for z in L.get("satzbau", {}).get("zeilen", []) if z[1]]
    P += [(e["wort"], e["py"]) for e in L.get("wortschatz_box", {}).get("eintraege", [])]
    return P

def _lernen():
    """Wörter aus dem handgeschriebenen Pinyin aller Lektionen lernen (Hanzi-Satz <-> Pinyin-Satz)."""
    import glob, yaml
    from collections import Counter, defaultdict
    cnt = defaultdict(Counter)
    for f in sorted(glob.glob(os.path.join(HERE, "..", "..", "lehrbuch", "src", "lektionen", "*.yaml"))):
        try: L = yaml.safe_load(open(f, encoding="utf-8"))
        except Exception: continue
        for hz, py in _paare(L):
            hz = re.sub(r"[^\u3400-\u9fff]", "", hz)
            woerter = [w for w in re.split(r"[\s,.!?;:…()“”\"/]+", py.replace("…", " ")) if w]
            sil = []
            for w in woerter:
                s = _silben(w)
                if s is None: sil = None; break
                sil.append(s)
            if sil is None: continue
            # Zeichen den Silben zuordnen (Erhua: 儿 ohne eigene Silbe)
            i = 0; ok = True; gruppen = []
            for ws in sil:
                g = ""
                for k, sy in enumerate(ws):
                    if i >= len(hz): ok = False; break
                    g += hz[i]; i += 1
                    if i < len(hz) and hz[i] == "儿" and _plain(sy).endswith("r") and _plain(sy) != "er":
                        g += hz[i]; i += 1
                if not ok: break
                gruppen.append((g, ws))
            if not ok or i != len(hz): continue
            for (g, ws), w in zip(gruppen, woerter):
                if w[:1].isupper() and (g == gruppen[0][0] or True):
                    # Großschreibung nur behalten, wenn das Wort auch mitten im Satz groß vorkommt (Eigenname)
                    if not re.search(r"[a-zāáǎàēéěèīíǐìōóǒòūúǔù][^\s.!?:“”]*[\s,]+" + re.escape(w) + r"\b", py): w = w[0].lower() + w[1:]
                cnt[g][w] += 1
    return {k: c.most_common(1)[0][0] for k, c in cnt.items()}

def _hsk():
    d = {}
    for z in open(os.path.join(HERE, "pinyin_hsk.txt"), encoding="utf-8"):
        if z.startswith("#") or "\t" not in z: continue
        k, v = z.rstrip("\n").split("\t", 1); d[k] = v
    return d

LEX = {**_hsk(), **_lernen(), **_lex()}; MAXL = max(map(len, LEX))

if __name__ == "__main__":
    for t in sys.argv[1:]: print(t, "->", pinyin(t), "|", aussprache(pinyin(t)))
