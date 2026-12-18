/* hoccp.c — proof-input measurements in the infinite meander:
   (i)   total occupation time of band B_0=(0,1]: tail in duration m
   (ii)  number of entries into low strip (0,2): geometric-tail check
   (iii) per-band occupation T_k for k=0..10 — mean and max structure */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>

static uint64_t rngs = 0x5544332211aabbcll;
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

    int T=2000; long long trials=200000;
    /* per-trajectory total occupation of band0, binned: 0,1,2,...,30+ */
    int HISTB0[32]={0};
    /* entries into strip (0,2): distribution of count 0..20+ */
    int HISTE[22]={0};
    /* mean occupation per band */
    double occ[12]={0}; long long ntr=0;
    for(long long tr=0;tr<trials;tr++){
        double Y=0.5;
        int tb0=0, entries=0, instrip=0;
        int ob[12]={0};
        for(int t=1;t<=T;t++){
            double vu = Vat(Y+u), vd = Vat(Y-d);
            double pu = p*vu, pd = (1.0-p)*vd;
            if(pu+pd<=0) break;
            int b = unif()*(pu+pd) < pu ? 1 : 0;
            Y += b ? u : -d;
            if(Y<=0) break;
            if(Y<=1.0) tb0++;
            int in = (Y<=2.0);
            if(in && !instrip) entries++;
            instrip = in;
            int k=(int)Y; if(k<12) ob[k]++;
        }
        ntr++;
        for(int k=0;k<12;k++) occ[k]+=ob[k];
        if(tb0<31) HISTB0[tb0]++; else HISTB0[31]++;
        if(entries<21) HISTE[entries]++; else HISTE[21]++;
    }
    printf("mean occupation steps per band per trajectory (T=%d):\n", T);
    for(int k=0;k<12;k++) printf("  band %2d: %.4f\n", k, occ[k]/ntr);
    printf("\ntotal-band0-occupation distribution (P(T0>m) tail):\n");
    long long above=0;
    for(int m=20;m>=0;m--){
        above=0;
        for(int j=m+1;j<32;j++) above+=HISTB0[j];
        if(above>0 && m<=20)
            printf("  m=%2d  P(T0>m)=%.3e\n", m, (double)above/ntr);
    }
    printf("\nentries-into-strip(0,2) distribution (P(E>j) tail — geometric check):\n");
    for(int j=0;j<=12;j++){
        above=0;
        for(int jj=j+1;jj<22;jj++) above+=HISTE[jj];
        printf("  j=%2d  P(E>j)=%.3e  ratio-to-prev", j, (double)above/ntr);
        if(j>0){
            long long ab2=0;
            for(int jj=j;jj<22;jj++) ab2+=HISTE[jj];
            if(above>0) printf(" %.3f", (double)above/ab2);
        }
        printf("\n");
    }
    return 0;
}
