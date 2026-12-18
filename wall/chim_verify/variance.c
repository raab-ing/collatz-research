// the variance test: density fluctuations of windows in real orbits vs iid model.
// if real variance is SMALLER than binomial, arithmetic self-corrects density —
// diffuse anti-correlation invisible pairwise but O(1) in aggregate — the mechanism.
#include <stdio.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
#define MAXT 130
int main(){
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    double UP=log2(1.5);
    // window length 20, positions 41-60 and 61-80 (deep, beyond control of 29-30 bit seeds)
    // measure distribution of odd-counts in windows of length 20 at depth
    static double oc_real[21], oc_mod[21], nreal, nmod;
    long long N=3000000;
    long long lo=(1LL<<29)+1;
    #pragma omp parallel for schedule(dynamic,8192)
    for(long long i=0;i<N;i++){
        int tid=omp_get_thread_num();
        // real orbit
        unsigned long long x=lo+2*i*107+(long long)(i/1000)*2;
        unsigned char bits[MAXT]; int len=0;
        while(x!=1 && len<MAXT){int b=x&1;bits[len++]=b;x=b?(3*x+1)/2:x/2;}
        double lr[21]={0},nr=0;
        if(len>=80){
            int c=0; for(int j=40;j<60;j++)c+=bits[j];
            lr[c]++; nr++;
        }
        // model orbit — quenched random bits with same death rule
        double L=29.5; int lenm=0;
        unsigned char bm[MAXT];
        while(L>0 && lenm<MAXT){int b=(xr(tid)&1);bm[lenm++]=b;L+=b?UP:-1.0;}
        double lm[21]={0},nm=0;
        if(lenm>=80){
            int c=0; for(int j=40;j<60;j++)c+=bm[j];
            lm[c]++; nm++;
        }
        #pragma omp critical
        {
            for(int c=0;c<=20;c++){oc_real[c]+=lr[c];oc_mod[c]+=lm[c];}
            nreal+=nr;nmod+=nm;
        }
    }
    double mr=0,m2r=0,mm=0,m2m=0;
    for(int c=0;c<=20;c++){
        double fr=oc_real[c]/nreal, fm=oc_mod[c]/nmod;
        mr+=c*fr; m2r+=c*c*fr; mm+=c*fm; m2m+=c*c*fm;
    }
    double vr=m2r-mr*mr, vm=m2m-mm*mm;
    printf("window-length-20 odd-count statistics at depth 41-60:\n");
    printf("  real: mean %.4f  variance %.4f   (binomial null: mean 10, var 5.0)\n",mr,vr);
    printf("  model: mean %.4f  variance %.4f\n",mm,vm);
    printf("  variance ratio real/model = %.4f\n",vr/vm);
    printf("  (ratio < 1 = arithmetic self-correction of density — the anti-persistence mechanism)\n");
    printf("\n count distribution (real vs model):\n");
    for(int c=4;c<=16;c++)printf("  c=%2d   real %.5f   model %.5f   ratio %.3f\n",c,oc_real[c]/nreal,oc_mod[c]/nmod,(oc_real[c]/nreal)/(oc_mod[c]/nmod));
    return 0;
}
