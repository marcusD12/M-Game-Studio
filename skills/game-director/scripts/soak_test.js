'use strict';
// Accelerated simulation only. No rendering, real device input or audio playback.
const C=require('./creek'), assert=require('node:assert/strict');
const reference=[],samples=[];
let ticks=0;
for(let round=0;round<480;round++){
 const wet=round%2,s=C.fresh(wet),events=[];
 for(let i=0;i<1800;i++){
  C.step(s,C.demo(i));ticks++;
  assert(Number.isFinite(s.follow)&&Number.isFinite(s.v)&&s.marks.length<=12);
  for(const e of s.events)events.push([s.n,e.type]);
 }
 assert(!s.inside&&!s.on&&s.v===0);
 const signature=JSON.stringify([s,events]);
 if(round<2)reference.push(signature);
 else assert.equal(signature,reference[wet]);
 if(round%40===39)samples.push(process.memoryUsage().heapUsed);
}
console.log(JSON.stringify({ticks,simulatedSeconds:ticks*C.dt,rounds:480,heapBytes:samples}));
