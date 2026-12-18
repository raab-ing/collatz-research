#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned long long u64;
static u64 T(u64 v){return (v&1)?(3*v+1)/2:v/2;}
static double gam=0.6309297535714574;
// for seed m: simulate, track W_t, E_t=W_t-floor(t*gam), report tau and maxE
int main(int argc,char**argv){
    u64 m=strtoull(argv[1],0,10); int NMAX=argc>2?atoi(argv[2]):200;
    int W=0,maxE=0,tau=-1; u64 v=m; long double maxratio=0;
    for(int t=1;t<=NMAX;t++){
        int p=v&1; W+=p; v=T(v);
        int fl=(int)(gam*t+1e-9);
        int E=W-fl; if(E>maxE)maxE=E;
        // survival needs W>=fl+1 i.e. E>=1
        if(E<1){tau=t-1;break;}
    }
    printf("m=%llu tau=%d maxE=%d (sqrt_tau=%.1f)\n",(unsigned long long)m,tau,maxE,tau>0?sqrt((double)tau):0);
    return 0;
}
