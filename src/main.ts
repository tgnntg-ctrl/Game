/// <reference types="vite/client" />
import './style.css'
import {mountBattle} from './battleUI.ts'
import {attackName,shapeNames,units} from './data/index.ts'
import {discover,plainKey,level,levelProgress,load,owned,persist,type Settings} from './game/save.ts'
import {animateGallery,gallery,pickGallery} from './scenes/gallery.ts'
import {loadAtlas,portrait} from './game/art.ts'
import {rotation} from './game/Gacha.ts'
import {abilities} from './game/AbilityRunner.ts'
import {passives} from './game/passives.ts'
import {describe,rerollShop,traits} from './game/Trait.ts'
import {Collection,rotationClock} from './scenes/collection.ts'
import {TraitUI} from './scenes/traitUI.ts'
import {Campaign,config,stageModes,type Mode} from './scenes/campaign.ts'
import {maxLevel,stats,type Battle} from './game/engine.ts'

const app=document.querySelector<HTMLElement>('#app')!
const save=load()
persist(save)
const campaign=new Campaign()
let scene='home',run:ReturnType<typeof mountBattle>|undefined
let toastTimer=0,lobbyTimer=0,autoTimer=0
let stageResult:{win:boolean;stars:number;time:number;loot?:ReturnType<Campaign['rewards']>}|undefined
const title:Record<string,string>={gallery:'แกลเลอรีสไปรต์',modes:'เลือกโหมด',stages:'เลือกด่าน',lobby:'เตรียมทีม',summon:'อัญเชิญยูนิต',units:'จัดทีม',traits:'รีโรล Trait',index:'สมุดสะสม',shop:'ร้านค้า',settings:'ตั้งค่า',result:'ผลภารกิจ',events:'กิจกรรม',pass:'บัตรภารกิจ',updates:'อัปเดต'}
const esc=(s:string)=>s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
const money=()=>`<span class="wallet gems" title="Gems"><i>◇</i> ${save.gems.toLocaleString()}</span><span class="wallet rerolls" title="Rerolls"><i>⟲</i> ${save.rerolls.toLocaleString()}</span>`
const icon=(name:string)=>{
  const paths:Record<string,string>={summon:'M12 2l2.5 6.5L21 11l-6.5 2.5L12 20l-2.5-6.5L3 11l6.5-2.5z M20 3v5m-2.5-2.5h5',units:'M8 3h9v13H8z M5 7H3v13h9v-2 M11 7h3m-3 4h3',traits:'M20 9a8 8 0 1 0 0 6 M20 4v5h-5 M12 8v8m-4-4h8',index:'M4 5h6l2 2 2-2h6v14h-6l-2 2-2-2H4z M12 7v14'}
  return `<svg viewBox="0 0 24 24" width="25" height="25" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${paths[name]??''}"/></svg>`
}
function modal(heading:string,body:string){
  document.querySelector('#modal')?.remove()
  const dialog=document.createElement('dialog')
  dialog.id='modal'
  dialog.innerHTML=`<div class="modal-head"><h2>${esc(heading)}</h2><button data-action="closeModal" aria-label="ปิด">✕</button></div><div class="modal-body">${body}</div>`
  dialog.addEventListener('close',()=>dialog.remove())
  document.body.append(dialog);dialog.showModal()
}
function closeModal(){document.querySelector<HTMLDialogElement>('#modal')?.close()}
function toast(message:string){
  document.querySelector('#global-toast')?.remove()
  const el=document.createElement('div');el.id='global-toast';el.setAttribute('role','status');el.textContent=message;document.body.append(el)
  clearTimeout(toastTimer);toastTimer=window.setTimeout(()=>el.remove(),2100)
}
const collection=new Collection(save,{modal,toast,render})
const traitUI=new TraitUI(save,{modal,toast,render})
function home(){
  const entries=[['summon','อัญเชิญ','สุ่มยูนิตใหม่'],['units','จัดทีม','เลือก 6 ยูนิตลงสนาม'],['traits','รีโรล Trait','ปรับพลังของยูนิต'],['index','สมุดสะสม',`ค้นพบแล้ว ${save.index.length}/${units.length} ยูนิต`]]
  return `<main class="home">
    <header class="home-header"><a class="brand" href="./" aria-label="Kitsune Guard"><span class="brand-mark">◈</span><span>KITSUNE<span class="brand-muted"> GUARD</span></span></a><div class="home-tools">${money()}<button class="gear" data-action="go:settings" aria-label="ตั้งค่า">⚙</button></div></header>
    <section class="home-hero" aria-label="Kitsune Guard">
      <div class="hero-content"><div class="eyebrow"><i></i> PIXEL ANIME DEFENSE</div><h1>KITSUNE<span>GUARD<span class="title-dot">.</span></span></h1>
      <p>รวมทีมผู้พิทักษ์ ตั้งแนวรับ และปกป้องศาลเจ้าจากฝูงเงารัตติกาล</p>
      <div class="hero-actions"><button class="gold play" data-action="go:modes"><span class="play-icon">▶</span><span>เริ่มเล่น <small>PLAY</small></span><span class="play-arrow">→</span></button></div>
      </div>
      <div class="hero-chapter"><i></i><div><span>ด่านเริ่มต้น</span><strong>ศาลเจ้าจันทร์เสี้ยว</strong></div></div>
    </section>
    <nav class="home-links" aria-label="เมนูหลัก">${entries.map(([id,label,desc])=>`<button class="home-link link-${id}" data-action="go:${id}"><span class="home-icon">${icon(id)}</span><span><b>${label}</b><small>${desc}</small></span><i>›</i></button>`).join('')}</nav>
    <footer class="home-footer"><div class="level-progress"><span>LV ${level(save)}</span><progress aria-label="ค่าประสบการณ์" value="${levelProgress(save)}" max="1"></progress></div><nav aria-label="เมนูเพิ่มเติม"><button data-action="go:shop">ร้านค้า</button><button data-action="codes">โค้ด</button><button data-action="go:events">กิจกรรม</button><button data-action="go:pass">บัตรภารกิจ</button><button data-action="gift">ของขวัญ</button>${save.claims.includes('naruto-release')?'':'<button data-action="gift:naruto">รับนารูโตะฟรี</button>'}<button data-action="gift:yuta">${owned(save).some(copy=>copy.unitId==='yuta')?'จัดทีมยูตะ':'รับยูตะ + ริกะ'}</button><button data-action="go:gallery">แกลเลอรี</button><button data-action="go:updates">อัปเดต</button><button data-action="feedback">ความคิดเห็น</button></nav></footer>
  </main>`
}
function settings(){
  const s=save.settings
  return `<div class="settings-list"><label>เอฟเฟกต์ <select data-select="effects">${['High','Medium','Low','Off'].map(q=>`<option ${q===s.effects?'selected':''}>${q}</option>`).join('')}</select></label>
  ${([['autoQuality','ปรับคุณภาพอัตโนมัติ'],['reduceFlashing','ลดแสงวาบ'],['reduceShake','ลดการสั่นของจอ'],['sound','เสียงเอฟเฟกต์'],['quickPlacement','แตะครั้งเดียวเพื่อวางยูนิต']] as const).map(([k,label])=>`<label>${label}<input type="checkbox" data-setting="${k}" ${s[k]?'checked':''}></label>`).join('')}</div>`
}
function shop(){
  return `<p class="muted">แลก Rerolls ด้วย Gems ในเกม</p><div class="shop-grid">${Object.entries(rerollShop).map(([n,p])=>`<article><span>⟲</span><h3>${Number(n).toLocaleString()} Rerolls</h3><button class="gold" data-action="buyRoll:${n}">◇ ${p.toLocaleString()}</button></article>`).join('')}</div>`
}
function result(){
  const r=stageResult
  if(!r)return ''
  return `<article class="result-card"><div class="result-stars">${'★'.repeat(r.stars)}${'☆'.repeat(3-r.stars)}</div><h2>${r.win?'ปกป้องศาลเจ้าสำเร็จ':'แนวรับแตก'}</h2><p>${campaign.stage.name} · Act ${campaign.act} · ${Math.floor(r.time)}s</p>
  ${r.loot?`<div class="loot"><b>${r.loot.first?'โบนัสเคลียร์ครั้งแรก':'รางวัล'}</b><span>◇ ${r.loot.gems} Gems</span><span>✦ ${r.loot.exp} EXP</span><span>⟲ ${r.loot.rerolls} Rerolls</span><span>⬡ ${r.loot.shards} ชิ้นส่วน</span></div>`:''}
  <div class="scene-actions"><button data-action="go:stages">เลือกด่าน</button><button class="gold" data-action="go:battle">เล่นอีกครั้ง</button></div></article>`
}
function finish(game:Battle){
  const win=game.result==='win',stars=win?config.starLife.filter(n=>game.life>=n).length:0
  const loot=win?campaign.rewards(save):undefined
  if(loot){
    save.gems+=loot.gems;save.exp+=loot.exp;save.rerolls+=loot.rerolls;save.shards+=loot.shards
    const prev=save.stageProgress[campaign.key]
    save.stageProgress[campaign.key]={stars:Math.max(stars,prev?.stars??0),time:Math.min(game.time,prev?.time??Infinity)}
    persist(save)
  }
  stageResult={win,stars,time:game.time,loot}
  go('result')
  if(win&&campaign.auto&&campaign.act<campaign.acts){
    autoTimer=window.setTimeout(()=>{if(scene==='result'){campaign.act++;go('lobby');startLobby()}},3000)
  }
}
function startBattle(){
  const all=owned(save)
  const team=save.team.map(key=>{
    const copy=all.find(c=>c.copyId===key),def=copy&&units.find(u=>u.id===copy.unitId)
    return copy&&def?{key:copy.copyId,def,traits:copy.traits,shiny:copy.shiny}:undefined
  })
  run=mountBattle(app,team,{
    hard:campaign.hard,waves:config.waves,element:campaign.stage.element,deck:campaign.deck,
    title:campaign.stage.name,palette:campaign.stage.palette,path:campaign.path,effects:()=>save.settings.effects,
    reduceFlashing:()=>save.settings.reduceFlashing,reduceShake:()=>save.settings.reduceShake,
    autoQuality:()=>save.settings.autoQuality,quickPlacement:()=>save.settings.quickPlacement,
    sound:()=>save.settings.sound,onResult:finish
  },(name,tower)=>{
    if(name==='settings')modal('ตั้งค่า',settings())
    if(name==='units')modal('ทีมในภารกิจ',`<div class="collection-grid">${team.filter(t=>t!==undefined).map(t=>`<div class="battle-copy"><img src="${portrait(t.def)}" alt=""><b>${t.def.name}</b><small>${t.def.rarity}</small></div>`).join('')}</div>`)
    if(name==='info'&&tower){
      const u=tower.def, ability=abilities.find(a=>a.id===u.abilityId)
      const rows=Array.from({length:maxLevel(u)},(_,i)=>{
        const s=stats(u,i+1,tower.traits)
        return `<div class="rate-row" style="--rarity:${u.color}"><span>LV ${i+1} · ${attackName(u,i+1)?attackName(u,i+1)+' · ':''}${shapeNames[s.shape]}</span><b>DMG ${Math.round(s.damage)} · RNG ${Math.round(s.range)} · ${s.cooldown.toFixed(2)}s</b></div>`
      }).join('')
      modal(u.name,`<p>${u.role} · ${u.series?u.series+' · ':''}${u.rarity} · ธาตุ${u.element}</p>
      ${u.companion?`<p>ริกะช่วยโจมตีโดยอัตโนมัติในระยะ ${u.companion.range} · ดาเมจ ${Math.round(u.companion.damageRatio*100)}% จากค่าพลังของยูตะ</p>`:''}
      ${ability?`<p>ABILITY · ${ability.name} · ระยะเวลา ${ability.duration}s · คูลดาวน์ ${ability.cooldown}s</p>`:''}
      ${passives.filter(p=>u.passiveIds?.includes(p.id)).map(p=>`<p>${p.icon} ${p.name} · ${p.desc}</p>`).join('')}
      ${traits.filter(t=>tower.traits?.includes(t.id)).map(t=>`<p>◆ ${t.name} · ${describe(t.buff)}</p>`).join('')}${rows}`)
    }
    if(name==='stats'){
      const deployed=run?.game.towers??[]
      modal('สถิติความเสียหาย',deployed.length?deployed.map(t=>`<div class="rate-row" style="--rarity:${t.def.color}"><span>${t.def.name} · LV ${t.level}</span><b>โจมตี ${Math.round(t.damageDone).toLocaleString()} · สกิล ${Math.round(t.abilityDone).toLocaleString()}</b></div>`).join(''):'<p>ยังไม่ได้วางยูนิต</p>')
    }
    if(name==='forfeit')modal('ถอนตัวจากภารกิจหรือไม่','<button class="danger" data-action="go:stages">ยืนยันถอนตัว</button>')
  })
}
function render(){
  run?.dispose();run=undefined
  if(scene==='home'){app.innerHTML=home();return}
  if(scene==='battle'){startBattle();return}
  const views:Record<string,()=>string>={
    gallery,modes:()=>campaign.modes(save),stages:()=>campaign.stages(save),lobby:()=>campaign.lobby(),
    summon:()=>collection.summonView(),units:()=>collection.unitsView(),index:()=>collection.unitsView(true),
    traits:()=>traitUI.view(),shop,settings,result,
    events:()=>`<div class="stage-banner" data-palette="${config.eventTheme}"><small>MOON FESTIVAL</small><h2>เทศกาลแสงจันทร์</h2><span>รับชิ้นส่วนอีโวจากการผ่านภารกิจ</span></div><button class="gold" data-action="go:modes">ไปเลือกภารกิจ</button>`,
    pass:()=>`<div class="result-card"><h2>บัตรผู้พิทักษ์</h2><p>เลเวล ${level(save)} · ${save.exp} EXP</p><progress value="${levelProgress(save)}" max="1"></progress><button class="gold" data-action="passClaim">รับรางวัลเลเวล</button></div>`,
    updates:()=>'<div class="result-card"><h2>Moonrise · 1.0</h2><p>เพิ่มตัวละครอนิเมะ 30 ตัวและร่างอีโว 6 ร่าง พร้อมท่าโจมตีประจำตัว</p></div>'
  }
  const parent=scene==='stages'?'modes':scene==='lobby'||scene==='result'?'stages':'home'
  app.innerHTML=`<main class="shell"><header class="shell-head"><button data-action="go:${parent}" aria-label="ย้อนกลับ">← <span>ย้อนกลับ</span></button><h1>${title[scene]??''}</h1><div class="home-tools">${money()}</div></header><section class="shell-content">${views[scene]?.()??''}</section></main>`
  if(scene==='gallery')animateGallery()
}
function go(next:string){
  closeModal();clearTimeout(autoTimer)
  if(scene==='traits'&&next!=='traits')traitUI.stop()
  if(scene==='lobby'&&next!=='lobby'){clearInterval(lobbyTimer);campaign.countdown=0}
  scene=next
  if(scene==='index'){save.indexNew=0;persist(save)}
  render()
}
function startLobby(){
  if(lobbyTimer)clearInterval(lobbyTimer)
  campaign.countdown=config.lobbyCountdown
  render()
  lobbyTimer=window.setInterval(()=>{
    if(--campaign.countdown<=0){clearInterval(lobbyTimer);go('battle')}
    else render()
  },1000)
}
function claim(key:string,gems:number){
  if(save.claims.includes(key)){toast('รับรางวัลนี้แล้ว');return}
  save.claims.push(key);save.gems+=gems;persist(save)
  if(scene!=='battle')render()
  toast('ได้รับ '+gems+' Gems')
}
document.addEventListener('click',e=>{
  const action=(e.target as HTMLElement).closest<HTMLElement>('[data-action]')?.dataset.action
  if(!action)return
  if(action==='closeModal'){closeModal();return}
  if(action.startsWith('go:')){go(action.slice(3));return}
  if(action.startsWith('mode:')){
    const m=action.slice(5) as Mode
    if(!stageModes.includes(m)||m==='dungeon'&&level(save)<config.dungeonLevel)return
    campaign.select(m);go('stages');return
  }
  if(action.startsWith('map:')){
    const i=Number(action.slice(4));if(!campaign.permitted(save,i,1))return
    campaign.map=i;campaign.act=1;render();return
  }
  if(action.startsWith('act:')){
    const i=Number(action.slice(4));if(!campaign.permitted(save,campaign.map,i))return
    campaign.act=i;render();return
  }
  if(action.startsWith('diff:')){campaign.hard=action.endsWith('hard');render();return}
  if(action==='autoStage'){campaign.auto=!campaign.auto;render();return}
  if(action==='lobby'){go('lobby');return}
  if(action==='startLobby'){startLobby();return}
  if(action==='friends'){campaign.friends=!campaign.friends;render();return}
  if(action==='party'){toast('เวอร์ชันนี้เปิดให้เล่นคนเดียว');return}
  if(action==='codes'){modal('แลกโค้ด','<form id="code-form"><label>โค้ดกิจกรรม <input name="code" autocomplete="off" placeholder="MOONRISE"></label> <button class="gold">แลก</button></form>');return}
  if(action==='feedback'){modal('ความคิดเห็น','<form id="feedback-form"><label>บันทึกบนเครื่องนี้<textarea name="note" rows="4" required></textarea></label><button class="gold">บันทึก</button></form>');return}
  if(action==='gift'){claim('welcome',300);return}
  if(action==='gift:yuta'){
    let copy=owned(save).find(item=>item.unitId==='yuta')
    if(!copy){
      save.plainCount.yuta=1
      discover(save,'yuta')
      const slot=save.team.indexOf(null)
      if(slot>=0)save.team[slot]=plainKey('yuta')
      persist(save)
      copy=owned(save).find(item=>item.unitId==='yuta')
    }
    collection.selected=copy!.copyId
    go('units')
    toast(save.team.includes(copy!.copyId)?'ยูตะกับริกะพร้อมลงสนาม':'แตะช่องทีมเพื่อใส่ยูตะ')
    return
  }
  if(action==='gift:naruto'){
    if(!save.claims.includes('naruto-release')){
      save.claims.push('naruto-release')
      const alreadyOwned=owned(save).some(copy=>copy.unitId==='naruto')
      if(!alreadyOwned){
        save.plainCount.naruto=1
        discover(save,'naruto')
        const slot=save.team.indexOf(null)
        if(slot>=0)save.team[slot]=plainKey('naruto')
      }
      persist(save);render()
      toast(alreadyOwned?'นารูโตะอยู่ในคลังของคุณแล้ว':'ได้รับนารูโตะ · Rare')
    }
    return
  }
  if(action==='passClaim'){const lv=level(save);if(lv<2){toast('ปลดล็อกเมื่อถึงเลเวล 2');return}claim('pass:'+lv,80);return}
  if(action.startsWith('gallery:')){pickGallery(action.slice(8));render();return}
  if(!traitUI.action(action))collection.action(action)
})
document.addEventListener('submit',e=>{
  const form=e.target as HTMLFormElement
  if(form.id==='code-form'){
    e.preventDefault()
    const val=String(new FormData(form).get('code')??'').trim().toUpperCase()
    if(val!==config.code){toast('ไม่พบโค้ดนี้');return}
    closeModal();claim('code:'+config.code,config.codeGems)
  }
  if(form.id==='feedback-form'){
    e.preventDefault()
    try{localStorage.setItem('kitsune-guard-feedback',String(new FormData(form).get('note')??''))}catch{toast('บันทึกไม่ได้');return}
    closeModal();toast('บันทึกความคิดเห็นแล้ว')
  }
})
document.addEventListener('change',e=>{
  const control=e.target as HTMLInputElement
  if(control.dataset.select==='unitFilter'){collection.filter=control.value;render()}
  if(control.dataset.select==='effects'){save.settings.effects=control.value;persist(save)}
  const setting=control.dataset.setting as keyof Settings|undefined
  if(setting==='autoQuality'||setting==='reduceFlashing'||setting==='reduceShake'||setting==='sound'||setting==='quickPlacement'){
    save.settings[setting]=control.checked;persist(save)
  }
})
render()
void loadAtlas().then(()=>{if(scene!=='battle'&&scene!=='lobby'&&!document.querySelector('dialog'))render()})
let lastRotation=-1
window.setInterval(()=>{
  if(scene!=='summon'){lastRotation=-1;return}
  const current=rotation(collection.banner)
  if(lastRotation!==-1&&lastRotation!==current)render()
  lastRotation=current
  const clock=document.querySelector('#summon-clock')
  if(clock)clock.textContent=rotationClock(collection.banner)
},1000)
