import battle from './battle.json' with {type:'json'}
import data from './units.json' with {type:'json'}
import type { Shape, Geometry } from '../game/AttackShapes.ts'
export {battle}
export type Unit = Omit<Geometry,'shape'> & {id:string;name:string;role:string;series?:string;rarity:string;element:string;color:string;cost:number;damage:number;cooldown:number;attackShape:Shape; forms?:Shape[]; attackNames?:string[]; attackFx?:string; style?:'shadow-clone'; abilityId?:string;passiveIds?:string[]; companion?:{spriteId:string;damageRatio:number;cooldown:number;range:number;splash:number;effect:string}}
export const units = data as Unit[]
export const shapeNames: Record<Shape,string> = {single:'◎ เป้าเดียว',cone:'◔ กรวย',circleTarget:'◉ ระเบิดรอบเป้า',circleSelf:'⊙ วงรอบตัว',line:'➝ เส้นทะลุ',multi:'✦ หลายเป้า'}

export const attackName=(unit:Unit,level=1)=>unit.attackNames?.[level-1]
