// F(L,B) = #{expanding words length L with r_w < 2^B} -- exact, all B in one pass.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static int L;
static int thr[70];
static unsigned long long mask, mod;
static unsigned long long pow3inv[70];
static unsigned long long cnt=0;
static unsigned long long F[70];   // F[B] = #{r_w < 2^B}
static inline void record(unsigned long long r){
    cnt++;
    if(r==0)r=mod;
    if(r>=mod)return;
    int hb=63-__builtin_clzll(r);
    for(int B=hb+1;B<L;B++)F[B]++;
}
static void dfs(int i,int s,unsigned long long K){
    if(i==L){
        unsigned long long r=(unsigned long long)(((__uint128_t)(mod-K)*pow3inv[s])&mask);
        record(r); return;
    }
    int ni=i+1;
    if(s>=thr[ni])dfs(ni,s,K&mask);
    if(s+1>=thr[ni])dfs(ni,s+1,(3*K+(1ULL<<i))&mask);
}
int main(int argc,char**argv){
    L=atoi(argv[1]);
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
    printf("L=%d N=%llu\n",L,cnt);
    for(int B=8;B<L-2;B++)printf("%d %llu\n",B,F[B]);
    return 0;
}
