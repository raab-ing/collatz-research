// joint distribution: noise at end of confined words vs their mean height.
// crack test: is large noise only possible for low-mean-height words?
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double gam=0.6309297535714574;
static int N;
// aggregate: mean-height bins [1,1.5),[1.5,2),[2,3),[3+) x noise outcome
static double sumh[8]={0}; static long long cnth[8]={0};
static double sumn[8]={0}, maxn[8]={0};
static double tot_h=0; static long long leaves=0;
static void dfs(int t,int W,double n,double hsum){
    if(t==N){
        int fl=(int)(gam*N+1e-9);
        int E=W-fl;
        double meanh = hsum/N;
        int bin = meanh<1.5?0: meanh<2?1: meanh<2.5?2: meanh<3?3: meanh<4?4: meanh<5?5:6;
        double lg=n>0?log2(n):-2;
        sumn[bin]+=lg; cnth[bin]++;
        if(cnth[bin]==1||lg>maxn[bin])maxn[bin]=lg;
        leaves++;
        return;
    }
    for(int b=0;b<=1;b++){
        int W2=W+b,fl2=(int)(gam*(t+1)+1e-9);
        int E2=W2-fl2;
        if(E2<1)continue;
        dfs(t+1,W2, b? (3*n+1)/2 : n/2, hsum+E2);
    }
}
int main(int argc,char**argv){
    N=atoi(argv[1]);
    dfs(0,0,0.0,0.0);
    printf("N=%d leaves=%lld — noise-at-end vs mean-height:\n",N,leaves);
    printf("meanH-bin    count    mean-noise-lg  max-noise-lg\n");
    const char* names[7]={"[1,1.5)","[1.5,2)","[2,2.5)","[2.5,3)","[3,4)","[4,5)","[5+)"};
    for(int b=0;b<7;b++) if(cnth[b])
        printf("%-9s %9lld   %6.3f        %5.2f\n",names[b],cnth[b],sumn[b]/cnth[b],maxn[b]);
    return 0;
}
