import type {Unit} from '../data/index.ts'

export const poses=['idle','attack','skill'] as const
export type Pose=typeof poses[number]
type Sheet={image:string;frameWidth:number;frameHeight:number;anchor:[number,number];durations:number[];count:number}
type SpriteAtlas=Record<string,Record<Pose,Sheet>>
type FxAtlas=Record<string,{image:string;frameSize:number;count:number;rows:Record<string,number>}>
type Loaded={sheet:Sheet;image:HTMLImageElement}

const base=import.meta.env.BASE_URL+'assets/'
const sprites=new Map<string,Loaded>()
const pending=new Map<string,Promise<void>>()
const portraits=new Map<string,string>()
const effects=new Map<string,{sheet:FxAtlas[string];image:HTMLImageElement}>()
let atlas:SpriteAtlas={}
let signatures:{sheet:FxAtlas[string];image:HTMLImageElement}|undefined
const offline=(globalThis as typeof globalThis & {kitsuneArt?:Record<string,string>}).kitsuneArt
const asset=(file:string)=>offline?.[file]??base+file

async function loadImage(path:string){
  const image=new Image()
  image.src=asset(path)
  await image.decode()
  return image
}

function loadUnitPose(id:string,pose:Pose){
  const key=id+':'+pose, existing=pending.get(key)
  if(existing)return existing
  const sheet=atlas[id]?.[pose]
  if(!sheet)return Promise.resolve()
  const task=loadImage('sprites/'+sheet.image)
    .then(image=>{
      if(image.width!==sheet.frameWidth*sheet.count||image.height!==sheet.frameHeight)
        throw new Error('Sprite dimensions do not match the atlas')
      sprites.set(key,{sheet,image})
    })
    .catch(()=>{pending.delete(key)})
  pending.set(key,task)
  return task
}

export function preloadUnit(id:string){
  return Promise.all(poses.map(pose=>loadUnitPose(id,pose)))
}

export async function loadAtlas(){
  await Promise.allSettled([
    (async()=>{
      const res=await fetch(asset('sprites/atlas.json'))
      if(!res.ok)return
      Object.assign(atlas,await res.json() as SpriteAtlas)
      await Promise.all(Object.keys(atlas).map(id=>loadUnitPose(id,'idle')))
    })(),
    (async()=>{
      const res=await fetch(asset('sprites/companions.json'))
      if(!res.ok)return
      Object.assign(atlas,await res.json() as SpriteAtlas)
      await preloadUnit('rika')
    })(),
    (async()=>{
      const res=await fetch(asset('fx/signatures.json'))
      if(!res.ok)return
      const sheet=await res.json() as FxAtlas[string]
      signatures={sheet,image:await loadImage('fx/'+sheet.image)}
    })(),
    (async()=>{
      const res=await fetch(asset('fx/atlas.json'))
      if(!res.ok)return
      const fx=await res.json() as FxAtlas
      await Promise.allSettled(Object.entries(fx).map(async([element,sheet])=>{
        effects.set(element,{sheet,image:await loadImage('fx/'+sheet.image)})
      }))
    })()
  ])
}

function getFrame(id:string,pose:Pose,elapsed:number){
  const ready=sprites.get(id+':'+pose)
  if(!ready&&pose!=='idle')void loadUnitPose(id,pose)
  const loaded=ready??sprites.get(id+':idle')
  if(!loaded)return
  const {sheet,image}=loaded
  const total=sheet.durations.reduce((n,ms)=>n+ms,0)
  let time=Math.max(0,elapsed)
  if(pose==='idle')time%=total
  else time=Math.min(time,total-1)
  let frame=0
  while(frame<sheet.count-1&&time>=sheet.durations[frame])time-=sheet.durations[frame++]
  return {sheet,image,frame}
}

export function paintUnit(ctx:CanvasRenderingContext2D,id:string,pose:Pose,elapsed:number,x:number,y:number,scale:number){
  const loaded=getFrame(id,pose,elapsed)
  if(!loaded)return
  const {sheet,image,frame}=loaded
  const {frameWidth:w,frameHeight:h,anchor}=sheet
  ctx.imageSmoothingEnabled=false
  ctx.drawImage(image,frame*w,0,w,h,Math.round(x-anchor[0]*scale),Math.round(y-anchor[1]*scale),Math.round(w*scale),Math.round(h*scale))
}

export function portrait(u:Unit,pose:Pose='idle',index=0){
  const ready=sprites.get(u.id+':'+pose)
  if(!ready&&pose!=='idle')void loadUnitPose(u.id,pose)
  const loaded=ready??sprites.get(u.id+':idle')
  if(!loaded)return ''
  const {image,sheet}=loaded
  const frame=ready?Math.min(index,sheet.count-1):0
  const key=u.id+':'+(ready?pose:'idle')+':'+frame
  const prior=portraits.get(key)
  if(prior)return prior
  const c=document.createElement('canvas')
  c.width=sheet.frameWidth;c.height=sheet.frameHeight
  const ctx=c.getContext('2d')!
  ctx.imageSmoothingEnabled=false
  ctx.drawImage(image,frame*c.width,0,c.width,c.height,0,0,c.width,c.height)
  const src=c.toDataURL()
  portraits.set(key,src)
  return src
}

export function paintFx(ctx:CanvasRenderingContext2D,element:string,kind:string,progress:number,x:number,y:number,width:number,height=width,angle=0,opacity=.85){
  const loaded=signatures?.sheet.rows[kind]!==undefined?signatures:effects.get(element)
  if(!loaded)return
  const {sheet,image}=loaded
  const row=sheet.rows[kind]
  if(row===undefined)return
  const n=Math.min(sheet.count-1,Math.max(0,Math.floor(progress*sheet.count)))
  const side=sheet.frameSize
  ctx.save()
  ctx.globalCompositeOperation='lighter'
  ctx.globalAlpha*=opacity
  ctx.translate(Math.round(x),Math.round(y))
  if(angle)ctx.rotate(angle)
  ctx.drawImage(image,n*side,row*side,side,side,-width/2,-height/2,width,height)
  ctx.restore()
}

export function unitMetrics(id:string){
  const s=atlas[id]?.idle
  return s?{width:s.frameWidth,height:s.frameHeight,anchor:s.anchor}: {width:192,height:152,anchor:[96,124] as [number,number]}
}

export function animateEvolution(canvas:HTMLCanvasElement,u:Unit,quiet:boolean){
  const context=canvas.getContext('2d')!
  const start=performance.now()
  void preloadUnit(u.id)
  const reduced=quiet||matchMedia('(prefers-reduced-motion: reduce)').matches
  function frame(now:number){
    if(!canvas.isConnected)return
    const elapsed=now-start
    const x=canvas.width/2,y=canvas.height-14
    context.clearRect(0,0,canvas.width,canvas.height)
    if(!reduced){
      const progress=Math.min(1,elapsed/1500)
      paintFx(context,u.element,'evolution',progress,x,y-53,146,124,0,.75*(1-progress*.55))
    }
    paintUnit(context,u.id,'skill',reduced?300:elapsed,x,y,1.48)
    if(elapsed<1900)requestAnimationFrame(frame)
  }
  requestAnimationFrame(frame)
}
