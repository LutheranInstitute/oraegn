#!/usr/bin/env python3
"""GÆMR fichas · æ://gaemr/<door>: one page per game, same bones as æ://motion_pictures film pages.
Built from each door's game.json (sha-256 of every file) + the words below. Output: out/<door>/ficha/index.html,
out/<door>/ficha/poster.png, out/gaemr/index.html (the games sala), out/gaemr/ficha.css.
MIT © 2027 Yæl Méndez · L:// Instituto Luterano Latinoamericano · #opensourceware"""
import json, hashlib, os, html, subprocess, datetime
from PIL import Image, ImageDraw, ImageFont, ImageFilter

REPO = "/workspace/work/oraegn-repo"; OUT = "/workspace/work/gaemr/ficha/out"; HERE = os.path.dirname(os.path.abspath(__file__))
SRC = "https://github.com/LutheranInstitute/oraegn/tree/main/"
E = html.escape
TODAY = "2027-01-01"

COMMON_A11Y = [
    "Pantalla 1:1. En un teléfono 9:16: el juego arriba, el 📟 pager en medio y el pad de dos pulgares abajo (diestro, zurdo o ambi).",
    "Dirección con el pulgar izquierdo o 🛞 inclinando el teléfono; v| con el pulgar derecho; teclado ◀ ▶ y espacio.",
    "🎓 Guía la primera vez (o con ?guia=1): Asimov vuela primero y nunca firma; wætz te da los pasos.",
    "Español e inglés (?lang=en). Respeta «reducir movimiento» del teléfono.",
]
PILOTS_RULE = "Ninguno de los dos decide: el modelo habla, las reglas deciden. Solo tu v| firma."

DOORS = {
 "zacapa": {"emoji": "🛸", "name": "ZACAPA", "motif": "saucer", "seconds": "≈ 2–3 min",
   "lede": "Un platillo de clase vuela de Atitlán a Zacapa, de la paz al Edén, aterrizando en pueblos para enseñar. Esquiva tormentas, junta sol, y aterriza solo si mantienes v|.",
   "route": "Atitlán → Sololá → Tecpán → Chimaltenango → Antigua → Ciudad de Guatemala → Sanarate → El Rancho → Zacapa",
   "rules": ["Aterrizar en un pueblo es una firma: encima de la clase, el platillo frena y tú mantienes <b>v| 1.6 s</b> → recibo æ2.",
             "Tormentas restan 22% de energía; el sol suma 12%. La energía nunca pasa de 0–100%.",
             "Mismo seed + mismas entradas = mismo final (tests/golden.json). Pueblos reales; distancias de arte, no de mapa."],
   "pilots": ["<b>wætz</b> (tu gemela) te explica cada pueblo y escribe lo que dicen los alumnos, con modelo local opcional (Qwen3-0.6B en WebLLM) o texto escrito.",
              "<b>Asimov</b> (el agente) vuela la demo de la guía con el piloto automático probado."],
   "data": ["Nueve lugares reales de Guatemala; frases en español e inglés escritas por nosotros.", "Voces opcionales en el teléfono (WebLLM, sin nube); si no cargan en 9 s, texto escrito."]},
 "raece": {"emoji": "🏎️", "name": "RÆCE", "motif": "car", "seconds": "≈ 2 min",
   "lede": "La Carretera 83 de noche, de Laredo a Boca Chica. Rebasa con limpieza y entra a boxes en tres pueblos; el camino se adapta a ti con una regla que puedes leer.",
   "route": "Laredo → Zapata → Roma → Rio Grande City → McAllen → Donna → Harlingen → Brownsville → Boca Chica",
   "rules": ["Regla adaptativa a la vista: <b>nivel += (tasa limpia de los últimos 10 − 0.80) × 0.25</b>, entre 0.5 y 2.0. Inspirada en la práctica adaptativa de Michael Merzenich; esta versión es nuestra y abierta.",
             "Boxes en Zapata, Rio Grande City y Donna: frena en la zona y mantén <b>v| 1.2 s</b> → recibo æ2.",
             "Tres carriles; cada auto que cruzas cuenta como limpio o choque."],
   "pilots": ["<b>wætz</b> te canta los pueblos y los boxes en el pager.", "<b>Asimov</b> maneja la demo de la guía y nunca firma un box."],
   "data": ["Pueblos reales del Valle del Río Grande, Texas; distancias de arte.", "Música: RÆCE · Carretera 83, tema original en código (stems calma, tensa, boxes)."]},
 "izabal": {"emoji": "🚤", "name": "IZABAL", "motif": "boat", "seconds": "≈ 2–3 min",
   "lede": "Una lancha de El Estor por el Lago de Izabal, pasando el Castillo de San Felipe, bajando el Río Dulce y El Golfete hasta Livingston en el Caribe. Cuida a los manatíes.",
   "route": "El Estor → Castillo de San Felipe → Río Dulce → El Golfete → Livingston",
   "rules": ["Misma regla adaptativa abierta: <b>nivel += (tasa limpia − 0.80) × 0.25</b>, 0.5–2.0. El nivel sube viento, corriente, troncos y cayucos.",
             "Cuidado: en la zona de manatíes de El Golfete, ir a más de <b>40%</b> de velocidad cuenta como falta. v| te frena.",
             "Atracar en un muelle: despacio, a la orilla derecha, <b>v| 1.2 s</b> → recibo æ2."],
   "pilots": ["<b>wætz</b> y la gente de cada muelle hablan con modelo local opcional (Qwen3-0.6B) o texto escrito.", "<b>Asimov</b> pilotea la demo de la guía."],
   "data": ["Lugares reales (el Castillo es de 1652; Biotopo Chocón Machacas); distancias de arte, no de carta náutica."]},
 "motagua": {"emoji": "⏳", "name": "MOTAGUA", "motif": "hourglass", "seconds": "≈ 3 min",
   "lede": "El platillo de Zacapa es una máquina del tiempo sobre la falla del Motagua: haz jade hace 95 millones de años y vuela al Pleistoceno de Estanzuela, con braille en órbita.",
   "route": "Sierra de las Minas → vetas de jade I–III → salto en el tiempo → Estanzuela → Museo (hoy)",
   "rules": ["Cuatro coordenadas <b>x·y·z·æ</b>: æ son años antes de hoy (era 1 −98 → −92 millones; era 2 −30,000 → −12,000; museo æ 0).",
             "Jade o aterrizaje: despacio, encima, <b>v| 1.2 s</b> → recibo æ2. Regla adaptativa abierta 0.80 × 0.25.",
             "Cuidado: cerca de perezosos gigantes, mastodontes y gliptodontes, más de <b>40%</b> de velocidad es falta.",
             "Los dinosaurios y los perezosos nunca se vieron: ~95 millones de años de distancia."],
   "pilots": ["<b>wætz</b> cuenta la ciencia de cada era.", "<b>Asimov</b> escribe en braille los bytes de cada palabra (æscii capa 1) y vuela la demo."],
   "data": ["Edades de jadeitita al norte de la falla ~98–80 Ma; fauna del Pleistoceno tardío de Estanzuela. No hay fósiles de dinosaurio reportados en Guatemala: se muestran «de la era». Fuentes en el README."]},
 "kit": {"emoji": "🧩", "name": "MI PUEBLO", "motif": "saucer", "seconds": "≈ 30 s",
   "lede": "El kit de ORÆGN: un vuelo corto sobre la cabecera de Zacapa en 3D desde satélite (≈ 9 m por píxel, calles de OpenStreetMap), con cuatro lugares reales que firmas con v|. Está hecho para que lo cambies: tu pueblo, tus lugares, tus reglas.",
   "route": "La sede → Parque Central → Río Punila → Escuela La Majada",
   "rules": ["Cambia un solo bloque de <b>game.js</b> («CAMBIA AQUÍ»): el pueblo y sus paradas con su latitud y longitud reales (cuidado: true para ir despacio).",
             "Visita: entra al anillo, frena y mantén <b>v| 1.2 s</b> → recibo æ2. Pasar sin firmar la pierde.",
             "Cuidado: cerca de una parada con cuidado, más de <b>40%</b> de velocidad es falta. Regla adaptativa abierta 0.80 × 0.25.",
             "<b>🌎 Genera tu pueblo</b> en el teléfono: escribe tu pueblo y bajan satélite, relieve, calles y lugares reales como paradas. Zacapa es el orægn.", "Hornea tu pueblo: <b>python3 tools/hornear.py LATITUD LONGITUD 0.02 --osm</b> (Sentinel-2 + Copernicus DEM + calles de OpenStreetMap, sin cuenta)."],
   "pilots": ["<b>wætz</b> te da los pasos y te avisa en cada parada.", "<b>Asimov</b> vuela la demo de la guía con el piloto de pruebas; su demo nunca cuenta como récord.", "<b>👻 Fantasma</b>: tu mejor vuelo, guardado solo en tu teléfono, vuela contigo. Solo se dibuja."],
   "data": ["Cabecera de Zacapa: Sentinel-2 L2A 2026-11-29 (nubes 2.24%), Copernicus DEM GLO-30 y 911 calles de OpenStreetMap (© colaboradores de OpenStreetMap, ODbL). Lugares: OpenStreetMap; la sede, el pin de Apple Maps que compartió Yæl.", "Contains modified Copernicus Sentinel data 2026 · Copernicus DEM GLO-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA."]},
 "duo": {"emoji": "🛸🛸", "name": "DÚO", "motif": "duo", "seconds": "≈ 90 s",
   "lede": "Dos platillos unidos por .llm cruzan Guatemala de Antigua al Caribe. wætz te enseña inglés y computación; Asimov habla braille, los bytes que escriben los agentes. En vista satélite, los valles reales se levantan en 3D.",
   "route": "Antigua Guatemala → Lago de Atitlán → Zacapa → Quiriguá → Livingston",
   "rules": ["Una palabra de computación en español; dos puertas en inglés (la correcta y una parecida). Entra, frena y mantén <b>v| 1.2 s</b> → recibo æ2.",
             "La puerta equivocada es error: la lista de palabras decide, nunca el agente.",
             "Enlace .llm: fuera de las puertas, no te alejes más de 900 unidades de Asimov.",
             "Regla adaptativa abierta: <b>nivel += (tasa de los últimos 10 − 0.80) × 0.25</b>, 0.5–2.0; sube la velocidad y acorta la puerta."],
   "pilots": ["<b>wætz</b> pilotea tu platillo: inglés y computación.", "<b>Asimov</b> pilotea el del agente y habla braille de agentes: cada byte b es la celda U+2800 + b."],
   "data": ["Sentinel-2 L2A color verdadero (pasos de oct.–dic. 2026, nubes 0.28–5.43%) y relieve Copernicus DEM GLO-30, horneados por lugar.",
            "Contains modified Copernicus Sentinel data 2026 · Copernicus DEM GLO-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA.",
            "Música y efectos escritos en código (juice.js): bucle Bm–D–A–F♯m, pasos +3 −5 −3 +5 = 0."]},
}

def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
def tests(d):
    try: r = subprocess.run(["node", f"{d}/tests/test.js"], cwd=REPO, capture_output=True, text=True, timeout=120).stdout
    except Exception: return None, "", ""
    line = [l for l in r.splitlines() if "pasan" in l]; pro = [l for l in r.splitlines() if l.startswith("Probado")]; nop = [l for l in r.splitlines() if l.startswith("No probado")]
    return (line[-1].strip() if line else None), (pro[0].split(":", 1)[1].strip() if pro else ""), (nop[0].split(":", 1)[1].strip() if nop else "")

GOLD, CREAM, INK, CYAN, ORANGE = (232, 181, 58), (242, 232, 207), (14, 14, 12), (0, 243, 255), (255, 122, 26)
def font(n, s):
    for f in [f"/usr/share/fonts/truetype/dejavu/{n}.ttf"]:
        if os.path.exists(f): return ImageFont.truetype(f, s)
    return ImageFont.load_default()

def poster(d, info, out):
    S = 1080; im = Image.new("RGB", (S, S), INK)
    if d == "duo" and os.path.exists(f"{HERE}/duo-src.png"):
        bg = Image.open(f"{HERE}/duo-src.png").convert("RGB").resize((S, S)); im = Image.blend(Image.new("RGB", (S, S), INK), bg, 0.8)
    g = ImageDraw.Draw(im); W = 5
    g.rectangle([36, 36, S - 36, S - 36], outline=GOLD, width=3)
    cx, cy = S // 2, 430; m = info["motif"]
    def saucer(x, y, k, col):
        g.ellipse([x - 150 * k, y - 40 * k, x + 150 * k, y + 40 * k], outline=col, width=W); g.arc([x - 70 * k, y - 100 * k, x + 70 * k, y + 20 * k], 180, 360, fill=col, width=W)
        for i in (-1, 0, 1): g.ellipse([x + i * 75 * k - 11 * k, y + 8 * k, x + i * 75 * k + 11 * k, y + 30 * k], fill=col)
    if m == "saucer": saucer(cx, cy, 1.3, GOLD); g.line([cx - 60, cy + 70, cx - 120, cy + 230], fill=CYAN, width=3); g.line([cx + 60, cy + 70, cx + 120, cy + 230], fill=CYAN, width=3)
    elif m == "duo": saucer(cx - 160, cy + 60, 0.95, GOLD); saucer(cx + 190, cy - 70, 0.75, CYAN); g.line([cx - 60, cy, cx + 90, cy - 80], fill=GOLD, width=3)
    elif m == "car":
        for x in (cx - 260, cx + 260): g.line([x, cy + 260, cx + (x - cx) * 0.15, cy - 160], fill=GOLD, width=4)
        g.rounded_rectangle([cx - 150, cy + 40, cx + 150, cy + 150], 30, outline=CREAM, width=W); g.ellipse([cx - 130, cy + 120, cx - 60, cy + 190], outline=GOLD, width=W); g.ellipse([cx + 60, cy + 120, cx + 130, cy + 190], outline=GOLD, width=W)
    elif m == "boat":
        g.polygon([(cx - 200, cy + 40), (cx + 220, cy + 40), (cx + 150, cy + 130), (cx - 170, cy + 130)], outline=GOLD, width=W); g.line([cx - 40, cy + 40, cx - 40, cy - 120], fill=CREAM, width=W)
        for k in range(3): g.arc([cx - 380 + k * 250, cy + 170, cx - 130 + k * 250, cy + 260], 200, 340, fill=CYAN, width=3)
    elif m == "hourglass":
        g.polygon([(cx - 130, cy - 200), (cx + 130, cy - 200), (cx, cy), (cx + 130, cy + 200), (cx - 130, cy + 200), (cx, cy)], outline=GOLD, width=W)
        g.polygon([(cx - 60, cy + 160), (cx + 60, cy + 160), (cx, cy + 60)], fill=(47, 209, 138))
    g.text((cx, 770), info["name"], fill=CREAM, font=font("DejaVuSerif-Bold", 120), anchor="mm")
    g.text((cx, 860), "æ://gaemr/" + d, fill=GOLD, font=font("DejaVuSansMono", 38), anchor="mm")
    rt = info["route"]; rt = rt if len(rt) < 60 else rt.split(" → ")[0] + " → … → " + rt.split(" → ")[-1]
    g.text((cx, 930), rt, fill=CREAM, font=font("DejaVuSansMono", 26), anchor="mm")
    g.text((cx, 1000), "ORÆGN · #opensourceware", fill=GOLD, font=font("DejaVuSansMono", 24), anchor="mm")
    im.save(out, optimize=True)

CSS = """:root{--ink:#0E0E0C;--cream:#F2E8CF;--gold:#E8B53A;--cyan:#00f3ff;--orange:#FF7A1A}
*{box-sizing:border-box}html,body{margin:0;background:var(--ink);color:var(--cream);font:17px/1.55 "Libre Caslon Text","EB Garamond",Georgia,serif}
a{color:var(--gold)}main{max-width:720px;margin:0 auto;padding:18px 20px 60px}
.top{display:flex;align-items:center;gap:12px;padding:12px 20px;border-bottom:1px solid #E8B53A55;font:13px ui-monospace,Menlo,monospace}
.mark{display:flex;align-items:center;gap:4px;text-decoration:none;color:var(--cream)}.sq{width:10px;height:10px;display:inline-block}.y{background:#E8B53A}.b{background:#3a7bd5}.g{background:#2fd18a}
.addr{opacity:.75;flex:1}.mono,.kick,.small code{font-family:ui-monospace,Menlo,monospace}.kick{color:var(--gold);font-size:14px;margin:18px 0 4px}
h1{font-weight:600;font-size:clamp(38px,10vw,64px);margin:0 0 8px;letter-spacing:.02em}h2{font-weight:600;color:var(--gold);font-size:22px;margin:34px 0 8px;border-top:1px solid #E8B53A44;padding-top:18px}
.lede{font-size:18px;opacity:.95}.small{font-size:14px;opacity:.8}.back{font:13px ui-monospace,Menlo,monospace;margin:6px 0}
.screen{position:relative;margin:18px 0 10px;border:1px solid #E8B53A88;aspect-ratio:1/1;overflow:hidden;background:#000}.screen img{width:100%;height:100%;display:block;object-fit:cover}
.acts{display:flex;flex-wrap:wrap;gap:10px;margin:12px 0}.btn{display:inline-block;padding:12px 26px;border-radius:40px;font:600 17px Georgia,serif;text-decoration:none;border:1.5px solid var(--gold);color:var(--gold)}
.btn.play{background:var(--gold);color:var(--ink)}.btn.clone{background:var(--orange);border-color:var(--orange);color:var(--ink)}
ul{padding-left:20px}li{margin:6px 0}.rec{font:12px/1.7 ui-monospace,Menlo,monospace;overflow-wrap:anywhere;background:#ffffff08;border:1px solid #E8B53A44;padding:12px 14px}
.rec b{color:var(--gold);font-weight:600}.files{font:13px ui-monospace,Menlo,monospace}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:16px;margin-top:18px}.card{border:1px solid #E8B53A66;text-decoration:none;color:var(--cream)}
.card img{width:100%;aspect-ratio:1/1;display:block}.card div{padding:10px 12px;font-size:15px}.card b{color:var(--gold)}
footer{margin-top:40px;font:12px ui-monospace,Menlo,monospace;opacity:.6}"""

def head(title, desc, canon, css):
    return f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; img-src 'self'; style-src 'self'; script-src 'none'; object-src 'none'; base-uri 'none'; form-action 'none'">
<meta name="referrer" content="no-referrer"><meta name="description" content="{E(desc)}"><meta name="theme-color" content="#0E0E0C">
<link rel="canonical" href="{canon}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<title>{E(title)}</title><link rel="stylesheet" href="{css}"></head><body>
<header class="top"><a class="mark" href="https://xn--l-3fa.net/" aria-label="ORÆGN"><span class="sq y"></span><span class="sq b"></span><span class="sq g"></span><b>æ</b></a><div class="addr">æ://gaemr · æl.net</div><div>&gt;_ jugar</div></header>
<main>"""

def ficha(d, info):
    gj = json.load(open(f"{REPO}/{d}/game.json")) if os.path.exists(f"{REPO}/{d}/game.json") else None
    files = list(gj["files"].keys()) if gj else [f for f in ["game.js", "index.html", "paegr.js", "voices.js", "tests/test.js", "tests/golden.json"] if os.path.exists(f"{REPO}/{d}/{f}")]
    hashes = {f: sha(f"{REPO}/{d}/{f}") for f in files if os.path.exists(f"{REPO}/{d}/{f}")}
    line, pro, nop = tests(d); ver = gj["version"] if gj else "0.1.0"
    title = f"{info['name']}{info['emoji']} · æ://gaemr"; canon = f"https://xn--l-3fa.net/{d}/ficha/"
    o = os.path.join(OUT, d, "ficha"); os.makedirs(o, exist_ok=True); poster(d, info, f"{o}/poster.png")
    li = lambda xs: "<ul>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"
    rec = "".join(f"<br><b>sha-256 · {E(f)}</b> {h}" for f, h in hashes.items())
    h = head(title, info["lede"], canon, "../../gaemr/ficha.css") + f"""
<p class="back"><a href="../../gaemr/">← sala de juegos</a></p>
<p class="kick">&gt;_ æ://gaemr/{d}</p>
<h1>{E(info['name'])}{info['emoji']}</h1>
<p class="lede">{E(info['lede'])} <span class="mono">· {E(info['seconds'])} · v{E(ver)}</span></p>
<p class="small mono">{E(info['route'])}</p>
<div class="screen"><img src="poster.png" width="1080" height="1080" alt="{E(info['name'])}: cartel del juego"></div>
<div class="acts"><a class="btn play" href="../">▶ Jugar</a><a class="btn clone" href="../?clonar=1">⑂ Clonar</a><a class="btn" href="{SRC}{d}">código</a></div>
<p class="small">¿No te gusta? Clónalo y mejóralo: <span class="mono">{d}.zacapa.zip</span> sin cuenta, fork en GitHub o copia en Hugging Face.</p>
<h2>Accesibilidad</h2>{li([E(x) for x in COMMON_A11Y])}
<h2>Las reglas</h2>{li(info['rules'])}
<p class="small">Las reglas viven en <span class="mono">{d}/game.js</span>, sin reloj ni dibujo: el mismo archivo corre en el navegador y en las pruebas.</p>
<h2>Pilotos · robótica</h2>{li(info['pilots'] + [E(PILOTS_RULE)])}
<h2>Datos y fuentes</h2>{li([E(x) for x in info['data']])}
<h2>Pruebas</h2><ul><li class="mono">node {d}/tests/test.js · {E(line or 'sin correr')}</li>{f'<li>Probado: {E(pro)}</li>' if pro else ''}<li>No probado: {E(nop or 'el dibujo, el sonido, la sensación en un teléfono real; los recibos son integridad SHA-256, no firma.')}</li></ul>
<h2>📟 Recibo</h2>
<div class="rec"><b>approved_by_principal</b> false · Evidence ≠ Authority: Yæl aprobó publicar, no el corte final.<br><b>formato</b> oraegn.game/0 · <b>licencia código</b> MIT © 2027 Yæl Méndez · L:// Instituto Luterano Latinoamericano<br><b>chasis</b> gaemr.js · paegr.js 0.3.0 · passport.js · guia.js · juice.js · clone.js<br><b>tipografías</b> del sistema (Georgia, ui-monospace) · <b>rastreo</b> ninguno · <b>envío</b> nada sale de tu teléfono salvo lo que tú clones{rec}</div>
<p class="files">{'<a href="../game.json">game.json</a> · ' if gj else ''}<a href="../game.js">game.js</a> · <a href="../index.html">index.html</a> · <a href="poster.png">poster.png</a> · <a href="{SRC}{d}/tests">tests</a></p>
<footer>ORÆGN · æ://gaemr/{d} · ficha generada de game.json el {TODAY} · #opensourceware</footer>
</main></body></html>
"""
    open(f"{o}/index.html", "w").write(h); return {"d": d, "hashes": len(hashes), "tests": line}

def sala(res):
    o = os.path.join(OUT, "gaemr"); os.makedirs(o, exist_ok=True); open(f"{o}/ficha.css", "w").write(CSS)
    cards = "".join(f'<a class="card" href="../{d}/ficha/"><img src="../{d}/ficha/poster.png" width="1080" height="1080" alt="{E(i["name"])}"><div><b>{E(i["name"])}{i["emoji"]}</b><br>{E(i["route"].split(" → ")[0])} → {E(i["route"].split(" → ")[-1])}</div></a>' for d, i in DOORS.items())
    h = head("Sala de juegos · æ://gaemr", "Los juegos de ORÆGN: código abierto, reglas a la vista, cada uno con su ficha y su recibo. ¿No te gusta? Clónalo y mejóralo.", "https://xn--l-3fa.net/gaemr/", "ficha.css") + f"""
<p class="kick">&gt;_ æ://gaemr</p><h1>Sala de juegos</h1>
<p class="lede">Cada juego es código: reglas a la vista, pruebas que fallan si alguien rompe una regla, y un recibo con el sha-256 de cada archivo. wætz y Asimov vuelan en todos; ninguno decide. ¿No te gusta? Clónalo y mejóralo.</p>
<div class="grid">{cards}</div>
<p class="small">También: <a href="https://xn--l-3fa.net/">🛩️ el vuelo de ORÆGN</a> · <a href="https://xn--l-3fa.net/passport/">📟 pasaporte</a> · <a href="https://github.com/LutheranInstitute/oraegn">código</a></p>
<footer>ORÆGN · æ://gaemr · {TODAY} · #opensourceware</footer></main></body></html>
"""
    open(f"{o}/index.html", "w").write(h)

def from_registry():
    """/juegos.json decides which games get a ficha and in what order; a door without words above gets them from juegos.json + game.json"""
    reg = os.path.join(REPO, "juegos.json")
    if not os.path.exists(reg): return
    for g in json.load(open(reg))["juegos"]:
        if not g.get("ficha") or g["id"] in DOORS: continue
        gj = json.load(open(f"{REPO}/{g['id']}/game.json")) if os.path.exists(f"{REPO}/{g['id']}/game.json") else {}
        DOORS[g["id"]] = {"emoji": g.get("emoji", "🎮"), "name": g.get("name", g["id"]).upper(), "motif": "saucer", "seconds": "",
            "lede": g.get("es", ""), "route": " → ".join(gj.get("route", [])) or g.get("es", ""),
            "rules": [E(gj.get("adaptive", {}).get("rule", "Reglas en game.js."))], "pilots": ["<b>wætz</b> te guía.", "<b>Asimov</b> vuela la demo de la guía."], "data": ["Ver README."]}
    order = [g["id"] for g in json.load(open(reg))["juegos"]]
    for k in sorted(DOORS, key=lambda k: order.index(k) if k in order else 99): DOORS[k] = DOORS.pop(k)

if __name__ == "__main__":
    from_registry(); res = [ficha(d, i) for d, i in DOORS.items()]; sala(res); print(json.dumps(res, ensure_ascii=False))
