// SPECTRAL CONSTANT extraction: simulate the tilted-centered walk conditioned
// on survival (accept-reject; centered => polynomial acceptance), measure the
// UNCENSORED tail of V = sum over odd positions 3^{-X_s} at large T.
// also measure cone growth exponent beta and floor-contact frequency.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double gam=0.6309297535714574;
static unsigned long long rngstate=88172645463325252ULL;
static inline unsigned long long xr(){ rngstate^=rngstate<<13;rngstate^=rngstate>>7;rngstate^=rngstate<<17; return rngstate;}
static inline double rnd(){ return (xr()>>11)*(1.0/9007199254740992.0); }
int main(int argc,char**argv){
    int T=atoi(argv[1]); long long trials=atoll(argv[2]);
    // tail histogram of V in linear bins of width 0.5
    static long long vh[60]={0};
    long long acc=0;
    double sumV=0;
    for(long long tr=0;tr<trials;tr++){
        int W=0,alive=1;
        double V=0;
        for(int t=1;t<=T;t++){
            int b = rnd()<gam ?1:0;
            W+=b;
            int fl=(int)(gam*t+1e-9);
            int X=W-fl;
            if(X<1){alive=0;break;}
            if(b) V+=pow(3.0,-X);
        }
        if(alive){
            acc++;
            sumV+=V;
            int bin=(int)(V*2); if(bin>59)bin=59;
            vh[bin]++;
        }
    }
    printf("T=%d accepted=%lld/%lld (rate %.4f) meanV=%.4f\n",T,acc,trials,(double)acc/trials,sumV/acc);
    printf("V-tail (conditional on survival to T):\n");
    long long cum=0;
    for(int i=59;i>=0;i--)cum+=vh[i];
    long long run=0;
    printf(" z      P(V>z)      log2(1/P)\n");
    for(int z=2;z<=14;z++){
        long long c2=0;
        for(int i=z*2;i<60;i++)c2+=vh[i];
        if(c2>0){
            double p=(double)c2/acc;
            printf(" %2d   %.3e    %6.2f\n",z,p,log2(1/p));
        }
    }
    return 0;
}
