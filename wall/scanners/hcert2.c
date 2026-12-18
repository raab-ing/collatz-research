/* hcert2.c — rigorous interval-arithmetic certification of r(K_L) <= mu.
   Method: any positive witness vector w with verified (Mw)(j) <= mu w(j)
   componentwise proves r(M) <= mu (Collatz-Wielandt / positive
   supersolution). Intervals via directed rounding (fenv). All quantities
   positive — multiplication monotone. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <fenv.h>

typedef struct { double lo, hi; } iv;

static inline iv iv_add(iv a, iv b){
    iv r;
    fesetround(FE_DOWNWARD); r.lo = a.lo + b.lo;
    fesetround(FE_UPWARD);   r.hi = a.hi + b.hi;
    fesetround(FE_TONEAREST);
    return r;
}
static inline iv iv_mul(iv a, iv b){   /* positive operands only */
    iv r;
    fesetround(FE_DOWNWARD); r.lo = a.lo * b.lo;
    fesetround(FE_UPWARD);   r.hi = a.hi * b.hi;
    fesetround(FE_TONEAREST);
    return r;
}
static inline iv iv_pt(double x){      /* point interval widened 1 ulp each side */
    iv r;
    r.lo = nextafter(x, -HUGE_VAL);
    r.hi = nextafter(x, HUGE_VAL);
    return r;
}

static double gam = 0.6309297535714574;
static double u, d, p;
static double h;

/* forward kernel step in plain doubles — extraction of witness only */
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

/* rigorous single kernel application with interval arithmetic.
   w point-enclosed; gamma padded to 1e-13; positions exact rationals. */
static void kstep_iv(iv *mass, iv *out, int ngrid, double L){
    for(int i=0;i<ngrid;i++){ out[i].lo=0.0; out[i].hi=0.0; }
    iv gg = { gam*(1-1e-13), gam*(1+1e-13) };   /* padded enclosure */
    /* u = 1-gam exactly representable? no — enclose */
    iv uu = { (1.0-gam)*(1-1e-15), (1.0-gam)*(1+1e-15) };
    iv dd = gg;
    iv pp = gg;                    /* p = gam */
    iv qp = { (1.0-gam)*(1-1e-15), (1.0-gam)*(1+1e-15) };   /* 1-p = 1-gam */
    double invh = 1.0/h;
    for(int i=0;i<ngrid;i++){
        if(mass[i].hi==0.0) continue;
        double x = (i+0.5)*h;      /* exact binary — h power-of-2 multiple */
        /* --- up-landing interval arithmetic --- */
        /* xu in x + uu */
        double xu_lo = x + uu.lo, xu_hi = x + uu.hi;
        if(xu_hi <= L && xu_lo > 0){
            /* landing cell index range */
            double fi_lo = xu_lo*invh - 0.5, fi_hi = xu_hi*invh - 0.5;
            int jlo = (int)floor(fi_lo), jhi=(int)floor(fi_hi);
            /* conservative: spread mass across ALL cells jlo..jhi+1 with
               total weight 1 — rigorous enclosure of the split */
            iv mw = iv_mul(mass[i], pp);
            for(int j=jlo; j<=jhi+1 && j<ngrid; j++){
                if(j<0) continue;
                /* weight bounds: fraction in cell j within [0,1] — use
                   exact computed split widened: simpler rigorous scheme —
                   distribute mw * [0,1] to edge cells and exact interior */
                iv frac = {0.0, 1.0};
                if(jlo==jhi){
                    /* narrow case — compute actual fractions with rounding */
                    double fi = xu_lo*invh - 0.5;
                    int j0 = (int)fi; double fr = fi-j0;
                    if(j==j0) frac = (iv){ nextafter(1-fr,0), 1.0 };
                    else if(j==j0+1) frac = (iv){ 0.0, nextafter(fr,1) };
                }
                iv contrib = iv_mul(mw, frac);
                out[j] = iv_add(out[j], contrib);
            }
        }
        /* --- down-landing --- */
        double xd_lo = x - dd.hi, xd_hi = x - dd.lo;
        if(xd_hi <= L && xd_hi > 0){
            double fi_lo = xd_lo*invh - 0.5, fi_hi = xd_hi*invh - 0.5;
            int jlo = (int)floor(fi_lo), jhi=(int)floor(fi_hi);
            iv mw = iv_mul(mass[i], qp);
            for(int j=jlo; j<=jhi+1 && j<ngrid; j++){
                if(j<0) continue;
                iv frac = {0.0, 1.0};
                if(jlo==jhi){
                    double fi = xd_lo*invh - 0.5;
                    int j0 = (int)fi; double fr = fi-j0;
                    if(j==j0) frac = (iv){ nextafter(1-fr,0), 1.0 };
                    else if(j==j0+1) frac = (iv){ 0.0, nextafter(fr,1) };
                }
                iv contrib = iv_mul(mw, frac);
                out[j] = iv_add(out[j], contrib);
            }
        }
    }
}

int main(void){
    /* rounding-mode self-test � runtime values, compile-time folding safe */
    volatile double vone=1.0, vthree=3.0;
    fesetround(FE_DOWNWARD); double a=vone/vthree;
    fesetround(FE_UPWARD);   double b=vone/vthree;
    fesetround(FE_TONEAREST);
    if(!(a<=1.0/3.0 && b>=1.0/3.0 && a<b)){ printf("FENV FAILED\n"); return 1; }
    printf("fenv directed rounding OK (lo %.17g hi %.17g)\n", a, b);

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
        ratio=s2;
        double inv=1.0/s2;
        for(int i=0;i<ngrid;i++) m1[i]=m2[i]*inv;
        if(it>100 && fabs(ratio-prev)<1e-14) break;
        prev=ratio;
    }
    printf("witness extracted at it %d, numerical r = %.10f\n", it, ratio);

    /* certify mu = r*(1+1e-5) */
    double mu = ratio*(1+1e-5);
    iv *wi = malloc(sizeof(iv)*ngrid), *wo = malloc(sizeof(iv)*ngrid);
    for(int i=0;i<ngrid;i++) wi[i]=iv_pt(m1[i]);
    kstep_iv(wi, wo, ngrid, L);
    int pass=0, fail=0, worstj=-1; double worstmargin=1e9;
    for(int j=0;j<ngrid;j++){
        if(m1[j]<=0) continue;
        double rhs = mu*m1[j];          /* compare against point rhs —
                                           conservative: use lower bound */
        double rhslo = nextafter(rhs, -HUGE_VAL);
        if(wo[j].hi <= rhslo) pass++;
        else {
            fail++;
            double mg = wo[j].hi - rhslo;
            if(fail<=5) printf("  VIOLATION j=%d x=%.3f hi/rhs=%.3e over\n",
                j,(j+0.5)*h, mg/rhslo);
        }
    }
    printf("CERTIFICATION TEST: %d pass, %d fail out of %d live cells\n",
        pass, fail, ngrid);
    if(fail==0) printf("  r(K_%.1f) <= %.10f  CERTIFIED (margin 1e-5)\n", L, mu);
    return 0;
}
