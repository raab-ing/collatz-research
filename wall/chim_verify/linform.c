// measure |Lambda| = |t ln2 + ln u - W ln3 - ln m| at floor events for champions
// and compare with 1/m scaling; also count simultaneous-smallness system size
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static u128 T(u128 v){return (v&1)?(3*v+1)/2:v/2;}
static double gam=0.6309297535714574;
int main(int argc,char**argv){
    u64 m=strtoull(argv[1],0,10);
    u128 v=m; int W=0;
    double ln2=log(2.0), ln3=log(3.0), lnm=log((double)m);
    printf("seed %llu: linear forms at floor events\n",(unsigned long long)m);
    for(int t=1;t<600;t++){
        int fl0=(int)(gam*(t-1)+1e-9);
        int E0=W-fl0;
        int p=(int)(v&1); W+=p; v=T(v);
        int fl=(int)(gam*t+1e-9);
        if(E0==1){
            double lnu=log((double)v);
            double Lam = t*ln2 + lnu - W*ln3 - lnm;
            // predicted size n/u ~ few/u
            double scaled = fabs(Lam)*(double)v; // |Lam|*u should be ~ n (few)
            printf("  t=%3d |Lam|=%9.3e |Lam|*u=%6.2f 1/m=%9.3e |Lam|/(1/m)=%5.1f\n",
                t,fabs(Lam),scaled,1.0/m,fabs(Lam)*m);
        }
        if(W-fl<1)break;
    }
    return 0;
}
