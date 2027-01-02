# Zeichen & Wortfamilien – Build

Inhalte: `src/themen/*.yaml` (ein Thema pro Datei, 216 Zeichen).
Build im Projektordner `zeichen_app/` (neben `lehrbuch/`):

    python3 -I build_zeichen.py            # mit Audio (Azure, Xiaoxiao −15 %)
    python3 -I build_zeichen.py --ohne-audio

Ergebnis `dist/` → in diesen Ordner `zeichen/` kopieren, danach für die Offline-Nutzung im Repo:

    python3 zeichen/build/offline.py zeichen

Das schreibt `sw.js` und `offline.js` mit den Prüfsummen der veröffentlichten MP3s und muss nach jeder Änderung laufen,
auch nach Änderungen nur an `index.html`, `app.js` oder `app.css`.

Pinyin im Fließtext von Hand vorgeben: `地{dì}`.

Schriften: `schriften.py` verschmilzt nach dem Auszug überlappende Striche (sonst dunkle Nähte auf dem iPhone) und schreibt `hand.woff2` und `notiz.woff2` für die Wahl „Chinesische Schrift“.
Gilt auch für Lehrbuch, Wortwolken, Pèng und Dēnghǎi. Quellen LXGWWenKaiGB-Regular.ttf und LongCang-Regular.ttf liegen bei den übrigen Schriften (Projektablage lehrbuch/src/fonts). Braucht skia-pathops.

## Englische Fassung (english.html)

Gleiche App mit englischer Oberfläche für Leute, die Mandarin lernen. Umschalter Deutsch / English auf der Startseite, Lernstand gemeinsam (`zw-vok`).

    AZURE_ZAEHLER=/mnt/project-files/azure/verbrauch.txt python3 zeichen/build/zeichen_en.py    # oder --ohne-audio
    python3 zeichen/build/offline.py zeichen

Das Skript läuft im Repo, baut auf der veröffentlichten `index.html` auf und ersetzt nur das Deutsche. Übersetzungen: `src/en/` (Format im Kopf von `zeichen_en.py`).
Neue oder geänderte deutsche Inhalte brauchen dort einen Eintrag, sonst bricht es ab. Aufgenommen werden nur Tondateien mit geändertem Text (`src/en/ton.json`).
Texte der Oberfläche stehen zweisprachig in `web/index.tpl.html` (`[[Deutsch¦Englisch]]`) und `web/app.js` (`L("Deutsch", "English")`).
Das Skript schreibt auch den Rahmen von `index.html`, `app.js` und `app.css` neu.
