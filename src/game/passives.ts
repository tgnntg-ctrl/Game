import data from '../data/passives.json' with {type:'json'}
import type {Tower} from './engine.ts'
export const passives=data
export function passive(t:Tower,id:string){
  return t.def.passiveIds?.includes(id)?(passives.find(p=>p.id===id)?.value??0):0
}
