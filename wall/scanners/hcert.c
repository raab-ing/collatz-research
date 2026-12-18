/* hcert.c — certification step 1: extract converged Perron eigenvector of
   the plain strip kernel, compute componentwise Collatz-Wielandt ratios
   (Mw)(j)/w(j) — feasibility and slack measurement for interval cert. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

static double gam = 0.6309297535714574;
static double u, d, p;
static double h;

/* forward mass step as before, but also record into w-out for ratio test */
static void kstep_plain(double *mass, double *out, int ngrid, double L){
    for(int i=0;i<ngrid;i++) out[i]=0.0;
    double invh = 1.0/h;
    for(int i=0;i<ngrid;i++){
        double m = mass[i];
        if(m==0.0) continue;
        double x = (i+0.5)*h;
        double xu = x+u;
        if(xu <= L){
            double fi = xu*invh - 0.5;
            int j = (int)fi; double fr = fi-j;
            if(j>=0 && j<ngrid){ out[j]+=m*p*(1-fr); if(j+1<ngrid) out[j+1]+=m*p*fr; }
        }
        double xd = x-d;
        if(xd > 0){
            double fi = xd*invh - 0.5;
            int j = (int)fi; double fr = fi-j;
            if(j>=0 && j<ngrid){ out[j]+=m*(1-p)*(1-fr); if(j+1<ngrid) out[j+1]+=m*(1-p)*fr; }
        }
    }
}

int main(void){
    u = 1.0-gam; d = gam; p = gam;
    h = 0.005;
    double L = 8.0;
    int ngrid=(int)(L/h);
    double *m1=malloc(sizeof(double)*ngrid), *m2=malloc(sizeof(double)*ngrid);
    for(int i=0;i<ngrid;i++) m1[i]=1.0/ngrid;
    double ratio=0,prev=0;
    int it;
    for(it=0;it<400000;it++){
        kstep_plain(m1,m2,ngrid,L);
        double s2=0;
        for(int i=0;i<ngrid;i++) s2+=m2[i];
        ratio=s2;   /* mass vector is kept normalized, s2 is contraction */
        double inv=1.0/s2;
        for(int i=0;i<ngrid;i++) m1[i]=m2[i]*inv;
        if(it>100 && fabs(ratio-prev)<1e-14) break;
        prev=ratio;
    }
    printf("converged at it %d, r ~ %.10f\n", it, ratio);
    /* m1 is now the Perron eigenvector (unit sum). one more step UNNORMALIZED: */
    kstep_plain(m1,m2,ngrid,L);
    /* componentwise Collatz-Wielandt ratios */
    double rmin=1e9, rmax=0, rmean=0; int cnt=0;
    int jmin=-1, jmax=-1;
    for(int j=0;j<ngrid;j++){
        if(m1[j]<=1e-300) continue;
        double rj = m2[j]/m1[j];
        rmean+=rj; cnt++;
        if(rj<rmin){ rmin=rj; jmin=j; }
        if(rj>rmax){ rmax=rj; jmax=j; }
    }
    rmean/=cnt;
    printf("collatz-wielandt ratios over %d live cells:\n", cnt);
    printf("  min %.10f at j=%d (x=%.3f)\n", rmin, jmin, (jmin+0.5)*h);
    printf("  max %.10f at j=%d (x=%.3f)\n", rmax, jmax, (jmax+0.5)*h);
    printf("  mean %.10f   spread %.2e\n", rmean, rmax-rmin);
    /* slack available: margin analysis */
    printf("  => certifying mu = r*(1+1e-5) requires all ratios <= r*(1+1e-5):\n");
    printf("     max ratio %.10f  vs  r*(1+1e-5) = %.10f  slack %.2e\n",
        rmax, ratio*(1+1e-5), ratio*(1+1e-5)-rmax);
    return 0;
}
