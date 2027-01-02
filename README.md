# ORÆGN · æl.net · American Engineering Language Network

**ES** · Una plataforma de juegos abiertos. Cuatro juegos, una puerta, un pasaporte. Reglas legibles, pruebas incluidas, recibos en tu teléfono. *#opensourceware · Muchos agentes. Un principal.*

**EN** · An open games platform. Four games, one door, one passport. Readable rules, tests included, receipts on your phone.

En vivo / Live: **https://æl.net** (https://xn--l-3fa.net/)

| | Juego / Game | Ruta / Route | Carpeta |
|---|---|---|---|
| 🛩️ | ORÆGN | El vuelo por la red æ · the flight through the æ network | `index.html` |
| 🛸 | Zacapa | Atitlán → Zacapa, clases bajo la ceiba | `zacapa/` |
| 🏎️ | RÆCE | Carretera 83 de noche, Laredo → Boca Chica | `raece/` |
| 🚤 | IZABAL | El Estor → Castillo de San Felipe → Río Dulce → El Golfete → Livingston | `izabal/` |
| ⏳ | MOTAGUA | Sierra de las Minas (jade, Cretácico ~95 Ma) → salto en el tiempo → Motagua → Estanzuela (Pleistoceno tardío) | `motagua/` |
| 🛸🛸 | DÚO | wætz (inglés y computación) y Asimov (braille de agentes, æscii capa 1) de Antigua a Livingston · firmas cada palabra con v| | `duo/` |
| 📏 | Medí tu máquina | Duplicá nuestro Qwen y medilo en tu mano · duplicate our Qwen and measure it in your hand | `medi/` |
| 📟 | Pasaporte | Un pager lleva todos tus juegos · one pager carries every game | `passport/`, `passport.js` |

## El contrato de la puerta · The door contract

Cada juego / Every game:

1. **Reglas sin reloj ni dibujo** (`game.js`): semilla fija, misma entrada → mismo resultado. *Rules with no clock and no drawing.*
2. **Regla adaptativa a la vista** (RÆCE, IZABAL): `nivel += (tasa_limpia_últimos_10 − 0.80) × 0.25`, entre 0.5 y 2.0. Inspirada en la investigación de Michael Merzenich sobre práctica adaptativa; es nuestra versión abierta, no el método de Scientific Learning ni de Posit Science. *Sourceware.*
3. **Autoridad humana**: mantener **v|** 1.2 s firma un recibo æ2 con [PÆGR](https://github.com/LutheranInstitute/paegr). *Evidence ≠ Authority.*
4. **Pasaporte**: al terminar, el juego sella `passport.js` (cadena SHA-256, solo en tu navegador).
5. **Voces opcionales** (Zacapa, IZABAL): un modelo pequeño corre en el navegador (WebLLM, `Qwen3-0.6B-q4f16_1-MLC`) y escribe lo que dicen los estudiantes o pasajeros. **El modelo habla, las reglas deciden.** Sin WebGPU, o si el modelo tarda o divaga, se usan líneas escritas.
6. **Pruebas con interruptores de burla** (`--tease=`): rompen una regla a propósito para demostrar que la prueba lo nota.

## 📏 Medí tu máquina · `medi/`

El estudiante corre **nuestro** modelo (`Qwen3-0.6B-q4f16_1-MLC`, pesos mlc-ai rev `8c14ce4`, base Qwen3-0.6B Apache-2.0, ~352 MB) en **su** teléfono con WebLLM 0.2.89. Instrucción fija, temperatura 0, 128 tokens, 1 calentamiento + 3 corridas, mediana. El pasaporte sella tok/s, banda, GPU y el SHA-256 de la salida. Sin WebGPU también se sella: *si un teléfono no alcanza, la prueba lo dice.* Bandas (regla de clase, no estándar): ≥15 fluida · ≥5 despacio · ≥1.5 lenta · <1.5 no alcanza.

## ⏳ MOTAGUA · ciencia y fuentes
- Jadeíta de Guatemala: cristalizó de fluidos de subducción en serpentinita a lo largo de la falla del Motagua; al norte de la falla, edades de circón ~98–80 Ma; al sur ~154–158 Ma (Flores et al. 2013, *EPSL*; Harlow et al. 2011, *Geologica Acta*).
- Estanzuela, Zacapa: la localidad de mamíferos del Pleistoceno tardío más rica de Guatemala (*Eremotherium laurillardi*, *Cuvieronius hyodon*, *Glyptotherium*, *Equus*, *Mammuthus columbi*), en el museo Roberto Woolfolk Saravia, abierto el 27 de junio de 1974 (Lucas et al. 2021, *Rev. Geol. Am. Central*; INGUAT).
- Los fósiles de vertebrados de Guatemala son casi todos mamíferos; los dinosaurios del juego son "de la época", no hallazgos locales. Dinosaurios y perezosos gigantes no se conocieron: ~95 millones de años los separan.
 · dos pulgares, pantalla 1:1 · two thumbs, 1:1 screen

Un teléfono 9:16 = pantalla **1:1** arriba + pager en la franja + **pad** abajo (`gaemr.js`).
- **Pulgar de giro**: desliza desde donde tocas, o 🛞 inclina el teléfono como un volante de F1.
- **Pulgar v|**: mantén para frenar y firmar.
- **✋** diestro · zurdo · ambi (cualquier pulgar: desliza = gira, quieto = v|). Se recuerda en tu teléfono.
- En **æ TV** (canales GÆMR) la guía se vuelve el pad y maneja el juego con `postMessage`; el juego solo escucha orígenes permitidos y suelta v| si los mensajes paran 250 ms.

## .game · `oraegn.game/0`

IZABAL es el primer juego con manifiesto: `izabal/game.json` (reglas, regla adaptativa, regla de cuidado, voces, chasis, pruebas y el SHA-256 de cada archivo). Genera con `node izabal/tools/manifest.js`. Modelos pequeños pueden ir dentro; los grandes se enlazan por hash. Ver `docs/DOOR.md`.

## Pruebas · Tests

```
node passport/test.js
node zacapa/tests/test.js && node zacapa/tests/voices.test.js
node raece/tests/test.js
node izabal/tests/test.js            # --tease=noadapt | nohold | nomanatee
node motagua/tests/test.js           # --tease=noadapt | nohold | nocare
node duo/tests/test.js               # --tease=nohold | noadapt | anyanswer | nolink
node tests/guia.test.js              # 🎓 guía: Asimov nunca firma, los pasos exigen tu mano
node medi/tests/test.js              # --tease=noband | nowarm | lie
```

**Probado**: reglas deterministas, adaptación en ambos sentidos, v| requerido, regla de manatíes, cadena del pasaporte (cambios, borrados y niveles inflados se detectan), manifiesto coincide con sus archivos.
**No probado**: el dibujo, el sonido, el modelo real en un teléfono, que 80% sea óptimo para aprender. Los recibos son integridad SHA-256, **no firmas**.

## Créditos · Credits

- El vuelo (🛩️) deriva de [LOWLIGHT](https://github.com/kevintngo/lowlight) · MIT © 2026 Kevin Ngo (aviso en `index.html`). Río: USGS NHD · relieve: AWS Terrain Tiles.
- Avión original dibujado por nosotros (no es CAD ni marca de Honda).
- Lugares reales; distancias y mapas son arte, no cartografía.

MIT © 2027 Yæl Méndez · L:// Instituto Luterano Latinoamericano · #opensourceware
Fuente 🐙📜://LutheranInstitute/oraegn · Distribución 🤗>_://CommandPrompt/oraegn


## 🎓 Guía · guia.js

La primera vez que entras a una puerta, **Asimov** juega 8 s con el piloto automático probado del juego, pero nunca firma: v| es tuyo. Luego **wætz** te pide girar, mantener v| y lograr la meta del juego. Cada paso termina solo cuando las reglas lo ven. `?guia=1` la repite; `Saltar` la cierra. No cambia ningún resultado.

## 🛰️ Satélite · DÚO

Enséñales temprano lo que aprendimos tarde. DÚO puede volar sobre fotos reales: Sentinel-2 L2A en color verdadero y relieve Copernicus DEM GLO-30, horneados por lugar con `duo/tools/sat_bake.py` (datos abiertos en AWS, sin cuenta). wætz explica en cada lugar la fecha del paso, las nubes, el píxel de 10 m y el relieve; el HUD muestra tu altura real. Las reglas no leen el satélite.

Contains modified Copernicus Sentinel data 2026 · Copernicus DEM GLO-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA.

## 🔊 juice.js · 🏔️ relieve 3D

`juice.js` (raíz, compartido): música y efectos escritos en código con Web Audio (sin muestras), capas calma/tensa que siguen el momento del juego, tono que sube mientras mantienes v|, vibración donde el teléfono la tiene, sacudida y chispas. Nunca lee ni cambia un resultado. `?mute` lo apaga.

`duo/terreno3d.js`: en la vista satélite, los valles de Guatemala se levantan en 3D desde el DEM de Copernicus con el color de Sentinel-2 (ray-cast por columnas en canvas 2D, sin WebGL). `?v3d=0` vuelve a la foto plana.

## ⑂ Clonar · .zacapa.zip

¿No te gusta? Clónalo y mejóralo. Cada puerta tiene el botón naranja ⑂ Clonar: descarga `<puerta>.zacapa.zip` sin cuenta (hecho en tu navegador con los archivos públicos de la puerta, su `game.json`, LICENSE MIT y EMPIEZA-AQUI.txt), o haz fork en GitHub, o duplica el Space de Hugging Face. Un .zacapa es un zip por dentro; la Z es la del Motagua.

## 📇 Fichas · æ://gaemr

Cada juego tiene su ficha en `<puerta>/ficha/` (mismo formato que las películas de æ://motion_pictures): cartel, ▶ Jugar, ⑂ Clonar, accesibilidad, reglas, pilotos (wætz y Asimov, ninguno decide), datos y fuentes, pruebas y 📟 recibo con el sha-256 de cada archivo. La sala está en `gaemr/`. Se generan con `tools/ficha/build.py` desde game.json.

## 📋 juegos.json · una carpeta + una línea

La lista de juegos de ORÆGN vive en `juegos.json`. La leen el pasaporte (passport.js 0.3.0), la guía (guia.js 0.2.0), la portada, la sala de fichas (`tools/ficha/build.py`) y æ TV (`tools/tv_sync.py`). Cómo sumar una puerta: `docs/PUERTA-NUEVA.md`.

## 🧩 MI PUEBLO · el kit

`kit/` es un juego corto hecho para clonarlo: vuelas Zacapa en 3D desde satélite y visitas cinco lugares con v|. Cambia el bloque «CAMBIA AQUÍ» de `kit/game.js`, hornea tu pueblo con `python3 kit/tools/hornear.py LATITUD LONGITUD` y corre `node kit/tests/test.js`. Guía: `kit/LEEME.md`.
