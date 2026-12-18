/* hdepth.c — within strip episodes at level L: distribution of the minimum
   depth reached (how far below L the episode dives). Tests the gambler's-
   ruin-against-drift cost prediction exp(-c z / L) behind the E.6 proof. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>

static uint64_t rngs = 0x1a2b3c4d5e6f7788ull;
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

    /* levels 4, 6, 8: histogram of dive depth z = L - (episode minimum) */
    int Ls[3]={4,6,8};
    int T=5000; long long trials=20000;
    for(int li=0;li<3;li++){
        double L=Ls[li];
        static double dz[16]={0};  /* depth tail counts: z in [j, j+1) */
        for(int i=0;i<16;i++) dz[i]=0;
        long long neps=0;
        for(long long tr=0;tr<trials;tr++){
            double Y=0.5;
            int instrip=0; double epmin=0;
            for(int t=1;t<=T;t++){
                double vu = Vat(Y+u), vd = Vat(Y-d);
                double pu = p*vu, pd = (1.0-p)*vd;
                if(pu+pd<=0) break;
                int b = unif()*(pu+pd) < pu ? 1 : 0;
                Y += b ? u : -d;
                if(Y<=0) break;
                int in = (Y<=L);
                if(in && !instrip){ instrip=1; epmin=Y; }
                else if(in){ if(Y<epmin) epmin=Y; }
                else if(!in && instrip){
                    /* episode ended: record dive depth */
                    double z = L - epmin;
                    neps++;
                    for(int j=0;j<15;j++) if(z>=j) dz[j]++;
                    instrip=0;
                }
            }
        }
        printf("L=%d episodes %lld — P(dive depth > z):\n", Ls[li], neps);
        for(int j=1;j<=8;j++){
            double pp=dz[j]/neps;
            if(pp<1e-4) break;
            /* scaled coordinate: z/L — collapse test across levels */
            printf("  z=%d (z/L=%.3f): P=%.4f  -log(P)*L/z=%.3f\n",
                j, (double)j/Ls[li], pp, -log(pp)*Ls[li]/j);
        }
    }
    return 0;
}
