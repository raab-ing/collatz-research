// For survivor words length N: compute r_w bits eps_k and word bits w_t.
// Test: is eps_k a function of word prefix? Specifically check eps_k vs w_k, w_{k+1}, parity(W_k), spill.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static double gam=0.6309297535714574;
static int N;
static u64 inv3[80], p2[80];
static int opos[80], nodd_g;
static int w[80];
// contingency: for each k, count (eps_k, w_k) pairs -> is eps_k = w_k or ~w_k or const?
static long long tab[80][2][2]; // k, eps, w_k
static long long tab2[80][2][2]; // k, eps, w_{k-1}
static long long tabW[80][2][2]; // k, eps, parity of W_{k+1}
static void dfs(int t,int W){
    if(t==N){
        u64 mod=(1ULL<<N)-1,S=0;
        for(int k=1;k<=nodd_g;k++)S=(S+p2[opos[k]]*inv3[k])&mod;
        u64 r=(0ULL-S)&mod; if(r==0)r=1ULL<<N;
        for(int k=0;k<N;k++){
            int e=(r>>k)&1;
            tab[k][e][w[k]]++;
            tab2[k][e][k>0?w[k-1]:0]++;
            // W at position k: number of ones among w_0..w_k
            int Wk=0; for(int s=0;s<=k;s++)Wk+=w[s];
            tabW[k][e][Wk&1]++;
        }
        return;
    }
    for(int b=0;b<=1;b++){
        int W2=W+b,fl=(int)(gam*(t+1)+1e-9);
        if(W2-fl<1)continue;
        w[t]=b; if(b)opos[++nodd_g]=t;
        dfs(t+1,W2);
        if(b)nodd_g--;
    }
}
int main(int argc,char**argv){
    N=atoi(argv[1]);
    u64 mod=(1ULL<<N)-1,inv=1;
    for(int b=1;b<N;b++)inv=inv*(2-3*inv);
    inv3[0]=1;for(int j=1;j<=N;j++)inv3[j]=(u128)inv3[j-1]*inv&mod;
    for(int j=0;j<N;j++)p2[j]=1ULL<<j;
    dfs(0,0);
    // report max |P(eps|w_k)-0.5| deviation and best single-bit predictor accuracy
    for(int k=2;k<N;k++){
        long long t00=tab[k][0][0],t01=tab[k][0][1],t10=tab[k][1][0],t11=tab[k][1][1];
        long long tot=t00+t01+t10+t11;
        // accuracy of predicting eps=w_k: count matches
        long long match=t00+t11, mism=t01+t10;
        double acc=(double)match/tot;
        if(k%4==0||acc>0.9||acc<0.1)
        printf("k=%2d acc(eps=w_k)=%.3f  dist eps: %lld %lld\n",k,acc,t00+t10,t01+t11);
    }
    return 0;
}
