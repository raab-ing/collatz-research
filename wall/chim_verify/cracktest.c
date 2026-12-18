// THE CRACK TEST: joint distribution of (realizer size, max noise-at-floor)
// over all confined words length N. Small realizers => small noise?
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static double gam=0.6309297535714574;
static int N;
static u64 inv3p[64][64]; // inv3p[k] = 3^{-k} — flat array inv3pow[k]
static u64 inv3pow[70];
// stats by realizer bit-length bin
static double sumn[64]={0}; static long long cntr[64]={0};
static double maxn[64]={0}, minn[64]={0};
static void dfs(int t,int W,double n,double maxnfloor,u64 bits){
    int fl=(int)(gam*t+1e-9);
    int E=W-fl;
    if(E==1 && t>=2){
        double lg=n>0?log2(n):0;
        if(lg>maxnfloor)maxnfloor=lg;
    }
    if(t==N){
        // realizer of this word mod 2^N
        u64 mod=(1ULL<<N)-1;
        u64 S=0; int k=0;
        for(int s=0;s<N;s++) if((bits>>s)&1){
            k++;
            u64 term=(u64)((u128)(1ULL<<s)*inv3pow[k] & mod);
            S=(S+term)&mod;
        }
        u64 r=((u64)0-S)&mod; if(r==0)r=1ULL<<N;
        int rb=(int)log2((double)r);
        sumn[rb]+=maxnfloor; cntr[rb]++;
        if(cntr[rb]==1||maxnfloor>maxn[rb])maxn[rb]=maxnfloor;
        if(cntr[rb]==1||maxnfloor<minn[rb])minn[rb]=maxnfloor;
        return;
    }
    for(int b=0;b<=1;b++){
        int W2=W+b,fl2=(int)(gam*(t+1)+1e-9);
        if(W2-fl2<1)continue;
        dfs(t+1,W2, b? (3*n+1)/2 : n/2, maxnfloor, bits|((u64)b<<t));
    }
}
int main(int argc,char**argv){
    N=atoi(argv[1]);
    u64 mod=(1ULL<<N)-1,inv=1;
    for(int b=1;b<N;b++)inv=inv*(2-3*inv);
    inv3pow[0]=1; for(int j=1;j<=N;j++)inv3pow[j]=(u64)((u128)inv3pow[j-1]*inv & mod);
    dfs(0,0,0.0,0,0);
    printf("N=%d — max noise-at-floor vs realizer bit-length:\n",N);
    printf("realizer-bits  count   mean-noise  min   max\n");
    for(int rb=0;rb<=N;rb++) if(cntr[rb]>20)
        printf("  %2d        %8lld   %5.2f    %5.2f %5.2f\n",rb,cntr[rb],sumn[rb]/cntr[rb],minn[rb],maxn[rb]);
    return 0;
}
