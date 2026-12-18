// chat_enum2.c — fast version: table-driven Chat via series, enumerate all comps
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned __int128 u128;
typedef unsigned long long u64;
static u128 powmod(u128 b,u64 e,u128 m){u128 r=1%m;b%=m;while(e){if(e&1)r=(u128)((r*b)%m);b=(u128)((b*b)%m);e>>=1;}return r;}
static u128 invmod(u128 a,u128 m){__int128 t=0,nt=1,r=m,nr=a%m;while(nr){__int128 q=r/nr,tmp;tmp=t-q*nt;t=nt;nt=tmp;tmp=r-q*nr;r=nr;nr=tmp;}if(t<0)t+=m;return(u128)t;}

static int A,K;
static u128 MOD;
static u128 T2[256], TI2[256], T3[64], P3[80]; // 2^e, inv(2^e), 3^a, 3^pos mod MOD
static int comp[64];
static u128 best; static long long cnt,z;

static inline u128 Chat_series(void){
    int k=K;
    // Suf sums
    int Suf[70]; Suf[k]=0;
    for(int j=k-1;j>=0;j--) Suf[j]=Suf[j+1]+comp[j];
    int aL=comp[k-1];
    // base: (3^aL - 2^aL)*inv(2^{1+aL})
    u128 v = (T3[aL]>=T2[aL]? T3[aL]-T2[aL] : MOD+T3[aL]-T2[aL]);
    v = v*TI2[1+aL]%MOD;
    for(int j=k-2;j>=0;j--){
        int aj=comp[j], rj=k-1-j, Sj=Suf[j+1];
        u128 num = (T3[aj]>=T2[aj]? T3[aj]-T2[aj] : MOD+T3[aj]-T2[aj]);
        u128 h = num*TI2[rj+1+aj+Sj]%MOD;
        v = (v + P3[Sj]*h)%MOD;
    }
    return v;
}
static void dfs(int pos,int rem){
    if(pos==K-1){ if(rem<2)return; comp[pos]=rem; cnt++;
        u128 c=Chat_series(); if(c==0)z++; else if(c<best)best=c; return; }
    int hi=rem-2*(K-1-pos);
    for(int v=2;v<=hi;v++){ comp[pos]=v; dfs(pos+1,rem-v); }
}
int main(int argc,char**argv){
    A=atoi(argv[1]); K=atoi(argv[2]);
    MOD=1; for(int i=0;i<A;i++) MOD*=3;
    T2[0]=1%MOD; for(int i=1;i<256;i++)T2[i]=(u128)((T2[i-1]*2)%MOD);
    TI2[0]=1; for(int i=1;i<256;i++)TI2[i]=invmod(T2[i],MOD);
    T3[0]=1%MOD; for(int i=1;i<64;i++)T3[i]=(u128)((T3[i-1]*3)%MOD);
    P3[0]=1; for(int i=1;i<80;i++)P3[i]=(u128)((P3[i-1]*3)%MOD);
    best=MOD;cnt=0;z=0;
    dfs(0,A);
    u128 c=best; int bl=0; u128 t=c; while(t){bl++;t>>=1;}
    int sh=bl>60?bl-60:0; long double top=(long double)(unsigned long long)(c>>sh);
    long double lc=sh+log2l(top);
    long double defect=A*1.584962500721156L-lc;
    printf("A=%d K=%d comps=%lld zeros=%lld minbits=%d defect=%.2f log2comp=%.1f\n",
        A,K,cnt,z,bl,(double)defect,log2((double)cnt));
    return 0;
}
