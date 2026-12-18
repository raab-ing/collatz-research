// for each survivor word length N, compute r_w; tally r_w mod 2^k for k=2..12 and mod small primes
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static double gam=0.6309297535714574;
static int N;
static u64 inv3[80], p2[80];
static int opos[80], nodd_g;
static unsigned long long cntmod[16][1<<12]; // [k][residue] for k<=12 -> 4096
static unsigned long long cnt3[8], cnt5[8], cnt7[8];
static void dfs(int t,int W){
    if(t==N){
        u64 mod=(1ULL<<N)-1, S=0;
        for(int k=1;k<=nodd_g;k++) S=(S+p2[opos[k]]*inv3[k])&mod;
        u64 r=(0ULL-S)&mod; if(r==0)r=1ULL<<N;
        for(int k=2;k<=12;k++){int m=(1<<k)-1; cntmod[k][r&m]++;}
        cnt3[r%3]++;cnt5[r%5]++;cnt7[r%7]++;
        return;
    }
    for(int b=0;b<=1;b++){
        int W2=W+b, fl=(int)(gam*(t+1)+1e-9);
        if(W2-fl<1) continue;
        if(b)opos[++nodd_g]=t;
        dfs(t+1,W2);
        if(b)nodd_g--;
    }
}
int main(int argc,char**argv){
    N=atoi(argv[1]);
    u64 mod=(1ULL<<N)-1;
    u64 inv=1; for(int b=1;b<N;b++) inv=inv*(2-3*inv);
    inv3[0]=1; for(int j=1;j<=N;j++) inv3[j]=(u128)inv3[j-1]*inv&mod;
    for(int j=0;j<N;j++) p2[j]=1ULL<<j;
    dfs(0,0);
    for(int k=2;k<=12;k++){
        int m=(1<<k)-1, nonzero=0; double chi=0; long long tot=0;
        for(int r=0;r<=m;r++){tot+=cntmod[k][r]; if(cntmod[k][r])nonzero++;}
        printf("mod 2^%d: %d/%d classes populated\n",k,nonzero,m+1);
    }
    printf("mod3:");for(int i=0;i<3;i++)printf(" %d",(int)cnt3[i]);
    printf("\nmod5:");for(int i=0;i<5;i++)printf(" %d",(int)cnt5[i]);
    printf("\nmod7:");for(int i=0;i<7;i++)printf(" %d",(int)cnt7[i]);
    printf("\n");
    return 0;
}
