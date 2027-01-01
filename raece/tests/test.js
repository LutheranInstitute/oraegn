// RÆCE🏎️ rule tests · node tests/test.js [--tease=nohold|noadapt] [--write-golden]
const fs=require("fs"),path=require("path"),crypto=require("crypto"),R=require("../game.js");
const tz=(process.argv.find(a=>a.startsWith("--tease="))||"").split("=")[1]||null;
let pass=0,fail=0;const ok=(n,c,i="")=>{c?(pass++,console.log("  PASA ",n)):(fail++,console.log("  FALLA",n,i))};
function drive(o,p){const g=R.createGame(Object.assign({seed:83},o,tz?{tease:tz}:{}));const ev=[];for(let i=0;i<60*300&&!g.state.done;i++)ev.push(...g.step(1/60,p(g)));return {g,ev};}
console.log("RÆCE🏎️ tests"+(tz?` · TEASE ${tz} (some SHOULD fail)`:""));
const A=drive({},g=>R.autopilot(g));
ok("Laredo → Boca Chica, and it arrives",R.TOWNS[0].id==="laredo"&&R.TOWNS.at(-1).id==="bocachica"&&A.g.state.done);
ok("3 pit stops signed with v|",A.g.state.pits===3,"pits="+A.g.state.pits);
const B=drive({},g=>R.autopilot(g,{holds:false}));
ok("no hold → no pit stop",B.g.state.pits===0,"pits="+B.g.state.pits);
const C=drive({},g=>{const p=R.autopilot(g);if(p.hold&&g.state.hold>R.HOLD*0.5)p.hold=false;return p;});
ok("half hold → no pit stop",C.g.state.pits===0,"pits="+C.g.state.pits);
ok("every pit is æ2 after sign reaches 100%",A.ev.filter(e=>e.type==="pit").every(P=>{const i=A.ev.indexOf(P);const s=A.ev.slice(0,i).reverse().find(e=>e.type==="sign"&&e.id===P.id);return P.tier==="æ2"&&s&&s.p>=0.999}));
// the adaptive rule
const W=drive({},g=>R.autopilot(g,{skill:0}));
ok("skilled driver → road gets harder (level > 1.3)",A.g.state.level>1.3,"level="+A.g.state.level.toFixed(2));
ok("struggling driver → road gets easier (level < 0.8)",W.g.state.level<0.8,"level="+W.g.state.level.toFixed(2));
ok("skilled driver settles near 80% clean (0.65–0.95)",A.g.rate()>=0.65&&A.g.rate()<=0.95,"rate="+A.g.rate().toFixed(2));
ok("level always within 0.5–2.0",[A,W].every(x=>x.ev.filter(e=>e.level!=null).every(e=>e.level>=0.5&&e.level<=2)));
// replay
const snap=JSON.stringify(A.g.snapshot());ok("replay is identical",snap===JSON.stringify(drive({},g=>R.autopilot(g)).g.snapshot()));
const gf=path.join(__dirname,"golden.json"),h=crypto.createHash("sha256").update(snap).digest("hex");
if(process.argv.includes("--write-golden"))fs.writeFileSync(gf,JSON.stringify({seed:83,hash:h,snap:JSON.parse(snap)},null,2)+"\n");
const G=fs.existsSync(gf)?JSON.parse(fs.readFileSync(gf)):null;ok("matches golden.json",G&&G.hash===h);
console.log(`\n${pass} pasan · ${fail} fallan`);
console.log("Probado: boxes exige mantener v|; la regla adaptativa sube y baja hacia 80%; la repetición es idéntica.");
console.log("No probado: el dibujo, el sonido, que 80% sea óptimo para aprender, ni que el recibo sea firma (es integridad SHA-256).");
process.exit(fail?1:0);
