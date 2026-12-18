// enumerate all confined words to length N; track noise along each path;
// record noise at every interior floor event. Question: does max noise-at-floor
// grow with N or saturate? Also: noise vs height coupling envelope.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double gam=0.6309297535714574;
static int N;
static double maxnf=0, maxnf_byt[64]={0};
static double maxnoise_byE[512]={0}; // max noise at each height (coupling envelope)
static long long floorEv=0;
// noise recurrence: n' = n/2 even, (3n+1)/2 odd -- track along DFS
static void dfs(int t,int W,double n){
    int fl=(int)(gam*t+1e-9);
    int E=W-fl;
    // record coupling envelope at every node
    if(E>=0 && E<512){double lg=n>0?log2(n):0;if(lg>maxnoise_byE[E])maxnoise_byE[E]=lg;}
    // floor event: height E==1 at this position
    if(E==1 && t>=2){
        floorEv++;
        double lg=n>0?log2(n):0;
        if(lg>maxnf)maxnf=lg;
        if(t<64 && lg>maxnf_byt[t])maxnf_byt[t]=lg;
    }
    if(t==N)return;
    for(int b=0;b<=1;b++){
        int W2=W+b,fl2=(int)(gam*(t+1)+1e-9);
        if(W2-fl2<1)continue;
        dfs(t+1,W2, b? (3*n+1)/2 : n/2);
    }
}
int main(int argc,char**argv){
    N=atoi(argv[1]);
    dfs(0,0,0.0);
    printf("N=%d floorEv=%lld MAX noise-at-floor = %.3f bits (%.1f absolute)\n",
        N,floorEv,maxnf,pow(2,maxnf));
    printf("max noise-at-floor by t:");
    for(int t=2;t<N && t<40;t++)printf(" t%d:%.1f",t,maxnf_byt[t]);
    printf("\ncoupling envelope max-log2-noise by height E:\n");
    for(int e=1;e<=20;e++)printf("  E=%2d: %.2f\n",e,maxnoise_byE[e]);
    return 0;
}
