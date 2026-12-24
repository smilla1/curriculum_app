# Tontest

Testseite: einzelne Silben nachsprechen, die Seite erkennt den Ton (1 bis 4) am Tonhöhenverlauf. Läuft komplett im Browser, ohne Spracherkennung und ohne Upload.

- `pitch.js` Tonhöhe, `kern.js` Merkmale und Erkennung, `modell.js` trainierte Netze, `daten.js` Silben und Tonkurven der Sprecherin
- `rekorder.js` AudioWorklet für die Aufnahme

## Neu bauen

1. `node build/merkmale.mjs jobs.json out 0 1` mit `jobs.json` = `[{"id": "sprecher|silbe|ton", "file": "…", "snr": 10}]` (`snr` optional: Rauschen zumischen)
2. `python3 build/train.py out` prüft mit jeweils ausgelassenem Sprecher und schreibt `modell.js`
3. `node build/daten.mjs <audio-cmn-Ordner>` schreibt `daten.js` und `a/`

Trainingsdaten: [audio-cmn](https://github.com/hugolpz/audio-cmn) (Yue Tan, Chen Wang, CC BY-SA), [mp3-chinese-pinyin-sound](https://github.com/davinfifield/mp3-chinese-pinyin-sound), [HanTTS](https://sourceforge.net/projects/hantts/). Die Audios in `a/` stammen von Yue Tan (CC BY-SA).
