// m_delta(L): least realizer over words with s_i >= i*rho - delta for all i.
// Enumerate via DFS; threshold thr[i] = ceil(i*rho - delta) (>=1).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int L,thr[70]; static double delta;
static unsigned long long mask,mod,pow3inv[70];
static unsigned long long cnt=0,minr=~0ULL;
static void dfs(int i,int s,unsigned long long K){
    if(i==L){cnt++;
        unsigned long long r=(unsigned long long)(((__uint128_t)(mod-K)*pow3inv[s])&mask);
        if(r&&r<minr)minr=r; return;}
    int ni=i+1;
    if(s  >=thr[ni])dfs(ni,s,K&mask);
    if(s+1>=thr[ni])dfs(ni,s+1,(3*K+(1ULL<<i))&mask);
}
int main(int argc,char**argv){
    L=atoi(argv[1]); delta=atof(argv[2]);
    long double rho=log2l(2.0L)/log2l(3.0L);
    for(int i=1;i<=L;i++){double t=i*(double)rho-delta; thr[i]=(int)ceil(t); if(thr[i]<1)thr[i]= (i>=1)?1:0; if(i==1)thr[1]=1;}
    // note: for i=1, ceil(rho-delta) may be <=0 -> allow s_1>=0? but bit0 first gives s_1=0
    // expanding-family always requires first bit=1 in our use; but defective with large delta may allow leading 0.
    // Keep thr[1]=ceil(rho-delta) naturally; fix below.
    for(int i=1;i<=L;i++){double t=i*(double)rho-delta; thr[i]=(int)ceil(t-1e-12);}
    mod=(1ULL<<L); mask=mod-1;
    for(int s=0;s<=L;s++){unsigned long long a=1;
        for(int k=0;k<s;k++)a=(unsigned long long)(((__uint128_t)a*3)&mask);
        unsigned long long inv=1;
        for(int it=0;it<7;it++)inv=(unsigned long long)(((__uint128_t)inv*(2-(__uint128_t)a*inv))&mask);
        pow3inv[s]=inv;}
    dfs(0,0,0);
    printf("L=%d delta=%.2f words=%llu minr=%llu log2=%.3f\n",L,delta,cnt,minr==~0ULL?0:minr,minr==~0ULL?0:log2((double)minr));
    return 0;
}
