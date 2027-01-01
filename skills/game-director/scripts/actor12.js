'use strict';
// Listener-relative metres [+right,+up,-forward]. One receiver per actor or projectile.
async function fieldVoices(ctx,output=ctx.destination,takes=globalThis.CreekTakes){
 const clips={},live=new Set(),keys=['idleAnimal','aggro','attack','hit','death','impact','boot0','boot1','boot2','boot3','boot4','boot5','boot6'];
 await Promise.all(keys.map(async k=>{
  if(!takes?.[k])throw Error('Missing Foley: '+k);
  clips[k]=await ctx.decodeAudioData(Uint8Array.from(atob(takes[k]),c=>c.charCodeAt(0)).buffer);
 }));
 let foot=0;
 function emitter(){
  let dead=false,alert=false,previous=new Set();
  return function emit(type,id,xyz,opts={}){
   if(type==='calm'){alert=false;return false}
   if(id==null||dead||previous.has(type+':'+id)||(type==='aggro'&&alert)||(type==='hit'&&!opts.confirmed))return false;
   if(!Array.isArray(xyz)||xyz.length!==3||!xyz.every(Number.isFinite))throw Error('Invalid emitter');
   if(opts.at!==undefined&&(!Number.isFinite(opts.at)||opts.at<0))throw Error('Invalid cue time');
   if(opts.wall!==undefined&&!Number.isFinite(opts.wall))throw Error('Invalid obstruction');
   const name=type==='idle'?'idleAnimal':type==='footstep'?'boot'+(foot++%7):type;
   if(!Object.hasOwn(clips,name))return false;
   if(type==='death')dead=true;
   if(type==='aggro')alert=true;
   previous.add(type+':'+id);if(previous.size>256)previous.delete(previous.values().next().value);
   if(live.size>=24){
    const first=live.values().next().value;first.stop();live.delete(first);
   }
   const a=ctx.createBufferSource(),p=ctx.createPanner(),f=ctx.createBiquadFilter(),g=ctx.createGain();
   const wall=Math.min(1,Math.max(0,opts.wall||0));
   p.panningModel='HRTF';p.distanceModel='inverse';p.refDistance=1.5;
   p.positionX.value=xyz[0];p.positionY.value=xyz[1];p.positionZ.value=xyz[2];
   f.type='lowpass';f.frequency.value=18500*Math.pow(.065,wall);f.Q.value=-4;
   g.gain.value=(1-wall*.6)*.77;
   a.buffer=clips[name];a.connect(f);f.connect(p);p.connect(g);g.connect(output);
   live.add(a);a.onended=()=>{live.delete(a);for(const n of [a,f,p,g])n.disconnect()};
   a.start(opts.at??ctx.currentTime);return true;
  }
 }
 return {emitter,clear(){for(const a of live)a.stop();live.clear()}};
}
