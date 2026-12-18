#include <bits/stdc++.h>
using namespace std;
int main(){
    ifstream rf("data/rational-exact-1054-665-input.txt");
    int ml,mw; rf>>ml>>mw;
    vector<int> minw(ml+2); for(int&x:minw)rf>>x;
    int WMAX=35500+16;
    vector<double> cnt(WMAX+1,0),ncnt(WMAX+1,0);
    cnt[0]=1.0;
    int lo=33800, hi=34400;
    for(int pos=0;pos<hi;pos++){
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
        if(npos>=lo){
            char nm[64]; sprintf(nm,"data/_snap-cpp-%d.bin",npos);
            FILE* f=fopen(nm,"wb");
            fwrite(cnt.data(),8,WMAX+1,f); fclose(f);
        }
    }
    return 0;
}
