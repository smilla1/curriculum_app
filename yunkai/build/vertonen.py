#!/usr/bin/env python3
"""Clips für Yúnkāi (auch Pèng und Dēnghǎi) über Azure aufnehmen: Xiaoxiao, 85 % Tempo.

    python3 vertonen.py            # nur fehlende Clips
    python3 vertonen.py --alle     # alles neu, danach TON in build.py erhöhen

Liest Wörter und Sätze aus ../daten.js, schreibt ../a/<Kennung>.mp3 (24 kHz, 48 kbit/s, mono). Braucht numpy, ffmpeg.
"""
import json, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
import numpy as np
HIER = os.path.dirname(os.path.abspath(__file__)); APP = os.path.dirname(HIER)
sys.path.insert(0, os.path.join(APP, "..", "build"))
from azure_tts import sprich

STIMME, TEMPO, SR = "zh-CN-XiaoxiaoNeural", "-15%", 24000
# Einzelzeichen mit mehreren Lesungen: ohne Vorgabe rät die Stimme
LESUNG = {"还": "huan 2", "种": "zhong 4", "炸": "zha 2", "缝": "feng 2", "切": "qie 1", "脏": "zang 1"}
# dasselbe in Sätzen: Umgebung → (Zeichen, Lesung)
IM_SATZ = {"很干": ("干", "gan 1"), "没干": ("干", "gan 1"), "水干了": ("干", "gan 1"), "太干": ("干", "gan 1"), "种了": ("种", "zhong 4"), "种着": ("种", "zhong 4"),
           "杯量": ("量", "liang 2"), "先量": ("量", "liang 2"), "太冲": ("冲", "chong 4"), "着背": ("背", "bei 4"), "直发": ("发", "fa 4"), "卷发": ("发", "fa 4"),
           "染发": ("发", "fa 4"), "弹着": ("弹", "tan 2")}


def clip(k, text):
    ziel = os.path.join(APP, "a", k + ".mp3")
    with tempfile.TemporaryDirectory() as t:
        sprich(text, t + "/roh.wav", STIMME, TEMPO, LESUNG.get(text) or {u: z for u, z in IM_SATZ.items() if u in text and len(text) > 5})
        roh = subprocess.run(["ffmpeg", "-v", "error", "-i", t + "/roh.wav", "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
        x = np.frombuffer(roh, dtype=np.int16); laut = np.where(np.abs(x) > 300)[0]
        if not len(laut): raise ValueError("stumm: " + text)
        x = np.pad(x, (1680, 4560))[laut[0]: laut[-1] + 1680 + 4560]  # 70 ms Vorlauf, 190 ms Nachlauf
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "48k", "-map_metadata", "-1", "-write_xing", "0", "-f", "mp3", ziel + ".neu"], input=x.tobytes(), check=True)
    os.replace(ziel + ".neu", ziel)


def texte():
    s = open(os.path.join(APP, "daten.js"), encoding="utf-8").read()
    themen, saetze = (json.JSONDecoder().raw_decode(s, s.index(n) + len(n))[0] for n in ("window.THEMEN=", "window.SAETZE="))
    return {**{w[0]: w[1] for t in themen for w in t["w"]}, **{k: v[0] for k, v in saetze.items()}}


if __name__ == "__main__":
    T = texte()
    offen = [k for k in T if "--alle" in sys.argv or not os.path.exists(os.path.join(APP, "a", k + ".mp3"))]
    with ThreadPoolExecutor(12) as pool: list(pool.map(lambda k: clip(k, T[k]), offen))
    print(len(offen), "Clips aufgenommen")
