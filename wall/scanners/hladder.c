/* hladder.c — episode-length tails for strips (0,L], L=2..10:
   does the per-step geometric ratio q_L scale like exp(-c/L^2)
   (polynomial rate decay — union bound closes) or worse? */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>

static uint64_t rngs = 0xabcdef1234567ull;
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

#define NL 9
#define MLEN 400
int main(void){
    u = 1.0-gam; d = gam; p = gam;
    N = (int)(XMAX/h);
    V = malloc(sizeof(double)*N);
    FILE *f = fopen("vchk.bin","rb");
    if(!f || fread(V,sizeof(double),N,f)!=(size_t)N){ fprintf(stderr,"need vchk.bin\n"); return 1; }
    fclose(f);

    int T=4000; long long trials=20000;
    static long long EPS[NL][MLEN+2]={0};
    static long long NE[NL]={0};
    double lv[NL]; for(int i=0;i<NL;i++) lv[i]=2.0+i;

    for(long long tr=0;tr<trials;tr++){
        double Y=0.5;
        int cur[NL]; for(int i=0;i<NL;i++) cur[i]=0;
        for(int t=1;t<=T;t++){
            double vu = Vat(Y+u), vd = Vat(Y-d);
            double pu = p*vu, pd = (1.0-p)*vd;
            if(pu+pd<=0) break;
            int b = unif()*(pu+pd) < pu ? 1 : 0;
            Y += b ? u : -d;
            if(Y<=0) break;
            for(int i=0;i<NL;i++){
                if(Y<=lv[i]) cur[i]++;
                else if(cur[i]>0){
                    NE[i]++;
                    if(cur[i]<=MLEN) EPS[i][cur[i]]++; else EPS[i][MLEN+1]++;
                    cur[i]=0;
                }
            }
        }
    }
    printf("per-level strip episode tails: P(len>m), then per-8-step ratio at depth\n");
    for(int i=0;i<NL;i++){
        if(NE[i]<200) continue;
        printf("L=%.0f  episodes %lld\n", lv[i], NE[i]);
        double tail[9]={0};
        for(int mi=0;mi<8;mi++){
            int m=(mi+1)*8;
            long long above=0;
            for(int j=m+1;j<=MLEN+1;j++) above+=EPS[i][j];
            if(above<5){ tail[mi+1]=-1; break; }
            tail[mi+1]=(double)above/NE[i];
        }
        printf("   m=8..56 tails:");
        for(int mi=1;mi<8;mi++) if(tail[mi]>0) printf(" %.2e", tail[mi]);
        printf("\n   per-8-step ratios:");
        for(int mi=2;mi<8;mi++) if(tail[mi]>0 && tail[mi-1]>0)
            printf(" %.3f", tail[mi]/tail[mi-1]);
        /* per-step ratio at depth: (tail[7]/tail[6])^(1/8) if available */
        if(tail[6]>0 && tail[5]>0){
            double q8=tail[6]/tail[5];
            printf("   per-step ~%.4f  lambda ~%.4f  lambda*L^2 ~%.3f\n",
                pow(q8,0.125), -log(pow(q8,0.125)), -log(pow(q8,0.125))*lv[i]*lv[i]);
        } else printf("\n");
    }
    return 0;
}
