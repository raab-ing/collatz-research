// EXCURSION STRUCTURE: count dips below height 10 (value<1024) before death.
// if ~1, lifetime = first-descent time + capture, and first-passage theory
// is essentially the whole story. also: time spent in final capture episode.
#include <stdio.h>
#include <math.h>
#include <omp.h>
int main(){
    static double exc[12], tot, capturetime[40];
    static double sumexc, sumct;
    long long N=40000000;
    long long base=(1LL<<29);
    #pragma omp parallel for schedule(dynamic,65536)
    for(long long i=0;i<N;i++){
        unsigned long long x=base+2*((i*2654435761ULL+723391)%(1ULL<<28))+1;
        unsigned long long v=x;
        int len=0, nexc=0, inlow=0;
        int firstlowstep=-1, lenv=0;
        while(v!=1 && len<2000){
            v=(v&1)?(3*v+1)/2:v/2;
            len++;
            if(v<1024 && !inlow){inlow=1;nexc++;if(firstlowstep<0)firstlowstep=len;}
            if(v>=1024 && inlow)inlow=0;
        }
        if(v!=1)continue;
        int ct=(firstlowstep>=0)?(len-firstlowstep):0; // steps from first low entry to death
        #pragma omp critical
        {
            if(nexc<12)exc[nexc]+=1;
            tot+=1;
            sumexc+=nexc;
            sumct+=ct;
            int cb=ct/10; if(cb<40)capturetime[cb]+=1;
        }
    }
    printf("excursions below height 10 before death:\n");
    for(int k=1;k<8;k++)printf(" %d excursions: %.4f\n",k,exc[k]/tot);
    printf("mean excursions: %.3f\n",sumexc/tot);
    printf("\nsteps from FIRST low-altitude entry to death (mean %.1f):\n",sumct/tot);
    for(int b=0;b<12;b++)if(capturetime[b]>0)printf(" %3d-%3d steps: %.4f\n",b*10,b*10+10,capturetime[b]/tot);
    return 0;
}
