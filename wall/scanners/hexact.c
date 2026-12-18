/* hexact.c — THE falsifiability test: exact lattice noise-at-floor observable
   (same as spectral2.c) but ensemble = infinite meander via exact Doob
   h-transform of the Y-walk, instead of finite-T survival conditioning.
   If the architecture is correct, tail rate reproduces ~0.5 bits/unit. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>

static uint64_t rngs = 0x243f6a8885a308d3ull;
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

int main(int argc, char**argv){
    int T = argc>1?atoi(argv[1]):3000;
    long long trials = argc>2?atoll(argv[2]):300000;
    u = 1.0-gam; d = gam; p = gam;
    N = (int)(XMAX/h);
    V = malloc(sizeof(double)*N);
    FILE *f = fopen("vchk.bin","rb");
    if(!f || fread(V,sizeof(double),N,f)!=(size_t)N){ fprintf(stderr,"need vchk.bin\n"); return 1; }
    fclose(f);

    static long long nh[160]={0};
    long long nfloortot=0;
    long long acc=0;
    for(long long tr=0;tr<trials;tr++){
        int W=0;
        double noise=0;
        double Y=0.5; /* initial offset — hmm, small positive start */
        for(int t=1;t<=T;t++){
            /* h-transformed bit choice: bit 1 moves Y up by u, bit 0 down by d */
            double vu = Vat(Y+u), vd = Vat(Y-d);
            double pu = p*vu, pd = (1.0-p)*vd;
            if(pu+pd <= 0) break; /* dead — shouldn't happen */
            int b = unif()*(pu+pd) < pu ? 1 : 0;
            Y += b ? u : -d;
            if(Y<=0) break;
            W += b;
            noise = b? (3*noise+1)/2 : noise/2;
            int fl=(int)(gam*t+1e-9);
            int X=W-fl;
            if(X==1){
                nfloortot++;
                int bin=(int)(noise*2); if(bin>159)bin=159;
                nh[bin]++;
            }
        }
        acc++;
    }
    printf("T=%d trajs=%lld floor-events=%lld\n",T,trials,nfloortot);
    printf("noise-at-floor tail (infinite-meander ensemble):\n z     P(n>z)     log2(1/P)   increment\n");
    double prev=0;
    for(int z=1;z<=20;z++){
        long long c2=0;
        for(int i=z*2;i<160;i++)c2+=nh[i];
        if(c2>3){
            double pp=(double)c2/nfloortot;
            double lg=log2(1/pp);
            printf(" %2d   %.3e   %7.2f    +%.2f\n",z,pp,lg,prev?lg-prev:0.0);
            prev=lg;
        }
    }
    return 0;
}
