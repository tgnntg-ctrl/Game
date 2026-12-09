const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});const E=[];p.on('pageerror',e=>E.push(e.stack.split('\n').slice(0,3).join(' | ')));
await p.goto('http://localhost:8765/index.html#dev');await p.waitForTimeout(1500);await p.evaluate(()=>{DEV.S.tut=1});
for(let i=0;i<2;i++)await p.locator('[data-pk]').nth(i).click();await p.click('text=เริ่มผจญภัย');await p.waitForTimeout(800);await p.evaluate(()=>{const st=document.querySelector('#story');if(st)st.hidden=true;DEV.storyOff=false;DEV.S.set.cutin=false});
await p.waitForTimeout(3500);await p.screenshot({path:(process.env.OUT||'/tmp')+'/'+'kb1.png'});await p.waitForTimeout(700);await p.screenshot({path:(process.env.OUT||'/tmp')+'/'+'kb2.png'});
const ult=async(id,evo,tag)=>{await p.evaluate(([id,evo])=>{const u=DEV.B.heroes.find(h=>h.id===id);u.evo=evo;u.sk=DEV.HEROES[id].sk[evo];DEV.B.heroes.forEach(h=>{if(h!==u)h.energy=0});u.energy=100;DEV.B.enemies.forEach(e=>{e.hp=e.maxHp=Math.max(e.maxHp,3000)})},[id,evo]);for(const t of [250,450,700]){await p.waitForTimeout(t);await p.screenshot({path:`ku_${tag}_${t}.png`})}await p.waitForTimeout(1500)};
await ult('kaito',0,'k0');await ult('kaito',1,'k1');await ult('kaito',2,'k2');await ult('rook',0,'r0');await ult('rook',2,'r2');
console.log(JSON.stringify(await p.evaluate(()=>DEV.B.enemies.map(e=>({mk:e.mk&&e.mk.n,brk:e.brk&&e.brk.n,hp:Math.round(e.hp)})))));
console.log('ERR',JSON.stringify(E,null,1));await b.close()})();
