# Wortwolken – Build

Inhalte: `src/themen/*.txt`, eine Datei pro Thema, in jedem Texteditor bearbeitbar:

    # essen | 饮食 | Essen und Trinken      Kennung | chinesischer Titel | deutscher Titel
    == Getränke                             Untergruppe (bis zu 4, je eine Farbe)
    茶 = Tee                                Wort = Bedeutung
    还 [huán] = zurückgeben                 Pinyin von Hand, nur bei Mehrfachlesungen nötig
    > 你想喝茶吗？ = Möchtest du Tee?        Beispielsatz

Die Schriftgröße in der Wolke ergibt sich aus der HSK-Stufe. Pinyin-Ergänzungen stehen in `src/pinyin.txt`,
Kurzbedeutungen einzelner Zeichen in `src/zeichen_de.tsv`. Alles Weitere (Pinyin, HSK-Liste, Audio, Grund-CSS)
kommt aus `../../zeichen/build`.

    python3 build_wolken.py --schriften PFAD/lehrbuch/src/fonts                # mit Audio (edge-tts)
    python3 build_wolken.py --schriften PFAD/lehrbuch/src/fonts --ohne-audio   # nur Layout und Texte

Das Ergebnis landet direkt in `wolken/`. Nach Änderungen an Wörtern oder Sätzen immer mit Audio bauen.
Lernstand im Browser: `ww-vok`, getrennt von Lehrbuch (`lb-`) und Zeichen-App (`zw-`).
