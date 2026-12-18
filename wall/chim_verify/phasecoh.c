// LAST CRACK, sharp observable: noise escalation requires odd positions to
// track the critical lattice (positions ~1.585j apart in the deviation lattice).
// self-consistency hypothesis: the noise generated feeds back into the orbit
// and disrupts lattice tracking. test: after floor events with HIGH noise,
// is the continuation's lattice-tracking WORSE than after low-noise events?
// lattice coherence measure: variance of (position-differences) vs 1/gamma spacing
// over the continuation window [t0+1, t0+14] — count of "tracking pairs":
// pairs of odd positions at distance ~1.585k for small k.
// simpler robust measure: the deviation sequence delta_j = d_j - alpha*j in window;
// low variance of delta increments = tight lattice tracking.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double gam=0.6309297535714574;
static double alpha=1.584962500721156;
static int N;
// for floor events at t in [12,16]: split by noise band; measure coherence of continuation:
// positions of odd bits in window, compute mean |deviation increment| per step
static double sum_coh[4]={0},sum_rawdev[4]={0}; static long long cnthz[4]={0};
static void measure(int t0,int W0,double n,int band,int depth,int W,int lastodd,double devsum,int nodds){
    // walk continuations to depth 14, accumulate lattice deviation stats
    if(depth==14||t0+depth>=N){
        if(nodds>=4){
            // mean absolute deviation increment per odd step — small = tight lattice
            double coh=devsum/nodds;
            sum_coh[band]+=coh; cnthz[band]++;
        }
        return;
    }
    int t=t0+depth+1;
    for(int b=0;b<=1;b++){
        int W2=W+b,fl=(int)(gam*t+1e-9);
        if(W2-fl<1)continue;
        if(b){
            // position of this odd within continuation: index nodds+1, at depth depth+1
            // lattice deviation: expected spacing alpha per odd — deviation of actual gap
            double inc=0;
            if(lastodd>0){
                double gap=(depth+1)-lastodd;
                inc=fabs(gap-alpha); // deviation of inter-odd gap from lattice spacing
            }
            measure(t0,W0,n,band,depth+1,W2,depth+1,devsum+inc,nodds+1);
        } else {
            measure(t0,W0,n,band,depth+1,W2,lastodd,devsum,nodds);
        }
    }
}
static void dfs(int t,int W,double n){
    if(t==N)return;
    int fl=(int)(gam*t+1e-9);
    int X=W-fl;
    if(X==1&&t>=12&&t<=16){
        double lg=n>0?log2(n):0;
        int band = lg<1.0?0: lg<1.7?1: lg<2.3?2:3;
        measure(t,W,n,band,0,W,0,0.0,0);
    }
    for(int b=0;b<=1;b++){
        int W2=W+b,fl2=(int)(gam*(t+1)+1e-9);
        if(W2-fl2<1)continue;
        dfs(t+1,W2, b?(3*n+1)/2:n/2);
    }
}
int main(int argc,char**argv){
    N=atoi(argv[1]);
    dfs(0,0,0.0);
    printf("N=%d — lattice-tracking quality of 14-step continuation after floor events\n",N);
    printf("(mean |inter-odd gap - 1.585|; SMALLER = tighter lattice tracking)\n");
    const char* nm[4]={"noise<1","1-1.7","1.7-2.3",">2.3"};
    for(int b=0;b<4;b++) if(cnthz[b])
        printf("  %-8s n=%9lld mean lattice deviation=%.4f\n",nm[b],cnthz[b],sum_coh[b]/cnthz[b]);
    printf("\nif escalation self-limits: high-noise bands should show WORSE (larger) deviation\n");
    return 0;
}
