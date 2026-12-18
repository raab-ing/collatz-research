// how do orbits die? backward-from-death density profiles, real vs flat model.
// death profile in windows of 8 bits counting backward from final step.
#include <stdio.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
#define CAP 2048
double UP=0.584962500721156;
int main(){
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    // backward windows of 8, up to 8 windows back (64 bits before death)
    static double dr[8],dn[8],dm[8],dmn[8];
    static double pureA, pureM, totA, totM;
    long long N=1500000;
    long long lo=(1LL<<29)+1;
    #pragma omp parallel for schedule(dynamic,8192)
    for(long long i=0;i<N;i++){
        int tid=omp_get_thread_num();
        unsigned long long x=lo+2*i*107+(long long)(i/1000)*2;
        unsigned char bits[CAP]; int len=0;
        while(x!=1 && len<CAP){int b=x&1;bits[len++]=b;x=b?(3*x+1)/2:x/2;}
        if(x!=1||len<70)continue; // only fully-died, long enough
        double lr[8]={0},ln[8]={0};
        for(int w=0;w<8;w++){
            int c=0; for(int j=0;j<8;j++)c+=bits[len-1-w*8-j];
            lr[w]+=c/8.0; ln[w]+=1;
        }
        int lasteven=1; for(int j=0;j<10;j++)if(bits[len-1-j]){lasteven=0;break;}
        // model death
        double L=29.5; unsigned char bm[CAP]; int lm=0;
        while(L>0 && lm<CAP){int b=(xr(tid)&1);bm[lm++]=b;L+=b?UP:-1.0;}
        double mr[8]={0},mn[8]={0};
        int lastevenm=1;
        if(L<=0 && lm>=70){
            for(int w=0;w<8;w++){
                int c=0; for(int j=0;j<8;j++)c+=bm[lm-1-w*8-j];
                mr[w]+=c/8.0; mn[w]+=1;
            }
            for(int j=0;j<10;j++)if(bm[lm-1-j]){lastevenm=0;break;}
        }
        #pragma omp critical
        {
            for(int w=0;w<8;w++){dr[w]+=lr[w];dn[w]+=ln[w];dm[w]+=mr[w];dmn[w]+=mn[w];}
            if(lasteven)pureA+=1; totA+=1;
            if(L<=0&&lm>=70){if(lastevenm)pureM+=1; totM+=1;}
        }
    }
    printf("backward window (8 bits) -> density   real     model\n");
    for(int w=0;w<8;w++){
        if(dn[w]>0&&dmn[w]>0)printf("  w-%d (steps %2d-%2d before death):  %.4f   %.4f\n",
            w+1,w*8+1,w*8+8,dr[w]/dn[w],dm[w]/dmn[w]);
    }
    printf("fraction of deaths with final 10 bits ALL EVEN (pure cascade): real %.4f  model %.4f\n",
        pureA/totA,pureM/totM);
    return 0;
}
