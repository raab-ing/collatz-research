// THE MONEY TEST: record-lifetime curve of the parameter-free model vs real Collatz.
// model: seeds = random bit walks from height h (steps +0.585/-1, p=1/2),
// max first-passage lifetime over shells of size 2^h.
// real: tau_max(x) ~ 0.45(log2 x)^2 empirically.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static unsigned long long rngstate=88172645463325252ULL;
static inline unsigned long long xr(){ rngstate^=rngstate<<13;rngstate^=rngstate>>7;rngstate^=rngstate<<17; return rngstate;}
static inline double rnd(){ return (xr()>>11)*(1.0/9007199254740992.0); }
int main(){
    double UP=log2(1.5);
    printf("h     model max-life (2^h walks)  0.45h^2   ratio\n");
    for(int h=8;h<=22;h+=2){
        long long nsamp = 1LL<<(h<20?h:20); // cap samples at 1M for speed; note censoring
        double best=0;
        for(long long s=0;s<nsamp;s++){
            double L=h;
            long long t=0;
            while(L>0 && t<4000){
                L += (rnd()<0.5)? UP : -1.0;
                t++;
            }
            if((double)t>best)best=t;
        }
        printf("%3d        %8.0f              %6.1f    %.3f %s\n",h,best,0.45*h*h,best/(0.45*h*h), h>=20?"(sample-censored)":"");
    }
    return 0;
}
