// cpp DP starting from saved binary state at pos 33800, run to 34200 — direct comparison
#include <bits/stdc++.h>
using namespace std;
int main(int argc,char**argv){
    ifstream rf("data/rational-exact-1054-665-input.txt");
    int ml,mw; rf>>ml>>mw;
    vector<int> minw(ml+2); for(int&x:minw)rf>>x;
    int WMAX=35500+16;
    vector<double> cnt(WMAX+1,0),ncnt(WMAX+1,0);
    FILE* f=fopen("data/_step-in.bin","rb");
    fread(cnt.data(),8,WMAX+1,f); fclose(f);
    for(int pos=33800;pos<34200;pos++){
        int npos=pos+1;
        fill(ncnt.begin(),ncnt.end(),0.0);
        int mwp=minw[npos];
        int wupper=min(WMAX,npos+1);
        for(int w=0;w<=wupper;w++){
            double c=cnt[w];
            if(c==0.0)continue;
            if(w>=mwp)ncnt[w]+=c;
            int nw=w+1;
            if(nw<=WMAX&&nw>=mwp)ncnt[nw]+=c;
        }
        double total=0;
        for(double x:ncnt)total+=x;
        double inv=total?1.0/total:0.0;
        for(int w=0;w<=WMAX;w++)cnt[w]=ncnt[w]*inv;
    }
    f=fopen("data/_cpp-fromstate-out.bin","wb");
    fwrite(cnt.data(),8,WMAX+1,f); fclose(f);
    printf("done\n");
    return 0;
}
