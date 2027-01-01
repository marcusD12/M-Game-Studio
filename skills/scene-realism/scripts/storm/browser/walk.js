'use strict';
const vs=`#version 300 es
precision highp float;
precision highp int;
layout(location=0) in vec3 point;
layout(location=1) in vec4 normalID;
layout(location=2) in vec2 st;
layout(location=3) in vec4 a;
layout(location=4) in vec4 b;
layout(location=5) in vec4 c;
layout(location=6) in vec3 skin;
layout(location=7) in vec3 deform;
uniform vec4 eye[3];
uniform vec2 bend;
uniform int mode,pass;
uniform float height,seed;
out vec3 pos,N;
out vec2 uv;
flat out int surface;
out vec3 lit;
void main(){
 if(pass==3){
  vec2 f=vec2(gl_VertexID==1?3.:-1.,gl_VertexID==2?3.:-1.);
  gl_Position=vec4(f,.999999,1.);
  pos=f.x*.99979*eye[0].xyz+f.y*.62487*eye[1].xyz-eye[2].xyz;
  surface=0;N=vec3(0,0,1);uv=f;lit=vec3(0);return;
 }
 vec3 p=mode==1?skin/2048.:point;
 vec3 n=mode==1?deform/32767.:normalID.xyz/127.;
 if(mode==2){
  float h=max(p.z/height,0.);
  float q=clamp((length(p.xy)-(height<5.?.05:.24))*.55,0.,1.)*min(1.,h*7.);
  p+=vec3(cos(seed),sin(seed),-.012*h)*pow(h,1.8)*(height<5.?.096:.34)*bend.x+
     q*bend.y*vec3(.052*cos(p.y*4.+p.z*.5),.041*sin(p.x*3.+p.y*2.),.077*cos(p.x*2.+p.z+p.y*1.6));
 }
 vec4 v=vec4(p,1.);
 pos=vec3(dot(a,v),dot(b,v),dot(c,v));N=vec3(dot(a.xyz,n),dot(b.xyz,n),dot(c.xyz,n));
 surface=int(normalID.w);uv=st;
 vec3 d=pos-vec3(0.,8.,.1);
 lit=vec3(dot(d,normalize(vec3(.81,.49,0.)))/17.,dot(d,normalize(vec3(.30,-.49,.94)))/17.,-dot(d,normalize(vec3(-.49,.81,.71)))/34.);
 if(pass==2){gl_Position=vec4(lit,1.);return;}
 vec4 m=vec4(pos,1.);
 if(pass==1)m.z=-.024-pos.z;
 vec3 q=vec3(dot(eye[0],m),dot(eye[1],m),dot(eye[2],m));
 gl_Position=vec4(q.x*1.00021,q.y*1.60033,-q.z*1.00116-.13998,-q.z);
}`;
const fs=`#version 300 es
precision highp float;
precision highp int;
precision highp sampler2DArray;
precision highp sampler2DShadow;
uniform sampler2DArray tex,bump;
uniform sampler2D sky,mirror;
uniform sampler2DShadow shadows;
uniform vec4 palettes[17];
uniform int pass,wet;
uniform vec3 camera,bootA,bootB;
uniform float tick;
uniform vec2 size;
in vec3 pos,N,lit;
in vec2 uv;
flat in int surface;
out vec4 color;
float sat(float v){return clamp(v,0.,1.);}
vec3 env(vec3 d){
 vec2 p=vec2(.5-(atan(d.y,d.x)-1.71)*.159155,.5+asin(clamp(d.z,-1.,1.))*.31831);
 vec3 t=texture(sky,p).rgb;
 return t*t*vec3(3.9,4.98,6.);
}
float path(float y){return 2.3*sin(.137*y)-.315*y*exp(-abs(y)/12.);}
vec3 grade(vec3 v){
 float b=sat(dot(v,vec3(.213,.715,.072)));
 v*=mix(vec3(.88,1.01,1.09),vec3(1.09,1.035,.96),b);
 v=max(v,vec3(0.));
 return sqrt(clamp(v*(2.51*v+.03)/(v*(2.43*v+.59)+.14),0.,1.));
}
void main(){
 if(pass==3){
  vec3 ray=normalize(pos);
  float glare=pow(sat(dot(ray,normalize(vec3(-.35,1.,.112)))),22.);
  vec3 fog=mix(vec3(.28,.39,.45),vec3(1.15,.88,.59),glare);
  vec2 v=gl_FragCoord.xy/size-.5;
  color=vec4(grade(mix(fog,env(ray)*.61,smoothstep(.04,.31,ray.z))*(1.08-.56*dot(v,v))),1.);
  return;
 }
 if(pass==2){color=vec4(0.);return;}
 if(pass==1&&pos.z<-.011)discard;
 vec3 dir=pos-camera;
 if(pass==1)dir.z=pos.z+.024+camera.z;
 float dist=length(dir);dir/=dist;
 int m=surface;
 if(m==17){color=vec4(.71,.81,.86,.46*sat((dist-1.)*.6)*sat(1.-dist/24.));return;}
 vec3 n=normalize(N);if(dot(n,dir)>0.)n=-n;
 float lateral=pos.x-path(pos.y);
 vec2 p=m==5?vec2(lateral,pos.y):uv;
 if(m==6)p+=vec2(.147,.05)*tick;
 vec3 u=vec3(p/palettes[m].w,float(m));
 vec4 data=texture(tex,u);
 vec2 t=2.*texture(bump,u).xy-1.;
 vec3 albedo=data.rgb*data.rgb*palettes[m].rgb;
 if(m==5){
  float e=smoothstep(1.21,1.77,abs(lateral)+.13*sin(9.*p.y+6.*p.x)+.067*cos(17.*p.y-p.x));
  vec3 moss=vec3(pos.xy/2.14,4.);
  vec4 ground=texture(tex,moss);
  albedo=mix(albedo,ground.rgb*ground.rgb*palettes[4].rgb,e);
  t=mix(t,texture(bump,moss).xy*2.-1.,e);
 }
 vec3 tangent=normalize(cross(abs(n.y)>.94?vec3(1,0,0):vec3(0,1,0),n));
 n=normalize(n+(tangent*t.x+cross(n,tangent)*t.y)*(m==6?.3:.56));
 vec3 sun=normalize(vec3(-.49,.81,.71));
 float shade=.68;
 vec3 sh=lit*.5+.5;
 if(max(abs(lit.x),abs(lit.y))<.998&&abs(lit.z)<.998){
  sh.z-=.00135;
  shade=.21+.79*texture(shadows,sh);
 }
 float l=sat(dot(n,sun));bool leaf=m==1||m==2||m==3||m==13;
 if(leaf)l=.25+.75*abs(dot(n,sun));
 float pool=.65+.19*sin(pos.x*1.53+pos.y*.89)+.12*sin(pos.x*3.58-pos.y*.68);
 vec3 c=albedo*(vec3(.665,.855,1.065)*(.28+.26*sat(n.z))+vec3(1.27,1.,.72)*l*shade*pool*1.19);
 if(m==4||m==5||m==7||m==0)c*=.77+.13*pool;
 if(m==5){
  vec3 v=(pos-bootA)*vec3(6.,4.,4.);vec3 w=(pos-bootB)*vec3(6.,4.,4.);
  c*=1.-.78*exp(-min(dot(v,v),dot(w,w)));
 }
 if(m==4)c*=.55;
 if(m==1||m==2)c*=.72;
 if(m==10)c*=1.24;
 if(m==6){
  vec3 r=reflect(dir,n);
  vec3 refl=env(r)*.65;
  if(wet==1&&pass==0){
   vec4 blit=texture(mirror,gl_FragCoord.xy/size+t*.016);
   refl=mix(refl,blit.rgb*blit.rgb*2.,blit.a);
  }
  c=mix(c*.43,refl,.26+.66*pow(1.-sat(-dot(n,dir)),5.));
 }else{
  float a=max(.15,data.a*.68);
  c+=vec3(1.,.89,.76)*(.094*shade*pow(sat(dot(n,normalize(sun-dir))),5.4/(a*a)));
 }
 float noise=.99+.126*sin(.57*pos.x+.42*pos.y+1.93*tick)+.124*cos(.33*pos.x-.21*pos.y);
 float trans=exp(-max(0.,dist-7.)*.053*max(.35,1.-.063*pos.z)*noise);
 vec3 fog=mix(vec3(.28,.39,.45),vec3(1.15,.88,.59),pow(sat(dot(dir,normalize(vec3(-.35,1.,.112)))),22.));
 c=mix(fog,c,trans);
 vec2 xy=gl_FragCoord.xy/size-.5;
 color=pass==1?vec4(sqrt(max(c*.5,vec3(0))),1.):vec4(grade(c*(1.08-.56*dot(xy,xy))),1.);
}`;
const id=s=>document.getElementById(s), statusNode=id('read'), log=id('log'),canvas=id('view');
const stopWith=e=>{statusNode.textContent='Review stopped';log.textContent=String(e);console.error(String(e))};
async function run(){
 const g=canvas.getContext('webgl2',{alpha:false,antialias:true,powerPreference:'high-performance'});
 if(!g)throw Error('This review needs a WebGL 2 browser. Check hardware acceleration and reopen.');
 const debug=g.getExtension('WEBGL_debug_renderer_info');
 const hardware=debug?g.getParameter(debug.UNMASKED_RENDERER_WEBGL):g.getParameter(g.RENDERER);
 const software=/swiftshader|llvmpipe|software rasterizer/i.test(hardware);
 const timer=g.getExtension('EXT_disjoint_timer_query_webgl2');
 const prog=g.createProgram();
 for(const [type,src] of [[g.VERTEX_SHADER,vs],[g.FRAGMENT_SHADER,fs]]){
  const shader=g.createShader(type);g.shaderSource(shader,src);g.compileShader(shader);
  if(!g.getShaderParameter(shader,g.COMPILE_STATUS))throw Error(g.getShaderInfoLog(shader));
  g.attachShader(prog,shader);
 }
 g.linkProgram(prog);
 if(!g.getProgramParameter(prog,g.LINK_STATUS))throw Error(g.getProgramInfoLog(prog));
 g.useProgram(prog);g.enable(g.DEPTH_TEST);
 const u=Object.fromEntries(['tex','bump','sky','mirror','shadows','eye','camera','palettes','tick','mode','pass','bend','height','seed','wet','size','bootA','bootB'].map(k=>[k,g.getUniformLocation(prog,k)]));
 const buffer=new Uint8Array(SHOT.bytes);
 let head=0;
 for(let i=0;i<DATA.length;i++){
  const raw=atob(DATA[i]),comp=new Uint8Array(raw.length);DATA[i]='';
  for(let j=0;j<raw.length;j++)comp[j]=raw.charCodeAt(j);
  const bytes=new Uint8Array(await new Response(new Blob([comp]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());
  buffer.set(bytes,head);head+=bytes.length;
  if(i%8===0)statusNode.textContent='Loading forest · '+Math.round(100*head/buffer.length)+'%';
 }
 if(head!==SHOT.bytes)throw Error('The local data is incomplete. Extract the full archive.');
 const arr=g.TEXTURE_2D_ARRAY,T=g.TEXTURE_2D;
 const setTex=(idx,target,texture)=>{g.activeTexture(g.TEXTURE0+idx);g.bindTexture(target,texture)};
 function texture(i,key,target,mode=g.LINEAR){
  const t=g.createTexture();setTex(i,target,t);g.uniform1i(u[key],i);
  g.texParameteri(target,g.TEXTURE_MIN_FILTER,mode);g.texParameteri(target,g.TEXTURE_MAG_FILTER,g.LINEAR);
  return t;
 }
 g.uniform4fv(u.palettes,SHOT.materials.flat());
 const aniso=g.getExtension('EXT_texture_filter_anisotropic');
 for(const [i,name,where,stride,fmt,typ] of [[0,'tex',SHOT.color,4,g.RGBA8,g.RGBA],[1,'bump',SHOT.normal,2,g.RG8,g.RG]]){
  texture(i,name,arr,g.LINEAR_MIPMAP_LINEAR);
  g.texImage3D(arr,0,fmt,512,512,17,0,typ,g.UNSIGNED_BYTE,buffer.subarray(where,where+512*512*17*stride));
  g.generateMipmap(arr);
  if(aniso&&!software)g.texParameterf(arr,aniso.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(4,g.getParameter(aniso.MAX_TEXTURE_MAX_ANISOTROPY_EXT)));
 }
 texture(2,'sky',T,g.LINEAR_MIPMAP_LINEAR);
 g.texImage2D(T,0,g.RGB8,1024,512,0,g.RGB,g.UNSIGNED_BYTE,buffer.subarray(SHOT.env,SHOT.env+1024*512*3));g.generateMipmap(T);
 function fbo(slot,w,h,depthOnly){
  const f=g.createFramebuffer();g.bindFramebuffer(g.FRAMEBUFFER,f);
  const tex=texture(slot,depthOnly?'shadows':'mirror',T);
  for(const key of [g.TEXTURE_WRAP_S,g.TEXTURE_WRAP_T])g.texParameteri(T,key,g.CLAMP_TO_EDGE);
  if(depthOnly){
   g.texImage2D(T,0,g.DEPTH_COMPONENT24,w,h,0,g.DEPTH_COMPONENT,g.UNSIGNED_INT,null);
   g.texParameteri(T,g.TEXTURE_COMPARE_MODE,g.COMPARE_REF_TO_TEXTURE);
   g.texParameteri(T,g.TEXTURE_COMPARE_FUNC,g.LEQUAL);
   g.framebufferTexture2D(g.FRAMEBUFFER,g.DEPTH_ATTACHMENT,T,tex,0);
   g.drawBuffers([g.NONE]);g.readBuffer(g.NONE);
  }else{
   g.texImage2D(T,0,g.RGBA8,w,h,0,g.RGBA,g.UNSIGNED_BYTE,null);
   g.framebufferTexture2D(g.FRAMEBUFFER,g.COLOR_ATTACHMENT0,T,tex,0);
   const d=g.createRenderbuffer();g.bindRenderbuffer(g.RENDERBUFFER,d);
   g.renderbufferStorage(g.RENDERBUFFER,g.DEPTH_COMPONENT24,w,h);
   g.framebufferRenderbuffer(g.FRAMEBUFFER,g.DEPTH_ATTACHMENT,g.RENDERBUFFER,d);
  }
  if(g.checkFramebufferStatus(g.FRAMEBUFFER)!==g.FRAMEBUFFER_COMPLETE)throw Error('Offscreen buffer unavailable.');
  return {f,tex,w,h,slot};
 }
 const shadowSize=software?512:1536;
 const depth=fbo(4,shadowSize,shadowSize,true),mirror=fbo(3,software?320:640,software?200:400,false);
 const batches=SHOT.meshes.filter(m=>m.count||m.anim.length);
 const V=g.ARRAY_BUFFER;
 function upload(target,data,usage=g.STATIC_DRAW){
  const b=g.createBuffer();g.bindBuffer(target,b);g.bufferData(target,data,usage);return b;
 }
 function attribute(i,n,type,step,offset,div=0){
  g.enableVertexAttribArray(i);g.vertexAttribPointer(i,n,type,false,step,offset);g.vertexAttribDivisor(i,div);
 }
 for(const m of batches){
  m.vao=g.createVertexArray();g.bindVertexArray(m.vao);
  upload(V,buffer.subarray(m.verts,m.verts+m.nv*20));
  attribute(0,3,g.FLOAT,20,0);attribute(1,4,g.BYTE,20,12);attribute(2,2,g.HALF_FLOAT,20,16);
  m.type=m.nv>65535?g.UNSIGNED_INT:g.UNSIGNED_SHORT;
  if(software&&m.k===2&&m.nv>100000){
   // Preserve the leader and bare boughs, thin distant leaf clusters as complete fans.
   const faces=new Uint32Array(buffer.buffer,m.indices,m.nf*3), kept=[];
   for(let j=0;j<m.nf;j++){
    const a=faces[j*3];
    if(a<1700||buffer[m.verts+20*a+15]===0||(a%241)<34){
     kept.push(a,faces[j*3+1],faces[j*3+2]);
    }
   }
   m.nf=kept.length/3;upload(g.ELEMENT_ARRAY_BUFFER,new Uint32Array(kept));
  }else upload(g.ELEMENT_ARRAY_BUFFER,buffer.subarray(m.indices,m.indices+m.nf*3*(m.nv>65535?4:2)));
  m.base=new Float32Array(buffer.buffer,m.inst,m.count*12);
  m.transforms=new Float32Array(Math.max(1,m.count)*12);
  m.matrix=upload(V,m.transforms,g.DYNAMIC_DRAW);
  for(let j=0;j<3;j++)attribute(3+j,4,g.FLOAT,48,j*16,1);
  if(m.motion){
   m.skin=upload(V,m.nv*12,g.DYNAMIC_DRAW);
   attribute(6,3,g.SHORT,12,0);attribute(7,3,g.SHORT,12,6);
  }
 }
 const boots=batches.filter(m=>m.tag===1&&m.nv===1760);
 const frameAt=(a,t)=>a[t];
 const eyeOf=m=>[0,1,2].map(j=>-m[j]*m[3]-m[j+4]*m[7]-m[j+8]*m[11]);
 let drawCount=0,triangles=0,prev=-1,dirty=true;
 function update(f,camera){
  const [x,y]=camera;
  for(const m of batches){
   let count=0;
   if(m.anim.length){
    const tr=frameAt(m.anim,f);
    if(Math.abs(tr[0])+Math.abs(tr[1])+Math.abs(tr[2])>.0001){
     m.transforms.set(tr);count=1;
     if(m.motion){g.bindBuffer(V,m.skin);g.bufferSubData(V,0,buffer,m.motion[f],m.nv*12);}
    }
   }else{
    const trees=m.k===2&&m.nv>100000;
    const r=trees?4:m.k===2?2:m.count>1?.8:300;
    const limit=software?(trees?19:m.k===2?14:m.fern?12:m.count>1?17:54):trees?30:m.k===2?25:m.fern?15:m.count>1&&m.nv<=100?20:54;
    for(let i=0;i<m.count;i++){
     if(software&&m.count>1&&i%(m.fern?16:m.nv===87?4:m.nv===42?7:m.k===2&&m.nv<10000?3:1)!==0)continue;
     const a=12*i,dx=Math.abs(m.base[a+3]-x),dy=m.base[a+7]-y;
     if(dy < -r-2||dx>Math.max(0,dy)*1.36+r+3||dy>limit+r)continue;
     m.transforms.set(m.base.subarray(a,a+12),count++*12);
    }
   }
   m.visible=count;
   if(count){g.bindBuffer(V,m.matrix);g.bufferSubData(V,0,m.transforms,0,count*12);}
  }
 }
 function draw(f,pass){
  const off=pass===1?mirror:pass===2?depth:null;
  if(off)setTex(off.slot,T,null);
  g.bindFramebuffer(g.FRAMEBUFFER,off?off.f:null);
  g.viewport(0,0,off?off.w:canvas.width,off?off.h:canvas.height);
  g.clearColor(.67,.772,.812,pass?0:1);g.clear(g.COLOR_BUFFER_BIT|g.DEPTH_BUFFER_BIT);
  g.uniform1i(u.pass,pass);
  function paint(m){
   if(!m.visible)return;
   g.uniform1i(u.mode,m.k);
   if(m.k===2){
    g.uniform2f(u.bend,m.breeze[f*2],m.breeze[f*2+1]);
    g.uniform1f(u.height,m.height);g.uniform1f(u.seed,m.phase);
   }
   g.bindVertexArray(m.vao);g.drawElementsInstanced(g.TRIANGLES,m.nf*3,m.type,0,m.visible);
   drawCount++;triangles+=m.nf*m.visible;
  }
  for(const m of batches){
   if(m.tag===2)continue;
   if(software&&[56700,25176,52200].includes(m.nv))continue;
   if(software&&pass&&m.tag!==1&&m.k!==2)continue;
   if(pass&&[4,11728].includes(m.nv))continue;
   if(pass&&(m.tag===3||m.fern||m.nv<200||m.nv===82840||m.nv===52200||m.nv===25176))continue;
   paint(m);
  }
  if(off)setTex(off.slot,T,off.tex);
  else{
   g.bindVertexArray(null);g.uniform1i(u.pass,3);
   g.drawArrays(g.TRIANGLES,0,3);drawCount++;triangles++;g.uniform1i(u.pass,0);
   g.enable(g.BLEND);g.blendFunc(g.SRC_ALPHA,g.ONE_MINUS_SRC_ALPHA);g.depthMask(false);
   for(const m of batches)if(m.tag===2)paint(m);
   g.depthMask(true);g.disable(g.BLEND);
  }
 }
 function render(f){
  const view=SHOT.view[f],camera=eyeOf(view);
  if(f!==prev||dirty)update(f,camera);
  prev=f;drawCount=triangles=0;
  g.uniform2f(u.size,canvas.width,canvas.height);g.uniform4fv(u.eye,view.slice(0,12));
  g.uniform3fv(u.camera,camera);g.uniform1f(u.tick,f/240);
  for(let j=0;j<2;j++){const v=boots[j].anim[f];g.uniform3f(j?u.bootB:u.bootA,v[3],v[7],v[11]);}
  const wet=Number(id('quality').value);
  g.uniform1i(u.wet,wet);
  draw(f,2);if(wet)draw(f,1);draw(f,0);dirty=false;
 }
 const ctl=['play','restart','size','quality','test'];
 const stats=a=>{
  if(!a.length)return null;
  const ordered=[...a].sort((a,b)=>a-b),p=t=>ordered[Math.ceil(t*ordered.length)-1];
  return {count:a.length,median_ms:p(.5),p95_ms:p(.95),p99_ms:p(.99),maximum_ms:p(1),over_16_67_ms:a.filter(t=>t>1000/60).length,over_33_33_ms:a.filter(t=>t>1000/30).length};
 };
 if(software){
  canvas.width=800;canvas.height=500;
  id('size').value='800';id('quality').value='0';
  log.textContent='Software rendering detected. Use a hardware-accelerated browser for device measurements.';
 }
 let playing=false,start=0,time=0,last=0,stamp=0,measuring=false,results=null,job=null,queue=[],lost=false;
 function resetQueries(){
  for(const entry of queue)g.deleteQuery(entry.q);
  queue=[];
 }
 function collect(){
  if(!timer)return;
  if(g.getParameter(timer.GPU_DISJOINT_EXT)){
   job.invalid=true;resetQueries();return;
  }
  while(queue.length&&g.getQueryParameter(queue[0].q,g.QUERY_RESULT_AVAILABLE)){
   const {q,frame,submission}=queue.shift(),value=g.getQueryParameter(q,g.QUERY_RESULT)/1e6;
   if(Number.isFinite(value)&&value>0)job.gpu.push({frame,submission,ms:value});
   g.deleteQuery(q);
  }
 }
 function toggle(locked){
  ctl.forEach(k=>id(k).disabled=locked&&k!=='test');
  id('test').textContent=locked?'Cancel':'Run benchmark';
 }
 function abort(message){
  resetQueries();measuring=false;job=null;toggle(false);log.textContent=message;
  statusNode.textContent='Review paused';playing=false;id('play').textContent='Play';
 }
 function done(){
  collect();
  const valid=job.gpu.length&&!job.invalid?job.gpu.map(e=>e.ms):[];
  const paced=stats(job.intervals);
  const gpu=stats(valid);
  results={version:'10.5',scope:'WebGL2 scripted storm walk, browser callbacks and optional GPU timer queries. No engine extrapolation.',renderer:hardware,
   width:canvas.width,height:canvas.height,profile:software?'reduced software':'hardware',software,antialias:g.getContextAttributes().antialias,mode:id('quality').selectedOptions[0].textContent,
   warmup_seconds:8,measured_seconds:24,frames_visited:job.visited.size,
   callback: paced,submit:stats(job.submit),gpu,
   gpu_status:!timer?'extension unavailable':job.invalid?'disjoint, measurements discarded':!gpu?'no valid samples':queue.length?'partial, pending queries excluded':'sampled',
   raw:{callback_ms:job.intervals,submit_ms:job.submit,gpu:valid.length?job.gpu:[],source_frames:job.source}};
  resetQueries();measuring=false;job=null;toggle(false);id('save').disabled=false;
  log.textContent=paced?(software?'Software only · ':'')+'Frame intervals · median '+paced.median_ms.toFixed(2)+' ms  /  p95 '+paced.p95_ms.toFixed(2)+' ms  /  p99 '+paced.p99_ms.toFixed(2)+' ms  ·  GPU '+(gpu?'p95 '+gpu.p95_ms.toFixed(2)+' ms':results.gpu_status):'There were too few callbacks for a result.';
  if(!paced)id('save').disabled=true;
  if(paced&&(software||paced.count<120||results.frames_visited<120))log.textContent='Incomplete sample · '+results.frames_visited+' / 240 source poses · '+(software?'Software rendering. ':'')+'Save results for diagnostics only.';
 }
 id('test').onclick=()=>{
  if(measuring){abort('Measurement cancelled.');return;}
  if(document.hidden)return;
  job={begin:null,previous:null,intervals:[],submit:[],gpu:[],invalid:false,source:[],visited:new Set()};
  measuring=true;playing=true;results=null;id('save').disabled=true;id('play').textContent='Pause';toggle(true);
  log.textContent='Warming up the route. Switching tabs cancels the run.';
 };
 id('save').onclick=()=>{
  if(!results)return;
  const url=URL.createObjectURL(new Blob([JSON.stringify(results,null,2)],{type:'application/json'}));
  const link=document.createElement('a');link.download='storm-105-'+results.width+'-'+(results.mode.startsWith('Sky')?'sky':'scene')+'.json';
  link.href=url;link.click();setTimeout(()=>URL.revokeObjectURL(url),2000);
 };
 id('play').onclick=()=>{playing=!playing;last=0;id('play').textContent=playing?'Pause':'Play';};
 id('restart').onclick=()=>{time=0;last=0;dirty=true;};
 id('size').onchange=()=>{canvas.width=Number(id('size').value);canvas.height=canvas.width*5/8;dirty=true;};
 id('quality').onchange=()=>{dirty=true;};
 document.addEventListener('visibilitychange',()=>{
  if(document.hidden&&measuring)abort('Measurement cancelled because the page became hidden.');
  last=0;
 });
 canvas.addEventListener('webglcontextlost',()=>{lost=true;abort('Graphics context lost. Reopen this page to start a fresh test.');ctl.forEach(k=>id(k).disabled=true);});
 function loop(ts){
  if(lost)return;
  if(document.hidden){requestAnimationFrame(loop);return;}
  let active=false,elapsed=0;
  if(measuring){
   if(job.begin===null)job.begin=ts;
   elapsed=ts-job.begin;time=elapsed%8000;
   collect();
   if(elapsed>=32000){done();last=0;playing=false;id('play').textContent='Play';}
   else if(elapsed>=8000){
    active=true;
    if(job.previous!==null)job.intervals.push(ts-job.previous);
    job.previous=ts;
   }
  }else if(playing&&last)time=(time+ts-last)%8000;
  last=ts;
  const f=Math.min(239,Math.floor(time*.03));
  if(playing||dirty){
   let q=null;
   if(active&&timer&&!job.invalid&&queue.length<12){
    q=g.createQuery();g.beginQuery(timer.TIME_ELAPSED_EXT,q);
   }
   const t=performance.now();render(f);
   if(active){
    job.submit.push(performance.now()-t);job.source.push(f+1);job.visited.add(f+1);
    if(q){g.endQuery(timer.TIME_ELAPSED_EXT);queue.push({q,frame:f+1,submission:job.source.length-1});}
   }
   if(ts-stamp>225||!playing||!stamp){
    stamp=ts;
    statusNode.textContent=(measuring?(active?'Measuring · '+Math.ceil((32000-elapsed)/1000)+' s':'Warm-up'):'Frame '+String(f+1).padStart(3,'0')+' / 240')+'  ·  '+drawCount+' draws';
    if(active)log.textContent=hardware+' · '+job.intervals.length+' intervals · '+(timer?'GPU timer available':'GPU timer unavailable');
   }
  }
  requestAnimationFrame(loop);
 }
 id('play').textContent='Play';toggle(false);requestAnimationFrame(loop);
}
run().catch(stopWith);
