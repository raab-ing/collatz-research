// Lemma D test: number of entries into boundary strip E<=H0 in confined words.
// If count distribution is stationary in N with exponential tail -> Lemma D supported.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double gam=0.6309297535714574;
static int N, H0;
static long long hist[64]={0}, leaves=0;
static double sumk=0, sumsq=0;
static void dfs(int t,int W,int inside,int K){
    int fl=(int)(gam*t+1e-9);
    int E=W-fl;
    if(t==N){
        leaves++; hist[K<63?K:63]++;
        sumk+=K; sumsq+=K*K;
        return;
    }
    for(int b=0;b<=1;b++){
        int W2=W+b,fl2=(int)(gam*(t+1)+1e-9);
        int E2=W2-fl2;
        if(E2<1)continue;
        int inside2 = E2<=H0;
        int K2=K;
        if(!inside && inside2) K2++; // entry into strip
        dfs(t+1,W2,inside2,K2);
    }
}
int main(int argc,char**argv){
    N=atoi(argv[1]); H0=atoi(argv[2]);
    int fl0=(int)(gam*1+1e-9);
    dfs(0,0, 0<=H0?1:0, 0);
    double mean=sumk/leaves, var=sumsq/leaves-mean*mean;
    printf("N=%d H0=%d leaves=%lld entries-into-strip distribution: mean=%.2f sd=%.2f\n",N,H0,leaves,mean,sqrt(var));
    printf(" K: count (frac, log2-inv-frac)\n");
    for(int k=0;k<20;k++) if(hist[k]){
        double fr=(double)hist[k]/leaves;
        printf(" K=%2d: %10lld %.5f %.2f\n",k,hist[k],fr,fr>0?log2(1/fr):0);
    }
    return 0;
}
