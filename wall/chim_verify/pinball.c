// THE PINBALL — exact absorbing analysis of the small-value graph.
// for every odd entry value v in [3, 2^20): follow the accelerated map;
// captured = reaches 1 before exceeding cap 2^20; escaped = exceeds cap.
// per entry-height bin: capture fraction, mean steps-to-capture/escape.
#include <stdio.h>
#include <math.h>
#include <omp.h>
#define CAPV (1LL<<20)
#define NB 21
int main(){
    static double capn[NB],escn[NB],tot[NB],captim[NB],esctim[NB];
    #pragma omp parallel for schedule(dynamic,4096)
    for(long long i=0;i<(CAPV/2);i++){
        unsigned long long v0=2*i+3; // odd 3..2^20+1 hmm careful overflow at edge
        if(v0>=CAPV)continue;
        int b=63-__builtin_clzll(v0);
        unsigned long long x=v0;
        int steps=0,outcome=0; // 1 captured 2 escaped
        while(steps<2000){
            x=(x&1)?(3*x+1)/2:x/2;
            steps++;
            if(x==1){outcome=1;break;}
            if(x>=CAPV){outcome=2;break;}
        }
        double lc=0,le=0,lct=0,let=0,lt=1;
        if(outcome==1){lc=1;lct=steps;}
        else if(outcome==2){le=1;let=steps;}
        #pragma omp critical
        {capn[b]+=lc;escn[b]+=le;tot[b]+=lt;captim[b]+=lct;esctim[b]+=let;}
    }
    printf("pinball analysis: capture/escape per entry-height bin (cap=2^20)\n");
    printf(" bin   P(capture)  mean-t-cap  mean-t-esc   entries\n");
    for(int b=2;b<NB;b++){
        if(tot[b]>0)
            printf(" %2d     %.4f      %6.1f      %6.1f     %.0f\n",
                b,capn[b]/tot[b],capn[b]>0?captim[b]/capn[b]:0,escn[b]>0?esctim[b]/escn[b]:0,tot[b]);
    }
    return 0;
}
