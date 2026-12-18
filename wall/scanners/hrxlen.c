/* hrxlen.c — episode-length tail per entry bin: uniformity check for R-a.
   For episodes starting at entry bin b: distribution of episode length
   (time inside strip before upward exit). Report P(len > m) for m=8,16,24
   per bin plus per-bin geometric ratio. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>

static uint64_t rngs = 0x11223344556677ll;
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
#define NB 6

int main(void){
    u = 1.0-gam; d = gam; p = gam;
    N = (int)(XMAX/h);
    V = malloc(sizeof(double)*N);
    FILE *f = fopen("vchk.bin","rb");
    if(!f || fread(V,sizeof(double),N,f)!=(size_t)N){ fprintf(stderr,"need vchk.bin\n"); return 1; }
    fclose(f);

    int T=2000; long long trials=100000;
    static long long eps[NB]={0};
    static long long t8[NB]={0}, t16[NB]={0}, t24[NB]={0}, t40[NB]={0};
    static long long lenhist[NB][64];
    double ein = 2.0-gam;
    for(long long tr=0;tr<trials;tr++){
        double Y=0.5;
        int mode=OUT; int xb=-1; int eplen=0;
        for(int t=1;t<=T;t++){
            double vu = Vat(Y+u), vd = Vat(Y-d);
            double pu = p*vu, pd = (1.0-p)*vd;
            if(pu+pd<=0) break;
            int b = unif()*(pu+pd) < pu ? 1 : 0;
            double Yn = Y + (b ? u : -d);
            if(Yn<=0) break;
            int nowin = (Yn<=2.0);
            if(mode==OUT && nowin){
                mode=IN; eplen=0;
                xb=(int)((Yn-ein)/gam*NB);
                if(xb<0)xb=0; if(xb>=NB)xb=NB-1;
                eps[xb]++;
            } else if(mode==IN){
                if(nowin) eplen++;
                else {
                    /* episode ended: length eplen */
                    if(eplen>8) t8[xb]++;
                    if(eplen>16) t16[xb]++;
                    if(eplen>24) t24[xb]++;
                    if(eplen>40) t40[xb]++;
                    if(eplen<64) lenhist[xb][eplen]++;
                    mode=OUT;
                }
            }
            Y = Yn;
        }
    }
    printf("episode-length tails per entry bin (fraction of episodes longer than m):\n");
    printf("bin-range     eps      P(>8)   P(>16)  P(>24)  P(>40)   ratio8-16 ratio16-24\n");
    for(int b=0;b<NB;b++){
        if(eps[b]<1000){ printf("bin %d: few\n", b); continue; }
        double f8=(double)t8[b]/eps[b], f16=(double)t16[b]/eps[b], f24=(double)t24[b]/eps[b], f40=(double)t40[b]/eps[b];
        printf("[%.2f,%.2f] %7lld  %.4f  %.4f  %.4f  %.4f    %.3f/8steps %.3f/8steps\n",
            ein+gam*b/NB, ein+gam*(b+1)/NB, eps[b], f8,f16,f24,f40,
            f8>0? pow(f16/f8, 1.0):0.0, f16>0? pow(f24/f16,1.0):0.0);
    }
    /* length histogram shape for bin 0 and bin NB-1 — compare */
    printf("\nlength distributions, bins 0 vs %d (len: count0 countLast):\n", NB-1);
    for(int L=1;L<=20;L++)
        printf("  len %2d: %8lld %8lld\n", L, lenhist[0][L], lenhist[NB-1][L]);
    return 0;
}
