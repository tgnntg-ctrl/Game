import {faceTarget} from './facing.ts'
import data from '../data/abilities.json' with {type:'json'}
import {distance,getTargetsInShape,type Geometry,type Point} from './AttackShapes.ts'
import {stats,type Battle,type Enemy,type Tower} from './engine.ts'
export const abilities=data
type Ability=typeof abilities[number]
export type Cast={def:Ability;tower:Tower;elapsed:number;cursor:number;center:Point}
export class AbilityRunner {
  cast?:Cast
  frozenUntil=0
  vulnerable=0
  queued=new Map<Enemy,{damage:number;tower:Tower}>()
  get(game:Battle,tower:Tower){return abilities.find(a=>a.id===tower.def.abilityId)}
  start(game:Battle,tower:Tower){
    const def=this.get(game,tower)
    if(!def||tower.skill>0||this.cast)return false
    tower.skill=def.cooldown
    const target=game.aim(tower,stats(tower.def,tower.level,tower.traits),tower.target).aim
    if(target)faceTarget(tower,target)
    const fallback={x:tower.x+Math.cos(tower.heading)*480,y:tower.y+Math.sin(tower.heading)*480}
    this.cast={def,tower,elapsed:0,cursor:0,center:target?{x:target.x,y:target.y}:def.timeline.some(event=>event.do==='beam')?fallback:tower}
    this.advance(game,0)
    return true
  }
  freeze(game:Battle){return game.time<this.frozenUntil}
  advance(game:Battle,dt:number){
    const cast=this.cast
    if(!cast)return
    cast.elapsed+=dt
    while(cast.cursor<cast.def.timeline.length&&cast.def.timeline[cast.cursor].t<=cast.elapsed+1e-8){
      const event=cast.def.timeline[cast.cursor++]
      this.event(game,cast,event.do,event.value)
    }
    if(cast.elapsed+1e-8>=cast.def.duration){
      this.cast=undefined;this.vulnerable=0;this.frozenUntil=0
      for(const [enemy,entry] of this.queued)game.hit(entry.tower,enemy,entry.damage,'#ff995c',true,true)
      this.queued.clear()
    }
  }
  private event(game:Battle,cast:Cast,kind:string,value:number){
    const {tower,def,center}=cast
    const active=game.enemies.filter(e=>e.hp>0)
    const damage=stats(tower.def,tower.level,tower.traits).damage
    if(kind==='freeze')this.frozenUntil=game.time+value
    if(kind==='vulnerable')this.vulnerable=value
    if(kind==='slow')for(const e of active){e.slow=value;e.slowUntil=game.time+def.duration}
    if(kind==='pull')for(const e of active){if(distance(e,center)<160){const forward=(center as Enemy).progress??active.reduce((v,p)=>distance(p,center)<distance(v,center)?p:v,e).progress;e.progress+=Math.sign(forward-e.progress)*Math.min(Math.abs(forward-e.progress),value);Object.assign(e,game.route.at(e.progress))}}
    if(kind==='buff')for(const t of game.towers){if(distance(t,tower)<190){t.buff=value;t.buffUntil=game.time+def.duration}}
    if(kind==='summon')for(let i=0;i<value;i++){
      game.shadows.push({tower,x:tower.x+(i-1)*32,y:tower.y-23,until:game.time+def.duration,timer:0})
    }
    const g:Geometry=kind==='beam'?{shape:'line',range:960,width:87}:kind==='chain'?{shape:'multi',range:310,count:value}:kind==='blast'?{shape:'circleTarget',range:300,splash:98}:{shape:'circleSelf',range:kind==='execute'?250:140}
    const origin=kind==='beam'&&tower.def.companion?{x:tower.x-tower.facing*27,y:tower.y-15}:tower
    const aim={...center,progress:0,hp:0,max:0,speed:0,kind:'normal' as const}
    const hits=['blast','beam','chain','execute'].includes(kind)?getTargetsInShape(origin,aim,g,[...active].sort((a,b)=>distance(a,center)-distance(b,center))):[]
    for(const e of hits){
      const amount=kind==='execute'?(e.kind!=='boss'&&e.hp/e.max<=value?e.hp:damage*1.7):damage*(kind==='chain'?1.3:value)
      game.hit(tower,e,amount,'#ffab70',true)
    }
    if(['rune','blast','beam','chain','execute','slow','pull','buff','summon'].includes(kind)&&game.strikes.length<80)
      game.strikes.push({origin,aim:center,g,hits,color:tower.def.color,element:tower.def.element,fx:def.fx??({rune:'rune',blast:'fire',beam:'beam',chain:'lightning',execute:'slash',slow:'ice',pull:'mist',buff:'aura',summon:'portal'} as Record<string,string>)[kind],duration:.62,life:.62})
  }
}
