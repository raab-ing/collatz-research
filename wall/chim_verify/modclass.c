// mod-3/9/5/7 distribution of long survivors vs all seeds
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static u128 T(u128 v){return (v&1)?(3*v+1)/2:v/2;}
static double gam=0.6309297535714574;
static int surv(u128 m,int NMAX){
    int W=0;
    for(int t=1;t<=NMAX;t++){
        int p=(int)(m&1); W+=p; m=T(m);
        int fl=(int)(gam*t+1e-9);
        if(W<fl+1) return t-1;
    }
    return NMAX;
}
int main(int argc,char**argv){
    u64 B=strtoull(argv[1],0,10);
    // top survivors by tau
    long long c3[4]={0},c9[10]={0},c5[6]={0},c7[8]={0},ntop=0;
    long long a3[4]={0},a9[10]={0},ntall=0;
    int thresh=100;
    for(u64 m=1;m<B;m+=2){
        int t=surv(m,thresh);
        ntall++; a3[m%3]++; a9[m%9]++;
        if(t>=thresh){ ntop++; c3[m%3]++; c9[m%9]++; c5[m%5]++; c7[m%7]++; }
    }
    printf("survivors tau>=%d: %lld of %lld\n",thresh,ntop,ntall);
    printf("mod3: surv %.3f %.3f %.3f   all %.3f %.3f %.3f\n",
        (double)c3[0]/ntop,(double)c3[1]/ntop,(double)c3[2]/ntop,
        (double)a3[0]/ntall,(double)a3[1]/ntall,(double)a3[2]/ntall);
    printf("mod9: surv");
    for(int i=0;i<9;i++)printf(" %.3f",(double)c9[i]/ntop);
    printf("\nmod9: all ");
    for(int i=0;i<9;i++)printf(" %.3f",(double)a9[i]/ntall);
    printf("\nmod5 surv:");for(int i=0;i<5;i++)printf(" %.3f",(double)c5[i]/ntop);
    printf("\nmod7 surv:");for(int i=0;i<7;i++)printf(" %.3f",(double)c7[i]/ntop);
    printf("\n");
    return 0;
}
