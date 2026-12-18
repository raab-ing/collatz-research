// ASYMMETRY TEST: multiwin-style compounding for LOW-density windows (<=0.45)
// vs HIGH-density (>=0.55). capture hypothesis: real cascades (low) are
// ENHANCED relative to iid while inflation is SUPPRESSED.
#include <stdio.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
double UP=0.584962500721156;
#define W 20
int main(){
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    // measure: P(window k+1 is extreme | previous k consecutive windows extreme)
    // windows of W=20 consecutive bits starting at position 41, h29 seeds.
    // separate tracks: low (density<=0.45) and high (>=0.55)
    static double rlo[10],rlon[10],mlo[10],mlon[10],rhi[10],rhin[10],mhi[10],mhin[10];
    long long N=3000000;
    long long lo=(1LL<<29)+1;
    #pragma omp parallel for schedule(dynamic,8192)
    for(long long i=0;i<N;i++){
        int tid=omp_get_thread_num();
        unsigned long long x=lo+2*i*107+(long long)(i/1000)*2;
        unsigned char bits[300]; int len=0;
        while(x!=1 && len<300){int b=x&1;bits[len++]=b;x=b?(3*x+1)/2:x/2;}
        double L=29.5; unsigned char bm[300]; int lm=0;
        while(L>0 && lm<300){int b=(xr(tid)&1);bm[lm++]=b;L+=b?UP:-1.0;}
        double lrlo[10]={0},lrlon[10]={0},lmlo[10]={0},lmlon[10]={0};
        double lrhi[10]={0},lrhin[10]={0},lmhi[10]={0},lmhin[10]={0};
        for(int seq=0;seq<2;seq++){
            unsigned char*B=seq?bm:bits; int LEN=seq?lm:len;
            if(LEN<41+10*W)continue;
            // windows at positions 41,61,81,...,41+9*W — non-overlapping
            int runlo=0,runhi=0;
            for(int w=0;w<10;w++){
                int st=41+w*W,c=0;
                for(int j=st;j<st+W;j++)c+=B[j];
                double d=c/(double)W;
                int islo=d<=0.45, ishi=d>=0.55;
                // record continuation of current runs BEFORE updating
                if(runlo>0 && w>0){
                    // window w continues a low-run of length runlo (in windows) started earlier
                }
                if(islo){
                    runlo++;
                    if(seq){lmlo[runlo]+=1;}else{lrlo[runlo]+=1;}
                }else{
                    runlo=0;
                }
                if(ishi){
                    runhi++;
                    if(seq){lmhi[runhi]+=1;}else{lrhi[runhi]+=1;}
                }else{
                    runhi=0;
                }
            }
            // count base rates: total windows that are low/high at position index 0..9
            if(seq){for(int w=0;w<10;w++){int st=41+w*W,c=0;for(int j=st;j<st+W;j++)c+=B[j];double d=c/(double)W;if(d<=0.45)lmlon[0]+=1;if(d>=0.55)lmhin[0]+=1;lmlon[9]+=0;}}
        }
        #pragma omp critical
        {
            for(int k=0;k<10;k++){rlo[k]+=lrlo[k];mlo[k]+=lmlo[k];rhi[k]+=lrhi[k];mhi[k]+=lmhi[k];}
        }
    }
    // rlo[k] = total run-instances of length exactly? no: count of windows extending a run to length k
    // P(reach k)/P(reach k-1) ratio comparison real vs iid:
    printf("run-length survival in WINDOW units (W=20, positions 41+)\n");
    printf(" k   low:real/iid   high:real/iid   (raw counts low R/M, high R/M)\n");
    for(int k=1;k<9;k++){
        double rl=rlo[k],ml=mlo[k],rh=rhi[k],mh=mhi[k];
        printf(" %d    %.4f         %.4f          (%.0f/%.0f, %.0f/%.0f)\n",
            k, ml>0?rl/ml:0, mh>0?rh/mh:0, rl,ml,rh,mh);
    }
    return 0;
}
