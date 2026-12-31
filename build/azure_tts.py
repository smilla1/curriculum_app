"""Sprachaufnahmen über Azure Speech (Bezahltarif S0, kommerzielle Nutzung laut Microsoft Product Terms erlaubt).
Genutzt von den vertonen-Skripten der Apps. Der Schlüssel steht nie im Repo: In der Cloud-Umgebung setzt ihn das
Network Secret ein (Header Ocp-Apim-Subscription-Key), lokal kommt er aus der Umgebungsvariable AZURE_SPEECH_KEY.
"""
import os, time, urllib.error, urllib.request
from xml.sax.saxutils import escape

REGION = os.environ.get("AZURE_SPEECH_REGION", "germanywestcentral")
FORMAT = "riff-24khz-16bit-mono-pcm"  # unkomprimiert, damit nur einmal (nach dem Schneiden) kodiert wird


def ssml(text, stimme, tempo="+0%", lesung=None):
    """lesung: Aussprache von Hand als SAPI-Pinyin, z. B. "huan 2", für Zeichen mit mehreren Lesungen."""
    t = escape(text)
    if lesung: t = f'<phoneme alphabet="sapi" ph="{lesung}">{t}</phoneme>'
    if tempo not in ("+0%", "0%"): t = f'<prosody rate="{tempo}">{t}</prosody>'
    return f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="{stimme[:5]}"><voice name="{stimme}">{t}</voice></speak>'


def sprich(text, ziel, stimme, tempo="+0%", lesung=None):
    """Nimmt einen Text auf und schreibt die WAV nach ziel."""
    kopf = {"Content-Type": "application/ssml+xml", "X-Microsoft-OutputFormat": FORMAT, "User-Agent": "tts-build"}
    if os.environ.get("AZURE_SPEECH_KEY"): kopf["Ocp-Apim-Subscription-Key"] = os.environ["AZURE_SPEECH_KEY"]
    r = urllib.request.Request(f"https://{REGION}.tts.speech.microsoft.com/cognitiveservices/v1", ssml(text, stimme, tempo, lesung).encode(), kopf)
    for versuch in range(6):
        try:
            with urllib.request.urlopen(r, timeout=40) as a: b = a.read()
            if len(b) < 500: raise OSError("leere Aufnahme")
            with open(ziel + ".neu", "wb") as f: f.write(b)
            return os.replace(ziel + ".neu", ziel)
        except urllib.error.HTTPError as e:
            if e.code not in (408, 429) and e.code < 500 or versuch == 5: raise
        except OSError:
            if versuch == 5: raise
        time.sleep(2 ** versuch)
