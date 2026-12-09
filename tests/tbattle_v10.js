// V10 Main Battle Screen (Visual Master V02 + art/ui/battle assets): real gameplay screenshots, boss wave,
// every HUD control, asset load check, side-by-side with the master. Screenshots -> $OUT (b10_*.png).
const {chromium}=require('playwright');const OUT=process.env.OUT||'/tmp';
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1344,height:756}});const E=[];p.on('pageerror',e=>E.push(e.message));p.on('console',m=>{if(m.type()==='error')E.push(m.text())});
 const bad=[];p.on('response',r=>{if(r.url().includes('/art/ui/')&&r.status()>=400)bad.push(r.status()+' '+r.url())});
 await p.goto('http://localhost:8765/index.html#dev');await p.waitForTimeout(1800);await p.evaluate(()=>{DEV.S.tut=1});
 await p.locator('[data-pk]').first().click();await p.click('text=เริ่มผจญภัย');await p.waitForTimeout(800);await p.evaluate(()=>{DEV.storyOff=false;const st=document.querySelector('#story');if(st)st.hidden=true});
 await p.waitForTimeout(2600);await p.screenshot({path:`${OUT}/b10_fight.png`});
 const R={};
 // layout: nothing of the HUD covers the 2x2 formation area (stage px)
 R.layout=await p.evaluate(()=>{const g=document.querySelector('#game').getBoundingClientRect(),k=g.width/960,box=s=>{const r=document.querySelector(s).getBoundingClientRect();return[(r.left-g.left)/k,(r.top-g.top)/k,(r.right-g.left)/k,(r.bottom-g.top)/k].map(Math.round)};
  const F=[150,190,810,420],hit=a=>!(a[2]<=F[0]||a[0]>=F[2]||a[3]<=F[1]||a[1]>=F[3]);const el=['#top #pav','#pinf','#stbox','#cur','#cards','#ctrl','#dps','#dock1','#dock2'];
  return{field:F,overlap:el.filter(s=>hit(box(s))),boxes:Object.fromEntries(el.map(s=>[s,box(s)]))}});
 // assets actually decoded
 R.assets=await p.evaluate(()=>{const imgs=[...document.querySelectorAll('#game img')].filter(i=>i.src.includes('/art/ui/'));return{domImgs:imgs.length,broken:imgs.filter(i=>!(i.complete&&i.naturalWidth)).map(i=>i.src.split('/art/ui/')[1])}});
 // units: scale + formation
 R.units=await p.evaluate(()=>({heroes:DEV.B.heroes.map(u=>[u.id,Math.round(u.x),u.y]),enemies:DEV.B.enemies.map(u=>[u.id,Math.round(u.x),u.y,u.tier]),drawK:+(DEV.B.heroes[0].sht.k*DEV.B.heroes[0].sc).toFixed(3),bodyPx:Math.round(DEV.B.heroes[0].sht.k*DEV.B.heroes[0].sc*89)}));
 // controls
 const ctl=async(sel)=>{for(let i=0;i<6;i++){try{await p.click(sel,{timeout:2500});break}catch(e){R.hudBlocked=(R.hudBlocked||0)+1;await p.waitForTimeout(1500)}}await p.waitForTimeout(150)};
 const s0=await p.evaluate(()=>({sp:DEV.S.speed,au:DEV.S.autoSk,nx:DEV.S.next}));
 await ctl('#bSpd');await ctl('#bAuto');await ctl('#bNext');
 const s1=await p.evaluate(()=>({sp:DEV.S.speed,au:DEV.S.autoSk,nx:DEV.S.next,spT:document.querySelector('#bSpdT').textContent,auOn:document.querySelector('#bAuto').classList.contains('on')}));
 await ctl('#bPause');const t0=await p.evaluate(()=>DEV.B.t);await p.waitForTimeout(600);const t1=await p.evaluate(()=>DEV.B.t);await ctl('#bPause');
 await ctl('#bSpd');await ctl('#bSpd');await ctl('#bAuto');await ctl('#bNext');
 await ctl('#bStats');const dpsMin=await p.evaluate(()=>document.querySelector('#dps').classList.contains('min'));await ctl('#bStats');
 await ctl('#dockT');const dockMin=await p.evaluate(()=>document.querySelector('#dock').classList.contains('min'));await ctl('#dockT');
 const pages={};for(const k of ['heroes','summon','bag','quests','shop','pets','stages','play','rewards','index']){await ctl(`#dock [data-p="${k}"]`);await p.waitForTimeout(200);pages[k]=await p.evaluate(()=>!document.querySelector('#modal').hidden);await p.evaluate(()=>document.querySelector('#mx').click());await p.waitForTimeout(120)}
 await ctl('#bSet');await p.waitForTimeout(200);pages.settings=await p.evaluate(()=>!document.querySelector('#modal').hidden);await p.evaluate(()=>document.querySelector('#mx').click());
 R.controls={speed:[s0.sp,s1.sp,s1.spT],auto:[s0.au,s1.au,s1.auOn],next:[s0.nx,s1.nx],pauseFreezesSim:+(t1-t0).toFixed(3),dpsCollapse:dpsMin,dockCollapse:dockMin,pages};
 // card + bars react to real values
 await p.waitForTimeout(1500);R.card=await p.evaluate(()=>{const u=DEV.B.heroes[0];return{hp:document.querySelector('#hp0').style.width,hpReal:(u.hp/u.maxHp*100).toFixed(1),en:document.querySelector('#en0').style.width,energy:Math.round(u.energy),label:document.querySelector('#lab0').textContent,dps:document.querySelector('#stp .dt')&&document.querySelector('#stp .dt').textContent}});
 await p.screenshot({path:`${OUT}/b10_fight2.png`});
 // boss wave: stage 1-5, wave 3 (dev only, save is not the point here)
 await p.evaluate(()=>{const S=DEV.S;S.best=Math.max(S.best,4);S.cur=4;DEV.startStage(4);DEV.B.wave=2;for(const u of DEV.B.enemies.slice())DEV.kill(u)});
 await p.waitForTimeout(4200);R.boss=await p.evaluate(()=>{const b=DEV.B.enemies.find(u=>u.boss);return{wave:DEV.B.wave,boss:!!b,tier:b&&b.tier,hud:!document.querySelector('#bossHud').hidden,name:document.querySelector('#bhN').textContent,fill:document.querySelector('#bhF').style.transform}});
 await p.screenshot({path:`${OUT}/b10_boss.png`});
 // dev-only visual check: 4-slot formation with 4 Brikk instances (roster has 1 hero) — no save written
 await p.evaluate(()=>{const B=DEV.B;while(B.heroes.length<4){const h=DEV.mkHero('brikk',B.heroes.length);B.heroes.push(h)}});await p.waitForTimeout(1200);
 await p.screenshot({path:`${OUT}/b10_formation4.png`});
 // FPS sample (headless, software GL: indicative only)
 R.fps=await p.evaluate(()=>new Promise(r=>{let n=0;const t=performance.now();const f=()=>{n++;if(performance.now()-t<3000)requestAnimationFrame(f);else r(Math.round(n/3))};requestAnimationFrame(f)}));
 R.badResponses=bad;console.log(JSON.stringify(R,null,0));console.log('ERR',JSON.stringify(E));await b.close()})();
