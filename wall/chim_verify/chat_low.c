// distribution of Chat mod 3^T for SMALL residues — the defect-relevant tail
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
static u128 powmod(u128 b,u64 e,u128 m){u128 r=1%m;b%=m;while(e){if(e&1)r=(u128)((r*b)%m);b=(u128)((b*b)%m);e>>=1;}return r;}
static u128 invmod(u128 a,u128 m){__int128 t=0,nt=1,r=m,nr=a%m;while(nr){__int128 q=r/nr,tmp;tmp=t-q*nt;t=nt;nt=tmp;tmp=r-q*nr;r=nr;nr=tmp;}if(t<0)t+=m;return(u128)t;}
static int A,K,T; static u128 HMOD;
static u128 T2[256],TI2[256],T3[96],P3[96];
static int comp[64]; static long long cnt;
static u128 *vals; static long long nv;
static void Chat_mod(u128*out){
    int k=K; int Suf[70]; Suf[k]=0;
    for(int j=k-1;j>=0;j--)Suf[j]=Suf[j+1]+comp[j];
    int aL=comp[k-1];
    u128 v=(T3[aL]>=T2[aL]?T3[aL]-T2[aL]:HMOD+T3[aL]-T2[aL]);
    v=v*TI2[1+aL]%HMOD;
    for(int j=k-2;j>=0;j--){int aj=comp[j],rj=k-1-j,Sj=Suf[j+1];
        u128 num=(T3[aj]>=T2[aj]?T3[aj]-T2[aj]:HMOD+T3[aj]-T2[aj]);
        u128 h=num*TI2[rj+1+aj+Sj]%HMOD;
        v=(v+P3[Sj]*h)%HMOD;}
    *out=v;
}
static void dfs(int pos,int rem){
    if(pos==K-1){if(rem<2)return;comp[pos]=rem;cnt++;u128 c;Chat_mod(&c);vals[nv++]=c;return;}
    int hi=rem-2*(K-1-pos);
    for(int v=2;v<=hi;v++){comp[pos]=v;dfs(pos+1,rem-v);}
}
static int cmp(const void*x,const void*y){u128 a=*(u128*)x,b=*(u128*)y;return a<b?-1:a>b;}
int main(int argc,char**argv){
    A=atoi(argv[1]);K=atoi(argv[2]);T=atoi(argv[3]);
    HMOD=1;for(int i=0;i<T;i++)HMOD*=3;
    T2[0]=1;for(int i=1;i<256;i++)T2[i]=(u128)((T2[i-1]*2)%HMOD);
    TI2[0]=1;for(int i=1;i<256;i++)TI2[i]=invmod(T2[i],HMOD);
    T3[0]=1;for(int i=1;i<96;i++)T3[i]=(u128)((T3[i-1]*3)%HMOD);
    P3[0]=1;for(int i=1;i<96;i++)P3[i]=(u128)((P3[i-1]*3)%HMOD);
    // count compositions first? just allocate generously
    vals=malloc(sizeof(u128)*40000000); nv=0;
    dfs(0,A);
    qsort(vals,nv,sizeof(u128),cmp);
    printf("A=%d K=%d T=%d comps=%lld 3^T=%llu\n",A,K,T,cnt,(unsigned long long)HMOD);
    // smallest 15 residues
    printf("smallest residues:");
    for(int i=0;i<15 && i<nv;i++){unsigned long long lo=(unsigned long long)vals[i];printf(" %llu",lo);}printf("\n");
    // count below thresholds: 3^T/x for x=2,4,8,...
    for(int e=1;e<=12;e++){
        u128 thr=HMOD>>e; if(!thr)thr=1;
        long long c=0; while(c<nv && vals[c]<thr)c++;
        printf("  c < 3^T/2^%d (%llu): %lld  (uniform pred %.2f)\n",e,(unsigned long long)thr,c,(double)nv/(double)(1ULL<<e));
    }
    return 0;
}
