// CHANNEL TEST: parity bias at bin m conditioned on arrival direction.
// arriving-from-above = previous step was a halving (descent);
// from-below = previous step was odd (ascent). if channels are real,
// the two conditionals differ strongly.
#include <stdio.h>
#include <math.h>
#include <omp.h>
#define MAXB 40
int main(){
    static double oddA[MAXB],cntA[MAXB],oddB[MAXB],cntB[MAXB];
    long long N=2000000;
    long long lo=(1LL<<29)+1;
    #pragma omp parallel for schedule(dynamic,8192)
    for(long long i=0;i<N;i++){
        double loa[MAXB]={0},lca[MAXB]={0},lob[MAXB]={0},lcb[MAXB]={0};
        unsigned long long x=lo+2*i*107+(long long)(i/1000)*2;
        int steps=0, prevdir=0; // 0 none, 1 down(arrived from above), 2 up(from below)
        while(x!=1 && steps<600){
            int mag=63-__builtin_clzll(x);
            if(mag<MAXB && steps>0){
                if(prevdir==1){lca[mag]+=1;loa[mag]+=(x&1);}
                else if(prevdir==2){lcb[mag]+=1;lob[mag]+=(x&1);}
            }
            int b=x&1;
            x=b?(3*x+1)/2:x/2;
            prevdir=b?2:1;
            steps++;
        }
        #pragma omp critical
        for(int m=0;m<MAXB;m++){oddA[m]+=loa[m];cntA[m]+=lca[m];oddB[m]+=lob[m];cntB[m]+=lcb[m];}
    }
    printf(" bin   P(odd|from-above)  P(odd|from-below)   diff      (n in e6)\n");
    for(int m=2;m<34;m++){
        if(cntA[m]>2e4&&cntB[m]>2e4){
            double pa=oddA[m]/cntA[m],pb=oddB[m]/cntB[m];
            printf(" %2d      %.4f             %.4f          %+.4f   (%.1f,%.1f)\n",
                m,pa,pb,pa-pb,cntA[m]/1e6,cntB[m]/1e6);
        }
    }
    return 0;
}
