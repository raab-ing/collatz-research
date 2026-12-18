// DECISIVE RATIO-WALL TEST: same as ratiowall but model dies at height 12
// (capture-zone boundary, matching real death difficulty). if real inflation
// excess vanishes vs the H12 null — pure selection. if it persists — the wall.
#include <stdio.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
double UP=0.584962500721156;
#define NWPOS 4
int WP[NWPOS]={20,36,52,68};
int main(){
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    static double rm[NWPOS],ri[NWPOS],rn[NWPOS];
    static double mm[NWPOS],mi[NWPOS],mn[NWPOS];
    long long base=(1LL<<18);
    #pragma omp parallel for schedule(dynamic,4096)
    for(long long i=0;i<(1LL<<17);i++){
        unsigned long long x=base+2*i+1;
        unsigned char bits[84]; int len=0;
        while(x!=1 && len<84){int b=x&1;bits[len++]=b;x=b?(3*x+1)/2:x/2;}
        double lrm[NWPOS]={0},lri[NWPOS]={0},lrn[NWPOS]={0};
        for(int w=0;w<NWPOS;w++){
            if(len<WP[w]+16)continue;
            int c=0; for(int j=WP[w];j<WP[w]+16;j++)c+=bits[j];
            lrm[w]+=c/16.0; lri[w]+=(c>=11); lrn[w]+=1;
        }
        #pragma omp critical
        for(int w=0;w<NWPOS;w++){rm[w]+=lrm[w];ri[w]+=lri[w];rn[w]+=lrn[w];}
    }
    printf("real exact done\n");
    long long NM=100000000;
    #pragma omp parallel for schedule(dynamic,65536)
    for(long long i=0;i<NM;i++){
        int tid=omp_get_thread_num();
        double L=18.5; unsigned char bm[84]; int lm=0;
        while(L>12.0 && lm<84){int b=(xr(tid)&1);bm[lm++]=b;L+=b?UP:-1.0;}  // capture-zone boundary
        double lmm[NWPOS]={0},lmi[NWPOS]={0},lmn[NWPOS]={0};
        for(int w=0;w<NWPOS;w++){
            if(lm<WP[w]+16)continue;
            int c=0; for(int j=WP[w];j<WP[w]+16;j++)c+=bm[j];
            lmm[w]+=c/16.0; lmi[w]+=(c>=11); lmn[w]+=1;
        }
        #pragma omp critical
        for(int w=0;w<NWPOS;w++){mm[w]+=lmm[w];mi[w]+=lmi[w];mn[w]+=lmn[w];}
    }
    printf("pos(ratio)  meanD-real  meanD-H12   diff      Pinfl-real  Pinfl-H12  ratio    covR    covM\n");
    for(int w=0;w<NWPOS;w++){
        double mr=rm[w]/rn[w],mmo=mm[w]/mn[w];
        double pir=ri[w]/rn[w],pim=mi[w]/mn[w];
        printf(" %2d(%.1f)     %.4f      %.4f     %+.4f     %.5f     %.5f    %.3f    %.2e  %.2e\n",
            WP[w],WP[w]/18.0,mr,mmo,mr-mmo,pir,pim,pim>0?pir/pim:0,rn[w]/131072.0,mn[w]/1e8);
    }
    return 0;
}
