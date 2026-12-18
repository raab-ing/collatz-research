// MIRROR TEST: same exact design but LOW-density windows (c<=7 of 16).
// if real descent episodes persist/cluster MORE than iid, the lethality is
// death-side cascade structure, not inflation cost.
#include <stdio.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
double UP=0.584962500721156;
#define NW 5
#define WW 16
static inline void stats2(unsigned char*b,double*runhist,double*tot){
    int run=0;
    for(int w=0;w<NW;w++){
        int st=41+w*WW,c=0;
        for(int j=st;j<st+WW;j++)c+=b[j];
        if(c<=7){run++;}else break;
    }
    for(int k=1;k<=run;k++)runhist[k]+=1;
    *tot+=1;
}
int main(){
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    static double rh[NW+1],mh[NW+1],rt,mt;
    long long base=(1LL<<29);
    #pragma omp parallel for schedule(dynamic,4096)
    for(long long i=0;i<(1LL<<28);i++){
        unsigned long long x=base+2*i+1;
        unsigned char bits[121]; int len=0;
        while(x!=1 && len<121){int b=x&1;bits[len++]=b;x=b?(3*x+1)/2:x/2;}
        if(len<121)continue;
        double lr[NW+1]={0},lt=0;
        stats2(bits,lr,&lt);
        #pragma omp critical
        {for(int k=0;k<=NW;k++)rh[k]+=lr[k];rt+=lt;}
    }
    printf("real done: %.0f survivors\n",rt);
    long long NM=60000000;
    #pragma omp parallel for schedule(dynamic,65536)
    for(long long i=0;i<NM;i++){
        int tid=omp_get_thread_num();
        double L=29.5; unsigned char bm[121]; int lm=0;
        while(L>0 && lm<121){int b=(xr(tid)&1);bm[lm++]=b;L+=b?UP:-1.0;}
        if(lm<121)continue;
        double lr[NW+1]={0},lt=0;
        stats2(bm,lr,&lt);
        #pragma omp critical
        {for(int k=0;k<=NW;k++)mh[k]+=lr[k];mt+=lt;}
    }
    printf("\nLOW-density run-reach: k   real/iid ratios of conditional extension\n");
    printf(" k   P(ext) real   P(ext) model   ratio    reachR/reachM\n");
    for(int k=1;k<NW;k++){
        double er=rh[k]>0?rh[k+1]/rh[k]:0, em=mh[k]>0?mh[k+1]/mh[k]:0;
        printf(" %d     %.4f         %.4f        %.3f      %.3f\n",
            k,er,em,em>0?er/em:0,(rh[k]/rt)/(mh[k]/mt));
    }
    printf("\nbase rate P(W1 low): real %.4f  model %.4f\n",rh[1]/rt,mh[1]/mt);
    return 0;
}
