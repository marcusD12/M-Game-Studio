'use strict';
const vs=`#version 300 es
precision highp float;
precision highp int;
uniform vec4 rigCar,rigWalk,drive,look;uniform float seconds;uniform vec3 observer,prints[12];
layout(location=0) in vec3 point;
layout(location=1) in vec4 normalID;
layout(location=2) in vec2 st;
layout(location=3) in vec4 a;
layout(location=4) in vec4 b;
layout(location=5) in vec4 c;
layout(location=6) in vec3 skin;
layout(location=7) in vec3 deform;
uniform vec4 joints[39];
${River12.wave}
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
  pos=f.x*.66667*eye[0].xyz+f.y*.41667*eye[1].xyz-eye[2].xyz;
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
 if(mode==4){vec2 A=vec2(-.51504,-.85717),B=vec2(.85717,-.51504);
 vec2 D=point.xy-vec2(1.87,6.12);
 vec2 F=vec2(sin(rigCar.z),cos(rigCar.z)),R=vec2(F.y,-F.x);
 float u=dot(D,A),w=dot(D,B);
 pos=vec3(rigCar.xy+u*F+w*R,point.z+drive.x*u*smoothstep(.35,1.22,point.z));
 N=vec3(dot(normalID.xy,A)*F+dot(normalID.xy,B)*R,normalID.z);surface=18;} if(mode==5){
  pos=vec3(0); N=vec3(0);surface=19;
  for(int j=0;j<4;j++){
   int idx=int(a[j])*3;
   vec4 X=joints[idx],Y=joints[idx+1],Z=joints[idx+2];
   pos+=b[j]*vec3(dot(X,v),dot(Y,v),dot(Z,v));
   N+=b[j]*vec3(dot(X.xyz,normalID.xyz),dot(Y.xyz,normalID.xyz),dot(Z.xyz,normalID.xyz));
  }
  pos.xy+=rigWalk.xy;
  pos.y+=rigWalk.z*smoothstep(.61,.85,pos.z)*(1.-smoothstep(.88,1.22,pos.z));
 }
 if(look.w>.5&&surface==6)pos+=waterOffset(pos.xy,seconds);
 ${River12.rain}
 vec3 d=pos-vec3(0.,8.,.1);
 lit=vec3(dot(d,normalize(vec3(.81,.49,0.)))/17.,dot(d,normalize(vec3(.30,-.49,.94)))/17.,-dot(d,normalize(vec3(-.49,.81,.71)))/34.);
 if(pass==2){gl_Position=vec4(lit,1.);return;}
 vec4 m=vec4(pos,1.);
 if(pass==1)m.z=-.024-pos.z;
 vec3 q=vec3(dot(eye[0],m),dot(eye[1],m),dot(eye[2],m));
 gl_Position=vec4(q.x*1.5,q.y*2.4,-q.z*1.00116-.13998,-q.z);
}`;
const fs=`#version 300 es
precision highp float;
precision highp int;
uniform vec4 rigCar,rigWalk,drive,look;uniform float seconds;uniform vec3 observer,prints[12];
precision highp sampler2DArray;
precision highp sampler2DShadow;
uniform sampler2DArray tex,bump;
uniform sampler2D sky,mirror,truck0,truck1,truck2,skin0,skin1,skin2;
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
vec3 grade(vec3 v){if(look.w>.5){${River12.grade}}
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
 int m=surface>=18?0:surface;
 if(m==17){color=vec4(.71,.81,.86,.64*sat((dist-1.)*.6)*sat(1.-dist/24.));return;}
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
  if(look.w>.5){
   vec2 dd=.84/vec2(textureSize(shadows,0));
   float v=0.;
   for(int a=-1;a<=1;a++)for(int b=-1;b<=1;b++)v+=texture(shadows,sh+vec3(vec2(a,b)*dd,0));
   shade=.22+.78*v/9.;
  }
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
 if(look.w>.5){
  if(leaf)c+=albedo*vec3(.79,.94,.41)*pow(max(0.,dot(dir,sun)),3.)*.52*shade;
  if(m==5){
    float film=smoothstep(.22,.62,.56*pool+.38*(1.-data.a)+.19*sin(pos.y*3.+lateral));
    vec3 r=reflect(dir,n);
    c+=film*env(r)*(.017+.185*pow(1.-sat(dot(-dir,n)),4.));
  }
 }
 if(m==6){
  if(look.w>.5){
   vec2 cell=fract(pos.xy*3.)-.5;
   float phase=fract(seconds*1.8+dot(floor(pos.xy*3.),vec2(.634,.282)));
   vec2 ripple=cell*(1.-phase)*sin((length(cell)-phase*.48)*76.)*exp(-abs(length(cell)-phase*.48)*15.);
   t+=.36*ripple+.055*sin(pos.yx*14.+seconds*vec2(3.,4.));
   n=normalize(n+vec3(t*.25,0));
  }
  vec3 r=reflect(dir,n);
  vec3 refl=env(r)*.65;
  if(wet==1&&pass==0){
   vec4 blit=texture(mirror,gl_FragCoord.xy/size+t*.016);
   refl=mix(refl,blit.rgb*blit.rgb*2.,blit.a);
  }
  c=mix(c*.43,refl,.26+.66*pow(1.-sat(-dot(n,dir)),5.));
  if(look.w>.5){
   float edge=clamp(1.6*abs(t.x)+.24*pool,0.,.82);
   c=mix(c*.83,albedo*.21,edge);
   float caustic=sin(pos.x*38.+seconds)+sin(pos.y*45.-seconds*.8)+sin(dot(pos.xy,vec2(27.,41.))+seconds);
   c+=.053*vec3(.8,.95,1.)*pow(max(0.,1.-abs(caustic)),6.)*shade;
  }
 }else{
  float a=max(.15,data.a*.68);
  c+=vec3(1.,.89,.76)*(.094*shade*pow(sat(dot(n,normalize(sun-dir))),5.4/(a*a)));
 }
 vec2 F=vec2(sin(rigCar.z),cos(rigCar.z)),R=vec2(F.y,-F.x);vec3 delta=pos-vec3(rigCar.xy,1.292);
 vec3 car=vec3(dot(delta.xy,F),dot(delta.xy,R),delta.z);
 vec3 lamp=vec3(car.x-2.03,abs(car.y)-.553,car.z+.158);
 if(surface==19){
  vec3 al=texture(skin0,uv).rgb;
  vec3 orm=texture(skin1,uv).rgb;
  vec3 dx=dFdx(pos),dy=dFdy(pos);vec2 sx=dFdx(uv),sy=dFdy(uv);
  vec3 sn=normalize(N);vec3 tX=cross(dy,sn),tY=cross(sn,dx);
  vec3 U=tX*sx.x+tY*sy.x,V=tX*sx.y+tY*sy.y;
  vec3 det=texture(skin2,uv).xyz*2.-1.;
  vec3 ns=normalize(sn+.73*inversesqrt(max(1.e-10,max(dot(U,U),dot(V,V))))*(U*det.x+V*det.y));
  float rim=pow(1.-sat(dot(-dir,ns)),3.);
  vec3 src=normalize(vec3(.4,.96,-.12));
  float direct=sat(dot(ns,sun));
  float weight=.48+.34*sat(ns.z*.7+.4);
  vec3 reflectance=al*al;
  c=reflectance*(weight*vec3(.69,.82,1.02)+.92*vec3(1.05,.83,.62)*direct*shade+vec3(.72,.39,.2)*sat(dot(src,ns)));
  c+=vec3(.19,.235,.28)*rim*(1.-orm.g*.74)*sat(.55+ns.z)*.65;
  c+=vec3(1.,.75,.48)*pow(sat(dot(normalize(sun-dir),ns)),18.)*.145*shade;
  c*=mix(.67,1.,orm.r)*(.54+.46*smoothstep(.0,.31,pos.z));
 }else if(surface==18){
  vec3 paint=texture(truck0,uv).rgb;
  vec3 orm=texture(truck1,uv).rgb;
  vec3 dp1=dFdx(pos),dp2=dFdy(pos);vec2 st1=dFdx(uv),st2=dFdy(uv);
  vec3 tn=normalize(dp1*st2.y-dp2*st1.y);
  vec3 bumpCar=texture(truck2,uv).rgb*2.-1.;
  vec3 cn=normalize(N+.34*(tn*bumpCar.x-cross(normalize(N),tn)*bumpCar.y));
  vec3 rr=reflect(dir,cn);float fres=pow(1.-sat(dot(-dir,cn)),4.);
  vec3 base=paint*paint;
  c=base*(vec3(.39,.5,.61)*(.56+.42*cn.z)+vec3(1.2,.95,.62)*sat(dot(cn,sun))*shade);
  c+=mix(vec3(.045)+fres*.28,base,orm.b)*env(rr)*max(.0,rr.z+.36)*(1.-.84*orm.g)*.55;
  c*=smoothstep(-1.6,-.49,car.z)*.76+.24;
  if(drive.y>.5&&length(lamp)<.086)c=vec3(4.,2.,.85);
  float lens=(1.-smoothstep(.03,.12,abs(abs(car.y)-.817)))*(1.-smoothstep(.08,.15,abs(car.z+.19)))*(1.-smoothstep(-2.16,-2.03,car.x));
  c+=vec3(2.,.055,.009)*lens*(drive.z+.18*drive.y);
  c+=drive.y*vec3(.85,.21,.019)*exp(-length(lamp)*8.);
 }else if(m==4||m==5||m==6){
  float footprint=max(abs(car.x-.08)/2.22,abs(car.y)/1.04);
  c*=1.-(look.w>.5?.954:.79)*(1.-smoothstep(.58,1.27,footprint));
  float wheel=length(vec2(min(abs(car.x+1.117),abs(car.x-1.478))*.81,abs(car.y)-.80));
  c*=1.-.93*(1.-smoothstep(.09,.55,wheel));
  if(m==5 && pos.y>5. && pos.y<rigCar.y-1.){
    float rut=abs(abs(lateral)-.81);
    c*=.98-.31*(1.-smoothstep(.06,.18,rut))*(.76+.24*cos(pos.y*36.));
  }
  c+=drive.y*vec3(.59,.405,.22)*smoothstep(2.2,3.8,car.x)*exp(-pow(abs(lamp.y)*.86,2.)-abs(car.x-4.)*.52)*(.108+.76*albedo);
 }
 if(look.w>.5){${River12.ground}}
 float noise=.99+.126*sin(.57*pos.x+.42*pos.y+1.93*tick)+.124*cos(.33*pos.x-.21*pos.y);
 float trans=exp(-max(0.,dist-7.)*.068*max(.35,1.-.063*pos.z)*noise);
 vec3 fog=mix(vec3(.28,.39,.45),vec3(1.15,.88,.59),pow(sat(dot(dir,normalize(vec3(-.35,1.,.112)))),22.));
 c=mix(fog,c,trans);
 vec2 xy=gl_FragCoord.xy/size-.5;
 c*=.93-.54*dot(xy,xy);
 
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
 const lite=software&&!location.search.includes('full'); const timer=g.getExtension('EXT_disjoint_timer_query_webgl2');
 const prog=g.createProgram();
 for(const [type,src] of [[g.VERTEX_SHADER,vs],[g.FRAGMENT_SHADER,fs]]){
  const shader=g.createShader(type);g.shaderSource(shader,src);g.compileShader(shader);
  if(!g.getShaderParameter(shader,g.COMPILE_STATUS))throw Error(g.getShaderInfoLog(shader));
  g.attachShader(prog,shader);
 }
 g.linkProgram(prog);
 if(!g.getProgramParameter(prog,g.LINK_STATUS))throw Error(g.getProgramInfoLog(prog));
 g.useProgram(prog);g.enable(g.DEPTH_TEST);
 const u=Object.fromEntries(['look','seconds','observer','prints[0]','rigCar','rigWalk','drive','tex','bump','sky','mirror','shadows','eye','camera','palettes','tick','mode','pass','bend','height','seed','wet','size','bootA','bootB'].map(k=>[k,g.getUniformLocation(prog,k)]));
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
  if(aniso&&!lite)g.texParameterf(arr,aniso.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(4,g.getParameter(aniso.MAX_TEXTURE_MAX_ANISOTROPY_EXT)));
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
 const shadowSize=lite?512:1536;
 const depth=fbo(4,shadowSize,shadowSize,true),mirror=fbo(3,lite?320:640,lite?200:400,false);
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
  if(lite&&m.k===2&&m.nv>100000){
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
 // Distant low-poly conifers, shared meshes. Retain the trail and the bend.
 let rng=7331;
 const rnd=()=>((rng=Math.imul(rng,1664525)+1013904223>>>0)/4294967296);
 for(let kind=0;kind<4;kind++){
  const pts=[],idx=[],inst=[];
  const point=(x,y,z,leaf)=>{pts.push(x,y,z,0,0,127,leaf?2:0,x*.57,y*.57);return pts.length/9-1};
  for(let i=0;i<8;i++){
   let a=i*.785398,b=a+.785398,base=pts.length/9;
   for(let z of [-1,11])for(let t of [a,b])point((.19-z*.012)*Math.cos(t),(.19-z*.012)*Math.sin(t),z,0);
   idx.push(base,base+1,base+2,base+2,base+1,base+3);
  }
  for(let layer=0;layer<35;layer++){
   let h=2+layer*.306,rad=(13-h)*(.127+.079*rnd());
   for(let j=0;j<7;j++){
    const a=layer*.544+j*.898+rnd()*.38,r=rad*(.59+.47*rnd());
    let last=point(0,0,h+.25,1);
    for(let k=0;k<6;k++){
     const angle=a+(k-2.5)*.117,rr=r*(.55+.45*rnd());
     let next=point(rr*Math.cos(angle),rr*Math.sin(angle),h-rr*(.19+.41*rnd()),1);
     if(k)idx.push(last,next,next-k-1);
     last=next;
    }
   }
  }
  for(let row=0;row<11;row++)for(let col=-6;col<=6;col++){
   if(((col+row+8)%4)!==kind)continue;
   const y=20+row*3.1+rnd()*2.2,x=3.37*col+rnd()*2.6-1.3;
   if(y<34&&Math.abs(x-Creek.trail(y))<2.8)continue;
   let a=rnd()*6.28,scale=.65+rnd()*.7,C=Math.cos(a)*scale,S=Math.sin(a)*scale;
   inst.push(C,-S,.036*rnd(),x,S,C,0,y,0,0,scale,-.25);
  }
  const m={k:0,nv:pts.length/9,nf:idx.length/3,anim:[],count:inst.length/12,tag:3,vao:g.createVertexArray(),base:new Float32Array(inst),transforms:new Float32Array(inst.length),type:g.UNSIGNED_SHORT,distant:true};
  g.bindVertexArray(m.vao);upload(V,new Float32Array(pts));attribute(0,3,g.FLOAT,36,0);attribute(1,4,g.FLOAT,36,12);attribute(2,2,g.FLOAT,36,28);
  upload(g.ELEMENT_ARRAY_BUFFER,new Uint16Array(idx));m.matrix=upload(V,m.transforms,g.DYNAMIC_DRAW);
  for(let j=0;j<3;j++)attribute(3+j,4,g.FLOAT,48,j*16,1);
  batches.push(m);
 }
 const decode=x=>Uint8Array.from(atob(x),s=>s.charCodeAt(0));
 const van=g.createVertexArray();g.bindVertexArray(van);
 upload(V,decode(CAR[0]));attribute(0,3,g.FLOAT,32,0);attribute(1,3,g.FLOAT,32,12);attribute(2,2,g.FLOAT,32,24);
 upload(g.ELEMENT_ARRAY_BUFFER,decode(CAR[1]));
 for(let i=0;i<3;i++){
 let image=await createImageBitmap(new Blob([decode(CAR[2+i])],{type:i===2?'image/png':'image/jpeg'}));
 setTex(5+i,T,g.createTexture());g.uniform1i(g.getUniformLocation(prog,'truck'+i),5+i);
 g.texImage2D(T,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,image);g.generateMipmap(T);image.close();
 }
 CAR.length=0;
 const person=g.createVertexArray();g.bindVertexArray(person);
 upload(V,decode(SKIN[0]));attribute(0,3,g.FLOAT,64,0);attribute(1,3,g.FLOAT,64,12);attribute(2,2,g.FLOAT,64,24);
 attribute(3,4,g.FLOAT,64,32);attribute(4,4,g.FLOAT,64,48);
 upload(g.ELEMENT_ARRAY_BUFFER,decode(SKIN[1]));
 for(let i=0;i<3;i++){
 let image=await createImageBitmap(new Blob([decode(SKIN[3+i])],{type:i===2?'image/png':'image/jpeg'}));
 setTex(8+i,T,g.createTexture());g.uniform1i(g.getUniformLocation(prog,'skin'+i),8+i);
 g.texImage2D(T,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,image);g.generateMipmap(T);image.close();
 }
 const poses=new Float32Array(decode(SKIN[2]).buffer),loc=g.getUniformLocation(prog,"joints[0]");SKIN.length=0;


 const boots=batches.filter(m=>m.tag===1&&m.nv===1760);
 const frameAt=(a,t)=>a[t];
 const eyeOf=m=>[0,1,2].map(j=>-m[j]*m[3]-m[j+4]*m[7]-m[j+8]*m[11]);
 let drawCount=0,triangles=0,prev=-1,dirty=true;
 function update(f,camera){
  const [x,y]=camera;
  for(const m of batches){
   if(enhanced&&m.tag===2)continue;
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
    const limit=m.distant?46:lite?(trees?19:m.k===2?14:m.fern?12:m.count>1?17:54):trees?30:m.k===2?25:m.fern?15:m.count>1&&m.nv<=100?20:54;
    for(let i=0;i<m.count;i++){
     if(lite&&m.count>1&&i%(m.fern?16:m.nv===87?4:m.nv===42?7:m.k===2&&m.nv<10000?3:1)!==0)continue;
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
   if(m.tag===2||m.tag===1)continue;
   if(lite&&[56700,25176,52200].includes(m.nv))continue;
   if(lite&&pass&&m.tag!==1&&m.k!==2)continue;
   if(pass&&[4,11728].includes(m.nv))continue;
   if(pass&&(m.tag===3||m.fern||m.nv<200||m.nv===82840||m.nv===52200||m.nv===25176))continue;
   paint(m);
  }
  if(!s.inside){g.uniform1i(u.mode,5);g.bindVertexArray(person);g.drawElements(g.TRIANGLES,674664,g.UNSIGNED_INT,0);drawCount++;triangles+=224888;}
  if(!window.hideCar){g.uniform1i(u.mode,4);g.bindVertexArray(van);g.drawElements(g.TRIANGLES,454740,g.UNSIGNED_INT,0);drawCount++;triangles+=151580;}
  if(off)setTex(off.slot,T,off.tex);
  else{
   g.bindVertexArray(null);g.uniform1i(u.pass,3);
   g.drawArrays(g.TRIANGLES,0,3);drawCount++;triangles++;g.uniform1i(u.pass,0);
   g.enable(g.BLEND);g.blendFunc(g.SRC_ALPHA,g.ONE_MINUS_SRC_ALPHA);g.depthMask(false);
   if(enhanced){
    g.uniform1i(u.mode,7);g.bindVertexArray(null);g.drawArraysInstanced(g.LINES,0,2,lite?5300:9800);drawCount++;
   }else for(const m of batches)if(m.tag===2)paint(m);
   g.depthMask(true);g.disable(g.BLEND);
  }
 }
 let s=Creek.fresh(),enhanced=true;
 function render(){
  const f=Math.floor(s.walk/.038+1e-6)%30, path=Creek.trail, px=path(s.py)-1.4*Math.min(1,s.py/4+.14),cx=path(s.y)+s.lat;
  const heading=Math.atan((path(s.y+.5)-path(s.y-.5)))+.07*s.steer;
  const dx=px-path(f*.038), dy=s.py-f*.038;
  g.uniform4f(u.rigCar,cx,s.y,heading,s.spin);
  g.uniform4f(u.rigWalk,dx,dy,s.hem,(s.inside?s.y-6:s.py)-s.n%960*.0095);
  g.uniform4f(u.drive,s.pitch,+s.on,+s.brake,s.v);
 
  g.uniform4fv(loc,poses.subarray(f*156,(f+1)*156));
  const near=Math.max(0,Math.min(1,(3.75-(s.y-s.py))/2.7));
  const shoulder=near*near*(3-2*near);
  const camera=s.inside?[path(s.y-7.5)+1.62,s.y-7.5,3.12]:[px+.91-1.11*shoulder,s.py-3.63,1.64+.009*Math.sin(f*.419)];
  camera[1]+=s.follow-(s.inside?s.y:s.py);
  g.uniform3fv(u.observer,camera);g.uniform1f(u.seconds,s.n/120);
  g.uniform4f(u.look,+id('exposure').value,+id('temp').value,+id('sat').value,+enhanced);
  const marks=new Float32Array(36);marks.fill(-99);marks.set((s.marks||[]).flat());g.uniform3fv(u['prints[0]'],marks);
  const yaw=s.inside?Math.atan2(cx-camera[0],8.6):-.064+.208*shoulder,pitch=s.inside?-.237:-.117;
  const x=[Math.cos(yaw),-Math.sin(yaw),0], y=[-Math.sin(yaw)*Math.sin(pitch),-Math.cos(yaw)*Math.sin(pitch),Math.cos(pitch)],z=[-Math.sin(yaw)*Math.cos(pitch),-Math.cos(yaw)*Math.cos(pitch),-Math.sin(pitch)];
  
  const view=[x,y,z].flatMap(a=>[...a,-a.reduce((s,n,i)=>s+n*camera[i],0)]);
  const frame=Math.floor(s.n/4)%240;update(frame,camera);
  prev=f;drawCount=triangles=0;
  g.uniform2f(u.size,canvas.width,canvas.height);g.uniform4fv(u.eye,view.slice(0,12));
  g.uniform3fv(u.camera,camera);g.uniform1f(u.tick,s.n/960);
  for(let j=0;j<2;j++){const v=boots[j].anim[f];g.uniform3f(j?u.bootB:u.bootA,s.inside?-99:v[3]+dx,v[7]+dy,v[11]);}
  const wet=Number(id('quality').value);
  g.uniform1i(u.wet,wet);
  draw(frame,2);if(wet)draw(frame,1);draw(frame,0);dirty=false;
 }
 let pendingStart=null;
 let ac,mix,loading,keys={},tapped={},auto=false,paused=false,muted=false,lag=0,last=0,intervals=Creek.recent(15000),history=Creek.recent(512),activeMs=0;
 function sound(){
  if(!ac){ac=new AudioContext();loading=creekSound(ac).then(m=>{mix=m;mix.mute(muted);
   // A first ignition can precede decoding. Only replay it for the same running engine.
   if(pendingStart&&s.on)mix.tick({...s,events:[pendingStart]});
   pendingStart=null;}).catch(e=>{id("mute").textContent="Audio unavailable";console.error(e)})}
  if(!paused&&ac.state==='suspended')ac.resume();
  return loading;
 }
 function tick(k){
  Creek.step(s,k);
  if(mix&&!paused)mix.tick(s);
  else if(ac&&!paused){
   if(!s.on)pendingStart=null;
   else if(!pendingStart)pendingStart=s.events.find(e=>e.type==='start')||null;
  }
  for(const event of s.events)history.push(event);
 }
 function show(){
  statusNode.textContent=(paused?'Paused · ':'')+(s.inside?Math.round(s.v*3.6)+' km/h  ·  '+(s.on?'D'+s.gear+'  ·  '+Math.round(s.rpm)+' rpm':'Parked'):'On foot  ·  '+Math.max(0,s.y-s.py).toFixed(1)+' m to cab');
  log.textContent=(auto?'Guided replay  ·  ':s.inside?(s.on?'W to drive, S to stop, E to exit  ·  ':'Press I to start  ·  '):s.y-s.py<.96?'Press E to board  ·  ':'Hold W to approach or choose Play route  ·  ')+(lite?'Software preview':'WebGL 2')+'  ·  '+(s.n/120).toFixed(1)+' s  ·  '+(s.pool?'Standing water':'Wet trail');
 }
 function halt(value){paused=value;if(ac){if(value)ac.suspend();else ac.resume()}last=0;id('pause').textContent=value?'Resume':'Pause';show()}
 function reset(play=false){s=Creek.fresh();pendingStart=null;mix?.reset();auto=play;keys={};tapped={};lag=0;history=Creek.recent(512);intervals=Creek.recent(15000);activeMs=0;halt(false)}
 function down(k){if(!'wasdei'.includes(k))return;sound();if(!keys[k])tapped[k]=true;keys[k]=true;auto=false;if(paused)halt(false)}
 document.onkeydown=e=>{if(!e.repeat&&!e.ctrlKey&&!e.metaKey)down(e.key.toLowerCase())};
 document.onkeyup=e=>keys[e.key.toLowerCase()]=false;
 window.onblur=()=>{keys={};tapped={}};
 document.onvisibilitychange=()=>{if(document.hidden)halt(true)};
 for(const btn of document.querySelectorAll('[data-k]')){
  btn.onpointerdown=e=>{btn.setPointerCapture(e.pointerId);down(btn.dataset.k)};
  btn.onlostpointercapture=()=>keys[btn.dataset.k]=false;
 }
 id('auto').onclick=async()=>{let ready=sound();ac.resume();await ready;reset(true)};id('reset').onclick=()=>reset();
 id('pause').onclick=()=>halt(!paused);
 id('mute').onclick=()=>{sound();muted=!muted;id('mute').textContent=muted?'Unmute':'Mute';mix?.mute(muted)};
 const knobs=['exposure','temp','sat'];
 function readLook(){return knobs.map(k=>+id(k).value)}
 function applyLook(v){knobs.forEach((k,i)=>id(k).value=v[i]);enhanced=true;showMode()}
 function showMode(){id('compare').textContent=enhanced?'Show baseline':'Show enhanced';if(paused)render()}
 for(const k of knobs)id(k).oninput=()=>{enhanced=true;showMode()};
 id('pair').onclick=async()=>{
  halt(true);
  const old=enhanced,measurements=[],out=document.createElement('canvas');
  out.width=2*canvas.width;out.height=canvas.height;
  const ctx=out.getContext('2d');
  id('pair').disabled=true;
  try{
   for(let j=0;j<2;j++){
    enhanced=!!j;
    const t=performance.now();render();
    g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,new Uint8Array(4));
    if(g.getError())throw Error('Readback failed');
    measurements.push((performance.now()-t).toFixed(1));ctx.drawImage(canvas,j*canvas.width,0);
   }
   const link=document.createElement('a');link.download='Creek-pair-'+s.n+'.png';link.href=out.toDataURL();link.click();
   log.textContent='Tick '+s.n+' · One render with readback each, baseline / enhanced (ms) '+measurements.join(' / ')+' · Use repeated hardware trials for performance.';
  }finally{enhanced=old;showMode();id('pair').disabled=false}
 };
 id('compare').onclick=()=>{enhanced=!enhanced;showMode()};
 id('store').onclick=()=>{try{localStorage.setItem('look12',JSON.stringify(readLook()));id('store').textContent='Saved'}catch{ id('store').textContent='Storage blocked'}};
 id('restore').onclick=()=>{try{applyLook(JSON.parse(localStorage.getItem('look12'))||[.18,.035,1.08])}catch{applyLook([.18,.035,1.08])}};
 id('neutral').onclick=()=>applyLook([0,0,1]);
 function size(){canvas.width=+id('size').value;canvas.height=canvas.width*.625;render()}
 id('size').onchange=size;id('quality').onchange=render;
 id('save').onclick=()=>{
  const f=intervals.snapshot(),e=history.snapshot();
  const windows={
   intervals:{total:f.total,dropped:f.dropped,startActiveMs:Math.max(0,activeMs-f.values.reduce((a,b)=>a+b,0)),endActiveMs:activeMs},
   events:{total:e.total,dropped:e.dropped,firstTick:e.values[0]?.at??null,lastTick:e.values.at(-1)?.at??null}
  };
  const data={version:'12.0',toolkit:'12.0.5',windows,audioEvents:mix?.counts,enhanced,look:readLook(),route:'crossing',software,hardware,dimensions:[canvas.width,canvas.height],reflections:id('quality').value,events:e.values,seconds:s.n/120,frameIntervalsMs:f.values};
  const link=document.createElement('a');link.download='Crossing-run.json';link.href=URL.createObjectURL(new Blob([JSON.stringify(data)]));link.click();setTimeout(()=>URL.revokeObjectURL(link.href),2000);
 };
 function frame(now){
  if(!paused){
   let elapsed=last?now-last:0;last=now;
   if(elapsed>0){intervals.push(elapsed);activeMs+=elapsed}
   lag+=Math.min(.2,elapsed/1000);
   while(lag>=Creek.dt){
    tick(auto?Creek.demo(s.n):{go:!!keys.w,brake:!!keys.s,steer:(+!!keys.d)-(+!!keys.a),start:!!(keys.i||tapped.i),enter:!!(keys.e||tapped.e)});
    tapped={};lag-=Creek.dt;if(auto&&s.n>=1800){auto=false;halt(true);break}
   }
   render();show();
  }
  requestAnimationFrame(frame);
 }
 if(lite){id('size').value='800';id('quality').value='0';halt(true)}
 size();show();
 window.capture=(n,w=1280,wet=1,after=true)=>{enhanced=after;reset(true);halt(true);while(s.n<n)tick(Creek.demo(s.n));id('size').value=String(w);id('quality').value=String(wet);size();show();return [canvas.toDataURL(),g.getError(),s,triangles,hardware]};
 requestAnimationFrame(frame);
}
run().catch(stopWith);
