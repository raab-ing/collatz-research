// GREM/hierarchical correlation test: normalized realizers x_w = r_w/2^N.
// Group cone words by length-j prefix; measure variance of x_w within-group
// vs across groups — the overlap-dependent correlation profile.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static double gam=0.6309297535714574;
static int N;
static u64 inv3[80], p2[80];
static int opos[80], nodd_g, w[80];
// store all (prefixbits, x) — for N<=22 words ~93k, manageable
static u64 rw[200000]; static u64 wbits[200000]; static long long nw=0;
static void dfs(int t,int W){
    if(t==N){
        u64 mod=(1ULL<<N)-1,S=0;
        for(int k=1;k<=nodd_g;k++)S=(S+p2[opos[k]]*inv3[k])&mod;
        u64 r=(0ULL-S)&mod; if(r==0)r=1ULL<<N;
        rw[nw]=r;
        u64 wb=0; for(int i=0;i<N;i++)wb|=(u64)w[i]<<i;
        wbits[nw]=wb; nw++;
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
static int overlap(u64 a,u64 b){
    // length of common prefix (bit 0 = first)
    int j=0; u64 x=a^b;
    while(j<N && !(x&1)){j++;x>>=1;}
    return j;
}
int main(int argc,char**argv){
    N=atoi(argv[1]);
    u64 mod=(1ULL<<N)-1,inv=1;
    for(int b=1;b<N;b++)inv=inv*(2-3*inv);
    inv3[0]=1;for(int j=1;j<=N;j++)inv3[j]=(u128)inv3[j-1]*inv&mod;
    for(int j=0;j<N;j++)p2[j]=1ULL<<j;
    dfs(0,0);
    printf("N=%d words=%lld\n",N,nw);
    // distribution of x_w = rw/2^N: histogram in 16 bins — uniformity check
    int hist[16]={0};
    for(long long i=0;i<nw;i++) hist[(int)(16.0*rw[i]/(double)(1ULL<<N))&15]++;
    printf("x=r/2^N in 16 bins:"); for(int i=0;i<16;i++)printf(" %d",hist[i]);
    printf("\n");
    // correlation of x values vs prefix overlap depth.
    // sample pairs, bin by overlap j: compute |x1-x2| mean and corr of bits above j
    // use all pairs for overlap structure (nw^2 too big for 93k — sample)
    srand(7);
    static double sumabs[80]; static long long cntp[80];
    static double sumprod[80], sumx1[80], sumx2[80], sumsq1[80], sumsq2[80];
    double scale=(double)(1ULL<<N);
    long long samples = nw<3000? nw*nw : 2000000;
    for(long long s=0;s<samples;s++){
        long long i=rand()%nw, j2=rand()%nw;
        int ov=overlap(wbits[i],wbits[j2]);
        double x1=rw[i]/scale, x2=rw[j2]/scale;
        sumabs[ov]+=0; cntp[ov]++;
        sumprod[ov]+=x1*x2; sumx1[ov]+=x1; sumx2[ov]+=x2;
        sumsq1[ov]+=x1*x1; sumsq2[ov]+=x2*x2;
    }
    printf("overlap j: count, corr(x1,x2)\n");
    for(int j=0;j<=N;j++) if(cntp[j]>100){
        double n=cntp[j];
        double m1=sumx1[j]/n,m2=sumx2[j]/n;
        double cov=sumprod[j]/n-m1*m2;
        double v1=sumsq1[j]/n-m1*m1, v2=sumsq2[j]/n-m2*m2;
        double corr=(v1>1e-9&&v2>1e-9)?cov/sqrt(v1*v2):0;
        printf("  j=%2d n=%7lld corr=%+.3f\n",j,cntp[j],corr);
    }
    return 0;
}
