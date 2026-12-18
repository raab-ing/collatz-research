#include <bits/stdc++.h>
using namespace std;
int main(){
    ifstream rf("data/rational-exact-1054-665-input.txt");
    int ml,mw; rf>>ml>>mw;
    vector<int> minw(ml+2); for(int&x:minw)rf>>x;
    int nr; rf>>nr;
    vector<pair<int,int>> rows(nr);
    for(auto&r:rows)rf>>r.first>>r.second;
    int WMAX=35500+16;
    vector<double> cnt(WMAX+1,0),ncnt(WMAX+1,0);
    cnt[0]=1.0;
    for(int pos=0;pos<34200;pos++){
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
        if(npos==34000||npos==34200){
            char nm[64]; sprintf(nm,"data/_tmp-cpp-snap-%d.txt",npos);
            ofstream o(nm);
            o<<setprecision(17);
            for(int w=0;w<=WMAX;w++)if(cnt[w]!=0)o<<w<<" "<<cnt[w]<<"\n";
        }
    }
    return 0;
}
