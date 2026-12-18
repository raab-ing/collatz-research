#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef unsigned long long u64;
// Verify: w in {0,1}^m is PSC iff for all t<=m: ones(w[0..t)) >= floor(gamma*t)+1
// i.e. prefix-ones minus floor(gamma*t) >= 1  (E_t >= 1)
// AND count N(m) via this direct definition vs ekill DP.
static double gamma; static int fl[8192];
int main(){
    gamma=log(2.0)/log(3.0);
    for(int t=0;t<8192;t++) fl[t]=(int)floor(gamma*t+1e-9);
    // brute force m<=22: count PSC words by direct prefix condition
    for(int m=10;m<=22;m++){
        long long cnt=0;
        u64 tot=1ULL<<m;
        for(u64 w=0;w<tot;w++){
            int o=0,ok=1;
            for(int t=1;t<=m;t++){o+=(w>>(t-1))&1; if(o<fl[t]+1){ok=0;break;}}
            if(ok)cnt++;
        }
        printf("m=%d N=%lld log2=%.4f beta_eff=%.5f\n",m,cnt,log2((double)cnt),log2((double)cnt)/m);
    }
    return 0;
}
