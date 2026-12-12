import {ParticlePool} from './game/particles.ts'
import {armAudio,cue} from './game/audio.ts'
import {mods} from './game/Trait.ts'
import {passives} from './game/passives.ts'
import {battle as cfg,attackName,shapeNames,type Unit} from './data/index.ts'
import {drawRangeIndicator,distance,type Point} from './game/AttackShapes.ts'
import {Battle,makeRoute,maxLevel,stats,targetModes,upgradeCost,type Entry,type Tower} from './game/engine.ts'
import {landscape} from './game/board.ts'
import {paintFx,paintUnit,portrait,preloadUnit} from './game/art.ts'
export type BattleOptions={hard?:boolean;waves?:number;element?:string;deck?:boolean;title?:string; effects?:()=>string; reduceFlashing?:()=>boolean;reduceShake?:()=>boolean;autoQuality?:()=>boolean;quickPlacement?:()=>boolean;sound?:()=>boolean;palette?:string;path?:Point[];onResult?:(game:Battle)=>void}
export function mountBattle(app:HTMLElement,team:(Entry|undefined)[],options:BattleOptions,action:(name:string,detail?:Tower)=>void){
  const game=new Battle(options.hard,options.waves,options.element,options.path?makeRoute(options.path):undefined)
  const deck:Entry[]=[]
  for(const entry of team)if(entry)void preloadUnit(entry.def.id)
  const board=landscape(options.palette,game.route)
  const reducedMotion=matchMedia('(prefers-reduced-motion: reduce)').matches
  let qualityDrop=0, slowFrames=0, castAudio='', lastAttack=0, displayedCast:object|undefined, drewFreeze=false
  const particles=new ParticlePool(),seen=new WeakSet<object>()
  let flashEnd=0
  const arm=()=>{if(options.sound?.())armAudio()}
  app.addEventListener('pointerdown',arm)
  let picked=-1, ghost:Point|undefined, selected:Tower|undefined, quick=options.quickPlacement?.()??true, panelKey='',pointer:{id:number;x:number;y:number;drag:boolean}|undefined
  let toastId:number, frame=0, last=performance.now(), bank=0, ended=false
  app.innerHTML=`<main class="battle"><header class="battleHud">
    <div class="battle-title"><small>ภารกิจป้องกัน</small><strong>${options.title??'ศาลเจ้าจันทร์เสี้ยว'}</strong></div><div id="resources"></div>
    <div class="battle-controls"><button data-act="autoStart">AUTO START</button><button data-act="autoSkip">AUTO SKIP</button><button data-act="speed">×1</button><button data-act="stats">สถิติ</button><button data-act="units">คลังยูนิต</button></div>
  </header><section class="arena"><canvas width="${cfg.width}" height="${cfg.height}" aria-label="สนามรบ"></canvas>
  <div class="arena-tools"><button data-act="quick">QUICK: ON</button><button data-act="start">เริ่มเวฟ</button></div><div id="cast"></div><aside id="tower-panel"></aside><div id="battle-toast" role="status"></div>
  </section><footer class="battle-foot"><div id="hint"></div><div id="cards"></div><div class="battle-exit"><button data-act="settings">⚙ ตั้งค่า</button><button class="danger" data-act="forfeit">ถอนตัว</button></div></footer></main>`
  const canvas=app.querySelector('canvas')!, ctx=canvas.getContext('2d')!
  const get=(id:string)=>app.querySelector<HTMLElement>('#'+id)!
  const cards=get('cards'), panel=get('tower-panel'), hint=get('hint')
  function entries(){return options.deck?deck:team}
  function flash(message:string){
    const el=get('battle-toast')
    el.textContent=message;el.classList.add('shown')
    clearTimeout(toastId);toastId=window.setTimeout(()=>el.classList.remove('shown'),1400)
  }
  function cardHtml(entry:Entry|undefined,index:number) {
    if(!entry)return '<span class="unit-card empty">ว่าง</span>'
    const u=entry.def
    return `<button class="unit-card" data-card="${index}" style="--unit:${u.color}" aria-label="${u.name}"><small>${mods(entry.traits).limit===1?'♛1':index+1} · ${({ไฟ:'♨',น้ำ:'◈',พืช:'♣',แสง:'✧',มืด:'☾'} as Record<string,string>)[u.element]}</small><img draggable="false" src="${portrait(u)}" alt=""><b>${u.name}</b><em>$${u.cost}</em></button>`
  }
  function refreshCards(){
    cards.innerHTML=(options.deck?`<div class="spawn-controls"><button data-act="spawn">SPAWN $${cfg.deckCost}</button><small>${deck.length}/${cfg.deckCap}</small><button data-act="trash">TRASH</button></div>`:'')+Array.from({length:options.deck?deck.length:6},(_,i)=>cardHtml(entries()[i],i)).join('')
  }
  refreshCards()
  const card=()=>entries()[picked]
  function point(e:PointerEvent){
    const b=canvas.getBoundingClientRect()
    return {x:(e.clientX-b.left)*cfg.width/b.width,y:(e.clientY-b.top)*cfg.height/b.height}
  }
  const inside=(p:Point)=>p.x>=0&&p.x<=cfg.width&&p.y>=0&&p.y<=cfg.height
  function place(p:Point){
    const entry=card()
    if(!entry)return
    const error=game.invalid(entry,p)
    if(error){flash(error);ghost=p;return}
    selected=game.enroll(entry,p)
    if(options.deck){deck.splice(picked,1);refreshCards()}
    picked=-1;ghost=undefined
  }
  cards.addEventListener('pointerdown',e=>{
    const c=(e.target as HTMLElement).closest<HTMLElement>('[data-card]')
    if(!c||pointer)return
    e.preventDefault()
    picked=Number(c.dataset.card);selected=undefined;ghost=undefined
    pointer={id:e.pointerId,x:e.clientX,y:e.clientY,drag:false}
    cards.setPointerCapture(e.pointerId)
  })
  cards.addEventListener('pointermove',e=>{
    if(pointer?.id!==e.pointerId)return
    if(Math.hypot(pointer.x-e.clientX,pointer.y-e.clientY)>7)pointer.drag=true
    if(pointer.drag)ghost=point(e)
  })
  cards.addEventListener('pointerup',e=>{
    if(pointer?.id!==e.pointerId)return
    const p=point(e)
    if(pointer.drag){if(inside(p))place(p);else{ghost=undefined;flash('อยู่นอกสนาม')}}
    pointer=undefined
  })
  cards.addEventListener('pointercancel',()=>{pointer=undefined;ghost=undefined;picked=-1})
  canvas.addEventListener('pointermove',e=>{if(card()&&e.pointerType==='mouse'&&quick)ghost=point(e)})
  canvas.addEventListener('pointerdown',e=>{
    const p=point(e)
    if(card()){
      if(quick||(ghost&&distance(p,ghost)<17))place(p)
      else ghost=p
    } else selected=game.towers.find(t=>distance(t,p)<22)
  })
  const appClick=(event:MouseEvent)=>{
    const name=(event.target as HTMLElement).closest<HTMLElement>('[data-act]')?.dataset.act
    if(name){handle(name);if(app.contains(panel))hud()}
  }
  function handle(name:string){
    if(name==='quick'){quick=!quick;ghost=undefined}
    else if(name==='speed')game.speed=game.speed%3+1
    else if(name==='autoStart')game.autoStart=!game.autoStart
    else if(name==='autoSkip')game.autoSkip=!game.autoSkip
    else if(name==='start')game.start()
    else if(name==='spawn'){
      if(game.cash<cfg.deckCost||deck.length>=cfg.deckCap||!team.some(Boolean)){flash('เปิดการ์ดไม่ได้');return}
      const eligible=team.filter((entry):entry is Entry=>!!entry)
      game.cash-=cfg.deckCost;deck.push(eligible[Math.floor(Math.random()*eligible.length)]);refreshCards()
    } else if(name==='trash'){
      if(!options.deck||!card())return
      deck.splice(picked,1);game.cash+=cfg.trashRefund;picked=-1;ghost=undefined;refreshCards()
    } else if(name==='ability'&&selected){if(!game.ability.start(game,selected))flash('สกิลกำลังพัก')}
    else if(name==='autoAbility'&&selected)selected.autoAbility=!selected.autoAbility
    else if(name==='target'&&selected)selected.target=(selected.target+1)%targetModes.length
    else if(name==='upgrade'&&selected){if(!game.upgrade(selected))flash('อัปเกรดไม่ได้')}
    else if(name==='sell'&&selected){game.sell(selected);selected=undefined}
    else if(name==='autoUpgrade'&&selected)selected.auto=!selected.auto
    else if(name==='info'&&selected)action('info',selected)
    else if(name.startsWith('passive:')){const p=passives.find(p=>p.id===name.slice(8));if(p)flash(p.name+' · '+p.desc)}
    else if(name==='stats')action('stats')
    else action(name)
  }
  function keys(e:KeyboardEvent){
    if(e.key>='1'&&e.key<='6'&&entries()[Number(e.key)-1]){picked=Number(e.key)-1;selected=undefined}
    if(e.key.toLowerCase()==='q'){picked=-1;ghost=undefined;selected=undefined}
    if(e.key.toLowerCase()==='e')handle('upgrade')
    if(e.key.toLowerCase()==='x')handle('sell')
    if(e.key.toLowerCase()==='r')handle('ability')
  }
  app.addEventListener('click',appClick)
  window.addEventListener('keydown',keys)
  function hud(){
    get('resources').innerHTML=`<span class="hp">♥ ${game.life}</span><span class="cash">$ ${game.cash.toLocaleString()}</span><span class="wave-progress">เวฟ <b>${game.wave}/${game.waves}</b><progress aria-label="ความคืบหน้าเวฟ" value="${game.wave}" max="${game.waves}"></progress></span><span>⏱ ${Math.floor(game.elapsed)}s · ${game.enemies.length} ตัว</span>`
    for(const [name,toggle] of [['autoStart',game.autoStart],['autoSkip',game.autoSkip]] as const)app.querySelector(`[data-act="${name}"]`)?.classList.toggle('active',toggle)
    app.querySelector('[data-act="speed"]')!.textContent='×'+game.speed
    app.querySelector('[data-act="quick"]')!.textContent='QUICK: '+(quick?'ON':'OFF')
    const entry=card()
    hint.innerHTML=entry?`<b>${entry.def.name}</b><small>${shapeNames[entry.def.attackShape]} · DMG ${entry.def.damage}</small>`:'<b>เลือกยูนิตเพื่อวาง</b><small>ลากหรือแตะการ์ด · 1–6 / Q ยกเลิก</small>'
    cards.querySelectorAll<HTMLButtonElement>('[data-card]').forEach(c=>{
      c.classList.toggle('chosen',Number(c.dataset.card)===picked)
      c.classList.toggle('poor',(entries()[Number(c.dataset.card)]?.def.cost??0)>game.cash)
    })
    const cast=game.ability.cast
    const banner=get('cast')
    if(cast!==displayedCast){
      displayedCast=cast
      banner.innerHTML=cast?`<div class="cast-banner"><img src="${portrait(cast.tower.def,'skill')}" alt=""><div><small>YOUR ABILITY · ${cast.tower.def.name}</small><b>${cast.def.icon} ${cast.def.name}</b></div><i></i></div>`:''
    }
    if(cast)banner.querySelector('i')!.style.width=100*(1-cast.elapsed/cast.def.duration)+'%'
    inspect()
  }
  function inspect(){
    const t=selected, key=t?[t.key,t.x,t.y,t.level,t.target,t.auto,t.autoAbility,Math.ceil(t.skill),game.cash].join(':'):''
    if(key===panelKey)return
    panelKey=key
    if(!t){panel.innerHTML='';return}
    const a=stats(t.def,t.level,t.traits), b=stats(t.def,Math.min(maxLevel(t.def),t.level+1),t.traits)
    const values=[['ดาเมจ',a.damage,b.damage],['ระยะ',a.range,b.range],['คูลดาวน์',a.cooldown,b.cooldown],['คริติคอล %',a.crit*100,b.crit*100],['ตัวคูณคริ',a.critPower,b.critPower],['DPS',a.damage/a.cooldown*(1+a.crit*(a.critPower-1)),b.damage/b.cooldown*(1+b.crit*(b.critPower-1))]] as const
    const fmt=(v:number)=>v>=1000?(v/1000).toFixed(1)+'K':Number(v.toFixed(2))
    const ability=game.ability.get(game,t)
    panel.innerHTML=`<article class="inspect"><div class="inspect-head"><img src="${portrait(t.def)}" alt=""><div><b>${t.def.name}</b><small style="color:${t.def.color}">${t.def.rarity} · ${t.def.element}</small><small>LV ${t.level}/${maxLevel(t.def)} · ${attackName(t.def,t.level)??shapeNames[a.shape]}</small><small class="passive-icons">${(t.def.passiveIds??[]).map(id=>{const p=passives.find(p=>p.id===id);return p?`<button data-act="passive:${p.id}" title="${p.name}">${p.icon}</button>`: ''}).join('')}</small></div><button data-act="info">INFO</button></div>
      <div class="metrics">${values.map(([label,x,y])=>`<div><span>${label}</span><b>${fmt(x)} <i>→ ${fmt(y)}</i></b></div>`).join('')}</div><div class="inspect-actions"><button data-act="target">${targetModes[t.target]}</button><button data-act="autoUpgrade" class="${t.auto?'active':''}">AUTO ↑</button><button data-act="upgrade" class="positive" ${t.level>=maxLevel(t.def)||game.cash<upgradeCost(t)?'disabled':''}>อัป $ ${upgradeCost(t)}</button><button data-act="sell" class="danger">ขาย ${Math.floor(t.spent*cfg.sell)}</button></div><div id="ability-controls">${ability?`<button class="ability" data-act="ability" ${t.skill>0?'disabled':''}>ABILITY · ${ability.name} · ${t.skill>0?Math.ceil(t.skill)+'s':'READY'}</button><button class="${t.autoAbility?'active':''}" data-act="autoAbility">AUTO</button>`:''}</div></article>`
  }
  function drawTower(u:Unit,p:Point,pose:0|1|2=0,opacity=1,attackHeading=0,level=1,elapsed=0,facing:1|-1=1,helperElapsed=-1,helperFacing:1|-1=facing){
    const bob=pose===2?-6:Math.sin(game.time*4+p.x)*1.2
    ctx.save();ctx.globalAlpha=opacity
    ctx.fillStyle='#0a171c88';ctx.beginPath();ctx.ellipse(p.x,p.y,13,5,0,0,Math.PI*2);ctx.fill()
    const scale=u.companion?.73:u.rarity==='GODLIKE'?.81:.66
    const offset=pose===1?2+Math.min(level,4)*.65:0
    ctx.translate(Math.round(p.x+Math.cos(attackHeading)*offset),Math.round(p.y+Math.sin(attackHeading)*offset+bob))
    ctx.scale(facing,1)
    if(u.companion&&opacity>.5){
      const helperPose=pose===2?'skill':helperElapsed>=0?'attack':'idle'
      const helperTime=helperPose==='skill'?elapsed:helperPose==='attack'?helperElapsed:game.time*1000
      ctx.save();ctx.translate(-31,-8+(reducedMotion?0:Math.sin(game.time*3.8)*2))
      ctx.scale(pose===2?1:helperFacing*facing,1)
      paintUnit(ctx,u.companion.spriteId,helperPose,helperTime,0,0,.68)
      ctx.restore()
    }
    if(pose===1){
      const attackShape=stats(u,level).shape
      ctx.rotate(attackShape==='cone'?-.14:attackShape==='line'?.12:attackShape==='circleSelf'?-.06:0)
    }
    if(!reducedMotion&&pose===1)ctx.scale(1+.045*Math.sin(elapsed/230*Math.PI),1-.035*Math.sin(elapsed/230*Math.PI))
    paintUnit(ctx,u.id,pose===2?'skill':pose?'attack':'idle',reducedMotion?(pose===1?85:pose===2?135:0):pose?elapsed:game.time*1000,0,0,scale)
    ctx.restore()
  }
  function draw(dt:number){
    ctx.imageSmoothingEnabled=false
    ctx.drawImage(board,0,0)
    const freeze=game.ability.freeze(game)
    const cast=game.ability.cast
    const levels=['High','Medium','Low','Off']
    const configured=Math.max(0,levels.indexOf(options.effects?.()??'High'))
    const quality=levels[configured===3?3:Math.min(2,configured+(options.autoQuality?.()?qualityDrop:0))]
    if(cast&&castAudio!==cast.def.id&&options.sound?.())cue('cast')
    castAudio=cast?.def.id??''
    if(options.sound?.()&&game.strikes.length&&game.time-lastAttack>.25){cue('attack');lastAttack=game.time}
    const shake=cast&&cast.def.cinematic!=='grayscale'&&cast.elapsed<.21&&quality==='High'&&!options.reduceShake?.()&&!reducedMotion
    canvas.style.transform=shake?`translateX(${Math.sin(game.time*95)*1.7}px)`:''
    if(drewFreeze&&!freeze)flashEnd=game.time+.11
    drewFreeze=freeze
    canvas.classList.toggle('frozen',freeze&&quality!=='Off')
    canvas.dataset.cinematic=cast&&quality!=='Off'&&!options.reduceFlashing?.()&&!reducedMotion?cast.def.cinematic:'none'
    for(const p of [selected,ghost&&card()?{...ghost,...card()!,level:1}:undefined]){
      if(!p)continue
      const g=stats(p.def,p.level,p.traits), {aim,ordered,reachable}=game.aim(p,g,'target' in p?p.target:0)
      const pathAim=game.route.points.reduce((a,b)=>distance(a,p)<distance(b,p)?a:b)
      const rangeFactor=Math.min(1,g.range/Math.max(1,distance(p,pathAim)))
      const target=aim??{x:p.x+(pathAim.x-p.x)*rangeFactor,y:p.y+(pathAim.y-p.y)*rangeFactor}
      const color=p===selected?'#75dafe':game.invalid(p,p)?'#ff7779':'#8dffad'
      if(p===selected&&quality!=='Off'&&['Mythic','Secret','GODLIKE'].includes(p.def.rarity))
        paintFx(ctx,p.def.element,'rune',reducedMotion?0:(game.time%1.8)/1.8,p.x,p.y,g.range*2.3,g.range*2.3,0,.27)
      drawRangeIndicator(ctx,p,target,g,color,aim?reachable.slice(0,g.count):[])
      if(p.def.companion){
        ctx.save();ctx.strokeStyle=p.def.color;ctx.globalAlpha=.52;ctx.setLineDash([4,5])
        ctx.beginPath();ctx.arc(p.x,p.y,p.def.companion.range,0,Math.PI*2);ctx.stroke();ctx.restore()
      }
    }
    for(const e of game.enemies){
      const s=e.kind==='boss'?1.65:e.kind==='tank'?1.18:1
      const x=Math.round(e.x), y=Math.round(e.y)
      const bob=Math.sin((freeze?0:game.time*14)+e.progress/6)*2
      ctx.save();ctx.translate(x,y);ctx.scale(s,s)
      ctx.fillStyle='#221b2980';ctx.fillRect(-10,-2,20,5);ctx.translate(0,bob)
      ctx.fillStyle='#28212f';ctx.fillRect(-8,-22,16,20);ctx.fillRect(-10,-11,20,9);ctx.fillRect(-7,-3,5,5);ctx.fillRect(2,-3,5,5)
      ctx.fillStyle=e.kind==='fast'?'#de8758':e.kind==='boss'?'#906dcd':'#a2485b'
      ctx.fillRect(-6,-21,12,13);ctx.fillRect(-7,-9,14,6)
      ctx.fillStyle='#271f2b';ctx.fillRect(-5,-15,10,6);ctx.fillStyle='#ffc879';ctx.fillRect(-4,-13,2,2);ctx.fillRect(2,-13,2,2)
      ctx.fillStyle='#192124';ctx.fillRect(-10,-28,20,3);ctx.fillStyle='#f17a79';ctx.fillRect(-10,-28,Math.max(0,20*e.hp/e.max),3)
      ctx.restore()
    }
    if(freeze&&quality!=='Off'){
      ctx.fillStyle='#dedce0'
      ctx.globalCompositeOperation='color'
      ctx.fillRect(0,0,cfg.width,cfg.height)
      ctx.globalCompositeOperation='source-over'
      ctx.fillStyle='#dfedf06b'
      const flakes=quality==='High'?100:quality==='Medium'?50:18
      for(let i=0;i<flakes;i++)ctx.fillRect((i*67+game.time*(12+i%7))%cfg.width,(i*43+game.time*(18+i%9))%cfg.height,2,2)
    }
    game.shadows.forEach(s=>drawTower(s.tower.def,s,1,.49,s.tower.heading,s.tower.level,82,s.tower.facing))
    game.towers.forEach(t=>{
      if(cast?.tower===t&&quality!=='Off'){
        ctx.strokeStyle=t.def.color;ctx.beginPath();ctx.ellipse(t.x,t.y,20+Math.sin(game.time*8)*3,8,0,0,Math.PI*2);ctx.stroke()
      }
      const high=['Legendary','Mythic','Secret','GODLIKE'].includes(t.def.rarity)
      if(high&&t.pose>0&&quality==='High'&&!reducedMotion)drawTower(t.def,{x:t.x-6*t.facing,y:t.y},1,.22,t.heading,t.level,(.23-t.pose)*1000,t.facing)
      if((t.shiny||t.def.rarity==='GODLIKE')&&quality!=='Off'){
        ctx.fillStyle='#ffdf8e'
        for(let i=0;i<4;i++)ctx.fillRect(t.x+Math.sin(i*2+game.time*2)*19,t.y-20+Math.cos(i*2+game.time)*16,2,2)
      }
      drawTower(t.def,t,cast?.tower===t?2:t.pose>0?1:0,1,t.heading,t.level,(cast?.tower===t?cast.elapsed:.23-t.pose)*1000,t.facing,t.companionPose>0?(.23-t.companionPose)*1000:-1,t.companionFacing)
    })
    if(ghost&&card()&&inside(ghost))drawTower(card()!.def,ghost,0,.64)
    for(const p of game.projectiles){
      const angle=Math.atan2(p.enemy.y-p.y,p.enemy.x-p.x)
      ctx.strokeStyle=p.tower.def.color;ctx.lineWidth=2
      ctx.beginPath();ctx.moveTo(p.x,p.y);ctx.lineTo(p.x-Math.cos(angle)*12,p.y-Math.sin(angle)*12);ctx.stroke()
      ctx.fillStyle='#fff3d6';ctx.fillRect(Math.round(p.x)-1,Math.round(p.y)-1,3,3)
    }
    if(quality!=='Off'){
      const cap=quality==='High'?1500:quality==='Medium'?600:200
      for(const f of game.strikes.slice(quality==='Low'?-8:quality==='Medium'?-22:0)){
        if(!seen.has(f)){
          seen.add(f)
          const count=quality==='High'?8:quality==='Medium'?4:1
          for(const p of f.hits.slice(0,15))particles.burst(p,f.color,count,cap)
        }
        const kind=f.fx??({single:'spark',cone:'slash',circleTarget:'explosion',circleSelf:'shockwave',line:'lightning',multi:'spark'} as const)[f.g.shape]
        const progress=1-f.life/f.duration
        const time=reducedMotion?0.45:progress
        const alpha=options.reduceFlashing?.()?.45:.83
        const angle=Math.atan2(f.aim.y-f.origin.y,f.aim.x-f.origin.x)
        if(f.echoUnitId){
          for(const [i,offset] of [-23,23].entries()){
            const x=f.origin.x+Math.cos(angle)*(9+progress*16)-Math.sin(angle)*offset
            const y=f.origin.y+Math.sin(angle)*(9+progress*16)+Math.cos(angle)*offset
            ctx.save()
            ctx.globalAlpha=(1-progress*.65)*.68
            ctx.translate(x,y);ctx.scale(Math.cos(angle)<0?-1:1,1)
            paintUnit(ctx,f.echoUnitId,'attack',72+i*22,0,0,.60)
            ctx.restore()
          }
        }
        if(kind==='yuta-cut'||kind==='rika-claw'){
          const target=kind==='rika-claw'?f.aim:f.origin
          const width=kind==='rika-claw'?(f.g.splash??34)*2.3:f.g.range*1.45
          paintFx(ctx,f.element,kind,time,target.x+(kind==='yuta-cut'?Math.cos(angle)*30:0),target.y-15,width,width*.76,angle,alpha)
          if(quality==='High')for(const hit of f.hits.slice(0,4))paintFx(ctx,f.element,'spark',time,hit.x,hit.y-10,31,31,0,.61)
        }else if(f.g.range===0){
          paintFx(ctx,f.element,kind,time,f.aim.x,f.aim.y-8,62,62,0,alpha)
        }else if(kind==='rasengan'){
          paintFx(ctx,f.element,'rune',time,f.aim.x,f.aim.y-6,(f.g.splash??34)*2.35,(f.g.splash??34)*2.35,progress*2.5,alpha)
          paintFx(ctx,f.element,'spark',time,f.aim.x,f.aim.y-6,42,42,0,alpha)
        }else if(kind==='beam'||f.g.shape==='line'){
          const reach=f.g.range
          paintFx(ctx,f.element,kind,time,f.origin.x+Math.cos(angle)*reach/2,f.origin.y+Math.sin(angle)*reach/2,reach,Math.max(25,(f.g.width??22)*1.45),angle,alpha)
        }else if(kind==='spark'||f.g.shape==='multi'){
          for(const p of f.hits.slice(0,quality==='Low'?2:6))paintFx(ctx,f.element,kind,time,p.x,p.y-8,kind==='spark'?43:68,kind==='spark'?43:68,0,alpha)
        }else{
          const center=f.g.shape==='circleTarget'?f.aim:f.origin
          const size=f.g.shape==='circleTarget'?(f.g.splash??42)*2.15:f.g.shape==='cone'?f.g.range*1.5:f.g.range*2.1
          if(kind==='explosion'){
            ctx.save();ctx.fillStyle=`rgba(23,15,31,${(1-progress)*.42})`
            ctx.beginPath();ctx.ellipse(center.x,center.y,size*.27,size*.11,0,0,Math.PI*2);ctx.fill();ctx.restore()
          }
          paintFx(ctx,f.element,kind,time,center.x,center.y,size,size,kind==='slash'?angle:0,alpha)
        }
      }
      particles.draw(ctx,dt,cap)
      ctx.font='bold 12px monospace';ctx.textAlign='center'
      for(const n of game.numbers){
        ctx.globalAlpha=Math.min(1,n.life*4);ctx.fillStyle=n.color;ctx.fillText(n.text,n.x,n.y-(.54-n.life)*25)
      }
      ctx.globalAlpha=1
      if(flashEnd>game.time&&quality==='High'&&!options.reduceFlashing?.()&&!reducedMotion){
        ctx.fillStyle='rgba(255,248,231,.19)';ctx.fillRect(0,0,cfg.width,cfg.height)
      }
    }
  }
  let hudAt=0
  function loop(now:number){
    if(now-last>20&&now-last<100)slowFrames++;else slowFrames=Math.max(0,slowFrames-1)
    if(slowFrames>=28){qualityDrop=Math.min(2,qualityDrop+1);slowFrames=0}
    const dt=Math.min(.07,(now-last)/1000)*game.speed
    bank+=dt
    last=now
    while(bank>=1/cfg.step){game.tick(1/cfg.step);bank-=1/cfg.step}
    draw(dt)
    if(now-hudAt>85){hud();hudAt=now}
    if(game.result&&!ended){ended=true;options.onResult?.(game)}
    if(!ended)frame=requestAnimationFrame(loop)
  }
  hud();frame=requestAnimationFrame(loop)
  return {game,dispose(){cancelAnimationFrame(frame);clearTimeout(toastId);window.removeEventListener('keydown',keys);app.removeEventListener('click',appClick);app.removeEventListener('pointerdown',arm)}}
}
