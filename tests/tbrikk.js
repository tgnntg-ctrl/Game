// Brikk (001, first production character) through the real engine: starter -> battle -> hop/attack/skill/ult/hit/guard/death/victory.
// Also: real auto-combat frame capture for a GIF preview, cancelled-sheet requests, roster = brikk only. Screenshots -> $OUT.
const {chromium}=require('playwright');const OUT=process.env.OUT||'/tmp';
const SEED=`(()=>{let a=7;Math.random=function(){a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}})();`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});const E=[],REQ=[],BAD=[];
 p.on('pageerror',e=>E.push(e.message));p.on('console',m=>{if(m.type()==='error')E.push(m.text())});p.on('request',r=>REQ.push(r.url()));p.on('response',r=>{if(r.status()>=400)BAD.push(r.status()+' '+r.url())});
 await p.goto('http://localhost:8765/index.html#dev');await p.waitForTimeout(2000);await p.evaluate(()=>{DEV.S.tut=1});
 const roster=await p.evaluate(()=>Object.keys(DEV.HEROES||{}));
 await p.screenshot({path:`${OUT}/brikk_starter.png`});
 await p.locator('[data-pk]').first().click();await p.click('text=เริ่มผจญภัย');await p.waitForTimeout(1500);
 await p.evaluate(SEED=>{const st=document.querySelector('#story');if(st)st.hidden=true;DEV.S.speed=0;eval(SEED);DEV.startStage(0)},SEED);
 const step=(n,inert=true)=>p.evaluate(([n,inert])=>{for(let i=0;i<n;i++){if(inert)for(const u of[...DEV.B.heroes,...DEV.B.enemies]){u.cd=99;u.s2cd=99;if(!u.keepE)u.energy=0}DEV.update(1/60,1/60)}},[n,inert]);
 const shot=async n=>{await p.waitForTimeout(50);await p.locator('canvas').first().screenshot({path:`${OUT}/brikk_${n}.png`})};
 await step(90);
 const info=await p.evaluate(()=>{const u=DEV.B.heroes.find(h=>h.id==='brikk');window.__u=u;return{have:!!u,sht:!!(u&&u.sht),vfx:u&&u.sht&&u.sht.vfx?Object.keys(u.sht.vfx):null,vm:u&&u.sht&&u.sht.vm?Object.fromEntries(Object.entries(u.sht.vm).map(([k,v])=>[k,v.blend])):null,kit:!!(u&&u.kit),style:DEV.motOf(u).st,tm:u.sht.tm}});
 // basic: hop + smash
 const tr=await p.evaluate(()=>{const B=DEV.B,u=window.__u,M=DEV.motOf(u),hp0=B.enemies.map(e=>e.hp);DEV.basic(u);return{M,hp0}});
 const trace=[];let dmgAt=null;const shots={5:'antic',13:'hop',22:'impact',27:'impact2',40:'return'};
 for(let f=1;f<=60;f++){await step(1);const s=await p.evaluate(()=>{const u=window.__u,B=DEV.B;return{dx:Math.round(u.dx||0),hz:+(u.hz||0).toFixed(1),hp:B.enemies.map(e=>Math.round(e.hp)),fx:B.fx.length}});
  trace.push([f,s.dx,s.hz,s.fx]);if(dmgAt==null&&JSON.stringify(s.hp)!==JSON.stringify(tr.hp0.map(Math.round)))dmgAt={frame:f,t:+(f/60).toFixed(3)};if(shots[f])await shot(shots[f])}
 // skill: shield + barrier + piercing shards
 const sk0=await p.evaluate(()=>{const B=DEV.B;return B.enemies.map(e=>Math.round(e.hp))});
 await p.evaluate(()=>{DEV.castSkill(window.__u,window.__u.s2,true)});let skS=null;for(let f=0;f<50;f++){await step(1);if(f===36||f===44)await shot('skill_'+f)}
 const sk=await p.evaluate(()=>{const u=window.__u;return{shield:u.shield,guard:u.mods&&u.mods.guard,temper:u.stk&&u.stk.temper,hp:DEV.B.enemies.map(e=>Math.round(e.hp))}});await step(40);await shot('barrier');
 // ult
 const ul0=await p.evaluate(()=>DEV.B.enemies.map(e=>Math.round(e.hp)));
 await p.evaluate(()=>{const u=window.__u;u.energy=100;DEV.castSkill(u)});for(let f=0;f<80;f++){await step(1);if(f===48||f===56)await shot('ult_'+f)}
 const ul=await p.evaluate(()=>({hp:DEV.B.enemies.map(e=>Math.round(e.hp)),stun:DEV.B.enemies.map(e=>+e.stun.toFixed(2)),teamShield:DEV.B.heroes.map(h=>h.shield)}));await step(60);
 // hit reaction (no hit sprite)
 const hitR=await p.evaluate(()=>{const u=window.__u,e=DEV.B.enemies.find(x=>!x.dead);u.shield=0;DEV.hit(e,u,1,{});return{kb:u.kbT,flash:u.flash}});await step(3);await shot('hit');
 const grd=await p.evaluate(()=>{const u=window.__u,e=DEV.B.enemies.find(x=>!x.dead);u.shield=99999;u.shF=0;let n=0;while(u.shield===99999&&n<20){DEV.hit(e,u,1,{});n++}return{tries:n,shF:u.shF,kbA:u.kbA,absorbed:99999-u.shield}});await step(4);await shot('guard');
 await p.evaluate(()=>{window.__u.shield=0});
 const de=await p.evaluate(()=>{const e=DEV.B.enemies.find(x=>!x.dead);window.__e=e;DEV.kill(e);return{dead:e.dead}});const deathA=[];for(let f=0;f<48;f++){await step(1);deathA.push(+(await p.evaluate(()=>window.__e.alpha)).toFixed(2));if(f===24)await shot('death')}
 // real auto combat (no inert) for GIF frames
 await p.evaluate(SEED=>{eval(SEED);DEV.startStage(0)},SEED);await step(60,false);
 const ms=[];for(let f=0;f<300;f++){const t0=Date.now();await step(1,false);ms.push(Date.now()-t0);if(f%3===0){await p.locator('canvas').first().screenshot({path:`${OUT}/gif_${String(f/3).padStart(3,'0')}.png`})}}
 let st='';for(let f=0;f<3000&&st!=='win';f++){if(f%30===0)await p.evaluate(()=>{for(const e of DEV.B.enemies)if(!e.dead&&e.enter<=0&&Math.random()<.5)DEV.kill(e)});await step(1,false);st=await p.evaluate(()=>DEV.B.state)}
 await step(40,false);await shot('victory');const vic=await p.evaluate(()=>({state:DEV.B.state,winT:DEV.B.winT!=null}));
 // UI: hero card / detail / summon art use the anime portrait
 await p.evaluate(()=>{DEV.B&&(DEV.B.state='idle')});
 const cardImg=await p.evaluate(()=>[...document.querySelectorAll('img')].map(i=>i.getAttribute('src')).filter(s=>s&&/brikk/.test(s)).slice(0,8));
 const cancelled=REQ.filter(u=>/base_(walk|run|dash|dodge|guard|hit|victory|defeat|death|jump|knockback)\.png/.test(u));
 const other=REQ.filter(u=>/\/art\/(kaito|rook)\//.test(u)||/design_roster/.test(u));
 console.log(JSON.stringify({roster,info,motion:tr.M,damageAt:dmgAt,predictedImpact:+(tr.M.antic+tr.M.dash+tr.M.atk).toFixed(3),skill:{before:sk0,after:sk},ult:{before:ul0,after:ul},hitR,grd,de,deathAlpha:deathA.filter((x,i)=>i%6===0),vic,cardImg,cancelled,otherCharRequests:other,http4xx:BAD,simMs:{avg:+(ms.reduce((a,b)=>a+b,0)/ms.length).toFixed(2),max:Math.max(...ms)}}));
 console.log('TRACE f,dx,hz,fx:',trace.filter((x,i)=>i%3===0).map(x=>x.join(',')).join(' | '));
 console.log('ERR',JSON.stringify(E));await b.close()})();
