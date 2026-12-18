// Excursion decomposition of survivor words at regeneration points (E_t == 1).
// Measure: #excursions, and decorrelation of per-excursion normalized
// contributions to the realizer sum mod 2^K.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static double gam=0.6309297535714574;
static int N, K;
static u64 inv3p[512]; // 3^{-j} mod 2^K for j up to 512
static u64 modK;
static int w[80];
// stats
static long long nwords=0, nexcur=0;
static long long hist_exc[40]; // distribution of excursion count per word
static long long ctab[1<<16];  // c mod 2^16 histogram (K>=16)
static long long lenhist[40];
// consecutive-excursion joint: (c_{j-1} mod 16, c_j mod 16) -> chi2 test
static long long joint[16][16];
static long long jointtot=0;

static void analyze(int nodd){
    // compute E profile, find regeneration times (E_t==1), split
    int W=0; int reg[90]; int nreg=0;
    int olist[80]; int no=0;
    // recompute odd positions and E_t from w[]
    int E[90];
    for(int t=0;t<N;t++){
        W+=w[t];
        int fl=(int)(gam*(t+1)+1e-9);
        E[t]=W-fl;
        if(w[t]){olist[no++]=t;}
    }
    // regeneration: positions t (0-indexed bit index boundary) where E_t==1
    // excursion boundaries at indices t+1 for those t
    reg[0]=-1; nreg=1; // start before bit 0
    for(int t=0;t<N-1;t++) if(E[t]==1){reg[nreg++]=t;}
    // excursions: [reg[j]+1, reg[j+1]] bit ranges; last ends at N-1
    int nex=nreg;
    nexcur+=nex; nwords++;
    hist_exc[nex<40?nex:39]++;
    // per-excursion normalized contribution:
    // c_j = sum over odds o in excursion, of 2^{o - start} * 3^{-(k - kstart)} mod 2^K
    // where k is global odd index, kstart = #odds before excursion start
    long long prevc=-1;
    for(int j=0;j<nex;j++){
        int start=reg[j]+1;
        int end=(j+1<nex)?reg[j+1]:N-1;
        int len=end-start+1;
        lenhist[len<40?len:39]++;
        // count odds before start
        int kb=0; while(kb<no && olist[kb]<start) kb++;
        // kb = index of first odd in excursion (0-based in olist)
        u64 c=0; int cnt=0;
        for(int ii=kb; ii<no && olist[ii]<=end; ii++){
            int relo=olist[ii]-start; // relative position within excursion
            int relk=ii-kb;           // relative odd index (0-based)
            // term: 2^{relo} * 3^{-(relk+1)}  -- normalize first odd to k=1
            u64 term = ((u64)1<<relo) * inv3p[relk+1];
            c=(c+term)&modK;
            cnt++;
        }
        ctab[c&0xFFFF]++;
        if(cnt>0 && len>2){
        }
        if(prevc>=0 && cnt>0){
            joint[prevc&15][c&15]++; jointtot++;
        }
        if(cnt>0) prevc=c; // only chain non-empty excursions
    }
}

static int opos[80], nodd_g;
static void dfs(int t,int W){
    if(t==N){ analyze(nodd_g); return; }
    for(int b=0;b<=1;b++){
        int W2=W+b,fl=(int)(gam*(t+1)+1e-9);
        if(W2-fl<1)continue;
        w[t]=b;
        dfs(t+1,W2);
    }
}
int main(int argc,char**argv){
    N=atoi(argv[1]); K=atoi(argv[2]);
    modK=(K>=64)?~0ULL:((1ULL<<K)-1);
    u64 inv=1; for(int b=1;b<K;b++) inv=inv*(2-3*inv);
    inv3p[0]=1; for(int j=1;j<512;j++) inv3p[j]=(u128)inv3p[j-1]*inv&modK;
    dfs(0,0);
    printf("N=%d words=%lld avg_excursions=%.2f\n",N,nwords,(double)nexcur/nwords);
    printf("excursions-per-word histogram:\n");
    for(int i=1;i<20;i++) if(hist_exc[i]) printf("  %2d: %lld\n",i,hist_exc[i]);
    printf("excursion-length histogram:\n");
    for(int i=1;i<20;i++) if(lenhist[i]) printf("  %2d: %lld\n",i,lenhist[i]);
    // uniformity of c mod 2^16
    long long tot=0; int nonzero=0;
    for(int i=0;i<65536;i++){tot+=ctab[i]; if(ctab[i])nonzero++;}
    double expct=(double)tot/65536, chi=0;
    for(int i=0;i<65536;i++){double d=ctab[i]-expct; chi+=d*d/expct;}
    printf("c mod 2^16: populated=%d/65536 chi2/df=%.2f (1=uniform)\n",nonzero,chi/65535);
    // consecutive independence: joint 4-bit table vs product
    double chi2=0; int df=0;
    long long row[16]={0},col[16]={0};
    for(int a=0;a<16;a++)for(int b=0;b<16;b++){row[a]+=joint[a][b];col[b]+=joint[a][b];}
    for(int a=0;a<16;a++)for(int b=0;b<16;b++){
        double e=(double)row[a]*col[b]/jointtot;
        if(e>0.5){double d=joint[a][b]-e; chi2+=d*d/e; df++;}
    }
    printf("consecutive-exc c mod16 independence: chi2/df=%.2f (1=independent)\n",chi2/df);
    return 0;
}
