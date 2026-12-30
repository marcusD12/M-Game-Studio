// Lossless 960x600 preview assembly. Run in the directory written by replay.cpp.
#include <fstream>
#include <vector>
#include <cmath>
#include <algorithm>
#include <string>
#include <stdexcept>
using namespace std;
constexpr int W=960,H=600; const string header="P6\n960 600\n255\n";
using Bytes=vector<unsigned char>;
Bytes load(int f,int p){
    ifstream in(to_string(f)+"_"+to_string(p)+".ppm",ios::binary);
    string h(header.size(),' '); Bytes d(3*W*H);
    in.read(h.data(),h.size());in.read((char*)d.data(),d.size());
    if(!in||h!=header)throw runtime_error("invalid source frame "+to_string(f));
    return d;
}
int main(){
    for(int f=1;f<=240;f++){
        int stage=0;
        while(stage<6&&f>14+33*stage+21)stage++;
        Bytes pixels=load(f,stage);
        int start=14+33*stage;
        if(stage<6&&f>=start){
            auto next=load(f,stage+1);
            double edge=(f-start)*W/21.;
            for(int y=0;y<H;y++)for(int x=0;x<W;x++){
                double distance=fabs(x+.5-edge);
                double glow=(distance<11&&f>start&&f<start+21)?(distance<1.06?1:.54*exp(-distance/3.2)):0;
                for(int c=0;c<3;c++){
                    int i=(y*W+x)*3+c;
                    auto old=x+.5<edge?next[i]:pixels[i];
                    pixels[i]=lround((1-glow)*old+glow*(c==2?215:255));
                }
            }
        }
        ofstream out("wipe-"+to_string(f)+".ppm",ios::binary);
        out<<header;out.write((char*)pixels.data(),pixels.size());if(!out)throw runtime_error("write failed");
    }
}
