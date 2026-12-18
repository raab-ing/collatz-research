#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
// Killed E-chain: E_{t+1}=E_t + b_t - e_t, survive E>=1.
// e_t = floor(gamma(t+1))-floor(gamma t) in {0,1}; b_t in {0,1} free.
// Count survivors by (length, max height reached). Get hmax(B) tail.
// DP over height H (cap EHI). Track distribution of max-height.
#define EHI 4096
static double ways[200005][EHI]; // too big? use rolling
int main(){
    double gamma=log(2.0)/log(3.0);
    int B=300;
    // dp[h] = #ways to be at height h after t steps, having survived
    // we want distribution of RUNNING MAX height -> track via "record" DP:
    // simpler: for threshold h, count survivors whose path ever reaches >=h.
    // Do DP storing for each height the count, and separately count paths that hit >=HIT.
    // Approach: dp[h] current counts; each step, paths moving to h>=HIT flagged.
    // We'll compute for several HIT thresholds the fraction of B-survivors reaching HIT.
    int HITs[]={4,6,8,10,12,14,16,20,24,28,32};
    int nh=sizeof(HITs)/sizeof(int);
    // dp[h] = count at height h (survived so far, never exceeded... we track max via flag)
    // State: (h, hitflag) -> but hitflag per threshold. Instead: for each threshold separately is costly.
    // Do one DP tracking (h, m) where m=running max capped at EHI -- too big.
    // Alternative: DP over h only, and SEPARATELY count paths reaching each h via first-passage.
    // First-passage: F[t][h] = #paths first reaching height h at step t (surviving).
    // Then #survivors with max>=H = sum over t<=B, h>=H F[t][h]*Ext(h,B-t).
    // Ext(h,s)=#surviving continuations of length s from height h = dp_s[h] col sums.
    // Compute Ext via backward DP: Ext[s][h].
    static double ext[305][EHI];
    // ext[s][h] = number of length-s continuations from height h staying >=1
    // recurrence: ext[0][h]=1 for h>=1; ext[s][h]=sum_{b-e keeps >=1} ext[s-1][h']
    // e_t depends on t -> need forward time index. Do forward DP storing snapshots? 
    // e_t = fl(gamma(t+1))-fl(gamma t) depends on t -> Ext depends on start time.
    // For prefix reaching h at step t, continuation starts at time t with phase.
    // Simplify: compute forward dp[t][h] and record max via "ever >= H" using inclusion:
    // #survivors with max height >=H = total survivors - #survivors staying <=H-1... 
    // staying <=H-1 is a bounded-height killed walk -> DP with cap.
    // So: cappedDP[B][cap] = #survivors with all heights <= cap.
    // Then P(max>=H) = 1 - cappedDP[B][H-1]/N(B).
    // cappedDP: heights 1..cap, transitions b-e in {-1,0,+1} keeping 1<=h<=cap.
    for(int capi=0;capi<nh;capi++){
        int cap=HITs[capi]-1; // max allowed height = HIT-1 -> survivors with max<HIT
        if(cap<1)cap=1;
        double dp[EHI]; memset(dp,0,sizeof dp); dp[1]=1; // start height 1 at t=0? need E_0
        // Actually start: E_0 = 0 - floor(0) = 0? First step t=1: E_1=o_1-fl(1)=1-0=1 for bit1.
        // Initialize at t=0 with E_0=0 and apply step to t=1.
        memset(dp,0,sizeof dp); dp[0]=1; // E_0=0 (before first bit)
        double tot=0;
        for(int t=1;t<=B;t++){
            int e=(int)floor(gamma*t+1e-9)-(int)floor(gamma*(t-1)+1e-9);
            double nd[EHI]; memset(nd,0,sizeof nd);
            for(int h=0;h<=cap;h++){
                if(dp[h]==0)continue;
                for(int b=0;b<=1;b++){
                    int hn=h+b-e;
                    if(hn<1||hn>cap)continue; // killed if <1; capped if >cap (excluded from this count)
                    nd[hn]+=dp[h];
                }
            }
            memcpy(dp,nd,sizeof nd);
        }
        for(int h=1;h<=cap;h++)tot+=dp[h];
        printf("cap=%d (max height <=%d): survivors=%.3e\n",cap,cap,tot);
    }
    // total N(B) uncapped
    {
        int cap=EHI-1; double dp[EHI]; memset(dp,0,sizeof dp); dp[0]=1; double tot=0;
        for(int t=1;t<=B;t++){int e=(int)floor(gamma*t+1e-9)-(int)floor(gamma*(t-1)+1e-9);
            double nd[EHI];memset(nd,0,sizeof nd);
            for(int h=0;h<=cap;h++){if(!dp[h])continue;for(int b=0;b<=1;b++){int hn=h+b-e;if(hn<1||hn>cap)continue;nd[hn]+=dp[h];}}
            memcpy(dp,nd,sizeof nd);}
        for(int h=1;h<=cap;h++)tot+=dp[h];
        printf("UNCAPPED N(%d)=%.6e log2=%.3f (beta~%.4f)\n",B,tot,log2(tot),log2(tot)/B);
    }
    return 0;
}
