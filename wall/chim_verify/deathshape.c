// For seeds dying in [30,TMAX]: how many floor contacts do they survive before
// the fatal one? Distribution of gap-before-death, and survival-per-return stats.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static u128 T(u128 v){return (v&1)?(3*v+1)/2:v/2;}
static double gam=0.6309297535714574;
static char alive[1<<20]; static u64 seeds[1<<20];
int main(int argc,char**argv){
    u64 B=strtoull(argv[1],0,10);
    int TMAX=atoi(argv[2]);
    int nb=0;
    for(u64 m=1;m<B;m+=2){seeds[nb++]=m;alive[nb-1]=1;}
    u128 *vals=malloc(sizeof(u128)*nb);
    int *Ws=malloc(sizeof(int)*nb);
    int *lastfloor=malloc(sizeof(int)*nb); // last time at E==1
    int *floorcount=malloc(sizeof(int)*nb);
    for(int i=0;i<nb;i++){vals[i]=seeds[i];Ws[i]=0;lastfloor[i]=0;floorcount[i]=0;}
    // stats: for deaths with tau>=30: gap = tau - lastfloor-before-death-phase... 
    // measure: number of distinct floor contacts survived (returns), and time since last safe contact
    long long returndist[12]={0}; // #contacts before death bucketed
    long long ndeath=0;
    double sumratio=0; int nratio=0;
    long long sumgap=0; int ngap=0;
    for(int t=1;t<=TMAX;t++){
        int fl0=(int)(gam*(t-1)+1e-9), fl=(int)(gam*t+1e-9);
        for(int i=0;i<nb;i++) if(alive[i]){
            int E0=Ws[i]-fl0;
            int p=(int)(vals[i]&1); Ws[i]+=p; vals[i]=T(vals[i]);
            int dies = Ws[i]<fl+1;
            if(E0==1) floorcount[i]++;
            if(dies){
                alive[i]=0;
                if(t>=30){
                    ndeath++;
                    int fc=floorcount[i];
                    returndist[fc<12?fc:11]++;
                    // gap since last contact before the fatal descent:
                    // lastfloor not tracked exactly; approximate by t - time of previous contact
                    ngap++;
                }
            }
        }
    }
    printf("deaths with tau>=30: %lld\n",ndeath);
    printf("floor-contacts-before-death distribution (incl fatal):\n");
    for(int i=1;i<12;i++) if(returndist[i]) printf("  %2d contacts: %lld (%.1f%%)\n",i,returndist[i],100.0*returndist[i]/ndeath);
    return 0;
}
