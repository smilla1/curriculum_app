"""Sätze der Tipp-Übungen vertonen (Microsoft Xiaoxiao, 85 %) und je Lektion zu einer MP3 zusammensetzen.
Aufruf: python3 vertonen.py ZIEL AUFNAHMEN
Schreibt ZIEL/<lektion>.mp3 (ZIEL = dist/audio/uebungen) und uebungen_ton.json neben dieses Skript.
Jede richtige Antwort hat ihre eigene Aufnahme, damit vorgelesen wird, was man gebaut hat.
Aufnahme über Azure, siehe azure_tts.py. Braucht: pyyaml, pypinyin, ffmpeg. Vorhandene Einzelaufnahmen im Ordner AUFNAHMEN werden wiederverwendet (nicht die alten aus edge-tts nehmen)."""
from concurrent.futures import ThreadPoolExecutor
import hashlib, json, os, re, subprocess, sys, yaml
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from azure_tts import sprich
import build_app, uebungen_tippen

STIMME, TEMPO = "zh-CN-XiaoxiaoNeural", "-15%"
RAHMEN, SEK = 144, 576 / 24000  # 48 kbit/s, 24 kHz mono: 144 Byte = 24 ms


def rahmen(mp3):
    """Nur die Tonrahmen, Stille am Ende bis auf 0,2 s gekürzt"""
    b = open(mp3, "rb").read()
    i = 10 + (b[6] << 21 | b[7] << 14 | b[8] << 7 | b[9]) if b[:3] == b"ID3" else 0
    b = b[i:]
    n = len(b) // RAHMEN
    if any(b[k * RAHMEN] != 0xFF or b[k * RAHMEN + 1:k * RAHMEN + 3] != b[1:3] for k in range(n)):
        sys.exit(f"{mp3}: unerwartetes Format")
    r = subprocess.run(["ffmpeg", "-i", mp3, "-af", "silencedetect=n=-45dB:d=0.25", "-f", "null", "-"], capture_output=True, text=True).stderr
    st, en = ([float(x) for x in re.findall(rf"silence_{w}: (-?[0-9.]+)", r)] for w in ("start", "end"))
    if st and (len(en) < len(st) or en[-1] >= n * SEK - 0.1):
        n = min(n, int((st[-1] + 0.2) / SEK) + 2)
    return b[:n * RAHMEN]


def main(ziel, cache):
    os.makedirs(ziel, exist_ok=True); os.makedirs(cache, exist_ok=True)
    datei = lambda s: os.path.join(cache, hashlib.md5(f"azure|{STIMME}|{TEMPO}|{s}".encode()).hexdigest() + ".mp3")
    plan = {}
    for _, ordner, _, pfx, _, lektionen in build_app.BAENDE:
        T = build_app.band_setzen(ordner, pfx, lektionen)
        for n in lektionen:
            L = yaml.safe_load(open(os.path.join(build_app.ROOT, ordner, "src", "lektionen", f"l{n:02d}.yaml"), encoding="utf-8"))
            plan[f"{pfx}l{n:02d}"] = {k: s for a in uebungen_tippen.lektion(L, pfx, T)["a"] for k, s in a["t"].items()}
    offen = sorted({s for p in plan.values() for s in p.values() if not os.path.exists(datei(s))})
    print(len(offen), "neue Aufnahmen")

    with ThreadPoolExecutor(12) as pool:
        list(pool.map(lambda t: sprich(t, datei(t), STIMME, TEMPO, format="audio-24khz-48kbitrate-mono-mp3"), offen))
    with ThreadPoolExecutor(4) as pool:
        alle_saetze = sorted({s for p in plan.values() for s in p.values()})
        stueck = dict(zip(alle_saetze, pool.map(lambda s: rahmen(datei(s)), alle_saetze)))
    index = {}
    for l, p in plan.items():
        roh, index[l] = b"", {}
        for k, s in p.items():
            r = stueck[s]
            index[l][k] = [len(roh), len(roh) + len(r)]
            roh += r
        open(os.path.join(ziel, l + ".mp3"), "wb").write(roh)
    json.dump(index, open(os.path.join(build_app.HERE, "uebungen_ton.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))


if __name__ == "__main__":
    main(*sys.argv[1:3])
