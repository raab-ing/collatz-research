// MECHANISM MICRO-TEST: after a run of k consecutive odd bits at position p,
// what is the continuation density in real orbits vs iid (positions 20-60)?
// the residue-consumption hypothesis: real continuations suppressed after long runs.
#include <stdio.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
#define MAXT 130
int main(){
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    double UP=log2(1.5);
    // for each position 20-60, find maximal backward odd-run length k,
    // record continuation density over next 10 bits. bucket by k.
    static double cr[12],cn[12],cm[12],cmn[12];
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
        double lcr[12]={0},lcn[12]={0},lcm[12]={0},lcmn[12]={0};
        for(int p=20;p<60 && p+10<len && p+10<lenm;p++){
            // backward odd-run ending at p-1
            int k=0; while(k<=p && k<11 && bits[p-1-k])k++;
            if(k>10)k=10;
            int cc=0; for(int j=p;j<p+10;j++)cc+=bits[j];
            lcr[k]+=cc; lcn[k]++;
            int km=0; while(km<=p && km<11 && bm[p-1-km])km++;
            if(km>10)km=10;
            int cm2=0; for(int j=p;j<p+10;j++)cm2+=bm[j];
            lcm[km]+=cm2; lcmn[km]++;
        }
        #pragma omp critical
        for(int k=0;k<12;k++){cr[k]+=lcr[k];cn[k]+=lcn[k];cm[k]+=lcm[k];cmn[k]+=lcmn[k];}
    }
    printf("backward odd-run length k -> continuation density next 10 bits\n");
    printf(" k     real-cont    iid-cont    diff      ratio    (n-real, n-iid in e6)\n");
    for(int k=0;k<=10;k++){
        if(cn[k]>1e4 && cmn[k]>1e4){
            double dr=cr[k]/cn[k]/10.0, dm=cm[k]/cmn[k]/10.0;
            printf(" %2d     %.4f      %.4f     %+.4f    %.4f     (%.1f, %.1f)\n",
                k,dr,dm,dr-dm,dm>0?dr/dm:0,cn[k]/1e6,cmn[k]/1e6);
        }
    }
    return 0;
}
