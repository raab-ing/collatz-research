// FRAME AUDIT 1: is orbit parity biased by magnitude?
// bin visited values by floor(log2 x), measure fraction odd per bin.
// iid null = 0.5 everywhere. deviations near small x would break the frame.
#include <stdio.h>
#include <math.h>
#include <omp.h>
#define MAXB 64
int main(){
    static double odd[MAXB], cnt[MAXB];
    long long N=2000000;
    long long lo=(1LL<<29)+1;
    #pragma omp parallel for schedule(dynamic,8192)
    for(long long i=0;i<N;i++){
        double lo_[MAXB]={0},lc[MAXB]={0};
        unsigned long long x=lo+2*i*107+(long long)(i/1000)*2;
        int steps=0;
        while(x!=1 && steps<2000){
            int b=__builtin_ctzll(x|0); // unused
            int mag=63-__builtin_clzll(x);
            if(mag<MAXB){lc[mag]+=1;lo_[mag]+=(x&1);}
            x=(x&1)?(3*x+1)/2:x/2;
            steps++;
        }
        #pragma omp critical
        for(int m=0;m<MAXB;m++){odd[m]+=lo_[m];cnt[m]+=lc[m];}
    }
    printf("magnitude bin -> fraction odd (null 0.5)\n");
    for(int m=0;m<40;m++){
        if(cnt[m]>1e5) printf(" %2d   %.5f   (n=%.1fe6)\n",m,odd[m]/cnt[m],cnt[m]/1e6);
    }
    return 0;
}
