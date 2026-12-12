import test from 'node:test'
import assert from 'node:assert/strict'
import {reroll,rollTraits,traits} from '../src/game/Trait.ts'
import {newSave} from '../src/game/save.ts'
test('trait rarity weights match rates and the second trait cannot be Mythic or repeat',()=>{
  const rates={Common:50,Epic:35,Legendary:14,Mythic:1}
  for(const [rarity,rate] of Object.entries(rates))assert.ok(Math.abs(traits.filter(r=>r.rarity===rarity).reduce((n,t)=>n+t.weight,0)-rate)<1e-8)
  for(let i=0;i<100;i++){
    const rs=[i/100,0,.999999]
    const [first,second]=rollTraits(()=>rs.shift()!)
    assert.notEqual(first,second)
    assert.notEqual(traits.find(t=>t.id===second)?.rarity,'Mythic')
  }
  assert.equal(rollTraits(()=>.5).length,1)
})
test('reroll splits one equipped plain copy, and subsequent rolls overwrite it',()=>{
  const save=newSave()
  save.plainCount.naruto=2
  const starting=save.rerolls
  const copy=reroll(save,'plain:naruto',()=>.5)!
  assert.equal(save.plainCount.naruto,1)
  assert.equal(save.team[0],copy.copyId)
  assert.equal(reroll(save,copy.copyId,()=>.75)?.copyId,copy.copyId)
  assert.equal(save.copies.length,1)
  assert.equal(save.rerolls,starting-2)
})
