// height distribution E_t over cone words at fixed t: exponential tail test
// and convergence-in-t test — the key integrability input for the width proof
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double gam=0.6309297535714574;
static int N;
static long long hd[40]={0}, tot=0;
static void dfs(int t,int W){
    if(t==N){
        int fl=(int)(gam*N+1e-9);
        int E=W-fl;
        if(E>=0&&E<40){hd[E]++;tot++;}
        return;
    }
    for(int b=0;b<=1;b++){
        int W2=W+b,fl2=(int)(gam*(t+1)+1e-9);
        if(W2-fl2<1)continue;
        dfs(t+1,W2);
    }
}
int main(int argc,char**argv){
    for(N=16;N<=26;N+=2){
        for(int i=0;i<40;i++)hd[i]=0; tot=0;
        dfs(0,0);
        printf("N=%d height distribution at leaf:",N);
        double mean=0;
        for(int e=1;e<20;e++) if(hd[e]){
            double fr=(double)hd[e]/tot;
            mean+=e*fr;
            printf(" E%d:%.3f",e,fr);
        }
        printf(" | mean=%.2f sqrt(N)=%.2f\n",mean,sqrt((double)N));
    }
    return 0;
}
