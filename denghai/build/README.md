# 灯海 · Dēnghǎi

Ruhige Lern-App mit den Vokabeln der Wortwolken. Das Handy ist ein Fenster auf einen nächtlichen See: sechs Laternen stehen ringsum, jede trägt ein Wort.

1. **Entzünden**: hindrehen, hören, nachsprechen (oder Finger auflegen), die Laterne leuchtet. Die Aussprache wird nicht bewertet.
2. **Lauschen**: das Wort kommt per Raumklang aus seiner Richtung, man dreht sich hin.
3. **Loslassen**: nur die Bedeutung steht da, man findet die Laterne wieder und pustet sie in den Himmel (oder wischt nach oben).

Gelernte Wörter bleiben als Lichter am Himmel. „Einfach hier bleiben“ flüstert sie zu und dunkelt den Bildschirm ab. „In meinem Zimmer“ zeigt die Laternen im Kamerabild.

- `see.js` WebGL-Szene, `klang.js` Raumklang, Musik und Mikrofonauswertung, `app.js` Ablauf. Keine Bibliotheken.
- Wörter und Clips kommen aus `../yunkai/` (Speicher `medien-yunkai` wird mitbenutzt). Lernstand: `dh-stand`, Abstände 1, 2, 4, 8, 16, 35, 90 Tage.
- Zeiten laufen über die Bilduhr (`bis`, `ruhe`), im Hintergrund steht alles still.
- Mond, Himmelsfarbe und Jahreszeit richten sich nach dem Datum, Feuerwerk an Silvester und zum chinesischen Neujahr (Liste `FEST` bis 2030).
- Ton und Kamerabild werden nur auf dem Gerät ausgewertet, nichts wird gespeichert oder gesendet.
- `?q=0.6` setzt die Auflösung fest (Test).

Letzter Schritt vor jedem Commit: `python3 denghai/build/build.py`. Mit `--schrift NotoSerifSC.ttf` entsteht der Schriftauszug neu (nötig nach neuen Zeichen).
Schrift: Noto Serif SC, SIL Open Font License 1.1.

Lernstand sichern und laden: `../yunkai/sicherung.js`, gemeinsam für Yúnkāi, Pèng und Dēnghǎi. Nach einer Änderung daran alle drei Apps neu bauen.
