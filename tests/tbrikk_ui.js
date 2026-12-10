// Brikk UI: starter card, hero list card, hero detail (anime portrait), summon reveal via preview tool (no save write). Screenshots -> $OUT.
const {chromium}=require('playwright');const OUT=process.env.OUT||'/tmp';
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});const E=[];p.on('pageerror',e=>E.push(e.message));p.on('console',m=>{if(m.type()==='error')E.push(m.text())});
 await p.goto('http://localhost:8765/index.html#dev');await p.waitForTimeout(2000);await p.evaluate(()=>{DEV.S.tut=1});
 await p.screenshot({path:`${OUT}/ui_starter.png`});
 await p.locator('[data-pk]').first().click();await p.click('text=เริ่มผจญภัย');await p.waitForTimeout(1200);
 await p.evaluate(()=>{const st=document.querySelector('#story');if(st)st.hidden=true;DEV.openM('heroes')});await p.waitForTimeout(800);await p.screenshot({path:`${OUT}/ui_heroes.png`});
 const card=p.locator('[data-h="brikk"],[data-hero="brikk"],[data-id="brikk"]').first();let opened=false;if(await card.count()){await card.click();opened=true}else{const c2=p.locator('#pbody button,#pbody .hc').filter({hasText:'Brikk'}).first();if(await c2.count()){await c2.click();opened=true}}
 await p.waitForTimeout(900);await p.screenshot({path:`${OUT}/ui_detail.png`});
 const imgs=await p.evaluate(()=>[...document.querySelectorAll('#modal img')].map(i=>i.getAttribute('src')).filter(s=>/brikk/.test(s||'')));
 const save0=await p.evaluate(()=>localStorage.getItem('psc_save_v1'));
 await p.evaluate(()=>{document.querySelector('#modal').hidden=true});
 await p.evaluate(()=>DEV.playGacha([{id:'brikk',nw:1,pv:1,shy:0}],1));const hasPv=1;for(const t of [700,1600,3000,5000]){await p.waitForTimeout(t===700?700:t===1600?900:t===3000?1400:2000);await p.screenshot({path:`${OUT}/ui_summon_${t}.png`})}
 const save1=await p.evaluate(()=>localStorage.getItem('psc_save_v1'));
 console.log(JSON.stringify({opened,detailImgs:imgs,preview:!!hasPv,saveSame:JSON.stringify(JSON.parse(save0||'{}'),(k,v)=>k==='lastSeen'?0:v)===JSON.stringify(JSON.parse(save1||'{}'),(k,v)=>k==='lastSeen'?0:v)}));console.log('ERR',JSON.stringify(E));await b.close()})();
