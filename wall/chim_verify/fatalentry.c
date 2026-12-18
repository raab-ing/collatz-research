// DIRECT: for each entry into the pinball region (first value < 2^20 after
// being above), does the orbit die before rising back above 2^20?
// fatal-entry fraction vs escape — the empirical capture-per-excursion.
#include <stdio.h>
#include <math.h>
#include <omp.h>
int main(){
    static double fatal,escaped,entries,totexcorbit,totorbits;
    static double exccount[12];
    long long N=20000000;
    long long base=(1LL<<29);
    #pragma omp parallel for schedule(dynamic,8192)
    for(long long i=0;i<N;i++){
        unsigned long long x=base+2*((i*2654435761ULL+i)%(1ULL<<28))+1;
        unsigned long long v=x;
        int len=0,inlow=0;
        double lf=0,le=0,ln=0;
        while(v!=1 && len<1500){
            v=(v&1)?(3*v+1)/2:v/2;
            len++;
            if(v<(1<<20) && !inlow){
                inlow=1; ln++;
            }
            if(v==(1<<20) || (inlow && v>=(1<<20))){
                if(inlow){inlow=0;le++;} // escaped
            }
        }
        if(v==1){
            lf=1; // final in-low period was fatal
            if(!inlow){/* died exactly at boundary edge — ignore */}
        }
        // note: fatal count = orbits that died while in low region; escapes count exits
        double lxn[12]={0};
        if(ln<12)lxn[(int)ln]+=1;
        #pragma omp critical
        {
            fatal+=lf; escaped+=le; entries+=ln;
            totorbits+=1;
            for(int k=0;k<12;k++)exccount[k]+=lxn[k];
        }
    }
    printf("entries (excursions below 2^20): %.0f total over %.0f orbits\n",entries,totorbits);
    printf("escapes (exits back above): %.0f   fatal episodes: %.0f\n",escaped,fatal);
    printf("empirical capture-per-entry: %.4f\n",fatal/(fatal+escaped));
    printf("distribution of excursion counts per orbit:\n");
    for(int k=1;k<8;k++)printf(" %d: %.4f\n",k,exccount[k]/totorbits);
    return 0;
}
