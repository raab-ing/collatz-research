#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static u64 Tstep(u64 v){ return (v&1)?(3*v+1)/2:v/2; }
static int fl(int t){return (int)floor(log(2.0)/log(3.0)*t+1e-9);}
// For survivor seeds x<2^B: compute T^B(x) exactly (u128), H_B height,
// check T^B(x) <= 2^{theta*H_B} * x * (1+eps), and max T^B(x)/2^B.
// theta=log2(3)
int main(int argc,char**argv){
    int B=argc>1?atoi(argv[1]):24;
    u64 lim=1ULL<<B;
    double theta=log2(3.0), gamma=log(2.0)/log(3.0);
    double maxratio=0; u64 argx=0; int maxH=0;
    long long nsurv=0;
    // sample: check every survivor's T^B and H_B; track max T^B(x)/2^B and max H_B
    for(u64 x=1;x<lim;x+=2){
        u64 v=x;int o=0,H=0;int alive=1;
        for(int t=1;t<=B;t++){
            int bit=v&1;o+=bit;
            int E=o-fl(t);
            H=E; // height = o_t - floor(gamma t)
            if(E<1){alive=0;break;}
            v=Tstep(v);
        }
        if(!alive)continue;
        // v = T^B(x) now (if B steps done); but x itself is the seed, T^B(x) after B steps
        nsurv++;
        // T^B(x) as long double via log to avoid overflow
        // v is u64 - T^B(x) may exceed 2^64 for large B? T^B~2^{B+theta H}~2^{24+~20}=2^44 fits u64 for B=24
        double logv=log2((double)v);
        double pred=B+theta*H; // log2 of 2^{B+theta H}
        double ratio=logv-pred; // should be <= ~0 (T^B <= 2^{B+theta H})
        if(ratio>maxratio){maxratio=ratio;argx=x;}
        if(H>maxH)maxH=H;
    }
    printf("B=%d survivors=%lld maxH=%d maxlog2(T^B)-[B+theta*H]=%.3f (argx=%llu)\n",
           B,nsurv,maxH,maxratio,(unsigned long long)argx);
    printf("=> max T^B(x) <= 2^{B+theta*maxH}=2^{%.1f} ; 2^B=2^{%d}\n",B+theta*maxH,B);
    return 0;
}
