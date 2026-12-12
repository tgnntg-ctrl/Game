import test from 'node:test'
import assert from 'node:assert/strict'
import {banners,odds,summon} from '../src/game/Gacha.ts'
import {migrate,newSave} from '../src/game/save.ts'
test('each rotation matches rarity and unit odds exactly',()=>{
  for(const id of ['standard','secret'] as const)for(let round=0;round<2;round++){
    const o=odds(id,round)
    assert.ok(Math.abs(o.reduce((n,r)=>n+r.pct,0)-100)<1e-8)
    for(const [key,rate] of Object.entries(banners[id].rates))
      assert.ok(Math.abs(o.filter(r=>r.unit.rarity===key).reduce((n,r)=>n+r.pct,0)-rate)<1e-8)
    assert.equal(o.some(row=>row.unit.rarity==='GODLIKE'),false)
  }
})
test('x10 commits cost and copies once; pity triggers once in the batch',()=>{
  const save=newSave()
  save.gems=30_000
  save.pity.secret=995
  const pulls=summon(save,'secret',10,()=>0.1,0)!
  assert.equal(save.gems,20_000)
  assert.equal(pulls.length,10)
  assert.equal(pulls[4].unit.rarity,'Secret')
  assert.equal(pulls.filter(p=>p.unit.rarity==='Secret').length,1)
  assert.equal(save.pity.secretGuaranteeUsed,true)
  assert.equal(save.pity.secret,5)
  save.pity.secret=999
  assert.notEqual(summon(save,'secret',1,()=>0.1,0)![0].unit.rarity,'Secret')
  save.gems=0
  assert.equal(summon(save,'standard',1),undefined)
})
test('save migration supplies new defaults while preserving inventory and currency',()=>{
  const migrated=migrate({version:1,gems:1337,settings:{effects:'Low'},inventory:[{unitId:'kage',copyId:'a',traits:['strong1']}]})
  assert.equal(migrated.version,3)
  assert.equal(migrated.gems,1337)
  assert.equal(migrated.settings.effects,'Low')
  assert.equal(migrated.settings.autoQuality,true)
  assert.equal(migrated.copies[0].traits[0],'strong1')
  assert.equal(migrated.copies[0].unitId,'goku')
})
