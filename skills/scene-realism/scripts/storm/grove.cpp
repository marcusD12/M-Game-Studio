// CPU playback for a local 10.5 export. Embree 4, OpenMP, C++17.
// Render the actual triangles for camera, puddle and sun rays. History follows the hit barycentrics.
#include <embree4/rtcore.h>
#include <omp.h>
#include <cmath>
#include <array>
#include <vector>
#include <algorithm>
#include <chrono>
#include <cstdio>
#include <stdexcept>
#include <string>
using namespace std;
struct Vec {
 float x,y,z;
 Vec operator+(Vec b)const{return {x+b.x,y+b.y,z+b.z};}
 Vec operator-(Vec b)const{return {x-b.x,y-b.y,z-b.z};}
 Vec operator*(Vec b)const{return {x*b.x,y*b.y,z*b.z};}
 Vec operator*(float f)const{return {x*f,y*f,z*f};}
};
float dot(Vec a,Vec b){return a.x*b.x+a.y*b.y+a.z*b.z;}
float sat(float v){return min(1.f,max(0.f,v));}
Vec unit(Vec a){return a*(1/sqrtf(max(1.e-15f,dot(a,a))));}
Vec mix(Vec a,Vec b,float t){return a+(b-a)*t;}
Vec cross(Vec a,Vec b){return {a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
Vec low(Vec a,Vec b){return {min(a.x,b.x),min(a.y,b.y),min(a.z,b.z)};}
Vec high(Vec a,Vec b){return {max(a.x,b.x),max(a.y,b.y),max(a.z,b.z)};}
const Vec one={1,1,1};
struct M {
 float a[16];
 Vec mul(Vec p,float t=1)const{
  return {p.x*a[0]+p.y*a[1]+p.z*a[2]+t*a[3],
    p.x*a[4]+p.y*a[5]+p.z*a[6]+t*a[7],
    p.x*a[8]+p.y*a[9]+p.z*a[10]+t*a[11]};
 }
 Vec invdir(Vec p)const{return {p.x*a[0]+p.y*a[4]+p.z*a[8],p.x*a[1]+p.y*a[5]+p.z*a[9],p.x*a[2]+p.y*a[6]+p.z*a[10]};}
};
struct RGB{unsigned char r,g,b;};
template<class T> void fetch(FILE* f,T* p,size_t n=1){
 if(fread(p,sizeof(T),n,f)!=n)throw runtime_error("truncated geometry");
}
int number(FILE* f,int limit=3000000){
 int i;fetch(f,&i);if(i<0||i>limit)throw runtime_error("invalid count");return i;
}
struct Tile{
 int n;vector<RGB> p;
 Vec rgb(int x,int y)const{
  auto a=p[(y&(n-1))*n+(x&(n-1))];
  return Vec{float(a.r),float(a.g),float(a.b)}*(1/255.f);
 }
 Vec bilinear(float u,float v)const{
  u=u*n-.5f;v=v*n-.5f;int x=floorf(u),y=floorf(v);u-=x;v-=y;
  return mix(mix(rgb(x,y),rgb(x+1,y),u),mix(rgb(x,y+1),rgb(x+1,y+1),u),v);
 }
};
struct Mat{
 Vec tint;float width;
 vector<Tile> tex[3];
 void build(FILE*f){
  fetch(f,&tint);fetch(f,&width);if(!(width>.001f))throw runtime_error("map scale");
  for(auto& levels:tex){
   int n=number(f,2048);if(n<32||n&(n-1))throw runtime_error("map width");
   levels.push_back({n,vector<RGB>(n*n)});fetch(f,levels[0].p.data(),n*n);
   while(n>4){
    n/=2;const auto& a=levels.back();
    Tile b={n,vector<RGB>(n*n)};
    for(int y=0;y<n;y++)for(int x=0;x<n;x++){
     Vec c=(a.rgb(x*2,y*2)+a.rgb(x*2+1,y*2)+a.rgb(x*2,y*2+1)+a.rgb(x*2+1,y*2+1))*63.75f+one*.5f;
     b.p[x+y*n]=RGB{(unsigned char)c.x,(unsigned char)c.y,(unsigned char)c.z};
    }
    levels.push_back(move(b));
   }
  }
 }
 Vec sample(int ch,float u,float v,float lod)const{
  auto& maps=tex[ch];int k=min(int(maps.size())-2,max(0,(int)lod));
  Vec c=maps[k].bilinear(u,v);return lod<=0?c:mix(c,maps[k+1].bilinear(u,v),sat(lod-k));
 }
};
struct Vert{Vec p,n;float u,v;};
struct Tri{int a,b,c,m;};
struct Dynamic{Vec pos,n;};
struct Mesh{
 vector<Vert> v;vector<Tri> f;vector<Vec> start,last,bend,flutter;
 int mode;
 RTCScene sub;RTCGeometry geom;
 void init(RTCDevice dev,FILE* fp){
  int nv=number(fp),nf=number(fp);mode=number(fp,2);
  if(!nv||!nf)throw runtime_error("empty mesh");
  v.resize(nv);f.resize(nf);fetch(fp,v.data(),nv);fetch(fp,f.data(),nf);
  for(auto& a:f)if(unsigned(a.a)>=v.size()||unsigned(a.b)>=v.size()||unsigned(a.c)>=v.size()||unsigned(a.m)>=18)throw runtime_error("index");
  if(mode)last.resize(nv);
  if(mode==2){
   for(auto& p:v)start.push_back(p.p);
   bend.resize(nv);flutter.resize(nv);fetch(fp,bend.data(),nv);fetch(fp,flutter.data(),nv);
  }
  sub=rtcNewScene(dev);
  if(mode){rtcSetSceneFlags(sub,RTC_SCENE_FLAG_DYNAMIC);rtcSetSceneBuildQuality(sub,RTC_BUILD_QUALITY_LOW);}
  geom=rtcNewGeometry(dev,RTC_GEOMETRY_TYPE_TRIANGLE);
  if(mode)rtcSetGeometryBuildQuality(geom,RTC_BUILD_QUALITY_REFIT);
  rtcSetSharedGeometryBuffer(geom,RTC_BUFFER_TYPE_VERTEX,0,RTC_FORMAT_FLOAT3,v.data(),0,sizeof(Vert),nv);
  rtcSetSharedGeometryBuffer(geom,RTC_BUFFER_TYPE_INDEX,0,RTC_FORMAT_UINT3,f.data(),0,sizeof(Tri),nf);
  rtcCommitGeometry(geom);rtcAttachGeometryByID(sub,geom,0);rtcCommitScene(sub);
 }
};
struct Obj{int mesh,kind;M m,last;RTCGeometry inst;};
struct World{
 RTCDevice dev;RTCScene main;int fixed;
 vector<Obj> objects;vector<Mesh> meshes;Mat mats[17];vector<Vec> sky;int w,h;
 FILE* fp;M cam{},prev{};int frameNum=0;
 void place(Obj& o){
  bool visible=dot(o.m.mul({1,1,1},0),o.m.mul({1,1,1},0))>1.e-14;
  if(visible){rtcEnableGeometry(o.inst);rtcSetGeometryTransform(o.inst,0,RTC_FORMAT_FLOAT3X4_ROW_MAJOR,o.m.a);}
  else rtcDisableGeometry(o.inst);
  rtcCommitGeometry(o.inst);
 }
 World(){
  fp=fopen("grove.bin","rb");if(!fp)throw runtime_error("expected grove.bin");
  if(number(fp)!=105||number(fp)!=18)throw runtime_error("use matching exporter");
  dev=rtcNewDevice(nullptr);
  if(!dev)throw runtime_error("Embree initialization failed");
  main=rtcNewScene(dev);rtcSetSceneFlags(main,RTC_SCENE_FLAG_DYNAMIC);
  rtcSetSceneBuildQuality(main,RTC_BUILD_QUALITY_LOW);
  for(auto& m:mats)m.build(fp);
  w=number(fp,4096);h=number(fp,4096);if(w!=2048||h!=1024)throw runtime_error("sky dimensions");
  sky.resize(w*h);fetch(fp,sky.data(),w*h);
  meshes.resize(number(fp,1024));
  for(auto& m:meshes)m.init(dev,fp);
  fixed=number(fp,50000);objects.resize(fixed+number(fp,4096));
  for(size_t i=0;i<objects.size();i++){
   auto& o=objects[i];o.mesh=number(fp,meshes.size()-1);o.kind=number(fp,3);
   fetch(fp,&o.m);o.last=o.m;
   o.inst=rtcNewGeometry(dev,RTC_GEOMETRY_TYPE_INSTANCE);
   rtcSetGeometryInstancedScene(o.inst,meshes.at(o.mesh).sub);
   rtcSetGeometryMask(o.inst,o.kind==2?2:1);place(o);rtcAttachGeometryByID(main,o.inst,i);
  }
  fprintf(stderr,"%zu mesh prototypes %zu instances\n",meshes.size(),objects.size());
 }
 void advance(bool skip=false){
  frameNum++;prev=cam;fetch(fp,&cam);if(frameNum==1)prev=cam;
  for(size_t i=fixed;i<objects.size();i++){auto& o=objects[i];o.last=o.m;fetch(fp,&o.m);}
  float a,b;
  for(int mode:{2,1})for(auto& mesh:meshes)if(mesh.mode==mode){
   if(mode==2){fetch(fp,&a);fetch(fp,&b);}
   vector<Dynamic> data;
   if(mode==1){data.resize(mesh.v.size());fetch(fp,data.data(),data.size());}
   if(skip)continue;
   for(size_t i=0;i<mesh.v.size();i++){
    auto& p=mesh.v[i];mesh.last[i]=p.p;
    if(mode==2)p.p=mesh.start[i]+mesh.bend[i]*a+mesh.flutter[i]*b;
    else{p.p=data[i].pos;p.n=data[i].n;}
   }
   rtcUpdateGeometryBuffer(mesh.geom,RTC_BUFFER_TYPE_VERTEX,0);
   rtcCommitGeometry(mesh.geom);rtcCommitScene(mesh.sub);
  }
  if(skip)return;
  for(size_t i=0;i<objects.size();i++)if(i>=size_t(fixed)||meshes[objects[i].mesh].mode)place(objects[i]);
  rtcCommitScene(main);
  if(rtcGetDeviceError(dev)!=RTC_ERROR_NONE)throw runtime_error("Embree commit failed");
 }
 ~World(){
  fclose(fp);rtcReleaseScene(main);
  for(auto& o:objects)rtcReleaseGeometry(o.inst);
  for(auto& m:meshes){rtcReleaseGeometry(m.geom);rtcReleaseScene(m.sub);}rtcReleaseDevice(dev);
 }
};
#ifndef WIDTH
#define WIDTH 1280
#endif
constexpr int W=WIDTH,H=W*5/8,N=W*H;
constexpr float focus=H*.80016726f;
struct Pixel{Vec color;float d;float px,py,pz;int m;};
struct History{Vec color;float d;};
struct Surf{Vec albedo;float rough;Vec tangent;};
inline RTCRay ray(Vec eye,Vec dir,unsigned mask,float limit=150.f){
 RTCRay r{};r.org_x=eye.x;r.org_y=eye.y;r.org_z=eye.z;r.dir_x=dir.x;r.dir_y=dir.y;r.dir_z=dir.z;
 r.tnear=.0014f;r.tfar=limit;r.mask=mask;return r;
}
inline float path(float y){return 2.3f*sinf(.137f*y)-.315f*y*expf(-fabs(y)/12.f);}
struct Shot{
 World& w;vector<Pixel> g;vector<History> last,now;vector<RGB> colors;
 int f=0;Vec eye,sun=unit({-.49f,.81f,.71f}),haze=unit({-.35f,1,.112f});bool warm=false;
 Shot(World& world):w(world),g(N),last(N),now(N),colors(N){}
 Vec sky(Vec d)const{
  int x=int((.5f-(atan2f(d.y,d.x)-1.71f)*.15915494f)*w.w);
  int y=int((.5f+asinf(clamp(d.z,-1.f,1.f))*.31830989f)*w.h);
  return w.sky[clamp(y,0,w.h-1)*w.w+(x&(w.w-1))]*Vec{.65f,.83f,1.0f};
 }
 Surf tex(int m,float u,float v,float span)const{
  auto& mat=w.mats[m];float inv=1/mat.width;u*=inv;v*=inv;
  float lod=log2f(max(1.f,span*mat.tex[0][0].n*inv*.89f));
  auto c=mat.sample(0,u,v,lod);auto r=mat.sample(1,u,v,lod);
  Vec bump=mat.sample(2,u,v,lod)*2-one;
  return {c*c*mat.tint,r.x,bump};
 }
 Vec mist(Vec c,Vec d,Vec p,float dist)const{
  if(dist<=7)return c;
  float noise=.99f+.126f*sinf(.57f*p.x+.42f*p.y+.008f*f)+.124f*cosf(.33f*p.x-.21f*p.y);
  float q=expf(-max(0.f,dist-7)*.053f*max(.35f,1-.063f*p.z)*noise);
  float l=powf(sat(dot(d,haze)),22.f);
  return mix(mix({.28,.39,.45},{1.15,.88,.59},l),c,q);
 }
 Vec trace(Vec start,Vec d,Pixel& px,bool secondary,float road=0)const{
  RTCRayHit hit{};hit.ray=ray(start,d,1);
  hit.hit.geomID=RTC_INVALID_GEOMETRY_ID;
  rtcIntersect1(w.main,&hit);
  if(hit.hit.geomID==RTC_INVALID_GEOMETRY_ID){
   if(!secondary)px.d=200;
   return sky(d)*.69f;
  }
  auto& h=hit.hit;
  const auto& o=w.objects[h.instID[0]];const auto& mesh=w.meshes[o.mesh];
  const auto& tri=mesh.f[h.primID];int m=tri.m;
  const auto& a=mesh.v[tri.a];const auto& b=mesh.v[tri.b];const auto& c=mesh.v[tri.c];
  float l=1-h.u-h.v,dist=hit.ray.tfar;
  Vec p=start+d*dist;
  if(!secondary){
   px.d=dist;px.m=m;
   Vec at=mesh.mode?mesh.last[tri.a]*l+mesh.last[tri.b]*h.u+mesh.last[tri.c]*h.v:a.p*l+b.p*h.u+c.p*h.v;
   Vec prev=w.prev.mul(o.last.mul(at));float z=max(.01f,-prev.z);
   px.px=W*.5f+focus*prev.x/z-.5f;px.py=H*.5f-focus*prev.y/z-.5f;
   px.pz=sqrtf(dot(prev,prev));
  }
  if(m==17){
   // A narrow semitransparent geometric streak. The secondary test ignores rain.
   float opacity=.29f*sat((dist-.75f)*.64f)*sat(1-dist/22.f);
   return mix(trace(start,d,px,true),Vec{.67,.76,.82},opacity);
  }
  float u=a.u*l+b.u*h.u+c.u*h.v,v=a.v*l+b.v*h.u+c.v*h.v;
  Vec n=unit(o.m.mul(a.n*l+b.n*h.u+c.n*h.v,0));if(dot(n,d)>0)n=n*(-1);
  Vec gn=unit(o.m.mul({h.Ng_x,h.Ng_y,h.Ng_z},0));if(dot(gn,d)>0)gn=gn*(-1);
  if(dot(n,n)<.6f)n=gn;
  float span=(dist+road)/focus*min(3.1f,1/sqrtf(.072f+fabs(dot(n,d))));
  float lateral=m==5?p.x-path(p.y):0;
  bool rut=m==6&&o.kind!=3;
  if(m==5){u=lateral;v=p.y;}
  if(rut){u+=.147f*f/240.f;v+=.05f*f/240.f;}
  Surf surf=tex(m,u,v,span);
  if(m==5&&fabs(lateral)>1.05f){
   float edge=sat((fabs(lateral)+.12f*sinf(9*p.y+u*6)+.07f*sinf(17*p.y-p.x)-1.285f)/.48f);
   auto litter=tex(4,p.x,p.y,span);
   surf.albedo=mix(surf.albedo,litter.albedo,edge);
   surf.tangent=mix(surf.tangent,litter.tangent,edge);
   surf.rough=surf.rough*(1-edge)+litter.rough*edge;
  }
  auto tn=surf.tangent;
  Vec tangent=unit(dot(n,n)>.1f&&abs(n.x)>.8f?cross({0,0,1},n):cross({0,1,0},n));
  if(abs(n.z)>.72f)tangent=unit(cross({0,1,0},n));
  n=unit(n+(tangent*tn.x+cross(n,tangent)*tn.y)*(rut?.32f:m==0?.89f:.56f));
  float light=sat(dot(n,sun));bool leaf=m==1||m==2||m==3||m==13;
  if(leaf)light=.27f+.71f*abs(dot(n,sun));
  float shadow=.62f;
  if(!secondary&&dist<31&&light>.016f){
   Vec origin=p+gn*.0025f;
   RTCRay block=ray(origin,sun,1,35);
   rtcOccluded1(w.main,&block);
   shadow=block.tfar<0?.16f:1.f;
  }
  if(o.kind==1)shadow=.25f+.75f*shadow;
  Vec diffuse=Vec{.65,.855,1.065}*(.277f+.27f*sat(n.z)+.094f*float(o.kind==1));
  float pool=.65f+.19f*sinf(p.x*1.53f+p.y*.89f)+.12f*sinf(p.x*3.58f-p.y*.68f);
  diffuse=diffuse+Vec{1.23,1,.685}*(light*shadow*pool*1.19f);
  Vec col=surf.albedo*diffuse;
  if(m==5||m==4||m==7||m==0)col=col*(.76f+.16f*pool);
  if(m==4)col=col*.58f;
  if(m==1||m==2)col=col*.66f;
  if(m==10)col=col*1.22f;
  if(o.kind==3)col={.38,.47,.54};
  if(rut&&!secondary){
   Vec refl=unit(d-n*(2*dot(d,n)));
   Vec reflected=trace(p+Vec{0,0,.0027f},refl,px,true,dist);
   float F=.26f+.66f*powf(1-sat(-dot(d,n)),5);
   col=mix(col*.42f,reflected*Vec{.87,.95,1.03},F);
  }else if(!rut){
   float r=max(.115f,surf.rough*(m==5?.59f:.74f));
   float spec=powf(sat(dot(n,unit(sun-d))),5.4f/(r*r));
   float wet=m==5?.073f:(leaf?.095f:.095f);
   col=col+Vec{1.1,.94,.77}*(spec*wet*shadow);
   if(m==5)col=col+Vec{.11,.16,.22}*(powf(1-sat(-dot(d,n)),4)*sat(1.05f-surf.rough)*.65f);
  }
  return mist(col,d,p,dist+road);
 }
 // Integrate the projected widths of real 3D rain segments. Test the depth of every covered sample.
 void weather(){
  for(auto& o:w.objects)if(o.kind==2){
   auto& m=w.meshes[o.mesh];
   for(auto t:m.f){
    Vec u=m.v[t.a].p,v=m.v[t.b].p;
    Vec a=w.cam.mul(o.m.mul((u+v)*.5f)),b=w.cam.mul(o.m.mul(m.v[t.c].p));
    if(a.z>-.86f||b.z>-.86f)continue;
    float x0=W*.5f-focus*a.x/a.z,y0=H*.5f+focus*a.y/a.z;
    float x1=W*.5f-focus*b.x/b.z,y1=H*.5f+focus*b.y/b.z;
    float r=clamp(.46f*focus*fabsf(v.x-u.x)/-a.z,.15f,1.25f);
    if(y1<=y0||x0<0||x1>=W||y0>=H||y1<0)continue;
    for(int y=max(0,int(y0));y<=min(H-1,int(y1));y++){
     float t=(y+.5f-y0)/(y1-y0);
     if(t<=0||t>=1)continue;
     auto pos=mix(a,b,t);float d=sqrtf(dot(pos,pos)),x=x0+(x1-x0)*t;
     float alpha=.56f*sat((d-1)*.52f)*sat(1-d/24)*powf(sinf(3.14159265f*t),.55f);
     for(int j=max(0,int(x)-2);j<=min(W-1,int(x)+2);j++){
      int i=y*W+j;
      if(d>g[i].d)continue;
      float w=sat(min(2*r,r+.55f-abs(j+.5f-x)))*alpha;
      if(g[i].m==10||g[i].m==9)w*=.37f;
      now[i].color=mix(now[i].color,{.55,.68,.78},w);
     }
    }
   }
  }
 }
 void solve(int k,bool freeze){
  f=w.frameNum;auto& m=w.cam;eye=m.invdir(Vec{-m.a[3],-m.a[7],-m.a[11]});
  const float jx[8]={0,-.25,.25,-.375,.125,-.125,.375,-.4375},jy[8]={-.16667,.16667,-.38889,-.05556,.27778,-.27778,.05556,.38889};
  int z=(k-1)%8;
  #pragma omp parallel for schedule(dynamic,2048)
  for(int i=0;i<N;i++){
   auto& p=g[i];p.m=-1;
   Vec d=unit(m.invdir({(i%W+.5f+jx[z]-.5f*W)/focus,(.5f*H-i/W-.5f-jy[z])/focus,-1}));
   p.color=trace(eye,d,p,false);
  }
  #pragma omp parallel for
  for(int i=0;i<N;i++){
   auto& p=g[i];int x=i%W,y=i/W;
   Vec c=p.color;
   if(p.m!=17&&p.m!=-1&&p.m!=6&&x>10&&x<W-11&&y>10&&y<H-11){
    float oc=0;
    for(int j:{2,-2,2*W,-2*W,5,5*W,-5*W,-5,-9,-9*W,9,9*W,4*W+4,-4*W-4,4*W-4,-4*W+4}){
     float dz=p.d-g[i+j].d;
     if(dz>.015f&&dz<.44f)oc+=.042f;
    }
    c=c*(1-oc);
   }
   if(warm&&p.m>=0&&p.m!=17&&p.px>=0&&p.px<W-1&&p.py>=0&&p.py<H-1&&x>0&&x<W-1&&y>0&&y<H-1){
    Vec minimum=c,maximum=c;
    for(int o:{1,-1,W,-W,W-1,W+1,-W+1,-W-1}){
     minimum=low(minimum,g[i+o].color);maximum=high(maximum,g[i+o].color);
    }
    int a=int(p.px),b=int(p.py);float tx=p.px-a,ty=p.py-b;
    Vec acc{};float sum=0;
    for(int r=0;r<2;r++)for(int s=0;s<2;s++){
     auto& pr=last[(b+r)*W+a+s];
     float q=(r?ty:1-ty)*(s?tx:1-tx);
     if(abs(p.pz-pr.d)<.019f+.009f*p.pz){acc=acc+pr.color*q;sum+=q;}
    }
    if(sum>.12f){
     Vec history=high(minimum*.94f,low(acc*(1.f/sum),maximum*1.03f));
     float alpha=freeze?.0f:(p.m==6?.39f:.79f)*min(1.f,sum*1.95f);
     c=mix(c,history,alpha);
    }
   }
   now[i]={c,p.d};
  }
  // Keep rain out of the temporal history.
  swap(now,last);warm=true;
  now=last;
  weather();
  #pragma omp parallel for
  for(int i=0;i<N;i++){
   float x=float(i%W)/W-.5f,y=float(i/W)/H-.5f;
   Vec c=now[i].color;
   if(i>W+1&&i<N-W-2&&i%W>0&&i%W<W-1){
    Vec around=(now[i-1].color+now[i+1].color+now[i-W].color+now[i+W].color)*.25f;
    float edge=abs(dot(around-c,{.24,.68,.08}));
    c=mix(c,around,.23f+.29f*sat(edge*8));
   }
   float lum=sat(dot(c,{.2126,.7152,.0722}));
   c=c*mix({.87,1.02,1.107},{1.112,1.047,.965},lum)*(1.08f-.56f*(x*x+y*y));
   auto curve=[](float v){
    v=max(v,0.f);float a=v*(2.51f*v+.03f)/(v*(2.43f*v+.59f)+.14f);
    return (unsigned char)(.5f+255*sqrtf(sat(a)));
   };
   colors[i]={curve(c.x),curve(c.y),curve(c.z)};
  }
 }
};
int main(int argc,char**argv){
 int start=argc>1?atoi(argv[1]):1,end=argc>2?atoi(argv[2]):240;
 if(start<1||end<start||end>240)return 2;
 World w;Shot s(w);
 for(int i=1;i<start;i++)w.advance(true);
 using Clock=chrono::steady_clock;
 for(int k=start;k<=end;k++){
  auto t=Clock::now();w.advance();auto u=Clock::now();s.solve(k,argc>3);
  auto v=Clock::now();string path=to_string(k)+".ppm";
  FILE* out=fopen(path.c_str(),"wb");if(!out)return 3;
  fprintf(out,"P6\n%d %d\n255\n",W,H);if(fwrite(s.colors.data(),3,N,out)!=N)return 4;fclose(out);
  fprintf(stderr,"%d %.3f %.3f\n",k,chrono::duration<double,milli>(u-t).count(),chrono::duration<double,milli>(v-u).count());
 }
 return 0;
}
