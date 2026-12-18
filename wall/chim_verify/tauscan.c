#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static u128 T(u128 v){return (v&1)?(3*v+1)/2:v/2;}
static double gam=0.6309297535714574;
// returns tau (first t where E_t<1) and maxE via pointers; NMAX cap
static int surv(u128 m,int NMAX,int*maxE){
    int W=0,mx=0;
    for(int t=1;t<=NMAX;t++){
        int p=(int)(m&1); W+=p; m=T(m);
        int fl=(int)(gam*t+1e-9);
        int E=W-fl; if(E>mx)mx=E;
        if(E<1){*maxE=mx;return t-1;}
    }
    *maxE=mx;return NMAX;
}
int main(int argc,char**argv){
    u64 B=strtoull(argv[1],0,10); int NM=atoi(argv[2]);
    // track top-10 tau with their maxE
    u64 topm[12]={0}; int topt[12]={0}, topE[12]={0};
    for(u64 m=1;m<=B;m++){
        int mx; int tau=surv(m,NM,&mx);
        if(tau>topt[10]){
            int i=10; while(i>0&&topt[i-1]<tau){topt[i]=topt[i-1];topm[i]=topm[i-1];topE[i]=topE[i-1];i--;}
            topt[i]=tau;topm[i]=m;topE[i]=mx;
        }
    }
    for(int i=0;i<12;i++) if(topt[i]>0)
        printf("rank%d m=%llu tau=%d maxE=%d maxE/sqrt=%.2f\n",i,(unsigned long long)topm[i],topt[i],topE[i],topE[i]/sqrt((double)topt[i]));
    return 0;
}
