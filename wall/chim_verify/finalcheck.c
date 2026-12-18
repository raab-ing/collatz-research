// final consistency check: same-width-family comparison across time at
// fixed phase class. Group floor events by {t gamma} phase bins, compare
// noise spread across time within bins — tests width stationarity cleanly.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double gam=0.6309297535714574;
static int N;
// phase bins 0..5 (width 1/6); within each: noise stats at early vs late t
static double sum[6][2],sq[6][2]; static long long cnt[6][2];
static void dfs(int t,int W,double n){
    int fl=(int)(gam*t+1e-9);
    int E=W-fl;
    if(E==1 && t>=12){
        double ph=t*gam-floor(t*gam);
        int pb=(int)(ph*6); if(pb>5)pb=5;
        int half = t < N-8 ? 0 : 1; // early vs late within same enumeration
        double lg=n>0?log2(n):-2;
        sum[pb][half]+=lg; sq[pb][half]+=lg*lg; cnt[pb][half]++;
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
    printf("N=%d — noise-at-floor stats by phase bin, early (t<%d) vs late (t>=%d):\n",N,N-8,N-8);
    printf("phase-bin  early: n mean sd   |  late: n mean sd\n");
    for(int p=0;p<6;p++){
        double m0=cnt[p][0]?sum[p][0]/cnt[p][0]:0, s0=cnt[p][0]?sqrt(sq[p][0]/cnt[p][0]-m0*m0):0;
        double m1=cnt[p][1]?sum[p][1]/cnt[p][1]:0, s1=cnt[p][1]?sqrt(sq[p][1]/cnt[p][1]-m1*m1):0;
        printf("  [%4.2f,%4.2f)  n=%7lld %5.2f %4.2f | n=%7lld %5.2f %4.2f\n",
            p/6.0,(p+1)/6.0,cnt[p][0],m0,s0,cnt[p][1],m1,s1);
    }
    return 0;
}
