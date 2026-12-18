// CONTROL PANEL TEST: is lifetime predicted by the seed's INITIAL parity bits?
// the first k parities are determined by x mod 2^k — arithmetic, not chance.
// measure lifetime vs initial-window odd-density at several window sizes.
#include <stdio.h>
#include <math.h>
int main(){
    long long lo=(1LL<<19)+1, hi=1LL<<20;
    // bin initial-16-bit odd-count; report mean lifetime
    for(int W=12;W<=20;W+=4){
        double sum[21]={0}; long long cnt[21]={0};
        double sumtot=0; long long cnttot=0;
        for(long long seed=lo;seed<hi;seed+=2){
            unsigned long long x=seed;
            int odds=0;
            // first W parities
            unsigned long long x0=seed;
            for(int t=0;t<W;t++){
                if(x0==1)break;
                int b=x0&1; odds+=b;
                x0 = b? (3*x0+1)/2 : x0/2;
            }
            // lifetime
            long long t=0;
            while(x!=1 && t<600){ x=(x&1)?(3*x+1)/2:x/2; t++; }
            if(odds<=20){sum[odds]+=t; cnt[odds]++;}
            sumtot+=t; cnttot++;
        }
        printf("window %d: initial odd-count -> mean lifetime\n",W);
        for(int k=0;k<=W;k++){
            if(cnt[k]>50)
            printf("  %2d odds (%4.2f): %7.1f  (n=%lld)\n",k,(double)k/W,sum[k]/cnt[k],cnt[k]);
        }
        printf("\n");
    }
    return 0;
}
