# 碰 · Pèng

Spiel mit den Wörtern der Wortwolken (1967 Wörter mit zwei oder drei Zeichen): Zeichen fallen als Tropfen, passende verschmelzen zum Wort.

- `../app.js` Spiel, Oberfläche (Texte `DE`, `EN`), Wortnetz. `../tropfen.js` Shader der Flüssigkeit. `../musik.js` erzeugte Musik (kein Sample) und Stimme.
- Wörter und Ton kommen aus `../../yunkai` (`daten.js`, `a/`). Diese App also nicht ohne yunkai ausliefern.
- Nach jeder Änderung `python3 build.py`, bei neuen Zeichen oder Texten mit `--schriften PFAD/lehrbuch/src/fonts`.
- Lernstand im Browser: `pg-stand`. Schlüssel der Wörter wie in yunkai.
- `?q=0.6` in der Adresse legt die Auflösung des Shaders fest (zum Testen), sonst passt sie sich dem Gerät an.
- Farbe = Ton: 1 rot, 2 gelb, 3 grün, 4 blau, neutral violett.

Lernstand sichern und laden: `../yunkai/sicherung.js`, gemeinsam für Yúnkāi, Pèng und Dēnghǎi. Nach einer Änderung daran alle drei Apps neu bauen.
