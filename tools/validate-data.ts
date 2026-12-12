import assert from 'node:assert/strict'
import {readFileSync,readdirSync} from 'node:fs'
import {units} from '../src/data/index.ts'
import {shapes} from '../src/game/AttackShapes.ts'
import {abilities} from '../src/game/AbilityRunner.ts'
import {evolutions} from '../src/game/Evolution.ts'
import {passives} from '../src/game/passives.ts'
import {traits} from '../src/game/Trait.ts'
import {banners,odds,type BannerId} from '../src/game/Gacha.ts'
import {newSave} from '../src/game/save.ts'
for(const f of readdirSync('src/data').filter(x=>x.endsWith('.json')))JSON.parse(readFileSync('src/data/'+f,'utf8'))
const keys=new Set(units.map(u=>u.id))
assert.equal(keys.size,units.length,'duplicate unit id')
const signatures=JSON.parse(readFileSync('public/assets/fx/signatures.json','utf8')).rows
const effects=Object.values(JSON.parse(readFileSync('public/assets/fx/atlas.json','utf8')))[0] as {rows:Record<string,number>}
const hasFx=(id:string)=>Object.hasOwn(signatures,id)||Object.hasOwn(effects.rows,id)
const companions=JSON.parse(readFileSync('public/assets/sprites/companions.json','utf8'))
const atlas=JSON.parse(readFileSync('public/assets/sprites/atlas.json','utf8'))
for(const u of units){
  assert.ok(shapes.includes(u.attackShape)&&(!u.forms||u.forms.every(s=>shapes.includes(s))),u.id+' shape')
  assert.ok(u.range>0&&u.damage>0&&u.cooldown>0&&u.cost>0,u.id+' stats')
  if(u.companion){
    const sheet=companions[u.companion.spriteId]
    assert.deepEqual(Object.keys(sheet).sort(),['attack','idle','skill'])
    assert.ok(hasFx(u.companion.effect)&&u.companion.damageRatio>0&&u.companion.cooldown>0&&u.companion.range>0&&u.companion.splash>0)
    for(const state of Object.values(sheet) as {image:string;frameWidth:number;frameHeight:number;count:number}[]){
      const png=readFileSync('public/assets/sprites/'+state.image)
      assert.equal(png.readUInt32BE(16),state.frameWidth*state.count)
      assert.equal(png.readUInt32BE(20),state.frameHeight)
    }
  }
  assert.ok(!u.attackFx||hasFx(u.attackFx),u.id+' attack effect')
  assert.ok(!u.abilityId||abilities.some(a=>a.id===u.abilityId),u.id+' ability')
  assert.ok((u.passiveIds??[]).every(id=>passives.some(p=>p.id===id)),u.id+' passive')
  const states=atlas[u.id]
  assert.deepEqual(Object.keys(states).sort(),['attack','idle','skill'])
  for(const [state,count] of Object.entries({idle:2,attack:3,skill:3})){
    const sheet=states[state], png=readFileSync('public/assets/sprites/'+sheet.image)
    assert.equal(sheet.count,count)
    assert.equal(png.readUInt32BE(16),count*sheet.frameWidth)
    assert.equal(png.readUInt32BE(20),sheet.frameHeight)
  }
}
assert.ok(Object.keys(newSave().plainCount).every(id=>keys.has(id)))
for(const evo of evolutions){
  assert.ok(keys.has(evo.fromUnitId)&&keys.has(evo.toUnitId)&&evo.copies>=1)
  assert.equal(units.find(u=>u.id===evo.toUnitId)?.rarity,'GODLIKE')
}
for(const [id,b] of Object.entries(banners)){
  for(const secret of b.secrets)assert.equal(units.find(u=>u.id===secret)?.rarity,'Secret')
  for(const featured of b.featured)assert.ok(Object.keys(featured).every(id=>keys.has(id)))
  for(let r=0;r<Math.max(b.secrets.length,b.featured.length);r++){
    const rows=odds(id as BannerId,r)
    assert.ok(rows.every(row=>row.pct>0))
    assert.ok(Math.abs(rows.reduce((n,row)=>n+row.pct,0)-100)<1e-8)
  }
}
for(const ability of abilities){
  assert.ok(hasFx(ability.fx),ability.id+' signature effect')
  assert.ok(ability.timeline.every((e,i)=>e.t>=0&&e.t<=ability.duration&&(!i||e.t>=ability.timeline[i-1].t)))
}
assert.ok(Math.abs(traits.reduce((n,t)=>n+t.weight,0)-100)<1e-8)
console.log('Validated '+units.length+' units, their sprite sheets, banner odds, traits, ability timelines and evolution references.')
