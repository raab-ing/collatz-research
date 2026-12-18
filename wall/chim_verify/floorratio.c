// distribution of T^t(m)/m at floor-grazing times over the survivor ensemble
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
    for(int i=0;i<nb;i++){vals[i]=seeds[i];Ws[i]=0;}
    // histogram of ratio in bins [1,1.2,...,5+], track max and its growth in t
    int hist[24]={0}; long long nev=0;
    double maxratio=0; int maxt=0; u64 maxm=0;
    for(int t=1;t<=TMAX;t++){
        int fl0=(int)(gam*(t-1)+1e-9);
        for(int i=0;i<nb;i++) if(alive[i]){
            int E0=Ws[i]-fl0;
            int p=(int)(vals[i]&1); Ws[i]+=p; vals[i]=T(vals[i]);
            int fl=(int)(gam*t+1e-9);
            if(Ws[i]<fl+1){alive[i]=0;continue;}
            if(E0==1){
                double r=(double)(vals[i])/(double)seeds[i]; // T^t/m after step (approx u128->double)
                int bin=(int)((r-1.0)/0.25); if(bin<0)bin=0; if(bin>23)bin=23;
                hist[bin]++; nev++;
                if(r>maxratio && t>20){maxratio=r;maxt=t;maxm=seeds[i];}
            }
        }
    }
    printf("floor-value ratio T^t/m histogram (bins of 0.25 from 1.0), %lld events:\n",nev);
    for(int b=0;b<24;b++) if(hist[b]) printf("  [%.2f,%.2f): %d (%.1f%%)\n",1+0.25*b,1.25+0.25*b,hist[b],100.0*hist[b]/nev);
    printf("max ratio (t>20): %.3f at t=%d seed=%llu\n",maxratio,maxt,(unsigned long long)maxm);
    return 0;
}
