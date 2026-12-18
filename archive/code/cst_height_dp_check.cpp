// INDEPENDENT cross-check: height-indexed DP (H = P*w - Q*pos), shares no
// indexing logic with the weight-indexed scanner. Computes the conditional
// characteristic at requested (pos, w) extraction states.
// parallelism: OpenMP across height states per time step.
#include <bits/stdc++.h>
using namespace std;
int main(int argc,char**argv){
    int P=argc>1?atoi(argv[1]):1054;
    int Q=argc>2?atoi(argv[2]):665;
    int maxpos=argc>3?atoi(argv[3]):40000;
    // extraction targets: read rows k,d,s=3 -> state (k-1-3, d-2) = (k-4, d-2)
    // for simplicity: compute for the same rows as the scan input file
    string rowsfile=argc>4?argv[4]:"data/rational-exact-1054-665-input.txt";
    ifstream rf(rowsfile);
    int ml,mw; rf>>ml>>mw;
    vector<int> tmp(ml+2); for(int&x:tmp)rf>>x;
    int nr; rf>>nr;
    vector<pair<int,int>> rows(nr);
    for(auto&r:rows)rf>>r.first>>r.second;
    // extraction states for s=3..15: pos=k-1-s, weight=d-2, height=P*(d-2)-Q*(k-1-s)
    // height arrays: H ranges 1..P*(maxw)+something — allocate generously
    int HMAX=(int)((long long)(P-Q)*maxpos)+P+Q+16;
    vector<double> cnt(HMAX+1,0.0),re(HMAX+1,0.0),im(HMAX+1,0.0);
    vector<double> ncnt(HMAX+1,0.0),nre(HMAX+1,0.0),nim(HMAX+1,0.0);
    // initial state pos=0,w=0: H=0 (boundary origin; first step must go positive)
    cnt[0]=1.0; re[0]=1.0;
    const double twopi=2.0*acos(-1.0),ln2=log(2.0);
    // target map: pos -> list of (k,s)
    map<int,vector<pair<int,int>>> targets;
    for(auto [k,d]:rows)for(int s=3;s<=15;s++){
        int L=k-1-s; if(L>=1&&L<=maxpos)targets[L].push_back({k,s});
    }
    printf("# height-DP cross-check P=%d Q=%d HMAX=%d\n",P,Q,HMAX);
    for(int pos=0;pos<maxpos;pos++){
        int npos=pos+1;
        int zband=(int)((long long)(P-Q)*(pos+1))+P+Q+1;
        if(zband>HMAX)zband=HMAX;
        #pragma omp parallel for
        for(int h=0;h<=zband;h++){ncnt[h]=0;nre[h]=0;nim[h]=0;}
        // transitions from (pos,h): weight-stay -> h' = h - Q ; weight-inc -> h' = h + (P - Q)
        // valid iff resulting height > 0 (strict positivity cone)
        int hband=(int)((long long)(P-Q)*pos)+P+Q;
        if(hband>HMAX)hband=HMAX;
        #pragma omp parallel for schedule(static)
        for(int h=0;h<=hband;h++){
            double c=cnt[h];
            if(c==0.0)continue;
            double fr=re[h],fi=im[h];
            int h0=h-Q;      // weight-stay
            if(h0>0&&h0<=HMAX){
                ncnt[h0]+=c; nre[h0]+=fr; nim[h0]+=fi;
            }
            int h1=h+(P-Q);  // weight-increase
            if(h1>0&&h1<=HMAX){
                // memory increment accrued on weight-increase: uses height BEFORE the step?
                // match scanner semantics: increment uses (w,pos) pre-step — height h at current pos
                double increment=exp(-(double)h/(double)Q*ln2);
                double angle=-twopi*increment/27.0;
                double ca=cos(angle),sa=sin(angle);
                ncnt[h1]+=c;
                nre[h1]+=fr*ca-fi*sa;
                nim[h1]+=fr*sa+fi*ca;
            }
        }
        double total=0;
        for(int h=0;h<=hband;h++)total+=ncnt[h];
        double inv=total?1.0/total:0.0;
        #pragma omp parallel for
        for(int h=0;h<=hband;h++){cnt[h]=ncnt[h]*inv;re[h]=nre[h]*inv;im[h]=nim[h]*inv;}
        auto it=targets.find(npos);
        if(it!=targets.end()){
            for(auto [k,s]:it->second){
                // find d for row k
                int d=-1; for(auto [kk,dd]:rows)if(kk==k){d=dd;break;}
                int w0=d-2;
                long long H=(long long)P*w0-(long long)Q*npos;
                if(H<0||H>HMAX){printf("k=%d s=%d H out of range\n",k,s);continue;}
                double prob=cnt[H];
                double cr=re[H]/prob,ci=im[H]/prob;
                printf("k=%d s=%d pos=%d H=%lld prob=%.6e Phi=%.6f%+.6fi |Phi|=%.6f\n",
                    k,s,npos,H,prob,cr,ci,hypot(cr,ci));
            }
        }
    }
    return 0;
}
