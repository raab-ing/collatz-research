// Small-ball certificate for realizers: P(r_w < 2^B) over ALL expanding words length L.
// r_w = (-K_L * 3^{-s_L}) mod 2^L, K tracked mod 2^L (exact).
// Prints count and ratio P/(2^{B-L}) for B=4..L-2  -- uniform would give ratio ~1.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

static int L;
static int thr[70];
static unsigned long long mask, mod;
static unsigned long long pow3inv[70];
static unsigned long long cnt=0;
static unsigned long long sb[70];   // sb[B] = #{r_w < 2^B}

static inline void record(unsigned long long r){
    cnt++;
    // r in [1,2^L); count into all B with r < 2^B -> find via bitscan
    if(r==0) return;
    int hb = 63 - __builtin_clzll(r);   // floor(log2 r)
    for(int B=hb+1;B<L;B++) sb[B]++;    // r < 2^B for all B > hb
    // also r==2^hb exactly counts for B=hb+1 onward already; r < 2^B iff B>hb
}

static void dfs(int i,int s,unsigned long long K){
    if(i==L){
        unsigned long long r=(unsigned long long)(((__uint128_t)(mod-K)*pow3inv[s])&mask);
        if(r==0)r=mod;
        record(r); return;
    }
    int ni=i+1;
    if(s   >=thr[ni]) dfs(ni,s,          K&mask);
    if(s+1 >=thr[ni]) dfs(ni,s+1,(3*K+(1ULL<<i))&mask);
}

int main(int argc,char**argv){
    L=argc>1?atoi(argv[1]):25;
    long double rho=log2l(2.0L)/log2l(3.0L);
    for(int i=1;i<=L;i++)thr[i]=(int)floorl(i*rho)+1;
    mod=(L>=63)?0:(1ULL<<L); mask=mod-1;
    for(int s=0;s<=L;s++){
        unsigned long long a=1;
        for(int k=0;k<s;k++)a=(unsigned long long)(((__uint128_t)a*3)&mask);
        unsigned long long inv=1;
        for(int it=0;it<7;it++)inv=(unsigned long long)(((__uint128_t)inv*(2-(__uint128_t)a*inv))&mask);
        pow3inv[s]=inv;
    }
    dfs(0,0,0);
    printf("L=%d words=%llu\n",L,cnt);
    printf("B   count(r<2^B)   P=cnt/N      ratio vs 2^{B-L}\n");
    for(int B=4;B<L-1;B++){
        if(sb[B]==0){printf("%2d   0\n",B);continue;}
        double p=(double)sb[B]/cnt;
        double uni=ldexp(1.0,B-L);
        printf("%2d   %8llu   %.3e   %.4f\n",B,sb[B],p,p/uni);
    }
    return 0;
}
