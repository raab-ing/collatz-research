// DECISIVE VALIDATION: real lifetime tail vs iid diffusion with absorbing
// boundary at height H_c for H_c in {0, 6, 9, 12, 15}. the capture-zone
// frame predicts real ~ boundary at effective capture height.
#include <stdio.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
double UP=0.584962500721156;
#define NB 5
double BC[NB]={0,6,9,12,15};
int main(){
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    static double sr[500],sm[NB][500];
    long long N=50000000;
    long long base=(1LL<<29);
    #pragma omp parallel for schedule(dynamic,65536)
    for(long long i=0;i<N;i++){
        int tid=omp_get_thread_num();
        unsigned long long x=base+2*((i*2654435761ULL+(unsigned long long)(xr(tid)&0xffff))%(1ULL<<28))+1;
        int t=0;
        unsigned long long v=x;
        while(v!=1 && t<2000){v=(v&1)?(3*v+1)/2:v/2;t++;}
        int tm[NB]={0};
        for(int z=0;z<NB;z++){
            double L=29.5;
            while(L>BC[z] && tm[z]<480){int b=(xr(tid)&1);L+=b?UP:-1.0;tm[z]++;}
        }
        double lr[500]={0};
        double lm[NB][500];
        for(int z=0;z<NB;z++)for(int T=0;T<500;T++)lm[z][T]=0;
        for(int T=100;T<480;T+=40){
            if(t>T)lr[T]=1;
            for(int z=0;z<NB;z++)if(tm[z]>T)lm[z][T]=1;
        }
        #pragma omp critical
        for(int T=100;T<480;T+=40){sr[T]+=lr[T];for(int z=0;z<NB;z++)sm[z][T]+=lm[z][T];}
    }
    printf("survival P(tau>T): real vs boundary models H_c = 0,6,9,12,15\n");
    printf("  T      real      H0        H6        H9        H12       H15\n");
    for(int T=100;T<480;T+=40){
        printf(" %3d   %.2e",T,sr[T]/N);
        for(int z=0;z<NB;z++)printf("   %.2e",sm[z][T]/N);
        printf("\n");
    }
    printf("\nlog2(model/real) ratios:\n");
    printf("  T      H0       H6       H9       H12      H15\n");
    for(int T=100;T<480;T+=40){
        printf(" %3d  ",T);
        for(int z=0;z<NB;z++){
            double pr=sr[T]/N,pm=sm[z][T]/N;
            printf("  %+.2f  ",pr>0&&pm>0?log2(pm/pr):0);
        }
        printf("\n");
    }
    return 0;
}
