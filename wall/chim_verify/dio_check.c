#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned long long u64;
static u64 Tstep(u64 v){ return (v&1)?(3*v+1)/2:v/2; }
static int fl(int t){return (int)floor(log(2.0)/log(3.0)*t+1e-9);}
int main(){
    double gamma=log(2.0)/log(3.0);
    u64 champs[]={27,703,10087,35655,270271,362343,381727,626331,1027431,1126015,8088063,13421671,20638335,26716671,56924955,63728127,217740015,1200991791,1827397567,2788008987,12235060455};
    int nc=sizeof(champs)/sizeof(u64);
    for(int i=0;i<nc;i++){
        u64 x=champs[i]; u64 v=x; int o=0,tau=0;
        double dmin=1e9; int dmint=-1;
        for(int t=1;t<3000;t++){
            int bit=v&1;o+=bit;
            if(o<fl(t)+1)break; // E_t<1 dead
            tau=t;
            double d=o-gamma*t; // real margin (>=1-{gamma t}>0 always for survivors)
            if(d<dmin){dmin=d;dmint=t;}
            v=Tstep(v);
        }
        // also: ratio o_tau/tau vs gamma; and d at end
        double dend=o-gamma*tau;
        printf("x=%-12llu tau=%-4d o/t=%.4f (gam=%.4f) dmin=%.3f@t=%d dend=%.2f\n",
               (unsigned long long)x,tau,(double)o/tau,gamma,dmin,dmint,dend);
    }
    return 0;
}
