// THE SHUFFLE TEST — the cleanest decisive experiment of the campaign.
// real orbit bit sequences: replay original vs replay with deep-region bits
// shuffled (identical density, randomized arrangement).
// if originals die faster: ARRANGEMENT carries the endogeneity.
// if identical: endogeneity is density-profile level only.
#include <stdio.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
int main(){
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    double UP=log2(1.5);
    static double sorig[500], sshuf[500], nall;
    long long N=2500000;
    long long lo=(1LL<<29)+1;
    #pragma omp parallel for schedule(dynamic,8192)
    for(long long i=0;i<N;i++){
        int tid=omp_get_thread_num();
        unsigned long long x=lo+2*i*107+(long long)(i/1000)*2;
        unsigned char bits[130]; int len=0;
        while(x!=1 && len<130){int b=x&1;bits[len++]=b;x=b?(3*x+1)/2:x/2;}
        if(len<100)continue;
        // shuffled copy of positions 30+ (deep region only, keep controlled head intact)
        unsigned char sh[130];
        for(int j=0;j<len;j++)sh[j]=bits[j];
        for(int j=len-1;j>30;j--){
            int k=30+(int)(xr(tid)%(unsigned long long)(j-29));
            unsigned char tmp=sh[j];sh[j]=sh[k];sh[k]=tmp;
        }
        // replay both from height 29.5 — censored at len
        double Lo=29.5,Ls=29.5;
        int fo=len,fs=len;
        for(int t=0;t<len;t++){
            if(fo==len){Lo+=bits[t]?UP:-1.0;if(Lo<=0)fo=t+1;}
            if(fs==len){Ls+=sh[t]?UP:-1.0;if(Ls<=0)fs=t+1;}
        }
        double lo2[500]={0},ls2[500]={0};
        for(int T=60;T<130;T++){ if(fo>T)lo2[T]=1; if(fs>T)ls2[T]=1; }
        #pragma omp critical
        {
            for(int T=60;T<130;T++){sorig[T]+=lo2[T];sshuf[T]+=ls2[T];}
            nall++;
        }
    }
    printf("SHUFFLE TEST: survival of original-bit walks vs shuffled-bit walks (n=%.0f, len>=100)\n",nall);
    printf(" T     P_orig(τ>T)   P_shuf(τ>T)   log2(shuf/orig)  (+ means shuffled survives MORE)\n");
    for(int T=70;T<=120;T+=10){
        double po=sorig[T]/nall, ps=sshuf[T]/nall;
        printf(" %3d    %.5f      %.5f       %+.3f\n",T,po,ps,(po>0&&ps>0)?log2(ps/po):0);
    }
    return 0;
}
