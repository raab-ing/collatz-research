#include <stdio.h>
#include <stdlib.h>
#include <math.h>
// Honest recursion: base g[s]=c0*sqrt(s) for s<=s0 (what we'd verify),
// then g[N]=max{B<=N-s0 : g[N-B] > B+theta*hmax(B)}.
// See what growth the induction actually delivers.
double *g; int s0; double c0;
static inline double hmax(double B){return 1.3*sqrt(B);}
#define TH 1.584962500721156
int main(int argc,char**argv){
    int NMAX=argc>1?atoi(argv[1]):3000000;
    s0=argc>2?atoi(argv[2]):700;
    c0=argc>3?atof(argv[3]):1.44;
    g=malloc((NMAX+1)*sizeof(double));
    for(int s=0;s<=s0;s++)g[s]=c0*sqrt((double)s); // base = assumed true rate
    int viol=0;
    for(int N=s0+1;N<=NMAX;N++){
        int lo=1,hi=N-s0,best=0;
        while(lo<=hi){int mid=(lo+hi)/2;
            if(g[N-mid] > mid + TH*hmax(mid)){best=mid;lo=mid+1;}else hi=mid-1;}
        g[N]=best;
        if(g[N]<g[N-1]-1e-9)viol++;
    }
    printf("viol=%d  (base c0=%.2f, s0=%d)\n",viol,c0,s0);
    int marks[]={800,1000,2000,5000,10000,20000,50000,100000,200000,500000,1000000,2000000,3000000};
    for(int i=0;i<13;i++){int N=marks[i];if(N>NMAX)break;
        printf("N=%8d g=%9.1f g/sqrtN=%.4f g/N^.45=%.3f\n",N,g[N],g[N]/sqrt(N),g[N]/pow(N,0.45));}
    return 0;
}
