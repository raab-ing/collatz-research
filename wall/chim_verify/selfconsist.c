#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double gam=0.6309297535714574;
static int N;
static double sumex[4]={0}; static long long cnthz[4]={0};
static void dfs2(int t,int W,int t0,int W0,int band){
    if(t>=t0+12||t>=N){
        int odds=W-W0;
        double excess=odds-gam*(t-t0);
        sumex[band]+=excess; cnthz[band]++;
        return;
    }
    for(int b=0;b<=1;b++){
        int W2=W+b,fl2=(int)(gam*(t+1)+1e-9);
        if(W2-fl2<1)continue;
        dfs2(t+1,W2,t0,W0,band);
    }
}
static void dfs(int t,int W,double n){
    if(t==N)return;
    int fl=(int)(gam*t+1e-9);
    int E=W-fl;
    if(E==1 && t>=14 && t<=18){
        double lg=n>0?log2(n):0;
        int band = lg<1.0?0: lg<1.7?1: lg<2.3?2:3;
        dfs2(t,W,t,W,band);
    }
    for(int b=0;b<=1;b++){
        int W2=W+b,fl2=(int)(gam*(t+1)+1e-9);
        if(W2-fl2<1)continue;
        dfs(t+1,W2, b? (3*n+1)/2 : n/2);
    }
}
int main(int argc,char**argv){
    N=atoi(argv[1]);
    dfs(0,0,0.0);
    printf("N=%d — continuation odd-density excess over 12 steps after floor events,\nby noise band at the floor event:\n",N);
    const char* nm[4]={"noise<1","1-1.7","1.7-2.3",">2.3"};
    for(int b=0;b<4;b++) if(cnthz[b])
        printf("  %-8s n=%9lld mean excess=%+.3f (negative = odd-poor continuation)\n",nm[b],cnthz[b],sumex[b]/cnthz[b]);
    return 0;
}
