#include <stdio.h>
#include <stdlib.h>
#include <math.h>
// min_r(m): min odd x whose parity word keeps E_t = o_t - floor(gamma t) >= 1 for t=1..m
// Scan all odd x < 2^B, track survival time tau(x); report new champions.
// E-chain: at step i (0-based) see bit w_i = v&1 (v=T^i(x)); o_{i+1}=o+w_i; need o_{i+1} >= floor(gamma*(i+1))+1.
static int fl[70000];
int main(int argc,char**argv){
    int B = argc>1?atoi(argv[1]):24;
    int mmax = argc>2?atoi(argv[2]):600;
    double gamma = log(2.0)/log(3.0);
    for(int t=0;t<70000;t++) fl[t]=(int)floor(gamma*t+1e-9);
    unsigned long long lim = 1ULL<<B;
    // champion[x-track]: minx[m] = smallest x surviving >=m; init INF
    static unsigned long long minx[7000];
    for(int m=0;m<7000;m++) minx[m]=~0ULL;
    unsigned long long tested=0, survtot=0;
    for(unsigned long long x=1;x<lim;x+=2){
        unsigned long long v=x; int o=0; int tau=0;
        int mlim = mmax<69000?mmax:69000;
        for(int i=0;i<mlim;i++){
            int bit = v&1; o+=bit;
            if(o < fl[i+1]+1){ break; } // E_{i+1}<1 dead; survived i+1 bits => tau=i+1? 
            tau = i+1;
            v = bit ? (3*v+1)/2 : v/2;
        }
        // tau = number of consecutive prefix bits satisfying E>=1 (survival length)
        if(tau>0){ survtot++; }
        for(int m=tau;m<7000 && m<=tau+0;m++){} // noop
        // update champions: x survives tau steps => candidate for all m<=tau
        // but min over x: only need record when x < current minx[m]
        // do it efficiently: for m from 1..tau, if x<minx[m] set -- O(tau) per x too slow?
        // Instead: since we scan x increasing, FIRST x achieving each tau-record matters.
        // Track: for each m, minx[m] = first x (smallest) with tau>=m. Since x increases,
        // once minx[m] set it never improves. So just: if tau>=1, for m=1..min(tau,mmax): if minx[m]==INF set=x -- still O(tau).
        // Faster: record events only when tau hits new max? No -- need per-m first occurrence.
        // Compromise: tau distribution concentrated; do the O(min(tau,mmax)) update but break early.
        int up = tau<mmax?tau:mmax;
        for(int m=1;m<=up;m++) if(minx[m]==~0ULL) minx[m]=x;
        tested++;
        if((tested & 0x3FFFFFF)==0){ fprintf(stderr,"x=%llu tau_max_seen, surv=%llu\n",x,survtot); }
    }
    printf("B=%d tested=%llu survivors=%llu\n",B,tested,survtot);
    // print champion transitions
    unsigned long long prev=0;
    for(int m=1;m<=mmax;m++){
        if(minx[m]!=~0ULL && minx[m]!=prev){
            printf("m=%d min_r=%llu log2=%.4f rate=%.5f\n",m,minx[m],log2((double)minx[m]),log2((double)minx[m])/m);
            prev=minx[m];
        }
    }
    // also print min_r at regular m
    printf("--- regular ---\n");
    for(int m=50;m<=mmax;m+=25){ if(minx[m]!=~0ULL) printf("m=%d min=%llu log2/m=%.5f\n",m,minx[m],log2((double)minx[m])/m); }
    return 0;
}
