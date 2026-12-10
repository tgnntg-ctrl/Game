// Screen 002 SUMMON (UI kit v2, art/ui/s2): real in-game screenshots (desktop + landscape phones), every control, pity 0/25/50/75/100,
// 9-slice sheet, tabs, x1/x10/x50 economy, history, rates, auto summon/sell/skip, layout overlap + text overflow, asset loading.
const {chromium}=require('playwright');const fs=require('fs');const OUT=process.env.OUT||'/tmp';const R={},E=[];
async function boot(W,H){const b=await chromium.launch();const p=await b.newPage({viewport:{width:W,height:H},hasTouch:W<900,isMobile:false});
 p.on('pageerror',e=>E.push(W+':'+e.message));p.on('console',m=>{if(m.type()==='error')E.push(W+':'+m.text())});const bad=[];p.on('response',r=>{if(r.url().includes('/art/ui/s2/')&&r.status()>=400)bad.push(r.url())});p._bad=bad;
 await p.goto('http://localhost:8765/index.html#dev');await p.waitForTimeout(1500);await p.evaluate(()=>{DEV.S.tut=1});
 await p.locator('[data-pk]').first().click();await p.click('text=เริ่มผจญภัย');await p.waitForTimeout(700);await p.evaluate(()=>{DEV.storyOff=false;const st=document.querySelector('#story');if(st)st.hidden=true;DEV.S.gems=20000;DEV.S.gold=50000});
 await p.waitForTimeout(1200);return{b,p}}
const open=async p=>{await p.evaluate(()=>DEV.openM('summon'));await p.waitForTimeout(700)};
(async()=>{
 // ---- assets: 72 files, every url() referenced by the kit exists + decoded in the page
 const files=fs.readdirSync('art/ui/s2').filter(f=>f.endsWith('.png'));R.assets72=files.length;
 const html=fs.readFileSync('index.html','utf8');const refs=[...new Set([...html.matchAll(/art\/ui\/s2\/([\w]+\.png)/g)].map(m=>m[1]))];R.refsMissing=refs.filter(f=>!files.includes(f));
 // ---- desktop flow
 let {b,p}=await boot(1344,756);await open(p);
 R.openClass=await p.evaluate(()=>document.querySelector('#modal').classList.contains('ks')&&!!document.querySelector('.k-modal'));
 await p.screenshot({path:`${OUT}/s2_desktop.png`});
 R.imgs=await p.evaluate(async()=>{const urls=[...new Set([...document.querySelectorAll('.k-modal img')].map(i=>i.src))];const bad=[];for(const u of urls){await new Promise(r=>{const i=new Image();i.onload=()=>r();i.onerror=()=>{bad.push(u);r()};i.src=u})}return{n:urls.length,bad}});
 // layout: no overlap between sibling controls, nothing outside modal, no clipped text
 R.layout=await p.evaluate(()=>{const m=document.querySelector('.k-modal').getBoundingClientRect(),out=[],ov=[],clip=[];
  const sel='.k-tab,.k-btn,.k-opt,.k-dd,.k-card,.k-sq,.k-bar,.k-cur,.k-banner,.k-side,.k-pr';const els=[...document.querySelectorAll(sel)].filter(e=>e.offsetParent);
  const rc=e=>e.getBoundingClientRect();
  els.forEach(e=>{const r=rc(e);if(r.left<m.left-1||r.right>m.right+1||r.top<m.top-14||r.bottom>m.bottom+1)out.push(e.className.split(' ')[0]+':'+Math.round(r.left)+','+Math.round(r.top)+','+Math.round(r.right)+','+Math.round(r.bottom))});
  const lv=els.filter(e=>!e.matches('.k-banner,.k-side,.k-pr,.k-bar'));
  for(let i=0;i<lv.length;i++)for(let j=i+1;j<lv.length;j++){if(lv[i].contains(lv[j])||lv[j].contains(lv[i]))continue;const a=rc(lv[i]),c=rc(lv[j]);const ox=Math.min(a.right,c.right)-Math.max(a.left,c.left),oy=Math.min(a.bottom,c.bottom)-Math.max(a.top,c.top);if(ox>3&&oy>3)ov.push(lv[i].className.split(' ')[0]+'×'+lv[j].className.split(' ')[0]+' '+Math.round(ox)+'x'+Math.round(oy))}
  document.querySelectorAll('.k-modal b,.k-modal small,.k-modal .ktt,.k-modal .kt').forEach(t=>{if(t.offsetParent&&t.scrollWidth>t.clientWidth+1&&getComputedStyle(t).textOverflow!=='ellipsis')clip.push((t.textContent||'').slice(0,20))});
  return{outside:out,overlap:ov,clippedText:clip,modal:[Math.round(m.width),Math.round(m.height)]}});
 // dynamic currency
 R.cur=await p.evaluate(()=>{DEV.S.gems=12345;DEV.S.gold=777;DEV.rp&&DEV.rp();return null});await p.evaluate(()=>DEV.openM('summon'));await p.waitForTimeout(300);
 R.cur=await p.evaluate(()=>({gems:document.querySelector('[data-cur=gems]').textContent,gold:document.querySelector('[data-cur=gold]').textContent,S:[DEV.S.gems,DEV.S.gold]}));
 await p.evaluate(()=>{DEV.S.gems=20000;DEV.S.gold=50000});
 // tabs: 4 banners, names, timers tick, ZERO x2 rate, selection picker
 R.tabs={};for(const k of ['glob','pick','ltd','zero']){await p.click(`[data-ban="${k}"]`);await p.waitForTimeout(350);
  const r=await p.evaluate(k=>({on:document.querySelector('.k-tab.on').dataset.ban,name:document.querySelector('.k-banner h3').textContent,timer:(document.querySelector('.k-banner [data-cd]')||{}).textContent||document.querySelector('.bn-timer b').textContent,bnr:window.bnr||null,rate:(()=>{try{return DEV.heroRates&&DEV.heroRates()}catch(e){}})()}),k);R.tabs[k]=r;await p.screenshot({path:`${OUT}/s2_tab_${k}.png`})}
 const t1=await p.evaluate(()=>document.querySelector('.k-banner [data-cd]')&&document.querySelector('.k-banner [data-cd]').textContent);await p.waitForTimeout(2100);const t2=await p.evaluate(()=>document.querySelector('.k-banner [data-cd]')&&document.querySelector('.k-banner [data-cd]').textContent);R.timerTicks=[t1,t2,t1!==t2];
 await p.click('[data-ban="glob"]');await p.waitForTimeout(250);
 // pity bars 0/25/50/75/100 against real state
 R.pity=[];for(const [v,tag] of [[0,0],[37,25],[75,50],[112,75],[150,100]]){await p.evaluate(v=>{DEV.S.pity.hm=v;DEV.S.pity.hs=Math.round(v/150*600);DEV.openM('summon')},v);await p.waitForTimeout(900);
  const m=await p.evaluate(()=>[...document.querySelectorAll('.k-bar')].map(b=>({p:getComputedStyle(b).getPropertyValue('--p').trim(),full:b.classList.contains('full'),w:Math.round(b.querySelector('.kl-fillw').getBoundingClientRect().width),txt:b.closest('.k-pr').querySelector('.kl span').textContent.replace(/\s/g,'')})));R.pity.push({pity:v,m});
  if(tag===25||tag===100||tag===50||tag===75||tag===0){const bb=await p.evaluate(()=>{const r=document.querySelector('.k-pity').getBoundingClientRect();return[r.left,r.top,r.width,r.height]});await p.screenshot({path:`${OUT}/s2_pity_${tag}.png`,clip:{x:bb[0]-4,y:bb[1]-6,width:bb[2]+8,height:bb[3]+14}})}}
 await p.evaluate(()=>{DEV.S.pity.hm=0;DEV.S.pity.hs=0;DEV.openM('summon')});await p.waitForTimeout(500);
 // controls: skip animation, auto summon toggle, auto sell dropdown
 const s0=await p.evaluate(()=>DEV.S.set.skipAnim);await p.click('[data-skipa]');const s1=await p.evaluate(()=>DEV.S.set.skipAnim);R.skip=[s0,s1];
 await p.click('[data-asd]');R.ddOpen=await p.evaluate(()=>!!document.querySelector('.k-ddl'));const a0=await p.evaluate(()=>DEV.S.asell.R);await p.click('[data-asell="R"]');const a1=await p.evaluate(()=>DEV.S.asell.R);R.asell=[a0,a1,await p.evaluate(()=>document.querySelector('.k-dd .ktt').textContent)];await p.screenshot({path:`${OUT}/s2_dropdown.png`});await p.click('[data-asd]');
 // summon x1/x10/x50 : cost, history, counters, pity, disabled states
 const S=()=>p.evaluate(()=>({g:DEV.S.gems,sums:DEV.S.st.sums,h:(DEV.S.sumH||[]).length,pm:DEV.S.pity.hm,ps:DEV.S.pity.hs,res:(DEV.S.sumH[0]||{n:0}).n}));
 R.sum={};for(const n of [1,10,50]){const a=await S();await p.click(`[data-sum="${n}"]`);await p.waitForTimeout(900);const c=await S();R.sum[n]={cost:a.g-c.g,expect:n===50?4500:n===10?900:100,sumsΔ:c.sums-a.sums,histΔ:c.h-a.h,histN:c.res,pityΔ:[c.pm-a.pm,c.ps-a.ps]}}
 await p.screenshot({path:`${OUT}/s2_after_x50.png`});
 // low gems -> buttons disabled
 await p.evaluate(()=>{DEV.S.gems=150;DEV.openM('summon')});await p.waitForTimeout(500);R.disabled=await p.evaluate(()=>[...document.querySelectorAll('[data-sum]')].map(b=>[b.dataset.sum,b.disabled]));await p.screenshot({path:`${OUT}/s2_lowgems.png`});
 await p.evaluate(()=>{DEV.S.gems=20000;DEV.openM('summon')});await p.waitForTimeout(400);
 // luck boost + gem exchange
 const g0=await p.evaluate(()=>DEV.S.gems);await p.click('[data-luck="1"]');R.luck=await p.evaluate(g0=>({n:DEV.S.luck.n,m:DEV.S.luck.m,cost:g0-DEV.S.gems,active:!!document.querySelector('.k-card.on')}),g0);await p.screenshot({path:`${OUT}/s2_luck.png`});
 const gold0=await p.evaluate(()=>[DEV.S.gems,DEV.S.gold]);await p.click('[data-gx="a"]');R.gx=await p.evaluate(g=>[DEV.S.gems-g[0],g[1]-DEV.S.gold],gold0);
 // auto summon: runs x10 until stop
 await p.evaluate(()=>{DEV.S.luck={n:0,m:0};DEV.S.gems=2000;DEV.openM('summon')});await p.waitForTimeout(400);const au0=await p.evaluate(()=>DEV.S.st.sums);await p.click('[data-autor]');await p.waitForTimeout(4200);R.auto=await p.evaluate(au0=>({sumsΔ:DEV.S.st.sums-au0,gems:DEV.S.gems,tgOn:document.querySelector('.k-tg')&&document.querySelector('.k-tg').classList.contains('on')}),au0);await p.evaluate(()=>{});await p.click('[data-autor]').catch(()=>{});
 await p.evaluate(()=>{DEV.S.gems=20000;DEV.S.set.skipAnim=1;DEV.openM('summon')});await p.waitForTimeout(400);
 // history + rates modals
 await p.click('[data-hist]');await p.waitForTimeout(400);R.hist=await p.evaluate(()=>({pop:!!document.querySelector('.k-pop'),rows:document.querySelectorAll('.k-hrow').length}));await p.screenshot({path:`${OUT}/s2_history.png`});await p.click('[data-rclose]');R.histClosed=await p.evaluate(()=>!document.querySelector('.k-pop'));
 await p.click('[data-rates]');await p.waitForTimeout(400);R.rates=await p.evaluate(()=>({pop:!!document.querySelector('.k-pop'),rows:document.querySelectorAll('.k-row').length,txt:[...document.querySelectorAll('.k-row')].map(r=>r.textContent.replace(/\s+/g,' ').slice(0,40))}));await p.screenshot({path:`${OUT}/s2_rates.png`});
 await p.click('[data-rtab="ft"]');await p.waitForTimeout(250);await p.click('[data-rtab="R"]');await p.waitForTimeout(250);R.ratesTabs=await p.evaluate(()=>document.querySelectorAll('.k-ru .k-fc').length);await p.click('[data-rclose]');
 // animation path (skip OFF): overlay appears and is dismissible
 await p.evaluate(()=>{DEV.S.set.skipAnim=0;DEV.openM('summon')});await p.waitForTimeout(300);await p.click('[data-sum="1"]');await p.waitForTimeout(1200);R.gacha=await p.evaluate(()=>!!document.querySelector('#gacha'));await p.screenshot({path:`${OUT}/s2_gacha.png`});
 await p.click('#gskip').catch(()=>{});await p.waitForTimeout(900);R.gachaDone=await p.evaluate(()=>!!document.querySelector('#gend'));await p.screenshot({path:`${OUT}/s2_gacha_result.png`});await p.click('#gend').catch(()=>{});await p.waitForTimeout(600);
 R.gachaClosed=await p.evaluate(()=>!document.querySelector('#gacha'));
 // close button
 await p.evaluate(()=>DEV.openM('summon'));await p.waitForTimeout(300);await p.click('[data-kclose]');R.closed=await p.evaluate(()=>document.querySelector('#modal').hidden);
 // legacy rollback
 // kit sheet (9-slice at several sizes, buttons/tabs/controls)
 await p.evaluate(()=>window.kitDemo());await p.waitForTimeout(900);for(let i=0;i<3;i++){await p.evaluate(i=>{document.querySelector('#kitdemo').scrollTop=i*620},i);await p.waitForTimeout(250);await p.screenshot({path:`${OUT}/s2_kit${i}.png`})}
 R.saveKeys=await p.evaluate(()=>Object.keys(localStorage).filter(k=>k.startsWith('psc')));R.bad=p._bad;await b.close();
 // ---- landscape phones
 R.phones={};for(const [W,H] of [[844,390],[667,375],[568,320]]){const x=await boot(W,H);await open(x.p);const m=await x.p.evaluate(()=>{const g=document.querySelector('#game').getBoundingClientRect(),m=document.querySelector('.k-modal').getBoundingClientRect(),sc=g.width/960;
   const small=[...document.querySelectorAll('.k-modal b,.k-modal small,.k-modal .kt,.k-modal .ktt,.k-modal span')].filter(e=>e.offsetParent&&e.children.length===0&&e.textContent.trim()).map(e=>parseFloat(getComputedStyle(e).fontSize)*sc);
   return{scale:+sc.toFixed(3),modalInGame:m.left>=g.left-1&&m.right<=g.right+1&&m.top>=g.top-1&&m.bottom<=g.bottom+1,minFontPx:+Math.min(...small).toFixed(1),btn:[...document.querySelectorAll('[data-sum]')].map(b=>{const r=b.getBoundingClientRect();return[Math.round(r.width),Math.round(r.height)]})}});
  await x.p.screenshot({path:`${OUT}/s2_phone_${W}.png`});await x.p.click('[data-sum="10"]').catch(()=>{});await x.p.waitForTimeout(600);m.tapSummon=await x.p.evaluate(()=>(DEV.S.sumH||[]).length>0);R.phones[W+'x'+H]=m;await x.b.close()}
 R.ERR=E;console.log(JSON.stringify(R,null,1))})();
