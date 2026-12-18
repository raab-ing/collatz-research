// Enumerate ALL expanding parity words of length L; compute least realizer
// r_w = (-K_L * 3^{-s_L}) mod 2^L. K tracked mod 2^L (exact recurrence).
// Output: word count, min r, mean log2 r, histogram of log2(r), top-10 minima.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

static int L;
static int thr[70];
static unsigned long long mask, mod; // mask=2^L-1, mod=2^L
static unsigned long long pow3inv[70];
static unsigned long long minr=~0ULL, cnt=0;
static double sumlog=0;
static unsigned long long hist[600];       // bin width 0.25 in log2(r)
static unsigned long long top10[10];       // smallest r_w seen
static unsigned long long topword[10];     // their words (bits, L<=62)

static inline void record(unsigned long long r, unsigned long long word){
    cnt++;
    if(r<minr)minr=r;
    double lr=log2((double)r); sumlog+=lr;
    int b=(int)(lr*4.0); if(b<0)b=0; if(b>599)b=599; hist[b]++;
    // insert into top10 (ascending)
    for(int k=0;k<10;k++) if(r<top10[k]){
        for(int j=9;j>k;j--){top10[j]=top10[j-1];topword[j]=topword[j-1];}
        top10[k]=r; topword[k]=word; break;
    }
}

static void dfs(int i,int s,unsigned long long K,unsigned long long word){
    if(i==L){
        unsigned long long r=(unsigned long long)(((__uint128_t)(mod-K)*pow3inv[s])&mask);
        if(r==0)r=mod; // residue 0 -> realizer 2^L (degenerate; not expected for expanding words)
        record(r,word); return;
    }
    int ni=i+1;
    if(s   >=thr[ni]) dfs(ni,s,          K&mask, word);          // bit 0: K unchanged
    if(s+1 >=thr[ni]) dfs(ni,s+1,(3*K+(1ULL<<i))&mask, word|(1ULL<<i)); // bit1: K'=3K+2^i
}

int main(int argc,char**argv){
    L=argc>1?atoi(argv[1]):25;
    long double rho=log2l(2.0L)/log2l(3.0L);
    for(int i=1;i<=L;i++)thr[i]=(int)floorl(i*rho)+1;
    mod=(L>=63)?0:(1ULL<<L); mask=mod-1;
    for(int s=0;s<=L;s++){
        unsigned long long a=1;
        for(int k=0;k<s;k++)a=(unsigned long long)(((__uint128_t)a*3)&mask);
        unsigned long long inv=1;
        for(int it=0;it<7;it++)inv=(unsigned long long)(((__uint128_t)inv*(2-(__uint128_t)a*inv))&mask);
        pow3inv[s]=inv;
    }
    for(int k=0;k<10;k++)top10[k]=~0ULL;
    dfs(0,0,0,0);
    printf("L=%d expanding_words=%llu minr=%llu log2minr=%.4f meanlog2r=%.4f\n",
           L,cnt,minr,log2((double)minr),sumlog/cnt);
    printf("top10 smallest realizers (r, word-bits-msb-first):\n");
    for(int k=0;k<10&&top10[k]!=~0ULL;k++){
        printf("  r=%llu log2=%.3f word=",top10[k],log2((double)top10[k]));
        for(int b=0;b<L;b++)putchar((topword[k]>>b)&1?'1':'0');
        putchar('\n');
    }
    printf("histogram log2(r) [bin=0.25]: nonzero bins:\n");
    for(int b=0;b<4*L+8;b++)if(hist[b])printf("  %.2f: %llu\n",b/4.0,hist[b]);
    return 0;
}
