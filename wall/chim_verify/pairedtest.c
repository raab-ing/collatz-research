// DECISIVE: paired censoring-free comparison. for each seed in shell [2^19,2^20):
// real accelerated lifetime vs iid-model lifetime from height log2(seed).
// compare full survival distributions quantile-by-quantile — no censoring anywhere.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
static int cmpd(const void*a,const void*b){return (*(double*)a>*(double*)b)?1:-1;}
int main(){
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    double UP=log2(1.5);
    long long lo=(1LL<<19)+1, hi=1LL<<20;
    long long N=(hi-lo)/2;
    double* rl=malloc(N*sizeof(double));
    double* ml=malloc(N*sizeof(double));
    #pragma omp parallel for schedule(dynamic,4096)
    for(long long i=0;i<N;i++){
        int tid=omp_get_thread_num();
        unsigned long long x=lo+2*i;
        double h=log2((double)x);
        long long t=0;
        while(x!=1 && t<20000){ x=(x&1)?(3*x+1)/2:x/2; t++; }
        rl[i]=t;
        // paired iid model walk from same height — quenched fixed sequence
        double L=h;
        long long tm=0;
        while(L>0 && tm<20000){
            L += (xr(tid)&1)?UP:-1.0;
            tm++;
        }
        ml[i]=tm;
    }
    qsort(rl,N,sizeof(double),cmpd);
    qsort(ml,N,sizeof(double),cmpd);
    printf("paired comparison, shell [2^19,2^20), %lld seeds each fully resolved\n",N);
    printf("quantile   real-life   model-life   ratio\n");
    double qs[]={0.5,0.9,0.99,0.999,0.9999,1.0};
    for(int j=0;j<6;j++){
        long long idx=(long long)(qs[j]*(N-1));
        printf(" %.4f    %8.0f   %9.0f    %.3f\n",qs[j],rl[idx],ml[idx],ml[idx]/rl[idx]);
    }
    // survival comparison at fixed T levels: fraction alive
    printf("\n T     P_real(τ>T)   P_model(τ>T)   log2-ratio (endogeneity profile)\n");
    for(int T=100;T<=350;T+=25){
        long long cr=0,cm=0;
        for(long long i=0;i<N;i++){if(rl[i]>T)cr++;if(ml[i]>T)cm++;}
        double pr=(double)cr/N, pm=(double)cm/N;
        printf(" %3d   %.2e      %.2e      %+.3f\n",T,pr,pm,pr>0&&pm>0?log2(pm/pr):0.0);
    }
    free(rl);free(ml);
    return 0;
}
