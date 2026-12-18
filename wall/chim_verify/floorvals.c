// orbit VALUES at floor-grazing times vs seed size -- test T^t(m) ~ O(m) claim
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static u128 T(u128 v){return (v&1)?(3*v+1)/2:v/2;}
static double gam=0.6309297535714574;
void print128(u128 v){if(v>9)print128(v/10);putchar('0'+(int)(v%10));}
int main(int argc,char**argv){
    u64 m=strtoull(argv[1],0,10);
    int TMAX=argc>2?atoi(argv[2]):200;
    u128 v=m; int W=0;
    printf("seed %llu: values at floor-grazing times\n",(unsigned long long)m);
    for(int t=1;t<=TMAX;t++){
        int fl0=(int)(gam*(t-1)+1e-9), fl=(int)(gam*t+1e-9);
        int E0=W-fl0;
        int p=(int)(v&1); int dies;
        int W2=W+p; u128 v2=T(v);
        int E1=W2-fl;
        dies = E1<1;
        if(E0==1){
            printf("  t=%3d T^t(m)=",(int)t); print128(v);
            // ratio to m
            double ratio=(double)(v)/(double)m;
            printf("  ratio_to_m=%.2f maxH_at_this_point n/a\n",ratio);
        }
        if(dies)return 0;
        W=W2; v=v2;
    }
    return 0;
}
