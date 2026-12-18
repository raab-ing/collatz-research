// THE CRACK TEST: words maximizing noise-at-floor — what are their realizers?
// if realizers of noise-extremizers grow fast, small seeds can't be noise escalators
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned long long u64;
static double gam=0.6309297535714574;
static int N;
// track: max noise at any floor event, the word achieving it, and its realizer
static double gmax=0; static u64 gword=0; static int gtime=0;
// distribution: for noise in upper percentile, realizer sizes
static u64 inv3[64];
static int opos[64],wbits[64],nodd;
static u64 realizer(int len){
    u64 mod=(len<63)?(1ULL<<len)-1:~0ULL;
    u64 S=0;
    for(int k=1;k<=nodd;k++){
        u64 term=((u64)1<<opos[k]);
        // multiply by 3^{-k} mod 2^len
        for(int j=0;j<k;j++) term=(u128_t)0,term=term; // placeholder
        S=(S+term)&mod;
    }
    return S;
}
int main(){return 0;}
