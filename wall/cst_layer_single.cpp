// Independent re-implementation of the coefficient-stopping-time layer verification.
// Mirrors cst.py's algorithm exactly but written fresh in C++ (__int128 for the
// power*x product). Used to (a) independently reproduce known layer counts and the
// all-descent verdict, and (b) extend verification to higher layers.
#include <cstdio>
#include <vector>
#include <cmath>
using namespace std;
typedef unsigned long long u64;
typedef __int128_t i128;
typedef unsigned __int128 u128;

static inline int kappa(int i){
    if(i==0) return 0;
    // floor(i*log2 3) exactly via integer comparison
    int k=(int)(i*1.584962500721156)+1;
    // compare 2^k vs 3^i using long double-free exact: use builtin via loop on i small; use pow in long double then correct
    // exact: use arbitrary precision via repeated squaring not needed for small i; use boost-free integer compare
    // compute 3^i in u128, compare with 2^k
    u128 p3=1; for(int t=0;t<i;t++) p3*=3;
    while( ((u128)1<<k) >= p3 ) k--;
    while( ((u128)1<<(k+1)) < p3 ) k++;
    return k;
}
static inline int sigma(int n){ if(n==0) return 2; return kappa(n+1)+1; }

// modular inverse of odd a mod 2^m
static inline u64 inv_mod_pow2(u64 a,int m){
    u64 mod = (m==64)?0ULL:(1ULL<<m);
    u64 x=1; // Newton iteration for inverse mod 2^m
    for(int i=0;i<6;i++) x = x*(2 - a*x);
    return x; // valid mod 2^m for odd a (converges)
}

int main(int argc,char**argv){
    int nmax = argc>1?atoi(argv[1]):24; int nstart = argc>2?atoi(argv[2]):1;
    for(int n=nstart;n<=nmax;n++){
        int sig=sigma(n);
        u64 modulus = 1ULL<<sig;
        u64 power=1; for(int t=0;t<n+1;t++) power*=3;  // 3^(n+1), fits u64 for n+1<=40
        int mbits=sig;
        u64 inv3 = inv_mod_pow2(power, mbits);
        // iterative generation of admissible position tree, tracking additive_sum
        // node: positions vector (we only need last position + weight_index), additive_sum
        struct Node{ int last; int wi; u64 S; };
        // root A_1: positions (0,1) -> last=1, wi=1, S=5
        vector<Node> stack;
        stack.push_back({1,1,5});
        u64 count=0,desc=0,asc=0,fixed=0;
        i128 worstdiff=0;
        while(!stack.empty()){
            Node nd=stack.back(); stack.pop_back();
            if(nd.wi==n){
                // leaf: compute canonical x,y
                // x = (-inv3 * S) mod modulus  (all mod 2^sig, 64-bit wrapping arithmetic)
                u64 x = (u64)(0 - inv3*nd.S); // wrapping mod 2^64; but need mod 2^sig
                x &= (modulus-1);
                if(x==0) x=modulus;
                // numerator = power*x + additive_sum ; must be divisible by modulus
                u128 num = (u128)power*x + nd.S;
                u64 y = (u64)(num >> sig); // divide by 2^sig
                count++;
                i128 diff = (i128)y - (i128)x;
                if(diff<0) desc++;
                else if(diff==0) fixed++;
                else { asc++; if(diff>worstdiff) worstdiff=diff; }
                continue;
            }
            int upper=kappa(nd.wi+1);
            for(int j=nd.last+1;j<=upper;j++){
                // child_sum = 3*S + 2^j  (exact, fits u64 for our range)
                u64 cs = 3*nd.S + (1ULL<<j);
                stack.push_back({j, nd.wi+1, cs});
            }
        }
        printf("layer %d: sigma=%d count=%llu descent=%llu fixed=%llu ascent=%llu\n",n,sig,count,desc,fixed,asc);
        fflush(stdout);
    }
    return 0;
}
