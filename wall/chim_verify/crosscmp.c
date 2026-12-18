// MATCHED SEMANTICS: death = first crossing below START height, real vs model.
// real: first time x_t < x_0. model: first time L < L0. apples-to-apples.
// if real crosses FASTER than model -> real bits are intrinsically more lethal.
// if slower -> the endogeneity was death-definition artifact.
#include <stdio.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
double UP=0.584962500721156;
int main(){
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    static double rs[500],ms[500];
    long long N=40000000;
    long long base=(1LL<<29);
    #pragma omp parallel for schedule(dynamic,65536)
    for(long long i=0;i<N;i++){
        int tid=omp_get_thread_num();
        unsigned long long x0=base+2*((i*2654435761ULL+(unsigned long long)(xr(tid)&0xffff))%(1ULL<<28))+1;
        unsigned long long v=x0;
        int t=0,crossed=0;
        while(t<490){
            v=(v&1)?(3*v+1)/2:v/2;
            t++;
            if(v<x0){crossed=t;break;}
            if(v==1)break;
        }
        double L0=29.5,L=29.5; int tm=0,crossedm=0;
        while(tm<490){
            int b=(xr(tid)&1); L+=b?UP:-1.0; tm++;
            if(L<L0){crossedm=tm;break;}
        }
        // survival = NOT yet crossed by time T
        double lr[500]={0},lm[500]={0};
        for(int T=50;T<490;T+=25){
            if(crossed==0||crossed>T)lr[T]=1;
            if(crossedm==0||crossedm>T)lm[T]=1;
        }
        #pragma omp critical
        for(int T=50;T<490;T+=25){rs[T]+=lr[T];ms[T]+=lm[T];}
    }
    printf("P(not yet crossed below start) by time T — real vs iid-model\n");
    printf("  T      real      model     log-ratio (bits)\n");
    for(int T=50;T<490;T+=25){
        double pr=rs[T]/N,pm=ms[T]/N;
        printf(" %3d   %.6f   %.6f    %+.3f\n",T,pr,pm,pr>0&&pm>0?log2(pm/pr):0);
    }
    return 0;
}
