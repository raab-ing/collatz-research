// ZONE MODEL V2: correct direct kernel, odd/even decomposed, memoryless.
// validation: does it reproduce the real survival curve across all T?
#include <stdio.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
double UP=0.584962500721156;
// direct kernel (bin: odd-hazard, even-hazard), bins 3-15, else 0/1
double HO[26]={0,0,0,1.0,0.911982,0.719329,0.020006,0.022413,0.014424,0.007189,0.007700,0.000993,0.000039,0,0,0,0,0,0,0,0,0,0,0,0,0};
double HE[26]={0,0,0,1.0,1.0,0.929522,0.631791,0.078683,0.079526,0.037697,0.035930,0.007087,0.002472,0.001455,0.000220,0.000217,0,0,0,0,0,0,0,0,0,0};
static inline double hazard(double L,int bit){
    int b=(int)floor(L);
    if(b<3)return 1.0;
    if(b>25)return 0.0;
    return bit?HO[b]:HE[b];
}
int main(){
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    static double sr[500],sm[500];
    long long N=40000000;
    long long base=(1LL<<29);
    #pragma omp parallel for schedule(dynamic,65536)
    for(long long i=0;i<N;i++){
        int tid=omp_get_thread_num();
        unsigned long long x=base+2*((i*2654435761ULL+(unsigned long long)(xr(tid)&0xffff))%(1ULL<<28))+1;
        int t=0;
        unsigned long long v=x;
        while(v!=1 && t<2000){v=(v&1)?(3*v+1)/2:v/2;t++;}
        double L=29.5; int tm=0;
        while(tm<490){
            int b=(xr(tid)&1);
            double h=hazard(L,b);
            L+=b?UP:-1.0;
            tm++;
            if(((xr(tid))*(1.0/18446744073709551616.0))<h)break;
        }
        double lr[500]={0},lm[500]={0};
        for(int T=60;T<490;T+=40){
            if(t>T)lr[T]=1;
            if(tm>T)lm[T]=1;
        }
        #pragma omp critical
        for(int T=60;T<490;T+=40){sr[T]+=lr[T];sm[T]+=lm[T];}
    }
    printf("  T      real      zone-v2    ratio M/R\n");
    for(int T=60;T<490;T+=40){
        double pr=sr[T]/N,pm=sm[T]/N;
        printf(" %3d   %.3e   %.3e    %.3f\n",T,pr,pm,pr>0?pm/pr:0);
    }
    return 0;
}
