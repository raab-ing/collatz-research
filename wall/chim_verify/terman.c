// TERMINAL STRUCTURE: how do real orbits enter their final descent?
// for dying orbits: the last power-of-2 value before 1 is the channel.
// measure: position where the final all-even tail begins (last odd bit),
// the height at that point, and whether the final descent is pure power-of-2.
#include <stdio.h>
#include <math.h>
#include <omp.h>
int main(){
    static double entrybin[40], tailpow2, tot, purech;
    long long base=(1LL<<29);
    long long N=20000000;
    #pragma omp parallel for schedule(dynamic,65536)
    for(long long i=0;i<N;i++){
        unsigned long long x=base+2*((i*2654435761ULL)>>32)+1;
        // deterministic pseudo-random odd seeds in shell — fine for stats
        unsigned long long v=x; int steps=0;
        unsigned long long lastoddpos=0; unsigned long long valatlastodd=0;
        int len=0;
        while(v!=1 && len<1000){
            if(v&1){lastoddpos=len;valatlastodd=v;}
            v=(v&1)?(3*v+1)/2:v/2;
            len++;
        }
        if(v!=1)continue;
        // after the last odd bit, orbit descends: is the descent a pure power-of-2 cascade?
        // the last odd VALUE: after processing it we get (3v+1)/2 — check if that is a power of 2
        unsigned long long w=(valatlastodd*3+1)/2;
        int ispow2=(w&(w-1))==0;
        int eb=63-__builtin_clzll((unsigned long long)(valatlastodd));
        #pragma omp critical
        {
            if(eb<40)entrybin[eb]+=1;
            tot+=1;
            if(ispow2)purech+=1;
        }
    }
    printf("fraction of deaths where the value AFTER the last odd step is an exact power of 2: %.4f\n",purech/tot);
    printf("(i.e. final descent enters the pure power-of-2 cascade immediately)\n");
    return 0;
}
