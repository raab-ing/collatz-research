// run-length distributions in uncontrolled region (positions 30-90), h29 seeds.
// even-runs (down-cascades) and odd-runs (inflation episodes), real vs iid null.
#include <stdio.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
double UP=0.584962500721156;
int main(){
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    // counts of maximal runs by length, positions window [30,90)
    static double er[20],or_[20],ern[20],orn[20]; // real-even, real-odd, model-even, model-odd
    static double ert,ort,ernt,ornt;
    long long N=3000000;
    long long lo=(1LL<<29)+1;
    #pragma omp parallel for schedule(dynamic,8192)
    for(long long i=0;i<N;i++){
        int tid=omp_get_thread_num();
        unsigned long long x=lo+2*i*107+(long long)(i/1000)*2;
        unsigned char bits[130]; int len=0;
        while(x!=1 && len<130){int b=x&1;bits[len++]=b;x=b?(3*x+1)/2:x/2;}
        double L=29.5; unsigned char bm[130]; int lm=0;
        while(L>0 && lm<130){int b=(xr(tid)&1);bm[lm++]=b;L+=b?UP:-1.0;}
        double ler[20]={0},lor[20]={0},lern[20]={0},lorn[20]={0},lert=0,lort=0,lernt=0,lornt=0;
        // count maximal runs intersecting [30,90): scan positions 30..89, extend runs
        for(int seq=0;seq<2;seq++){
            unsigned char*B=seq?bm:bits; int LEN=seq?lm:len;
            if(LEN<92)continue;
            int p=30;
            while(p<90){
                int v=B[p]; int rl=1;
                while(p+rl<90 && B[p+rl]==v)rl++;
                // note: run may extend before 30 — left-truncated; treat same both ensembles
                int c=rl<19?rl:19;
                if(seq){if(v)lorn[c]+=1;else lern[c]+=1;}
                else{if(v)lor[c]+=1;else ler[c]+=1;}
                if(seq){if(v)lornt+=1;else lernt+=1;}
                else{if(v)lort+=1;else lert+=1;}
                p+=rl;
            }
        }
        #pragma omp critical
        {
            for(int k=0;k<20;k++){er[k]+=ler[k];or_[k]+=lor[k];ern[k]+=lern[k];orn[k]+=lorn[k];}
            ert+=lert;ort+=lort;ernt+=lernt;ornt+=lornt;
        }
    }
    printf("run-length distribution (fraction of runs with length>=k), positions 30-90\n");
    printf(" len   real-even  iid-even   ratio    real-odd   iid-odd    ratio\n");
    double ce=0,co=0,cen=0,con=0;
    for(int k=1;k<=12;k++){
        double re=0,ro=0,ren=0,ron=0;
        for(int j=k;j<20;j++){re+=er[j];ro+=or_[j];ren+=ern[j];ron+=orn[j];}
        re/=ert;ren/=ernt;ro/=ort;ron/=ornt;
        printf(" %2d    %.5f   %.5f   %.3f    %.5f   %.5f   %.3f\n",
            k,re,ren,ren>0?re/ren:0,ro,ron,ron>0?ro/ron:0);
    }
    return 0;
}
