#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned long long u64;
static u64 Tstep(u64 v){ return (v&1)?(3*v+1)/2:v/2; }
static double gamma; static int fl[200000];
// for each champion seed x and its survival length tau, record max H_t along orbit
int main(int argc,char**argv){
    // args: list of "x:tau" or just scan seeds and report max-H vs tau for record holders
    gamma=log(2.0)/log(3.0);
    for(int t=0;t<200000;t++) fl[t]=(int)floor(gamma*t+1e-9);
    // champions from minr curve: (x, approx tau)
    u64 champs[]={27,703,10087,35655,270271,362343,381727,626331,1027431,1126015,8088063,13421671,20638335,26716671,56924955,63728127,217740015,1200991791,1827397567,2788008987,12235060455};
    int nc=sizeof(champs)/sizeof(u64);
    for(int i=0;i<nc;i++){
        u64 x=champs[i]; u64 v=x; int o=0,hmax=-1,alive=1,tau=0;
        for(int t=0;t<200000;t++){
            int bit=v&1; o+=bit;
            int H=o-fl[t+1];
            if(H>hmax)hmax=H;
            if(H<1){alive=0;break;}
            tau=t+1; v=Tstep(v);
        }
        printf("x=%llu tau=%d hmax=%d sqrt_tau=%.1f log2_tau=%.2f hmax/sqrt=%.3f\n",
               (unsigned long long)x,tau,hmax,sqrt((double)tau),log2((double)tau),(double)hmax/sqrt((double)tau));
    }
    return 0;
}
