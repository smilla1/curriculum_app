# Zeichen & Wortfamilien – Build

Inhalte: `src/themen/*.yaml` (ein Thema pro Datei, 116 Zeichen).
Build im Projektordner `zeichen_app/` (neben `lehrbuch/`):

    python3 -I build_zeichen.py            # mit Audio (edge-tts, Xiaoxiao −15 %)
    python3 -I build_zeichen.py --ohne-audio

Ergebnis `dist/` → in diesen Ordner `zeichen/` kopieren.
Pinyin im Fließtext von Hand vorgeben: `地{dì}`.
