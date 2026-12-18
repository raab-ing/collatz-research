/* hdrift.c — local drift mu(x) and variance sigma^2(x) of the h-transformed
   walk as functions of position, computed exactly from the solved V.
   Inputs for the eigenfunction lemma verification (E.3 sub-inputs E-a, E-b). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

#define XMAX 400.0
static double h = 0.005;
static int N;
static double *V;
static double gam = 0.6309297535714574;
static double u, d, p;

static double Vat(double x){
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

    printf("  x        P_up      mu(x)     sigma^2(x)   mu/sigma^2\n");
    /* scan positions on a fine offset grid — positions of the walk live
       on cosets but the kernel is defined for all x in principle */
    for(double x=0.05; x<=12.0; x += (x<2.0?0.05:(x<5?0.25:1.0))){
        double vu = Vat(x+u), vd = Vat(x-d), v0 = Vat(x);
        double pu_raw = p*vu, pd_raw = (1.0-p)*vd;
        double z = pu_raw + pd_raw;
        if(z <= 0){ printf("%.2f  dead\n", x); continue; }
        double pu = pu_raw/z;              /* h-transformed up-probability */
        double mu = pu*u - (1-pu)*d;
        double ex2 = pu*u*u + (1-pu)*d*d;
        double var = ex2 - mu*mu;
        printf("%7.2f  %.5f   %+.5f   %.5f      %+.4f\n", x, pu, mu, var, mu/var);
    }
    /* harmonicity sanity: p vu + (1-p) vd should equal v0 exactly in interior */
    printf("\nharmonicity residual check (should be ~0):\n");
    for(double x=1.0; x<=8.0; x+=1.0){
        double vu = Vat(x+u), vd = Vat(x-d), v0 = Vat(x);
        double z = p*vu + (1.0-p)*vd;
        printf("  x=%.1f  z/v0-1 = %.2e   v0=%.5f  v0/x=%.4f\n", x, z/v0-1.0, v0, v0/x);
    }
    return 0;
}
