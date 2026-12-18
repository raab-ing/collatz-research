// CLOSURE TEST: does survival S(T) = product of (1 - kill-hazard(t))?
// measure per-time death hazard h(t) = P(die at t | alive at t) in fine timescale,
// reconstruct survival curve, compare with direct measurement.
// ALSO settle: total contact count of survivors — selected or intrinsic?
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double gam=0.6309297535714574;
static unsigned long long rngstate=88172645463325252ULL;
static inline unsigned long long xr(){ rngstate^=rngstate<<13;rngstate^=rngstate>>7;rngstate^=rngstate<<17; return rngstate;}
static inline double rnd(){ return (xr()>>11)*(1.0/9007199254740992.0); }
#define T 1600
int main(){
    long long trials=1500000;
    static long long alive[T+1]={0}, death[T+1]={0};
    static double csum[T+1]={0}; static long long survcount[T+1]={0};
    for(long long tr=0;tr<trials;tr++){
        int W=0; int contacts=0;
        for(int t=1;t<=T;t++){
            int b = rnd()<gam ?1:0;
            W+=b;
            int fl=(int)(gam*t+1e-9);
            int X=W-fl;
            if(X==1)contacts++;
            if(X<1){ death[t]++; break; }
            alive[t]++;
            if(t==T){ /* survivor */ }
        }
    }
    // fine-grain hazard in octaves
    printf("t      S(t)direct   h(t)perstep   impliedS     ratio\n");
    double loghaz=0;
    int ts[12]={25,50,100,200,300,400,600,800,1000,1200,1400,1600};
    int prevt=0;
    for(int i=0;i<12;i++){
        int t=ts[i];
        // hazard accumulated over (prevt, t]
        double hazsum=0; long long da=0,aa=0;
        for(int s=prevt+1;s<=t;s++){ da+=death[s]; aa+=alive[s-1]>0?alive[s-1]:0; }
        double S=aa? (double)alive[t]/trials : 0;
        // cumulative log hazard integral
        for(int s=prevt+1;s<=t;s++){
            if(alive[s-1]>0) loghaz += (double)death[s]/alive[s-1];
        }
        double implied=exp(-loghaz);
        printf("%5d  %.5f     %.6f       %.5f      %.3f\n",
            t,(double)alive[t]/trials, aa?(double)da/aa:0, implied, S>0?implied/ (double)((double)alive[t]/trials):0);
        prevt=t;
    }
    return 0;
}
