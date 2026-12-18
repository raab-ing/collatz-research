// THE STRETCHED-LAW TEST: contacts by time T in surviving meanders.
// if contacts ~ c'sqrt(T), then min_r ~ 2^{c' sqrt N} predicts c = c'.
// measured c is 1.44-1.54. ALSO: unconditioned survival — the raw count
// of dangerous bits a length-N survivor must win.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double gam=0.6309297535714574;
static unsigned long long rngstate=88172645463325252ULL;
static inline unsigned long long xr(){ rngstate^=rngstate<<13;rngstate^=rngstate>>7;rngstate^=rngstate<<17; return rngstate;}
static inline double rnd(){ return (xr()>>11)*(1.0/9007199254740992.0); }
int main(int argc,char**argv){
    long long trials=atoll(argv[1]);
    int Ts[5]={100,200,400,800,1600};
    for(int ti=0;ti<5;ti++){
        int T=Ts[ti];
        long long acc=0; double sumc=0,sumsq=0; double sumdanger=0;
        long long tr2 = trials/4; // fewer for big T
        for(long long tr=0;tr<tr2;tr++){
            int W=0,alive=1;
            int contacts=0,danger=0;
            for(int t=1;t<=T;t++){
                int b = rnd()<gam ?1:0;
                W+=b;
                int fl=(int)(gam*t+1e-9);
                int flnext=(int)(gam*(t+1)+1e-9);
                int X=W-fl;
                if(X<1){alive=0;break;}
                if(X==1){contacts++; if(flnext>fl)danger++;}
            }
            if(alive){acc++; sumc+=contacts; sumdanger+=danger; sumsq+=contacts*contacts;}
        }
        if(acc){
            double mc=sumc/acc;
            printf("T=%5d acc-rate=%.4f mean contacts=%.3f (dangerous %.3f)  contacts/sqrt(T)=%.4f  danger/sqrtT=%.4f\n",
                T,(double)acc/tr2,mc,sumdanger/acc,mc/sqrt(T),(sumdanger/acc)/sqrt(T));
        }
    }
    printf("\nif danger/sqrtT converges to constant c', predicted stretched-law exponent c = c'*ln2/ln2 = c'\n(actually c = c' since bits needed = dangers, min_r ~ 2^{dangers})\n");
    return 0;
}
