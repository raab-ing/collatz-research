// THE CAPTURE PROCESS: which gate kills? distribution of the last-odd value
// over the gate set G = {(4^j-1)/3}. also: the height at which the orbit
// first enters its final decade (last 10x of descent) — capture altitude.
#include <stdio.h>
#include <math.h>
#include <omp.h>
int main(){
    static double gates[40], tot;
    static double caph[60]; // height bin of the last odd value (capture point)
    long long N=40000000;
    long long base=(1LL<<29);
    #pragma omp parallel for schedule(dynamic,65536)
    for(long long i=0;i<N;i++){
        unsigned long long x=base+2*((i*2654435761ULL+723391)%(1ULL<<28))+1;
        unsigned long long v=x,lastodd=0;
        int len=0;
        while(v!=1 && len<2000){
            if(v&1)lastodd=v;
            v=(v&1)?(3*v+1)/2:v/2;
            len++;
        }
        if(v!=1||lastodd==0)continue;
        // lastodd must be a gate: (3*lastodd+1) power of 2, i.e. lastodd=(4^j-1)/3
        // find j: 3v+1 = 2^k; k = bits; j = k/2
        unsigned long long w=3*lastodd+1;
        int k=63-__builtin_clzll(w);
        // verify exact power of two
        int j=-1;
        if((w&(w-1))==0){ j=k/2; }
        double lh=log2((double)lastodd);
        #pragma omp critical
        {
            if(j>=1&&j<40)gates[j]+=1;
            int hb=(int)lh;
            if(hb>=0&&hb<60)caph[hb]+=1;
            tot+=1;
        }
    }
    printf("gate index j -> fraction of deaths (gate value (4^j-1)/3)\n");
    for(int j=1;j<20;j++){
        if(gates[j]>0){
            unsigned long long gv=((1ULL<<(2*j))-1)/3;
            printf(" j=%2d  gate=%llu   fraction %.5f\n",j,gv,gates[j]/tot);
        }
    }
    printf("\ncapture height (log2 of last odd value) distribution:\n");
    for(int b=0;b<30;b++)if(caph[b]>0)printf(" height %2d-%2d: %.5f\n",b,b+1,caph[b]/tot);
    printf("\ntotal deaths measured: %.0f\n",tot);
    return 0;
}
