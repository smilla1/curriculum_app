# 云开 · Yúnkāi

Eigene App neben den Wortwolken: Der Himmel ist voll, jedes Wort wird mit seinen Tönen weggewischt.
Oberfläche Deutsch und Englisch, Texte in `../app.js` (`DE`, `EN`). Shader für den Himmel in `../himmel.js`.

    python3 build.py --schriften PFAD/lehrbuch/src/fonts    # nach Änderungen an Wörtern oder Oberflächentexten
    python3 build.py                                        # nach jeder anderen Änderung: schreibt sw.js neu

Der letzte Schritt vor jedem Commit ist immer `build.py`, sonst sehen Geräte die Änderung nicht.
Wörter, Sätze und Ton stammen aus `../../wolken` (fertige Seiten), Bilder werden direkt aus `../../wolken/b/` geladen.
Wurde dort ein Clip neu vertont, die gleichnamige Datei in `../a/` löschen und neu bauen.

- Lernstand im Browser: `yk-stand`, getrennt von allen anderen Apps. Schlüssel: Hash aus Wort|Pinyin, auch in Wolkenpost-Links. Beides nicht ändern.
- Himmel des Tages: `tagesWoerter(nr)`, Nr. 1 = 31.12.2026. Änderungen an Wortliste, Reihenfolge oder Stufen ändern künftige Tage.
- Wolkenpost: Nachricht, Name und Wörter stecken base64-kodiert im Link hinter `#p=`, es gibt keinen Server.
- Töne: `tonAus` (Strich → Ton), `erlaubt` (Tonveränderungen bei 3+3, 一, 不).
- Sternbilder: ein Zeichen je Wolke (`ZEICHEN` in build.py), Striche aus hanzi-writer-data, Lizenz in `../LIZENZ_STERNBILDER.txt`.
