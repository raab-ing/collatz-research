#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static double gam=0.6309297535714574;
static int N, K, nodd_g;
static u64 *best; static int nb;
static u64 inv3[80];   // 3^{-j} mod 2^N, j=1..N
static u64 p2[80];     // 2^j mod 2^N
static int opos[80];
static void dfs(int t,int W){
    if(t==N){
        u64 S=0;
        for(int k=1;k<=nodd_g;k++) S=(S + p2[opos[k]]*inv3[k]) & ((N>=64)?~0ULL:((1ULL<<N)-1));
        u64 mod=(N>=64)?~0ULL:((1ULL<<N)-1);
        u64 r=(0ULL-S)&mod; if(r==0)r=(1ULL<<N);
        if(nb<K || r<best[nb-1]){
            int i=nb<K?nb++:K-1;
            while(i>0&&best[i-1]>r){best[i]=best[i-1];i--;}
            best[i]=r;
        }
        return;
    }
    for(int b=0;b<=1;b++){
        int W2=W+b;
        int fl=(int)(gam*(t+1)+1e-9);
        if(W2-fl<1) continue;
        if(b){opos[++nodd_g]=t;}
        dfs(t+1,W2);
        if(b)nodd_g--;
    }
}
int main(int argc,char**argv){
    N=atoi(argv[1]); K=atoi(argv[2]);
    u64 mod=(N>=64)?~0ULL:((1ULL<<N)-1);
    // inv of 3 mod 2^N by Newton
    u64 inv=1; for(int b=1;b<N;b++) inv=inv*(2-3*inv);
    inv3[0]=1; for(int j=1;j<=N;j++) inv3[j]=(u128)inv3[j-1]*inv&mod;
    for(int j=0;j<N;j++) p2[j]=1ULL<<j;
    best=malloc(sizeof(u64)*K); nb=0;
    nodd_g=0;
    dfs(0,0);
    for(int i=0;i<nb;i++) printf("%llu\n",(unsigned long long)best[i]);
    fprintf(stderr,"N=%d top%d done\n",N,nb);
    return 0;
}
