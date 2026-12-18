// Floor-grazing event stream for individual seeds: times, dangerous status,
// outcome, height trajectory stats.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static u128 T(u128 v){return (v&1)?(3*v+1)/2:v/2;}
static double gam=0.6309297535714574;
void print128(u128 v){ if(v>0){print128(v/10); putchar('0'+v%10);} }
int main(int argc,char**argv){
    u64 m=strtoull(argv[1],0,10);
    int TMAX=argc>2?atoi(argv[2]):200;
    u128 v=m; int W=0;
    int nfloor=0, ndanger=0, prevft=0;
    printf("seed %llu: floor-grazing events (t, gap, dangerous?, bit, outcome)\n",(unsigned long long)m);
    for(int t=1;t<=TMAX;t++){
        int fl0=(int)(gam*(t-1)+1e-9), fl=(int)(gam*t+1e-9);
        int et=fl-fl0;
        int E0=W-fl0;
        int p=(int)(v&1);
        // step
        int W2=W+p;
        int E1=W2-fl;
        int dies = E1<1;
        if(E0==1){
            nfloor++;
            int danger = (et==1);
            if(danger)ndanger++;
            printf("  t=%3d gap=%3d E=1 floor%s bit=%d -> E'=%d %s\n",
                   t,t-prevft,danger?"++":"  ",p,E1,dies?"DIES":"ok");
            prevft=t;
        }
        if(dies){printf("death at t=%d; total floor visits=%d dangerous=%d\n",t,nfloor,ndanger);return 0;}
        W=W2; v=T(v);
    }
    printf("survived %d steps: floor visits=%d dangerous=%d\n",TMAX,nfloor,ndanger);
    return 0;
}
