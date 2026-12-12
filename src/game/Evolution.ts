import data from '../data/evolutions.json' with {type:'json'}
import {newCopyId,discover,owned,plainKey,type Copy,type Save} from './save.ts'
export const evolutions=data
export function planEvolution(save:Save,key:string){
  const source=owned(save).find(c=>c.copyId===key),rule=evolutions.find(r=>r.fromUnitId===source?.unitId)
  if(!source||!rule)return
  const available=(save.plainCount[rule.fromUnitId]??0)+Number(!key.startsWith('plain:'))
  return {source,rule,available,ready:available>=rule.copies&&save.shards>=rule.shards&&save.gems>=rule.gems}
}
export function evolve(save:Save,key:string):Copy|undefined{
  const plan=planEvolution(save,key)
  if(!plan?.ready)return
  const {source,rule}=plan
  const plain=key.startsWith('plain:'), base=plainKey(rule.fromUnitId)
  save.gems-=rule.gems;save.shards-=rule.shards
  save.plainCount[rule.fromUnitId]-=rule.copies-Number(!plain)
  const prev=save.copies.find(c=>c.copyId===key)
  const upgraded:Copy={copyId:prev?.copyId??newCopyId(),unitId:rule.toUnitId,traits:[...source.traits],evoStage:rule.stage,shiny:source.shiny}
  const index=save.team.indexOf(key)
  if(prev)Object.assign(prev,upgraded)
  else save.copies.push(upgraded)
  if(index>=0)save.team[index]=upgraded.copyId
  if(!save.plainCount[rule.fromUnitId])save.team=save.team.map(k=>k===base?null:k)
  discover(save,rule.toUnitId)
  return upgraded
}
