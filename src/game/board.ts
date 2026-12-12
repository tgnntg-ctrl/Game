import {battle as cfg} from '../data/index.ts'
import {defaultRoute} from './engine.ts'
export function landscape(palette='moon',route=defaultRoute) {
  const canvas=document.createElement('canvas')
  canvas.width=cfg.width;canvas.height=cfg.height
  const g=canvas.getContext('2d')!
  const {points:path,roadDistance}=route
  let seed=4028
  const rng=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)
  const r=(color:string,x:number,y:number,w:number,h:number)=>{g.fillStyle=color;g.fillRect(x,y,w,h)}
  r('#193934',0,0,960,410)
  for(let y=0;y<410;y+=8)for(let x=0;x<960;x+=8){
    const shade=rng()
    r(shade<.25?'#20413a':shade<.49?'#23463d':shade<.69?'#1d3d36':'#254b3f',x,y,8,8)
    if(rng()<.19)r('#375a48',x+3,y+5,3,1)
  }
  for(let j=0;j<32;j++){
    const x=Math.floor(rng()*960),y=Math.floor(rng()*410)
    if(roadDistance({x,y})<45)continue
    r('#152e2f',x-13,y+9,31,8);r('#403d34',x-3,y+2,7,16)
    r('#183833',x-17,y-12,32,21);r('#295649',x-15,y-15,28,20)
    r('#39664e',x-11,y-21,20,18);r('#497354',x-6,y-22,12,5)
    for(let k=0;k<7;k++)r(k%2?'#5f7957':'#294e43',x-13+Math.floor(rng()*25),y-14+Math.floor(rng()*16),3,2)
  }
  for(const [width,color] of [[54,'#122d2d'],[48,'#65726a'],[42,'#9c9279'],[34,'#a69b7e']] as const){
    g.strokeStyle=color;g.lineWidth=width;g.lineJoin='round';g.beginPath()
    path.forEach((p,i)=>i?g.lineTo(p.x,p.y):g.moveTo(p.x,p.y))
    g.stroke()
  }
  for(let i=0;i<2300;i++){
    const x=Math.floor(rng()*960),y=Math.floor(rng()*410)
    if(roadDistance({x,y})<17)r(i%3===0?'#b7aa8c':'#8d846e',x,y,2+rng()*5,1)
  }
  for(const [x,y] of [[42,path[0].y],[903,path.at(-1)!.y]]){
    r('#20282a',x-19,y-29,38,6);r('#db784f',x-24,y-35,48,6);r('#95453d',x-19,y-24,38,5)
    for(const offset of [-15,11]){r('#51312f',x+offset,y-19,7,34);r('#c46950',x+offset,y-19,3,34)}
  }
  const haze=g.createLinearGradient(0,0,0,410);haze.addColorStop(0,'#08213755');haze.addColorStop(.5,'#08213700');haze.addColorStop(1,'#061d2e55')
  g.fillStyle=haze;g.fillRect(0,0,960,410)
  const washes:Record<string,string>={moss:'#537743',mist:'#476a8a',ash:'#895c51',dawn:'#a16a40',eclipse:'#594472'}
  if(washes[palette]){g.globalAlpha=.34;g.globalCompositeOperation='color';r(washes[palette],0,0,960,410)}
  return canvas
}
