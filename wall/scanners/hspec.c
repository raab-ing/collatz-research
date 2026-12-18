/* hspec.c — spectral radius of the substochastic killed strip kernel K_L
   by power iteration on the fine grid. The direct certification target:
   r(K_L) vs the needed 1 - c/L^2 scaling. */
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

/* one kernel step: mass at grid position x moves up with prob pu(x) to x+u,
   down with 1-pu to x-d — mass landing outside (0,L] or at/below 0 is KILLED.
   landing positions interpolated onto the grid. mass vector update. */
static void kstep(double *mass, double *out, int ngrid, double L){
    for(int i=0;i<ngrid;i++) out[i]=0.0;
    double invh = 1.0/h;
    for(int i=0;i<ngrid;i++){
        double m = mass[i];
        if(m==0.0) continue;
        double x = (i+0.5)*h;
        double vu = Vat(x+u), vd = Vat(x-d);
        double z = p*vu + (1.0-p)*vd;
        if(z<=0) continue;             /* dead state — mass lost */
        double pu = p*vu/z;
        /* up landing */
        double xu = x+u;
        if(xu <= L && xu > 0){
            double fi = xu*invh - 0.5;
            int j = (int)fi; double fr = fi-j;
            if(j>=0 && j<ngrid){ out[j]+=m*pu*(1-fr); if(j+1<ngrid) out[j+1]+=m*pu*fr; }
        }
        /* down landing */
        double xd = x-d;
        if(xd <= L && xd > 0){
            double fi = xd*invh - 0.5;
            int j = (int)fi; double fr = fi-j;
            if(j>=0 && j<ngrid){ out[j]+=m*(1-pu)*(1-fr); if(j+1<ngrid) out[j+1]+=m*(1-pu)*fr; }
        }
    }
}

int main(void){
    u = 1.0-gam; d = gam; p = gam;
    N = (int)(XMAX/h);
    V = malloc(sizeof(double)*N);
    FILE *f = fopen("vchk.bin","rb");
    if(!f || fread(V,sizeof(double),N,f)!=(size_t)N){ fprintf(stderr,"need vchk.bin\n"); return 1; }
    fclose(f);

    printf("spectral radius r(K_L) by power iteration, vs 1-c/L^2 scaling:\n");
    printf("  L     r(K_L)         1-r         L^2(1-r)    iterations\n");
    for(double L=2.0; L<=16.01; L+=2.0){
        int ngrid = (int)(L/h);
        double *m1 = malloc(sizeof(double)*ngrid);
        double *m2 = malloc(sizeof(double)*ngrid);
        for(int i=0;i<ngrid;i++) m1[i]=1.0/ngrid;   /* uniform start */
        double prevratio=0, ratio=0;
        int it;
        for(it=0; it<200000; it++){
            kstep(m1,m2,ngrid,L);
            double s1=0,s2=0;
            for(int i=0;i<ngrid;i++){ s1+=m1[i]; s2+=m2[i]; }
            ratio = s2/s1;
            /* renormalize to avoid underflow */
            double inv = 1.0/s2;
            for(int i=0;i<ngrid;i++) m1[i]=m2[i]*inv;
            if(it>50 && fabs(ratio-prevratio)<1e-12) break;
            prevratio=ratio;
        }
        double gap = 1.0-ratio;
        printf("  %4.1f  %.8f   %.6f    %.4f      %d\n",
            L, ratio, gap, gap*L*L, it);
        free(m1); free(m2);
    }
    return 0;
}
