// THE DECISIVE MEASUREMENT: joint large-deviation cost across two deep windows.
// 2D distribution of odd-counts in windows [41-60]x[61-80], real vs iid model.
// covariance ~0 does not constrain the joint TAIL — the coupling cost lives there.
#include <stdio.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
#define MAXT 130
int main(){
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    double UP=log2(1.5);
    static double jr[21][21], jm[21][21], nr, nm;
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
        double ljr[21][21]={{0}}, ljm[21][21]={{0}}; double lnr=0,lnm=0;
        if(len>=80){
            int c1=0,c2=0;
            for(int j=40;j<60;j++)c1+=bits[j];
            for(int j=60;j<80;j++)c2+=bits[j];
            ljr[c1][c2]++; lnr++;
        }
        if(lenm>=80){
            int c1=0,c2=0;
            for(int j=40;j<60;j++)c1+=bm[j];
            for(int j=60;j<80;j++)c2+=bm[j];
            ljm[c1][c2]++; lnm++;
        }
        #pragma omp critical
        {
            for(int a=0;a<=20;a++)for(int b=0;b<=20;b++){jr[a][b]+=ljr[a][b];jm[a][b]+=ljm[a][b];}
            nr+=lnr;nm+=lnm;
        }
    }
    // marginals
    double mr1[21]={0},mm1[21]={0};
    for(int a=0;a<=20;a++)for(int b=0;b<=20;b++){mr1[a]+=jr[a][b]/nr;mm1[a]+=jm[a][b]/nm;}
    printf("JOINT TAIL: P(c1>=a AND c2>=b) real vs iid-model vs independent-product\n");
    printf("threshold pair   real-joint   model-joint   indep-product(real marginals)   real/model   real/indep\n");
    int th[][2]={{12,12},{13,13},{14,14},{12,14},{14,12},{13,14},{15,15},{14,13},{16,16},{15,13}};
    for(int q=0;q<10;q++){
        int a=th[q][0],b=th[q][1];
        double pr=0,pm=0;
        for(int i=a;i<=20;i++)for(int j=b;j<=20;j++){pr+=jr[i][j]/nr;pm+=jm[i][j]/nm;}
        // independent product using real marginals
        double ma=0,mb=0;
        for(int i=a;i<=20;i++)ma+=mr1[i];
        for(int j=b;j<=20;j++)mb+=mr1[j];
        double pin=ma*mb;
        printf("  (%2d,%2d)      %.3e     %.3e      %.3e                %.3f        %.3f\n",
            a,b,pr,pm,pin,pm>0?pr/pm:0,pin>0?pr/pin:0);
    }
    return 0;
}
