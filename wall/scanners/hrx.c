/* hrx.c — r(x): P(re-enter strip before escape | entry at x), exact
   episode bookkeeping. escape proxy: reaching height 25 first. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>

static uint64_t rngs = 0xabcdef012345678ll;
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

#define OUT 0
#define IN 1
#define WATCH 2
#define NB 12

int main(void){
    u = 1.0-gam; d = gam; p = gam;
    N = (int)(XMAX/h);
    V = malloc(sizeof(double)*N);
    FILE *f = fopen("vchk.bin","rb");
    if(!f || fread(V,sizeof(double),N,f)!=(size_t)N){ fprintf(stderr,"need vchk.bin\n"); return 1; }
    fclose(f);

    int T=2000; long long trials=150000;
    static long long eps[NB]={0}, reent[NB]={0}, censored[NB]={0};
    double ein = 2.0-gam;
    for(long long tr=0;tr<trials;tr++){
        double Y=0.5;
        int mode=OUT; int xb=-1;
        for(int t=1;t<=T;t++){
            double vu = Vat(Y+u), vd = Vat(Y-d);
            double pu = p*vu, pd = (1.0-p)*vd;
            if(pu+pd<=0) break;
            int b = unif()*(pu+pd) < pu ? 1 : 0;
            double Yn = Y + (b ? u : -d);
            if(Yn<=0) break;
            int nowin = (Yn<=2.0);
            if(mode==OUT && nowin){
                mode=IN;
                xb=(int)((Yn-ein)/gam*NB);
                if(xb<0)xb=0; if(xb>=NB)xb=NB-1;
                eps[xb]++;
            } else if(mode==IN && !nowin){
                mode=WATCH;
            } else if(mode==WATCH){
                if(Yn>=25.0){ mode=OUT; }
                else if(nowin){
                    reent[xb]++;
                    /* the re-entry starts a new episode */
                    xb=(int)((Yn-ein)/gam*NB);
                    if(xb<0)xb=0; if(xb>=NB)xb=NB-1;
                    eps[xb]++;
                    mode=IN;
                }
            }
            Y = Yn;
        }
        if(mode==WATCH && xb>=0) censored[xb]++;
    }
    printf("r(x) by entry bin: P(re-enter before reaching 25):\n");
    double worst=0; long long tote=0,totr=0;
    for(int b=0;b<NB;b++){
        if(eps[b]<50){ printf("  x in [%.3f,%.3f]: few eps %lld\n", ein+gam*b/NB, ein+gam*(b+1)/NB, eps[b]); continue; }
        double r = (double)reent[b]/(eps[b]-censored[b]);
        if(r>worst)worst=r;
        tote+=eps[b]; totr+=reent[b];
        printf("  x in [%.3f,%.3f]: r=%.4f  (eps %lld, cens %lld)\n",
            ein+gam*b/NB, ein+gam*(b+1)/NB, r, eps[b], censored[b]);
    }
    printf("pooled r = %.4f  worst bin %.4f\n", (double)totr/tote, worst);
    return 0;
}
