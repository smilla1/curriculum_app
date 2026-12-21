# 一步一步学中文 – Lehrbuch-App HSK 3 + HSK 4

Mobile Web-App (PWA) zum Lehrbuch „Schritt für Schritt Chinesisch“: Band 1 (HSK 3) und Band 2 (HSK 4), 25 bzw. 20 Lektionen, mit Dialogen, Grammatik, Lesetext, Übungen, Vokabeln und Hörteil.

- Darkmode, Source Han Sans (als Teilmenge eingebettet)
- Abschnittsleiste pro Lektion, Schalter für Pinyin, Übersetzung und Lösungen
- Mini-Player (−10 s / Play / +30 s), Tippen auf einen Satz springt im Audio dorthin
- Fortschritt: gelesene Abschnitte, ein Stempel je Lektion (Stempelheft), Serie der Lerntage; gespeichert nur lokal im Browser
- Offline-fähig über Service Worker: einmal online öffnen, dann in Safari „Zum Home-Bildschirm“

Die App-Dateien liegen im Hauptverzeichnis (GitHub Pages: Branch `main`, Ordner `/`).
`build/` enthält das Build-Skript und die Vorlagen; es erwartet daneben die Lehrbuch-Quellen (`lehrbuch/src`, `lehrbuch/audio`).
