// THE CLEAN INSTRUMENT: h45 seeds, windows at positions 46..126 (5x16 bits).
// starting height 45, drift -0.2/step: mean height ~19 at position 130 —
// death essentially impossible. NO selection conditioning. measure raw
// inflation/deflation run structure real vs iid. decisive for compounding.
#include <stdio.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
double UP=0.584962500721156;
#define NW 5
#define WW 16
static inline void runs(unsigned char*b,int*hirun,int*lorun){
    int hr=0,lr=0;
    for(int w=0;w<NW;w++){
        int st=46+w*WW,c=0;
        for(int j=st;j<st+WW;j++)c+=b[j];
        if(c>=9)hr++;else if(w==hr)hr=-100; // stop counting after first failure
    }
    // simpler: maximal consecutive run from W1
    int h=0,l=0;
    for(int w=0;w<NW;w++){
        int st=46+w*WW,c=0;
        for(int j=st;j<st+WW;j++)c+=b[j];
        if(c>=9&&h==w)h++;
        if(c<=7&&l==w)l++;
    }
    *hirun=h;*lorun=l;
}
int main(){
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    static double rhi[NW+1],rlo[NW+1],mhi[NW+1],mlo[NW+1],rt,mt,diedr,diedm;
    long long N=60000000;
    #pragma omp parallel for schedule(dynamic,65536)
    for(long long i=0;i<N;i++){
        int tid=omp_get_thread_num();
        // random odd seed in [2^45,2^46)
        unsigned long long x=(1ULL<<45)+(xr(tid)%(1ULL<<45));
        x|=1;
        unsigned long long v=x;
        unsigned char bits[126]; int len=0;
        while(v!=1 && len<126){int b=v&1;bits[len++]=b;v=b?(3*v+1)/2:v/2;}
        int dead=(len<126);
        if(!dead){
            int h,l; runs(bits,&h,&l);
            #pragma omp critical
            {rhi[h]+=1;rlo[l]+=1;rt+=1;}
        }else{
            #pragma omp critical
            diedr+=1;
        }
        // iid model
        double L=45.5; unsigned char bm[126]; int lm=0;
        while(L>0 && lm<126){int b=(xr(tid)&1);bm[lm++]=b;L+=b?UP:-1.0;}
        if(lm>=126){
            int h,l; runs(bm,&h,&l);
            #pragma omp critical
            {mhi[h]+=1;mlo[l]+=1;mt+=1;}
        }else{
            #pragma omp critical
            diedm+=1;
        }
    }
    printf("death rate during measurement: real %.6f  model %.6f (should be ~0)\n\n",
        diedr/(diedr+rt),diedm/(diedm+mt));
    printf("max consecutive INFLATION run from W1 (fraction reaching length k):\n");
    printf(" len   real      model     ratio\n");
    double cr=0,cm=0;
    for(int k=NW;k>=1;k--){
        double fr=0,fm=0;
        for(int j=k;j<=NW;j++){fr+=rhi[j];fm+=mhi[j];}
        fr/=rt;fm/=mt;
        printf("  %d    %.5f   %.5f   %.3f\n",k,fr,fm,fm>0?fr/fm:0);
    }
    printf("\nmax consecutive LOW-DENSITY run from W1:\n");
    for(int k=NW;k>=1;k--){
        double fr=0,fm=0;
        for(int j=k;j<=NW;j++){fr+=rlo[j];fm+=mlo[j];}
        fr/=rt;fm/=mt;
        printf("  %d    %.5f   %.5f   %.3f\n",k,fr,fm,fm>0?fr/fm:0);
    }
    return 0;
}
