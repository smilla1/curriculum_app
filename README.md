# 一步一步学中文 – Lehrbuch-App HSK 3 + HSK 4

Mobile Web-App (PWA) zum Lehrbuch „Schritt für Schritt Chinesisch“: Band 1 (HSK 3) und Band 2 (HSK 4), 25 bzw. 20 Lektionen, mit Dialogen, Grammatik, Lesetext, Übungen, Vokabeln und Hörteil.

- Darkmode, Source Han Sans (als Teilmenge eingebettet)
- Abschnittsleiste pro Lektion, Schalter für Pinyin, Übersetzung und Lösungen
- Mini-Player (−10 s / Play / +30 s), Tippen auf einen Satz springt im Audio dorthin
- Fortschritt: gelesene Abschnitte, ein Stempel je Lektion (Stempelheft), Serie der Lerntage; gespeichert nur lokal im Browser
- Vokabeltrainer: Deutsch → Mandarin, Mandarin → Deutsch oder nur hören; Lösung nach dem Sprechen (Mikrofon) oder nach fester Pause; Lernstand mit wachsenden Abständen (1, 3, 7, 16, 35 Tage), als Datei sicherbar
- Übungen zum Tippen: 663 Aufgaben in allen 45 Lektionen (Satz bauen, Lücken, Richtig oder falsch) mit sofortiger Auswertung, Begründung und Ton zum fertigen Satz; auch mehrere richtige Antworten je Aufgabe
- Suche über beide Bände (Deutsch, Pinyin mit oder ohne Tonzeichen, Hanzi); Suchwörter je Grammatikthema stehen in `STICHWORTE` in `build/build_app.py`
- Offline-fähig über Service Worker: einmal online öffnen, dann in Safari „Zum Home-Bildschirm“

Die App-Dateien liegen im Hauptverzeichnis (GitHub Pages: Branch `main`, Ordner `/`).
`build/` enthält das Build-Skript und die Vorlagen; es erwartet daneben die Lehrbuch-Quellen (`lehrbuch/src`, `lehrbuch/audio`).

Übungen zum Tippen: Die Aufgaben kommen aus den Lehrbuch-Quellen, Übersetzungen, Hinweise und weitere richtige Antworten stehen in `build/uebungen_hsk3.txt` und `build/uebungen_hsk4.txt`. Nach Änderungen an Sätzen zuerst `vertonen.py ZIEL AUFNAHMEN` (Azure, siehe `build/azure_tts.py`, schreibt die MP3s nach `audio/uebungen` und die Byte-Bereiche nach `build/uebungen_ton.json`), dann `build_app.py`.

## Weitere Apps im Repo

- `zeichen/`: Zeichen & Wortfamilien
- `wolken/`: Wortwolken, 13 Bereiche mit 73 Wolken und 2253 Wörtern, Audio, Bildkarten, Mosaik und eigenem Vokabeltrainer (Build siehe `wolken/build/README.md`)
- `tontest/`: Testseite, erkennt beim Nachsprechen einzelner Silben den Ton (siehe `tontest/README.md`)
