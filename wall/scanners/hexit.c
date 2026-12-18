/* hexit.c — the Doeblin condition measurement: distribution of strip-exit
   positions in W_out=(2, 3-gamma], pooled over entries. If the density is
   bounded below on a positive-length subinterval regardless of entry point,
   condition (B.3.1) holds and r(R)<1 follows classically. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>

static uint64_t rngs = 0x77aa11bb22cc334ll;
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

    int T=1500; long long trials=100000;
    /* exit positions in (2, 3-gamma]: bin width 0.05 over window width u=0.369 */
    double w0 = 2.0, w1 = 3.0-gam;
    int NB = 20;
    long long HIST[20]={0};
    long long nexit=0;
    /* also entry positions in (2-gam, 2] — for correlation check */
    long long HISTE[20]={0};
    for(long long tr=0;tr<trials;tr++){
        double Y=0.5;
        int instrip = 1;
        for(int t=1;t<=T;t++){
            double vu = Vat(Y+u), vd = Vat(Y-d);
            double pu = p*vu, pd = (1.0-p)*vd;
            if(pu+pd<=0) break;
            int b = unif()*(pu+pd) < pu ? 1 : 0;
            double Yn = Y + (b ? u : -d);
            if(Yn<=0) break;
            int wasin = (Y<=2.0);
            int nowin = (Yn<=2.0);
            if(wasin && !nowin){
                /* upward exit at position Yn */
                if(Yn < w1){
                    int bin=(int)((Yn-w0)/(w1-w0)*NB);
                    if(bin<0)bin=0; if(bin>=NB)bin=NB-1;
                    HIST[bin]++; nexit++;
                }
            }
            if(!wasin && nowin){
                int bin=(int)((Yn-(2.0-gam))/gam*NB);
                if(bin<0)bin=0; if(bin>=NB)bin=NB-1;
                HISTE[bin]++;
            }
            Y = Yn;
        }
    }
    printf("exit positions over W_out=(2,%.3f], %lld exits, density per bin:\n", w1, nexit);
    for(int b=0;b<NB;b++){
        double lo = w0+(w1-w0)*b/NB;
        printf("  [%.3f,%.3f): %.4f\n", lo, lo+(w1-w0)/NB, (double)HIST[b]/nexit);
    }
    printf("\nentry positions over W_in=(%.3f,2] (correlation reference):\n", 2.0-gam);
    long long tot=0; for(int b=0;b<NB;b++) tot+=HISTE[b];
    for(int b=0;b<NB;b++){
        double lo = (2.0-gam)+gam*b/NB;
        if(tot) printf("  [%.3f,%.3f): %.4f\n", lo, lo+gam/NB, (double)HISTE[b]/tot);
    }
    return 0;
}
