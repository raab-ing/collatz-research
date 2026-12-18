// exact: store all confined words length N; measure re-entry fraction after strip exits
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned long long u64;
static double gam=0.6309297535714574;
static int N,H0;
static u64 words[4000000]; static int heights[4000000][0]; // heights computed on the fly
static long long nw=0;
static int Wcnt[4000000];
static void dfs(int t,int W,u64 bits){
    if(t==N){words[nw]=bits;Wcnt[nw]=W;nw++;return;}
    for(int b=0;b<=1;b++){
        int W2=W+b,fl2=(int)(gam*(t+1)+1e-9);
        if(W2-fl2<1)continue;
        dfs(t+1,W2,bits|((u64)b<<t));
    }
}
int main(int argc,char**argv){
    N=atoi(argv[1]); H0=atoi(argv[2]);
    dfs(0,0,0);
    printf("N=%d H0=%d words=%lld\n",N,H0,nw);
    // for each exit time t (exit = crossing from <=H0 to >H0 at step t):
    // fraction of words-with-exit-at-t that re-enter strip at some later time
    static long long ec[64]={0}, er[64]={0};
    static long long eh[64]={0}, ehsum[64]={0};
    for(long long i=0;i<nw;i++){
        u64 wb=words[i]; int W=0; int Eprev=1; // height before step 1: W=0,t=0 => floor0=0 E=0.. hmm start
        // reconstruct heights step by step
        int in=1; int exited=0;
        // track all exits and re-entries per word
        // exit at step t means: after processing bit t-1, E goes from <=H0 to >H0
        // simplest: walk bits
        W=0;
        int wasin=1;
        // positions where word exits strip:
        int exitPos[64]; int nex=0;
        int reentered[64]={0};
        for(int t=1;t<=N;t++){
            int b=(wb>>(t-1))&1; W+=b;
            int fl=(int)(gam*t+1e-9);
            int E=W-fl;
            int inow = E<=H0;
            if(wasin && !inow && nex<60){exitPos[nex++]=t;}
            if(!wasin && inow && nex>0){reentered[nex-1]=1; wasin=1;}
            else wasin=inow;
            // careful: multiple exit/reentry cycles — wasin tracks current
            if(inow) wasin=1; else wasin=0;
        }
        // hmm — reentered[] marks only first exit's reentry; simplify:
        // count exits at time t and whether any re-entry occurs after
        // redo cleanly below
        int W2=0; in=1;
        // simpler correct pass:
        int curin=1;
        int lastexit=-1;
        // for stats: for each exit event record time and whether re-entry after
        int times[64],rets[64]; int ne=0;
        int Ein=1;
        W2=0; curin=1;
        for(int t=1;t<=N;t++){
            int b=(wb>>(t-1))&1; W2+=b;
            int fl=(int)(gam*t+1e-9);
            int E=W2-fl;
            int nowin = E<=H0;
            if(curin && !nowin){times[ne]=t; rets[ne]=0; ne++;}
            if(!curin && nowin && ne>0){rets[ne-1]=1;}
            curin=nowin;
        }
        for(int j=0;j<ne;j++){
            int t=times[j];
            if(t<64){ec[t]++; if(rets[j])er[t]++;}
        }
    }
    printf("exit-time: count, re-entry fraction (exact)\n");
    for(int t=2;t<N;t++) if(ec[t]>50)
        printf("  t=%2d n=%8lld reenter=%.4f\n",t,ec[t],(double)er[t]/ec[t]);
    return 0;
}
