import data from '../data/stages.json' with {type:'json'}
import {battle} from '../data/index.ts'
import {level,type Save} from '../game/save.ts'
export type Mode='story'|'raid'|'dungeon'
export const config=data.config
export const stageModes=['story','raid','dungeon'] as const
export const stageTitles={story:'เนื้อเรื่อง',raid:'บุกจู่โจม',dungeon:'ดันเจียน'}
export class Campaign {
  mode:Mode='story'
  map=0
  act=1
  hard=false
  auto=false
  friends=false
  countdown=0
  get stage(){return data[this.mode][this.map]}
  get path(){return (config.routes[this.stage.palette as keyof typeof config.routes])?.map(([x,y])=>({x,y}))}
  get deck(){return this.mode==='raid'&&config.raidDeck}
  get key(){return this.stage.id+':'+this.act}
  get acts(){return config.acts[this.mode]}
  select(mode:Mode){this.mode=mode;this.map=0;this.act=1;this.hard=false}
  permitted(save:Save,index:number,act:number){
    if(this.mode==='dungeon'&&level(save)<config.dungeonLevel)return false
    if(act>1)return !!save.stageProgress[data[this.mode][index].id+':'+(act-1)]
    return index===0||!!save.stageProgress[data[this.mode][index-1].id+':'+this.acts]
  }
  modes(save:Save){
    return `<div class="mode-grid">${stageModes.map((id,i)=>`<button class="mode-card mode-${id}" data-action="mode:${id}" ${id==='dungeon'&&level(save)<config.dungeonLevel?'disabled':''}><span>0${i+1} / ${id.toUpperCase()}</span><strong>${stageTitles[id]}</strong><small>${id==='dungeon'?'ปลดล็อกเลเวล '+config.dungeonLevel:`${data[id].length} แผนที่ · ${config.acts[id]} บท${id==='raid'?' · Spawn Deck':''}`}</small></button>`).join('')}</div><div class="scene-actions"><button data-action="party">FIND PARTY</button></div>`
  }
  stages(save:Save){
    const stage=this.stage, progress=save.stageProgress[this.key]
    const loot=this.rewards(save)
    return `<div class="stage-layout"><aside class="stage-list">${data[this.mode].map((m,i)=>{
      const locked=!this.permitted(save,i,1),best=Math.max(0,...Array.from({length:this.acts},(_,a)=>save.stageProgress[m.id+':'+(a+1)]?.stars??0))
      return `<button class="${i===this.map?'active':''}" data-action="map:${i}" ${locked?'disabled':''}><b>${locked?'⌑ ':''}${m.name}</b><small>${best?'★'.repeat(best)+' · CLEAR':m.en}</small></button>`
    }).join('')}</aside><article class="stage-detail"><div class="stage-banner" data-palette="${stage.palette}"><small>${stage.en}</small><h2>${stage.name}</h2><span>Act ${this.act} / ${this.acts} · ศัตรูธาตุ${stage.element}</span></div>
    <div class="stage-data"><div class="tabs">${Array.from({length:this.acts},(_,i)=>`<button class="${this.act===i+1?'active':''}" data-action="act:${i+1}" ${this.permitted(save,this.map,i+1)?'':'disabled'}>${i+1}</button>`).join('')}<span>เวลาดีที่สุด ${progress?Math.floor(progress.time)+'s':'–'}</span></div>
    <div class="tabs"><button class="${this.hard?'':'active'}" data-action="diff:normal">NORMAL</button><button class="${this.hard?'active':''}" data-action="diff:hard">HARD</button></div>
    <div class="loot"><b>รางวัล${loot.first?' · โบนัสเคลียร์ครั้งแรก':''}</b><span>◇ ${loot.gems} Gems</span><span>✦ ${loot.exp} EXP</span><span>⟲ ${loot.rerolls} Rerolls</span><span>⬡ ${loot.shards} ชิ้นส่วน</span></div>
    <div class="scene-actions"><button class="${this.auto?'active':''}" data-action="autoStage">AUTO STAGE</button><button class="gold" data-action="lobby">เลือกด่าน →</button></div></div></article></div>`
  }
  lobby(){
    return `<div class="lobby-layout"><div class="stage-banner" data-palette="${this.stage.palette}"><small>${this.mode.toUpperCase()} · ACT ${this.act}</small><h2>${this.stage.name}</h2><span>${this.hard?'HARD':'NORMAL'} · ${this.deck?'SPAWN DECK':'TEAM SLOTS'}</span></div><section class="lobby-team"><div class="section-line"><b>PLAYERS 1/4</b><button class="${this.friends?'active':''}" data-action="friends">FRIENDS ONLY</button></div><p>♟ คุณ · HOST</p><p>– ช่องว่าง</p><p>– ช่องว่าง</p><p>– ช่องว่าง</p></section></div>
    <div class="scene-actions"><button data-action="party">+ INVITE</button><span class="spacer"></span><button data-action="go:stages">ออก</button><button class="gold" data-action="startLobby" ${this.countdown?'disabled':''}>${this.countdown?'เริ่มใน '+this.countdown+'s':'เริ่มภารกิจ'}</button></div>`
  }
  rewards(save:Save){
    const first=!save.stageProgress[this.key], mult=this.hard?battle.hardLoot:1
    const amount=(key:keyof typeof config.loot)=>Math.ceil(config.loot[key]*mult)+(first?config.first[key]:0)
    return {first,gems:amount('gems'),exp:amount('exp'),rerolls:amount('rerolls'),shards:amount('shards')}
  }
}
