// noise n_t = B_t/2^t tracked by exact recurrence n' = n/2 or (3n+1)/2.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static u128 T(u128 v){return (v&1)?(3*v+1)/2:v/2;}
static double gam=0.6309297535714574;
int main(int argc,char**argv){
    u64 m=strtoull(argv[1],0,10);
    int TMAX=argc>2?atoi(argv[2]):600;
    u128 v=m; int W=0;
    double n=0.0;
    double maxn_floor=0,maxn_gen=0;
    double lg_floor_sum=0; int nfloor=0;
    int died=0;
    for(int t=1;t<=TMAX;t++){
        int fl0=(int)(gam*(t-1)+1e-9);
        int E0=W-fl0;
        int p=(int)(v&1); W+=p; v=T(v);
        n = p ? (3*n+1)/2 : n/2;
        int fl=(int)(gam*t+1e-9);
        int E1=W-fl;
        double lg = n>0? log2(n): 0;
        if(lg>maxn_gen)maxn_gen=lg;
        if(E0==1){
            if(lg>maxn_floor)maxn_floor=lg;
            lg_floor_sum+=lg; nfloor++;
        }
        if(E1<1){died=t;break;}
    }
    printf("seed %llu died@%d: floorEv %d meanlg@floor %.2f max@floor %.2f max@gen %.2f\n",
        (unsigned long long)m,died,nfloor,nfloor?lg_floor_sum/nfloor:0,maxn_floor,maxn_gen);
    return 0;
}
