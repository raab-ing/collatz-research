/* hdoeblin.c — per-entry-region exit distributions: split W_in into 4
   quarters, record exit-position distributions separately. The Doeblin
   condition needs positivity from EVERY entry position, not just pooled. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>

static uint64_t rngs = 0x31415926535aaall;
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

    int T=1500; long long trials=150000;
    /* entries: W_in=(1.369,2] in 4 quarters; exits: W_out=(2,2.369] in 8 bins */
    static long long M[4][8]={0};
    static long long entcnt[4]={0};
    double ein = 2.0-gam;
    for(long long tr=0;tr<trials;tr++){
        double Y=0.5;
        double lastentry=-1;
        for(int t=1;t<=T;t++){
            double vu = Vat(Y+u), vd = Vat(Y-d);
            double pu = p*vu, pd = (1.0-p)*vd;
            if(pu+pd<=0) break;
            int b = unif()*(pu+pd) < pu ? 1 : 0;
            double Yn = Y + (b ? u : -d);
            if(Yn<=0) break;
            int wasin = (Y<=2.0);
            int nowin = (Yn<=2.0);
            if(!wasin && nowin) lastentry = Yn;
            if(wasin && !nowin && lastentry>0){
                int q = (int)((lastentry-ein)/gam*4.0);
                if(q<0)q=0; if(q>3)q=3;
                int xb = (int)((Yn-2.0)/(3.0-gam-2.0)*8.0);
                if(xb<0)xb=0; if(xb>7)xb=7;
                M[q][xb]++;
                entcnt[q]++;
                lastentry=-1;
            }
            Y = Yn;
        }
    }
    printf("exit-position distributions per entry quarter (rows=entry q, cols=exit bin, normalized):\n");
    for(int q=0;q<4;q++){
        printf("entry q%d [%.3f,%.3f] (%lld episodes):\n  ", q, ein+gam*q/4, ein+gam*(q+1)/4, entcnt[q]);
        long long tot=0; for(int x=0;x<8;x++) tot+=M[q][x];
        double minm=1e9;
        for(int x=0;x<8;x++){
            double fr = tot? (double)M[q][x]/tot : 0;
            if(fr<minm)minm=fr;
            printf("%.3f ", fr);
        }
        printf("  min=%.3f\n", minm);
    }
    return 0;
}
