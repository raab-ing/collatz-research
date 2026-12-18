// THE ENTROPY-RATIO WALL TEST: exact enumeration h18 seeds.
// windows of 16 bits at positions 20,36,52,68 — ratios 1.1,2.0,2.9,3.8.
// measure inflation-persistence structure per window real vs matched iid.
// if bit-perfection breaks at ratio>2.7, ratios diverge with position.
#include <stdio.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
double UP=0.584962500721156;
// per window-position: distribution of odd-count in window, plus density variance
#define NWPOS 4
int WP[NWPOS]={20,36,52,68};
int main(){
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    // moments: mean density, variance, P(>=11/16 inflated), per window, real/model
    static double rm[NWPOS],rv[NWPOS],ri[NWPOS],rn[NWPOS];
    static double mm[NWPOS],mv[NWPOS],mi[NWPOS],mn[NWPOS];
    long long base=(1LL<<18);
    #pragma omp parallel for schedule(dynamic,4096)
    for(long long i=0;i<(1LL<<17);i++){
        unsigned long long x=base+2*i+1;
        unsigned char bits[84]; int len=0;
        while(x!=1 && len<84){int b=x&1;bits[len++]=b;x=b?(3*x+1)/2:x/2;}
        double lrm[NWPOS]={0},lrv[NWPOS]={0},lri[NWPOS]={0},lrn[NWPOS]={0};
        for(int w=0;w<NWPOS;w++){
            if(len<WP[w]+16)continue;
            int c=0; for(int j=WP[w];j<WP[w]+16;j++)c+=bits[j];
            double d=c/16.0;
            lrm[w]+=d; lrv[w]+=d*d; lri[w]+=(c>=11); lrn[w]+=1;
        }
        #pragma omp critical
        for(int w=0;w<NWPOS;w++){rm[w]+=lrm[w];rv[w]+=lrv[w];ri[w]+=lri[w];rn[w]+=lrn[w];}
    }
    printf("real exact done\n");
    long long NM=60000000;
    #pragma omp parallel for schedule(dynamic,65536)
    for(long long i=0;i<NM;i++){
        int tid=omp_get_thread_num();
        double L=18.5; unsigned char bm[84]; int lm=0;
        while(L>0 && lm<84){int b=(xr(tid)&1);bm[lm++]=b;L+=b?UP:-1.0;}
        double lmm[NWPOS]={0},lmv[NWPOS]={0},lmi[NWPOS]={0},lmn[NWPOS]={0};
        for(int w=0;w<NWPOS;w++){
            if(lm<WP[w]+16)continue;
            int c=0; for(int j=WP[w];j<WP[w]+16;j++)c+=bm[j];
            double d=c/16.0;
            lmm[w]+=d; lmv[w]+=d*d; lmi[w]+=(c>=11); lmn[w]+=1;
        }
        #pragma omp critical
        for(int w=0;w<NWPOS;w++){mm[w]+=lmm[w];mv[w]+=lmv[w];mi[w]+=lmi[w];mn[w]+=lmn[w];}
    }
    printf("pos(ratio)   meanD-real  meanD-iid   var-real/16  var-iid/16  P(infl)R   P(infl)M   ratio\n");
    for(int w=0;w<NWPOS;w++){
        double mr=rm[w]/rn[w],vr=(rv[w]/rn[w]-mr*mr)*16;
        double mmo=mm[w]/mn[w],vo=(mv[w]/mn[w]-mmo*mmo)*16;
        double pir=ri[w]/rn[w],pim=mi[w]/mn[w];
        printf(" %2d(%.1f)     %.4f      %.4f      %.4f       %.4f       %.5f    %.5f    %.3f  (covR %.2e covM %.2e)\n",
            WP[w],WP[w]/18.0,mr,mmo,vr,vo,pir,pim,pim>0?pir/pim:0,rn[w]/131072.0,mn[w]/60000000.0);
    }
    return 0;
}
