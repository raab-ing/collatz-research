/* hsim.c — reload converged V, simulate h-transformed two-point walk,
   measure LINEAR-units tail of:
     (a) A_total = sum_s 3^{-Y_s}  (the pure occupation functional)
     (b) noise-at-floor: partial sum at times of deep dips (Y local min < 1)
   exponential integrability predicts exactly-linear log-tail in a. */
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
    double gamma = log(2.0)/log(3.0);
    u = 1.0 - gamma; d = gamma; p = gamma;
    N = (int)(XMAX/h);
    V = malloc(sizeof(double)*N);
    /* solve by iteration — same as htrans but fewer steps needed since
       ratios matter, and read checkpoint if present */
    FILE *f = fopen("vchk.bin","rb");
    int have = 0;
    if(f){ if(fread(V, sizeof(double), N, f) == (size_t)N) have = 1; fclose(f); }
    if(!have){
        for(int i=0;i<N;i++){ double x=(i+0.5)*h; V[i]=x; }
        double *W = malloc(sizeof(double)*N);
        for(int it=0; it<40000; it++){
            double maxdiff = 0;
            for(int i=0;i<N;i++){
                double x=(i+0.5)*h;
                W[i] = p*Vat(x+u) + (1.0-p)*Vat(x-d);
            }
            for(int i=0;i<N;i++){ double dd=fabs(W[i]-V[i]); if(dd>maxdiff)maxdiff=dd; V[i]=W[i]; }
            if(maxdiff < 1e-11) break;
        }
        f = fopen("vchk.bin","wb"); fwrite(V, sizeof(double), N, f); fclose(f);
        fprintf(stderr,"V solved+saved\n");
    } else fprintf(stderr,"V loaded\n");

    int ntraj = 1000000;
    int T = 3000;
    /* linear-A histogram: bin width 1.0, A in [0,60) */
    int HIST[60]={0};
    long long cnt=0;
    double mean=0;
    for(int tj=0; tj<ntraj; tj++){
        double x = 0.5;
        double A = 0;
        for(int s=1; s<=T; s++){
            double vu = Vat(x+u), vd = Vat(x-d), vx = Vat(x);
            double pu = p*vu, pd = (1.0-p)*vd;
            if(pu+pd <= 0) break;
            if(unif()*(pu+pd) < pu) x = x+u; else x = x-d;
            if(x <= 0) break;
            A += pow(3.0, -x);
            if(A > 1000) break; /* saturation guard */
        }
        cnt++;
        mean += A;
        int b = (int)A;
        if(b>=0 && b<60) HIST[b]++;
    }
    printf("trajs %lld meanA %.4f\n", cnt, mean/cnt);
    printf("linear tail: a-bin : survival P(A>a) : incr bits per unit\n");
    long long surv = cnt;
    double prevsurp = -1;
    for(int b=0;b<60;b++){
        /* survival above b = 1 - cdf(b) — compute from remaining */
        long long above = 0;
        for(int j=b+1;j<60;j++) above += HIST[j];
        if(above==0) break;
        double ps = (double)above/cnt;
        if(ps < 1e-7) break;
        double inc = prevsurp>0 ? log2(prevsurp/ps) : 0;
        printf("  a=%2d  P(A>a)=%.3e  incr=%.3f bits/unit\n", b, ps, inc);
        prevsurp = ps;
    }
    return 0;
}
