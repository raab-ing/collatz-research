// THE CAPTURE-FREE DECISIVE TEST: first-passage time from shell h down to
// the capture-zone boundary (value < 2^19), exact enumeration vs iid model.
// Pure diffusion phase — zero capture physics, zero death-mechanics mismatch.
// If real extreme-passage tail matches iid: arithmetic nothing — frame closed.
// If real tail steeper: arithmetic constraint in the bulk bit structure itself.
#include <stdio.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
double UP=0.584962500721156;
#define TG 32  // T grid: 25,50,...,800
int main(){
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    printf("h  T    real-fp-surv   iid-fp-surv    ratio    real-slope  iid-slope\n");
    for(int h=20;h<=28;h++){
        long long N=1LL<<(h-1);
        static double rc[40],mc[40];
        for(int g=0;g<40;g++){rc[g]=0;mc[g]=0;}
        long long base=1LL<<h;
        unsigned long long ZB=1LL<<19;
        #pragma omp parallel for schedule(dynamic,2048)
        for(long long i=0;i<N;i++){
            int tid=omp_get_thread_num();
            // real: first entry of value below 2^19
            unsigned long long x=base+2*i+1;
            int t=0;
            while(x>=ZB && t<900){
                x=(x&1)?(3*x+1)/2:x/2; t++;
            }
            // hmm — x can exceed 64 bits? for h<=28 peaks stay < 2^48ish — fine
            // iid walker: first passage below bin 19 in log-height, start h+0.5
            double L=h+0.5; int td=0;
            while(L>=19.0 && td<900){
                int b=(xr(tid)&1);
                L+=b?UP:-1.0; td++;
            }
            double la[40]={0},lb[40]={0};
            for(int g=0;g<TG;g++){int T=(g+1)*25; if(t>T)la[g]=1; if(td>T)lb[g]=1;}
            #pragma omp critical
            for(int g=0;g<TG;g++){rc[g]+=la[g];mc[g]+=lb[g];}
        }
        for(int g=0;g<TG;g++){
            int T=(g+1)*25;
            double sr=rc[g]/N, sm=mc[g]/N;
            if(sr<2e-9||sm<2e-9)break;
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
