import data from '../data/traits.json' with {type:'json'}
import {weighted} from './Gacha.ts'
import {newCopyId,type Copy,type Save} from './save.ts'
export const traits=data.traits
export const rerollShop=data.shop
export function rollTraits(rng=Math.random){
  const first=weighted(traits,t=>t.weight,rng)
  if(rng()>=data.secondChance)return [first.id]
  return [first.id,weighted(traits.filter(t=>t.id!==first.id&&t.rarity!=='Mythic'),t=>t.weight,rng).id]
}
export function mods(ids:string[]=[]){
  const result:Record<string,number>={}
  for(const id of ids)for(const [key,value] of Object.entries(traits.find(t=>t.id===id)?.buff??{})){
    if(typeof value==='number')result[key]=(result[key]??0)+value
  }
  return result
}
export function reroll(save:Save,key:string,rng=Math.random):Copy|undefined{
  if(save.rerolls<=0)return
  let copy=save.copies.find(c=>c.copyId===key)
  if(!copy){
    const unitId=key.slice(6)
    if(!key.startsWith('plain:')||!(save.plainCount[unitId]>0))return
    save.plainCount[unitId]--
    copy={unitId,copyId:newCopyId(),traits:[]}
    save.copies.push(copy)
    const slot=save.team.indexOf(key)
    if(slot>=0)save.team[slot]=copy.copyId
  }
  save.rerolls--
  copy.traits=rollTraits(rng)
  return copy
}
const labels:Record<string,string>={damage:'ดาเมจ',cooldown:'คูลดาวน์',range:'ระยะ',crit:'โอกาสคริ',critPower:'ตัวคูณคริ',farmCash:'เงินจากฟาร์ม',killCash:'เงินเมื่อกำจัด',placementDamage:'ดาเมจต่อสิทธิ์วาง',dot:'ดาเมจต่อเนื่อง',limit:'จำกัดวาง'}
export function describe(buff:Record<string,number|undefined>){
  return Object.entries(buff).filter(([,v])=>v!==undefined).map(([k,v])=>k==='limit'?labels[k]+' '+v+' ตัว':labels[k]+' '+(v!>0?'+':'')+Math.round(v!*100)+'%').join(' · ')
}
