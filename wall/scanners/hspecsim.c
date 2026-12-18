/* hspecsim.c — similarity-invariance test: spectral radius of the ORIGINAL
   centered-walk strip kernel (killed at 0 and above L, no V anywhere) vs
   the h-transformed values 0.9418/0.9838/0.99574 etc. If equal, the
   certification object is the plain kernel — exactly-known entries. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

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
        /* up with prob p, down with 1-p — NO h-transform */
        double xu = x+u;
        if(xu <= L){
            double fi = xu*invh - 0.5;
            int j = (int)fi; double fr = fi-j;
            if(j>=0 && j<ngrid){ out[j]+=m*p*(1-fr); if(j+1<ngrid) out[j+1]+=m*p*fr; }
        }
        double xd = x-d;
        if(xd > 0){                    /* killed at 0 */
            double fi = xd*invh - 0.5;
            int j = (int)fi; double fr = fi-j;
            if(j>=0 && j<ngrid){ out[j]+=m*(1-p)*(1-fr); if(j+1<ngrid) out[j+1]+=m*(1-p)*fr; }
        }
    }
}

int main(void){
    u = 1.0-gam; d = gam; p = gam;
    h = 0.005;
    printf("similarity test: original-kernel spectral radius vs h-transformed:\n");
    printf("  L      r(original)    r(h-transformed)   diff\n");
    double Ls[5]={4.0,6.0,8.0,12.0,16.0};
    double ht[5]={0.94184220,0.97227274,0.98384570,0.99256329,0.99574255};
    for(int li=0;li<5;li++){
        double L=Ls[li];
        int ngrid=(int)(L/h);
        double *m1=malloc(sizeof(double)*ngrid), *m2=malloc(sizeof(double)*ngrid);
        for(int i=0;i<ngrid;i++) m1[i]=1.0/ngrid;
        double ratio=0,prev=0;
        int it;
        for(it=0;it<300000;it++){
            kstep_plain(m1,m2,ngrid,L);
            double s1=0,s2=0;
            for(int i=0;i<ngrid;i++){ s1+=m1[i]; s2+=m2[i]; }
            ratio=s2/s1;
            double inv=1.0/s2;
            for(int i=0;i<ngrid;i++) m1[i]=m2[i]*inv;
            if(it>100 && fabs(ratio-prev)<2e-13) break;
            prev=ratio;
        }
        printf("  %4.1f  %.8f      %.8f        %+.2e   (it %d)\n",
            L, ratio, ht[li], ratio-ht[li], it);
        free(m1); free(m2);
    }
    return 0;
}
