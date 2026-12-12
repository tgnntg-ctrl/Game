import data from '../data/banners.json' with {type:'json'}
import {units,type Unit} from '../data/index.ts'
import {newCopyId,discover,type Save} from './save.ts'
type Banner={cost:number;rotationMinutes:number;rates:Record<string,number>;featured:Record<string,number>[];secrets:string[];pity:number;shiny:number;once?:boolean}
export type BannerId=keyof typeof data
export const banners=data as unknown as Record<BannerId,Banner>
export const rotation=(id:BannerId,now=Date.now())=>Math.floor(now/(banners[id].rotationMinutes*60_000))
export const remaining=(id:BannerId,now=Date.now())=>banners[id].rotationMinutes*60_000-now%(banners[id].rotationMinutes*60_000)
export function odds(id:BannerId,round=rotation(id)){
  const b=banners[id], featured=b.featured[round%b.featured.length]
  return Object.entries(b.rates).reverse().flatMap(([rarity,pct])=>{
    const pool=rarity==='Secret'?units.filter(u=>u.id===b.secrets[round%b.secrets.length]):units.filter(u=>u.rarity===rarity)
    const reserved=pool.reduce((n,u)=>n+(featured[u.id]??0),0)
    const fallback=pool.filter(u=>featured[u.id]===undefined).length
    return pool.map(u=>({unit:u,pct:pct*(featured[u.id]??(1-reserved)/fallback),featured:featured[u.id]!==undefined}))
  })
}
export function weighted<T>(entries:T[], weight:(v:T)=>number,rng:()=>number):T{
  let roll=rng()*entries.reduce((n,e)=>n+weight(e),0)
  for(const entry of entries){
    roll-=weight(entry)
    if(roll<0)return entry
  }
  return entries.at(-1)!
}
export type Pull={unit:Unit;fresh:boolean;shiny:boolean;quantity:number}
export function summon(save:Save,id:BannerId,count:1|10,rng=Math.random,round=rotation(id)):Pull[]|undefined{
  const b=banners[id],cost=count*b.cost
  if(save.gems<cost)return
  const rows=odds(id,round),secret=rows.find(r=>r.unit.rarity==='Secret')!
  const pulls:Pull[]=[]
  save.gems-=cost
  for(let i=0;i<count;i++){
    if(b.pity)save.pity.secret++
    const force=b.pity>0&&save.pity.secret>=b.pity&&(!b.once||(!save.pity.secretGuaranteeUsed&&!save.pity.secretObtained))
    const rarity=force?'Secret':weighted(Object.keys(b.rates),r=>b.rates[r],rng)
    const unit=rarity==='Secret'?secret.unit:weighted(rows.filter(r=>r.unit.rarity===rarity),r=>r.pct,rng).unit
    if(force)save.pity.secretGuaranteeUsed=true
    if(b.pity&&rarity==='Secret'){save.pity.secretObtained=true;save.pity.secret=0}
    const shiny=rarity==='Secret'&&b.shiny>0&&rng()<b.shiny
    const fresh=discover(save,unit.id)
    if(shiny)save.copies.push({unitId:unit.id,copyId:newCopyId(),traits:[],shiny:true})
    else save.plainCount[unit.id]=(save.plainCount[unit.id]??0)+1
    pulls.push({unit,fresh,shiny,quantity:save.plainCount[unit.id]??1})
  }
  return pulls
}
