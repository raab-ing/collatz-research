// test the unification chain: does large noise-at-floor REQUIRE floor-riding?
// measure correlation: noise at floor time t vs fraction of recent window spent low
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double gam=0.6309297535714574;
static int N;
// bin: recent-low-fraction (of last 12 steps with E<=2) vs noise-at-floor
static double sumn[13]={0}; static long long cntn[13]={0};
static double maxn[13]={0};
static void dfs(int t,int W,double n,int lowcount){
    int fl=(int)(gam*t+1e-9);
    int E=W-fl;
    if(E==1 && t>=14){
        double lg=n>0?log2(n):-2;
        if(lowcount<=12){
            sumn[lowcount]+=lg; cntn[lowcount]++;
            if(cntn[lowcount]==1||lg>maxn[lowcount])maxn[lowcount]=lg;
        }
    }
    if(t==N)return;
    for(int b=0;b<=1;b++){
        int W2=W+b,fl2=(int)(gam*(t+1)+1e-9);
        int E2=W2-fl2;
        if(E2<1)continue;
        // rolling window of last 12 steps: approximate by tracking height now
        // simple proxy: count consecutive-ish — use current height as inverse proxy
        int lc = lowcount;
        // shift window: recompute cheaply — if E2<=2 increment window count else reset partial
        // proper rolling window needs history; use cheap surrogate: lowcount decays
        lc = (E2<=2)? (lowcount<12?lowcount+1:12) : 0;
        dfs(t+1,W2, b? (3*n+1)/2 : n/2, lc);
    }
}
int main(int argc,char**argv){
    N=atoi(argv[1]);
    dfs(0,0,0.0,0);
    printf("N=%d — noise-at-floor vs consecutive-low-height streak length:\n",N);
    printf("streak  count    mean-lg-noise  max-lg\n");
    for(int c=0;c<=12;c++) if(cntn[c]>100)
        printf(" %2d  %8lld   %6.2f      %5.2f\n",c,cntn[c],sumn[c]/cntn[c],maxn[c]);
    return 0;
}
