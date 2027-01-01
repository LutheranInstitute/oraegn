// 🎓 guia.js tests · node tests/guia.test.js · every door: Asimov demo never signs, steps need real input, goal needs the rules' event
const path=require("path"),S=path.join(__dirname,"..");
let pass=0,fail=0;const ok=(n,c,i="")=>{c?(pass++,console.log("  PASA ",n)):(fail++,console.log("  FALLA",n,i))};
global.location={search:"?guia=1"};global.navigator={language:"es"};
const GUIA=require(S+"/guia.js");
const DOORS={zacapa:"ZACAPA",raece:"RAECE",izabal:"IZABAL",motagua:"MOTAGUA",duo:"DUO"};
for(const [id] of Object.entries(DOORS)){
  const M=require(S+"/"+id+"/game.js"),g=M.createGame({});
  ok(id+": guide starts",GUIA.begin(id,false)===true);
  const dt=1/60;let demoSign=0,demoHoldIn=0,goal=false,steps=[],signed=0;
  for(let i=0;i<60*400&&!g.state.done&&GUIA._state();i++){
    const st=GUIA._state().step;
    // the human: idle during demo; then wiggles left/right, holds v| once, then plays like the autopilot
    let human={steer:0,hold:false};
    if(st===1)human={steer:(i%40<20?-1:1),hold:false};
    if(st===2)human={steer:0,hold:true};
    if(st>=3)human=M.autopilot(g);
    const inp=GUIA.input(human,()=>M.autopilot(g),dt);
    if(st===0&&inp.hold)demoHoldIn++;
    for(const e of g.step(dt,inp)){ if(st===0&&(e.type==="sign"))demoSign++; GUIA.event(e); if(e.type===GUIA.GOALS[id].ev)signed++; }
    const s2=GUIA._state();if(s2&&steps.at(-1)!==s2.step)steps.push(s2.step);
  }
  ok(id+": Asimov's demo never holds v| (0 holds, 0 signs)",demoHoldIn===0&&demoSign===0,`holds=${demoHoldIn} signs=${demoSign}`);
  ok(id+": steps go 0→1→2→3→4 in order",JSON.stringify(steps)==="[0,1,2,3,4]",JSON.stringify(steps));
  ok(id+": the goal step ended on the game's own '"+GUIA.GOALS[id].ev+"' event",signed>=1);
}
// the goal does not complete by itself
GUIA.begin("raece",false);for(let i=0;i<60*20;i++)GUIA.input({steer:i%40<20?-1:1,hold:i>60*12},null,1/60);
ok("no goal event → stuck on step 4 of 4 (index 3)",GUIA._state().step===3,"step="+GUIA._state().step);
GUIA.event({type:"crash"});ok("a different event does not count",GUIA._state().step===3);
GUIA.event({type:"pit"});ok("the rules' event completes it",GUIA._state().step===4);
ok("?auto=1 never shows the guide",(()=>{global.location={search:"?auto=1"};return GUIA.begin("duo",false)===false})());
console.log(`\n${pass} pasan · ${fail} fallan`);process.exit(fail?1:0);
