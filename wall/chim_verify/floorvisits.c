// For surviving seeds: count floor visits (E==1) by time t; test scaling ~sqrt(t)
// and empirical kill probability per dangerous visit.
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
    int *Ws=malloc(sizeof(int)*nb), *visits=malloc(sizeof(int)*nb), *dvis=malloc(sizeof(int)*nb);
    for(int i=0;i<nb;i++){vals[i]=seeds[i];Ws[i]=0;visits[i]=0;dvis[i]=0;}
    double sumv[100]={0}; long long cntv[100]={0};
    long long totdanger=0, totkill=0;
    for(int t=1;t<=TMAX;t++){
        int et=(int)(gam*t+1e-9)-(int)(gam*(t-1)+1e-9); // mechanical increment at step t
        for(int i=0;i<nb;i++) if(alive[i]){
            int fl0=(int)(gam*(t-1)+1e-9);
            int E0=Ws[i]-fl0;
            int p=(int)(vals[i]&1); Ws[i]+=p; vals[i]=T(vals[i]);
            int fl=(int)(gam*t+1e-9);
            int dies=Ws[i]<fl+1;
            if(E0==1){
                visits[i]++;
                if(et==1){ // floor rising: dangerous
                    dvis[i]++; totdanger++;
                    if(dies)totkill++;
                }
            }
            if(dies)alive[i]=0;
        }
        if(t%20==0){
            long long cnt=0; double sv=0;
            for(int i=0;i<nb;i++) if(alive[i]){cnt++;sv+=visits[i];}
            if(cnt) printf("t=%3d survivors=%6lld avg_floor_visits=%.2f  visits/sqrt(t)=%.3f  kill-per-dangerous=%.4f\n",
                   t,cnt,sv/cnt,sv/cnt/sqrt((double)t),totdanger?(double)totkill/totdanger:0);
        }
    }
    return 0;
}
