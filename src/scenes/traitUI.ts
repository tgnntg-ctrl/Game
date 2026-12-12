import {units} from '../data/index.ts'
import {portrait} from '../game/art.ts'
import {owned,persist,type Save} from '../game/save.ts'
import {describe,reroll,rerollShop,traits} from '../game/Trait.ts'
import {rarityColor,unitCard,type Events} from './collection.ts'
export class TraitUI {
  key=''
  rolling=false
  auto=false
  timer=0
  save:Save
  ev:Events
  constructor(save:Save,ev:Events){this.save=save;this.ev=ev}
  stop(){clearTimeout(this.timer);this.auto=false;this.rolling=false}
  view(){
    const all=owned(this.save),item=all.find(c=>c.copyId===this.key),u=item&&units.find(u=>u.id===item.unitId)
    if(!u||!item)return `<div class="section-line"><b>เลือกยูนิตที่จะใส่ Trait</b><small>${all.length} การ์ด · ${all.filter(c=>c.traits.length).length} มี Trait</small></div><div class="collection-grid">${all.map(c=>{const def=units.find(u=>u.id===c.unitId);return def?unitCard(def,`${this.save.team.includes(c.copyId)?'EQ · ':''}${c.traits.length?'◆ · ':''}×${c.quantity}`,'traitSelect:'+c.copyId,c.shiny):''}).join('')}</div>`
    const list=item.traits.flatMap(id=>traits.filter(t=>t.id===id))
    return `<div class="trait-layout"><aside class="trait-aside">${unitCard(u,`×${item.quantity}`)}<button data-action="traitBack">เลือกยูนิตใหม่</button><b>⟲ ${this.save.rerolls} Rerolls</b></aside><div class="trait-stage"><img alt="" src="${portrait(u)}" class="${this.rolling?'slot-roll':''}"><div>${this.rolling?'<b>◈ กำลังสุ่ม Trait</b>':list.length?list.map(t=>`<p><b style="color:${rarityColor[t.rarity]}">◆ ${t.name}</b><small>${describe(t.buff)}</small></p>`).join(''):'<b>ยังไม่มี Trait</b><small>ใช้ 1 Reroll ต่อครั้ง</small>'}</div></div><aside class="trait-aside"><h3>ร้าน Rerolls</h3>${Object.entries(rerollShop).map(([n,p])=>`<button data-action="buyRoll:${n}">×${n} · ◇ ${p}</button>`).join('')}</aside></div>
    <div class="scene-actions"><button data-action="traitRates">RATES</button><button class="purple" data-action="reroll" ${this.rolling?'disabled':''}>REROLL ×1</button><button class="${this.auto?'active':''}" data-action="autoTrait">${this.auto?'หยุด AUTO':'AUTO TRAIT'}</button><button class="${this.save.settings.instantTrait?'active':''}" data-action="instantTrait">INSTANT TRAIT</button><button data-action="traitFilters">FILTERS</button></div>`
  }
  action(name:string){
    const {save,ev}=this
    if(name.startsWith('traitSelect:')){this.key=name.slice(12);ev.render()}
    else if(name==='traitBack'){this.stop();this.key='';ev.render()}
    else if(name==='traitRates')ev.modal('TRAIT RATES · โอกาส 5% ที่จะได้ Trait ที่สอง',traits.map(t=>`<div class="rate-row" style="--rarity:${rarityColor[t.rarity]}"><span>${t.name} <small>${t.rarity} · ${describe(t.buff)}</small></span><b>${t.weight.toFixed(3)}%</b></div>`).join(''))
    else if(name==='traitFilters')ev.modal('ให้ AUTO หยุดเมื่อได้ Trait ที่เลือก',`<div class="filter-grid">${['Common','Epic','Legendary','Mythic',...traits.map(t=>t.id)].map(id=>`<button class="${save.settings.traitFilters.includes(id)?'active':''}" data-action="tf:${id}">${traits.find(t=>t.id===id)?.name??id}</button>`).join('')}</div>`)
    else if(name.startsWith('tf:')){
      const id=name.slice(3), f=save.settings.traitFilters
      save.settings.traitFilters=f.includes(id)?f.filter(x=>x!==id):[...f,id];persist(save);this.action('traitFilters')
    } else if(name==='instantTrait'){save.settings.instantTrait=!save.settings.instantTrait;persist(save);ev.render()}
    else if(name.startsWith('buyRoll:')){
      const amount=Number(name.slice(8)),price=rerollShop[amount as unknown as keyof typeof rerollShop]
      if(!price||save.gems<price){ev.toast('Gems ไม่พอ');return true}
      save.gems-=price;save.rerolls+=amount;persist(save);ev.render()
    } else if(name==='reroll'||name==='autoTrait'){
      if(this.auto){this.stop();ev.render();return true}
      if(this.rolling)return true
      const copy=owned(save).find(c=>c.copyId===this.key)
      if(!copy)return true
      if(copy.traits.length)ev.modal('แทนที่ Trait ปัจจุบันหรือไม่',`<button class="purple" data-action="traitConfirm:${name==='autoTrait'?'auto':'one'}">ยืนยันรีโรล</button>`)
      else this.roll(name==='autoTrait')
    } else if(name.startsWith('traitConfirm:')){
      document.querySelector<HTMLDialogElement>('#modal')?.close()
      this.roll(name.endsWith('auto'))
    } else return false
    return true
  }
  roll(auto:boolean){
    this.auto=auto
    const copy=reroll(this.save,this.key)
    if(!copy){this.stop();this.ev.render();this.ev.toast('Rerolls ไม่พอ');return}
    this.key=copy.copyId
    persist(this.save)
    const match=copy.traits.some(id=>this.save.settings.traitFilters.includes(id)||this.save.settings.traitFilters.includes(traits.find(t=>t.id===id)!.rarity))
    this.rolling=!this.save.settings.instantTrait
    this.ev.render()
    this.timer=window.setTimeout(()=>{
      this.rolling=false
      if(this.auto&&!match&&this.save.rerolls>0)this.roll(true)
      else {this.auto=false;this.ev.render()}
    },this.rolling?900:80)
  }
}
