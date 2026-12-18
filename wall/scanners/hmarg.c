/* hmarg.c — the THEOREM-B quantity: marginal P(n_t > z) over meander paths,
   pooled over floor-RISING times t (times when floor(gamma t) increments,
   i.e. dangerous times). Includes contact rarity — no conditioning on contact. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>

static uint64_t rngs = 0xdeadbeefcafe123ull;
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
    static long long nh[160]={0};
    long long ndanger=0;   /* number of floor-rise time observations */
    long long ncontactdanger=0;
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
            int flprev=(int)(gam*(t-1)+1e-9);
            int X=W-fl;
            if(fl>flprev){  /* floor-rise time — dangerous regardless of X */
                ndanger++;
                if(X==1) ncontactdanger++;
                double nb=noise*2; int bin = nb>=159.0?159 : nb<0?0 : (int)nb;
                nh[bin]++;
            }
        }
    }
    printf("floor-rise observations %lld, of which contacts %lld (rate %.4f)\n",
        ndanger, ncontactdanger, (double)ncontactdanger/ndanger);
    printf("MARGINAL noise tail at floor-rise times (Theorem-B quantity):\n z     P(n>z)     log2(1/P)   increment\n");
    double prev=0;
    for(int z=1;z<=20;z++){
        long long c2=0;
        for(int i=z*2;i<160;i++)c2+=nh[i];
        if(c2>3){
            double pp=(double)c2/ndanger;
            double lg=log2(1/pp);
            printf(" %2d   %.3e   %7.2f    +%.2f\n",z,pp,lg,prev?lg-prev:0.0);
            prev=lg;
        }
    }
    return 0;
}
