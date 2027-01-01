'use strict';
// Engine adapters. Coordinates must use a consistent 3D basis and metres.
const PerformanceRig=(()=>{
 const sat=x=>Math.max(0,Math.min(x,1));
 function spatial(position,listener,right,obstruction=0){
  const v=position.map((x,i)=>x-listener[i]);
  const d=Math.hypot(...v),r=Math.hypot(...right);
  if(!Number.isFinite(d+r)||!r||v.length!==3||right.length!==3)throw Error('listener basis');
  return [d?v.reduce((s,x,i)=>s+x*right[i],0)/(d*r):0,d,sat(obstruction)];
 }
 // Server or local authoritative events. Use one token per action and separate impact contacts.
 function actor(C,s){
  let alive=true,angry=false;const seen=new Set();
  return (type,id,pos,material,personHit=false)=>{
   const key=type+'/'+id;
   if(!alive||seen.has(key)||id==null)return false;
   if(type==='calm'){angry=false;return true}
   if(type==='aggro'&&angry)return false;
   if(type==='aggro')angry=true;
   if(type==='hit'&&!personHit)return false;
   if(type==='death')alive=false;
   C.cue(s,type,...pos,material);
   seen.add(key);if(seen.size>256)seen.delete(seen.values().next().value);
   return true;
  };
 }
 // Expect a Three.js-compatible mesh with existing targets. Preserve unrelated speech shapes.
 function face(mesh,pose,weight=1){
  const missing=[],v=mesh.morphTargetInfluences,d=mesh.morphTargetDictionary;
  for(const [name,value] of Object.entries({eyeBlinkLeft:pose.blink,eyeBlinkRight:pose.blink,
     eyeLookOutRight:Math.max(pose.eyes,0),eyeLookInLeft:Math.max(pose.eyes,0),
     eyeLookInRight:Math.max(-pose.eyes,0),eyeLookOutLeft:Math.max(-pose.eyes,0),
     browInnerUp:pose.brow,jawOpen:pose.jaw})){
    let i=d?.[name];
    if(!Number.isInteger(i)||i<0||i>=(v?.length||0)||!Number.isFinite(value)){missing.push(name);continue}
    v[i]+=sat(weight)*(sat(value)-v[i]);
  }
  return missing;
 }
 // One vertical strip per seam, Verlet distance constraints plus body sphere collisions.
 function strip(anchor,length=.32,count=7){
  if(!(length>0)||!Number.isInteger(count)||count<2||count>128)throw Error('strip dimensions');
  let ds=length/(count-1),p=Array.from({length:count},(_,i)=>[anchor[0],anchor[1],anchor[2]-i*ds]),old=p.map(x=>x.slice());
  function tick(pin,wind=[0,0,0],wet=0,body=[]){
   if(Math.hypot(...pin.map((x,k)=>x-p[0][k]))>length){
    p=p.map((_,i)=>[pin[0],pin[1],pin[2]-ds*i]);old=p.map(x=>x.slice());
   }
   p[0]=pin.slice();
   for(let i=1;i<count;i++){
    let a=p[i],b=old[i];old[i]=a;
    p[i]=a.map((x,k)=>x+(x-b[k])*(.982-.045*sat(wet))+(wind[k]/(1+sat(wet))-(k===2?9.81:0))/14400);
   }
   for(let j=0;j<7;j++)for(let i=1;i<count;i++){
    let a=p[i-1],b=p[i],d=b.map((x,k)=>x-a[k]);
    let factor=1-ds/Math.max(1e-8,Math.hypot(...d));
    for(let k=0;k<3;k++){
     if(i>1)a[k]+=.5*d[k]*factor;
     b[k]-=(i>1?.5:1)*d[k]*factor;
    }
    project(b);
   }
   // The next link can move a previously corrected bead back into a collider.
   // Finish on contacts, leaving the authored anchor fixed.
   if(body.length)for(let i=1;i<count;i++)project(p[i]);
   function project(b){
    for(const [x,y,z,r] of body){
     const dx=b[0]-x,dy=b[1]-y,dz=b[2]-z,d2=dx*dx+dy*dy+dz*dz;
     if(r<=0||d2>=r*r)continue;
     if(!d2){b[0]=x+r;continue}
     const k=r/Math.sqrt(d2);
     b[0]=x+k*dx;b[1]=y+k*dy;b[2]=z+k*dz;
    }
   }
   return p.map(x=>x.slice());
  }
  return tick;
 }
 return {spatial,actor,face,strip};
})();
if(typeof module!=='undefined')module.exports=PerformanceRig;
