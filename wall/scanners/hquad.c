/* hquad.c — verify the quadratic test-function inequality on the true kernel:
   phi(x) = (x+d)(W-x), W = L+u+delta. Check (K phi)(x)/phi(x) <= 1 - sig2/phimax
   pointwise on strip positions, exact kernel no discretization. */
#include <stdio.h>
#include <math.h>

int main(void){
    double gam = 0.6309297535714574;
    double u = 1.0-gam, d = gam, p = gam;
    double sig2 = gam*(1.0-gam);
    printf("sigma^2 = %.6f, 4 sigma^2 = %.6f\n", sig2, 4*sig2);
    for(double L=4.0; L<=32.0; L*=2){
        double delta = 0.001;
        double W = L + u + delta;
        double a = d;
        double phimax = (W+a)*(W+a)/4.0;
        double bound = 1.0 - sig2/phimax;
        /* scan positions on fine grid over (0,L], compute exact ratio */
        double worst = 0.0, worstx=0;
        for(double x=0.001; x<=L; x+=0.0005){
            double phi = (x+a)*(W-x);
            /* exact kernel application: up step to x+u prob p, down x-d prob 1-p,
               killed if leaves (0,L] — surviving contributions only */
            double kphi = 0.0;
            double xu = x+u, xd = x-d;
            if(xu <= L) kphi += p*(xu+a)*(W-xu);
            if(xd > 0)  kphi += (1-p)*(xd+a)*(W-xd);
            double r = kphi/phi;
            if(r > worst){ worst = r; worstx = x; }
        }
        double cL2 = (1.0-worst)*L*L;
        printf("L=%5.1f  worst ratio %.8f at x=%.3f  quadratic bound %.8f  holds:%d  (1-worst)L^2=%.3f\n",
            L, worst, worstx, bound, worst<=bound, cL2);
    }
    return 0;
}
