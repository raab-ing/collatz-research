// At every interior floor event of every confined word (length<=N):
// record noise AND the max depth the word's subtree survives to.
// Question: does low noise-at-floor predict longer future survival? (selection)
// And: is the noise distribution at fixed (t,E=1) tight or broad? (coupling)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double gam=0.6309297535714574;
static int N;
// stats per floor-time t: noise-bin vs future-survival-depth
// noise bins: log2 in [-2,8) -> 10 bins
static double sumfuture[64][12]; static long long cntf[64][12];
// also raw distribution at fixed t for coupling tightness
static double noisesum[64], noisesq[64]; static long long noisecnt[64];
static double noisemin[64], noisemax[64];

static int dfs(int t,int W,double n){
    int fl=(int)(gam*t+1e-9);
    int E=W-fl;
    int maxdepth=t;
    if(t<N){
        for(int b=0;b<=1;b++){
            int W2=W+b,fl2=(int)(gam*(t+1)+1e-9);
            if(W2-fl2<1)continue;
            int d=dfs(t+1,W2, b? (3*n+1)/2 : n/2);
            if(d>maxdepth)maxdepth=d;
        }
    }
    // floor event at this node: height exactly 1, t>=2
    if(E==1 && t>=2){
        double lg = n>0? log2(n): -2;
        int bin=(int)(lg+2); if(bin<0)bin=0; if(bin>11)bin=11;
        int fut = maxdepth - t; // remaining survival after this floor event
        if(t<64){
            sumfuture[t][bin]+=fut; cntf[t][bin]++;
            noisesum[t]+=lg; noisesq[t]+=lg*lg; noisecnt[t]++;
            if(noisecnt[t]==1||lg<noisemin[t])noisemin[t]=lg;
            if(noisecnt[t]==1||lg>noisemax[t])noisemax[t]=lg;
        }
    }
    return maxdepth;
}
int main(int argc,char**argv){
    N=atoi(argv[1]);
    dfs(0,0,0.0);
    printf("N=%d\nnoise-at-floor distribution tightness (fixed t) and future-survival correlation\n",N);
    printf(" t   count  meanlg  sd   min   max  | mean future-survival by noise bin [-2..8)\n");
    for(int t=10;t<N;t++) if(noisecnt[t]>200){
        double m=noisesum[t]/noisecnt[t];
        double sd=sqrt(noisesq[t]/noisecnt[t]-m*m);
        printf("t=%2d n=%6lld mean=%5.2f sd=%4.2f [%5.2f,%5.2f] | fut:",
            t,noisecnt[t],m,sd,noisemin[t],noisemax[t]);
        for(int b=0;b<10;b++) if(cntf[t][b]>20)printf(" %d:%.1f",b-2,(double)sumfuture[t][b]/cntf[t][b]);
        printf("\n");
    }
    return 0;
}
