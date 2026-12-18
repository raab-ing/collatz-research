// THE CURVATURE TEST — decisive for the last live wire.
// Exact enumeration of real total-stopping-time survival per shell,
// paired with dir-conditioned Markov model at IDENTICAL trial counts.
// Any fixed death mechanics => log-survival asymptotically LINEAR in T.
// Downward curvature in real beyond the model = arithmetic residue.
#include <stdio.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
double UP=0.584962500721156;
double PA[20]={.5,.5,.5,.380,.452,.460,.553,.511,.661,.625,.378,.416,.493,.500,.498,.498,.500,.503,.498,.500};
double PB[20]={.5,.5,.5,.170,.400,.658,.377,.568,.636,.317,.690,.601,.421,.516,.500,.491,.493,.489,.505,.495};
static inline double podd(int bin,int dir){
    if(bin<2||bin>19)return 0.5;
    return dir==1?PA[bin]:PB[bin];
}
#define TG 48  // T grid: 25,50,...,1200
int main(){
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    printf("h  T    real-surv      model-surv     ratio    real-slope  model-slope\n");
    for(int h=20;h<=28;h++){
        long long N=1LL<<(h-1); // odd seeds in shell
        static double rc[64],mc[64];
        for(int g=0;g<64;g++){rc[g]=0;mc[g]=0;}
        long long base=1LL<<h;
        #pragma omp parallel for schedule(dynamic,2048)
        for(long long i=0;i<N;i++){
            int tid=omp_get_thread_num();
            // real orbit: total stopping time
            unsigned long long x=base+2*i+1;
            int t=0;
            while(x!=1 && t<1300){
                x=(x&1)?(3*x+1)/2:x/2; t++;
                if(x>=(1ULL<<62))break; // safety, shouldn't happen for these h
            }
            // model walker: same starting height, dir-conditioned
            double L=h+0.5; int td=0,dir=1;
            while(L>0 && td<1300){
                int bin=(int)floor(L); if(bin<0)bin=0;
                double p=podd(bin,dir);
                int b=(xr(tid)*(1.0/18446744073709551616.0))<p;
                L+=b?UP:-1.0; dir=b?2:1; td++;
            }
            double la[64]={0},lb[64]={0};
            for(int g=0;g<TG;g++){int T=(g+1)*25; if(t>T)la[g]=1; if(td>T)lb[g]=1;}
            #pragma omp critical
            for(int g=0;g<TG;g++){rc[g]+=la[g];mc[g]+=lb[g];}
        }
        // output: survival fractions and local log-slopes
        double pr=0,pm=0;
        for(int g=0;g<TG;g++){
            int T=(g+1)*25;
            double sr=rc[g]/N, sm=mc[g]/N;
            if(sr<1e-11||sm<1e-11)break;
            double slr=0,slm=0;
            if(g>0&&rc[g-1]>0&&mc[g-1]>0){
                slr=(log(rc[g]/N)-log(rc[g-1]/N))/25.0;
                slm=(log(mc[g]/N)-log(mc[g-1]/N))/25.0;
            }
            printf("%2d %4d  %.6e  %.6e  %.3f   %.5f    %.5f\n",
                   h,T,sr,sm,sr/sm,slr,slm);
        }
        printf("\n"); fflush(stdout);
    }
    return 0;
}
