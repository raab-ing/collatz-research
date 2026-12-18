// TEST: is c* determined by height-1 occupation structure?
// measure distribution of height-1 odd-position count N1 in survivors.
// if geometric with ratio q: noise z needs ~3z such positions => rate -3 log2 q
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double gam=0.6309297535714574;
static unsigned long long rngstate=88172645463325252ULL;
static inline unsigned long long xr(){ rngstate^=rngstate<<13;rngstate^=rngstate>>7;rngstate^=rngstate<<17; return rngstate;}
static inline double rnd(){ return (xr()>>11)*(1.0/9007199254740992.0); }
int main(int argc,char**argv){
    int T=400; long long trials=2000000;
    static long long n1h[80]={0};
    long long acc=0; double sumn1=0;
    // also height-2, height-3 weighted occupation for completeness
    double sumw=0;
    for(long long tr=0;tr<trials;tr++){
        int W=0,alive=1;
        int n1=0;
        for(int t=1;t<=T;t++){
            int b = rnd()<gam ?1:0;
            W+=b;
            int fl=(int)(gam*t+1e-9);
            int X=W-fl;
            if(X<1){alive=0;break;}
            if(X==1&&b)n1++;
        }
        if(alive){acc++; sumn1+=n1; n1h[n1<80?n1:79]++;}
    }
    printf("height-1 odd-position count distribution (T=%d, %lld survivors):\n",T,acc);
    printf("mean=%.3f\n",sumn1/acc);
    printf("k    count     frac      ratio-to-prev\n");
    double prev=0;
    for(int k=0;k<24;k++){
        if(n1h[k]==0)continue;
        double fr=(double)n1h[k]/acc;
        printf("%2d  %8lld  %.4e   %s\n",k,n1h[k],fr,prev?({char bf[16];snprintf(bf,16,"%.3f",fr/prev);bf;}):"");
        prev=fr;
    }
    printf("\nif tail ratio q: c* predicted = -3*log2(q) bits per unit noise\nmeasured c* = 0.54 => predicted q = 2^(-0.18) = 0.883\n");
    return 0;
}
