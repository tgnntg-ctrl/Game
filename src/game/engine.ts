import {faceTarget,type Facing} from './facing.ts'
import enemies from '../data/enemies.json' with {type:'json'}
import {mods} from './Trait.ts'
import {AbilityRunner} from './AbilityRunner.ts'
import {passive} from './passives.ts'
import {battle as cfg, type Unit} from '../data/index.ts'
import {distance,getTargetsInShape,type Geometry,type Point} from './AttackShapes.ts'
export type Enemy=Point & {progress:number; hp:number; max:number; speed:number; kind:keyof typeof enemies; slow?:number; slowUntil?:number; curseUntil?:number; burnUntil?:number; burn?:number; burner?:Tower}
export type Entry={key:string;def:Unit; traits?:string[];shiny?:boolean}
export type Tower=Entry & Point & Facing & {level:number;timer:number;spent:number;pose:number;skill:number;damageDone:number;abilityDone:number; auto:boolean; autoAbility:boolean;target:number;hits:number;companionTimer:number;companionPose:number;companionFacing:1|-1;buff?:number;buffUntil?:number}
export type Projectile=Point & {tower:Tower;enemy:Enemy;damage:number;color:string;speed:number}
export type Strike={origin:Point; aim:Point;hits:Point[];g:Geometry; color:string;life:number;element:string;fx?:string;duration:number;echoUnitId?:string}
export const path=cfg.path
export function makeRoute(points:Point[]){
  const lengths=points.slice(1).map((p,i)=>distance(points[i],p))
  const length=lengths.reduce((a,b)=>a+b,0)
  function at(progress:number):Point {
    for(const [i,segment] of lengths.entries()){
      if(progress<=segment){const a=points[i],b=points[i+1],t=progress/segment;return {x:a.x+(b.x-a.x)*t,y:a.y+(b.y-a.y)*t}}
      progress-=segment
    }
    return points.at(-1)!
  }
  function roadDistance(p:Point){
    return Math.min(...lengths.map((l,i)=>{
      const a=points[i],b=points[i+1],t=Math.min(1,Math.max(0,((p.x-a.x)*(b.x-a.x)+(p.y-a.y)*(b.y-a.y))/(l*l)))
      return distance(p,{x:a.x+(b.x-a.x)*t,y:a.y+(b.y-a.y)*t})
    }))
  }
  return {points,length,at,roadDistance}
}
export const defaultRoute=makeRoute(path)
export function stats(u:Unit,level:number,_traits:string[]=[]){
  const lv=level-1, m=mods(_traits), factor=(1+.085*lv)*(1+(m.range??0))
  return {shape:u.forms?.[lv]??u.attackShape,damage:u.damage*(1+.39*lv)*(1+(m.damage??0)+(m.placementDamage??0)*(m.limit??5)), range:u.range*factor,cooldown:Math.max(cfg.minCooldown,u.cooldown*(1-.036*lv)*(1+(m.cooldown??0))), splash:(u.splash??42)*factor,width:(u.width??24)*factor,angle:u.angle??1.55,count:(u.count??3)+Math.floor(lv/2),crit:Math.min(1,cfg.crit+(m.crit??0)),critPower:cfg.critPower+(m.critPower??0)}
}
export const maxLevel=(u:Unit)=>u.rarity==='GODLIKE'?cfg.godMax:cfg.normalMax
export const upgradeCost=(t:Tower)=> Math.round(t.def.cost*(.75+.52*t.level))
export const targetModes=['FIRST','LAST','STRONG','CLOSE','WEAK']
export class Battle {
  cash=cfg.cash
  life=cfg.life
  wave=0
  time=0
  elapsed=0
  queue=0
  spawn=0
  rest=2
  speed=1
  autoStart=true
  autoSkip=false
  result:''|'win'|'loss'=''
  towers:Tower[]=[]
  enemies:Enemy[]=[]
  strikes:Strike[]=[]
  projectiles:Projectile[]=[]
  ability=new AbilityRunner()
  shadows:(Point & {tower:Tower;until:number;timer:number})[]=[]
  numbers:{x:number;y:number;text:string;color:string;life:number}[]=[]
  hard:boolean
  waves:number
  enemyElement:string
  route:ReturnType<typeof makeRoute>
  constructor(hard=false,waves=cfg.waves,enemyElement='ไฟ',route=defaultRoute){this.hard=hard;this.waves=waves;this.enemyElement=enemyElement;this.route=route}
  enroll(e:Entry,p:Point){
    if(this.invalid(e,p)) return
    this.cash-=e.def.cost
    const tower={...e,...p,level:1,timer:0,spent:e.def.cost,pose:0,skill:0,damageDone:0,abilityDone:0,auto:false,autoAbility:false,target:0,hits:0,heading:0,facing:1 as 1|-1,companionTimer:0,companionPose:0,companionFacing:1 as 1|-1}
    this.towers.push(tower)
    return tower
  }
  invalid(e:Entry,p:Point){
    if(p.x<15||p.x>cfg.width-15||p.y<16||p.y>cfg.height-14) return 'อยู่นอกสนาม'
    if(this.route.roadDistance(p)<cfg.road) return 'วางบนทางเดินไม่ได้'
    if(this.towers.some(t=>distance(t,p)<cfg.spacing)) return 'ใกล้ยูนิตอื่นเกินไป'
    if(this.cash<e.def.cost) return 'เงินไม่พอ'
    if(this.towers.filter(t=>t.key===e.key).length>=(mods(e.traits).limit??5)) return 'วางครบจำนวนแล้ว'
    return ''
  }
  upgrade(t:Tower){
    const cost=upgradeCost(t)
    if(t.level>=maxLevel(t.def)||this.cash<cost) return false
    this.cash-=cost;t.spent+=cost;t.level++
    return true
  }
  sell(t:Tower){this.cash+=Math.floor(t.spent*cfg.sell);this.towers=this.towers.filter(u=>u!==t)}
  start(){
    if(this.result||this.wave>=this.waves||this.queue||this.rest<0) return
    this.wave++;this.elapsed=0;this.rest=-1
    this.queue=Math.ceil((6+this.wave*2)*(this.hard?cfg.hardCount:1))
    this.spawn=0
  }
  next(){
    if(!this.autoSkip||this.wave>=this.waves||this.queue||this.elapsed<14||this.rest>=0) return
    this.cash+=65;this.rest=0
    this.start()
  }
  private priority(enemy:Enemy,origin:Point,mode:number){
    switch(mode){
      case 1:return enemy.progress
      case 2:return -enemy.hp
      case 3:return distance(enemy,origin)
      case 4:return enemy.hp
      default:return -enemy.progress
    }
  }
  private track(origin:Point,range:number,mode:number){
    let target:Enemy|undefined, best=Infinity
    for(const enemy of this.enemies){
      if(enemy.hp<=0||distance(enemy,origin)>range)continue
      const priority=this.priority(enemy,origin,mode)
      if(priority<best){target=enemy;best=priority}
    }
    return target
  }
  aim(origin:Point,g:Geometry,mode=0){
    const ordered=this.enemies.filter(e=>e.hp>0).sort((a,b)=>this.priority(a,origin,mode)-this.priority(b,origin,mode))
    const reachable=ordered.filter(e=>distance(e,origin)<=g.range)
    return {ordered,reachable,aim:reachable[0]}
  }
  hit(t:Tower,e:Enemy,amount:number,color:string,ability=false,released=false){
    if(e.hp<=0) return
    if(!released&&this.ability.freeze(this)){
      amount*=1+this.ability.vulnerable
      if(this.ability.cast?.def.damageMode==='accumulate'){
        const queued=this.ability.queued.get(e)
        this.ability.queued.set(e,{tower:t,damage:(queued?.damage??0)+amount})
        return
      }
    }
    const applied=Math.min(e.hp,amount)
    e.hp-=amount
    if(ability)t.abilityDone+=applied;else t.damageDone+=applied
    if(amount>=1&&this.numbers.length<56)this.numbers.push({x:e.x,y:e.y-19,text:Math.round(amount).toString(),color,life:.54})
    if(e.hp<=0){
      const reward=enemies[e.kind].reward
      this.cash+=Math.round(reward*(1+passive(t,'bounty')+(mods(t.traits).killCash??0)))
      t.skill=Math.max(0,t.skill-passive(t,'renew'))
    }
  }
  tick(dt:number){
    if(this.result)return
    this.time+=dt; this.elapsed+=dt
    this.ability.advance(this,dt)
    if(this.rest>=0){
      this.rest=Math.max(0,this.rest-dt)
      if(this.rest===0&&this.autoStart)this.start()
    }
    if(!this.ability.freeze(this)&&this.queue>0&&(this.spawn-=dt)<=0){
      const kind=this.queue===1&&this.wave%5===0?'boss':this.queue%7===0?'tank':this.queue%4===0?'fast':'normal'
      const max=(50+this.wave*20)*enemies[kind].hp*(this.hard?cfg.hardHp:1)
      this.enemies.push({...this.route.at(0),progress:0,hp:max,max,speed:enemies[kind].speed,kind})
      this.spawn=Math.max(.36,.79-this.wave*.025)
      this.queue--
    }
    this.move(this.ability.freeze(this)?0:dt)
    this.advanceProjectiles(dt)
    this.towers.forEach(t=>{
      t.skill=Math.max(0,t.skill-dt)
      const ability=this.ability.get(this,t)
      if(ability&&t.autoAbility&&!t.skill&&this.aim(t,stats(t.def,t.level,t.traits),t.target).reachable.length>=ability.minEnemies)this.ability.start(this,t)
      this.attack(t,dt)
      this.companionAttack(t,dt)
    })
    this.shadows=this.shadows.filter(s=>s.until>this.time)
    for(const s of this.shadows){
      s.timer-=dt
      const target=this.aim(s,{shape:'single',range:150}).aim
      if(s.timer<=0&&target){this.hit(s.tower,target,s.tower.def.damage*.75,'#c99aff',true);s.timer=.55}
    }
    this.enemies=this.enemies.filter(e=>e.hp>0)
    this.strikes=this.strikes.filter(f=>(f.life-=dt)>0)
    this.numbers=this.numbers.filter(n=>(n.life-=dt)>0)
    this.next()
    if(this.life<=0)this.result='loss'
    else if(this.wave&&this.rest<0&&!this.queue&&!this.enemies.length){
      this.cash+=115+25*this.wave
      if(this.wave===this.waves)this.result='win';else this.rest=3
    }
  }
  move(dt:number){
    for(const e of this.enemies){
      if(dt>0&&e.burner&&e.burnUntil!>this.time)this.hit(e.burner,e,e.burn!*dt,'#ffb174')
      e.progress+=e.speed*dt*(e.slowUntil!>this.time?1-e.slow!:1)
      Object.assign(e,this.route.at(e.progress))
      if(e.progress>=this.route.length){this.life=Math.max(0,this.life-enemies[e.kind].life);e.hp=0}
    }
  }
  advanceProjectiles(dt:number){
    this.projectiles=this.projectiles.filter(p=>{
      if(p.enemy.hp<=0)return false
      const remaining=distance(p,p.enemy), step=p.speed*dt
      if(remaining<=step){
        this.hit(p.tower,p.enemy,p.damage,p.color)
        if(this.strikes.length<80){
          const point={x:p.enemy.x,y:p.enemy.y}
          this.strikes.push({origin:point,aim:point,hits:[point],g:{shape:'single',range:0},
            color:p.tower.def.color,element:p.tower.def.element,fx:p.tower.def.attackFx??'spark',duration:.19,life:.19})
        }
        return false
      }
      p.x+=(p.enemy.x-p.x)*step/remaining
      p.y+=(p.enemy.y-p.y)*step/remaining
      return true
    })
  }
  companionAttack(t:Tower,dt:number){
    const helper=t.def.companion
    if(!helper)return
    t.companionPose=Math.max(0,t.companionPose-dt)
    t.companionTimer=Math.max(0,t.companionTimer-dt)
    if(t.companionTimer>0){
      if(t.companionPose<=0){
        const tracked=this.track(t,helper.range,t.target)
        if(tracked&&Math.abs(tracked.x-t.x)>2)t.companionFacing=tracked.x<t.x?-1:1
      }
      return
    }
    const g:Geometry={shape:'circleTarget',range:helper.range,splash:helper.splash}
    const {aim,ordered}=this.aim(t,g,t.target)
    if(!aim)return
    if(Math.abs(aim.x-t.x)>2)t.companionFacing=aim.x<t.x?-1:1
    const hits=getTargetsInShape(t,aim,g,ordered)
    t.companionTimer=helper.cooldown
    t.companionPose=.23
    for(const enemy of hits)this.hit(t,enemy,stats(t.def,t.level,t.traits).damage*helper.damageRatio,'#eac5ff',true)
    if(this.strikes.length<80)this.strikes.push({
      origin:{x:t.x-t.facing*27,y:t.y-13},aim:{x:aim.x,y:aim.y},hits:hits.map(({x,y})=>({x,y})),
      g,color:t.def.color,element:t.def.element,fx:helper.effect,duration:.31,life:.31
    })
  }
  attack(t:Tower,dt:number){
    t.pose=Math.max(0,t.pose-dt);t.timer-=dt
    if(t.auto)this.upgrade(t)
    const g=stats(t.def,t.level,t.traits)
    const casting=this.ability.cast?.tower===t
    if(t.timer>0){
      if(!casting&&t.pose<=0){
        const tracked=this.track(t,g.range,t.target)
        if(tracked)faceTarget(t,tracked)
      }
      return
    }
    const {aim,ordered,reachable}=this.aim(t,g,t.target)
    if(!aim)return
    if(!casting)faceTarget(t,aim)
    const neighbors=this.towers.filter(o=>o!==t&&distance(o,t)<110)
    const boost=1+neighbors.reduce((n,o)=>n+passive(o,'aura'),0)+(neighbors.some(o=>o.def.element===t.def.element)?passive(t,'resonance'):0)+(this.life<=cfg.life/2?passive(t,'stand'):0)
    const advantage:Record<string,string>={'น้ำ':'ไฟ','ไฟ':'พืช','พืช':'น้ำ','แสง':'มืด','มืด':'แสง'}
    const element=advantage[t.def.element]===this.enemyElement?1+cfg.elementBonus:advantage[this.enemyElement]===t.def.element&&!passive(t,'pierce')?1-cfg.elementBonus:1
    const hits=getTargetsInShape(t,aim,g,g.shape==='multi'?reachable:ordered)
    for(const e of hits){
      const crit=Math.random()<g.crit
      const damage=g.damage*boost*(1+(t.buffUntil!>this.time?t.buff!:0))*element*(crit?g.critPower:1)*(1+(e.curseUntil!>this.time?.12:0)+(e.kind==='boss'?passive(t,'boss'):0))
      const color=crit?'#ffe08a':'#fff9e9'
      if(g.shape==='single')this.projectiles.push({x:t.x,y:t.y-12,tower:t,enemy:e,damage,color,speed:510})
      else this.hit(t,e,damage,color)
      if(crit&&passive(t,'curse'))e.curseUntil=this.time+2.5
      if(passive(t,'frost')){e.slow=passive(t,'frost');e.slowUntil=this.time+1.7}
      if(passive(t,'burn')){e.burn=g.damage*passive(t,'burn')*(1+(mods(t.traits).dot??0));e.burner=t;e.burnUntil=this.time+2}
      if(e.kind!=='boss'&&e.hp/e.max<passive(t,'execute'))this.hit(t,e,e.hp,'#ffa9b6')
      if(Math.random()<passive(t,'echo'))this.hit(t,e,damage*.5,t.def.color)
      const secondary=passive(t,'chain')&&ordered.find(o=>o!==e&&!hits.includes(o)&&distance(o,e)<70)
      if(secondary)this.hit(t,secondary,damage*passive(t,'chain'),t.def.color)
    }
    t.hits++;t.pose=.23;t.timer=g.cooldown*(1-Math.min(t.hits,10)*passive(t,'drive'));t.skill=Math.max(0,t.skill-passive(t,'tax'))
    if(g.shape!=='single'&&this.strikes.length<80)this.strikes.push({origin:{x:t.x,y:t.y},aim:{x:aim.x,y:aim.y},hits:hits.map(({x,y})=>({x,y})),g,color:t.def.color,element:t.def.element,echoUnitId:t.def.style==='shadow-clone'&&g.shape!=='circleTarget'?t.def.id:undefined,fx:t.def.style==='shadow-clone'&&g.shape==='circleTarget'?'rasengan':t.def.attackFx,duration:.21,life:.21})
  }
}
