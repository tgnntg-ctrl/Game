import {odds,banners,type BannerId} from '../src/game/Gacha.ts'
for(const id of Object.keys(banners) as BannerId[]){
  const rounds=Math.max(banners[id].featured.length,banners[id].secrets.length)
  for(let round=0;round<rounds;round++){
    console.log('\n'+id.toUpperCase()+' · ROTATION '+(round+1))
    for(const r of odds(id,round))console.log(r.unit.rarity.padEnd(10),r.unit.name,r.pct.toFixed(5)+'%',r.featured?'RATE UP':'')
    console.log('TOTAL',odds(id,round).reduce((n,r)=>n+r.pct,0).toFixed(6)+'%')
  }
}
