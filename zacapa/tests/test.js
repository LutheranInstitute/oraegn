// ZACAPA🛸 rule tests · node tests/test.js [--tease] [--write-golden]
// Patterns: oracle/golden replay (7), tease switch (10), say what is proven (9).
const fs = require("fs"), path = require("path"), crypto = require("crypto");
const Z = require("../game.js");
const TEASE = process.argv.includes("--tease");
const DT = 1 / 60;
let pass = 0, fail = 0;
const ok = (name, cond, info = "") => { if (cond) { pass++; console.log("  PASA ", name); } else { fail++; console.log("  FALLA", name, info); } };

function fly(opts, pilot) {
  const g = Z.createGame(Object.assign({ seed: 2027 }, opts, TEASE ? { tease: "nohold" } : {}));
  const events = [];
  for (let i = 0; i < 60 * 120 && !g.state.done; i++) events.push(...g.step(DT, pilot(g)));
  return { g, events };
}

console.log("ZACAPA🛸 tests" + (TEASE ? " · TEASE nohold (these SHOULD fail)" : ""));

// 1. the route is A–Z and closes
const a = fly({}, (g) => Z.autopilot(g));
ok("route Atitlán → Zacapa", Z.ROUTE[0].id === "atitlan" && Z.ROUTE.at(-1).id === "zacapa");
ok("flight arrives", a.g.state.done && a.events.some((e) => e.type === "arrive"));

// 2. a pilot who holds v| teaches every class
ok("holding teaches all 8 classes", a.g.state.taught === 8, "taught=" + a.g.state.taught);

// 3. THE rule: no hold, no landing (Authority is the human's hold)
const b = fly({}, (g) => Object.assign(Z.autopilot(g), { hold: false }));
ok("no hold → no landing", b.g.state.taught === 0, "taught=" + b.g.state.taught);

// 4. a short tap is not a signature
const c = fly({}, (g) => { const p = Z.autopilot(g); p.hold = p.hold && g.state.hold < Z.HOLD * 0.5; return p; });
ok("half hold → no landing", c.g.state.taught === 0, "taught=" + c.g.state.taught);

// 5. every landing is æ2 and preceded by sign events reaching 1
const landed = a.events.filter((e) => e.type === "landed");
ok("every landing is æ2", landed.length > 0 && landed.every((e) => e.tier === "æ2"));
ok("sign reaches 100% before each landing", landed.every((L) => {
  const i = a.events.indexOf(L); const s = a.events.slice(0, i).reverse().find((e) => e.type === "sign" && e.id === L.id);
  return s && s.p >= 0.999; }));

// 6. deterministic replay: same seed + same pilot = same world (golden)
const snap = JSON.stringify(a.g.snapshot());
const again = JSON.stringify(fly({}, (g) => Z.autopilot(g)).g.snapshot());
ok("replay is identical", snap === again);
const gfile = path.join(__dirname, "golden.json");
const hash = crypto.createHash("sha256").update(snap).digest("hex");
if (process.argv.includes("--write-golden")) fs.writeFileSync(gfile, JSON.stringify({ seed: 2027, hash, snap: JSON.parse(snap) }, null, 2) + "\n");
const golden = fs.existsSync(gfile) ? JSON.parse(fs.readFileSync(gfile)) : null;
ok("matches golden.json", golden && golden.hash === hash, golden ? "" : "(no golden yet)");

// 7. a different seed is a different valley
const d = fly({ seed: 7 }, (g) => Z.autopilot(g));
ok("seed changes the world", JSON.stringify(d.g.snapshot()) !== snap);

console.log(`\n${pass} pasan · ${fail} fallan`);
console.log("Probado: las reglas (aterrizar exige mantener v|, la ruta cierra, la repetición es idéntica).");
console.log("No probado: el dibujo, el sonido, ni que el recibo sea una firma (es integridad SHA-256).");
process.exit(fail ? 1 : 0);
