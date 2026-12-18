// scale-dependence test: density variance ratio real/model across window lengths.
// if the ratio DROPS with length, arithmetic constraint compounds with scale — mechanism.
#include <stdio.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
#define MAXT 200
int main(){
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    double UP=log2(1.5);
    // windows of lengths 20,40,60 starting at depth 41 — measure variance ratio of odd-count
    int WL[3]={20,40,60};
    static double s_r[3],s2_r[3],n_r[3], s_m[3],s2_m[3],n_m[3];
    // also higher percentiles of density deviation
    long long N=3000000;
    long long lo=(1LL<<29)+1;
    #pragma omp parallel for schedule(dynamic,8192)
    for(long long i=0;i<N;i++){
        int tid=omp_get_thread_num();
        unsigned long long x=lo+2*i*107+(long long)(i/1000)*2;
        unsigned char bits[MAXT]; int len=0;
        while(x!=1 && len<MAXT){int b=x&1;bits[len++]=b;x=b?(3*x+1)/2:x/2;}
        double L=29.5; int lenm=0;
        unsigned char bm[MAXT];
        while(L>0 && lenm<MAXT){int b=(xr(tid)&1);bm[lenm++]=b;L+=b?UP:-1.0;}
        double lsr[3]={0},ls2r[3]={0},lnr[3]={0},lsm[3]={0},ls2m[3]={0},lnm[3]={0};
        for(int w=0;w<3;w++){
            int wl=WL[w];
            if(len>=41+wl){
                int c=0; for(int j=40;j<40+wl;j++)c+=bits[j];
                lsr[w]+=c;ls2r[w]+=c*c;lnr[w]++;
            }
            if(lenm>=41+wl){
                int c=0; for(int j=40;j<40+wl;j++)c+=bm[j];
                lsm[w]+=c;ls2m[w]+=c*c;lnm[w]++;
            }
        }
        #pragma omp critical
        for(int w=0;w<3;w++){
            s_r[w]+=lsr[w];s2_r[w]+=ls2r[w];n_r[w]+=lnr[w];
            s_m[w]+=lsm[w];s2_m[w]+=ls2m[w];n_m[w]+=lnm[w];
        }
    }
    printf("window  real-var    model-var   ratio    binomial-var   ratio-of-ratios-vs-binomial\n");
    for(int w=0;w<3;w++){
        double mr=s_r[w]/n_r[w], mm=s_m[w]/n_m[w];
        double vr=s2_r[w]/n_r[w]-mr*mr, vm=s2_m[w]/n_m[w]-mm*mm;
        printf(" %3d    %.4f     %.4f    %.4f    %.1f           real %.4f  model %.4f\n",
            WL[w],vr,vm,vr/vm,(double)WL[w]/4,vr/(WL[w]/4.0),vm/(WL[w]/4.0));
    }
    printf("\n(mean odd-counts, real: ");
    for(int w=0;w<3;w++)printf("%.3f ",s_r[w]/n_r[w]/WL[w]);
    printf(" model: ");
    for(int w=0;w<3;w++)printf("%.3f ",s_m[w]/n_m[w]/WL[w]);
    printf(")\n");
    return 0;
}
