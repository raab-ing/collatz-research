// histogram of Chat mod 3^t over all compositions (A,k)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned __int128 u128;
typedef unsigned long long u64;
static u128 powmod(u128 b,u64 e,u128 m){u128 r=1%m;b%=m;while(e){if(e&1)r=(u128)((r*b)%m);b=(u128)((b*b)%m);e>>=1;}return r;}
static u128 invmod(u128 a,u128 m){__int128 t=0,nt=1,r=m,nr=a%m;while(nr){__int128 q=r/nr,tmp;tmp=t-q*nt;t=nt;nt=tmp;tmp=r-q*nr;r=nr;nr=tmp;}if(t<0)t+=m;return(u128)t;}
static int A,K,T; static u128 MOD,M3T;
static u128 T2[256],TI2[256],T3[96],P3[96];
static int comp[64]; static long long cnt;
static unsigned long long *hist; static u128 HMOD;
static inline void Chat_mod3t(u128 *out){
    // compute Chat mod 3^T directly with modulus 3^T (faster: smaller numbers)
    int k=K;
    int Suf[70]; Suf[k]=0;
    for(int j=k-1;j>=0;j--)Suf[j]=Suf[j+1]+comp[j];
    int aL=comp[k-1];
    u128 v=(T3[aL]>=T2[aL]?T3[aL]-T2[aL]:HMOD+T3[aL]-T2[aL]);
    v=v*TI2[1+aL]%HMOD;
    for(int j=k-2;j>=0;j--){
        int aj=comp[j],rj=k-1-j,Sj=Suf[j+1];
        u128 num=(T3[aj]>=T2[aj]?T3[aj]-T2[aj]:HMOD+T3[aj]-T2[aj]);
        u128 h=num*TI2[rj+1+aj+Sj]%HMOD;
        // need 3^Sj mod HMOD and h mod 3^{T-Sj}: use tables built mod HMOD=3^T
        v=(v+P3[Sj]*h)%HMOD;
    }
    *out=v;
}
static void dfs(int pos,int rem){
    if(pos==K-1){ if(rem<2)return; comp[pos]=rem; cnt++;
        u128 c; Chat_mod3t(&c); hist[(unsigned long long)c]++; return; }
    int hi=rem-2*(K-1-pos);
    for(int v=2;v<=hi;v++){comp[pos]=v;dfs(pos+1,rem-v);}
}
int main(int argc,char**argv){
    A=atoi(argv[1]);K=atoi(argv[2]);T=atoi(argv[3]);
    HMOD=1;for(int i=0;i<T;i++)HMOD*=3;
    u128 m2=HMOD;
    T2[0]=1;for(int i=1;i<256;i++)T2[i]=(u128)((T2[i-1]*2)%m2);
    TI2[0]=1;for(int i=1;i<256;i++)TI2[i]=invmod(T2[i],m2);
    T3[0]=1;for(int i=1;i<96;i++)T3[i]=(u128)((T3[i-1]*3)%m2);
    P3[0]=1;for(int i=1;i<96;i++)P3[i]=(u128)((P3[i-1]*3)%m2);
    hist=calloc(HMOD,sizeof(unsigned long long));
    dfs(0,A);
    // chi-square vs uniform
    long double exp=(long double)cnt/HMOD, chi=0; unsigned long long mx=0,mn=~0ULL;
    for(u128 i=0;i<HMOD;i++){long double d=(long double)hist[i]-exp;chi+=d*d/exp;if(hist[i]>mx)mx=hist[i];if(hist[i]<mn)mn=hist[i];}
    printf("A=%d K=%d T=%d comps=%lld classes=%llu chi2=%.1f (df~%llu) max=%llu min=%llu exp=%.2f\n",
        A,K,T,cnt,(unsigned long long)HMOD,(double)chi,(unsigned long long)(HMOD-1),mx,mn,(double)exp);
    return 0;
}
