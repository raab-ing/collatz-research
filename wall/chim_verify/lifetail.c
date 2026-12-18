// LIFETIME TAIL — anti-censoring design: fixed dyadic pool [2^19,2^20),
// all seeds start within 1 bit of height 19-20. measure P(tau>T) deep.
// accelerated Collatz steps, odd bits density, log-value walk stats.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(){
    long long lo=(1LL<<19)+1, hi=1LL<<20;
    long long pool=0;
    // survival counts at many T, plus lifetime max
    static long long surv[1201];
    double sumlife=0; long long maxlife=0,maxseed=0;
    for(long long seed=lo;seed<hi;seed+=2){
        pool++;
        unsigned long long x=seed;
        long long t=0;
        while(x!=1 && t<1200){
            x = (x&1)? (3*x+1)/2 : x/2;
            t++;
        }
        for(long long T=25;T<=1200;T+=25) if(t>T)surv[T]++;
        sumlife+=t;
        if(t>maxlife){maxlife=t;maxseed=seed;}
    }
    printf("pool %lld odd seeds in [2^19,2^20), mean life %.1f, max %lld (seed %lld)\n",
        pool,sumlife/pool,maxlife,maxseed);
    printf("  T    P(tau>T)     log2(1/P)   log2incr per 25 steps\n");
    double prev=0;
    for(int T=25;T<=600;T+=25){
        if(surv[T]==0){printf(" %3d    0 (censored)\n",T);continue;}
        double fr=(double)surv[T]/pool;
        double lg=log2(1/fr);
        printf(" %3d   %.4e   %7.2f      %s\n",T,fr,lg,prev?({char b[16];snprintf(b,16,"+%.2f",lg-prev);b;}):"");
        prev=lg;
    }
    return 0;
}
