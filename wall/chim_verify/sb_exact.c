#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
// Exact SB(m,B) = #{x<2^B odd : tau_PSC(x)>=m}
// = sum_{p in PSC-j prefixes} sum_{tau in (B-j)-bit tail prefixes, H-valid}
//     [spill(tau)<2^{B-j}] * Ext(H_after_tau, m-B, phase B)
// where spill determined by first B-j tail bits; Ext = killed-chain continuation count.
// We compute Ext via normalized DP per (H,phase) -- but need ACTUAL counts not rates.
// N_s ~ lambda^s * phi(H): use long double DP exact for s<=~60 (counts ~2^57 fit in u64/ld).
#define ELO 0
#define EHI 200
static double gamma;
static int fl[4096];
// Ext[H][pos-phase]: count of length-s continuations. Compute table Ext_s(H,pos) for pos=B..B+s.
// pos = absolute position where tail continues; increments e_u=floor(g(u+1))-floor(g u) at abs pos.
// We need Ext(H_start, s, abs_pos): #strings length s keeping H>=1, e_u = fl[pos+u]-fl[pos+u-1].
// DP backwards: ways[u][H] for u=0..s at fixed pos.
// For each needed (pos=B fixed, s=m-B) compute ways[H][s] via forward DP storing all u? 
// Simpler: forward DP per prefix-state is too slow. Instead compute Ext table once per (B,m):
// Ext(H,s) for the SPECIFIC pos=B, all s<=m-B: DP over u=0..m-B, ways_u(H).
// Store ways at each u: ext[u][H] = #ways to survive u steps ending at H -- then Ext(H0,s)=sum over paths...
// Actually Ext(H0,s) = total survivors length s from H0 = (M^s 1)(H0) -- compute via DP vectors.
// We need Ext for MANY H0 (one per tau-prefix) -- compute full table: dp[u][H] = #ways at step u at height H (from ALL starts?) no--
// Do: for the fixed pos sequence e_1..e_{m-B}, compute T_u = transfer; Ext(H0,s) = sum_H (prod matrices)(H0,H).
// Equivalent: forward DP f_u(H) = #ways length u ending at H summed over starts weighted delta -- 
// We want Ext(H0,s) for each H0: run DP BACKWARD from u=s: g_u(H)=#ways to survive steps u+1..s from height H at step u.
// g_s(H)=1 for H>=1; g_u(H)=sum_b [H+b-e_{u+1}>=1] g_{u+1}(H+b-e_{u+1}). Then Ext(H0,s)=g_0(H0).
// Compute g_u for u=0..s-1, H=1..EHI. Counts can be huge -> use long double.
static long double g[2100][EHI+1]; // g[u][H], u=0..s
// phase pos: increments e_{u} uses abs position pos0+u where pos0=B (tail start abs pos j+B'=B... )
// careful: tail bit index u=1.. corresponds abs position B+u-1? We'll define: after B prefix bits (abs pos 0..B-1),
// tail positions abs B, B+1, ..., m-1. H_{B+u} uses e = fl[B+u]-fl[B+u-1]... wait fl[t]=floor(gamma*t).
// H_t = o_t - fl[t]... earlier E_t = o_t - floor(gamma t) >=1, transition E_{t+1}=E_t + b_{t+1}? - (fl[t+1]-fl[t])
// Let me re-derive: bit w_t appended at position t (0-indexed) -> o_{t+1}=o_t+w_t? indexing...
// From ekill.c convention: E_t = o_t - floor(gamma*t), o_t = ones in first t bits (positions 0..t-1).
// Appending bit at position t: o_{t+1}=o_t+b; E_{t+1}=o_{t+1}-fl[t+1]=E_t + b - (fl[t+1]-fl[t]).
// e increment at step t->t+1: de_t = fl[t+1]-fl[t] in {0,1}.
// For tail: abs positions B..m-1 are bits; after processing bit at abs pos q, time q+1.
// Continuation from height H_B at abs pos B: for q=B..m-1: E_{q+1}=E_q + b_q - (fl[q+1]-fl[q]).
// So e for step q->q+1 = fl[q+1]-fl[q]. In g_u indexing: u steps remaining, current abs pos = B+(s-u)... 
// We'll just compute g backward: at "time" q (abs pos, q from m-1 down to B), g_q(H)=#ways for bits q..m-1.
// g_m(H)=1; g_q(H)=sum_b [H+b-(fl[q+1]-fl[q])>=1] * g_{q+1}(H+b-(fl[q+1]-fl[q])).
// Ext(H_B, m-B) = g_B(H_B). s=m-B.
int main(int argc,char**argv){
    int m = argc>1?atoi(argv[1]):30;
    int B = argc>2?atoi(argv[2]):16;
    int j = argc>3?atoi(argv[3]):8;
    gamma = log(2.0)/log(3.0);
    for(int t=0;t<4096;t++) fl[t]=(int)floor(gamma*t+1e-9);
    int s = m-B; // tail length after B bits... wait: total word m bits; prefix j? 
    // CAREFUL: our split is at j for prefixes, but spill determined by first B-j tail bits,
    // then Ext from abs pos B to m. So: prefixes length j; middle bits j..B-1 (count B-j) determine spill;
    // Ext covers abs pos B..m-1 (m-B bits). H must survive ALL positions -- middle bits also kill!
    // So enumeration: prefixes j (PSC-valid), middle B-j bits (H-valid from H_j, phase j),
    // spill V accumulated; then Ext(H_B, m-B, phase B).
    // V: spill = (r_w - r_p)/2^j mod 2^{m-j}; contributions from bits at abs pos q>=j: (b_q+v_q)*2^{q-j}.
    // For V mod 2^{B-j}: bits q>=B contribute 2^{q-j}>=2^{B-j} ==0 mod 2^{B-j} -- frozen after pos B-1.
    // v_q = T^q(R_q) mod 2 where R_q = residue mod 2^{q+1}... need R_q -- depends on r_p and accumulated V.
    // R_q mod 2^{q+1}: for q>=j, R_q = r_p + 2^j * V_{q-j} where V_{q-j} = spill so far mod 2^{q-j+1}?
    // We'll track V mod 2^{B-j} AND enough to compute v_q: v_q needs R_q mod 2^{q+1}.
    // R_q mod 2^{q+1} = r_p + 2^j*(V mod 2^{q+1-j}). For q<=B-1: q+1-j <= B-j -> V mod 2^{B-j} suffices. GOOD.
    // For q>=B: frozen, v_q irrelevant for V but R_q still evolves for... nothing (Ext is H-only). OK.
    // So during middle bits q=j..B-1 we need V mod 2^{B-j} and r_p (full j-bit residue) to compute v_q.
    // v_q = T^q(r_p + 2^j * Vcur) mod 2 where Vcur = current spill (mod 2^{B-j} enough for q<B).
    //   = parity of orbit of R_q = r_p + 2^j Vcur -- compute T^q of that -- EXPENSIVE per step.
    //   But note: T^q(r_p + 2^j V) mod 2 -- the orbit mod 2 at time q depends on R_q mod 2^{q+1}.
    //   R_q mod 2^{q+1} = r_p + 2^j*(V mod 2^{q+1-j}) -- for q<B this is r_p + 2^j*(V mod 2^{B-j}).
    //   Then T^q(that) mod 2: simulate q steps of T on the (q+1)-bit number -- O(q) per eval.
    //   Total cost: prefixes N(j) * 2^{B-j} * (B-j)*O(B) -- for j=8,B=16: 64*256*8*16~2M ok. j=10,B=20:~10M ok.
    fprintf(stderr,"setup: m=%d B=%d j=%d s=%d\n",m,B,j,s);
    // Build g table backward for abs pos B..m
    for(int H=1;H<=EHI;H++) g[m][H]=1.0L;
    for(int q=m-1;q>=B;q--){
        int de = fl[q+1]-fl[q];
        for(int H=1;H<=EHI;H++){
            long double tot=0;
            for(int b=0;b<=1;b++){
                int H2=H+b-de;
                if(H2>=1 && H2<=EHI) tot+=g[q+1][H2];
            }
            g[q][H]=tot;
        }
    }
    // Now enumerate j-prefixes: all bit strings length j keeping E>=1 (positions 0..j-1)
    // For each prefix: r_p (residue mod 2^j), H_j, o_j not needed (phase abs).
    // Then enumerate middle bits q=j..B-1 (B-j bits) keeping E>=1, tracking V mod 2^{B-j}.
    // V update at abs pos q (appending bit b at position q): spill contribution (b+v_q)*2^{q-j}
    //   v_q = T^q(R_q) mod 2, R_q = r_p + 2^j * V_before?? -- R_q is residue BEFORE appending bit q?
    // Append rule: r_{w.b} = r_w + (b+v(w))*2^t, t=current length=q, v(w)=T^q(r_w) mod 2.
    // r_w at length q = r_p + 2^j * V_q where V_q = spill accumulated over positions j..q-1.
    // So at step q (0-indexed abs pos), BEFORE choosing bit: R_q = r_p + 2^j V_q (mod 2^{q+1} relevant).
    // V_q mod 2^{B-j}: contributions so far. R_q mod 2^{q+1}: = r_p + 2^j*(V_q mod 2^{q+1-j}).
    // For q in [j,B): q+1-j <= B-j OK.
    // After choosing b_q: V_{q+1} = V_q + (b_q+v_q)*2^{q-j}  (mod 2^{B-j} suffices for q<B)
    // H update: E_{q+1}=E_q + b_q - de_q, de_q=fl[q+1]-fl[q].
    // At q=B-1 done middle; H_B known; Ext=g[B][H_B]; spill condition V_B < 2^{B-j}.
    // Wait -- V_B = spill after positions j..B-1 = V mod 2^{B-j} final. Condition V_B < 2^{B-j}.
    // But V_{q+1} formula adds (b_q+v_q)*2^{q-j}: at q=B-1 adds *2^{B-1-j} -- within modulus. Good.
    // Hmm but spill V should accumulate contributions for ALL tail positions j..m-1; positions >=B
    // contribute multiples of 2^{B-j} == 0 mod 2^{B-j}. And v_q for q>=B doesn't affect V mod 2^{B-j}. GOOD.
    long double SB=0;
    // prefix enumeration via recursion
    // state: pos q (0..j-1 for prefix), E, r (residue mod 2^q), and we need v_q during prefix too!
    // During prefix positions q<j: r_q evolves by append rule needing v_q = T^q(r_q) mod 2.
    // r_q mod 2^{q+1} needed -- we track r mod 2^j (full) -- for q<j, r_q < 2^q <= 2^j fine, but
    // append produces r_{q+1} mod 2^{q+1} -- track r as integer mod 2^j (bits above q are 0 anyway).
    // v_q = T^q(r_q) mod 2: r_q < 2^q
