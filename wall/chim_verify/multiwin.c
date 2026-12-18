// THE COMPOUNDING MEASUREMENT: k-consecutive-window high-density states.
// for windows of length 20 starting at depth 41: how does the frequency of
// k consecutive windows each beating density threshold decay in k, real vs iid?
// the per-window cost ratio as a function of depth — the C(T) embryo.
#include <stdio.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
#define MAXT 200
int main(){
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    double UP=log2(1.5);
    // threshold: window odd-density >= 0.55 (11/20)
    // count runs of consecutive good windows starting at window index 0 (pos 41-60)
    static double runlen_r[9], runlen_m[9], nr, nm;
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
        double lrr[9]={0},lrm[9]={0}; double lnr=0,lnm=0;
        // windows at positions [41+20w, 41+20w+19], w=0..7 — need len up to 41+160
        if(len>=180){
            int good=0;
            for(int w=0;w<8;w++){
                int c=0; for(int j=40+20*w;j<60+20*w;j++)c+=bits[j];
                if(c>=11)good++; else break;
            }
            lrr[good]++; lnr++;
        }
        if(lenm>=180){
            int good=0;
            for(int w=0;w<8;w++){
                int c=0; for(int j=40+20*w;j<60+20*w;j++)c+=bm[j];
                if(c>=11)good++; else break;
            }
            lrm[good]++; lnm++;
        }
        #pragma omp critical
        {
            for(int w=0;w<9;w++){runlen_r[w]+=lrr[w];runlen_m[w]+=lrm[w];}
            nr+=lnr;nm+=lnm;
        }
    }
    printf("consecutive density>=0.55 windows from depth 41: run-length distribution\n");
    printf(" k     P_real(run>=k)   P_model(run>=k)   ratio real/model   per-window cost ratio\n");
    double cr=0,cm=0;
    double cumr[9]={0},cumm[9]={0};
    for(int k=8;k>=0;k--){cr+=runlen_r[k];cm+=runlen_m[k];cumr[k]=cr;cumm[k]=cm;}
    for(int k=0;k<=8;k++){
        double pr=cumr[k]/nr, pm=cumm[k]/nm;
        printf(" %d     %.6e      %.6e       %.4f           %s\n",k,pr,pm,pm>0?pr/pm:0,
            k>=2?"see compounding":"");
    }
    printf("\nnormalized: single-window pass rates real %.4f model %.4f\n",cumr[1]/nr/(cumr[0]/nr)*1.0,cumm[1]/nm);
    printf("per-window decay factor (ratio of successive run probabilities):\n");
    printf(" k    real    model   spread (real/model per-step cost multiplier)\n");
    for(int k=1;k<8;k++){
        double dr=cumr[k+1]/cumr[k], dm=cumm[k+1]/cumm[k];
        printf(" %d   %.4f  %.4f   %.4f\n",k,dr,dm,dm>0?dr/dm:0);
    }
    return 0;
}
