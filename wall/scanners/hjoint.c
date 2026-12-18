/* hjoint.c — the joint intensity: per-trajectory count of floor contacts
   with noise > z, accumulated over the whole meander time-course.
   This is the object the union-bound application actually consumes:
   sum_t P(X_t=1 AND n_t>z) = E[ count of high-noise contacts ]. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>

static uint64_t rngs = 0x1b873593ll;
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

    int T=3000; long long trials=300000;
    /* for thresholds z: total contacts with noise>z across all trajectories,
       and rate per step. Also per-trajectory count distribution for z=8. */
    double zz[10]={2,4,6,8,10,12,14,16,18,20};
    long long cnt[10]={0};
    long long totsteps=0;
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
            if(X==1){
                for(int k=0;k<10;k++) if(noise>zz[k]) cnt[k]++;
            }
        }
        totsteps += T;
    }
    printf("joint intensity of contacts with noise>z (per 1000 steps, meander):\n");
    double prev=0;
    for(int k=0;k<10;k++){
        double rate = 1000.0*cnt[k]/totsteps;
        double lg = rate>0 ? log2(1000.0/ (1000.0*cnt[k]/totsteps /1000.0)) : 0;
        /* report rate and bits-per-2units increment of intensity */
        printf(" z=%4.1f  intensity=%.3e/1000steps\n", zz[k], rate);
    }
    printf("\nincrements of log2(1/intensity) per 2 units of z:\n");
    for(int k=1;k<10;k++){
        if(cnt[k]>0 && cnt[k-1]>0)
            printf(" z %4.1f->%4.1f: +%.2f bits (=> per-unit rate %.2f)\n",
                zz[k-1], zz[k], log2((double)cnt[k-1]/cnt[k]), log2((double)cnt[k-1]/cnt[k])/2);
    }
    return 0;
}
