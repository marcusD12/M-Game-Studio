'use strict';
const C=require('./creek'),P=require('./performance'),assert=require('node:assert/strict');
function run(wet){
 const s=C.fresh(wet),events=[];let start,braking,slip=0;
 for(let i=0;i<1800;i++){
  if(i===1320)start=s.y;
  C.step(s,C.demo(i));events.push(...s.events);
  assert(Number.isFinite(s.follow)&&Math.abs(s.follow-(s.inside?s.y:s.py))<.55&&s.marks.length<=12);
  if(i===1450)braking=s.y-start;
  if(i===1350)assert(s.inside&&s.brake);
  if(i>1320)slip=Math.max(slip,s.slip);
  assert(s.v>=0&&s.v<=5.4&&Math.abs(s.hem)<=.06&&Math.abs(s.lat)<=.24&&Math.abs(s.pitch)<.1);
  assert(Object.values(s.face).every(v=>v>=0&&v<=1));
 }
 assert(!s.inside&&!s.on&&s.v===0);
 for(let [k,n] of Object.entries({footstep:10,door:2,shift:2,splash:wet?2:0,start:1}))assert.equal(events.filter(e=>e.type===k).length,n);
 return {braking,slip,events};
}
let wet=run(1),dry=run(0);
assert(wet.braking>dry.braking&&wet.slip>dry.slip);
assert.deepEqual(wet.events,run(1).events);
const s=C.fresh();C.step(s,{enter:true,start:true});assert(!s.on&&!s.inside);
s.inside=true;s.v=2;C.step(s);C.step(s,{enter:true});assert(s.inside);
let pos=P.spatial([2,0,0],[0,0,0],[1,0,0],.48);assert.deepEqual(pos,[1,2,.48]);
let fire=P.actor(C,s);
for(let f of ['idle','footstep','aggro','attack','impact'])assert(fire(f,1,pos,'steel'));
assert(!fire('aggro',2,pos));assert(!fire('hit',2,pos));assert(fire('hit',2,pos,'cloth',true));
assert(!fire('hit',2,pos,'cloth',true));assert(fire('death',3,pos));assert(!fire('attack',4,pos));
let strip=P.strip([0,0,1]),points;
for(let i=0;i<300;i++)points=strip([0,0,1],[4,0,0],1,[[0,0,.8,.046]]);
assert(points.every(p=>Math.hypot(p[0],p[1],p[2]-.8)>.0459));
assert(points.at(-1)[0]>.01);assert.deepEqual(strip([8,1,1])[0],[8,1,1]);
let mesh={morphTargetDictionary:{eyeBlinkLeft:0,jawOpen:1},morphTargetInfluences:[0,0]};
assert.equal(P.face(mesh,{blink:1,jaw:.1,brow:.3,eyes:0}).length,6);
assert.deepEqual(mesh.morphTargetInfluences,[1,.1]);
assert.equal(C.mixer,undefined);
console.log(JSON.stringify({wetBrakingTrailMetres:wet.braking,dryBrakingTrailMetres:dry.braking,events:wet.events},null,2));

// Keyboard focus loss, touch release, brake without throttle, and normal inputs.
for(const input of [{},{brake:true},{go:false},{go:true}]){
 const car=C.fresh();car.inside=true;
 C.step(car,{start:true,...input});
 assert.equal(car.load,input.go?1:0);
 for(let i=0;i<120;i++)C.step(car,{go:true});
 assert(car.v>0&&[car.v,car.rpm,car.load,car.pitch,car.y,car.follow].every(Number.isFinite));
}
for(const size of [512,15000]){
 const ring=C.recent(size);
 assert.deepEqual(ring.snapshot(),{values:[],total:0,dropped:0});
 for(let i=0;i<3*size+19;i++)ring.push(i);
 const w=ring.snapshot();
 assert.equal(w.total,3*size+19);assert.equal(w.dropped,2*size+19);
 assert.equal(w.values.length,size);assert(w.values.every((v,i)=>v===i+w.dropped));
}
// A moving pin and two rounded contact proxies. A seam cannot test full-surface folds.
function drape(wet){
 const chain=P.strip([0,0,1],.5,19),hits=[0,0];
 let peak=0,end;
 for(let i=0;i<720;i++){
  const t=i/120,pin=[.035*Math.sin(t*5),0,1];
  const shapes=[[.105,.015,.78,.062],[.2+.02*Math.sin(t*3),-.01,.65,.053]];
  const points=chain(pin,[i<330?8:0,0,0],wet,shapes);
  assert.deepEqual(points[0],pin);
  for(const [x,y,z] of points.slice(1))shapes.forEach(([a,b,c,r],n)=>{
   const distance=Math.hypot(x-a,y-b,z-c);
   assert(distance>=r-1e-8);
   if(distance<=r+1e-6)hits[n]++;
  });
  end=points.at(-1)[0];if(i<330)peak=Math.max(peak,end);
 }
 assert(hits[0]>0&&Math.abs(end)<.04);
 if(!wet)assert(hits[1]>0);
 return peak;
}
assert(drape(0)>drape(1));
console.log('Sparse ignition, rolling capture windows and moving cloth contacts passed');
