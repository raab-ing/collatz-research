// minr_height.c — enumerate cone (coefficient-surviving) parity words of
// length N; for each compute least positive realizer r_w mod 2^N and the
// word's max meander height H = max_t (W_t - floor(t*gamma)).
// Report min r_w per height bucket AND cumulative min_r by H cap.
//
// Realizer: r_w == -sum_j 2^{o_j} * 3^{-j}  (mod 2^N), o_j = pos of j-th 1
// (0-indexed).  Least positive element; r==0 -> 2^N.
// Survival: W_t >= floor(t*gamma)+1 for all t=1..N  (rho_t >= 1).
//
// usage: ./minr_height N
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;

static int N;
static u64 MOD, MASK;
static double gam;
static int req[128], flg[128];
static u64 inv3, ip3[128];
static u64 pw2[128];

static int W, Hmax;
static u64 Sacc;
static u64 path;          // bit i = word[i]
static u64 best[128];     // min realizer among words whose maxH == h
static u64 bestAt[128];   // argmin word for bucket h
static u64 gmin, gminW;
static long long cnt;

static u64 modinv3(void){
    u64 x = 3;                       // 3*3 = 9 = 1 (mod 8)
    for(int i=0;i<8;i++) x *= (2 - 3*x);
    return x & MASK;
}

static void dfs(int t){
    if(t==N){
        cnt++;
        u64 r = (MOD - Sacc) & MASK;
        if(r==0) r = MOD;
        if(best[Hmax]==0 || r < best[Hmax]){ best[Hmax]=r; bestAt[Hmax]=path; }
        if(gmin==0 || r < gmin){ gmin=r; gminW=path; }
        return;
    }
    int tl = t+1;
    // bit 0 — survival must hold at EVERY prefix: W >= req[tl]
    if(W >= req[tl]){
        int H = W - flg[tl];
        int oh = Hmax; if(H>Hmax) Hmax=H;
        dfs(t+1);
        Hmax = oh;
    }
    // bit 1 (needs W+1 >= req[tl])
    if(W+1 >= req[tl]){
        int oh = Hmax;
        int H = (W+1) - flg[tl];
        if(H>Hmax) Hmax=H;
        W++; Sacc = (Sacc + pw2[t]*ip3[W]) & MASK; path |= (1ULL<<t);
        dfs(t+1);
        path &= ~(1ULL<<t);
        Sacc = (Sacc - pw2[t]*ip3[W]) & MASK;
        W--; Hmax = oh;
    }
}

int main(int argc,char**argv){
    N = atoi(argv[1]);
    gam = log(2.0)/log(3.0);
    MOD = (N>=64)? ~0ULL : (1ULL<<N);
    MASK = (N>=64)? ~0ULL : (MOD-1);
    for(int t=0;t<=N;t++){ flg[t]=(int)floor(gam*t+1e-9); req[t]=flg[t]+1; }
    req[0]=0;
    inv3 = modinv3();
    ip3[0]=1; for(int j=1;j<=N;j++) ip3[j]=(u64)((u128)ip3[j-1]*inv3 & MASK);
    for(int i=0;i<N;i++) pw2[i]=1ULL<<i;
    memset(best,0,sizeof best); gmin=0; cnt=0;
    dfs(0);
    printf("N=%d cone_words=%lld (log2=%.1f, exp=%.3f)\n",
           N,cnt,log2((double)cnt), log2((double)cnt)/N);
    printf("gmin=%llu  word=",(unsigned long long)gmin);
    for(int i=N-1;i>=0;i--) putchar((gminW>>i)&1?'1':'0');
    printf("\n");
    printf("H : min_r_w_at_exact_H   (argmin word)\n");
    for(int h=1;h<=N;h++)
        if(best[h]){
            printf("H=%2d  minr=%-14llu  w=",h,(unsigned long long)best[h]);
            for(int i=N-1;i>=0;i--) putchar((bestAt[h]>>i)&1?'1':'0');
            printf("\n");
        }
    printf("cumulative min_r(H<=h):\n");
    u64 run=0;
    for(int h=1;h<=N;h++){
        if(best[h] && (run==0 || best[h]<run)) run=best[h];
        if(best[h]||run) printf("  H<=%2d : %llu\n",h,(unsigned long long)run);
    }
    return 0;
}
