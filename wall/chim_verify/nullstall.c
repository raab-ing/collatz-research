// THE DECISIVE STALL TEST: max first-passage lifetime over 2^(h-1) iid walks
// starting at height h (zero-crossing null — most survival-friendly model),
// vs real exhaustive records. if real << null and gap grows: real constraint.
#include <stdio.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
double UP=0.584962500721156;
int main(){
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    printf("shell   null-max   real-record   ratio\n");
    double realrec[30]={0};
    realrec[24]=441;realrec[25]=442;realrec[26]=592;realrec[27]=593;realrec[28]=597;realrec[29]=602;
    for(int h=24;h<=29;h++){
        long long N=1LL<<(h-1);
        int maxt=0;
        #pragma omp parallel for schedule(dynamic,8192) reduction(max:maxt)
        for(long long i=0;i<N;i++){
            int tid=omp_get_thread_num();
            double L=h+0.5; int t=0;
            while(L>0 && t<3000){int b=(xr(tid)&1);L+=b?UP:-1.0;t++;}
            if(t>maxt)maxt=t;
        }
        printf(" h=%d     %4d         %.0f         %.3f\n",h,maxt,realrec[h],realrec[h]/maxt);
        fflush(stdout);
    }
    return 0;
}
