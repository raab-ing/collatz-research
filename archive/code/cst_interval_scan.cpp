// Interval-arithmetic version of the memory-family scanner.
// Rigorous enclosures: every operation widened with nextafter in the correct
// direction. No rounding-mode switches — portable and fast enough.
// Build: g++ -O2 -static -o cst_interval_scan.exe cst_interval_scan.cpp
#include <bits/stdc++.h>
using namespace std;

struct Iv{
    double lo,hi;
    Iv():lo(0),hi(0){}
    Iv(double x):lo(x),hi(x){}
    Iv(double l,double h):lo(l),hi(h){}
};
static inline Iv iv_add(Iv a,Iv b){
    return Iv(nextafter(a.lo+b.lo,-INFINITY),nextafter(a.hi+b.hi,INFINITY));
}
static inline Iv iv_sub(Iv a,Iv b){
    return Iv(nextafter(a.lo-b.hi,-INFINITY),nextafter(a.hi-b.lo,INFINITY));
}
static inline Iv iv_mul(Iv a,Iv b){
    double x1=a.lo*b.lo,x2=a.lo*b.hi,x3=a.hi*b.lo,x4=a.hi*b.hi;
    double lo=min(min(x1,x2),min(x3,x4)),hi=max(max(x1,x2),max(x3,x4));
    return Iv(nextafter(lo,-INFINITY),nextafter(hi,INFINITY));
}
static inline Iv iv_div(Iv a,Iv b){
    // requires 0 not in b — callers guarantee prob intervals strictly positive
    if(b.lo<=0.0&&b.hi>=0.0) return Iv(-INFINITY,INFINITY);
    double x1=a.lo/b.lo,x2=a.lo/b.hi,x3=a.hi/b.lo,x4=a.hi/b.hi;
    double lo=min(min(x1,x2),min(x3,x4)),hi=max(max(x1,x2),max(x3,x4));
    return Iv(nextafter(lo,-INFINITY),nextafter(hi,INFINITY));
}
// interval exp for small negative/positive args: monotonic widening
static inline Iv iv_exp(Iv a){
    double lo=exp(a.lo),hi=exp(a.hi);
    // widen by 4 ulp for library error bound
    for(int i=0;i<4;i++){lo=nextafter(lo,-INFINITY);hi=nextafter(hi,INFINITY);}
    return Iv(lo,hi);
}
// cos/sin on an interval containing a point value (width small):
// use Lipschitz constant 1 with center evaluation + width + 4ulp
static inline void iv_cossin(Iv a,Iv&c,Iv&s){
    double mid=0.5*(a.lo+a.hi);
    double rad=0.5*(a.hi-a.lo);
    double cm=cos(mid),sm=sin(mid);
    double w=rad+4*DBL_EPSILON*(fabs(cm)+fabs(sm)+1.0);
    c=Iv(nextafter(cm-w,-INFINITY),nextafter(cm+w,INFINITY));
    s=Iv(nextafter(sm-w,-INFINITY),nextafter(sm+w,INFINITY));
}

int main(int argc,char**argv){
    ios::sync_with_stdio(false);
    ifstream in(argc>1?argv[1]:"data/memory-family-input.txt");
    if(!in){cerr<<"missing input\n";return 1;}
    int maxLen,maxWeight;
    in>>maxLen>>maxWeight;
    vector<int> minw(maxLen+2);
    for(int &x:minw)in>>x;
    int nr;in>>nr;
    vector<pair<int,int>> records(nr);
    for(auto &p:records)in>>p.first>>p.second;

    const int SMAX=30;
    map<int,vector<pair<int,int>>> targets;
    for(auto [k,d]:records){
        for(int s=3;s<=SMAX;s++){
            int L=k-1-s;
            if(L>=1&&L<=maxLen)targets[L].push_back({k,s});
        }
    }

    vector<Iv> cnt(maxWeight+2), re(maxWeight+2), im(maxWeight+2);
    vector<Iv> ncnt(maxWeight+2), nre(maxWeight+2), nim(maxWeight+2);
    cnt[0]=Iv(1.0);re[0]=Iv(1.0);im[0]=Iv(0.0);
    const double ln2=log(2.0),ln3=log(3.0),twopi=2.0*acos(-1.0);
    // ln2/ln3 as intervals (4ulp)
    Iv ILN2(nextafter(ln2,-INFINITY),nextafter(ln2,INFINITY));
    Iv ILN3(nextafter(ln3,-INFINITY),nextafter(ln3,INFINITY));
    for(int i=0;i<4;i++){ILN2.lo=nextafter(ILN2.lo,-INFINITY);ILN2.hi=nextafter(ILN2.hi,INFINITY);
                         ILN3.lo=nextafter(ILN3.lo,-INFINITY);ILN3.hi=nextafter(ILN3.hi,INFINITY);}

    string outname=argc>2?argv[2]:"data/cst-interval-scan.csv";
    ofstream out(outname);
    out<<"length,gap_sum,prefix_length,prefix_weight,cr_lo,cr_hi,ci_lo,ci_hi,prob_lo,prob_hi\n";

    for(int pos=0;pos<maxLen;pos++){
        int npos=pos+1;
        fill(ncnt.begin(),ncnt.end(),Iv());
        fill(nre.begin(),nre.end(),Iv());
        fill(nim.begin(),nim.end(),Iv());
        int mw=minw[npos];
        Iv posln2=iv_mul(Iv((double)pos),ILN2);
        int wupper=min(maxWeight,npos+1);
        for(int w=0;w<=wupper;w++){
            Iv c=cnt[w];
            if(c.hi==0.0)continue;
            Iv fr=re[w],fi=im[w];
            if(w>=mw){
                ncnt[w]=iv_add(ncnt[w],c);
                nre[w]=iv_add(nre[w],fr);
                nim[w]=iv_add(nim[w],fi);
            }
            int nw=w+1;
            if(nw<=maxWeight&&nw>=mw){
                // increment = exp(pos ln2 - w ln3), exact-ish positive small
                Iv expo=iv_sub(posln2,iv_mul(Iv((double)w),ILN3));
                Iv inc=iv_exp(expo);
                // angle = -twopi*increment/27 — increment interval small positive
                Iv ang=iv_mul(Iv(-twopi/27.0),inc);
                Iv cv,sv;iv_cossin(ang,cv,sv);
                ncnt[nw]=iv_add(ncnt[nw],c);
                // complex multiply (fr+i fi)*(cv+i sv)
                Iv rr=iv_sub(iv_mul(fr,cv),iv_mul(fi,sv));
                Iv ri=iv_add(iv_mul(fr,sv),iv_mul(fi,cv));
                nre[nw]=iv_add(nre[nw],rr);
                nim[nw]=iv_add(nim[nw],ri);
            }
        }
        // normalization: total count interval — sum with error accumulation
        Iv total;
        for(int w=0;w<=maxWeight;w++)total=iv_add(total,ncnt[w]);
        Iv inv;
        if(total.lo>0.0) inv=iv_div(Iv(1.0),total);
        else inv=Iv(0.0,INFINITY);
        for(int w=0;w<=maxWeight;w++){
            cnt[w]=iv_mul(ncnt[w],inv);
            re[w]=iv_mul(nre[w],inv);
            im[w]=iv_mul(nim[w],inv);
        }
        auto it=targets.find(npos);
        if(it!=targets.end()){
            for(auto [k,s]:it->second){
                int d=-1;
                for(auto [kk,dd]:records)if(kk==k){d=dd;break;}
                int w0=d-2;
                Iv prob=cnt[w0];
                Iv cr=iv_div(re[w0],prob),ci=iv_div(im[w0],prob);
                out<<k<<','<<s<<','<<npos<<','<<w0<<','
                   <<setprecision(17)<<cr.lo<<','<<cr.hi<<','<<ci.lo<<','<<ci.hi<<','<<prob.lo<<','<<prob.hi<<'\n';
            }
        }
    }
    cerr<<"wrote "<<outname<<"\n";
    return 0;
}
