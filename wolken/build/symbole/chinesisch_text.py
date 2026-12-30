"""Beschriftungen der Symbole für en.html (Englisch für Chinesen): python3 chinesisch_text.py PNG-ORDNER [--nur 门票,票] [--teil I/N] [--einbauen]
Rendert jedes Symbol mit deutscher oder englischer Beschriftung noch einmal auf Chinesisch; mit --einbauen auch nach ../../b/zh-s-*.webp, englisch.py nimmt diese Fassung von selbst.
Bleiben wie sie sind: Einheiten (kg, km …), Codes (PEK, 12A, V8, CPU, SOS, www), Buchstaben als Inhalt (ABC, Aa, Spielkarten, Sehtest) und Fremdsprachen (外语, 德语)."""
import argparse, glob, importlib, os, sys
hier = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, hier)
import werkzeug
from mathutils import Matrix, Vector
SCHRIFT = os.path.join(hier, "schrift", "SourceHanSans-Auswahl.otf")

MONATE = dict(zip("Januar Februar März April Mai Juni Juli August September Oktober November Dezember".split(), "一月 二月 三月 四月 五月 六月 七月 八月 九月 十月 十一月 十二月".split()))
TEXT = {**MONATE, **dict(zip("Mo Di Mi Do Fr Sa So".split(), "一二三四五六日")), "ich": "我", "ICH": "", "KÜNDIGE": "辞职", "ATM": "取款", "ROMAN": "小说", "NEU": "注册", "NEU!": "新品!", "EXIT": "出口",
        "N": "北", "O": "东", "S": "南", "W": "西", "2. HAND": "二手车", "PASSPORT": "护照", "WC": "厕所", "RESERVED": "已预订", "POLICE": "警察", "SHOPPING": "购物中心", "RECHNUNG": "发票", "1A": "一班",
        "TICKETS": "售票处", "TICKET": "门票", "JOBS": "招聘", "FIRMA": "公司", "ERROR": "错误", "WOW!": "重磅!", "LIVE": "直播", "NEWS": "新闻", "KINO": "电影", "TITEL": "标题", "Komm": "欢迎参加", "zur Party!": "派对!",
        "NOTFALL": "急诊", "Rezept": "处方", "SOAP": "香皂", "TUNA": "金枪鱼", "CN 88": "京A88", "DIESEL": "柴油", "BUS": "公交", "VISA": "签证", "GATE 7": "登机口7", "ZOLL": "海关", "SALE": "促销", "BANK": "银行",
        "TEST": "考试", "LOTTO": "彩票", "ZIEL": "终点", "ON AIR": "直播中", "BUM": "砰!", "Oh!": "啊!", "AUTOR": "作者", "REGELN": "规则", "ANMELDUNG": "挂号", "Hilfe!": "救命!", "AUSWEIS": "身份证", "VERMISST": "寻人",
        "REISEN": "旅行社", "STOP": "停", "TAXI": "出租", "ZOO": "动物园", "JAHRE": "年", "BIO": "有机", "CHEF": "老板", "OK": "确定", "SUPERMARKT": "超市", "GUM": "口香糖", "ANGEBOT": "特价", "FITNESS": "健身",
        "LA LA LA": "啦啦啦", "Hallo!": "你好!", "STYLE": "时尚", "LOGIN": "登录", "STRAFE": "罚款", "HOTEL": "宾馆", "DUTY FREE": "免税店", "M": "地铁", "Berlin": "北京"}
WORT = {"大小": None, "扑克牌": None, "视力": None, "新闻": None, "印章": {"OK": "准"}, "电影院": {"KINO": "电影院"}, "封面": {"TITEL": "书名"}, "报纸": {"NEWS": "日报"}, "读者": {"NEWS": "日报"}, "票": {"TICKET": "车票"},
        "盐": {"S": "盐"}, "咸": {"S": "盐"}, "胡椒": {"P": "胡椒"}, "公交车站": {"BUS": "公交"}, "车费": {"BUS": "车票"}}   # Abweichung je Wort, None = nichts ändern
_text, ersetzt, jetzt = werkzeug.text, [], {}


def grenzen(o):
    p = [Vector(c) for c in o.bound_box]; return [min(q[i] for q in p) for i in (0, 1)], [max(q[i] for q in p) for i in (0, 1)]


def text(s, g, *a, **k):
    """Wie werkzeug.text, aber chinesisch: gleiche Mitte, höchstens so breit wie vorher, höchstens 1,45-mal so hoch."""
    if jetzt.get("t") is None or s not in jetzt["t"]: return _text(s, g, *a, **k)
    import bpy
    wagen = s == "POLICE" and g < .21   # Streifenwagen: weiße Schrift auf blauem Türschild, blau auf Streifen ist unlesbar
    if wagen: import teile; teile.box(-.02, -.545, .6, .78, .03, .36, "blau", .02); a = ("weiss", -.02, -.57, .58, *a[4:])
    o = _text(s, g, *a, **k); bpy.context.view_layer.update(); u, v = grenzen(o); z = jetzt["t"][s]; ersetzt.append(f"{s} → {z}")
    if not z: bpy.data.objects.remove(o); return None
    o.data.body = z; o.data.font = bpy.data.fonts.load(SCHRIFT, check_existing=True); o.data.offset = 0; bpy.context.view_layer.update(); p, q = grenzen(o)
    if s in MONATE: o.data.size = g * 1.6
    elif len(z) == 1:   # alle Einzelzeichen gleich groß, auch 一
        o.data.body = "国"; bpy.context.view_layer.update(); p, q = grenzen(o); o.data.size = g * (v[1] - u[1]) * 1.3 / (q[1] - p[1]); o.data.body = z
    else:
        breite = (v[0] - u[0]) * {1: 1.9, 2: 1.3}.get(len(s), 1.04); hoehe = (v[1] - u[1]) * (1.9 if wagen else 1.3 if len(s) < 3 else 1.45 if len(s) < 6 else 2.4 if s == "KÜNDIGE" else 1.7)
        o.data.size = g * min(breite / (q[0] - p[0]), hoehe / (q[1] - p[1]))
    bpy.context.view_layer.update(); p, q = grenzen(o)
    o.matrix_world = o.matrix_world @ Matrix.Translation(((u[0] + v[0] - p[0] - q[0]) / 2, (u[1] + v[1] - p[1] - q[1]) / 2 + ({"KÜNDIGE": .35}.get(s, 0) * (v[1] - u[1])), .05 if s == "SOAP" else 0)); return o


def hauptstadt():
    """Statt der Deutschlandkarte: Tor des Himmlischen Friedens mit Stern und 北京."""
    import teile
    from w_s1stadt import stern
    teile.WORT["天安门"][0](); stern(-.95, -.35, 2.93, .34, "rot"); o = werkzeug.text("Berlin", .62, "rot", .35, -.35, 2.9, d=.05); return o


if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("ziel"); a.add_argument("--nur"); a.add_argument("--teil", default="0/1"); a.add_argument("--einbauen", action="store_true"); a.add_argument("--px", type=int, default=512); a.add_argument("--proben", type=int, default=14); a = a.parse_args()
    werkzeug.text = text   # vor dem Laden der übrigen Module, sie holen sich text von hier
    from PIL import Image
    import teile, leute, essen, verkehr
    for f in sorted(glob.glob(hier + "/w_*.py")): importlib.import_module(os.path.basename(f)[:-3])
    os.makedirs(a.ziel, exist_ok=True); i, n = map(int, a.teil.split("/"))
    for wort in [w for w in teile.WORT if not a.nur or w in a.nur.split(",")][i::n]:
        f, az, el, _ = teile.WORT[wort]; teile.leer(); ersetzt.clear(); w = WORT.get(wort, {}); jetzt["t"] = None if w is None else {**TEXT, **w}; (hauptstadt if wort == "首都" else f)()
        if not ersetzt: continue
        szene = teile.bpy.context.scene; szene.render.threads_mode = "FIXED"; szene.render.threads = 1
        teile.bild(f"{a.ziel}/{wort}.png", az, el, a.proben, a.px)
        if a.einbauen: Image.open(f"{a.ziel}/{wort}.png").save(f"{hier}/../../b/zh-s-" + "-".join(f"{ord(c):04x}" for c in wort) + ".webp", quality=82, method=4)
        print(wort, list(dict.fromkeys(ersetzt)), flush=True)
