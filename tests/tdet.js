const {chromium}=require('playwright');
const SEED=`(()=>{let a=42;Math.random=function(){a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}})();`;
async function run(b,q){const p=await b.newPage({viewport:{width:1280,height:720}});const E=[];p.on('pageerror',e=>E.push(e.message));
 await p.goto('http://localhost:8765/index.html#dev');await p.waitForTimeout(1500);await p.evaluate(()=>{DEV.S.tut=1});
 {const n=await p.locator('[data-pk]').count();for(let i=0;i<Math.min(2,n);i++)await p.locator('[data-pk]').nth(i).click()}await p.click('text=เริ่มผจญภัย');await p.waitForTimeout(800);
 const r=await p.evaluate(([q,SEED])=>{const st=document.querySelector('#story');if(st)st.hidden=true;DEV.storyOff=false;DEV.S.speed=0;DEV.S.set.fxq=q;eval(SEED);DEV.startStage(0);
  const log=[];for(let i=0;i<60*40;i++){DEV.update(1/60,1/60);const B=DEV.B;if(i%600===0)log.push([B.wave,B.state,Object.entries(B.dmg||{}).map(([k,v])=>k+':'+Math.round(v)).join(','),B.heroes.map(h=>Math.round(h.hp)).join('/')])}
  const B=DEV.B;return{log,dmg:B.dmg,wave:B.wave,state:B.state,kc:B.kc,cur:DEV.S.cur,parts:B.parts.length}},[q,SEED]);
 await p.close();return{r,E}}
(async()=>{const b=await chromium.launch();const a=await run(b,0),c=await run(b,3);console.log(JSON.stringify(a.r.log));console.log(JSON.stringify(c.r.log));
 console.log('LOW ',JSON.stringify(a.r.dmg),a.r.wave,a.r.state,a.r.kc,'parts',a.r.parts);console.log('ULTRA',JSON.stringify(c.r.dmg),c.r.wave,c.r.state,c.r.kc,'parts',c.r.parts);
 console.log('SAME',JSON.stringify(a.r.dmg)===JSON.stringify(c.r.dmg)&&a.r.kc===c.r.kc);console.log('ERR',a.E,c.E);await b.close()})();
