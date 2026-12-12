let audio:AudioContext|undefined
export function armAudio(){try{audio??=new AudioContext();if(audio.state==='suspended')void audio.resume()}catch{/* Audio is optional. */}}
export function cue(kind:'cast'|'attack'|'click'){
  if(!audio||audio.state!=='running')return
  const osc=audio.createOscillator(),gain=audio.createGain(),now=audio.currentTime
  osc.type=kind==='attack'?'triangle':'sine'
  osc.frequency.setValueAtTime(kind==='cast'?180:kind==='attack'?420:560,now)
  osc.frequency.exponentialRampToValueAtTime(kind==='cast'?510:kind==='attack'?82:350,now+.12)
  gain.gain.setValueAtTime(kind==='attack'?.024:.055,now)
  gain.gain.exponentialRampToValueAtTime(.001,now+.15)
  osc.connect(gain).connect(audio.destination);osc.start();osc.stop(now+.16)
}
