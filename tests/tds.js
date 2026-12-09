const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});const E=[];p.on('pageerror',e=>E.push(e.name+': '+e.message+' '+(e.stack||'').split('\n')[1]));
await p.goto('http://localhost:8765/index.html#dev');await p.waitForTimeout(1500);await p.evaluate(()=>{DEV.S.tut=1});
{const n=await p.locator('[data-pk]').count();for(let i=0;i<Math.min(2,n);i++)await p.locator('[data-pk]').nth(i).click()}await p.click('text=เริ่มผจญภัย');await p.waitForTimeout(800);await p.evaluate(()=>{const st=document.querySelector('#story');if(st)st.hidden=true;DEV.storyOff=false;DEV.S.set.cutin=false});
await p.click('#devp .dvt');await p.click('[data-dv=cpv]');const before=await p.evaluate(()=>JSON.stringify(DEV.S));
const res={};
for(const id of ['brikk']){await p.selectOption('#cpv .cps',id);await p.click('[data-pv=tg][data-v=dbg]');
 for(const f of [0,2]){await p.click(`[data-pv=evo][data-v="${f}"]`);await p.waitForTimeout(200);
  const r=[];for(const a of ['basic','skill','ult']){const d0=await p.evaluate(()=>DEV.B.enemies.reduce((s,e)=>s+e.maxHp-e.hp,0));await p.click(`[data-pv=act][data-v=${a}]`);await p.waitForTimeout(a==='ult'?1100:700);if(a==='ult'&&f===2)await p.screenshot({path:`ds_${id}.png`});await p.waitForTimeout(a==='ult'?900:200);
   const st=await p.evaluate(()=>({dmg:DEV.B.enemies.reduce((s,e)=>s+e.maxHp-e.hp,0),mk:DEV.B.enemies.map(e=>e.mk&&e.mk.n||0).join(''),brk:DEV.B.enemies.some(e=>e.brk),poi:DEV.B.enemies.some(e=>e.poison),bl:DEV.B.enemies.some(e=>e.bleed),fr:DEV.B.enemies.some(e=>e.frz>DEV.B.t||e.stun>0),sh:DEV.B.heroes.map(h=>h.shield|0).join('/'),stk:JSON.stringify(DEV.B.heroes[0].stk||{})}));r.push(a+':'+Math.round(st.dmg-d0)+(st.mk!=='000'?' mk'+st.mk:'')+(st.poi?' poison':'')+(st.bl?' bleed':'')+(st.fr?' cc':'')+(st.sh!=='0'?' sh'+st.sh:'')+(st.stk!=='{}'?' '+st.stk:''))}
  res[id+f]=r.join(' | ');await p.click('[data-pv=rst]')}}
for(const k in res)console.log(k,res[k]);
await p.click('[data-pv=x]');const after=await p.evaluate(()=>JSON.stringify(DEV.S));{const A=JSON.parse(before),Z=JSON.parse(after);for(const k of Object.keys(Z))if(JSON.stringify(A[k])!==JSON.stringify(Z[k]))console.log('DIFF',k,JSON.stringify(A[k]).slice(0,200),'=>',JSON.stringify(Z[k]).slice(0,200))}console.log('save unchanged:',before===after,'tmp heroes removed:',await p.evaluate(()=>!DEV.HEROES.mirei&&!DEV.HEROES.null));
console.log('ERR',JSON.stringify(E,null,1));await b.close()})();
