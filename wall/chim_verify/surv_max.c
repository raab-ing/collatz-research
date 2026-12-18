#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef unsigned long long u64;
static u64 Tstep(u64 v){ return (v&1)?(3*v+1)/2:v/2; }
static int fl(int t){return (int)floor(log(2.0)/log(3.0)*t+1e-9);}
int main(int argc,char**argv){
    int B=argc>1?atoi(argv[1]):30;
    int mmax=argc>2?atoi(argv[2]):900;
    u64 lim=1ULL<<B; u64 bestx=0; int besttau=0;
    long long hist[2048]; memset(hist,0,sizeof hist);
    for(u64 x=1;x<lim;x+=2){
        u64 v=x;int o=0,tau=0;
        for(int t=1;t<=mmax;t++){
            int bit=v&1;o+=bit;
            if(o<fl(t)+1)break;
            tau=t; v=Tstep(v);
        }
        if(tau>0&&tau<2048)hist[tau]++;
        if(tau>besttau){besttau=tau;bestx=x;}
    }
    printf("B=%d max_tau=%d at x=%llu (log2x=%.2f) tau/log2x=%.2f tau/log2x^2=%.4f\n",
           B,besttau,(unsigned long long)bestx,log2((double)bestx),(double)besttau/log2((double)bestx),(double)besttau/(log2((double)bestx)*log2((double)bestx)));
    // top few tau values with counts (record holders)
    int shown=0;
    for(int t=mmax;t>0&&shown<8;t--)if(hist[t]){printf("  tau=%d count=%lld\n",t,hist[t]);shown++;}
    return 0;
}
