// ENTROPY-HEIGHT DECOUPLING EXPERIMENT
// real bit sequences from h=19 seeds vs h=29 seeds (different entropy budgets),
// replayed in idealized walks from the SAME starting heights.
// if endogeneity is entropy-controlled: h=19 sequences die faster even at matched height.
// if purely height-driven: no difference between sources.
#include <stdio.h>
#include <math.h>
#include <omp.h>
#define MAXLEN 2048
int main(){
    double UP=log2(1.5);
    // harvest long bit sequences: 200k seeds per shell, keep len>=300
    static unsigned char seq19[200000][640], seq29[200000][640];
    static int len19[200000], len29[200000];
    int n19=0,n29=0;
    printf("harvesting sequences...\n");
    for(long long seed=(1LL<<19)+1; seed<(1LL<<20) && n19<200000; seed+=2){
        unsigned long long x=seed; int len=0;
        while(x!=1 && len<639){ int b=x&1; seq19[n19][len++]=b; x=b?(3*x+1)/2:x/2; }
        if(len>=300){len19[n19]=len;n19++;}
    }
    // h=29: sample spread
    for(long long i=0; i<(1LL<<22) && n29<200000; i++){
        unsigned long long x=(1LL<<29)+1+2*i*37;
        int len=0;
        while(x!=1 && len<639){ int b=x&1; seq29[n29][len++]=b; x=b?(3*x+1)/2:x/2; }
        if(len>=300){len29[n29]=len;n29++;}
    }
    printf("harvested %d (h19) and %d (h29) sequences len>=300\n",n19,n29);
    // replay from fixed heights — walk uses sequence bits cyclically NEVER —
    // censored at exhaustion: count survival only while bits last,
    // then the key stat: distribution of first-passage within bit-window
    double heights[]={15.0,20.0,25.0};
    for(int hi=0;hi<3;hi++){
        double H=heights[hi];
        printf("\n=== starting height %.0f ===\n",H);
        printf(" T     P19(τ>T)    P29(τ>T)    ratio-log2 (+ means 29 survives more)\n");
        static int surv19[500],surv29[500],tot19,tot29;
        for(int T=0;T<500;T++){surv19[T]=0;surv29[T]=0;}
        tot19=tot29=0;
        #pragma omp parallel for schedule(dynamic,1024) reduction(+:tot19)
        for(int i=0;i<n19;i++){
            double L=H; int t=0;
            int died=0;
            while(t<len19[i] && t<490){
                L += seq19[i][t]?UP:-1.0;
                t++;
                if(L<=0){died=1;break;}
            }
            tot19++;
            if(!died){
                // survived the whole bit window — count as survivor at all T<=len
                #pragma omp critical
                for(int T=50;T<490 && T<=t;T+=25)surv19[T]++;
            } else {
                #pragma omp critical
                for(int T=50;T<490 && T<t;T+=25)surv19[T]++;
            }
        }
        #pragma omp parallel for schedule(dynamic,1024) reduction(+:tot29)
        for(int i=0;i<n29;i++){
            double L=H; int t=0;
            int died=0;
            while(t<len29[i] && t<490){
                L += seq29[i][t]?UP:-1.0;
                t++;
                if(L<=0){died=1;break;}
            }
            tot29++;
            #pragma omp critical
            for(int T=50;T<490 && T<t;T+=25)surv29[T]++;
        }
        for(int T=100;T<=400;T+=50){
            double p19=(double)surv19[T]/tot19, p29=(double)surv29[T]/tot29;
            printf(" %3d   %.4f     %.4f     %+.3f\n",T,p19,p29,(p19>0&&p29>0)?log2(p29/p19):0);
        }
    }
    return 0;
}
