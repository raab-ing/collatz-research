// Hazard analysis: for seeds surviving to time t, distribution of height E_t,
// and death probability as function of (t, E_t). Ensemble over odd seeds < B.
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
    int nb=0;
    for(u64 m=1;m<B;m+=2){seeds[nb++]=m;alive[nb-1]=1;}
    u128 *vals=malloc(sizeof(u128)*nb);
    int *Ws=malloc(sizeof(int)*nb);
    for(int i=0;i<nb;i++){vals[i]=seeds[i];Ws[i]=0;}
    // hazard[E][t-block]: deaths/(at-risk). At each t, for seeds at height E at start of step,
    // fraction dying this step.
    static long long atrisk[60][30], deaths[60][30]; // E up to 60, t-block t/10
    for(int t=1;t<=300;t++){
        for(int i=0;i<nb;i++) if(alive[i]){
            int fl0=(int)(gam*(t-1)+1e-9);
            int E0=Ws[i]-fl0; // height before this step
            int p=(int)(vals[i]&1); Ws[i]+=p; vals[i]=T(vals[i]);
            int fl=(int)(gam*t+1e-9);
            int dies = Ws[i]<fl+1;
            int tb=(t-1)/10;
            if(E0>=1&&E0<60){atrisk[E0][tb]++; if(dies)deaths[E0][tb]++;}
            if(dies)alive[i]=0;
        }
    }
    printf("hazard P(die at t | at height E entering step), E rows, t-block cols\n     ");
    for(int tb=0;tb<8;tb++)printf("  t=%3d   ",tb*10+1);
    printf("\n");
    for(int E=1;E<=20;E++){
        printf("E=%2d ",E);
        for(int tb=0;tb<8;tb++){
            if(atrisk[E][tb]>30)printf(" %8.4f",(double)deaths[E][tb]/atrisk[E][tb]);
            else printf("        -");
        }
        printf("  (n0=%lld)\n",atrisk[E][0]);
    }
    return 0;
}
