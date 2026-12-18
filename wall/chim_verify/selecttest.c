// SELECTION TEST: contacts of dying vs surviving paths — is the 6-vs-21
// discrepancy pure survivor selection?
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double gam=0.6309297535714574;
static unsigned long long rngstate=88172645463325252ULL;
static inline unsigned long long xr(){ rngstate^=rngstate<<13;rngstate^=rngstate>>7;rngstate^=rngstate<<17; return rngstate;}
static inline double rnd(){ return (xr()>>11)*(1.0/9007199254740992.0); }
int main(){
    int T=800; long long trials=1000000;
    double csum_surv=0,csum_die=0; long long nsurv=0,ndie=0;
    double csum_dielate=0; long long ndielate=0;
    double meanTdie=0;
    for(long long tr=0;tr<trials;tr++){
        int W=0,contacts=0,dead=0,tdie=0;
        for(int t=1;t<=T;t++){
            int b = rnd()<gam ?1:0;
            W+=b;
            int fl=(int)(gam*t+1e-9);
            int X=W-fl;
            if(X<1){dead=1;tdie=t;break;}
            if(X==1)contacts++;
        }
        if(dead){csum_die+=contacts; ndie++; meanTdie+=tdie; if(tdie>T/2){csum_dielate+=contacts;ndielate++;}}
        else {csum_surv+=contacts; nsurv++;}
    }
    printf("survivors(%lld): mean contacts %.2f\n",nsurv,csum_surv/nsurv);
    printf("dying(%lld):     mean contacts %.2f (mean death time %.0f)\n",ndie,csum_die/ndie,meanTdie/ndie);
    printf("dying-late(%lld): mean contacts %.2f\n",ndielate,csum_dielate/ndielate);
    return 0;
}
