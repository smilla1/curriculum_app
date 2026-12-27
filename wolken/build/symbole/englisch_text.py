"""Beschriftungen der Symbole für en.html: python3 englisch_text.py PNG-ORDNER [--nur 门票,票] [--teil I/N]
Rendert jedes Symbol mit deutscher Beschriftung noch einmal auf Englisch und schreibt ../../b/en-s-*.webp; englisch.py nimmt diese Fassung von selbst.
„ich“ in den Stammbäumen übernimmt englisch_ich.py."""
import argparse, glob, importlib, os, sys
hier = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, hier)
import werkzeug

TEXT = {"FIRMA": "COMPANY", "CHEF": "BOSS", "ICH": "I", "KÜNDIGE": "QUIT", "NOTFALL": "EMERGENCY", "ANMELDUNG": "REGISTRATION", "Rezept": "Rx", "BIO": "ORGANIC",
        "NEU": "NEW", "NEU!": "NEW!", "Hallo!": "Hello!", "TITEL": "TITLE", "BUM": "BOOM", "Hilfe!": "Help!", "STRAFE": "FINE", "AUSWEIS": "ID CARD", "VERMISST": "MISSING",
        "ZIEL": "FINISH", "KINO": "CINEMA", "RECHNUNG": "INVOICE", "ANGEBOT": "SALE", "SUPERMARKT": "SUPERMARKET", "AUTOR": "AUTHOR", "ROMAN": "NOVEL", "REGELN": "RULES",
        "Komm": "Come to", "zur Party!": "my party!", "REISEN": "TRAVEL", "ZOLL": "CUSTOMS", "2. HAND": "USED", "JAHRE": "YEARS", "Di": "Tu", "Mi": "We", "Do": "Th", "So": "Su",
        "Januar": "January", "Februar": "February", "März": "March", "Mai": "May", "Juni": "June", "Juli": "July", "Oktober": "October", "Dezember": "December",
        "O": "E",   # Kompass: Osten
        "88,00": "88.00", "9,8": "9.8", "−2,5": "−2.5", "9,99": "9.99", ",14": ".14", ",": "."}
_text, ersetzt = werkzeug.text, []


def text(s, g, *a, **k):
    """Wie werkzeug.text, aber englisch; längere Wörter werden so weit verkleinert, dass sie auf dieselbe Fläche passen."""
    if s not in TEXT: return _text(s, g, *a, **k)
    ersetzt.append(s)
    alt = _text(s, g, *a, **k); werkzeug.bpy.context.view_layer.update(); breite = alt.dimensions.x
    werkzeug.bpy.data.objects.remove(alt)
    neu = _text(TEXT[s], g, *a, **k); werkzeug.bpy.context.view_layer.update()
    if neu.dimensions.x <= breite * 1.08: return neu
    g *= breite * 1.08 / neu.dimensions.x
    werkzeug.bpy.data.objects.remove(neu)
    return _text(TEXT[s], g, *a, **k)


if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("ziel"); a.add_argument("--nur"); a.add_argument("--teil", default="0/1"); a = a.parse_args()
    werkzeug.text = text   # vor dem Laden der übrigen Module, sie holen sich text von hier
    from PIL import Image
    import teile, leute, essen, verkehr
    for f in sorted(glob.glob(hier + "/w_*.py")): importlib.import_module(os.path.basename(f)[:-3])
    os.makedirs(a.ziel, exist_ok=True); i, n = map(int, a.teil.split("/"))
    for wort in [w for w in teile.WORT if not a.nur or w in a.nur.split(",")][i::n]:
        f, az, el, _ = teile.WORT[wort]; teile.leer(); ersetzt.clear(); f()
        if not ersetzt: continue
        szene = teile.bpy.context.scene; szene.render.threads_mode = "FIXED"; szene.render.threads = 1
        teile.bild(f"{a.ziel}/{wort}.png", az, el, 14, 512)
        Image.open(f"{a.ziel}/{wort}.png").save(f"{hier}/../../b/en-s-" + "-".join(f"{ord(c):04x}" for c in wort) + ".webp", quality=82, method=4)
        print(wort, ersetzt, flush=True)
