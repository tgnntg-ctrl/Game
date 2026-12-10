// Long auto-battle soak (10 simulated minutes, manual 60 Hz stepping) + render cost per frame at LOW and ULTRA.
// Heap measured with --expose-gc. Numbers are headless Chromium (software raster) on this container, not a phone.
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--js-flags=--expose-gc']});const p=await b.newPage({viewport:{width:1280,height:720}});const E=[];p.on('pageerror',e=>E.push(e.message));
 await p.goto('http://localhost:8765/index.html#dev');await p.waitForTimeout(1500);await p.evaluate(()=>{DEV.S.tut=1});
 {const n=await p.locator('[data-pk]').count();for(let i=0;i<Math.min(2,n);i++)await p.locator('[data-pk]').nth(i).click()}await p.click('text=เริ่มผจญภัย');await p.waitForTimeout(1000);
 const r=await p.evaluate(async()=>{const st=document.querySelector('#story');if(st)st.hidden=true;DEV.storyOff=false;DEV.S.speed=0;DEV.S.autoSk=1;DEV.S.set.fxq=3;DEV.startStage(0);
  const heap=()=>{gc();return Math.round(performance.memory.usedJSHeapSize/1048576*10)/10};const snaps=[];const h0=heap();let maxFx=0,maxP=0,maxEv=0,stages=0,last=DEV.S.cur;
  for(let m=0;m<10;m++){for(let i=0;i<3600;i++){DEV.update(1/60,1/60);const B=DEV.B;maxFx=Math.max(maxFx,B.fx.length);maxP=Math.max(maxP,B.parts.length);maxEv=Math.max(maxEv,(B.ev||[]).length);
     if(B.state==='win'&&B.timer<=0.02){}if(DEV.S.cur!==last){stages++;last=DEV.S.cur}if(i%6===0)DEV.render()}
   await new Promise(r=>setTimeout(r,0));snaps.push({min:m+1,heapMB:heap(),fx:DEV.B.fx.length,parts:DEV.B.parts.length,ev:(DEV.B.ev||[]).length,stage:DEV.S.cur,state:DEV.B.state})}
  const cost=q=>{DEV.S.set.fxq=q;const t0=performance.now();for(let i=0;i<300;i++){DEV.update(1/60,1/60);DEV.render()}return +((performance.now()-t0)/300).toFixed(2)};
  return{heapStartMB:h0,snaps,maxFx,maxParts:maxP,maxEv,msPerFrame:{LOW:cost(0),MED:cost(1),HIGH:cost(2),ULTRA:cost(3)}}});
 console.log(JSON.stringify(r,null,0));console.log('ERR',JSON.stringify(E));await b.close()})();
