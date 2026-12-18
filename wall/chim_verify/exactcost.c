// EXACT-ENUMERATION COST SURFACE — no sampling noise, weakest selection.
// full shells h=16,17,18. consecutive density-window runs vs iid model.
// cost ratios real/model as function of (h, depth, k) — the entropy scaling test.
#include <stdio.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
#define MAXT 160
int main(){
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    double UP=log2(1.5);
    int W=15; // window length
    int thr=9; // density threshold 9/15 = 0.60
    printf("exact enumeration, window=%d thr=%d/15(0.60), cost ratios real/model\n",W,thr);
    printf("shell  depth  n_orbits   k=2    k=3    k=4    k=5    k=6\n");
    for(int h=16;h<=18;h++){
        for(int D=20;D<=35;D+=5){
            int need=D+6*W; // positions D..D+90
            static double rr[8],rm[8];
            for(int k=0;k<8;k++){rr[k]=0;rm[k]=0;}
            double nr=0,nm=0;
            long long lo=(1LL<<(h-1))+1, hi=1LL<<h;
            long long N=(hi-lo)/2;
            #pragma omp parallel for schedule(dynamic,2048) reduction(+:nr,nm)
            for(long long i=0;i<N;i++){
                int tid=omp_get_thread_num();
                unsigned long long x=lo+2*i;
                unsigned char bits[MAXT]; int len=0;
                while(x!=1 && len<MAXT){int b=x&1;bits[len++]=b;x=b?(3*x+1)/2:x/2;}
                // model — same height exact
                double L=log2((double)(lo+2*i)); int lenm=0;
                unsigned char bm[MAXT];
                while(L>0 && lenm<MAXT){int b=(xr(tid)&1);bm[lenm++]=b;L+=b?UP:-1.0;}
                double lrr[8]={0},lrm[8]={0};
                if(len>=need){
                    int good=0;
                    for(int w=0;w<6;w++){
                        int c=0; for(int j=D-1+W*w;j<D-1+W*w+W;j++)c+=bits[j];
                        if(c>=thr)good++; else break;
                    }
                    lrr[good]++;
                    nr++;
                }
                if(lenm>=need){
                    int good=0;
                    for(int w=0;w<6;w++){
                        int c=0; for(int j=D-1+W*w;j<D-1+W*w+W;j++)c+=bm[j];
                        if(c>=thr)good++; else break;
                    }
                    lrm[good]++;
                    nm++;
                }
                #pragma omp critical
                for(int k=0;k<8;k++){rr[k]+=lrr[k];rm[k]+=lrm[k];}
            }
            double cr=0,cm=0,cumr[8]={0},cumm[8]={0};
            for(int k=7;k>=0;k--){cr+=rr[k];cm+=rm[k];cumr[k]=cr;cumm[k]=cm;}
            printf(" %3d   %3d   %8.0f  ",h,D,nr);
            for(int k=2;k<=6;k++){
                double ratio=(cumm[k]>0&&cumm[k]/nm>1e-9)?(cumr[k]/nr)/(cumm[k]/nm):0;
                printf(" %.3f ",ratio);
            }
            printf("\n");
        }
    }
    return 0;
}
