// Joint (low m' bits, spill s' bits) distribution of realizer residue mod 2^{M'}
// over weight-L words, via shadow theorem: = weight-M' words weighted by C_ext(k_v -> L).
// M' = m' + s'.  Tests 2-scale digit decorrelation of the letter series.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static int L, Mp, mp, sp;          // target weight L; shadow modulus M'=mp+sp
static double theta;
static u64 C[128][128];            // C[W][r] = #ways to extend state (W,r) to weight L
static u64 inv3pow[128];           // 3^{-r} mod 2^Mp
static u64 MASK;
static u64 *hist;                  // [low][spill] -> count, size 2^mp * 2^sp
static u64 Nshadow, Nleaf;
static u64 letters[128];
static u64 curS;                   // letter series mod 2^Mp (unsigned)
static u64 curW; static int curr;

static u64 powmod(u64 b, u64 e, u64 m){ // m = 2^Mp -> use mask
    u64 r=1; b&=MASK;
    while(e){ if(e&1) r=(u64)((u128)r*b&MASK); b=(u64)((u128)b*b&MASK); e>>=1; }
    return r;
}
static void dfs(){
    if(curW==Mp){
        // leaf: weight-Mp word, letters[0..curr)
        u64 r = (u64)((Mp>=64)?0:(MASK+1-curS)&MASK); // r = -S mod 2^Mp  (MASK+1 = 2^Mp)
        u64 low = r & ((1ULL<<mp)-1);
        u64 spill = (r>>mp) & ((1ULL<<sp)-1);
        // multiplicity: crossing letter aj >= a_last, state (Wprev+aj, k), then C-completion
        int k = curr;
        u64 a_last = letters[k-1];
        u64 Wprev = Mp - a_last;          // W_{k-1}
        u64 mult = 0;
        for(u64 aj=a_last; ; aj++){
            u64 Wj = Wprev + aj;
            if((double)Wj >= (double)k*theta - 1e-12) break;   // need Wj < k*theta
            if(Wj > (u64)L) break;
            mult += C[Wj][k];
            if(Wj + 1 > (u64)L) break;
        }
        hist[(low<<sp)|spill] += mult;
        Nshadow += mult; Nleaf++;
        return;
    }
    for(int a=1; a<=Mp-curW; a++){
        u64 W2=curW+a; int r2=curr+1;
        if((double)W2 >= (double)r2*theta - 1e-12) break;
        // add letter term: r index = r2, W_{r-1} = curW
        u64 term = (u64)((u128)(1ULL<<curW) * inv3pow[r2] & MASK); // curW<Mp<=62 ok
        curS = (curS + term) & MASK;
        letters[curr]=a; curW=W2; curr=r2;
        dfs();
        curW-=a; curr--;
        curS = (curS + MASK+1 - term) & MASK; // subtract mod 2^Mp
    }
}
int main(int argc,char**argv){
    L = argc>1?atoi(argv[1]):44;
    mp = argc>2?atoi(argv[2]):10;
    sp = argc>3?atoi(argv[3]):10;
    Mp = mp+sp;
    theta = log2(3.0);
    MASK = (Mp>=63)?~0ULL:((1ULL<<Mp)-1);
    // C table: completions to weight L. C[W][r]: from state weight W, r letters used.
    // fill backwards: C[L][r]=1 for all r? No: state (W,r) valid if W>=r*theta; completions append letters.
    memset(C,0,sizeof C);
    // PSC invariant: after r letters cumulative weight W satisfies W < r*theta.
    // C[W][r] = #ways to append letters reaching exactly weight L.
    for(int r=0;r<=L;r++) C[L][r] = (r==0 || (double)L < (double)r*theta-1e-12)?1:0;
    for(int W=L-1;W>=0;W--){
        for(int r=0;r<=L;r++){
            if(r>0 && (double)W >= (double)r*theta-1e-12){ C[W][r]=0; continue; } // invalid state (root exempt)
            u64 tot=0;
            for(int a=1;a<=L-W;a++){
                int r2=r+1; u64 W2=W+a;
                if((double)W2 >= (double)r2*theta-1e-12) break; // larger a only worse
                tot += C[W2][r2];
            }
            C[W][r]=tot;
        }
    }
    // sanity: total words = C[0][0]
    fprintf(stderr,"C[0][0]=%llu (expect ~N(L))\n",(u64)C[0][0]);
    // inv3: 3^{-1} mod 2^Mp = 3^{2^{Mp-2}-1}; then powers
    u64 e = (Mp>=3)?(1ULL<<(Mp-2)):1;
    u64 inv3 = powmod(3, e-1, MASK);
    inv3pow[0]=1;
    for(int r=1;r<128;r++) inv3pow[r]=(u64)((u128)inv3pow[r-1]*inv3&MASK);
    hist = calloc((size_t)1<<(mp+sp), sizeof(u64));
    curS=0;curW=0;curr=0;Nshadow=0;
    dfs();
    fprintf(stderr,"done. weighted N=%llu\n",Nshadow);
    // CONDITIONAL test: is spill uniform given low in various sets?
    u64 nbins=(u64)1<<(mp+sp);
    u64 nsp=(u64)1<<sp;
    // spill histogram conditioned on low < 2^{mp-d}, for d=0..mp
    printf("L=%d Mp=%d lowbits=%d spillbits=%d N=%llu\n",L,Mp,mp,sp,Nshadow);
    for(int d=0; d<=mp; d++){
        u64 T = (d==0)?1:(1ULL<<(mp-d));
        u64 *sh = calloc(nsp,8);
        u64 tot=0;
        for(u64 i=0;i<nbins;i++){
            u64 c=hist[i]; if(!c) continue;
            u64 low=i>>sp;
            if(low < T){ sh[i&(nsp-1)]+=c; tot+=c; }
        }
        if(tot<1000){ free(sh); continue; }
        long double chi=0, eu=(long double)tot/nsp;
        for(u64 b=0;b<nsp;b++){ long double dd=(long double)sh[b]-eu; chi+=dd*dd/eu; }
        long double mx=0; for(u64 b=0;b<nsp;b++){ long double r=fabsl((long double)sh[b]-eu)/sqrtl(eu); if(r>mx)mx=r; }
        printf("  low<2^%d (thr %.2e): n=%llu chi2=%.0f df=%llu maxdev=%.1f\n",
               mp-d, (double)((long double)T/(1ULL<<mp)), tot, (double)chi, nsp-1, (double)mx);
        free(sh);
    }
    int lc = mp<8?mp:8;
    u64 ncls=1ULL<<lc;
    long double sumchi=0; u64 ntest=0; long double maxchi=0;
    u64 *sh=calloc(nsp,8);
    for(u64 cls=0; cls<ncls; cls++){
        memset(sh,0,nsp*8); u64 tot=0;
        for(u64 i=0;i<nbins;i++){
            u64 c=hist[i]; if(!c) continue;
            u64 low=i>>sp;
            if((low>>(mp-lc))==cls){ sh[i&(nsp-1)]+=c; tot+=c; }
        }
        if(tot<2000) continue;
        long double chi=0, eu=(long double)tot/nsp;
        for(u64 b=0;b<nsp;b++){ long double dd=(long double)sh[b]-eu; chi+=dd*dd/eu; }
        sumchi+=chi; ntest++; if(chi>maxchi)maxchi=chi;
    }
    printf("  lowtop-class(2^%d=%llu) spill-chi2: mean=%.0f max=%.0f df=%llu tests=%llu\n",
           lc,ncls,(double)(ntest?sumchi/ntest:0),(double)maxchi,nsp-1,ntest);
    free(sh);
    return 0;
}
