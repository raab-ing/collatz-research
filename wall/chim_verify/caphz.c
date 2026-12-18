// DIRECT CAPTURE HAZARD: pooled over real orbit visits (positions 30+),
// per (height-bin, parity): fraction of visits followed by death within
// 15 steps WITHOUT rising above bin+4 in between (committed capture).
// the operational kernel — includes true visitation statistics.
#include <stdio.h>
#include <math.h>
#include <omp.h>
#define MAXL 2000
#define NB 30
int main(){
    static double cap[NB][2],vis[NB][2];
    long long N=8000000;
    long long base=(1LL<<29);
    #pragma omp parallel for schedule(dynamic,8192)
    for(long long i=0;i<N;i++){
        unsigned long long x=base+2*((i*2654435761ULL+i)%(1ULL<<28))+1;
        unsigned long long v[MAXL]; int len=0;
        unsigned long long xx=x;
        while(xx!=1 && len<MAXL){v[len++]=xx;xx=(xx&1)?(3*xx+1)/2:xx/2;}
        if(xx!=1||len<40)continue;
        double lc[NB][2]={{0}},lv[NB][2]={{0}};
        for(int t=30;t<len-2;t++){
            int b=63-__builtin_clzll(v[t]);
            if(b>=NB)continue;
            int par=v[t]&1;
            lv[b][par]+=1;
            // capture test: death within 15 steps, never rising above bin+4
            int died=0,escaped=0;
            unsigned long long maxh=v[t];
            for(int s=t+1;s<len && s<=t+15;s++){
                if(v[s]>maxh)maxh=v[s];
                int b2=63-__builtin_clzll(v[s]);
                if(b2>b+4){escaped=1;break;}
            }
            // death: does chain hit 1 within 15 steps of t (len is index of last value before 1)?
            // len counts values before reaching 1; death step is len
            int deathstep=len; // v[len-1] is last non-1 value (==2 typically)
            if(deathstep-t<=15 && !escaped)died=1;
            if(died)lc[b][par]+=1;
        }
        #pragma omp critical
        for(int b=0;b<NB;b++)for(int p=0;p<2;p++){cap[b][p]+=lc[b][p];vis[b][p]+=lv[b][p];}
    }
    printf("direct capture-commitment hazard per visit, by (bin, parity)\n");
    printf(" bin    odd-hazard   even-hazard   odd-visits   even-visits\n");
    for(int b=2;b<26;b++){
        if(vis[b][0]>1e4)
            printf(" %2d    %.6f     %.6f      %.2e    %.2e\n",
                b,cap[b][1]/vis[b][1],cap[b][0]/vis[b][0],vis[b][1],vis[b][0]);
    }
    return 0;
}
