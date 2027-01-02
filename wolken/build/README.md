# Wortwolken – Build

Inhalte: `src/themen/*.txt`, eine Datei pro Bereich, in jedem Texteditor bearbeitbar:

    ## essen | 食品与饮料 | Essen und Trinken    Bereich: Kennung | chinesischer Titel | deutscher Titel
    # getraenke | 饮料 | Getränke               Wolke: Kennung | chinesischer Titel | deutscher Titel
    == Heißgetränke                            Untergruppe (bis zu 5, je eine Farbe)
    茶 = Tee                                    Wort = Bedeutung
    还 [huán] = zurückgeben                     Pinyin von Hand, nur bei Mehrfachlesungen nötig
    > 你想喝茶吗？ = Möchtest du Tee?            Beispielsatz

Jedes Wort darf nur in einer Wolke stehen, sonst bricht der Build ab. Kennungen und Pinyin vorhandener Wörter möglichst
nicht ändern: am Paar Wort|Pinyin hängt der Lernstand.

Die Schriftgröße in der Wolke ergibt sich aus der HSK-Stufe, verglichen mit den übrigen Wörtern der Wolke. Pinyin-Ergänzungen stehen in `src/pinyin.txt`,
Kurzbedeutungen einzelner Zeichen in `src/zeichen_de.tsv`. Alles Weitere (Pinyin, HSK-Liste, Audio, Grund-CSS)
kommt aus `../../zeichen/build`.

    python3 build_wolken.py --schriften PFAD/lehrbuch/src/fonts                # mit Audio (Azure, nur Ton: ../../build/nur_ton.py)
    python3 build_wolken.py --schriften PFAD/lehrbuch/src/fonts --ohne-audio   # nur Layout und Texte

Das Ergebnis landet direkt in `wolken/`, samt `sw.js` und `offline.js` (Offline-Nutzung, siehe `../../zeichen/build/offline.py`). Nach Änderungen an Wörtern oder Sätzen immer mit Audio bauen.
Lernstand im Browser: `ww-vok`, getrennt von Lehrbuch (`lb-`) und Zeichen-App (`zw-`).

Hörmodus („Wolke anhören“, „Ganzen Bereich anhören“): `web/app.js` setzt die Clips aus `a/` im Browser zu einer MP3 zusammen
(Deutsch, Pause, zweimal Mandarin). Das setzt die Sprites als MP3 mit fester Bitrate voraus (48 kbit/s, 24 kHz, mono).
Ist in der Wolke eine Untergruppe gewählt, nutzen Hörmodus und Trainer nur sie (`teilwahl` in `web/app.js`).

HSK-Filter „von – bis“ (`ww-hsk`): eine Einstellung für Trainer, Mosaik, Liste und Hörmodus. Die Stufe liest `web/app.js` aus dem HSK-Etikett:
`HSK 4` und `3.0·4` zählen beide als 4, `3.0·7` steht für 7–9, Wörter ohne Stufe hängen am Schalter „ohne Stufe“. Wortmengen immer über `gefiltert(…)` holen.

Tortendiagramm (Startseite und Bereiche, `zeichneTorten` in `web/app.js`): `ampel(w)` leitet die Farbe aus `ww-vok` ab. Gelb = dritter Wert 1 im Eintrag, Rot = Stufe 0 ohne diesen Wert, Grün = alle übrigen geübten Wörter, Grau = noch nicht geübt. Jeder Fehler geht eine Farbe zurück (grün → gelb → rot, neu → rot), jede Runde auf Anhieb eine vor (rot → gelb → grün, neu → grün). Dieselbe Regel gilt für die Punkte in der Wolke, die Wortkarte und die Kacheln.
Der Trainer hat dazu die Wortwahl „Nur unsichere“ (gelb) und „Nur nicht gewusste“ (rot), jeweils aus der Auswahl und auch noch nicht fällige. Der HSK-Filter gilt auch hier.

## Wolkeninsel

Sind alle Wörter einer Wolke gleichzeitig grün, gibt es ihr Inselteil, das danach bleibt (`ww-insel` bzw. `we-insel`, `inselPruefe` in `web/app.js`). Der HSK-Filter zählt dabei nicht. Zugang: Kachel am Ende der Startseite, dazu eine Meldung nach der Runde, in der die Wolke fertig wurde.
`insel.html` läuft als Rahmen über der App (`#insel`). Der Build setzt sie aus `web/insel.tpl.html`, `web/insel.css`, `web/insel.js` und den Skripten der Yúnkāi-Insel (`../../yunkai/{insel,himmel,lebendaten,leben,welt}.js`) zusammen: **Nach Änderungen an diesen Dateien auch die Wortwolken neu bauen.** Die Bilder holt sie aus `../../yunkai/insel/leben2/`; neuer Ordnername dort heißt: auch in `../../zeichen/build/offline.py` ändern.
Kachel, Meldung und Liste zeigen die Standbilder `../b/insel-<Wolke>.webp` (Ansicht bei Tag, aus `leben.js` abgegriffen, 230 × 320). Alles ansehen, ohne zu lernen: `?vorschau#insel`.

## Sprache der Navigation

Obere Leiste, Pfad über dem Titel und Navigation am Ende der Wolke stehen immer in der Sprache der Oberfläche (`data-de` bzw. `["de"]`): `index.html` Deutsch, `english.html` Englisch, `en.html` Chinesisch. Die Lernsprache steht nur in Titeln, Kacheln und Inhalten.

## Geschichten

`src/geschichten/<Bereich>.txt`: `# id | 中文 | Deutsch | Englisch`, danach je Satz `中文 = Deutsch = Englisch`. Der Build bricht ab, wenn eine Vokabel der Wolke in ihrer Geschichte fehlt. Wolken mit Geschichte bekommen in `index.html` und `english.html` den vierten Reiter „Geschichte“. Seit 28.12.2026 haben alle 73 Wolken eine. Pinyin entsteht automatisch und muss gegengelesen werden (Korrekturen in `src/pinyin.txt`; `gesch_pinyin` im Build setzt Großschreibung und die Partikel 得 = de). Ton: `a/g-<id>.mp3`, eine Datei je Geschichte, wird über `<audio>` am Stück gespielt. Nach Textänderungen diese Datei löschen und mit `--neues-audio` bauen.

en.html hat eigene Geschichten in `src/en_geschichten/<Bereich>.txt`: `# id | Titel | 中文`, danach je Satz `Englisch = 中文`, gleiche Handlungen wie oben. `englisch.markiere` erkennt gebeugte Formen (dogs, ran, took a shower). Was es nicht erkennt, wird von Hand zugeordnet: `[dye your hair|dye hair]`, `[text|]` verhindert eine Markierung. Ton: `a/g-<id>-en.mp3`, 80 % des englischen Lerntempos.

## english.html: Mandarin-App mit englischer Oberfläche

Umschalter „Deutsch / English“ oben auf der Startseite. `english.html` hat dieselben Wörter, Sätze, Bilder und denselben Lernstand (`ww-…`) wie `index.html`, nur alles Deutsche auf Englisch. Die Wahl steht in `ww-sprache`; `index.html` leitet beim nächsten Start dorthin weiter.

- Texte der Oberfläche: `L(deutsch, chinesisch, englisch)` in `app.js`, `offline.js` und `build_wolken.py`, `[[deutsch¦chinesisch¦englisch]]` in `index.tpl.html`. Ohne dritten Teil gilt der deutsche Text auch für Englisch, bei neuen Texten also immer mitschreiben.
- Inhalte: `src/mandarin_en/*.txt` (gleiche Reihenfolge wie `src/themen/`), `zeichen.tsv`, `herleitung.tsv`. Jedes neue Wort in `src/themen/` braucht dort eine Zeile, sonst bricht der Build ab.
- Ton: Englisch aus `t-…-en.mp3` (en.html), nur dort fehlende Texte stehen in `t-…-us.mp3`. Nach Änderungen an `src/en/` oder `src/mandarin_en/` betroffene `-us.mp3` löschen und mit `--neues-audio` bauen.

## en.html: Englisch für Chinesen

Eigene Lernrichtung mit eigenem Link: gelernt wird Englisch (mit Lautschrift und CEFR-Niveau), Übersetzung und Oberfläche sind chinesisch.
Inhalte in `src/en/*.txt`, Format im Kopf von `englisch.py`. Es sind eigene Wortlisten, keine 1:1-Übersetzung: Was im Englischen ein Wort ist (uncle), steht nur einmal da.
In `en.html` erscheinen nur Wolken, die in `src/en/` stehen. Niveau nach CEFR-J Wordlist 1.5, C1/C2 nach Octanove (beide Quellen müssen genannt bleiben, stehen in der Legende); Wortgruppen und Wörter ohne Listeneintrag sind geschätzt, Lautschrift amerikanisch.

`app.js`, `app.css` und Bilder sind gemeinsam. Oberflächentexte: `[[Deutsch¦中文]]` in `web/index.tpl.html`, `L("Deutsch", "中文")` in `app.js`, `offline.js` und im Build.
Lernstand `we-vok`, getrennt von `ww-vok`; Schlüssel ist das Paar Wort|Lautschrift.
`en.html` ist eigenständig und nur über den eigenen Link erreichbar.

Ton: `a/t-…-en.mp3` (Englisch) und `a/t-…-zh.mp3` (Chinesisch, normales Tempo). Nach neuen Inhalten mit `--neues-audio` bauen, erzeugt nur fehlende Tondateien. Wurde ein Text geändert, die betroffene MP3 vorher löschen.
Bilder mit deutscher Beschriftung brauchen eine Fassung `b/en-….webp`, die dann von selbst genommen wird (`symbole/englisch_text.py` rendert sie neu, auch „ich“ → „me“).
Für `en.html` geht eine chinesisch beschriftete Fassung `b/zh-….webp` vor (`symbole/chinesisch_text.py ZIEL --einbauen`); `english.html` nimmt weiter `en-`.
Hat ein englisches Wort mehrere Bedeutungen (orange: Farbe, Frucht), bekommt die zweite `#2` hinter dem Bild und damit einen eigenen Lernstand.

## Bilder (Abfrage „Bild“, Ansicht „Mosaik“)

`src/bilder.txt` ordnet jedem Wort ein Fluent Emoji zu: `Wort=Bild` heißt eindeutig (jedes Bild höchstens einmal), `Wort~Bild` nur passend. In der App steht seit 28.12.2026 unter jedem Bild das Wort (Wunsch Thomas).
Wörter ohne Eintrag bekommen das Piktogramm ihrer Untergruppe und das deutsche Wort. Neue Untergruppen brauchen ein Piktogramm in der Zeile `g:`.
Kommt ein Bild neu dazu, zuerst `bilder.js` laufen lassen (Anleitung im Kopf der Datei), dann `build_wolken.py`.

Eigene 3D-Symbole (`=3d`, `~3d`) entstehen in `symbole/` mit Blender als Python-Modul (`pip install bpy pillow`):
`w_*.py` enthält je Wort eine Funktion, `python3 rendern.py ORDNER` rendert sie, `python3 einbauen.py ORDNER WOLKE …` übernimmt sie nach `../b/s-*.webp`.
Bilder liegen in `../b/`, Lizenz in `../b/LIZENZ.txt`.

Durchsicht aller fertigen Bilder: `symbole/abnahme/gesamt.py ZIEL` baut eine Seite mit den Bildern aus `b/`, nach Bereichen, mit Anmerkung je Bild. Die Anmerkungen stehen in der Datenbank der Seite unter `marken-<Bereich>/<Codepunkte>`, Aufbau siehe Kopf des Skripts in `gesamt.html`. Test: `gesamt_test.js`.
