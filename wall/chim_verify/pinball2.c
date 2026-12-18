// PINBALL V2: capture probability per parity per bin — ALL values not just odd.
// even entries penetrate deeper before their first odd value.
#include <stdio.h>
#include <math.h>
#include <omp.h>
#define CAPV (1LL<<20)
int main(){
    static double capn[2],tot[2],captim[2];
    // entries = all values in bin 19 [2^19,2^20), split by parity
    #pragma omp parallel for schedule(dynamic,4096)
    for(long long v0=(1LL<<19);v0<(1LL<<20);v0++){
        int p=v0&1;
        unsigned long long x=v0;
        int steps=0,outcome=0;
        while(steps<2000){
            x=(x&1)?(3*x+1)/2:x/2;
            steps++;
            if(x==1){outcome=1;break;}
            if(x>=CAPV){outcome=2;break;}
        }
        double lc=(outcome==1),lct=(outcome==1)?steps:0;
        #pragma omp critical
        {capn[p]+=lc;tot[p]+=1;captim[p]+=lct;}
    }
    printf("bin-19 entries: capture probability by parity\n");
    printf(" odd entries:  %.4f   (mean t-cap %.1f)\n",capn[1]/tot[1],capn[1]>0?captim[1]/capn[1]:0);
    printf(" even entries: %.4f   (mean t-cap %.1f)\n",capn[0]/tot[0],capn[0]>0?captim[0]/capn[0]:0);
    printf(" combined:     %.4f\n",(capn[0]+capn[1])/(tot[0]+tot[1]));
    return 0;
}
