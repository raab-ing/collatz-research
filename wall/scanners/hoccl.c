/* hoccl.c — TOTAL strip occupation T_{S^(L)} per path, per level L=2..9:
   tail decay rates vs the L^{-3} composite scaling prediction. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>

static uint64_t rngs = 0x77665544332211ull;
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

#define NL 8
#define MOCC 512
int main(void){
    u = 1.0-gam; d = gam; p = gam;
    N = (int)(XMAX/h);
    V = malloc(sizeof(double)*N);
    FILE *f = fopen("vchk.bin","rb");
    if(!f || fread(V,sizeof(double),N,f)!=(size_t)N){ fprintf(stderr,"need vchk.bin\n"); return 1; }
    fclose(f);

    double lv[NL]; for(int i=0;i<NL;i++) lv[i]=2.0+i;
    int T=5000; long long trials=40000;
    static long long OCC[NL][MOCC+2]={0};
    static long long NP[NL]={0};
    for(long long tr=0;tr<trials;tr++){
        double Y=0.5;
        int occ[NL]={0};
        for(int t=1;t<=T;t++){
            double vu = Vat(Y+u), vd = Vat(Y-d);
            double pu = p*vu, pd = (1.0-p)*vd;
            if(pu+pd<=0) break;
            int b = unif()*(pu+pd) < pu ? 1 : 0;
            Y += b ? u : -d;
            if(Y<=0) break;
            for(int i=0;i<NL;i++) if(Y<=lv[i]) occ[i]++;
        }
        for(int i=0;i<NL;i++){
            NP[i]++;
            if(occ[i]<=MOCC) OCC[i][occ[i]]++; else OCC[i][MOCC+1]++;
        }
    }
    printf("total strip-occupation tails P(T>m), per-64-step ratios at depth:\n");
    for(int i=0;i<NL;i++){
        printf("L=%.0f:", lv[i]);
        double tl[6]={0};
        for(int mi=1;mi<=5;mi++){
            int m=mi*64;
            long long above=0;
            for(int j=m+1;j<=MOCC+1;j++) above+=OCC[i][j];
            if(above<10) break;
            tl[mi]=(double)above/NP[i];
        }
        for(int mi=1;mi<=5;mi++) if(tl[mi]>0) printf("  m%d=%.1e", mi*64, tl[mi]);
        printf("\n   per-64 ratios:");
        for(int mi=2;mi<=5;mi++) if(tl[mi]>0&&tl[mi-1]>0) printf(" %.3f", tl[mi]/tl[mi-1]);
        if(tl[4]>0&&tl[3]>0){
            double q64=tl[4]/tl[3];
            double lam=-log(q64)/64.0;
            printf("   lambda ~%.5f  lambda*L^2 ~%.3f  lambda*L^3 ~%.3f",
                lam, lam*lv[i]*lv[i], lam*lv[i]*lv[i]*lv[i]);
        }
        printf("\n");
    }
    return 0;
}
