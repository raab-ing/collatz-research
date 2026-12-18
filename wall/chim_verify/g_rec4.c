#include <stdio.h>
#include <stdlib.h>
#include <math.h>
double *g; int s0; double c0;
static inline double hmax(double B){return 1.3*sqrt(B);}
#define TH 1.584962500721156
int main(int argc,char**argv){
    int NMAX=argc>1?atoi(argv[1]):2000000;
    s0=argc>2?atoi(argv[2]):5000;
    c0=argc>3?atof(argv[3]):1.44;
    g=malloc((NMAX+1)*sizeof(double));
    for(int s=0;s<=s0;s++)g[s]=c0*sqrt((double)s);
    // find first collapse
    int firstzero=-1;
    for(int N=s0+1;N<=NMAX;N++){
        int Bmax=(int)(4*c0*sqrt(N))+80; if(Bmax>N-s0)Bmax=N-s0;
        int best=0;
        for(int B=1;B<=Bmax;B++)
            if(g[N-B] > B + TH*hmax(B)) best=B;
        g[N]=best;
        if(best==0 && firstzero<0){firstzero=N; printf("first zero at N=%d\n",N); break;}
    }
    if(firstzero<0){
        printf("no collapse to %d\n",NMAX);
        int marks[]={s0+1,10000,20000,50000,100000,200000,500000,1000000,2000000};
        for(int i=0;i<9;i++){int N=marks[i];if(N>NMAX)break;
            printf("N=%8d g=%9.1f g/sqrtN=%.4f\n",N,g[N],g[N]/sqrt(N));}
    }
    return 0;
}
