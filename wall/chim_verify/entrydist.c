// ENTRY DISTRIBUTION: when real orbits descend into the pinball region
// (cross below 2^20), what values do they enter at? and does the exact
// pinball capture statistics reproduce empirical capture per excursion?
#include <stdio.h>
#include <math.h>
#include <omp.h>
#define NB 21
int main(){
    static double entrybin[NB],entries,captured,totexc;
    static double capsum,entryofcap[NB];
    long long N=20000000;
    long long base=(1LL<<29);
    #pragma omp parallel for schedule(dynamic,8192)
    for(long long i=0;i<N;i++){
        unsigned long long x=base+2*((i*2654435761ULL+i)%(1ULL<<28))+1;
        unsigned long long v=x;
        int len=0, inlow=0;
        int lexcbin[64],lexc=0; // bins of entry values for each excursion
        int died=0;
        while(v!=1 && len<1500){
            unsigned long long pv=v;
            v=(v&1)?(3*v+1)/2:v/2;
            len++;
            if(v<(1<<20) && !inlow){
                inlow=1;
                // entry value = first value below 2^20
                int eb=63-__builtin_clzll((unsigned long long)v);
                if(lexc<64)lexcbin[lexc++]=eb;
            }
            if(v>=(1<<20) && inlow)inlow=0;
        }
        if(v==1)died=1;
        double le[NB]={0},ln=0,lec[NB]={0},lcap=0;
        for(int j=0;j<lexc;j++)le[lexcbin[j]]+=1;
        ln=lexc;
        // was final capture episode present (orbit died while low)?
        if(died && inlow)lcap=1;
        #pragma omp critical
        {
            for(int b=0;b<NB;b++)entrybin[b]+=le[b];
            entries+=ln;
            captured+=lcap;
        }
    }
    printf("entry-height distribution into pinball region (fraction of entries)\n");
    double tot=0; for(int b=0;b<NB;b++)tot+=entrybin[b];
    for(int b=15;b<21;b++)if(entrybin[b]>0)printf(" bin %2d: %.4f\n",b,entrybin[b]/tot);
    printf("\ntotal excursions measured: %.0f\n",entries);
    return 0;
}
