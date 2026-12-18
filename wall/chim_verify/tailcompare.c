// THE decisive comparison: survival tail shape, model vs real, same height.
// model: two-point walk h=19.5, iid bits. huge sample via recurrence trick:
// survival beyond T means T-step walk stayed positive — enumerate using
// distribution DP over discretized heights instead of MC.
// simpler: massive MC, 30M samples, tail to 1e-7.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static unsigned long long rngstate=88172645463325252ULL;
static inline unsigned long long xr(){ rngstate^=rngstate<<13;rngstate^=rngstate>>7;rngstate^=rngstate<<17; return rngstate;}
static inline double rnd(){ return (xr()>>11)*(1.0/9007199254740992.0); }
int main(){
    double UP=log2(1.5);
    long long N=30000000;
    static long long surv[801];
    double h=19.5;
    for(long long s=0;s<N;s++){
        double L=h;
        int t=0;
        while(L>0 && t<800){
            L += (rnd()<0.5)? UP : -1.0;
            t++;
        }
        for(int T=100;T<=800;T+=50) if(t>T)surv[T]++;
    }
    printf("MODEL h=19.5 survival tail (30M samples):\n");
    printf("  T    log2(1/P)   incr/50steps  exponent check: log(1/P)/T  log(1/P)/sqrt(T)  log(1/P)/T^2\n");
    double prev=0;
    for(int T=100;T<=800;T+=50){
        double fr=(double)surv[T]/N;
        if(fr==0){printf(" %3d   censored\n",T);continue;}
        double lg=log2(1/fr);
        printf(" %3d   %7.2f     %s   %.4f        %.4f            %.5f\n",T,lg,
            prev?({char b[16];snprintf(b,16,"+%.2f",lg-prev);b;}):"   ",
            lg/T,lg/sqrt(T),lg/((double)T*T));
        prev=lg;
    }
    return 0;
}
