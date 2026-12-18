// histogram of log2(r_w) for all expanding words length L; derive CDF offline
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int L,thr[70]; static unsigned long long mask,mod;
static unsigned long long pow3inv[70];
static unsigned long long cnt=0;
static unsigned long long hist[800]; // 0.125 bins of log2(r)
static void dfs(int i,int s,unsigned long long K){
    if(i==L){
        unsigned long long r=(unsigned long long)(((__uint128_t)(mod-K)*pow3inv[s])&mask);
        if(r==0)r=mod; cnt++;
        int b=(int)(log2((double)r)*8.0); if(b<0)b=0; if(b>799)b=799; hist[b]++;
        return;
    }
    int ni=i+1;
    if(s  >=thr[ni])dfs(ni,s,K&mask);
    if(s+1>=thr[ni])dfs(ni,s+1,(3*K+(1ULL<<i))&mask);
}
int main(int argc,char**argv){
    L=argc>1?atoi(argv[1]):30;
    long double rho=log2l(2.0L)/log2l(3.0L);
    for(int i=1;i<=L;i++)thr[i]=(int)floorl(i*rho)+1;
    mod=(L>=63)?0:(1ULL<<L); mask=mod-1;
    for(int s=0;s<=L;s++){unsigned long long a=1;
        for(int k=0;k<s;k++)a=(unsigned long long)(((__uint128_t)a*3)&mask);
        unsigned long long inv=1;
        for(int it=0;it<7;it++)inv=(unsigned long long)(((__uint128_t)inv*(2-(__uint128_t)a*inv))&mask);
        pow3inv[s]=inv;}
    dfs(0,0,0);
    printf("L=%d words=%llu\n",L,cnt);
    // cumulative: for each integer t, count r<2^t
    unsigned long long cum=0;
    for(int t=0;t<=L;t++){
        // bins covering [t-1,t): bins 8*(t-1)..8*t-1 -> cum through bin 8t-1
        while(cum<800 && (int)(cum/8.0)<t){ cum++; }
        // simpler: recompute cumulative up to bin 8*t-1
        unsigned long long c=0; for(int b=0;b<8*t && b<800;b++)c+=hist[b];
        printf("  r<2^%d: %llu   density_vs_uniform=%.4f\n",t,c,(double)c/((double)cnt/(double)mod*(double)(1ULL<<t)));
    }
    return 0;
}
