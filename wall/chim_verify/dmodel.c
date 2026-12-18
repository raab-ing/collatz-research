// DECISIVE: direction-conditioned Markov model (state = bin x arrival-dir).
// uses measured P(odd|bin,dir) as transition probs. does it die correctly?
// does it reproduce the real survival tail (endogeneity)?
#include <stdio.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
double UP=0.584962500721156;
// measured tables, bins 2-19 (approx from output), >=20 -> 0.5
// index: bin; PA=from-above, PB=from-below
double PA[20]={.5,.5,.5,.380,.452,.460,.553,.511,.661,.625,.378,.416,.493,.500,.498,.498,.500,.503,.498,.500};
double PB[20]={.5,.5,.5,.170,.400,.658,.377,.568,.636,.317,.690,.601,.421,.516,.500,.491,.493,.489,.505,.495};
static inline double podd(int bin,int dir){
    if(bin<2||bin>19)return 0.5;
    return dir==1?PA[bin]:PB[bin];
}
#define TMAX 400
int main(){
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    static double sa[TMAX],sd[TMAX];
    long long N=3000000;
    long long lo=(1LL<<29)+1;
    #pragma omp parallel for schedule(dynamic,8192)
    for(long long i=0;i<N;i++){
        int tid=omp_get_thread_num();
        unsigned long long x=lo+2*i*107+(long long)(i/1000)*2;
        int t=0; while(x!=1 && t<10000){x=(x&1)?(3*x+1)/2:x/2;t++;}
        // direction-conditioned model
        double L=29.5; int td=0, dir=1;
        while(L>0 && td<TMAX+1){
            int bin=(int)floor(L); if(bin<0)bin=0;
            double p=podd(bin,dir);
            int b=((xr(tid))*(1.0/18446744073709551616.0))<p;
            L+=b?UP:-1.0; dir=b?2:1; td++;
        }
        double la[TMAX]={0},ld[TMAX]={0};
        for(int T=100;T<TMAX;T+=25){if(t>T)la[T]=1;if(td>T)ld[T]=1;}
        #pragma omp critical
        for(int T=100;T<TMAX;T+=25){sa[T]+=la[T];sd[T]+=ld[T];}
    }
    printf("  T      real     dir-model\n");
    for(int T=100;T<TMAX;T+=25)
        printf(" %3d   %.6f   %.6f\n",T,sa[T]/(double)N,sd[T]/(double)N);
    return 0;
}
