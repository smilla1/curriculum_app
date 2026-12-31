"""Sprachaufnahmen über Azure Speech (Bezahltarif S0, kommerzielle Nutzung laut Microsoft Product Terms erlaubt).
Genutzt von den vertonen-Skripten der Apps. Der Schlüssel steht nie im Repo: In der Cloud-Umgebung setzt ihn das
Network Secret ein (Header Ocp-Apim-Subscription-Key), lokal kommt er aus der Umgebungsvariable AZURE_SPEECH_KEY.
Kosten: Jede Aufnahme wird mitgezählt (AZURE_ZAEHLER = Datei mit der Summe). Über AZURE_GRENZE Dollar bricht sprich() vorher ab.
"""
import atexit, os, random, re, threading, time, urllib.error, urllib.request
from xml.sax.saxutils import escape

REGION = os.environ.get("AZURE_SPEECH_REGION", "germanywestcentral")
FORMAT = "riff-24khz-16bit-mono-pcm"  # unkomprimiert, damit nur einmal (nach dem Schneiden) kodiert wird

PREIS = 15 / 1e6  # Dollar je berechnetes Zeichen, Stand Ende 2026
GRENZE = float(os.environ.get("AZURE_GRENZE", "50"))
ZAEHLER = os.environ.get("AZURE_ZAEHLER")
SCHLOSS = threading.Lock()
gezaehlt = int(open(ZAEHLER).read()) if ZAEHLER and os.path.exists(ZAEHLER) else 0


def berechnet(s):
    """Zeichen, die Azure abrechnet: alles außer <speak> und <voice>, chinesische Zeichen doppelt."""
    s = re.sub(r"</?(?:speak|voice)[^>]*>", "", s)
    return len(s) + len(re.findall(r"[\u3400-\u9fff]", s))


def zaehle(s):
    global gezaehlt
    with SCHLOSS:
        neu = gezaehlt + berechnet(s)
        if neu * PREIS > GRENZE: raise SystemExit(f"Kostengrenze {GRENZE:.0f} $ erreicht, bisher {gezaehlt * PREIS:.2f} $")
        gezaehlt = neu


@atexit.register
def merke():
    if ZAEHLER:
        with open(ZAEHLER, "w") as f: f.write(str(gezaehlt))


def ssml(text, stimme, tempo="+0%", lesung=None):
    """lesung: Aussprache von Hand als SAPI-Pinyin, z. B. "huan 2", für Zeichen mit mehreren Lesungen.
    In Sätzen als Wörterbuch {Umgebung: (Zeichen, Pinyin)}, z. B. {"很干": ("干", "gan 1")}."""
    t = escape(text)
    if isinstance(lesung, dict):
        for umgebung, (z, p) in lesung.items():
            t = t.replace(umgebung, umgebung.replace(z, f'<phoneme alphabet="sapi" ph="{p}">{z}</phoneme>'))
    elif lesung: t = f'<phoneme alphabet="sapi" ph="{lesung}">{t}</phoneme>'
    if tempo not in ("+0%", "0%"): t = f'<prosody rate="{tempo}">{t}</prosody>'
    return f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="{stimme[:5]}"><voice name="{stimme}">{t}</voice></speak>'


def sprich(text, ziel, stimme, tempo="+0%", lesung=None, format=FORMAT):
    """Nimmt einen Text auf und schreibt die Datei nach ziel (WAV, wenn kein anderes Format genannt ist)."""
    kopf = {"Content-Type": "application/ssml+xml", "X-Microsoft-OutputFormat": format, "User-Agent": "tts-build"}
    if os.environ.get("AZURE_SPEECH_KEY"): kopf["Ocp-Apim-Subscription-Key"] = os.environ["AZURE_SPEECH_KEY"]
    r = urllib.request.Request(f"https://{REGION}.tts.speech.microsoft.com/cognitiveservices/v1", (s := ssml(text, stimme, tempo, lesung)).encode(), kopf)
    zaehle(s)   # einmal je Aufnahme, abgelehnte Anfragen berechnet Azure nicht
    for versuch in range(10):
        try:
            with urllib.request.urlopen(r, timeout=40) as a: b = a.read()
            if len(b) < 500: raise OSError("leere Aufnahme")
            with open(ziel + ".neu", "wb") as f: f.write(b)
            return os.replace(ziel + ".neu", ziel)
        except urllib.error.HTTPError as e:
            if e.code not in (408, 429) and e.code < 500 or versuch == 9: raise
            time.sleep(float(e.headers.get("Retry-After") or 0))   # 429: Azure drosselt
        except OSError:
            if versuch == 9: raise
        time.sleep(min(30, 2 ** versuch) * random.uniform(.7, 1.3))
