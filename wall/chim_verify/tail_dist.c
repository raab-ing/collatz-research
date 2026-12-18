// For each L: count expanding words with r_w < 2^t for t=8..40, plus
// count DISTINCT realizers below X (dedup via the fact r_w unique per word
// mod 2^L but different L-words can share small n? No - n determines word,
// so r_w < X means the WORD is realized by small n; count words, and also
// track min r_w EXCLUDING words whose realizer < 1000 (to see 2nd tier).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int L,thr[70]; static unsigned long long mask,mod;
static unsigned long long pow3inv[70];
static unsigned long long cnt=0;
static unsigned long long below[45]; // below[t] = #{r_w < 2^t}
static unsigned long long minr_big=~0ULL; // min r_w with r_w>=1024
static void dfs(int i,int s,unsigned long long K){
    if(i==L){
        unsigned long long r=(unsigned long long)(((__uint128_t)(mod-K)*pow3inv[s])&mask);
        if(r==0)r=mod; cnt++;
        double lr=log2((double)r);
        for(int t=1;t<=44;t++) if(lr<t) below[t]++;
        if(r>=1024 && r<minr_big)minr_big=r;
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
    printf("L=%d words=%llu  counts r_w<2^t and min(r_w>=1024):\n",L,cnt);
    for(int t=4;t<=40;t++)if(below[t])printf("  t=%d (<2^%d): %llu\n",t,t,below[t]);
    printf("  minr>=1024: %llu log2=%.2f\n",minr_big,log2((double)minr_big));
    return 0;
}
