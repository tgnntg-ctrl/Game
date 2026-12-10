// V8 Hero-vs-Hero enemies + V9 motion: generator, budget, shared assets, facing, enemy kit, boss, ult gate, cinematic lock,
// batch simulation, motion styles on both sides. Screenshots -> $OUT. Prints JSON lines; ERR [] = no page errors.
const {chromium}=require('playwright');const OUT=process.env.OUT||'/tmp';
const SEED=`(()=>{let a=11;Math.random=function(){a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}})();`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});const E=[];
 p.on('pageerror',e=>E.push(e.message));p.on('console',m=>{if(m.type()==='error')E.push(m.text())});
 await p.goto('http://localhost:8765/index.html#dev');await p.waitForTimeout(2000);await p.evaluate(()=>{DEV.S.tut=1});
 await p.locator('[data-pk]').first().click();await p.click('text=เริ่มผจญภัย');await p.waitForTimeout(1200);
 const save0=await p.evaluate(()=>localStorage.getItem('psc_save_v1'));
 await p.evaluate(SEED=>{const st=document.querySelector('#story');if(st)st.hidden=true;DEV.S.speed=0;DEV.S.set.cutin=false;eval(SEED);DEV.startStage(0)},SEED);
 const step=(n,inert=false)=>p.evaluate(([n,inert])=>{for(let i=0;i<n;i++){if(inert)for(const u of[...DEV.B.heroes,...DEV.B.enemies]){u.cd=99;u.s2cd=99;if(!u.keepE)u.energy=0}DEV.update(1/60,1/60)}},[n,inert]);
 const shot=async n=>{await p.waitForTimeout(40);await p.locator('canvas').first().screenshot({path:`${OUT}/en_${n}.png`})};
 const log=(k,v)=>console.log(k,JSON.stringify(v));
 // 1. shared assets, separate instances
 await step(70);
 log('shared',await p.evaluate(()=>{const B=DEV.B,h=B.heroes[0],e=B.enemies[0];const hp0=h.hp;e.hp-=5;return{enemies:B.enemies.map(x=>({id:x.id,foe:!!x.foe,side:x.side,tier:x.tier,hp:x.hp,atk:x.atk,sc:x.sc,kit:!!x.kit})),sameFrames:e.bf===h.bf,sameVfx:e.sht.vfx===h.sht.vfx,samePortrait:DEV.spr(e.id,e.evo).url===DEV.spr(h.id,h.evo).url,heroHpUnchanged:h.hp===hp0,heroBaseStatsUntouched:JSON.stringify(DEV.stats('brikk'))}}));
 await shot('wave1');
 // 2. generator: determinism, budget validity over all stages / waves / modes, variety
 log('generator',await p.evaluate(()=>{const g=DEV.genEnemyTeam,A=g({idx:7,wave:2,seed:99}),B2=g({idx:7,wave:2,seed:99}),C=g({idx:7,wave:2,seed:100});let bad=[],n=0;
  for(let i=0;i<30;i++)for(let w=1;w<=3;w++)for(const hard of[false,true]){n++;const G=g({idx:i,wave:w,hard});if(!G.valid)bad.push([i,w,hard,G.budget,G.total])}
  for(let f=0;f<40;f++){n++;const G=g({idx:f,wave:1,mode:'tower'});if(!G.valid)bad.push(['tower',f])}{n++;const G=g({idx:12,wave:1,mode:'raid'});if(!G.valid)bad.push(['raid'])}
  const tiers=new Set(),seeds=new Set();for(let s=0;s<200;s++){const G=g({idx:s%30,wave:1+s%3,seed:s});G.slots.forEach(x=>tiers.add(x.tier));seeds.add(JSON.stringify(G.slots.map(x=>[x.id,x.tier,x.shiny])))}
  const curve=[0,4,5,9,14,19,24,29].map(i=>[i,g({idx:i,wave:3}).budget]);
  return{sameSeedSame:JSON.stringify(A)===JSON.stringify(B2),diffSeedSlotsSame:JSON.stringify(A.slots)===JSON.stringify(C.slots),checked:n,invalid:bad,tiersSeen:[...tiers],distinctTeams200:seeds.size,budgetCurveW3:curve,sample:{budget:A.budget,total:A.total,warn:A.warn,slots:A.slots.map(x=>[x.id,x.tier,x.k,x.power,x.lim])}}}));
 // 3. facing + enemy kit (inert world), enemy basic hop toward the hero, damage timing
 const eb=await p.evaluate(()=>{const B=DEV.B,e=B.enemies.find(x=>!x.dead),h=B.heroes[0];window.__e=e;const hp0=h.hp,M=DEV.motOf(e,'basic');DEV.basic(e);return{M:{st:M.st,antic:M.antic,dash:M.dash,atk:M.atk},hp0,ex:e.x,hx:h.x,weaponLeftOfBody:(()=>{const P=e.pts,s=e.sc*e.sht.k;return e.x-P.weapon[0]*s<e.x})()}});
 let dmgAt=null,minDx=0,maxHz=0;for(let f=1;f<=60;f++){await step(1,true);const s=await p.evaluate(()=>({dx:window.__e.dx||0,hz:window.__e.hz||0,hp:DEV.B.heroes[0].hp}));minDx=Math.min(minDx,s.dx);maxHz=Math.max(maxHz,s.hz);if(dmgAt==null&&s.hp<eb.hp0)dmgAt=+(f/60).toFixed(3);if(f===14)await shot('enemy_hop');if(f===27)await shot('enemy_impact')}
 log('enemyBasic',{motion:eb.M,predicted:+(eb.M.antic+eb.M.dash+eb.M.atk).toFixed(3),dmgAt,minDx:Math.round(minDx),maxHz:+maxHz.toFixed(1),movesLeft:minDx<-40,weaponFacesLeft:eb.weaponLeftOfBody});
 await step(30,true);
 await p.evaluate(()=>{const e=window.__e;DEV.castSkill(e,e.s2,true)});for(let f=0;f<44;f++){await step(1,true);if(f===40)await shot('enemy_skill')}
 const eu=await p.evaluate(()=>{const e=window.__e;e.energy=100;DEV.B.eUltT=0;const h0=DEV.B.heroes[0].hp;DEV.castSkill(e);return h0});const ultFr=[];for(let f=0;f<80;f++){await step(1,true);if(f===50||f===62)await shot('enemy_ult_'+f)}
 log('enemyUlt',await p.evaluate(h0=>({heroHpBefore:h0,heroHpAfter:DEV.B.heroes[0].hp,heroStun:DEV.B.heroes[0].stun>0||'expired',enemyTeamShield:DEV.B.enemies.map(x=>x.shield)}),eu));
 // 4. ult gate on world 1: enemy ult casts spaced by >= gap
 log('ultGate',await p.evaluate(()=>{DEV.startStage(0);const B=DEV.B,cast=[],orig=DEV.castSkill;for(let i=0;i<60*40&&B.state!=='win';i++){for(const e of B.enemies)if(!e.dead&&e.energy>=100&&(B.eUltT||0)<=B.t&&e.enter<=0)e.__w=1;const before=new Map(B.enemies.map(e=>[e,e.energy]));DEV.update(1/60,1/60);B.enemies.forEach(e=>{if(before.get(e)>=100&&e.energy===0)cast.push(+B.t.toFixed(2))})}
  const gaps=cast.slice(1).map((t,i)=>+(t-cast[i]).toFixed(2));return{gap:B.gen&&B.gen.ultGap,casts:cast.length,minGap:gaps.length?Math.min(...gaps):null}}));
 // 5. boss: stage 1-5 wave 3 (Rare hero as Boss), entrance, scale, phases, adds, pattern
 const bo=await p.evaluate(SEED=>{eval(SEED);DEV.S.best=Math.max(DEV.S.best,4);DEV.startStage(4);const B=DEV.B;B.wave=3;B.enemies=[];DEV.spawnWave();const b=B.enemies.find(e=>e.boss);window.__b=b;return{tier:b.tier,rarity:DEV.HEROES[b.id].r,sc:b.sc,phs:b.phs,hp:b.maxHp,vfxS:b.vfxS,banner:B.banner&&B.banner.txt,n:B.enemies.length}},SEED);
 await p.waitForTimeout(100);await shot('boss_entrance');await step(80,true);await shot('boss_idle');
 const ph=await p.evaluate(()=>{const B=DEV.B,b=window.__b,out=[];const n0=B.enemies.length;b.hp=b.maxHp*.6;DEV.update(1/60,1/60);out.push({pn:b.pn,banner:B.banner&&B.banner.txt,shield:b.shield,energy:b.energy});b.hp=b.maxHp*.3;DEV.update(1/60,1/60);out.push({pn:b.pn,banner:B.banner&&B.banner.txt,adds:B.enemies.length-n0,atk:b.atk});return out});
 await step(6,true);await shot('boss_phase');
 await step(150,true);const pat=await p.evaluate(()=>{const B=DEV.B,b=window.__b;for(const x of[...B.heroes,...B.enemies]){x.cd=99;x.s2cd=99}B.texts=[];b.energy=100;B.eUltT=0;DEV.castSkill(b);const t0=B.t;let s2=null;for(let i=0;i<150;i++){for(const x of[...B.heroes,...B.enemies]){x.cd=99;x.s2cd=99}DEV.update(1/60,1/60);if(s2==null&&B.texts.some(t=>t.s===b.s2.n||t.txt===b.s2.n||t.t2===b.s2.n||JSON.stringify(t).includes(b.s2.n)))s2=+(B.t-t0).toFixed(2)}return{ult:b.sk.n,followUp:b.s2.n,followUpSkillAt:s2}});
 log('boss',{intro:bo,phases:ph,pattern:pat});
 // 6. cinematic lock: hero ult + enemy ult in the same frame -> one cinematic window
 log('cineLock',await p.evaluate(()=>{DEV.S.set.skipAnim=false;const B=DEV.B,h=B.heroes[0],b=window.__b;B.cineT=0;h.energy=100;b.energy=100;B.eUltT=0;DEV.castSkill(h);const c1=B.cineT;DEV.castSkill(b);return{cineUntil:+c1.toFixed(2),afterSecond:+B.cineT.toFixed(2),secondBlocked:B.cineT===c1}}));
 // 7. motion styles on both sides (Brikk with every profile style)
 const mot=await p.evaluate(()=>{const out={};for(const side of[0,1])for(const st of DEV.MSTYLES){DEV.startStage(0);const B=DEV.B;for(let i=0;i<70;i++){for(const x of[...B.heroes,...B.enemies]){x.cd=99;x.s2cd=99;x.energy=0}DEV.update(1/60,1/60)}for(let i=0;i<90;i++){for(const x of[...B.heroes,...B.enemies]){x.cd=99;x.s2cd=99;x.energy=0}DEV.update(1/60,1/60)}const u=side?B.enemies.find(e=>!e.dead):B.heroes[0];u.pvSt=st;u._mot=null;for(const x of[...B.heroes,...B.enemies]){x.cd=99;x.s2cd=99;x.energy=0}
   const foes=side?B.heroes:B.enemies,hp0=foes.map(x=>x.hp);DEV.basic(u);let mx=0,mz=0,blk=0,sq=0,dmg=null;for(let f=1;f<=90;f++){for(const x of[...B.heroes,...B.enemies]){x.cd=99;x.s2cd=99}DEV.update(1/60,1/60);mx=Math.max(mx,Math.abs(u.dx||0));mz=Math.max(mz,u.hz||0);if(u.blk)blk++;sq=Math.max(sq,Math.abs(u.sqy||0));if(dmg==null&&foes.some((x,i)=>x.hp<hp0[i]))dmg=+(f/60).toFixed(2)}
   out[(side?'E:':'P:')+st]=[Math.round(mx),+mz.toFixed(1),blk,+sq.toFixed(2),dmg,Math.round(u.dx||0)]}return out});
 log('motion [maxTravel,maxLift,blinkFrames,squash,damageAt,endDx]',mot);
 // 8. batch simulation (no save writes)
 const bt=await p.evaluate(()=>{const s0=JSON.stringify(DEV.S),t0=performance.now(),r=DEV.eBatch({from:0,to:14,n:8,seed:7});return{ms:Math.round(performance.now()-t0),rows:r.rows,spikes:r.spikes,saveObjUnchanged:JSON.stringify(DEV.S)===s0}});
 log('batch',bt);
 // 9. dev tools: Enemy Lab + Motion Preview screenshots
 await p.evaluate(()=>DEV.openELab());await p.waitForTimeout(300);await p.click('[data-ea=bossf]');await p.waitForTimeout(1600);await p.screenshot({path:`${OUT}/en_lab.png`});await p.click('[data-ea=x]');
 await p.evaluate(()=>DEV.openPreview());await p.waitForTimeout(400);await p.click('[data-pv=asE]');await p.selectOption('#cpv .cpst','teleport');await p.waitForTimeout(200);await p.click('[data-pv=act][data-v=basic]');await p.waitForTimeout(350);await p.screenshot({path:`${OUT}/en_motion_preview.png`});
 const pvm=await p.evaluate(()=>document.querySelector('#cpv .cpm').textContent);await p.click('[data-pv=x]');
 log('previewProfileText',pvm);
 console.log('ERR',JSON.stringify(E));await b.close()})();
