// exact tail of noise-at-floor over the full cone: P(noise > 2^k) vs k
// if exponential in k -> width saturates, renewal picture confirmed
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double gam=0.6309297535714574;
static int N;
// tail counts at floor events: noise in bins of 0.25 bits
static long long tail[48]={0}, tot=0;
// also: track contributions decomposition — noise from positions within last
// 10 steps vs deeper (test "initial dominance")
static void dfs(int t,int W,double n){
    int fl=(int)(gam*t+1e-9);
    int E=W-fl;
    if(E==1 && t>=8){
        double lg=n>0?log2(n):-2;
        int bin=(int)((lg+2)*4); if(bin<0)bin=0; if(bin>47)bin=47;
        tail[bin]++; tot++;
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
    printf("N=%d floor events=%lld\nnoise-at-floor tail (exact, all cone words):\n",N,tot);
    printf("bits_bin  count    frac      log2(1/frac)\n");
    for(int b=47;b>=0;b--) if(tail[b]){
        double fr=(double)tail[b]/tot;
        printf("[%5.2f,%5.2f) %8lld %.6f  %.2f\n",b/4.0-2,(b+1)/4.0-2,tail[b],fr,log2(1/fr));
    }
    return 0;
}
