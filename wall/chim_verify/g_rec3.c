#include <stdio.h>
#include <stdlib.h>
#include <math.h>
double *g; int s0; double c0;
static inline double hmax(double B){return 1.3*sqrt(B);}
#define TH 1.584962500721156
int main(int argc,char**argv){
    int NMAX=argc>1?atoi(argv[1]):5000000;
    s0=argc>2?atoi(argv[2]):2000;
    c0=argc>3?atof(argv[3]):1.44;
    g=malloc((NMAX+1)*sizeof(double));
    for(int s=0;s<=s0;s++)g[s]=c0*sqrt((double)s);
    for(int N=s0+1;N<=NMAX;N++){
        // max B with g[N-B] > B+TH*hmax(B). B relevant range ~O(sqrt N); cap scan at 4*sqrt(N)*c0+50
        int Bmax=(int)(4*c0*sqrt(N))+60; if(Bmax>N-s0)Bmax=N-s0;
        int best=0;
        for(int B=1;B<=Bmax;B++){
            if(g[N-B] > B + TH*hmax(B)) best=B;
        }
        g[N]=best;
    }
    int marks[]={s0+1,3000,5000,10000,20000,50000,100000,200000,500000,1000000,2000000,5000000};
    for(int i=0;i<12;i++){int N=marks[i];if(N>NMAX)break;
        printf("N=%8d g=%9.1f g/sqrtN=%.4f g/N^.4=%.3f g/log2N=%.1f\n",N,g[N],g[N]/sqrt(N),g[N]/pow(N,0.4),g[N]/log2(N));}
    return 0;
}
