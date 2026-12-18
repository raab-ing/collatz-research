# Main-agent independent verifications (2026-12-15)
All load-bearing claims re-derived/checked independently of the proof subagents.

## 1. Grama-Xiao arXiv:2509.14009 Thm 3.1 — VERIFIED line-by-line
Real paper; Thm 3.1 conditioned LLT for (h,a)-lattice zero-mean walks, 2+δ moment.
Our walk (hbar=1, a=1-rho) satisfies all hypotheses (bounded => all moments).
Error ~ n^{-δ/(8(3+δ))} log n -> relative rate O(n^{-gamma}) every gamma<1/8 as δ->inf.
The doc's gamma<1/8 floor is CORRECT (saturated exponent, log n means 1/8 not attained).
Source: archive/data/grama-xiao-latex.txt.

## 2. Phi_{k,s} sigma-independence — VERIFIED to ~2e-16
Bridge conditioning pins up-count w0 => all paths equal weight sigma^{w0}(1-sigma)^{L-w0}
cancels in ratio D/C; twist H_t=w_t·alpha-t uses true alpha (sigma-free); Lemma BC gives
identical path sets. C_irr=C_rat=889949312454085 exactly at k=65,d=41.
=> Route B needs NO sigma_k->rho uniformity. "REMAINING uniformity" is Route-A-only.

## 3. Survival asymptotic P_x(tau>n) ~ V_desc(x)*c*n^{-1/2} — REPRODUCED
Independent runs (survival_dense.py) at fresh points:
  x=1.5,n=25000: P*sqrt(n)/V_desc = 0.66762
  x=2.5,n=20000: P*sqrt(n)/V_desc = 0.66745
Claimed c=0.66742; my h0 sum (K=4000 trunc) gave 0.66668 — consistent within truncation.
True limit likely ~0.6675-0.6676 (still +2e-5/1000-step drift). c cancels in bridge ratios.
V_desc = DESCENDING ladder renewal fn (slope ~2.477), NOT the ascending V in proof docs.

## 4. Meander exponent L^{-3/2} — VERIFIED via exact scaled DP
ballotPosWeight DP (mu-scaled, scratch/pinned_count_dp2.py, freecount_check.py):
  ballotWordCount(L)/mu^L * L^{3/2} -> ~10.89 (L=250..8000, converged)
  C(L,w0)/mu^L * L^{3/2} stable at fixed clearance x_L (V(x) profile, ~1.8-2.1)
Confirms Lemma A exponent; pinned version gives renewal profile G(x_L).

## 5. Bridge survival U_s/L law — VERIFIED structure
C(L,w0)/binom(L,w0)*L vs clearance x_L (scratch/bridge_survival_check.py):
  slope dU/dx_L = 3.44-3.45 = 1/E[H+], E[H+]~0.2894  =>  U_s ~ V(x_s)/E[H+]-ish
  U still drifting up ~10% L=2000->4000 (slow L^{-1/2} approach) — consistent.

## 6. Assembly convergence — VERIFIED
cst-assembly-track-ext2.json: |A| 0.134479->0.118430 over k=485..301994, 27 layers.
Increments small & decreasing in arithmetic run; deep CF records larger spacing-driven.

## 7. Lean Spitzer infrastructure — FOUND
literature/cst-2026/.../stern-brocot-delta2-cycles/lean4/CollatzAnalytic/:
  SpitzerBallotCore.lean: cPos_succ_eq recursion + wiener_hopf identity PROVEN.
  SpitzerBallotRenewalAndMeanderBound.lean: EFFECTIVE free-count bound
  ballotWordCount<=C*K^{-3/2}*2^{H2K}, normTail n<=24/sqrt(n) PROVEN.
  GAP (same as analytic Route A): local ballotPosWeight(K,a) asymptotic.

## Status of remaining gaps (unchanged, honest)
- Lemma B (twisted observable E_L[F]->E_inf[F]): SKETCH -> subagent 68dfc98a writing.
- Effective pinned-count/bridge local CLT (explicit C): -> subagents e2771a57 (survival GF)
  + 8474e785 (pinned LLT routes).

## 8. Bridge survival U_s LINEAR in clearance — STRONG confirmation (new)
Direct DP (scratch/pinned_sandwich_probe.py, L=6000, clearance sweep x_L=1.4..28.4):
  U = C(L,w0)/binom(L,w0)*L  =  0.6365 + 3.4550*x_L   (resid rms 0.033)
  slope 3.4550 vs 1/E[H+]=3.4554 (E[H+]=0.2894) — 4-digit match.
  Reproduces doc's measured U_s to <1%: U(x_3=0.524)=2.45 vs U_3=2.483;
  U(x_10=4.943)=17.72 vs U_10=17.697.
=> bridge survival is LINEAR in clearance x_s=rho(s+1)-2 over the certificate
   range s=3..15 — much simpler than a general renewal profile. Effective
   bound needs only slope+intercept control, not full V(x) shape.
   NOTE: still ~10% L-drift (L=2000->6000 not fully converged) — the LINEAR
   FORM is exact, absolute prefactor converges slowly.

## Bridge-survival U(L) convergence rate — MEASURED (Route A gamma confirmation)
U(L)=C(L,w0)/binom(L,w0)*L along ACTUAL records (k,d), L=k-1-s, w0=d-2, rational boundary k*w>t*d.
x_L=w0-L*rho -> x_s*=rho(s+1)-2 converges cleanly (delta=k-d*alpha -> 0).
Fit U=U_s+a_s/L is essentially EXACT (1/L^2 coeff negligible):
  s=3:  U_s=2.48325  a=-1.87    (doc U_3=2.483 confirmed)
  s=5:  U_s=6.72332  a=-12.60
  s=8:  U_s=13.33175 a=-41.64
  s=12: U_s=22.08362 a=-109.13
=> bridge survival converges at rate 1/L => |Phi_{k,s}-L_s|=O(1/L)=O(1/k) => gamma=1 CONFIRMED.
   Coefficient |a_s| grows with s (~hundreds at s=12); weights w_s dominated by s=3,4 (|w|=0.249,0.124).
   Effective C=sum|w_s|K_s expected ~tens-hundreds << C_max~2e5 at gamma=1. HUGE margin.
Script: scratch/measure_U_records.py

## Assembly C estimate + A_inf cross-validation (Route A)
Twist subagent fit Phi_{k,s}=L_s+K_s/L+O(L^-2) over last 8 ext2 records -> twist_Ls_Ks.json.
- |Phi_{k,s}-L_s|*L oscillates bounded (~29-31 for s=3), STABLE/decreasing at deep records
  (24727->301994: s=3 30.98->28.59). Quasi-periodic residue does NOT grow -> K_s/L uniform bound viable.
- C_empirical = sum_s |w_s|*|K_s| = 13.02   (w_s exact: s=3 .249, s=4 .124, s=13-15 ~0)
- A_inf predicted = sum w_s L_s = (-0.01618,+0.11730), |A_inf|=0.118407
  MATCHES independent A(k)=A_inf+C/k fit: A_inf~(-0.01619,+0.11730), |A_inf|~0.11841. STRONG cross-check.
- Margin: C_emp~13 vs C_max(gamma=1)=2.0e5 -> ~15000x. Even K_s 100x loose -> C~1300, still 150x.
- gamma landscape: need gamma>=~0.45 for ANY margin (C_max(0.4)=4.7<C_emp); gamma=1 gives max room.
VERDICT: Route A effective bound |Phi-L_s|<=K_s/L with K_s~O(10-60) empirical -> C~13, margin huge.
  Remaining = rigorous K_s (subagents). Rate gamma=1 confirmed empirically at every level.

## Session 2 additions (post Lemma B proof)
- CF record generator VALIDATED: convergents C_{2m+1} + semiconvergents (p_{2m+1}+j p_{2m+2})/(q..)
  reproduce brute-force upper_records EXACTLY (37/37 to k=302000). 919 records to ~3.3e75 -> scratch/cf_records_all.json.
- assemble_C.py: S(gamma) over 882 records>301994. S(1)=7.9008e-8, C_max(1)=2.03e5(slack.032)/3.10e5(.049).
  gamma landscape confirmed: need gamma>=~0.5 (0.4 fails, 0.5 tight, 1 huge margin).
- TWO-SIDED bounds now rigorous drafts: survival_effective_proof.md (0.49..4.55*V n^-1/2) +
  pinned_llt_proof.md (exact identity C=mu^L u_c^-x q_L -> Lemma R isolated). BOTH give NO rate alone.
- KEY: rate needs Lemma R with O(L^-1) RELATIVE remainder. Mechanism = central endpoint x=O(1)
  kills O(L^-1/2) Edgeworth skewness in num AND denom -> cancels in ratio D/C and U=C/binom.
- VERIFIED pinned-count remainder is O(L^-1): M_n(y)=q_n n^1.5/V_asc(y) STABLE n=400->6400
  (delta~0.004), fit corrections O(1/n) not O(1/sqrt n) -> R_q=O(L^-1) -> gamma=1 real.
  (scratch/pinned_uniform_rate.py)
- Survival marginal q_n has quasi-periodic relative oscillation ~1e-5 (frac(n rho) correlated)
  + h0-truncation plateau; ratio objects cancel it (empirical gamma=1).
- Cocycle hedge DELIVERED honest negative: exact coboundaries Y-3Z, 4Y=3T proved; Phi=phase*E[e^{-i pi T/18}]
  (T=total local time, Feynman-Kac functional). No finite identity bounds increments -> analytic route necessary.
- RATE is sole gap: aa6be431 (second-order pinned LLT/Edgeworth) + bb76caba (Feynman-Kac/transfer op) attacking.
- Fallback: k_J extension to ~1e6 (scanner O(maxLen^2) ~hours) shrinks S(gamma)~3x, helps only gamma~0.5.
