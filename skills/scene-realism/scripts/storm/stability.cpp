// Controlled test on the first frame of the local export. Hold all motion and change only subpixel sampling.
#define main render_storm_cli
#include "grove.cpp"
#undef main
int main(){
 World scene;
 scene.advance();
 for(auto& o:scene.objects)o.last=o.m;
 for(auto& m:scene.meshes)if(m.mode)
  for(size_t i=0;i<m.v.size();++i)m.last[i]=m.v[i].p;
 for(bool bypass:{true,false}){
  Shot test(scene);vector<RGB> previous;double sum=0;long long count=0;
  for(int j=1;j<=16;j++){
   test.solve(j,bypass);
   if(j>8){
    for(int y=0;y<H/3;y++)for(int x=0;x<W;x++){
     int i=y*W+x;
     auto luma=[](RGB p){return .2126*p.r+.7152*p.g+.0722*p.b;};
     sum+=abs(luma(test.colors[i])-luma(previous[i]));count++;
    }
   }
   previous=test.colors;
  }
  printf("%s %lld %.6f\n",bypass?"unfiltered":"filtered",count,sum/count);fflush(stdout);
 }
}
