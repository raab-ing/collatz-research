// THE ISOLATION TEST: extract real orbit bit sequences, replay them in the
// idealized walk frame (exact +0.585/-1 steps), compare lifetimes vs iid.
// separates sequence structure from arithmetic step-size/death mechanics.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
#define MAXT 20000
static int cmpd(const void*a,const void*b){return (*(double*)a>*(double*)b)?1:-1;}
int main(){
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    double UP=log2(1.5);
    long long lo=(1LL<<19)+1, hi=1LL<<20;
    long long N=(hi-lo)/2;
    double* rl=malloc(N*sizeof(double));   // real arithmetic lifetime
    double* pl=malloc(N*sizeof(double));   // replayed-bits idealized lifetime
    double* ml=malloc(N*sizeof(double));   // iid idealized lifetime
    unsigned char* bitbuf=malloc(N*512);
    #pragma omp parallel for schedule(dynamic,2048)
    for(long long i=0;i<N;i++){
        int tid=omp_get_thread_num();
        unsigned long long x=lo+2*i;
        double h=log2((double)x);
        // real orbit + extract bits
        unsigned char* bits=bitbuf+i*512;
        int len=0; long long t=0;
        while(x!=1 && t<20000){
            int b=x&1; if(len<512)bits[len++]=b;
            x=b?(3*x+1)/2:x/2; t++;
        }
        rl[i]=t;
        // replay in idealized frame: walk with these bits, then iid continuation after exhaustion
        double L=h; long long tp=0; int pos=0;
        while(L>0 && tp<20000){
            int b;
            if(pos<len)b=bits[pos++];
            else b=(xr(tid)&1);
            L += b?UP:-1.0; tp++;
        }
        pl[i]=tp;
        // pure iid
        L=h; long long tm=0;
        while(L>0 && tm<20000){ L += (xr(tid)&1)?UP:-1.0; tm++; }
        ml[i]=tm;
    }
    qsort(rl,N,sizeof(double),cmpd);
    qsort(pl,N,sizeof(double),cmpd);
    qsort(ml,N,sizeof(double),cmpd);
    printf("quantile   real-arith   replayed-bits   iid-model   replay/iid ratio\n");
    double qs[]={0.5,0.9,0.99,0.999,0.9999,1.0};
    for(int j=0;j<6;j++){
        long long idx=(long long)(qs[j]*(N-1));
        printf(" %.4f    %7.0f    %8.0f    %8.0f      %.3f\n",qs[j],rl[idx],pl[idx],ml[idx],pl[idx]/ml[idx]);
    }
    printf("\n T     P(τreplay>T)/P(τiid>T) log2 — sequence-structure endogeneity isolated\n");
    for(int T=150;T<=325;T+=25){
        long long cp=0,cm=0;
        for(long long i=0;i<N;i++){if(pl[i]>T)cp++;if(ml[i]>T)cm++;}
        if(cp&&cm)printf(" %3d   %+.3f\n",T,log2((double)cm/cp));
        else printf(" %3d   (censored)\n",T);
    }
    return 0;
}
