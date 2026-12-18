#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static double gam=0.6309297535714574;
static int N;
static u64 inv3[80], p2[80];
static int opos[80], nodd_g, w[80];
static long long match[80], tot[80];
static void dfs(int t,int W){
    if(t==N){
        u64 mod=(1ULL<<N)-1,S=0;
        for(int k=1;k<=nodd_g;k++)S=(S+p2[opos[k]]*inv3[k])&mod;
        u64 r=(0ULL-S)&mod; if(r==0)r=1ULL<<N;
        for(int k=0;k<N;k++){tot[k]++; if(((r>>k)&1)==w[k])match[k]++;}
        return;
    }
    for(int b=0;b<=1;b++){
        int W2=W+b,fl=(int)(gam*(t+1)+1e-9);
        if(W2-fl<1)continue;
        w[t]=b; if(b)opos[++nodd_g]=t;
        dfs(t+1,W2);
        if(b)nodd_g--;
    }
}
int main(int argc,char**argv){
    N=atoi(argv[1]);
    u64 mod=(1ULL<<N)-1,inv=1;
    for(int b=1;b<N;b++)inv=inv*(2-3*inv);
    inv3[0]=1;for(int j=1;j<=N;j++)inv3[j]=(u128)inv3[j-1]*inv&mod;
    for(int j=0;j<N;j++)p2[j]=1ULL<<j;
    dfs(0,0);
    for(int k=0;k<N;k++)printf("k=%2d P(eps_k=w_k)=%.4f\n",k,(double)match[k]/tot[k]);
    return 0;
}
