// DECISIVE: does magnitude-conditioned bit bias reproduce the endogeneity?
// 3 ensembles, same starting height h=29, survival tail P(tau>T):
//   A) real orbits (exact arithmetic)
//   B) flat iid model (p=0.5 everywhere)
//   C) magnitude-biased model (p_odd per measured table)
#include <stdio.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
double UP=0.584962500721156;
// measured fraction-odd per magnitude bin (floor(log2 x)), bins>=20 use 0.5
double PT[21]={0,0.000,0.530,0.302,0.428,0.535,0.476,0.542,0.649,0.435,0.530,0.521,0.456,0.508,0.499,0.494,0.496,0.496,0.501,0.498,0.500};
static inline double podd(double L){
    if(L<0)return 0.5;
    int b=(int)floor(L);
    if(b>=20)return 0.5;
    if(b<1)return 0.5;
    return PT[b];
}
#define TMAX 400
int main(){
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    static double sa[TMAX],sb[TMAX],sc[TMAX];
    static double na,nb,nc;
    long long N=3000000;
    long long lo=(1LL<<29)+1;
    #pragma omp parallel for schedule(dynamic,8192)
    for(long long i=0;i<N;i++){
        int tid=omp_get_thread_num();
        // A real
        unsigned long long x=lo+2*i*107+(long long)(i/1000)*2;
        int t=0; while(x!=1 && t<10000){x=(x&1)?(3*x+1)/2:x/2;t++;}
        // B flat model
        double L=29.5; int tb=0;
        while(L>0 && tb<TMAX+1){int b=(xr(tid)&1);L+=b?UP:-1.0;tb++;}
        // C magnitude model
        L=29.5; int tc=0;
        while(L>0 && tc<TMAX+1){double p=podd(L);int b=((xr(tid))*(1.0/18446744073709551616.0))<p;L+=b?UP:-1.0;tc++;}
        double la[TMAX]={0},lb[TMAX]={0},lc[TMAX]={0};
        for(int T=100;T<TMAX;T+=25){
            if(t>T)la[T]=1; if(tb>T)lb[T]=1; if(tc>T)lc[T]=1;
        }
        #pragma omp critical
        {
            for(int T=100;T<TMAX;T+=25){sa[T]+=la[T];sb[T]+=lb[T];sc[T]+=lc[T];}
            na+=1;nb+=1;nc+=1;
        }
    }
    printf("  T      real      flat    mag-model   flat/real-rate   mag/real-rate\n");
    double prA=0,prB=0,prC=0; int pT=0;
    for(int T=100;T<TMAX;T+=25){
        double pa=sa[T]/na, pb=sb[T]/nb, pc=sc[T]/nc;
        double r1=0,r2=0;
        if(pT && pa>0 && pb>0 && pc>0 && prA>0){
            r1=log(prB/pb)/log(prA/pa);
            r2=log(prC/pc)/log(prA/pa);
        }
        printf(" %3d   %.6f   %.6f   %.6f      %.3f          %.3f\n",T,pa,pb,pc,r1,r2);
        prA=pa;prB=pb;prC=pc;pT=T;
    }
    return 0;
}
