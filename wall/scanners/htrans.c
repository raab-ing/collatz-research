/* htrans.c — harmonic function + Doob h-transform simulator for the
   centered two-point walk: increments +u w.p. p, -d w.p. 1-p,
   u = 1-gamma, d = gamma, gamma = log_3 2, p = gamma (centered).
   
   Step 1: solve V(x) = p V(x+u) + (1-p) V(x-d) on fine grid, x > 0,
           V(x)=0 for x<=0, normalize V(x) ~ x at large x (centered walk).
   Step 2: simulate h-transformed chain: from x, move to x+xi w.p.
           P(xi) V(x+xi) / V(x)  (zero prob if x+xi <= 0).
   Step 3: measure noise functional  S = sum over odd positions 3^{-Y_s}
           hmm — actually measure full sum A = sum_s 3^{-Y_s} tail stats.
   
   Calibration mode: symmetric +-1 lattice walk (u=d=1, p=1/2):
   exact solution V(x) = x. Run with -lat flag. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>

static uint64_t rngs = 0x9e3779b97f4a7c15ull;
static inline uint64_t xr(void){ rngs^=rngs<<13; rngs^=rngs>>7; rngs^=rngs<<17; return rngs; }
static inline double unif(void){ return (xr()>>11) * (1.0/9007199254740992.0); }

/* grid: x in (0, XMAX], step h. index i corresponds to x = (i+0.5)*h */
#define XMAX 400.0
static double h;
static int N;
static double *V;
static double u, d, p;

static inline double Vat(double x){
    if(x <= 0.0) return 0.0;
    if(x >= XMAX) return x; /* asymptotic linear for centered walk */
    double fi = x/h - 0.5;
    int i = (int)fi;
    double fr = fi - i;
    if(i < 0) return V[0];
    if(i >= N-1) return V[N-1];
    return V[i]*(1.0-fr) + V[i+1]*fr;
}

int main(int argc, char**argv){
    int lattice = 0;
    for(int i=1;i<argc;i++) if(argv[i][1]=='l') lattice = 1;
    if(lattice){ u = 1.0; d = 1.0; p = 0.5; h = 0.02; }
    else {
        double gamma = log(2.0)/log(3.0);
        u = 1.0 - gamma; d = gamma; p = gamma;
        h = 0.005;
    }
    N = (int)(XMAX/h);
    V = malloc(sizeof(double)*N);
    /* init: linear, zero below 0 */
    for(int i=0;i<N;i++){ double x=(i+0.5)*h; V[i]=x; }
    /* iterate the harmonic equation */
    double *W = malloc(sizeof(double)*N);
    for(int it=0; it<40000; it++){
        double maxdiff = 0;
        for(int i=0;i<N;i++){
            double x=(i+0.5)*h;
            double w = p*Vat(x+u) + (1.0-p)*Vat(x-d);
            W[i]=w;
        }
        for(int i=0;i<N;i++){ double dd=fabs(W[i]-V[i]); if(dd>maxdiff)maxdiff=dd; V[i]=W[i]; }
        if(maxdiff < 1e-13){ printf("converged it=%d\n", it); break; }
        if(it==39999) printf("NOT converged, maxdiff=%.3e\n", maxdiff);
    }
    /* normalize so slope at large x is 1: check V(x)/x at x=100,200,300 */
    for(double xx=50; xx<=300; xx+=50) printf("V(%.0f)/x = %.6f  V=%.4f\n", xx, Vat(xx)/xx, Vat(xx));
    /* lattice calibration: V(x) should equal x exactly */
    if(lattice){
        for(double xx=0.1; xx<=5.0; xx+=0.7) printf("lat V(%.2f)=%.4f (should be %.2f)\n", xx, Vat(xx), xx);
    }
    /* rescale V so V(x)~x: compute scale factor from large-x */
    double sc = Vat(300.0)/300.0;
    printf("scale factor (V/x at 300) = %.8f — normalizing\n", sc);
    /* Vat uses raw V; apply scale in simulation prob: ratio V(x+xi)/V(x) scale-invariant. fine. */

    /* simulate h-transformed chain, measure sum A = sum_{s=1}^{T} 3^{-Y_s} stats
       plus tail of A at large T (converges a.s. if integrability holds) */
    int ntraj = 200000;
    int T = 4000;
    /* bins for A total in units of bits: z = log2(A) */
    double sumlog=0, sumlog2=0; int cnt=0;
    double maxA = 0;
    /* histogram of z = log2 A in [ -5, 15 ) step 0.5 */
    int HIST[80]={0};
    for(int tj=0; tj<ntraj; tj++){
        double x = 1.0; /* start height 1 hmm — start near boundary: x=h */
        if(!lattice) x = 0.5;
        double A = 0;
        for(int s=1; s<=T; s++){
            double up = unif() < p;
            double xn = up ? x+u : x-d;
            double vn = Vat(xn), vx = Vat(x);
            if(vn <= 0){ xn = x+u; vn = Vat(xn); if(vn<=0) break; } /* forced up */
            double pw = (up?p:(1.0-p)) * vn/vx;
            double pwalt = (up?(1.0-p):p) * Vat(up?x-d:x+u)/vx;
            double acc = pw/(pw+pwalt);
            if(unif() < acc) x = xn; else x = up?x-d:x+u;
            if(x <= 0){ break; } /* should never happen under h-transform */
            A += pow(3.0, -x);
            if(x > XMAX-10) { /* walk escaped high — remaining contribution negligible */ }
        }
        if(A<=0) continue;
        double z = log2(A);
        sumlog += z; sumlog2 += z*z; cnt++;
        if(A>maxA) maxA=A;
        int b = (int)((z+5.0)/0.5);
        if(b<0)b=0; if(b>79)b=79;
        HIST[b]++;
    }
    printf("trajs %d  mean log2A %.3f  sd %.3f  maxA %.3f (log2 %.2f)\n",
           cnt, sumlog/cnt, sqrt(sumlog2/cnt - (sumlog/cnt)*(sumlog/cnt)), maxA, log2(maxA));
    printf("histogram z=log2A (bin center : count, tail shape in bits):\n");
    for(int b=0;b<80;b++){
        if(HIST[b]==0) continue;
        double zc = -5.0 + (b+0.5)*0.5;
        printf("  z=%5.1f  n=%7d  freq=%.3e\n", zc, HIST[b], (double)HIST[b]/cnt);
    }
    return 0;
}
