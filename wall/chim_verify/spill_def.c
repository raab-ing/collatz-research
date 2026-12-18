#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
// Exact spill distribution for DEFECTIVE tails.
// Setup: word length m; B-prefix residue RB in [0,2^B) (a B-survivor);
// extension positions q=B..m-1 (s=m-B bits). Spill W = sum_{q>=B}(b_q+v_q)*2^{q-B}
// mod 2^{m-B}; v_q = T^q(R_q) mod 2, R_q = RB + 2^B * W_{q-B} (mod 2^{q+1}).
// W mod 2^{Bp} determined by first Bp extension bits; v_q computable from
// (RB, W mod 2^{Bp}) for q < B+Bp. After Bp steps weight by Ext(H, s-Bp, phase B+Bp).
// DP over (H, W mod 2^Bp) for first Bp steps -> exact counts per spill value.
#define ELO 1
#define EHI 80
static int fl[8192];
static double gamma;
typedef unsigned long long u64;
static u64 Tstep(u64 v){ return (v&1)?(3*v+1)/2:v/2; }
// v_q = parity of T^q(R) : simulate q steps on R (R < 2^{q+1})
static int vpar(u64 R,int q){ u64 v=R; for(int i=0;i<q;i++) v=Tstep(v); return v&1; }
// Ext(H0, s, abs_pos): #bit-strings length s keeping H>=1, increments fl[pos+u]-fl[pos+u-1]
// computed by backward DP; returns double count.
static double Ext_tab[8192][EHI+1]; // Ext_tab[pos][H] for remaining steps -- too big; do per-call DP
// Instead: precompute backward ways g_u[H] for the SPECIFIC (pos0=B+Bp, s=m-B-Bp)
// g_{s}(H)=1; g_u(H)=sum_b [H+b-de>=1] g_{u+1}(H+b-de), de=fl[pos0+u]-fl[pos0+u-1]... careful indexing
// positions: extension bit index i=0..s-1 corresponds abs pos q=B+i; after processing, time q+1.
// H_{q+1}=H_q + b_q - (fl[q+1]-fl[q]). For remaining steps after Bp: abs pos q=B+Bp..m-1.
// de at step q->q+1 = fl[q+1]-fl[q].
// We'll compute g[q][H] = #ways for positions q..m-1 given height H at time q (before bit q).
// g[m][H]=1 for H>=1; g[q][H]=sum_b [H+b-(fl[q+1]-fl[q])>=1]*g[q+1][H+b-de].
// Need g[B+Bp][H] for H=1..EHI. s_ext = m-(B+Bp) steps.
static double g[8192][EHI+1];
int main(int argc,char**argv){
    int B=argc>1?atoi(argv[1]):16;   // split position
    int m=argc>2?atoi(argv[2]):40;   // total word length
    int Bp=argc>3?atoi(argv[3]):12;  // spill modulus bits
    int nRB=argc>4?atoi(argv[4]):20; // #sample RB values
    gamma=log(2.0)/log(3.0);
    for(int t=0;t<8192;t++) fl[t]=(int)floor(gamma*t+1e-9);
    int s=m-B;
    // backward Ext table for positions B+Bp..m-1 (only need g at q=B+Bp)
    for(int H=1;H<=EHI;H++) g[m][H]=1.0;
    for(int q=m-1;q>=B+Bp;q--){
        int de=fl[q+1]-fl[q];
        for(int H=1;H<=EHI;H++){
            double tot=0;
            for(int b=0;b<=1;b++){int H2=H+b-de; if(H2>=1&&H2<=EHI)tot+=g[q+1][H2];}
            g[q][H]=tot;
        }
    }
    // Now for each sampled RB (must be a valid B-survivor residue -- we accept any odd RB<2^B
    // and check H_B via its own parity word? For the extension DP we need H_B = height at pos B
    // which depends on the FULL prefix word, not just RB. BUT: RB determines the parity word!
    // RB mod 2^B -> parity word of RB's orbit -> H_B computable. Also need H_B>=1 (RB in S_B).
    // Additionally the v_q for q>=B uses R_q = RB + 2^B W -- RB is the residue mod 2^B but the
    // TRUE residue mod 2^{q+1} = RB + 2^B*(W mod 2^{q+1-B}) -- consistent.
    // However: is RB (as integer <2^B) the same as the B-prefix residue r_p? YES r_p in [0,2^B).
    // And H_B for prefix = E_B of that prefix's parity word = o_B - fl[B] where o_B=ones in
    // first B parities of RB -- compute by simulating RB.
    // Sample RB: odd values <2^B that are B-survivors -- to keep it simple use RB = small survivors
    // found by scan, or just take RB = x for x in a list. For decorrelation test, ANY RB works
    // as boundary condition (defective family parametrized by (RB,H_B)). We need H_B>=1 i.e. RB
    // survives B steps -- check.
    int vmod=1<<Bp;
    // DP arrays: dp[H][W]
    static double dp[EHI+1][1<<14], ndp[EHI+1][1<<14]; // W up to 2^14
    if(Bp>14){fprintf(stderr,"Bp>14 too big\n");return 1;}
    double tot_spill[1<<14]; memset(tot_spill,0,sizeof tot_spill);
    double tot_all=0;
    int tested=0;
    // generate candidate RBs: odd x<2^B surviving B steps -- scan
    // for speed, scan x=1,3,5,... collect first nRB survivors
    u64 lim=1ULL<<B;
    for(u64 x=1;x<lim && tested<nRB;x+=2){
        // check x survives B steps (PSC)
        u64 v=x;int o=0,alive=1;
        for(int i=0;i<B;i++){int bit=v&1;o+=bit; if(o<fl[i+1]+1){alive=0;break;} v=Tstep(v);}
        if(!alive)continue;
        // H_B = o_B - fl[B] -- o after B bits: recompute o_B = ones in first B parities
        v=x;o=0;for(int i=0;i<B;i++){o+=v&1;v=Tstep(v);} int HB=o-fl[B];
        if(HB<1)continue;
        tested++;
        // DP over first Bp extension bits
        memset(dp,0,sizeof dp); dp[HB][0]=1.0;
        for(int u=0;u<Bp;u++){
            int q=B+u; // abs pos of this extension bit
            int de=fl[q+1]-fl[q];
            memset(ndp,0,sizeof ndp);
            // precompute vp[W] once per u (depends only on W, not H)
            static int vp[1<<14];
            for(int W=0;W<vmod;W++){
                int sh=q+1-B; if(sh>Bp)sh=Bp; if(sh<0)sh=0;
                u64 Wpart = W & ((sh>=63)?~0ULL:((1ULL<<sh)-1));
                u64 Rq = (x + (Wpart<<B)) & ((q+1>=63)?~0ULL:((1ULL<<(q+1))-1));
                vp[W]=vpar(Rq,q);
            }
            for(int H=1;H<=EHI;H++)for(int W=0;W<vmod;W++){
                double val=dp[H][W]; if(val==0)continue;
                int vq=vp[W];
                for(int b=0;b<=1;b++){
                    int H2=H+b-de; if(H2<1||H2>EHI)continue;
                    int W2=(W + (((b+vq)&1)<<u)) & (vmod-1);
                    ndp[H2][W2]+=val;
                }
            }
            memcpy(dp,ndp,sizeof dp);
        }
        // weight by Ext g[B+Bp][H]
        for(int H=1;H<=EHI;H++)for(int W=0;W<vmod;W++){
            double val=dp[H][W]; if(val==0)continue;
            double w=val*g[B+Bp][H];
            tot_spill[W]+=w; tot_all+=w;
        }
    }
    printf("B=%d m=%d Bp=%d s=%d tested_RB=%d total_weighted=%.3Le\n",B,m,Bp,s,tested,tot_all);
    // uniformity: expected per class = tot_all / 2^Bp ; chi2
    double uni=tot_all/vmod, chi2=0; int occ=0;
    for(int W=0;W<vmod;W++){ if(tot_spill[W]>0)occ++; double d=tot_spill[W]-uni; chi2+=d*d/uni; }
    printf("spill mod 2^%d: occupied=%d/%d chi2/df=%.3f (df~%d)\n",Bp,occ,vmod,chi2/(vmod-1),vmod-1);
    // zero-fiber proxy: P(W==0) vs 2^-Bp
    printf("P(W=0)=%.3Le vs uniform %.3Le ratio=%.3f\n",tot_spill[0]/tot_all,1.0/vmod,(tot_spill[0]/tot_all)*vmod);
    // top few / bottom few counts
    int printed=0;
    for(int W=0;W<vmod && printed<8;W++){ if(tot_spill[W]>0){printf("  W=%d: %.3Le (x%.2f)\n",W,tot_spill[W]/tot_all,(tot_spill[W]/tot_all)*vmod);printed++;} }
    return 0;
}
