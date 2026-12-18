// ANOMALY TEST: do the books balance?
// contact saturation says survivors add only +0.24 contacts from T=100 to T=1600,
// but survival DROPS 4x in that window. measure directly:
// death rate(t), contact rate among alive(t), kill fraction — hazard accounting
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double gam=0.6309297535714574;
static unsigned long long rngstate=88172645463325252ULL;
static inline unsigned long long xr(){ rngstate^=rngstate<<13;rngstate^=rngstate>>7;rngstate^=rngstate<<17; return rngstate;}
static inline double rnd(){ return (xr()>>11)*(1.0/9007199254740992.0); }
#define T 800
#define BINS 16
int main(){
    long long trials=2000000;
    static long long alive[BINS]={0}, deaths[BINS]={0}, contacts[BINS]={0}, dangerhits[BINS]={0};
    for(long long tr=0;tr<trials;tr++){
        int W=0;
        for(int t=1;t<=T;t++){
            int bin=(t* BINS)/T; if(bin>=BINS)bin=BINS-1;
            int b = rnd()<gam ?1:0;
            W+=b;
            int fl=(int)(gam*t+1e-9);
            int flnext=(int)(gam*(t+1)+1e-9);
            int X=W-fl;
            // count contact BEFORE checking death (X==1 now, rising floor next)
            if(X==1){ contacts[bin]++; if(flnext>fl) dangerhits[bin]++; }
            alive[bin]++;
            if(X<1){ deaths[bin]++; break; }
        }
    }
    printf("hazard accounting by time octave (fraction of T=800):\n");
    printf("bin  alive     deaths    deathrate  contacts/alive  dangerhits/alive\n");
    for(int i=0;i<BINS;i++){
        if(alive[i]==0)continue;
        printf("%2d  %8lld  %8lld  %.5f    %.5f         %.5f\n",
            i,alive[i],deaths[i],(double)deaths[i]/alive[i],
            (double)contacts[i]/alive[i],(double)dangerhits[i]/alive[i]);
    }
    return 0;
}
