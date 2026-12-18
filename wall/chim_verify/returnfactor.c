// Lemma D core measurement: after EXITING the boundary strip (E crosses above H0),
// what fraction of continuations ever RE-ENTER the strip?
// Broken down by time-of-exit and time-remaining — uniformity test.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double gam=0.6309297535714574;
static int N,H0;
// for exits at time t: count, and count of those whose subtree re-enters strip
static long long exits[64]={0}, returns[64]={0};
// returns subtree flag: does this node's subtree re-enter strip E<=H0?
static int dfs(int t,int W,int instrip){
    int fl=(int)(gam*t+1e-9);
    int E=W-fl;
    if(t==N) return 0; // no future
    int subtreeReenters=0;
    for(int b=0;b<=1;b++){
        int W2=W+b,fl2=(int)(gam*(t+1)+1e-9);
        int E2=W2-fl2;
        if(E2<1)continue;
        int in2 = E2<=H0;
        int r = dfs(t+1,W2,in2);
        // child re-entered at its own first step if in2 and !instrip-child...
        if((! (E2<=H0)) && 0) {}
        if(r) subtreeReenters=1;
        if(in2) subtreeReenters=subtreeReenters; // being in strip isn't re-entry per se
    }
    // this node: is it an exit point? (currently NOT in strip, but parent was)
    // handled by parent-side detection — do it here via instrip flag meaning
    // propagate up: subtree re-enters if any descendant enters strip while outside
    return subtreeReenters;
}
// simpler correct design: two-pass is impossible memoryless; use different aggregation:
// at each node currently outside strip, compute whether subtree EVER enters strip.
static long long exitCnt[64]={0}, exitRet[64]={0};
static int probe(int t,int W){
    // returns 1 if subtree of this node ever enters strip E<=H0 (strictly below current level)
    if(t==N)return 0;
    int res=0;
    int fl=(int)(gam*t+1e-9);
    for(int b=0;b<=1;b++){
        int W2=W+b,fl2=(int)(gam*(t+1)+1e-9);
        int E2=W2-fl2;
        if(E2<1)continue;
        if(E2<=H0) res=1;
        else if(probe(t+1,W2)) res=1;
    }
    return res;
}
static void walk(int t,int W,int instrip){
    int fl=(int)(gam*t+1e-9);
    int E=W-fl;
    if(t==N)return;
    for(int b=0;b<=1;b++){
        int W2=W+b,fl2=(int)(gam*(t+1)+1e-9);
        int E2=W2-fl2;
        if(E2<1)continue;
        int in2=E2<=H0;
        if(instrip && !in2 && t+1<64){
            // exit event at step t+1: measure whether continuation re-enters
            exitCnt[t+1]++;
            if(probe(t+1,W2)) exitRet[t+1]++;
        }
        walk(t+1,W2,in2);
    }
}
int main(int argc,char**argv){
    N=atoi(argv[1]); H0=atoi(argv[2]);
    walk(0,0,1);
    printf("N=%d H0=%d — strip-exit events: count and re-entry fraction by exit time\n",N,H0);
    for(int t=2;t<N-2;t++) if(exitCnt[t]>50)
        printf("  exit t=%2d n=%8lld reenter-frac=%.3f\n",t,exitCnt[t],(double)exitRet[t]/exitCnt[t]);
    return 0;
}
