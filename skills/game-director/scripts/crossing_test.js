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
