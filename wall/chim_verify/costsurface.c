// THE COST SURFACE: per-window compounding cost as function of depth and threshold,
// for h=29 vs h=24 seeds. THE decisive comparisons:
//  - depth-dependence at fixed h: progressive exhaustion vs constant constraint
//  - h-dependence at fixed depth: entropy budget (cost depends on h) vs
//    intrinsic arithmetic (cost independent of h)
#include <stdio.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
#define MAXT 260
// measure: run-length distributions of consecutive windows beating threshold,
// starting at depth D, windows of 20, threshold count thr/20
static void measure(long long lox, double h0, int D, int thr, double* out, double* outm, double* pnr, double* pnm){
    static double runlen_r[9], runlen_m[9];
    for(int w=0;w<9;w++){runlen_r[w]=0;runlen_m[w]=0;}
    double nr=0,nm=0;
    double UP=log2(1.5);
    int need=D+20+160; // depth + 8 windows of 20 beyond
    long long N=1500000;
    #pragma omp parallel for schedule(dynamic,8192) reduction(+:nr,nm)
    for(long long i=0;i<N;i++){
        int tid=omp_get_thread_num();
        unsigned long long x=lox+2*i*107+(long long)(i/1000)*2;
        unsigned char bits[MAXT]; int len=0;
        while(x!=1 && len<MAXT){int b=x&1;bits[len++]=b;x=b?(3*x+1)/2:x/2;}
        double L=h0; int lenm=0;
        unsigned char bm[MAXT];
        while(L>0 && lenm<MAXT){int b=(xr(tid)&1);bm[lenm++]=b;L+=b?UP:-1.0;}
        double lrr[9]={0},lrm[9]={0};
        if(len>=need){
            int good=0;
            for(int w=0;w<8;w++){
                int c=0; for(int j=D-1+20*w;j<D-1+20*w+20;j++)c+=bits[j];
                if(c>=thr)good++; else break;
            }
            lrr[good]++; nr++;
        }
        if(lenm>=need){
            int good=0;
            for(int w=0;w<8;w++){
                int c=0; for(int j=D-1+20*w;j<D-1+20*w+20;j++)c+=bm[j];
                if(c>=thr)good++; else break;
            }
            lrm[good]++; nm++;
        }
        #pragma omp critical
        for(int w=0;w<9;w++){runlen_r[w]+=lrr[w];runlen_m[w]+=lrm[w];}
    }
    double cr=0,cm=0;
    for(int k=8;k>=0;k--){cr+=runlen_r[k];cm+=runlen_m[k];out[k]=cr;outm[k]=cm;}
    *pnr=nr;*pnm=nm;
}
int main(){
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    double r29[9],m29[9],r24[9],m24[9],nr,nm,nr2,nm2;
    printf("=== THRESHOLD 0.55 (11/20), depth scan, h=29 seeds ===\n");
    printf("depth   k=2    k=4    k=6    k=8   (cumulative real/model ratios)\n");
    int depths[]={41,81,121};
    for(int dd=0;dd<3;dd++){
        measure((1LL<<29)+1,29.5,depths[dd],11,r29,m29,&nr,&nm);
        printf("%4d   %.3f  %.3f  %.3f  %.3f   (n=%.0f)\n",depths[dd],
            m29[2]>0?(r29[2]/nr)/(m29[2]/nm):0,
            m29[4]>0?(r29[4]/nr)/(m29[4]/nm):0,
            m29[6]>0?(r29[6]/nr)/(m29[6]/nm):0,
            m29[8]>0?(r29[8]/nr)/(m29[8]/nm):0,nr);
    }
    printf("\n=== DEPTH 41, threshold scan, h=29 ===\n");
    printf("thr     k=2    k=4    k=6    k=8\n");
    int thrs[]={11,12,13};
    for(int tt=0;tt<3;tt++){
        measure((1LL<<29)+1,29.5,41,thrs[tt],r29,m29,&nr,&nm);
        printf("%4d   %.3f  %.3f  %.3f  %.3f\n",thrs[tt],
            m29[2]>0?(r29[2]/nr)/(m29[2]/nm):0,
            m29[4]>0?(r29[4]/nr)/(m29[4]/nm):0,
            m29[6]>0?(r29[6]/nr)/(m29[6]/nm):0,
            m29[8]>0?(r29[8]/nr)/(m29[8]/nm):0);
    }
    printf("\n=== ENTROPY TEST: depth 41, thr 0.55, h=24 vs h=29 seeds ===\n");
    measure((1LL<<24)+1,24.5,41,11,r24,m24,&nr,&nm);
    measure((1LL<<29)+1,29.5,41,11,r29,m29,&nr2,&nm2);
    printf("h     k=2    k=4    k=6    k=8   (real/model ratios)\n");
    printf(" 24   %.3f  %.3f  %.3f  %.3f\n",
        m24[2]>0?(r24[2]/nr)/(m24[2]/nm):0,
        m24[4]>0?(r24[4]/nr)/(m24[4]/nm):0,
        m24[6]>0?(r24[6]/nr)/(m24[6]/nm):0,
        m24[8]>0?(r24[8]/nr)/(m24[8]/nm):0);
    printf(" 29   %.3f  %.3f  %.3f  %.3f\n",
        m29[2]>0?(r29[2]/nr2)/(m29[2]/nm2):0,
        m29[4]>0?(r29[4]/nr2)/(m29[4]/nm2):0,
        m29[6]>0?(r29[6]/nr2)/(m29[6]/nm2):0,
        m29[8]>0?(r29[8]/nr2)/(m29[8]/nm2):0);
    return 0;
}
