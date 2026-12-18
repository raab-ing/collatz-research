// test Theorem A numerically: E[exp(lambda V)] over the finite cone,
// V = sum over odd positions of 3^{-X_s}. bounded in N <=> exponential integrability
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double gam=0.6309297535714574;
static int N;
// accumulate distribution of V at leaves and at floor times
// small cone: exact enumeration, weight uniform over confined words
static double sumexp[8]={0}; static long long cnt=0;
static double sumexpF[8]={0}; static long long cntF=0;
static double lams[8]={0.05,0.1,0.2,0.4,0.8,1.5,3.0,6.0};
static void dfs(int t,int W,double V){
    if(t==N){
        cnt++;
        for(int i=0;i<8;i++) sumexp[i]+=exp(lams[i]*V);
        return;
    }
    int fl=(int)(gam*t+1e-9);
    int X=W-fl;
    if(X==1){
        cntF++;
        for(int i=0;i<8;i++) sumexpF[i]+=exp(lams[i]*V);
    }
    for(int b=0;b<=1;b++){
        int W2=W+b,fl2=(int)(gam*(t+1)+1e-9);
        int X2=W2-fl2;
        if(X2<1)continue;
        dfs(t+1,W2, V+(b?pow(3.0,-X2):0.0));
    }
}
int main(int argc,char**argv){
    N=atoi(argv[1]);
    dfs(0,0,0.0);
    printf("N=%d confined leaves=%lld floor-events=%lld\n",N,cnt,cntF);
    printf("lambda  E[e^{lam V}](leaves)  E[e^{lam V}](floor-times)\n");
    for(int i=0;i<8;i++)
        printf("%5.2f     %12.4f           %12.4f\n",lams[i],sumexp[i]/cnt,sumexpF[i]/cntF);
    return 0;
}
