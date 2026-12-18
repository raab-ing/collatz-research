// Hardened independent layer verification: u128 additive sum + exact divisibility check.
#include <cstdio>
#include <vector>
#include <cstdlib>
using namespace std;
typedef unsigned long long u64;
typedef unsigned __int128 u128;
typedef __int128_t i128;

static inline int kappa(int i){
    if(i==0) return 0;
    int k=(int)(i*1.584962500721156)+1;
    u128 p3=1; for(int t=0;t<i;t++) p3*=3;
    while( ((u128)1<<k) >= p3 ) k--;
    while( ((u128)1<<(k+1)) < p3 ) k++;
    return k;
}
static inline int sigma(int n){ if(n==0) return 2; return kappa(n+1)+1; }
static inline u64 inv_mod_pow2(u64 a,int m){
    u64 x=1; for(int i=0;i<7;i++) x = x*(2 - a*x);
    return x;
}
int main(int argc,char**argv){
    int nmax = argc>1?atoi(argv[1]):26;
    int nmin = argc>2?atoi(argv[2]):1;
    for(int n=nmin;n<=nmax;n++){
        int sig=sigma(n);
        u64 modulus = 1ULL<<sig;
        u64 power=1; for(int t=0;t<n+1;t++) power*=3;
        u64 inv3 = inv_mod_pow2(power, sig);
        struct Node{ int last; int wi; u128 S; };
        vector<Node> stack;
        stack.push_back({1,1,5});
        u64 count=0,desc=0,asc=0,fixed=0,baddiv=0;
        while(!stack.empty()){
            Node nd=stack.back(); stack.pop_back();
            if(nd.wi==n){
                u64 x = (u64)(0 - inv3*(u64)nd.S);
                x &= (modulus-1);
                if(x==0) x=modulus;
                u128 num = (u128)power*x + nd.S;
                u64 rem = (u64)(num & (modulus-1));
                if(rem!=0){ baddiv++; }
                u64 y = (u64)(num >> sig);
                count++;
                i128 diff = (i128)y - (i128)x;
                if(diff<0) desc++;
                else if(diff==0) fixed++;
                else asc++;
                continue;
            }
            int upper=kappa(nd.wi+1);
            for(int j=nd.last+1;j<=upper;j++){
                u128 cs = 3*nd.S + ((u128)1<<j);
                stack.push_back({j, nd.wi+1, cs});
            }
        }
        printf("layer %d: sigma=%d count=%llu descent=%llu fixed=%llu ascent=%llu baddiv=%llu\n",n,sig,count,desc,fixed,asc,baddiv);
        fflush(stdout);
    }
    return 0;
}
