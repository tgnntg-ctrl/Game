import retired from '../data/roster-migration.json' with {type:'json'}
import profile from '../data/profile.json' with {type:'json'}
export const SAVE_KEY='kitsune-guard-save'
export type Copy={unitId:string;copyId:string;traits:string[];shiny?:boolean;evoStage?:number}
export type Settings={effects:string; autoQuality:boolean;reduceFlashing:boolean;reduceShake:boolean;sound:boolean;quickSummon:boolean;summonFilters:string[];instantTrait:boolean;traitFilters:string[];quickPlacement:boolean}
export type Save={
  version:number;gems:number;rerolls:number;shards:number;exp:number;
  copies:Copy[];plainCount:Record<string,number>;team:(string|null)[];index:string[];indexNew:number;
  pity:{secret:number;secretGuaranteeUsed:boolean;secretObtained:boolean};settings:Settings;
  stageProgress:Record<string,{stars:number;time:number}>;claims:string[]
}
export function newCopyId(){
  return Array.from(crypto.getRandomValues(new Uint8Array(16)),byte=>byte.toString(16).padStart(2,'0')).join('')
}
export const plainKey=(id:string)=>'plain:'+id
export function newSave():Save{
  return {
    version:3,gems:profile.gems,rerolls:profile.rerolls,shards:profile.shards,exp:0,copies:[],
    plainCount:Object.fromEntries(profile.starter.map(id=>[id,1])),team:[...profile.starter.map(plainKey),...Array(6).fill(null)].slice(0,6),
    index:[...profile.starter],indexNew:0,pity:{secret:0,secretGuaranteeUsed:false,secretObtained:false},
    settings:{effects:profile.effects,autoQuality:profile.autoQuality,reduceFlashing:false,reduceShake:false,sound:profile.sound,quickSummon:false,summonFilters:[],instantTrait:false,traitFilters:['Legendary','Mythic'],quickPlacement:profile.quickPlacement},
    stageProgress:{},claims:[]
  }
}
export function migrate(raw:unknown):Save{
  const base=newSave()
  if(!raw||typeof raw!=='object')return base
  const p=raw as Partial<Save>&{inventory?:Copy[]}
  const migrated={...base,...p,version:3,copies:p.copies??p.inventory??base.copies,
    team:[...(p.team??base.team),...Array(6).fill(null)].slice(0,6),settings:{...base.settings,...p.settings},pity:{...base.pity,...p.pity}}
  if((p.version??0)>=3)return migrated
  const replacements:Record<string,string>=retired
  const convert=(id:string)=>replacements[id]??id
  migrated.copies=migrated.copies.map(c=>({...c,unitId:convert(c.unitId)}))
  migrated.plainCount={}
  for(const [id,count] of Object.entries(p.plainCount??base.plainCount)){
    const replacement=convert(id)
    migrated.plainCount[replacement]=(migrated.plainCount[replacement]??0)+count
  }
  const equipped=new Set<string>()
  migrated.team=migrated.team.map(key=>{
    if(!key)return null
    const next=key.startsWith('plain:')?plainKey(convert(key.slice(6))):key
    if(equipped.has(next))return null
    equipped.add(next)
    return next
  })
  migrated.index=Array.from(new Set(migrated.index.map(convert)))
  return migrated
}
export function load(){
  try{return migrate(JSON.parse(localStorage.getItem(SAVE_KEY)??'null'))}
  catch{return newSave()}
}
export function persist(save:Save){try{localStorage.setItem(SAVE_KEY,JSON.stringify(save))}catch{/* Storage may be disabled. */}}
export function discover(save:Save,id:string){
  if(save.index.includes(id))return false
  save.index.push(id);save.indexNew++
  return true
}
export const level=(save:Save)=>1+Math.floor(save.exp/profile.levelExp)
export const levelProgress=(save:Save)=>save.exp%profile.levelExp/profile.levelExp
export function owned(save:Save): (Copy & {quantity:number})[]{
  return [
    ...Object.entries(save.plainCount).filter(([,n])=>n>0).map(([unitId,quantity])=>({unitId,copyId:plainKey(unitId),traits:[],quantity})),
    ...save.copies.map(c=>({...c,quantity:1}))
  ]
}
