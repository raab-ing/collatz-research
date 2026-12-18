// CERTIFY (12.3): ratio P(E_{0+})/P(E_1) bounded in N — the linchpin of
// the measure comparison. simulate Bernoulli(gamma) walks, count survival
// in the three cones E1 subset ConeX subset E0+ at several N.
// also directly measure P(E0+)/P(ConeX) — the density bound constant.
#include <stdio.h>
#include <math.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
#include <omp.h>
int main(){
    double gamma=0.6309297535714574;
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    printf("  N      P(E1)      P(ConeX)    P(E0+)     ratio E0+/ConeX   ratio E0+/E1\n");
    for(int N=50;N<=1600;N*=2){
        double c1=0,cx=0,c0=0; long long M=20000000;
        #pragma omp parallel for schedule(dynamic,8192) reduction(+:c1,cx,c0)
        for(long long i=0;i<M;i++){
            int tid=omp_get_thread_num();
            int W=0; int ok1=1,okx=1,ok0=1;
            for(int t=1;t<=N;t++){
                int b=(xr(tid)*(1.0/18446744073709551616.0))<gamma;
                W+=b;
                double Yt=W-gamma*t;
                int Xt=W-(int)floor(gamma*t);
                if(Yt<1)ok1=0;
                if(Xt<1)okx=0;
                if(Yt<=0)ok0=0;
                if(!ok1&&!okx&&!ok0)break;
            }
            c1+=ok1;cx+=okx;c0+=ok0;
        }
        double p1=c1/M,px=cx/M,p0=c0/M;
        printf(" %4d  %.5e  %.5e  %.5e    %.4f          %.4f\n",
               N,p1,px,p0,p0/px,p0/p1);
    }
    return 0;
}
