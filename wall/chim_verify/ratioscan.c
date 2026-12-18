// tail ratios r_k(N) = P(K=k+1)/P(K=k) for the cone at each N — uniformity test
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double gam=0.6309297535714574;
static int N,H0;
static long long hist[64]={0}, leaves=0;
static void dfs(int t,int W,int inside,int K){
    if(t==N){leaves++;hist[K<63?K:63]++;return;}
    int fl2;
    for(int b=0;b<=1;b++){
        int W2=W+b; fl2=(int)(gam*(t+1)+1e-9);
        if(W2-fl2<1)continue;
        int E2=W2-fl2;
        int in2=E2<=H0;
        dfs(t+1,W2,in2, K+((!inside&&in2)?1:0));
    }
}
int main(int argc,char**argv){
    H0=atoi(argv[1]);
    for(N=14;N<=26;N+=4){
        for(int i=0;i<64;i++)hist[i]=0; leaves=0;
        dfs(0,0,1,0);
        printf("N=%d leaves=%lld  tail ratios r_k:",N,leaves);
        for(int k=0;k<8;k++) if(hist[k]>0&&hist[k+1]>0)
            printf(" r%d=%.3f",k,(double)hist[k+1]/hist[k]);
        printf("\n");
    }
    return 0;
}
