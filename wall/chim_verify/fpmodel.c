// THE REDUCTION TEST: log-value walk with steps +log2(1.5)/-1, density rho,
// start height 19.5 — does first-passage lifetime match real Collatz orbits?
// real data: density .467-.5 -> 84, .5-.533 -> 110, .533-.567 -> 148, .567-.6 -> 212
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static unsigned long long rngstate=88172645463325252ULL;
static inline unsigned long long xr(){ rngstate^=rngstate<<13;rngstate^=rngstate>>7;rngstate^=rngstate<<17; return rngstate;}
static inline double rnd(){ return (xr()>>11)*(1.0/9007199254740992.0); }
int main(){
    double UP=log2(1.5); // 0.585
    double rhos[6]={0.45,0.485,0.515,0.55,0.585,0.62};
    printf("rho     model mean life   (real Collatz means: 69,84,110,148,212,?)\n");
    for(int ri=0;ri<6;ri++){
        double rho=rhos[ri];
        double sum=0; long long n=200000;
        long long censored=0;
        for(long long tr=0;tr<n;tr++){
            double L=19.5;
            long long t=0;
            while(L>0 && t<2000){
                double step = rnd()<rho ? UP : -1.0;
                L+=step;
                t++;
            }
            if(t>=2000)censored++;
            sum+=t;
        }
        printf("%.3f    %8.1f   (censored %lld)\n",rho,sum/n,censored);
    }
    return 0;
}
