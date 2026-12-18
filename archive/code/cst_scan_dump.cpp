// scanner-logic replication WITH distribution dump at specified positions
#include <bits/stdc++.h>
using namespace std;
int main(int argc,char**argv){
    int P=1054,Q=665;
    string rowsfile="data/rational-exact-1054-665-input.txt";
    ifstream rf(rowsfile);
    int ml,mw; rf>>ml>>mw;
    vector<int> minw(ml+2); for(int&x:minw)rf>>x;
    int nr; rf>>nr;
    vector<pair<int,int>> rows(nr);
    for(auto&r:rows)rf>>r.first>>r.second;
    int maxpos=35500;
    int WMAX=max(mw,maxpos+16);
    vector<double> cnt(WMAX+1,0),ncnt(WMAX+1,0);
    cnt[0]=1.0;
    // faithful replication of scanner count logic incl. wupper bound
    for(int pos=0;pos<maxpos;pos++){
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
        if(npos==34133||npos==35187||npos==35133){
            int wb=minw[npos];
            printf("pos %d: boundary w=%d prob=%.8e  neighbors:",npos,wb,cnt[wb]);
            for(int dw=-2;dw<=4;dw++)printf(" %+d:%.3e",dw,cnt[wb+dw]);
            printf("  mass-above-boundary-region(wb+50..wb+200): ");
            double hi=0; for(int w=wb+50;w<=wb+200&&w<=WMAX;w++)hi+=cnt[w];
            printf("%.4e\n",hi);
        }
    }
    return 0;
}
