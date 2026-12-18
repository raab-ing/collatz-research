// Measure Hamming distance from champion parity words to the mechanical (Sturmian)
// word of slope gamma=log_3 2, and to its shifts (proxy for "Sturmian language").
// Mechanical word: e_t = floor(gamma*(t+1)) - floor(gamma*t)  (boundary increments)
// Survivor parity word: parity sequence of the seed's orbit (odd steps = 1).
// We compute orbit parity via the meander definition: word bits b_t with
// o_t = #ones >= floor(gamma t)+1  -- but actual parity word of seed n:
// simulate accelerated Collatz: x odd -> record parity 1? Convention:
// parity bit p_t = parity of n_t where n_{t+1}=T(n_t), T(n)=n/2 even,(3n+1)/2 odd.
// p_t=1 iff n_t odd.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;

int main(int argc,char**argv){
    // champion seeds from min_r scans (largest known survivors)
    u64 seeds[]={12235060455ULL, 217740015ULL, 0};
    double gamma=log(2.0)/log(3.0);
    int N=500;
    // mechanical word bits
    char *mech=malloc(N);
    for(int t=0;t<N;t++) mech[t]=(int)floor(gamma*(t+1))-(int)floor(gamma*t);
    for(int si=0;seeds[si];si++){
        u64 n=seeds[si];
        // simulate orbit up to N steps recording parity; n may grow -- use u128
        u128 x=n;
        char *w=malloc(N);
        int survived=1;
        for(int t=0;t<N;t++){
            int p=(int)(x&1);
            w[t]=p;
            if(p) x=(3*x+1)/2; else x=x/2;
            if(x==0){survived=0;break;}
        }
        // Hamming distance to mech and to mech shifted by s positions (cyclic-ish)
        int best=1<<30,bestsh=0;
        for(int sh=-50;sh<=50;sh++){
            int d=0,cnt=0;
            for(int t=0;t<N;t++){
                int mt=t+sh; if(mt<0||mt>=N)continue;
                cnt++; if(w[t]!=mech[mt])d++;
            }
            if(cnt>0 && d*1.0/cnt<best*1.0/N){best=d;bestsh=sh;}
        }
        // also density check
        int ones=0;for(int t=0;t<N;t++)ones+=w[t];
        printf("seed=%llu survived=%d ones=%d (gamma*N=%.1f) minHamming~%d shift=%d (D/N=%.3f)\n",
               (unsigned long long)n,survived,ones,gamma*N,best,bestsh,best*1.0/N);
        free(w);
    }
    return 0;
}
