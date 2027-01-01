'use strict';
// Web Audio. Right, up, negative forward, in metres relative to the listener.
async function creekSound(ctx,takes=globalThis.CreekTakes){
 const clips={};
 const names=['forest','stream','shut','latch','ignite','pull','idle','spray',...Array.from({length:7},(_,i)=>'boot'+i)];
 await Promise.all(names.map(async n=>{
  if(!takes?.[n])throw Error('Missing sound '+n);
  const buffer=await ctx.decodeAudioData(Uint8Array.from(atob(takes[n]),c=>c.charCodeAt(0)).buffer);
  if(buffer.duration<.25)throw Error('Truncated '+n);
  clips[n]=buffer;
 }));
 const gain=(dst,v=1)=>{const a=ctx.createGain();a.gain.value=v;a.connect(dst);return a};
 const limiter=ctx.createDynamicsCompressor();limiter.threshold.value=-9;limiter.ratio.value=5;limiter.knee.value=6;limiter.attack.value=.003;limiter.release.value=.14;const trim=ctx.createGain();trim.gain.value=.83;limiter.connect(trim);trim.connect(ctx.destination);
 const master=gain(limiter,1),cabin=ctx.createBiquadFilter();cabin.type='lowpass';cabin.frequency.value=18500;cabin.Q.value=-4;cabin.connect(master);
 const weather=gain(cabin),fx=gain(master),live=new Set(),counts={};
 let idle,pull,stream,last=-1,boot=0,spinTime=-10,origin;
 function play(k,dst,t,v,loop=false,pos=null,speed=1){
  let a=ctx.createBufferSource(),g=gain(dst,v),p;
  if(pos){
   p=ctx.createPanner();p.panningModel='HRTF';p.distanceModel='inverse';p.refDistance=1.5;p.rolloffFactor=.55;
   p.positionX.value=pos[0];p.positionY.value=pos[1];p.positionZ.value=pos[2];a.connect(p);p.connect(g);
  }else a.connect(g);
  a.buffer=clips[k];a.loop=loop;a.playbackRate.value=speed;
  a.start(t);live.add(a);counts[k]=(counts[k]||0)+1;
  a.onended=()=>{live.delete(a);a.disconnect();p?.disconnect();g.disconnect()};
  return {a,g,p};
 }
 const ramp=(param,v,t,d=.055)=>param.setTargetAtTime(v,t,d);
 function tick(s,t=ctx.currentTime){
  if(last===s.n)return;
  last=s.n;
  if(!idle){
   origin=t;play('forest',weather,t,.61,true);
   stream=play('stream',weather,t,.74,true,[4,-1,-6]);
   idle=play('idle',fx,t,0,true,[.15,-.6,-1.7]);
   pull=play('pull',fx,t,0,true,[-.35,-.65,1.8]);
  }
  for(const e of s.events){
   if(e.type==='footstep'){
    let i=[0,3,1,6,2,5,4][boot++%7];
    play('boot'+i,fx,t,.93,false,[e.pan*2,-1.36,-.67],e.surface==='mud'?.925:1.04);
   }
   if(e.type==='door'){
    play('latch',fx,t,.56,false,[-.95,0,-.32]);
    play('shut',fx,t+.22,.93,false,[-1.1,-.28,-.3],s.inside?1:.93);
   }
   if(e.type==='start'){spinTime=t;play('ignite',fx,t,.82,false,[0,-.5,-1.6])}
   if(e.type==='splash')play('spray',weather,t,1.36,false,[s.y<14?1.52:-1.52,-.72,-.55],s.y<14?1:.88);
  }
  if(s.n%4===0||s.events.length||t===origin){
   const y=s.inside?s.y:s.py,run=s.on&&t-spinTime>1.38;
   ramp(stream.p.positionZ,y-9,t);ramp(stream.p.positionX,3.8-Creek.trail(y),t);
   ramp(weather.gain,s.inside?.51:1,t,.105);
   ramp(cabin.frequency,s.inside?1750:18500,t,.065);
   ramp(idle.g.gain,run?.61-.34*s.load:0,t,.11);
   ramp(pull.g.gain,run?.048*s.v+.28*s.load:0,t,.105);
   ramp(pull.a.playbackRate,.78+.000265*s.rpm,t,.075);
   ramp(idle.a.playbackRate,.87+.00013*s.rpm,t);
  }
 }
 function reset(){
  const now=ctx.currentTime;
  for(const a of live)a.stop(now);
  live.clear();
  for(const name of Object.keys(counts))delete counts[name];
  // Clear automation left by a prior cabin, even when scheduled in advance.
  for(const [param,value] of [[weather.gain,1],[cabin.frequency,18500]]){
   param.cancelScheduledValues(now);
   param.setValueAtTime(value,now);
  }
  idle=pull=stream=null;last=-1;boot=0;spinTime=-10;
 }
 return {tick,reset,counts,master,weather,fx,mute:v=>ramp(master.gain,v?0:1,ctx.currentTime,.012)};
}
