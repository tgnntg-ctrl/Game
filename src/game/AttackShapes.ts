export type Point = { x: number; y: number }
export const shapes = ['single','cone','circleTarget','circleSelf','line','multi'] as const
export type Shape = typeof shapes[number]
export type Geometry = { shape: Shape; range: number; angle?: number; splash?: number; width?: number; count?: number }
export const distance = (a: Point,b: Point) => Math.hypot(a.x-b.x,a.y-b.y)
export function footprint(origin: Point, aim: Point, g: Geometry) {
  const heading = Math.atan2(aim.y-origin.y,aim.x-origin.x)
  const half = (g.angle ?? Math.PI/2)/2
  const width = g.width ?? 22
  const splash = g.splash ?? 42
  const angleOf = (p: Point) => Math.atan2(p.y-origin.y,p.x-origin.x)-heading
  const contains = (p: Point) => {
    if (g.shape === 'circleTarget') return distance(aim,p)<=splash
    const angle = angleOf(p), radius = distance(origin,p)
    if (g.shape === 'line') {
      const forward = Math.cos(angle)*radius
      return forward>=-1e-9 && forward<=g.range+1e-9 && Math.abs(Math.sin(angle)*radius)<=width/2+1e-9
    }
    return radius<=g.range && (g.shape!=='cone' || radius===0 || Math.cos(angle)>=Math.cos(half)-1e-10)
  }
  function trace(ctx: CanvasRenderingContext2D) {
    ctx.beginPath()
    if (g.shape==='circleTarget') ctx.arc(aim.x,aim.y,splash,0,2*Math.PI)
    else if (g.shape==='line') {
      ctx.save()
      ctx.translate(origin.x,origin.y)
      ctx.rotate(heading)
      ctx.rect(0,-width/2,g.range,width)
      ctx.restore()
    } else {
      if (g.shape==='cone') ctx.moveTo(origin.x,origin.y)
      ctx.arc(origin.x,origin.y,g.range,g.shape==='cone'?heading-half:0,g.shape==='cone'?heading+half:2*Math.PI)
      ctx.closePath()
    }
  }
  return {contains,trace}
}
export function getTargetsInShape<T extends Point>(origin: Point, aim: T, g: Geometry, ordered: T[]): T[] {
  if (g.shape==='single') return distance(origin,aim)<=g.range ? [aim] : []
  const hits = ordered.filter(footprint(origin,aim,g).contains)
  return g.shape==='multi' ? hits.slice(0,g.count ?? 3) : hits
}
export function drawRangeIndicator(ctx: CanvasRenderingContext2D,origin: Point,aim: Point,g: Geometry,color: string,targets: Point[]=[], strike=false) {
  ctx.save()
  ctx.strokeStyle=color
  ctx.fillStyle=color
  if (!strike && ['cone','line','circleTarget'].includes(g.shape)) {
    ctx.setLineDash([4,5])
    ctx.beginPath()
    ctx.arc(origin.x,origin.y,g.range,0,2*Math.PI)
    ctx.stroke()
    ctx.setLineDash([])
  }
  footprint(origin,aim,g).trace(ctx)
  ctx.globalAlpha=strike?.28:.14
  ctx.fill()
  ctx.globalAlpha=strike?.95:.73
  ctx.lineWidth=strike?3:1.5
  ctx.stroke()
  if (g.shape==='multi' || (strike && g.shape==='single')) {
    for (const p of targets) {
      ctx.beginPath()
      if (strike) ctx.moveTo(origin.x,origin.y),ctx.lineTo(p.x,p.y)
      ctx.moveTo(p.x+7,p.y)
      ctx.arc(p.x,p.y,7,0,2*Math.PI)
      ctx.stroke()
    }
  }
  ctx.restore()
}
