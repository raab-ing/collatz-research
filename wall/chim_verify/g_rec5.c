#include <stdio.h>
#include <stdlib.h>
#include <math.h>
// Test: does recursion sustain gamma*sqrt(N) - O(N^{1/4}) given strong base?
// g(N)=max{B : g(N-B) > B + TH*hmax(B)}, base g[s]=c0*sqrt(s)-K*s^{1/4} for s<=s0
double *g; int s0; double c0,K;
static inline double hmax(double B){return 1.3*sqrt(B);}
#define TH 1.584962500721156
int main(int argc,char**argv){
    int NMAX=argc>1?atoi(argv[1]):2000000;
    s0=argc>2?atoi(argv[2]):100000;
    c0=argc>3?atof(argv[3]):1.44;
    K=argc>4?atof(argv[4]):5.0;
    g=malloc((NMAX+1)*sizeof(double));
    for(int s=0;s<=s0;s++){double v=c0*sqrt((double)s)-K*pow((double)s,0.25);g[s]=v>0?v:0;}
    int firstzero=-1;
    for(int N=s0+1;N<=NMAX;N++){
        int Bmax=(int)(4*c0*sqrt(N))+200; if(Bmax>N-s0)Bmax=N-s0;
        int best=0;
        for(int B=1;B<=Bmax;B++)
            if(g[N-B] > B + TH*hmax(B)) best=B;
        g[N]=best;
        if(best==0){firstzero=N;break;}
    }
    if(firstzero>0)printf("COLLAPSE at N=%d (s0=%d)\n",firstzero,s0);
    else{
        printf("sustained to %d\n",NMAX);
        int marks[]={s0+1,200000,400000,700000,1000000,1500000,2000000};
        for(int i=0;i<7;i++){int N=marks[i];if(N>NMAX)break;
            printf("N=%8d g=%9.1f g/sqrtN=%.4f g/N^.45=%.3f\n",N,g[N],g[N]/sqrt(N),g[N]/pow(N,0.45));}
    }
    return 0;
}
