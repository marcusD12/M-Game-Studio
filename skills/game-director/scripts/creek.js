// Fixed 120 Hz, SI units. Low-speed, forward only, guided single track.
'use strict';
const Creek=(()=>{
const dt=1/120,clamp=(x,l=0,h=1)=>Math.max(l,Math.min(x,h)),trail=y=>2.3*Math.sin(.137*y)-.315*y*Math.exp(-Math.abs(y)/12);
const bank=Object.fromEntries('idle footstep aggro attack hit death impact door start shift splash stop'.split(' ').map(k=>[k,true]));
function fresh(wet=1){
 return {n:0,follow:0,marks:[],y:6.12,py:0,walk:0,v:0,lat:0,steer:0,wet:clamp(wet),inside:false,on:false,brake:false,rpm:0,gear:1,slip:0,spin:0,pitch:0,rate:0,hem:0,hemV:0,events:[],previous:{},pool:false,face:{},load:0};
}
function cue(s,type,pan=0,distance=1,wall=0,surface='air'){
 if(!Object.hasOwn(bank,type))throw Error('Unknown cue '+type);
 s.events.push({type,pan:clamp(pan,-1,1),gain:1/Math.max(1,distance),wall:clamp(wall),surface,at:s.n});
}
function demo(n){return {go:n<645||(n>=840&&n<1320),enter:n===699||n===1572,start:n===770,brake:n>=1320&&n<1550,steer:n>1050&&n<1100?.35:0}}
function step(s,k={}){
 s.events.length=0;
 const edge=name=>k[name]&&!s.previous[name],t=s.n*dt;
 if(edge('enter')&&s.v<.02&&(s.inside||Math.abs(s.py-s.y)<.96)){
  s.inside=!s.inside;s.py=s.y;s.on=false;s.walk=0;s.v=0;cue(s,'door',-.35);
 }
 if(s.inside&&edge('start')&&s.v<.02){s.on=!s.on;cue(s,s.on?'start':'stop')}
 if(!s.marks)s.marks=[];
 const before=s.walk;
 if(!s.inside){
  const dy=clamp(s.y+.3-s.py,0,k.go?dt*1.14:0);s.py+=dy;s.walk+=dy;
  if(Math.floor(s.walk/.57+1e-8)>Math.floor(before/.57+1e-8))cue(s,'footstep',Math.floor(s.walk/.57+1e-8)%2?.2:-.2,1,0,s.wet>.3?(s.py>3?'mud':'water'):'dirt');
  if(s.events.some(e=>e.type==='footstep')){
   s.marks.push([trail(s.py)-1.4*Math.min(1,s.py/4+.14)+s.events.at(-1).pan*.55,s.py+.17,s.n/120]);
   if(s.marks.length>12)s.marks.shift();
  }
  if(s.n%381===320)cue(s,'idle');
 }
 const walkSpeed=(s.walk-before)/dt;
 // Damped secondary motion. Bind to the free edge of a garment on a suitable mesh.
 s.hemV+=dt*(88*(-.028*walkSpeed+.009*Math.sin(t*5)+.011*Math.sin(11*s.walk)-s.hem)-13*s.hemV);
 s.hem=clamp(s.hem+s.hemV*dt,-.06,.04);
 const look=clamp(1-Math.abs(t%4.8-2.8)*1.5);
 s.face={blink:clamp(1-Math.abs(t%3.73-2.2)*12),eyes:look*.24,head:clamp(1-Math.abs((t-.12)%4.8-2.8)*1.5)*.13,brow:clamp(.15*s.v),jaw:.03+.02*Math.sin(t*2.7)};
 s.brake=s.inside&&(!!k.brake||s.y>22);
 s.load=s.inside&&s.on&&k.go&&!s.brake ? 1 : 0;
 const pool=s.wet>.2&&((s.y>10&&s.y<12)||(s.y>16&&s.y<17));
 if(pool&&!s.pool&&s.v>.8)cue(s,'splash',.18);
 s.pool=pool;
 s.steer+=((s.inside?clamp(k.steer||0,-1,1):0)-s.steer)*dt*6;
 const bend=(trail(s.y+.5)-2*trail(s.y)+trail(s.y-.5))*4;
 const grip=9.81*(.84-.38*s.wet-(pool?.16:0));
 const lateral=clamp(s.v*s.v*(bend+s.steer*.12),-grip,grip);
 const available=Math.sqrt(Math.max(0,grip*grip-lateral*lateral));
 const force=s.load*3.1*clamp(1-s.v/5.4)-(s.brake?8:.38)-.008*s.v*s.v;
 const a=clamp(force,-available,available);
 s.slip=clamp((Math.abs(force)-available)/grip)*clamp(s.v*2);
 s.v=clamp(s.v+dt*a,0,5.4);
 s.lat=clamp(s.lat+s.steer*s.v*dt*.3,-.24,.24);
 s.y=Math.min(26,s.y+s.v*dt/Math.hypot(1,(trail(s.y+.1)-trail(s.y-.1))*5));
 if(s.y>=26)s.v=0;
 s.spin+=dt*s.v/.455*(1+s.slip*(s.brake?-.76:.33));
 const last=s.gear;s.gear=s.v>3.1?2:s.v<2.1?1:last;
 if(last!==s.gear&&s.on)cue(s,'shift');
 s.rpm+=((s.on?Math.max(820+s.load*190,s.v*60/(2*Math.PI*.455)*(s.gear===1?25:16)):0)-s.rpm)*dt*14;
 s.rate+=dt*(95*((s.v>0?a*.005:0)+.004*Math.sin(5*s.y)*s.v*.25-s.pitch)-14*s.rate);
 s.pitch+=dt*s.rate;
 const target=s.inside?s.y:s.py;
 if(s.prevSeat!==s.inside)s.follow=target;
 s.prevSeat=s.inside;s.follow+=(target-s.follow)*(1-Math.exp(-dt*10));s.previous={...k};s.n++;return s;
}
// Retain the newest data, plus full-run counts. O(1) updates, ordered snapshots.
function recent(limit){
 if(!Number.isSafeInteger(limit)||limit<1)throw RangeError('window size');
 let total=0;
 const data=[];
 return {
  push(value){data[total++%limit]=value},
  snapshot(){
   const dropped=Math.max(0,total-limit),start=dropped%limit;
   return {total,dropped,values:data.slice(start).concat(data.slice(0,start))};
  }
 };
}
return {step,fresh,dt,demo,cue,trail,bank,recent};
})();
if(typeof module!=='undefined')module.exports=Creek;
