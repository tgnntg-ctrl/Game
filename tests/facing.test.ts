import test from 'node:test'
import assert from 'node:assert/strict'
import {Battle,type Enemy} from '../src/game/engine.ts'
import {units} from '../src/data/index.ts'

const yuta=units.find(u=>u.id==='yuta')!
const target=(x:number,y:number,progress=1):Enemy=>({x,y,progress,hp:1000,max:1000,speed:0,kind:'normal'})

test('tower follows its target during cooldown and keeps its last facing without enemies',()=>{
  const b=new Battle(), t=b.enroll({key:'yuta',def:yuta},{x:430,y:130})!
  b.enemies=[target(t.x-40,t.y)]
  b.attack(t,1/60)
  assert.equal(t.facing,-1)
  b.attack(t,.25)
  assert.equal(t.pose,0)
  assert.equal(t.facing,-1)
  b.enemies=[target(t.x+42,t.y)]
  b.attack(t,.02)
  assert.equal(t.facing,1)
  assert.ok(t.timer>0)
  b.enemies=[target(t.x+.2,t.y-32)]
  b.attack(t,.04)
  assert.equal(t.facing,1)
  b.enemies=[target(t.x-40,t.y)]
  b.attack(t,.02)
  b.enemies=[]
  b.attack(t,.3)
  assert.equal(t.facing,-1)
})

test('Rika hits independently, including targets outside Yuta range, and respects her cooldown',()=>{
  const b=new Battle(), t=b.enroll({key:'yuta',def:yuta},{x:430,y:130})!
  const a=target(t.x-136,t.y), adjacent=target(t.x-139,t.y+14,0)
  b.enemies=[a,adjacent]
  b.attack(t,1/60)
  assert.equal(t.hits,0)
  b.companionAttack(t,1/60)
  assert.equal(t.companionFacing,-1)
  assert.ok(t.abilityDone>0)
  assert.ok(a.hp<1000&&adjacent.hp<1000)
  assert.equal(b.strikes.at(-1)?.fx,'rika-claw')
  const hp=a.hp
  b.companionAttack(t,.5)
  assert.equal(a.hp,hp)
})
