import test from 'node:test'
import assert from 'node:assert/strict'
import {Battle} from '../src/game/engine.ts'
import {units} from '../src/data/index.ts'
test('time stop freezes movement only during the timeline and uses simulation time',()=>{
  const b=new Battle()
  const t=b.enroll({key:'dio',def:units.find(unit=>unit.id==='dio')!},{x:430,y:130})!
  b.start();b.tick(1/60)
  assert.ok(b.ability.start(b,t))
  for(let i=0;i<24;i++)b.tick(1/60)
  assert.ok(b.ability.freeze(b))
  const p=b.enemies[0].progress
  for(let i=0;i<60;i++)b.tick(1/60)
  assert.equal(b.enemies[0].progress,p)
  for(let i=0;i<260;i++)b.tick(1/60)
  assert.equal(b.ability.cast,undefined)
  assert.ok(b.enemies[0].progress>p)
  assert.ok(t.skill>0)
})
