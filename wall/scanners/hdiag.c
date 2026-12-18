/* hdiag.c — time-resolved floor-contact anatomy in the infinite meander:
   floor-event rate per epoch, and noise-at-floor tail split by epoch. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>

static uint64_t rngs = 0x123456789abcdefll;
static inline uint64_t xr(void){ rngs^=rngs<<13; rngs^=rngs>>7; rngs^=rngs<<17; return rngs; }
static inline double unif(void){ return (xr()>>11) * (1.0/9007199254740992.0); }

#define XMAX 400.0
static double h = 0.005;
static int N;
static double *V;
static double gam = 0.6309297535714574;
static double u, d, p;

static inline double Vat(double x){
    if(x <= 0.0) return 0.0;
    if(x >= XMAX) return x;
    double fi = x/h - 0.5;
    int i = (int)fi;
    double fr = fi - i;
    if(i < 0) return V[0];
    if(i >= N-1) return V[N-1];
    return V[i]*(1.0-fr) + V[i+1]*fr;
}

int main(void){
    u = 1.0-gam; d = gam; p = gam;
    N = (int)(XMAX/h);
    V = malloc(sizeof(double)*N);
    FILE *f = fopen("vchk.bin","rb");
    if(!f || fread(V,sizeof(double),N,f)!=(size_t)N){ fprintf(stderr,"need vchk.bin\n"); return 1; }
    fclose(f);

    int T=3000; long long trials=200000;
    /* epochs: [1,100] [101,300] [301,1000] [1001,3000] */
    int NE=4;
    int eb[5]={1,100,300,1000,3001};
    long long floorcnt[4]={0}, steps[4]={0};
    /* noise tail per epoch: count events noise>8 and noise>4 */
    long long n4[4]={0}, n8[4]={0}, n16[4]={0};
    double sumY=0; long long ny=0;
    for(long long tr=0;tr<trials;tr++){
        int W=0;
        double noise=0;
        double Y=0.5;
        for(int t=1;t<=T;t++){
            double vu = Vat(Y+u), vd = Vat(Y-d);
            double pu = p*vu, pd = (1.0-p)*vd;
            if(pu+pd<=0) break;
            int b = unif()*(pu+pd) < pu ? 1 : 0;
            Y += b ? u : -d;
            if(Y<=0) break;
            W += b;
            noise = b? (3*noise+1)/2 : noise/2;
            int fl=(int)(gam*t+1e-9);
            int X=W-fl;
            int e = t<=100?0 : t<=300?1 : t<=1000?2 : 3;
            steps[e]++;
            if(X==1){
                floorcnt[e]++;
                if(noise>4) n4[e]++;
                if(noise>8) n8[e]++;
                if(noise>16) n16[e]++;
            }
            if(t==T){ sumY += Y; ny++; }
        }
    }
    printf("epoch       floor-rate/step   P(n>4|floor)  P(n>8)  P(n>16)\n");
    for(int e=0;e<NE;e++){
        if(floorcnt[e]==0){ printf("ep%d [%4d,%4d]: no floor events\n", e, eb[e], eb[e+1]-1); continue; }
        printf("ep%d [%4d,%4d]: %.5f        %.4f       %.4f   %.5f   (floors %lld)\n",
            e, eb[e], eb[e+1]-1,
            (double)floorcnt[e]/steps[e],
            (double)n4[e]/floorcnt[e],
            (double)n8[e]/floorcnt[e],
            (double)n16[e]/floorcnt[e],
            floorcnt[e]);
    }
    printf("mean terminal Y = %.2f (h-transformed walk height at T=3000)\n", sumY/ny);
    return 0;
}
