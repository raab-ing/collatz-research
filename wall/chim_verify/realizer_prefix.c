// Verify: r_w mod 2^j depends only on odd positions o_k < j.
// r_w = -sum_k 2^{o_k} 3^{-k} mod 2^N. Term k has v2 = o_k.
// mod 2^j: terms with o_k >= j vanish -> only k with o_k < j contribute.
// # such k = #{ones in first j positions} ~ 0.63j.
// So r_w mod 2^j determined by prefix of length j. CHECK by brute force small N.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned long long u64;
// compute r_w for a parity word given as bitmask of length N (bit t = parity at step t)
// realizer: least x in [1,2^N) with orbit parities = w. Use formula:
// r_w = -sum_{k=1}^{W} 2^{o_k} * inv3^k mod 2^N  where o_k = position of k-th 1-bit.
u64 modinv(u64 a,u64 m){ // a odd
    long long b=m,u=1,v=0,x=a,y=m;
    while(x>1){long long q=x/y;long long t=y;y=x%y;x=t;t=u;u=v-q*u;v=t;}
    if(u<0)u+=m; return (u64)u;
}
u64 powmod(u64 b,u64 e,u64 m){u64 r=1;b%=m;while(e){if(e&1)r=r*b%m;b=b*b%m;e>>=1;}return r;}
int main(){
    int N=16;
    u64 M=1ULL<<N;
    // precompute 3^{-k} mod 2^N
    u64 inv3=modinv(3,M);
    // enumerate all words, compute realizer via formula, check against direct orbit
    int tested=0,bad=0;
    for(u64 w=0;w<M;w++){
        // count ones W, positions o_k
        int ones=0; int pos[64];
        for(int t=0;t<N;t++) if((w>>t)&1){pos[ones]=t;ones++;}
        // r = -sum 2^{o_k} 3^{-k}
        u64 r=0;
        for(int k=1;k<=ones;k++){
            u64 term=(1ULL<<pos[k-1])%M * powmod(inv3,k,M)%M;
            r=(r+M-term)%M;
        }
        // verify: orbit of r (accelerated: even n->n/2? use standard collatz parity) 
        // parity word of r under T: odd->(3n+1)/2? we need the parity sequence of n_t
        // The word w encodes parities p_t of the SEQUENCE n_t (before halving?) 
        // From derivation: 2^t n_t = 3^{W_t} n + B_t, p_t = parity bit at step t.
        // Simulate: x=r; for t: p_t = x&1; x = p_t? (3x+1)/2 : x/2  -- accelerated
        u64 x=r; int ok=1;
        for(int t=0;t<N;t++){
            int p=x&1;
            int wp=(w>>t)&1;
            if(p!=wp){ok=0;break;}
            x = p? (3*x+1)/2 : x/2;
        }
        if(!ok){bad++; if(bad<5)printf("MISMATCH w=%llu r=%llu\n",(unsigned long long)w,(unsigned long long)r);}
        tested++;
    }
    printf("tested=%d bad=%d\n",tested,bad);
    return 0;
}
