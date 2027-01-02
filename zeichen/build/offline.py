#!/usr/bin/env python3
"""Macht eine fertig gebaute App offline nutzbar: schreibt sw.js und offline.js und stempelt index.html.

Aufruf: python3 offline.py APP-ORDNER     (zeichen/ oder wolken/; der Ordnername ist der Name des Speichers)
Zuletzt ausführen, auf den Dateien, die wirklich veröffentlicht werden: Die Prüfsummen gelten für genau diese MP3s.
manifest.json und icon-*.png liegen fest im App-Ordner.
"""
import glob, hashlib, json, os, re, sys

WEB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "web")


def lies(p):
    with open(p, "rb") as f: return f.read()

def summe(b): return hashlib.md5(b).hexdigest()[:8]

def schreibe(p, text):
    with open(p, "w", encoding="utf-8", newline="\n") as f: f.write(text)


def offline(ordner):
    ordner = os.path.abspath(ordner)
    app, pfad = os.path.basename(ordner), lambda *t: os.path.join(ordner, *t)
    ton = {}
    for f in sorted(glob.glob(pfad("a", "*.mp3"))):
        b = lies(f)
        ton[os.path.basename(f)[:-4]] = [summe(b), len(b)]
    for f in sorted(glob.glob(pfad("b", "*.webp"))):   # Bilder der Wortwolken, Schlüssel „b/name“
        b = lies(f)
        ton["b/" + os.path.basename(f)[:-5]] = [summe(b), len(b)]
    insel = pfad("..", "yunkai", "insel", "leben2")   # Wolkeninsel: Bilder aus Yúnkāi, Schlüssel „i/leben2/name.webp“, bei Änderung neuer Ordnername statt Prüfsumme
    if app == "wolken":
        for f in sorted(glob.glob(os.path.join(insel, "*"))): ton["i/leben2/" + os.path.basename(f)] = [0, os.path.getsize(f)]
    kopf = "window.OFFLINE = " + json.dumps({"app": app, "ton": ton}, separators=(",", ":")) + ";\n"
    schreibe(pfad("offline.js"), kopf + lies(os.path.join(WEB, "offline.js")).decode())

    # Prüfsumme an die Adressen hängen, damit nie eine alte app.js zu einer neuen Seite geladen wird
    weitere = [d for d in ("en.html", "manifest-en.json", "english.html", "manifest-english.json", "insel.html") if os.path.exists(pfad(d))]   # englische Fassung der Wortwolken
    for seite in ["index.html"] + [d for d in weitere if d.endswith(".html")]:
        html = lies(pfad(seite)).decode()
        html = re.sub(r'"(app\.css|app\.js|offline\.js)(?:\?v=\w*)?"', lambda m: f'"{m[1]}?v={summe(lies(pfad(m[1])))}"', html)
        schreibe(pfad(seite), html)

    dateien = ["index.html", "app.css", "app.js", "offline.js", "manifest.json"] + weitere
    dateien += sorted(os.path.relpath(f, ordner).replace(os.sep, "/") for m in ("fonts/*.woff2", "icon-*.png") for f in glob.glob(pfad(m)))
    version = summe(b"".join(lies(pfad(d)) for d in dateien))
    sw = lies(os.path.join(WEB, "sw.tpl.js")).decode()
    for k, v in {"APP": app, "VERSION": version, "DATEIEN": json.dumps(["./"] + dateien)}.items():
        sw = sw.replace("{{" + k + "}}", v)
    schreibe(pfad("sw.js"), sw)
    print(f"offline: {app}-{version}, {len(ton)} Ton- und Bilddateien, {sum(g for _, g in ton.values()) / 1e6:.1f} MB")


if __name__ == "__main__":
    if len(sys.argv) != 2: sys.exit(__doc__)
    offline(sys.argv[1])
