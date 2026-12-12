import {evolve,planEvolution} from '../game/Evolution.ts'
import {units,shapeNames,type Unit} from '../data/index.ts'
import {animateEvolution,portrait} from '../game/art.ts'
import {banners,odds,remaining,rotation,summon,type BannerId,type Pull} from '../game/Gacha.ts'
import {owned,persist,type Save} from '../game/save.ts'
export type Events={modal:(title:string,body:string)=>void; toast:(message:string)=>void; render:()=>void}
export const rarityColor:Record<string,string>={Common:'#bbc9c9',Rare:'#6cbfff',Epic:'#c39bf7',Legendary:'#f4b66d',Mythic:'#ff888b',Secret:'#fff4d1',GODLIKE:'#fbea94'}
export function unitCard(u:Unit,extra='',action='',shiny=false){
  return `<button ${action?`data-action="${action}"`:''} class="collection-card ${shiny?'shiny':''}" style="--rarity:${rarityColor[u.rarity]};--tone:${u.color}"><small>${u.rarity} · ${u.element}</small><img alt="" src="${portrait(u)}"><strong>${u.name}</strong><span>${extra||shapeNames[u.attackShape]}</span></button>`
}
export function unitPreview(u:Unit){
  const aliases={single:'<circle cx="52" cy="34" r="28"/>',multi:'<circle cx="52" cy="34" r="28"/><circle cx="69" cy="24" r="4"/><circle cx="50" cy="50" r="4"/>',cone:'<path d="M52 34L76 16A30 30 0 0 1 77 51Z"/>',line:'<rect x="52" y="28" width="42" height="12"/>',circleSelf:'<circle cx="52" cy="34" r="28"/>',circleTarget:'<circle cx="52" cy="34" r="26" stroke-dasharray="3 3"/><circle cx="75" cy="26" r="13"/>'}
  return `<div class="unit-preview"><svg viewBox="0 0 104 68" aria-label="${shapeNames[u.attackShape]}"><path d="M0 17h104M0 34h104M0 51h104M26 0v68M52 0v68M78 0v68" stroke="#33444a"/><g fill="${u.color}33" stroke="${u.color}">${aliases[u.attackShape]}</g><circle cx="52" cy="34" r="3" fill="#fff"/></svg><div><b>${u.role}</b><p>${shapeNames[u.attackShape]} · DMG ${u.damage} · RNG ${u.range} · ${u.cooldown}s</p></div></div>`
}
export function rotationClock(id:BannerId){
  const seconds=Math.ceil(remaining(id)/1000),min=Math.floor(seconds/60)
  return id==='secret'?`${Math.floor(min/1440)} วัน ${Math.floor(min%1440/60)} ชม. ${min%60} นาที`:`${String(min).padStart(2,'0')}:${String(seconds%60).padStart(2,'0')}`
}
export class Collection {
  banner:BannerId='standard'
  previewOffset=0
  selected=''
  filter='ทั้งหมด'
  private save:Save
  private ev:Events
  constructor(save:Save,ev:Events){this.save=save;this.ev=ev}
  summonView(){
    const id=this.banner,b=banners[id],rows=odds(id,rotation(id)+this.previewOffset)
    const center=id==='secret'?rows.find(r=>r.unit.rarity==='Secret'):rows.find(r=>r.featured&&r.unit.rarity==='Mythic')
    const sides=rows.filter(r=>r.featured&&r!==center).slice(0,2)
    const card=(r:typeof rows[number]|undefined,main=false)=>r?`<div class="pedestal ${main?'featured':''}">${unitCard(r.unit,`${main?id==='secret'?'THE SECRET':'FEATURED':'RATE UP'} · ${r.pct.toFixed(2)}%`)}</div>`:''
    return `<div class="tabs"><button class="${id==='standard'?'active':''}" data-action="banner:standard">STANDARD</button><button class="${id==='secret'?'active':''}" data-action="banner:secret">SECRET</button><span>รอบใหม่ใน <b id="summon-clock">${rotationClock(id)}</b></span></div>
    <div class="summon-layout"><div class="summon-stage">${card(sides[0])}${card(center,true)}${card(sides[1])}</div><aside class="odds-box"><h3>อัตราความหายาก</h3>${Object.entries(b.rates).reverse().map(([r,p])=>`<p><span style="color:${rarityColor[r]}">${r}</span><b>${p.toFixed(2)}%</b></p>`).join('')}
    ${b.pity?`<label>SECRET PITY ${Math.min(b.pity,this.save.pity.secret)}/${b.pity}</label><progress value="${this.save.pity.secret}" max="${b.pity}"></progress><small>${this.save.pity.secretObtained?'ได้รับ Secret แล้ว':'การันตีหนึ่งครั้งต่อผู้เล่น'} · SHINY 1%</small>`:''}</aside></div>
    <div class="scene-actions"><button data-action="odds">ALL ODDS</button>${id==='standard'?'<button data-action="change">CHANGE</button>':''}<button data-action="summonFilters">FILTERS</button><button class="${this.save.settings.quickSummon?'active':''}" data-action="quickSummon">QUICK SUMMON</button><span class="spacer"></span><button class="purple" data-action="pull:1">SUMMON ×1 · ◇ ${b.cost.toLocaleString()}</button><button class="gold" data-action="pull:10">SUMMON ×10 · ◇ ${(b.cost*10).toLocaleString()}</button></div>`
  }
  unitsView(index=false){
    const all=owned(this.save)
    if(index)return `<div class="section-line"><span>ค้นพบแล้ว ${this.save.index.length} / ${units.length}</span></div><div class="collection-grid">${units.map(u=>this.save.index.includes(u.id)?unitCard(u,undefined,'indexunit:'+u.id):`<div class="unknown-card"><b>?</b><small>${u.rarity}</small></div>`).join('')}</div>`
    const item=all.find(c=>c.copyId===this.selected), u=item&&units.find(u=>u.id===item.unitId)
    return `<div class="section-line"><b>ทีมของฉัน</b><div class="team-strip">${this.save.team.map((key,i)=>{const c=all.find(o=>o.copyId===key);const u=c&&units.find(u=>u.id===c.unitId);return `<button data-action="slot:${i}" class="${key&&key===this.selected?'active':''}">${i+1} · ${u?.name??'ว่าง'}</button>`}).join('')}</div></div>
    <div class="tabs"><label>ความหายาก <select data-select="unitFilter">${['ทั้งหมด',...Object.keys(rarityColor)].map(r=>`<option ${this.filter===r?'selected':''}>${r}</option>`).join('')}</select></label><small>${all.length} การ์ด</small></div>
    ${item&&u?`<div class="selected-unit">${unitPreview(u)}<button class="positive" data-action="equip">${this.save.team.includes(item.copyId)?'ถอดออกจากทีม':'ใส่ในทีม'}</button><button data-action="evolveView">EVOLVE</button></div>`:''}
    <div class="collection-grid">${all.map(c=>{const u=units.find(u=>u.id===c.unitId);return u&&(this.filter==='ทั้งหมด'||u.rarity===this.filter)?unitCard(u,`${this.save.team.includes(c.copyId)?'EQ · ':''}${c.traits.length?'◆ · ':''}×${c.quantity}`,'selectunit:'+c.copyId,c.shiny):''}).join('')}</div>`
  }
  action(name:string){
    const {save,ev}=this
    if(name.startsWith('banner:')){this.banner=name.split(':')[1] as BannerId;this.previewOffset=0;ev.render()}
    else if(name==='change'){this.previewOffset=(this.previewOffset+1)%2;ev.render()}
    else if(name==='quickSummon'){save.settings.quickSummon=!save.settings.quickSummon;persist(save);ev.render()}
    else if(name==='summonFilters')ev.modal('ข้ามเอฟเฟกต์เปิดการ์ด',Object.keys(rarityColor).filter(r=>r!=='GODLIKE').map(r=>`<button class="${save.settings.summonFilters.includes(r)?'active':''}" data-action="sf:${r}">${r}</button>`).join(' '))
    else if(name.startsWith('sf:')){
      const r=name.slice(3),ls=save.settings.summonFilters
      save.settings.summonFilters=ls.includes(r)?ls.filter(x=>x!==r):[...ls,r];persist(save);this.action('summonFilters')
    }
    else if(name==='odds')ev.modal('ALL ODDS · โอกาสต่อครั้ง',odds(this.banner).map(r=>`<div class="rate-row" style="--rarity:${rarityColor[r.unit.rarity]}"><span>${r.unit.name} <small>${r.unit.rarity} ${r.featured?'· RATE UP':''}</small></span><b>${r.pct.toFixed(4)}%</b></div>`).join(''))
    else if(name.startsWith('pull:')){
      if(this.previewOffset){this.previewOffset=0;ev.render()}
      const pulls=summon(save,this.banner,Number(name.slice(5)) as 1|10)
      if(!pulls){ev.modal('Gems ไม่พอ','<button data-action="go:shop">ไปที่ร้านค้า</button>');return}
      persist(save);ev.render()
      this.showPulls(pulls)
    }else if(name.startsWith('selectunit:')){this.selected=name.slice(11);ev.render()}
    else if(name.startsWith('slot:')){
      const i=Number(name.slice(5))
      if(!this.selected){this.selected=save.team[i]??'';ev.render();return}
      const current=save.team.indexOf(this.selected)
      if(current>=0)save.team[current]=save.team[i]
      save.team[i]=this.selected;persist(save);ev.render()
    } else if(name==='equip'){
      const current=save.team.indexOf(this.selected),slot=save.team.indexOf(null)
      if(current>=0)save.team[current]=null
      else if(slot>=0)save.team[slot]=this.selected
      else{ev.toast('แตะช่องทีมเพื่อสลับยูนิต');return}
      persist(save);ev.render()
    } else if(name==='evolveView'){
      const plan=planEvolution(save,this.selected)
      if(!plan){ev.toast('ยูนิตนี้ยังไม่มีฟอร์มอีโว');return true}
      const before=units.find(u=>u.id===plan.rule.fromUnitId)!, after=units.find(u=>u.id===plan.rule.toUnitId)!
      ev.modal('EVOLVE · '+before.name,`<div class="evo-compare">${unitCard(before)}<b>→</b>${unitCard(after)}</div><div class="evo-stats">${unitPreview(after)}<p>ดาเมจ ${before.damage} → ${after.damage.toLocaleString()} · เลเวล 5 → 10</p>
      ${[['สำเนา',plan.available,plan.rule.copies],['ชิ้นส่วน',save.shards,plan.rule.shards],['Gems',save.gems,plan.rule.gems]].map(([l,v,max])=>`<label>${l} · ${v}/${max}<progress value="${v}" max="${max}"></progress></label>`).join('')}
      <button class="gold" data-action="evolveConfirm" ${plan.ready?'':'disabled'}>EVOLVE</button></div>`)
    } else if(name==='evolveConfirm'){
      ev.modal('ยืนยันการอีโวลูชัน', '<p>ใช้สำเนา ชิ้นส่วน และ Gems เพื่อเปลี่ยนฟอร์มถาวร</p><button class="gold" data-action="evolveApply">ยืนยัน</button>')
    } else if(name==='evolveApply'){
      const copy=evolve(save,this.selected)
      if(!copy){ev.toast('วัตถุดิบไม่ครบ');return true}
      this.selected=copy.copyId;persist(save);ev.render()
      const form=units.find(u=>u.id===copy.unitId)!
      const quiet=save.settings.effects==='Off'||save.settings.reduceFlashing
      ev.modal('ตื่นพลัง GODLIKE',`<div class="evo-finale ${save.settings.effects==='Off'||save.settings.reduceFlashing?'quiet':''}"><canvas data-evolution-canvas width="255" height="170" aria-label="พรีวิวฟอร์ม GODLIKE"></canvas><strong>${form.name}</strong><b>GODLIKE</b></div><button data-action="closeModal">ข้าม / ปิด</button>`)
      const canvas=document.querySelector<HTMLCanvasElement>('[data-evolution-canvas]')
      if(canvas)animateEvolution(canvas,form,quiet)
    } else if(name.startsWith('indexunit:')){
      const u=units.find(u=>u.id===name.slice(10))
      if(u)ev.modal(u.name,unitPreview(u))
    } else return false
    return true
  }
  showPulls(pulls:Pull[]){
    const shouldAnimate=(pull:Pull)=>!this.save.settings.quickSummon&&!this.save.settings.summonFilters.includes(pull.unit.rarity)&&this.save.settings.effects!=='Off'
    this.ev.modal('ผลการอัญเชิญ',`<div class="pull-results">${pulls.map(p=>`<div class="${shouldAnimate(p)?'reveal':''}">${unitCard(p.unit,`${p.shiny?'✦ SHINY':p.fresh?'NEW':'×'+p.quantity}`,undefined,p.shiny)}</div>`).join('')}</div>`)
  }
}
