// CPU preview of the exported Blender walk. One visibility solution per geometry stage.
// For local export files only. Build with g++ -std=c++17 -O3 -fopenmp replay.cpp -o replay
#include <cmath>
#include <vector>
#include <array>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <string>
#include <stdexcept>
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
struct Texture{
    int n;vector<RGB> data;
    Vec sample(float u,float v)const{
        auto p=data[(int(v*n+131072)&(n-1))*n+(int(u*n+131072)&(n-1))];
        return Vec{float(p.r),float(p.g),float(p.b)}*(1/255.f);
    }
};
struct Mat{Vec color;float rough,size;Texture map[3];};
struct Vert{Vec p,n;float u,v;};
struct Tri{int a,b,c,m;};
struct Instance{int mesh,layer;M transform;};
struct Mesh{vector<Vert> v;vector<Tri> f;float radius=0;};
struct Frame{M view;vector<Instance> instances;};
vector<Mat> mats;vector<Mesh> meshes;vector<Instance> fixedObjects;
Frame frames[240];
vector<Vec> sky;int wsky,hsky;
template<class T>void getdata(FILE* f,T* p,size_t n=1){
    if(fread(p,sizeof(T),n,f)!=n)throw runtime_error("truncated geometry");
}
int countOf(FILE* f,int limit=10000000){
    int n;getdata(f,&n);if(n<0||n>limit)throw runtime_error("invalid count");return n;
}
void load(){
    auto f=fopen("walk.bin","rb");if(!f)throw runtime_error("walk.bin missing");
    mats.resize(countOf(f,18));if(mats.size()!=18)throw runtime_error("material count");
    for(auto& m:mats){
        getdata(f,&m.color);getdata(f,&m.rough);getdata(f,&m.size);
        for(auto& t:m.map){t.n=countOf(f,1024);t.data.resize(t.n*t.n);getdata(f,t.data.data(),t.data.size());}
    }
    wsky=countOf(f,4096);hsky=countOf(f,4096);
    sky.resize(wsky*hsky);getdata(f,sky.data(),sky.size());
    meshes.resize(countOf(f,4096));
    for(auto& m:meshes){
        m.v.resize(countOf(f));m.f.resize(countOf(f));
        getdata(f,m.v.data(),m.v.size());getdata(f,m.f.data(),m.f.size());
        for(auto& v:m.v)m.radius=max(m.radius,sqrtf(dot(v.p,v.p)));
        for(auto& t:m.f)if(unsigned(t.a)>=m.v.size()||unsigned(t.b)>=m.v.size()||unsigned(t.c)>=m.v.size()||unsigned(t.m)>=18)throw runtime_error("bad index");
    }
    auto stat=countOf(f),animated=countOf(f,1000);fixedObjects.resize(stat);
    getdata(f,fixedObjects.data(),stat);
    for(auto& fr:frames){getdata(f,&fr.view);fr.instances.resize(animated);getdata(f,fr.instances.data(),animated);}
    fclose(f);
    fprintf(stderr,"%zu meshes, %d static, %d moving\n",meshes.size(),stat,animated);
}
constexpr int W=1920,H=1200,N=W*H;
constexpr float focus=960.20072f;
struct Projected{float x,y,z;Vec n;float u,v;};
struct Pixel{float z=1000;int m=-1;Vec n;float u,v;};
int firstLayer=0;
struct Pass {
    const Frame& frame;int f;
    vector<Pixel> g;vector<Projected> pool;vector<RGB> output;
    Vec eye;
    Pass(int num):frame(frames[num-1]),f(num),g(N),output(N){
        auto& m=frame.view;eye=m.invdir(Vec{-m.a[3],-m.a[7],-m.a[11]});
    }
    void render(const Instance& o){
        const auto& me=meshes.at(o.mesh);const auto& model=o.transform;
        Vec org=model.mul({});Vec center=frame.view.mul(org);
        float radius=me.radius*1.6f;
        if(-center.z<-radius||fabs(center.x)>-center.z+2*radius||fabs(center.y)>-.625f*center.z+2*radius)return;
        if(model.a[0]==0&&model.a[5]==0&&model.a[10]==0)return;
        pool.resize(me.v.size());
        int j=0;
        for(auto& v:me.v){
            Vec p=frame.view.mul(model.mul(v.p));
            float iz=-1.f/p.z;
            pool[j++]={W*.5f+focus*p.x*iz,H*.5f-focus*p.y*iz,iz,model.mul(v.n,0),v.u,v.v};
        }
        for(const auto& tri:me.f){
            auto& a=pool[tri.a];auto& b=pool[tri.b];auto& c=pool[tri.c];
            if(!(a.z>0&&a.z<14&&b.z>0&&b.z<14&&c.z>0&&c.z<14))continue;
            float left=min({a.x,b.x,c.x}),right=max({a.x,b.x,c.x});
            if(right<0||left>=W)continue;
            float bottom=max({a.y,b.y,c.y}),top=min({a.y,b.y,c.y});
            if(bottom<0||top>=H)continue;
            float dx=b.x-a.x,dy=b.y-a.y,ex=c.x-a.x,ey=c.y-a.y,det=dx*ey-dy*ex;
            if(fabs(det)<.01f)continue;
            float inv=1.f/det;
            int x1=min(W-1,int(right)),y1=min(H-1,int(bottom));
            for(int y=max(0,int(top));y<=y1;++y){
                for(int x=max(0,int(left));x<=x1;++x){
                    float px=x+.5f-a.x,py=y+.5f-a.y;
                    float t=(px*ey-py*ex)*inv;
                    float l=(py*dx-px*dy)*inv;
                    if(t<0||l<0||t+l>1)continue;
                    float k=(1-t-l)*a.z;t*=b.z;l*=c.z;
                    auto& p=g[y*W+x];float z=1.f/(t+l+k);
                    if(z>=p.z)continue;
                    p={z,tri.m,(a.n*k+b.n*t+c.n*l)*z,(a.u*k+b.u*t+c.u*l)*z,(a.v*k+b.v*t+c.v*l)*z};
                }
            }
        }
    }
    void floorPlane(){
        for(int i=0;i<N;i++){
            int x=i%W,y=i/W;
            Vec dir=frame.view.invdir({(x+.5f-W*.5f)/focus,(H*.5f-y-.5f)/focus,-1});
            if(dir.z>=-.008f)continue;
            float z=(-.032f-eye.z)/dir.z;
            if(z>=g[i].z)continue;
            auto p=eye+dir*z;
            g[i]={z,4,{0,0,1},p.x,p.y};
        }
    }
    void draw(int layer){
        if(layer==0)floorPlane();
        for(auto& obj:fixedObjects)if(obj.layer==layer)render(obj);
        for(auto& obj:frame.instances)if(obj.layer==layer)render(obj);
    }
    Vec env(Vec d){
        int x=int((.5f-atan2f(d.y,d.x)*.15915494f)*wsky);
        int y=int((.5f+asinf(clamp(d.z,-1.f,1.f))*.31830989f)*hsky);
        return sky[clamp(y,0,hsky-1)*wsky+clamp(x,0,wsky-1)];
    }
    float contact(Vec p)const{
        float a=1;
        for(const auto& o:frame.instances)if(!o.layer){
            auto d=o.transform.mul({})-p;
            if(d.z>.19f||fabs(d.y)>.6f)continue;
            a*=1-.77f*sat(1-10*d.z*d.z-15*d.x*d.x-6*d.y*d.y);
        }
        return a;
    }
    Vec shade(int idx,int layer){
        auto p=g[idx];int x=idx%W,y=idx/W;
        Vec dir=frame.view.invdir({(x+.5f-W*.5f)/focus,(H*.5f-y-.5f)/focus,-1});
        Vec at=eye+dir*p.z;dir=unit(dir);
        Vec light=unit({-.56,.88,.71}),horizon={.39,.51,.61};
        float sun=powf(sat(dot(dir,Vec{-.32,.944,.074})),24);
        Vec skycolor=mix(horizon,{1.15,.924,.68},sun);
        if(p.m<0)return layer<3?Vec{.44,.52,.56}:mix(skycolor,env(dir),.11);
        if(p.m==17)return mix({.23,.33,.41},skycolor,.43);
        auto& mat=mats[p.m];Vec n=unit(p.n);if(dot(n,dir)>0)n=n*(-1);
        if(p.m==5){
            // Evaluate a continuous tangent for the 10.3 trail instead of a constant face normal per 10 cm cell.
            float Y=at.y,X=at.x-(2.3f*sinf(.137f*Y)-.315f*Y*expf(-fabs(Y)/12));
            float A=18*X+4*Y,B=10*Y;
            float dx=.052f*cosf(A)*cosf(B)-.052f*X*expf(-4*X*X);
            float dy=.013f*cosf(A)*cosf(B)-.036f*sinf(A)*sinf(B);
            n=unit({-dx,-dy,1});
        }
        Vec c=mat.color;float rough=mat.rough;
        float u=p.u/mat.size,v=p.v/mat.size;
        if(layer>=2){
            auto tex=mat.map[0].sample(u,v);
            c=tex*tex*.93f;rough=mat.map[1].sample(u,v).x;
            Vec bump=mat.map[2].sample(u,v)-Vec{.5,.5,.5};
            n=unit(n+Vec{bump.x,bump.y,0}*.66f);
        }
        if(layer<3)return c*(.52f+.67f*sat(dot(n,light)));
        float occlusion=0;
        if(x>9&&x<W-10&&y>9&&y<H-10){
            for(int o:{2,-2,2*W,-2*W,8,-8,8*W,-8*W,4*W+4,4*W-4,-4*W+4,-4*W-4}){
                float dz=p.z-g[idx+o].z;if(dz>.015f&&dz<.72f)occlusion+=.048f;
            }
        }
        float pattern=sinf(at.x*2.7+at.y*1.9+at.z)*.18f+cosf(at.y*1.7-at.x*.91f)*.18f+.53f;
        float l=sat(dot(n,light));
        float indirect=.31+.23*sat(n.z);
        Vec rgb=c*(Vec{.78,.93,1.09}*indirect+Vec{1.23,1.05,.72}*(pattern*l*1.37f))*(1-occlusion);
        if(p.m==5&&p.z<7){
            rgb=rgb*contact(at);
        }
        if(p.m==4)rgb=rgb*.43f;
        if(layer>=4){
            if(p.m==5||p.m==4||p.m==0||p.m==7)rgb=rgb*.54f;
            rough*=.61;
            float sp=powf(sat(dot(n,unit(light-dir))),max(4.f,6/(rough*rough+.005f)));
            rgb=rgb+Vec{.98,.83,.64}*(sp*(p.m==5?.075f:.24f));
            if(p.m==6){
                auto refl=dir-n*(2*dot(n,dir));
                Vec reflected=env(refl);
                rgb=mix(rgb,mix(reflected*.56f,skycolor,.15),.19+.45*powf(1-sat(-dot(dir,n)),3));
            }
        }
        if(layer>=5){
            float d=sqrtf(dot(at-eye,at-eye));float noise=.95+.12*sin(at.x*.81+at.y*.52+f*.004)+.12*sin(at.x*.44-at.y*.31);
            rgb=mix(rgb,skycolor,1-expf(-max(0.f,d-7)*.053f*max(.31f,1-at.z*.07f)*noise));
        }
        return rgb;
    }
    void writePass(int layer,string file){
        for(int i=0;i<N;i++){
            Vec c=shade(i,layer);
            if(layer==6){
                float x=(i%W-W*.5)/W,y=(i/W-H*.5)/H;
                float l=sat(dot(c,{.2126,.7152,.0722}));
                c=c*mix({.85,.99,1.054},{1.085,1.016,.944},l)*(1.08f-.48f*(x*x+y*y));
            }
            auto encode=[layer](float x){
                x=max(x,0.f);
                if(layer==6)x=(x*(2.51f*x+.03f))/(x*(2.43f*x+.59f)+.14f);
                return (unsigned char)(255*sqrtf(sat(x))+.5f);
            };
            output[i]={encode(c.x),encode(c.y),encode(c.z)};
        }
        vector<RGB> small(N/4);
        for(int y=0;y<H;y+=2)for(int x=0;x<W;x+=2){
            auto p=&output[y*W+x];
            auto mean=[p](unsigned char RGB::*channel){
                return (unsigned char)((p[0].*channel+p[1].*channel+p[W].*channel+p[W+1].*channel+2)/4);
            };
            small[(y/2)*(W/2)+x/2]={mean(&RGB::r),mean(&RGB::g),mean(&RGB::b)};
        }
        FILE* fp=fopen(file.c_str(),"wb");if(!fp)throw runtime_error("cannot write frame");
        fprintf(fp,"P6\n%d %d\n255\n",W/2,H/2);fwrite(small.data(),3,N/4,fp);fclose(fp);
    }
    void run(bool all){
        int a=0;
        for(int i=0;i<6;i++)if(f>14+i*33+21)a++;
        bool wipe=a<6&&f>=14+a*33;
        for(int l=0;l<=6;l++){
            if(l==0||l==1||l==4)draw(l);
            if((all&&l>=firstLayer)||(!all&&(l==a||(wipe&&l==a+1))))writePass(l,to_string(f)+"_"+to_string(l)+".ppm");
            if(!all&&l>=a+int(wipe))break;
        }
    }
};
int main(int argc,char**argv){
    load();if(argc>4)firstLayer=atoi(argv[4]);
    int start=argc>1?atoi(argv[1]):1,end=argc>2?atoi(argv[2]):240;
    if(start<1||end>240||end<start)return 2;
    #pragma omp parallel for schedule(dynamic)
    for(int f=start;f<=end;f++){Pass p(f);p.run(argc>3);if(f%10==0)fprintf(stderr,"frame %d\n",f);}
}
