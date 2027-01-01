# ORÆGN door contract · `oraegn.game/0` (draft)

A door is a folder that plays on its own and can be checked before anyone plays it.

## Required
- `game.js`: rules only. No DOM, no `Date`, no `Math.random` (seeded PRNG). Exports `createGame({seed, tease})` → `{state, step(dt, input) → events[], snapshot()}` and an `autopilot(game, opts)` for tests and films.
- `index.html`: render and input. Loads `paegr.js`, `game.js`, optional `voices.js`, and `/passport.js`.
- `tests/test.js`: node, no deps. Prints `N pasan · M fallan`, exits non-zero on failure. Must include a replay test against `tests/golden.json` and at least one `--tease=` switch that breaks a rule on purpose.
- Authority: any step that changes what the player owns (land, moor, pit) needs **v| held 1.2 s** and emits a PÆGR æ2 receipt.
- On arrive: one æ1 receipt, then `PASSPORT.stamp(id, {result, level, receipts, head})`.

## Screen and controls (gaemr/0)
- Draw on a square stage (1:1). On a 9:16 phone: square on top, pager strip, two-thumb pad below; centered elsewhere.
- Input is only `{steer: −1..1, hold: bool}`. Load `/gaemr.js`; `GAEMR.pad()` for local thumbs, `GAEMR.listen()` for the æ TV chassis.

## Optional
- Adaptive rule, stated in the file header and on screen: `level += (rate_last10 − 0.80) × 0.25`, clamp 0.5–2.0.
- `voices.js` (0.2.0, `configure({written, persona})`): the model talks, the rules decide. Always a written fallback.

## `game.json`
```json
{ "format": "oraegn.game/0", "id": "izabal", "version": "0.1.0", "license": "MIT",
  "entry": { "rules": "game.js", "render": "index.html" },
  "adaptive": { "target": 0.8, "gain": 0.25, "window": 10, "min": 0.5, "max": 2 },
  "voices": { "model": "Qwen3-0.6B-q4f16_1-MLC", "embedded": false, "fallback": "written" },
  "tests": ["node tests/test.js"],
  "files": { "game.js": "<sha256>", "index.html": "<sha256>" } }
```
Models: embed when small (proposed cap ~25 MB), otherwise reference by SHA-256 and source. Record the same hash either way.

## Packaging (next)
A `.game` file = a zip of the folder with `game.json` at its root, like `.epub`. It may carry a `.æ` (authority, receipts) and a `.llm` (model or agent bundle, llm/1).
