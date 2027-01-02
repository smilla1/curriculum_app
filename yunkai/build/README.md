# 云开 · Yúnkāi

Eigene App neben den Wortwolken: Der Himmel ist voll, jedes Wort wird mit seinen Tönen weggewischt.
Oberfläche Deutsch und Englisch, Texte in `../app.js` (`DE`, `EN`). Shader für den Himmel in `../himmel.js`.

    python3 build.py --schriften ORDNER    # nach Änderungen an Wörtern oder Oberflächentexten
    python3 build.py                                        # nach jeder anderen Änderung: schreibt sw.js neu

Der letzte Schritt vor jedem Commit ist immer `build.py`, sonst sehen Geräte die Änderung nicht.
Wörter und Sätze stammen aus `../../wolken` (fertige Seiten), Bilder werden direkt aus `../../wolken/b/` geladen.

Ton: `python3 vertonen.py` nimmt fehlende Clips über Azure auf (Xiaoxiao, 85 % Tempo, Technik in `../../build/azure_tts.py`), `--alle` nimmt alles neu auf. Danach `TON` in `build.py` erhöhen und Yúnkāi, Pèng und Dēnghǎi neu bauen, sonst spielen Geräte die gespeicherten alten Clips. Keine Clips aus `../../wolken/a` übernehmen, die stammen noch aus edge-tts (keine Rechte für den Verkauf).

- Lernstand im Browser: `yk-stand`, getrennt von allen anderen Apps. Schlüssel: Hash aus Wort|Pinyin, auch in Wolkenpost-Links. Beides nicht ändern.
- Himmel des Tages: `tagesWoerter(nr)`, Nr. 1 = 31.12.2026. Änderungen an Wortliste, Reihenfolge oder Stufen ändern künftige Tage.
- Wolkenpost: Nachricht, Name und Wörter stecken base64-kodiert im Link hinter `#p=`, es gibt keinen Server.
- Töne: `tonAus` (Strich → Ton), `erlaubt` (Tonveränderungen bei 3+3, 一, 不).
- Sternbilder: ein Zeichen je Wolke (`ZEICHEN` in build.py), Striche aus hanzi-writer-data, Lizenz in `../LIZENZ_STERNBILDER.txt`.

Schriften: `ORDNER` enthält SourceHanSansCN-Light/Normal/Bold.otf (Projektablage lehrbuch/src/fonts), LXGWWenKaiGB-Regular.ttf (github.com/lxgw/LxgwWenkaiGB) und LongCang-Regular.ttf (Google Fonts). Was fehlt, bleibt unverändert.
Der Build verschmilzt überlappende Striche (skia-pathops), sonst zeigt das iPhone an Kreuzungen dunkle Nähte.
Neue Zeichen brauchen einen neuen Auszug, sonst fällt nur dieses Zeichen auf eine andere Schrift zurück.
Einstellungen in `yk-stand`: `schrift` (hand, notiz, klar), `musik` (an, aus), `klang` (saiten, schalen, natur), `ton` (Hauptschalter für alles).

Lernstand sichern und laden: `../sicherung.js`, gemeinsam für Yúnkāi, Pèng und Dēnghǎi. Nach einer Änderung daran alle drei Apps neu bauen.

## Insel und eigenes Sternbild (welt.js)

- Gelöst ist eine Wolke, wenn jedes ihrer Wörter in `st.w` steht. Jede gelöste Wolke wird eine Scholle auf der Insel (`#insel`), der Auftritt kommt am Rundenende. `st.insel` merkt sich gezeigte Schollen.
- `insel.py`: rendert die 73 Schollen mit Blender aus den Symbolmodellen der Wortwolken. `python3 insel.py ORDNER [--nur ids] --proben 40`, danach `python3 insel.py ORDNER --webp` (schreibt `insel/4/*.webp` und `insel.js`; diese Standbilder sieht nur, wer kein WebGL 2 hat). Bilder liegen dauerhaft im Gerätespeicher: bei geänderten Bildern `VER` erhöhen.
- Die Wortwolken-App zeigt dieselbe Insel (`../../wolken/insel.html`): nach Änderungen an `insel.js`, `himmel.js`, `lebendaten.js`, `leben.js` oder `welt.js` auch `../../wolken/build/build_wolken.py --ohne-audio` laufen lassen.
- Leben auf der Insel: `../leben.js` zeichnet alle Schollen mit WebGL 2 (Bewegung, Tag und Nacht nach Uhrzeit, Bewohner). Die beweglichen Teile, Lampen und Ankerpunkte stehen in `insel_leben.py` (5 Stücke, 10 Bewohner) und `insel_stuecke.py` (68 Stücke), die Bewegungen in `../leben.js` (`STUECK`, `PLAN`, `EIGENES`).
- Ablauf: `python3 insel.py ORDNER --leben [--nur ids,leute] --proben 40` (vorhandene Dateien werden übersprungen, geänderte vorher löschen), dann `python3 leben_packen.py ORDNER ../insel/leben2` und `mv ../insel/leben2/leben.js ../lebendaten.js`. Geänderte Bilder brauchen einen neuen Ordnernamen (`leben2`), dazu `quelle` in `../leben.js` und den Pfad in `LEBEN.dateien` anpassen.
- 3D-Netze: Stücke mit `netze=` in `insel_stuecke.py` liefern zusätzlich echte Dreiecksnetze (`ID_netz.json`) und Kugelbilder je Material bei Tag (`ID_ktNN`) und Nacht (`ID_knNN`). `leben_packen.py` legt sie in `netze.bin` und `netze.webp` ab, `leben.js` dreht, verformt, verdeckt und schneidet sie in Echtzeit (Funktion `netz`, Bewegungen in `EIGENES`).
- `zeichen.py`: Strichdaten von 3790 Zeichen für das eigene Sternbild (`#stern`, `st.eigen`), aus dem npm-Paket hanzi-writer-data.
- Vorschau ohne Lernen: `?vorschau` an die Adresse hängen. Es wird nichts gespeichert.

## Beispielsätze

Wörter ohne Satz in der Wortwolken-App bekommen einen aus `saetze/*.txt` (`# wolke`, dann `中文|Deutsch|Englisch`). Der Build ordnet zu und meldet Wörter ohne Satz. Pinyin kommt automatisch, Korrekturen stehen in `saetze_pinyin.txt` (Wort, Tab, Pinyin); neue Sätze immer durchsehen. Braucht `pypinyin`.
Nach neuen Sätzen: `build.py`, dann `vertonen.py`, dann noch einmal `build.py`. Bis zur Aufnahme zeigt die App den Satz ohne Lautsprecher.
