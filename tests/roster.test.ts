import test from 'node:test'
import assert from 'node:assert/strict'
import {units} from '../src/data/index.ts'
import {odds} from '../src/game/Gacha.ts'
import {migrate,newSave,owned} from '../src/game/save.ts'
import {evolutions} from '../src/game/Evolution.ts'

test('anime roster is playable through starter slots, both banners and evolution',()=>{
  assert.equal(units.filter(u=>u.rarity!=='GODLIKE').length,32)
  assert.equal(evolutions.length,6)
  assert.ok(units.every(u=>u.series))
  assert.equal(newSave().team.filter(Boolean).length,6)
  for(const banner of ['standard','secret'] as const)
    for(let rotation=0;rotation<6;rotation++){
      const items=odds(banner,rotation)
      assert.ok(Math.abs(items.reduce((sum,r)=>sum+r.pct,0)-100)<1e-9)
      assert.ok(items.every(item=>item.unit.rarity!=='GODLIKE'))
    }
})
test('old copies and equipment migrate with traits, counts and Naruto intact',()=>{
  const upgraded=migrate({version:2,gems:777,plainCount:{kage:3,naruto:1,hotaru:2},
    copies:[{unitId:'kage-eclipse',copyId:'founder',traits:['echo'],shiny:true}],
    team:['plain:kage','plain:naruto','founder','plain:hotaru'],index:['kage','naruto','kage-eclipse']})
  assert.equal(upgraded.gems,777)
  assert.deepEqual(upgraded.team.slice(0,4),['plain:goku','plain:naruto','founder','plain:rengoku'])
  assert.equal(upgraded.plainCount.goku,3)
  assert.equal(upgraded.plainCount.naruto,1)
  assert.equal(upgraded.copies[0].unitId,'goku-ui')
  assert.deepEqual(upgraded.copies[0].traits,['echo'])
  assert.ok(owned(upgraded).every(copy=>units.some(u=>u.id===copy.unitId)))
  assert.deepEqual(migrate(upgraded),upgraded)
})
