import type {Point} from './AttackShapes.ts'
export type Facing={heading:number;facing:1|-1}
export function faceTarget(unit:Point&Facing,target:Point){
  const dx=target.x-unit.x,dy=target.y-unit.y
  if(Math.hypot(dx,dy)<.01)return
  unit.heading=Math.atan2(dy,dx)
  if(Math.abs(dx)>2)unit.facing=dx<0?-1:1
}
