// Spill decorrelation test -- the recursion's actual object.
// Ensemble: ALL weight-m PSC words v with r_v < 2^B  (r_v = -S_v mod 2^m).
// spill_v = bits [m, m+s) of R_v = (-S_v) mod 2^L,  L >> m.
// Question: is spill_v ~ uniform over 2^s classes?  (=> O_{L-m}(c_v) typical => defect~1)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static int m, L, s;
static double theta;
static u128 MASKL;
static u128 inv3pow[128];
static u64 curW; static int curr;
static u128 curS;   // letter series mod 2^L
static u64 *shist;  // spill histogram, 2^s bins
static u64 *shistB[64]; static u64 *thistB[64]; static u64 *mhistB[64];
static u64 *fhist[16]; static u64 ftot[16]; static int BF[16]; // fixed-B conditioning
static u64 totB[64], totAll;
static u64 nsmall;
static u64 minrv = ~0ULL;
static int minletters[256], minlen=0;
static int curl[256];
static u64 smallhist[80];   // count of words with rv < 2^b, b=0..79

static u128 powmod(u128 b, u64 e){
    u128 r=1; b&=MASKL;
    while(e){ if(e&1) r=(u128)((u128)r*b&MASKL); b=(u128)((u128)b*b&MASKL); e>>=1; }
    return r;
}
static void dfs(){
    if(curW==m){
        // R = -S mod 2^L
        u128 R = (MASKL+1 - (curS&MASKL)) & MASKL;
        u64 rv = (u64)(R & ((((u128)1)<<m)-1));
        u64 spill = (u64)((R>>m) & ((((u128)1)<<s)-1));
        u64 top = (u64)((R>>(L-s)) & ((((u128)1)<<s)-1));
        int mm = m + (L-m-s)/2; if(mm<0)mm=0; if(mm+s>L)mm=L-s;
        u64 mid = (u64)((R>>mm) & ((((u128)1)<<s)-1));
        totAll++; shist[spill]++;
        // condition on r_v < 2^B : B = m-d -> rv < 2^{m-d} -> top d bits of rv zero
        for(int j=0;j<16;j++){ int B=BF[j]; if(B>0 && B<m && rv < (1ULL<<B)){ fhist[j][spill]++; ftot[j]++; } }
        for(int d=1; d<=40 && d<m; d++){
            u64 B = m-d;
            if(B>=64) continue;
            if(rv < (1ULL<<B)){ shistB[d][spill]++; thistB[d][top]++; mhistB[d][mid]++; totB[d]++; }
        }
        if(rv < (1ULL<<(m>14?14:0))) nsmall++;
        if(rv < minrv){ minrv=rv; minlen=curr; memcpy(minletters,curl,curr*sizeof(int)); }
        if(rv) { int b=63-__builtin_clzll(rv); if(b<79) smallhist[b]++; } // rv in [2^b,2^{b+1})
        return;
    }
    for(int a=1; a<=(int)(m-curW); a++){
        u64 W2=curW+a; int r2=curr+1;
        if((double)W2 >= (double)r2*theta - 1e-12) break;
        u128 term = (u128)((((u128)1)<<curW) * inv3pow[r2] & MASKL);
        curS = (curS + term) & MASKL;
        curW=W2; curr=r2; curl[curr-1]=a;
        dfs();
        curW-=a; curr--;
        curS = (curS + MASKL+1 - term) & MASKL;
    }
}
int main(int argc,char**argv){
    m = argc>1?atoi(argv[1]):20;
    L = argc>2?atoi(argv[2]):44;
    s = argc>3?atoi(argv[3]):10;
    theta = log2(3.0);
    MASKL = (((u128)1)<<L)-1;
    // inv3 = 3^{-1} mod 2^L = 3^{2^{L-2}-1}; ord(3)=2^{L-2} for L>=3
    // inv3 = 3^{-1} mod 2^L. For even L: 2^L == 1 mod 3, so x=(2^{L+1}+1)/3 gives 3x=2^{L+1}+1==1 mod 2^L... check: 3x=2^{L+1}+1, mod 2^L = 1. For odd L use powmod fallback.
    u128 inv3;
    if(L%2==0){ inv3 = ((((u128)1)<<(L+1))+1)/3; }
    else { u64 e = 1ULL<<(L-2); inv3 = powmod(3, e-1); }
    inv3pow[0]=1;
    for(int r=1;r<128;r++) inv3pow[r]=(u128)((u128)inv3pow[r-1]*inv3&MASKL);
    shist = calloc(1ULL<<s,8);
    for(int d=0;d<64;d++){ shistB[d]=calloc(1ULL<<s,8); thistB[d]=calloc(1ULL<<s,8); mhistB[d]=calloc(1ULL<<s,8); }
    int bfl[]={10,14,18,22,26,30,34,38,-1};
    for(int j=0;j<16;j++){ BF[j]= bfl[j<8?j:7]; fhist[j]=calloc(1ULL<<s,8); ftot[j]=0; if(j>=8)BF[j]=-1; }
    curS=0;curW=0;curr=0;
    dfs();
    fprintf(stderr,"m=%d L=%d: weight-%d words=%llu\n",m,L,m,totAll);
    printf("MINRV m=%d: min=%llu (2^%.3f) words=%llu\n",m,minrv,log2((double)minrv),totAll);
    printf("  argmin letters(%d):",minlen);
    for(int i=0;i<minlen;i++) printf(" %d",minletters[i]);
    printf("\n");
    // cumulative counts below powers of two
    {
        u64 cum=0; printf("SMALLRV m=%d:",m);
        for(int b=0;b<40 && b<m;b++){ cum+=smallhist[b]; if(cum) printf(" <2^%d:%llu",b+1,cum); }
        printf("\n");
    }
    // spill uniformity overall
    {
        long double eu=(long double)totAll/(1ULL<<s), chi=0;
        for(u64 b=0;b<(1ULL<<s);b++){ long double dd=(long double)shist[b]-eu; chi+=dd*dd/eu; }
        printf("ALL: n=%llu chi2=%.0f df=%llu\n",totAll,(double)chi,(1ULL<<s)-1);
    }
    for(int d=1; d<m && d<=12; d++){
        u64 n=totB[d]; if(n<500) continue;
        long double eu=(long double)n/(1ULL<<s), chi=0, mx=0;
        for(u64 b=0;b<(1ULL<<s);b++){
            long double dd=(long double)shistB[d][b]-eu; chi+=dd*dd/eu;
            long double r=fabsl((long double)shistB[d][b]-eu)/sqrtl(eu); if(r>mx)mx=r;
        }
        printf("r_v<2^%d: n=%llu chi2=%.0f df=%llu maxdev=%.1f\n",m-d,n,(double)chi,(1ULL<<s)-1,(double)mx);
    }
    for(int d=1; d<m && d<=10; d++){
        u64 n=totB[d]; if(n<2000) continue;
        long double eu=(long double)n/(1ULL<<s), chi=0, mx=0;
        for(u64 b=0;b<(1ULL<<s);b++){
            long double dd=(long double)thistB[d][b]-eu; chi+=dd*dd/eu;
            long double r=fabsl((long double)thistB[d][b]-eu)/sqrtl(eu); if(r>mx)mx=r;
        }
        printf("TOP r_v<2^%d: n=%llu chi2=%.0f df=%llu maxdev=%.1f\n",m-d,n,(double)chi,(1ULL<<s)-1,(double)mx);
    }
    for(int d=1; d<m && d<=10; d++){
        u64 n=totB[d]; if(n<2000) continue;
        long double eu=(long double)n/(1ULL<<s), chi=0, mx=0;
        for(u64 b=0;b<(1ULL<<s);b++){
            long double dd=(long double)mhistB[d][b]-eu; chi+=dd*dd/eu;
            long double r=fabsl((long double)mhistB[d][b]-eu)/sqrtl(eu); if(r>mx)mx=r;
        }
        printf("MID r_v<2^%d: n=%llu chi2=%.0f df=%llu maxdev=%.1f\n",m-d,n,(double)chi,(1ULL<<s)-1,(double)mx);
    }
    for(int j=0;j<8;j++){
        u64 n=ftot[j]; if(n<500) continue;
        long double eu=(long double)n/(1ULL<<s), chi=0, mx=0;
        for(u64 b=0;b<(1ULL<<s);b++){
            long double dd=(long double)fhist[j][b]-eu; chi+=dd*dd/eu;
            long double r=fabsl((long double)fhist[j][b]-eu)/sqrtl(eu); if(r>mx)mx=r;
        }
        printf("FIXEDB r_v<2^%d: n=%llu chi2=%.0f df=%llu maxdev=%.1f\n",BF[j],n,(double)chi,(1ULL<<s)-1,(double)mx);
    }
    return 0;
}
