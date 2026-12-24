# Zeichen & Wortfamilien – Build

Inhalte: `src/themen/*.yaml` (ein Thema pro Datei, 216 Zeichen).
Build im Projektordner `zeichen_app/` (neben `lehrbuch/`):

    python3 -I build_zeichen.py            # mit Audio (edge-tts, Xiaoxiao −15 %)
    python3 -I build_zeichen.py --ohne-audio

Ergebnis `dist/` → in diesen Ordner `zeichen/` kopieren, danach für die Offline-Nutzung im Repo:

    python3 zeichen/build/offline.py zeichen

Das schreibt `sw.js` und `offline.js` mit den Prüfsummen der veröffentlichten MP3s und muss nach jeder Änderung laufen,
auch nach Änderungen nur an `index.html`, `app.js` oder `app.css`.

Pinyin im Fließtext von Hand vorgeben: `地{dì}`.
