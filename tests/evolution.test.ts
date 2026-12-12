import test from 'node:test'
import assert from 'node:assert/strict'
import {evolve,planEvolution} from '../src/game/Evolution.ts'
import {newSave} from '../src/game/save.ts'
import {reroll} from '../src/game/Trait.ts'
test('evolution validates materials before mutating, keeps traits and team placement',()=>{
  const save=newSave()
  save.plainCount.naruto=2
  const copy=reroll(save,'plain:naruto',()=>.5)!
  const before=structuredClone(save)
  assert.equal(evolve(save,copy.copyId),undefined)
  assert.deepEqual(save,before)
  save.shards=3
  assert.ok(planEvolution(save,copy.copyId)?.ready)
  const upgraded=evolve(save,copy.copyId)!
  assert.equal(upgraded.unitId,'naruto-kcm')
  assert.deepEqual(upgraded.traits,copy.traits)
  assert.equal(save.team[0],copy.copyId)
  assert.equal(save.plainCount.naruto,0)
  assert.ok(save.index.includes('naruto-kcm'))
})
