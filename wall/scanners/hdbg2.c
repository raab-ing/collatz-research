/* hdbg2.c — trace all contributions into cell j=1, plain vs interval */
#include <stdio.h>
#include <math.h>
static double gam = 0.6309297535714574;
int main(void){
    double u = 1.0-gam, d = gam, p = gam, h = 0.005;
    double invh = 1.0/h;
    /* j=1 receives down-landings: xd positions mapping to fi in [0,2) */
    printf("down-step sources for cell j=1 (fi in [0,2) means xd in [0.0025,0.0125)):\n");
    for(double fi=0.0; fi<2.0; fi+=0.25){
        double xd = (fi+0.5)*h;
        double x = xd + d;
        int i = (int)(x*invh - 0.5);
        printf("  fi=%.2f xd=%.5f source x~%.5f cell i=%d — fr weighting: ", fi, xd, x, i);
        int j0=(int)floor(fi); double fr=fi-j0;
        printf("primary j%d gets %.3f, j%d gets %.3f\n", j0, 1-fr, j0+1, fr);
    }
    /* check: what cell do the SOURCE positions fall in — and does the
       plain kernel source-cell lattice actually hit these? The source
       cells are at x = (i+0.5)h — discrete — their xd landings: */
    printf("\nactual source cells near x=0.63-0.65 and their exact landings:\n");
    for(int i=120;i<=135;i++){
        double x=(i+0.5)*h;
        double xd=x-d;
        double fi=xd*invh-0.5;
        int j0=(int)floor(fi); double fr=fi-j0;
        printf("  i=%d x=%.4f xd=%.5f fi=%.4f -> j%d (1-fr)=%.4f j%d fr=%.4f  prob %.4f\n",
            i,x,xd,fi,j0,1-fr,j0+1,fr,1-p);
    }
    return 0;
}
