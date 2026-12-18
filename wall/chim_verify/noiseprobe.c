// sample random confined words to length TMAX via random valid-bit growth;
// collect noise at floor events; distribution width vs t.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double gam=0.6309297535714574;
int main(int argc,char**argv){
    int TMAX=atoi(argv[1]);
    long long NSAMP=atoll(argv[2]);
    srand(12345);
    // collect noise-lg at floor events, binned by time-decade
    static double sum[700], sq[700]; static long long cnt[700];
    static double mn[700], mx[700];
    for(long long s=0;s<NSAMP;s++){
        int W=0; double n=0.0;
        for(int t=1;t<=TMAX;t++){
            int fl=(int)(gam*t+1e-9);
            // valid bits: b with W+b - fl >= 1
            int lo = (W-fl<1)?1:0; // if even bit violates, must take 1
            int b;
            int canE = (W-fl)>=1, canO = (W+1-fl)>=1;
            if(canE&&canO) b=rand()&1;
            else if(canO) b=1;
            else b=0; // canE only... note at exact boundary even may fail
            // track noise BEFORE this step's floor test at end of step
            n = b? (3*n+1)/2 : n/2;
            W+=b;
            int E=W-fl;
            if(E<1)break;
            int flm1=(int)(gam*(t-1)+1e-9);
            int Eprev=(W-b)-flm1;
            if(E==1 && t>=10 && t<700){
                double lg=n>0?log2(n):-2;
                sum[t]+=lg; sq[t]+=lg*lg; cnt[t]++;
                if(cnt[t]==1||lg<mn[t])mn[t]=lg;
                if(cnt[t]==1||lg>mx[t])mx[t]=lg;
            }
        }
    }
    printf("noise-at-floor from random confined words (TMAX=%d, %lld samples)\n",TMAX,NSAMP);
    printf(" t   count   mean   sd   [min,max]\n");
    for(int t=10;t<TMAX;t++) if(cnt[t]>100)
        printf("t=%3d n=%7lld mean=%5.2f sd=%4.2f [%5.2f,%5.2f]\n",
            t,cnt[t],sum[t]/cnt[t],sqrt(sq[t]/cnt[t]-(sum[t]/cnt[t])*(sum[t]/cnt[t])),mn[t],mx[t]);
    return 0;
}
