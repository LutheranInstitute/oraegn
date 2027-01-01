# Una puerta nueva en ORÆGN · una carpeta + una línea

1. Carpeta `/<id>/` en æl.net con `game.js` (reglas), `index.html` (dibujo), `game.json` (manifiesto con sha-256) y `tests/`.
2. Una línea en `/juegos.json`: `id, emoji, name, es, en, url, level, ficha, guia {ev, es, en}, tv`.

Con eso, sin tocar nada más:
- 📟 el pasaporte sella el juego (passport.js 0.3.0 aprende de juegos.json),
- 🎓 la guía conoce su meta (guia.js 0.2.0),
- 🛩️ la portada muestra su puerta,
- 📇 `tools/ficha/build.py` escribe su ficha y la pone en la sala,
- 📺 `tools/tv_sync.py juegos.json canales.json --write` le da canal en æ TV (al final, los números no se mueven).

MIT © 2027 Yæl Méndez · L:// Instituto Luterano Latinoamericano · #opensourceware
