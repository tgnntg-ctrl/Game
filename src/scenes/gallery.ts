import {attackName,shapeNames,units} from '../data/index.ts'
import {abilities} from '../game/AbilityRunner.ts'
import {evolutions} from '../game/Evolution.ts'
import {paintFx,paintUnit,poses,preloadUnit,portrait,unitMetrics,type Pose} from '../game/art.ts'
import {rarityColor} from './collection.ts'

let unitId=units[0].id
let pose:Pose='idle'
let zoom=2
export function pickGallery(value:string){
  if(units.some(u=>u.id===value))unitId=value
  else if(poses.includes(value as Pose))pose=value as Pose
  else if(value==='1x'||value==='2x'||value==='4x')zoom=Number(value[0])
}
export function gallery(){
  const unit=units.find(u=>u.id===unitId)!
  const {width,height}=unitMetrics(unit.id)
  const evolution=evolutions.find(e=>e.fromUnitId===unit.id||e.toUnitId===unit.id)
  const linked=evolution&&units.find(u=>u.id===(evolution.fromUnitId===unit.id?evolution.toUnitId:evolution.fromUnitId))
  const ability=abilities.find(a=>a.id===unit.abilityId)
  return `<div class="art-gallery">
    <div class="gallery-roster">${Object.keys(rarityColor).map(tier=>{
      const group=units.filter(u=>u.rarity===tier)
      if(!group.length)return ''
      return `<h3 style="color:${rarityColor[tier]}">${tier} <small>${group.length}</small></h3>${group.map(u=>`<button data-action="gallery:${u.id}" class="${u.id===unitId?'active':''}">
      <img src="${portrait(u)}" alt="" loading="lazy"><span>${u.name}</span></button>`).join('')}`
    }).join('')}</div>
    <section class="gallery-preview">
      <div class="gallery-detail"><h2>${unit.name}</h2><small>${unit.series??''} · <b style="color:${rarityColor[unit.rarity]}">${unit.rarity}</b> · ${shapeNames[unit.attackShape]}</small>
      <div class="gallery-moves">${attackName(unit)??unit.role}${ability?' · '+ability.name:''} ${linked?`<button data-action="gallery:${linked.id}">${linked.rarity==='GODLIKE'?'ดูร่างอีโว':'ดูร่างพื้นฐาน'}</button>`:''}</div></div>
      <div class="gallery-stage"><canvas data-gallery-canvas width="${width*zoom}" height="${height*zoom}" aria-label="ตัวอย่างแอนิเมชัน ${unit.name}"></canvas></div>
      <div class="tabs gallery-controls">${poses.map((p,i)=>`<button class="${pose===p?'active':''}" data-action="gallery:${p}">${['ท่ายืน','ท่าโจมตี','ท่าสกิล'][i]}</button>`).join('')}
      ${['1x','2x','4x'].map(z=>`<button class="${z===zoom+'x'?'active':''}" data-action="gallery:${z}">${z}</button>`).join('')}</div>
    </section>
  </div>`
}
export function animateGallery(){
  const canvas=document.querySelector<HTMLCanvasElement>('[data-gallery-canvas]')
  if(!canvas)return
  const ctx=canvas.getContext('2d')!
  const id=unitId, state=pose, scale=zoom
  const unit=units.find(u=>u.id===id)!
  const ability=abilities.find(a=>a.id===unit.abilityId)
  const fx=state==='skill'?(ability?.fx??unit.attackFx):unit.attackFx
  const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches
  const {anchor}=unitMetrics(id)
  const period=state==='attack'?1000:state==='skill'?1450:860
  const start=performance.now()
  void preloadUnit(id)
  function animate(now:number){
    if(!canvas?.isConnected)return
    ctx.clearRect(0,0,canvas.width,canvas.height)
    const phase=(now-start)%period
    const elapsed=reduced?(state==='idle'?0:state==='attack'?80:140):phase
    const x=anchor[0]*scale,y=anchor[1]*scale
    if(unit.companion)paintUnit(ctx,unit.companion.spriteId,state,elapsed,x-33*scale,y-8*scale,scale*.84)
    paintUnit(ctx,id,state,elapsed,x+((unit.companion?15:0)*scale),y,scale)
    if(state!=='idle'&&(fx||id==='naruto')&&(reduced||phase>85&&phase<680)){
      const t=reduced?.4:(phase-85)/595
      if(id==='naruto'&&state==='attack'){
        paintUnit(ctx,id,state,elapsed,x-35*scale,y,scale)
      }else{
        paintFx(ctx,unit.element,fx??'rune',t,x+34*scale,y-35*scale,78*scale,78*scale,0,.85)
      }
    }
    requestAnimationFrame(animate)
  }
  requestAnimationFrame(animate)
}
