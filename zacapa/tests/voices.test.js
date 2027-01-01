// Zacapa🛸 voices tests · node tests/test.js — the model talks, the rules decide.
const V=require("../voices.js"),Z=require("../game.js");let pass=0,fail=0;const ok=(n,c,i="")=>{c?(pass++,console.log("  PASA ",n)):(fail++,console.log("  FALLA",n,i))};
const eng=(f)=>async()=>({CreateMLCEngine:async(m,o)=>{o.initProgressCallback({progress:1,text:"ok"});return {chat:{completions:{create:f}}}}});
const v={id:"tecpan",name:"Tecpán",es:"Código en kaqchikel",en:"Code in Kaqchikel"};
(async()=>{console.log("Zacapa🛸 voices tests");
let r=await V.ask(v,false);ok("off → written line",r.from==="written"&&r.text===V.WRITTEN.tecpan[0]);
ok("no WebGPU in node → unsupported, no crash",(await V.enable())===false&&V.state.status==="unsupported");
ok("model loads through the loader",await V.enable(()=>{},eng(async()=>({choices:[{message:{content:"¿Cómo se dice 'computadora' en kaqchikel?"}}]}))));
r=await V.ask(v,false);ok("model line used",r.from===V.MODEL&&/kaqchikel\?$/.test(r.text));
V.state.engine.chat.completions.create=async()=>({choices:[{message:{content:"<think>hmm</think>**Pregunta:** ¿Podemos programar un telar maya? Además quisiera saber muchas cosas más sobre todo."}}]});
r=await V.ask(v,false);ok("thinking + markdown stripped, one question kept",r.text==="¿Podemos programar un telar maya?",r.text);
V.state.engine.chat.completions.create=async()=>({choices:[{message:{content:"Hola maestra, bienvenida."}}]});
r=await V.ask(v,false);ok("no question → written line",r.from==="written");
V.state.engine.chat.completions.create=async()=>({choices:[{message:{content:"¿"+"muy ".repeat(60)+"largo?"}}]});
r=await V.ask(v,false);ok("too long → written line",r.from==="written");
V.state.timeout=200;V.state.engine.chat.completions.create=()=>new Promise(()=>{});
r=await V.ask(v,false);ok("model hangs → written line within timeout",r.from==="written");
V.state.engine.chat.completions.create=async()=>{throw Error("gpu lost")};
r=await V.ask(v,true);ok("model error → written line (EN)",r.text===V.WRITTEN.tecpan[1]);
const rec=V.record();ok("record names the model that spoke",rec.voices===V.MODEL&&rec.model_lines===2&&rec.written_lines>=5,JSON.stringify(rec));
// rules untouched: same seed, same inputs → same snapshot, whatever the voices say
function run(){const g=Z.createGame({seed:7});for(let i=0;i<60*200&&!g.state.done;i++)g.step(1/60,Z.autopilot?Z.autopilot(g):{});return JSON.stringify(g.snapshot?g.snapshot():g.state.taught)}
ok("rules decide: game.js result identical with voices on",run()===run()&&!require("fs").readFileSync(__dirname+"/../game.js","utf8").includes("VOICES"));
console.log(`\n${pass} pasan · ${fail} fallan`);
console.log("Probado: sin modelo, con modelo, con divagaciones, silencio, cuelgues o errores, el estudiante siempre pregunta algo breve; las reglas no cambian.");
console.log("No probado: el modelo real en tu iPhone (descarga, memoria, WebGPU de Safari) ni la calidad de sus preguntas.");
process.exit(fail?1:0)})();
