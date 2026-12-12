import type {Point} from './AttackShapes.ts'
type Particle={x:number;y:number;dx:number;dy:number;life:number;color:string;size:number}
export class ParticlePool {
  private particles:Particle[]=Array.from({length:1500},()=>({x:0,y:0,dx:0,dy:0,life:0,color:'',size:0}))
  private cursor=0
  burst(point:Point,color:string,count:number,limit:number){
    for(let i=0;i<count;i++){
      const p=this.particles[this.cursor++%limit]
      const a=Math.random()*2*Math.PI,speed=18+Math.random()*95
      p.x=point.x;p.y=point.y-6;p.dx=Math.cos(a)*speed;p.dy=Math.sin(a)*speed-30
      p.life=.16+Math.random()*.24;p.color=color;p.size=Math.random()<.2?3:2
    }
  }
  draw(ctx:CanvasRenderingContext2D,dt:number,limit:number){
    ctx.save();ctx.globalCompositeOperation='lighter'
    for(let i=0;i<limit;i++){
      const p=this.particles[i]
      if(p.life<=0)continue
      p.life-=dt
      p.x+=p.dx*dt;p.y+=p.dy*dt;p.dy+=140*dt
      ctx.globalAlpha=Math.min(1,Math.max(0,p.life*4))
      ctx.fillStyle=p.color;ctx.fillRect(Math.round(p.x),Math.round(p.y),p.size,p.size)
    }
    ctx.restore()
  }
}
