/* vcheck.c — verify the solved V: harmonic-equation residual and
   h-transform normalization sanity at representative heights. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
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
    printf(" x      V(x)     residual |V - E[V(x+xi)]|   rel      h-norm sum pV(x+xi)/V(x)\n");
    for(double x=0.2; x<=30; x*=1.7){
        double res = fabs(Vat(x) - (p*Vat(x+u)+(1-p)*Vat(x-d)));
        double rel = res/Vat(x);
        double hn = (p*Vat(x+u)+(1-p)*Vat(x-d))/Vat(x);
        printf("%6.2f  %8.4f   %.3e  %.2e   %.6f\n", x, Vat(x), res, rel, hn);
    }
    /* ratio accuracy: at small x the ratio V(x+u)/V(x) drives everything */
    printf("\nkey ratios near boundary:\n");
    for(double x=0.05; x<=2.0; x+=0.3)
        printf(" x=%.2f  V(x+u)/V(x)=%.4f  V(x-d>0?%d)/V(x)=%.4f\n",
            x, Vat(x+u)/Vat(x), x-d>0?1:0, x-d>0?Vat(x-d)/Vat(x):0.0);
    return 0;
}
