// HETEROGENEITY TEST: is a seed's lifetime predicted by its orbit's odd-density?
// if yes: the tail is a mixture over density — tractable variational structure
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(){
    long long lo=(1LL<<19)+1, hi=1LL<<20;
    // bin by lifetime; record mean odd-density of the orbit
    static double densum[600]={0}; static long long dcnt[600]={0};
    // reverse: bin by density class, mean lifetime
    double dbin_sum[30]={0}; long long dbin_cnt[30]={0};
    for(long long seed=lo;seed<hi;seed+=2){
        unsigned long long x=seed;
        long long t=0,odds=0;
        while(x!=1 && t<590){
            int b=x&1;
            odds+=b;
            x = b? (3*x+1)/2 : x/2;
            t++;
        }
        double dens=(double)odds/t;
        if(t<590){densum[t]+=dens; dcnt[t]++;}
        int db=(int)(dens*30); if(db>29)db=29;
        dbin_sum[db]+=t; dbin_cnt[db]++;
    }
    printf("odd-density class -> mean lifetime:\n");
    for(int i=0;i<24;i++){
        if(dbin_cnt[i]>20)
        printf("  density %.3f-%.3f: mean life %7.1f  (n=%lld)\n",i/30.0,(i+1)/30.0,dbin_sum[i]/dbin_cnt[i],dbin_cnt[i]);
    }
    // correlation strength: long-lived vs short-lived density contrast
    double hi_d=0,lo_d=0; long long nh=0,nl=0;
    for(int t=0;t<600;t++){
        if(dcnt[t]==0)continue;
        if(t>200){hi_d+=densum[t];nh+=dcnt[t];}
        if(t<80){lo_d+=densum[t];nl+=dcnt[t];}
    }
    printf("\nmean density: short-lived(<80) %.4f vs long-lived(>200) %.4f\n",lo_d/nl,hi_d/nh);
    return 0;
}
