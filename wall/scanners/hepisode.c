/* hepisode.c — single-episode strip-occupation durations in the meander:
   time spent in strip (0,2) per entry, and in band (0,1) per entry.
   exponential-tail check for proof input (iii). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>

static uint64_t rngs = 0x9988776655aa332ll;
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

    int T=2000; long long trials=100000;
    /* episode length histogram for strip (0,2): length 1..40+ */
    static long long EPS[42]={0};
    long long neps=0;
    double meanlen=0;
    for(long long tr=0;tr<trials;tr++){
        double Y=0.5;
        int eplen=0, instrip=(0.5<=2.0);
        if(instrip) eplen=0;
        for(int t=1;t<=T;t++){
            double vu = Vat(Y+u), vd = Vat(Y-d);
            double pu = p*vu, pd = (1.0-p)*vd;
            if(pu+pd<=0) break;
            int b = unif()*(pu+pd) < pu ? 1 : 0;
            Y += b ? u : -d;
            if(Y<=0) break;
            int in = (Y<=2.0);
            if(in){ eplen++; }
            else if(instrip){
                /* episode ended */
                neps++; meanlen+=eplen;
                if(eplen<41) EPS[eplen]++; else EPS[41]++;
                eplen=0;
            }
            instrip=in;
        }
    }
    printf("episodes %lld mean length %.3f\n", neps, meanlen/neps);
    printf("episode-length tail P(len>m) with ratios:\n");
    double prevr=0;
    for(int m=1;m<=25;m++){
        long long above=0;
        for(int j=m+1;j<42;j++) above+=EPS[j];
        if(above<10) break;
        double pp=(double)above/neps;
        printf("  m=%2d  P(len>m)=%.3e  per-step ratio %.3f\n", m, pp,
            prevr? pow(pp/prevr, 1.0): 0.0);
        prevr=pp;
    }
    return 0;
}
