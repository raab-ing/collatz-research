// Survival count decay: #{m<B : tau(m)>=N} vs N. Exponential (constant rate/step)
// or stretched (rate decreasing)? Uses odd seeds only.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static u128 T(u128 v){return (v&1)?(3*v+1)/2:v/2;}
static double gam=0.6309297535714574;
int main(int argc,char**argv){
    u64 B=strtoull(argv[1],0,10);
    int NMAX=atoi(argv[2]);
    // alive flags, iterate step by step
    static char alive[1<<20]; static u64 seeds[1<<20];
    int nb=0;
    for(u64 m=1;m<B;m+=2){seeds[nb++]=m;alive[nb-1]=1;}
    // track values
    u128 *vals=malloc(sizeof(u128)*nb);
    int *Ws=malloc(sizeof(int)*nb);
    for(int i=0;i<nb;i++){vals[i]=seeds[i];Ws[i]=0;}
    printf("B=%llu odd seeds=%d\n",(unsigned long long)B,nb);
    long long cnt=nb;
    for(int t=1;t<=NMAX;t++){
        // advance all alive seeds one step, kill failures
        cnt=0;
        for(int i=0;i<nb;i++) if(alive[i]){
            int p=(int)(vals[i]&1); Ws[i]+=p; vals[i]=T(vals[i]);
            int fl=(int)(gam*t+1e-9);
            if(Ws[i]<fl+1) alive[i]=0; else cnt++;
        }
        if(t%10==0||t<=10){
            double rate = cnt>0 ? -log((double)cnt/nb)/t : 0;
            printf("t=%3d count=%7lld frac=%.3e  rate-per-step=%.4f  log2frac/t=%.4f\n",
                   t,cnt,(double)cnt/nb,rate, cnt>0?-log2((double)cnt/nb)/t:0);
        }
        if(cnt==0){printf("all dead by t=%d\n",t);break;}
    }
    return 0;
}
