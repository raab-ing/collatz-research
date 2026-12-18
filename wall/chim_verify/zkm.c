// THE ZONE-KILLING INSTRUMENT: iid walk, per-step capture hazard = kappa*K(bin)
// where K(b) = measured committed-capture density per height bin.
// scan kappa, fit bulk survival to real; then compare full curve shape.
#include <stdio.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
double UP=0.584962500721156;
// measured die<=30 density per bin (capkern), index 0..23
double K[24]={1,1,1.0,1.0,0.75,0.75,0.5625,0.46875,0.398438,0.351562,0.253906,0.160156,
0.114746,0.064209,0.041382,0.024353,0.010406,0.006760,0.002701,0.000851,0.000515,0.000139,0.000057,0.000017};
static inline double hazard(double L,double kap){
    int b=(int)floor(L);
    if(b<2)return 1.0;
    if(b>23)return 0.0;
    return kap*K[b];
}
#define NK 5
double KAP[NK]={0.005,0.01,0.02,0.04,0.08};
int main(){
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    static double sr[500],sm[NK][500];
    long long N=40000000;
    long long base=(1LL<<29);
    #pragma omp parallel for schedule(dynamic,65536)
    for(long long i=0;i<N;i++){
        int tid=omp_get_thread_num();
        unsigned long long x=base+2*((i*2654435761ULL+(unsigned long long)(xr(tid)&0xffff))%(1ULL<<28))+1;
        int t=0;
        unsigned long long v=x;
        while(v!=1 && t<2000){v=(v&1)?(3*v+1)/2:v/2;t++;}
        int tm[NK]={0};
        for(int z=0;z<NK;z++){
            double L=29.5;
            while(tm[z]<490){
                int b=(xr(tid)&1);
                L+=b?UP:-1.0;
                tm[z]++;
                double h=hazard(L,KAP[z]);
                if(((xr(tid))*(1.0/18446744073709551616.0))<h)break;
            }
        }
        double lr[500]={0},lm[NK][500];
        for(int z=0;z<NK;z++)for(int T=0;T<500;T++)lm[z][T]=0;
        for(int T=60;T<490;T+=40){
            if(t>T)lr[T]=1;
            for(int z=0;z<NK;z++)if(tm[z]>T)lm[z][T]=1;
        }
        #pragma omp critical
        for(int T=60;T<490;T+=40){sr[T]+=lr[T];for(int z=0;z<NK;z++)sm[z][T]+=lm[z][T];}
    }
    printf("survival P(tau>T): real vs zone-killing kappa scan\n");
    printf("  T      real      k=.005    k=.01     k=.02     k=.04     k=.08\n");
    for(int T=60;T<490;T+=40){
        printf(" %3d   %.3e",T,sr[T]/N);
        for(int z=0;z<NK;z++)printf("   %.3e",sm[z][T]/N);
        printf("\n");
    }
    return 0;
}
