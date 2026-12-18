/* hspecg.c — grid-independence check of the spectral radius measurement:
   same kernel power iteration at h=0.005 vs h=0.0025 (V interpolated). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

#define XMAX 400.0
static double hg = 0.005;      /* grid of stored V */
static int N;
static double *V;
static double gam = 0.6309297535714574;
static double u, d, p;
static double h;               /* kernel discretization grid */

static inline double Vat(double x){
    if(x <= 0.0) return 0.0;
    if(x >= XMAX) return x;
    double fi = x/hg - 0.5;
    int i = (int)fi;
    double fr = fi - i;
    if(i < 0) return V[0];
    if(i >= N-1) return V[N-1];
    return V[i]*(1.0-fr) + V[i+1]*fr;
}

static void kstep(double *mass, double *out, int ngrid, double L){
    for(int i=0;i<ngrid;i++) out[i]=0.0;
    double invh = 1.0/h;
    for(int i=0;i<ngrid;i++){
        double m = mass[i];
        if(m==0.0) continue;
        double x = (i+0.5)*h;
        double vu = Vat(x+u), vd = Vat(x-d);
        double z = p*vu + (1.0-p)*vd;
        if(z<=0) continue;
        double pu = p*vu/z;
        double xu = x+u;
        if(xu <= L && xu > 0){
            double fi = xu*invh - 0.5;
            int j = (int)fi; double fr = fi-j;
            if(j>=0 && j<ngrid){ out[j]+=m*pu*(1-fr); if(j+1<ngrid) out[j+1]+=m*pu*fr; }
        }
        double xd = x-d;
        if(xd <= L && xd > 0){
            double fi = xd*invh - 0.5;
            int j = (int)fi; double fr = fi-j;
            if(j>=0 && j<ngrid){ out[j]+=m*(1-pu)*(1-fr); if(j+1<ngrid) out[j+1]+=m*(1-pu)*fr; }
        }
    }
}

static double specrad(double L, int *itout){
    int ngrid = (int)(L/h);
    double *m1 = malloc(sizeof(double)*ngrid);
    double *m2 = malloc(sizeof(double)*ngrid);
    for(int i=0;i<ngrid;i++) m1[i]=1.0/ngrid;
    double ratio=0, prevratio=0;
    int it;
    for(it=0; it<300000; it++){
        kstep(m1,m2,ngrid,L);
        double s1=0,s2=0;
        for(int i=0;i<ngrid;i++){ s1+=m1[i]; s2+=m2[i]; }
        ratio = s2/s1;
        double inv = 1.0/s2;
        for(int i=0;i<ngrid;i++) m1[i]=m2[i]*inv;
        if(it>100 && fabs(ratio-prevratio)<2e-13) break;
        prevratio=ratio;
    }
    *itout = it;
    free(m1); free(m2);
    return ratio;
}

int main(void){
    u = 1.0-gam; d = gam; p = gam;
    N = (int)(XMAX/hg);
    V = malloc(sizeof(double)*N);
    FILE *f = fopen("vchk.bin","rb");
    if(!f || fread(V,sizeof(double),N,f)!=(size_t)N){ fprintf(stderr,"need vchk.bin\n"); return 1; }
    fclose(f);

    printf("grid-independence: r(K_L) at h=0.005 vs h=0.0025\n");
    printf("  L      r(h=0.005)     r(h=0.0025)    diff        L^2 gapdiff\n");
    double Ls[4]={4.0,8.0,12.0,16.0};
    for(int li=0;li<4;li++){
        double L=Ls[li];
        int it1,it2;
        h=0.005;  double r1=specrad(L,&it1);
        h=0.0025; double r2=specrad(L,&it2);
        printf("  %4.1f  %.8f     %.8f    %+.2e   %+.4f\n",
            L, r1, r2, r2-r1, (r2-r1)*L*L);
    }
    return 0;
}
