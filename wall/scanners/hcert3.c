/* hcert3.c â€” rigorous certification of r(K_L) <= mu, ulp-widened intervals */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include "ivlib.h"

static double gam = 0.6309297535714574;
static double u, d, p;
static double h;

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
            if(fi < 0.0){ out[0]+=m*p; }
            else {
                int j = (int)floor(fi); double fr = fi-j;
                if(j>=ngrid-1){ out[ngrid-1]+=m*p; }
                else { out[j]+=m*p*(1-fr); out[j+1]+=m*p*fr; }
            }
        }
        double xd = x-d;
        if(xd > 0){
            double fi = xd*invh - 0.5;
            if(fi < 0.0){ out[0]+=m*(1-p); }
            else {
                int j = (int)floor(fi); double fr = fi-j;
                if(j>=ngrid-1){ out[ngrid-1]+=m*(1-p); }
                else { out[j]+=m*(1-p)*(1-fr); out[j+1]+=m*(1-p)*fr; }
            }
        }
    }
}

/* spread mass landing near position interval [xlo,xhi] — center-to-center
   interpolation: fi = x/h - 0.5, cell j0 = floor(fi) gets (1-fr), j0+1
   gets fr. target cell J receives: share-a from fi in [J,J+1) weight
   1-(fi-J); share-b from fi in [J-1,J) weight fi-(J-1). */
static void spread(iv *out, int ngrid, double xlo, double xhi, iv w){
    double invh = 1.0/h;
    double flo = xlo*invh - 0.5, fhi = xhi*invh - 0.5;
    if(fhi < 0.0 || flo >= ngrid) return;
    int jlo = (int)floor(flo)-1, jhi = (int)floor(fhi)+1;
    if(jlo<0) jlo=0;
    if(jhi>=ngrid) jhi=ngrid-1;
    for(int j=jlo; j<=jhi; j++){
        double wlo = 0.0, whi = 0.0;
        /* share-a: fi in [j, j+1) */
        double a_lo = flo > j ? flo : (double)j;
        double a_hi = fhi < j+1 ? fhi : (double)(j+1);
        if(a_hi > a_lo){
            double frlo = a_lo - j, frhi = a_hi - j;
            wlo += dn(1-frhi); whi += up(1-frlo);
        }
        /* share-b: fi in [j-1, j) */
        double b_lo = flo > j-1 ? flo : (double)(j-1);
        double b_hi = fhi < j ? fhi : (double)j;
        if(b_hi > b_lo){
            double frlo = b_lo - (j-1), frhi = b_hi - (j-1);
            wlo += dn(frlo); whi += up(frhi);
        }
        /* clamp share-c for cell 0: fi < 0 -> all mass to cell 0 */
        if(j==0 && flo < 0.0){
            if(fhi <= 0.0){ wlo += 1.0; whi += 1.0; }
            else { whi += 1.0; }  /* straddle — conservative */
        }
        /* clamp share for last cell: fi >= ngrid-1 -> all mass there */
        if(j==ngrid-1 && fhi >= ngrid-1){
            if(flo >= ngrid-1){ wlo += 1.0; whi += 1.0; }
            else { whi += 1.0; }
        }
        if(whi<=0.0) continue;
        iv frac = { dn(wlo), up(whi) };
        iv contrib = iv_mul(w, frac);
        out[j] = iv_add(out[j], contrib);
    }
}

static void kstep_iv(iv *mass, iv *out, int ngrid, double L){
    for(int i=0;i<ngrid;i++){ out[i].lo=0.0; out[i].hi=0.0; }
    iv gg = { gam*(1-1e-13), gam*(1+1e-13) };   /* gamma padded enclosure */
    iv uu = { u*(1-1e-13), u*(1+1e-13) };
    iv pp = gg;      /* up prob = gamma */
    iv qq = uu;      /* down prob = 1-gamma â€” hmm â€” see note in main */
    for(int i=0;i<ngrid;i++){
        if(mass[i].hi==0.0) continue;
        double x = (i+0.5)*h;
        /* up landing x+u, killed above L */
        double xu_lo = dn(x + uu.lo), xu_hi = up(x + uu.hi);
        if(xu_hi > 0 && xu_lo <= L){
            /* overlap with survival region (0,L] — overcount is safe */
            double xl = xu_lo > 1e-300 ? xu_lo : 1e-300;
            double xh = xu_hi <= L ? xu_hi : L;
            iv wgt = iv_mul(mass[i], pp);
            spread(out, ngrid, xl, xh, wgt);
        }
        /* down landing x-d, killed at 0 */
        double xd_lo = dn(x - gg.hi), xd_hi = up(x - gg.lo);
        if(xd_hi > 0 && xd_lo <= L){
            double xl = xd_lo > 1e-300 ? xd_lo : 1e-300;
            double xh = xd_hi <= L ? xd_hi : L;
            iv wgt = iv_mul(mass[i], qq);
            spread(out, ngrid, xl, xh, wgt);
        }
    }
}

int main(int argc, char **argv){
    u = 1.0-gam; d = gam; p = gam;
    h = 0.005;
    double L = argc>1 ? atof(argv[1]) : 8.0;
    double margin = argc>2 ? atof(argv[2]) : 1e-5;
    int ngrid=(int)(L/h);
    double *m1=malloc(sizeof(double)*ngrid), *m2=malloc(sizeof(double)*ngrid);
    for(int i=0;i<ngrid;i++) m1[i]=1.0/ngrid;
    double ratio=0,prev=0;
    int it;
    for(it=0;it<500000;it++){
        kstep_plain(m1,m2,ngrid,L);
        double s2=0;
        for(int i=0;i<ngrid;i++) s2+=m2[i];
        ratio=s2;
        double inv=1.0/s2;
        for(int i=0;i<ngrid;i++) m1[i]=m2[i]*inv;
        if(it>100 && fabs(ratio-prev)<1e-14) break;
        prev=ratio;
    }
    printf("L=%.1f witness r = %.10f (it %d)\n", L, ratio, it);

    double mu = ratio*(1+margin);
    iv *wi = malloc(sizeof(iv)*ngrid), *wo = malloc(sizeof(iv)*ngrid);
    for(int i=0;i<ngrid;i++) wi[i]=iv_pt(m1[i]);
    kstep_iv(wi, wo, ngrid, L);
    int pass=0, fail=0;
    for(int j=0;j<ngrid;j++){
        if(m1[j]<=0) continue;
        double rhs = dn(mu*m1[j]);
        if(wo[j].hi <= rhs) pass++;
        else {
            fail++;
            if(fail<=5) printf("  viol j=%d x=%.3f over %.3e rel\n",
                j,(j+0.5)*h, wo[j].hi/rhs - 1.0);
        }
    }
    printf("CERT: %d pass %d fail / %d cells\n", pass, fail, ngrid);
    if(fail==0) printf("  r(K_%.1f) <= %.10f  *** CERTIFIED ***\n", L, mu);
    return fail!=0;
}
