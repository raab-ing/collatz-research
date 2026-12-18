/* hdbg.c — compare interval kernel output vs plain kernel on the witness */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include "ivlib.h"
static double gam = 0.6309297535714574;
static double u, d, p, h;
static void kstep_plain(double*,double*,int,double);
static void spread(iv*,int,double,double,iv);
static void kstep_iv(iv*,iv*,int,double);
#include "hcertcore.inc"
int main(void){
    u = 1.0-gam; d = gam; p = gam; h = 0.005;
    double L = 8.0;
    int ngrid=(int)(L/h);
    double *m1=malloc(sizeof(double)*ngrid), *m2=malloc(sizeof(double)*ngrid);
    for(int i=0;i<ngrid;i++) m1[i]=1.0/ngrid;
    double ratio=0,prev=0; int it;
    for(it=0;it<400000;it++){
        kstep_plain(m1,m2,ngrid,L);
        double s2=0; for(int i=0;i<ngrid;i++) s2+=m2[i];
        ratio=s2; double inv=1.0/s2;
        for(int i=0;i<ngrid;i++) m1[i]=m2[i]*inv;
        if(it>100 && fabs(ratio-prev)<1e-14) break;
        prev=ratio;
    }
    /* plain output */
    kstep_plain(m1,m2,ngrid,L);
    /* interval output */
    iv *wi=malloc(sizeof(iv)*ngrid), *wo=malloc(sizeof(iv)*ngrid);
    for(int i=0;i<ngrid;i++) wi[i]=iv_pt(m1[i]);
    kstep_iv(wi,wo,ngrid,L);
    printf("   j     x      plain Mw      iv hi        ratio hi/plain   mass w\n");
    for(int j=0;j<120;j++){
        if(m2[j]<=0 && wo[j].hi<=0) continue;
        printf("%5d  %6.3f  %.6e  %.6e   %.6f    %.3e\n",
            j,(j+0.5)*h, m2[j], wo[j].hi, wo[j].hi/(m2[j]+1e-300), m1[j]);
    }
    return 0;
}
