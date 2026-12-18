# Quasi-periodic lattice factor — the real §6(d) subtlety (main-agent note)

## Measurement (rt_dense_out.json, t in [8000,32000], quasi-period NOT averaged)

R_t = q_t * t^{3/2} * sqrt(2 pi sigma^2) / V_asc(yhat) -> c0 ~ 1.0027-1.0030
with a smooth c1/t correction (c1 grows with y: -2 @y=.3 .. -55 @y=5).

Residual after removing c0 + c1/t (the quasi-periodic part), per t-window:

    y=0.3:  resid std ~0.0012-0.0025, ptp ~0.005-0.02   (roughly CONSTANT in t)
    y=5.0:  resid std ~0.0003-0.0006, ptp ~0.001-0.002

=> the quasi-periodic lattice modulation g(frac(t rho)) is O(1) relative
(~0.1-0.3%) and does NOT decay with t.  It is NOT o(1).

## Consequence for Lemma R2

The clean power series

    q_n(0,y) = G(y) n^{-3/2} [1 + lam n^{-1/2} + b(y)/G(y) n^{-1} + O(n^{-3/2})]

is FALSE as stated: q_n carries a persistent quasi-periodic prefactor
P(frac(n rho), y) of amplitude ~2e-3 that does not decay.  Numerically the
naive fit q_n n^{3/2} = A + B/n + C/n^2 gives residuals ~0.8 (garbage) —
renewal_recursion_check.py — because the quasi-periodic term dominates the
1/n signal at accessible n.

## What is actually true (and what the certificate needs)

The quasi-periodic factor P is a BULK lattice artifact: it depends only on
the walk's increments {+(1-rho), -rho} and frac(n rho) — IDENTICAL for the
untwisted q_n and the twisted q~_n (the twist a(V)=e^{-i theta 3^{-V}} only
reweights O(1) heights, =1 at every diffusive height).  Therefore P cancels
EXACTLY in the ratio

    Phi = q~_n / q_n = (H/G)(x_L) * [1 + O(n^{-1})]

with NO quasi-periodic remnant.  Confirmed empirically: rt_dense_analyze
fits phi = Lambda + c/t with rms ~1e-3 and NO stable 1/sqrt(t) term; the
ratio is clean where the marginals are not.

## Correct formulation for the rate proof

Lemma R2 should be stated for the RATIO (or for q_n up to a COMMON
quasi-periodic factor), NOT as a clean expansion of q_n alone:

    q_n(0,y)  = G(y) n^{-3/2} P(frac(n rho)) [1 + smooth O(n^{-1/2}) corr]
    q~_n(0,y) = H(y) n^{-3/2} P(frac(n rho)) [1 + smooth O(n^{-1/2}) corr]
    =>  Phi = q~/q = (H/G)(x_L)(1 + O(n^{-1}))   (P cancels)

Sub-lemma (d) must prove: (i) the quasi-periodic factor P is the SAME for
q and q~ (bulk lattice, twist-invisible); (ii) after dividing it out, the
remaining smooth part has the O(n^{-1}) expansion.  Equivalently: work with
quasi-period-AVERAGED pinned probabilities, or prove the ratio directly via
the transfer operator / Feynman-Kac (bb76caba's route handles this
naturally — spectral gap on the (h,a)-lattice).

## RESOLUTION (verified) — records freeze the quasi-periodic phase

The certificate only samples Phi at RECORD lengths k_j.  There the phase is
NOT free: with L=k-1-s and the record defect delta=k-d*alpha -> 0,

    L*rho = (k-1-s)*rho = (d*alpha + delta - 1 - s)*rho
          -> d*(alpha*rho) - (1+s)*rho = d - (1+s)*rho        (alpha*rho=1)
    =>  frac(L*rho) -> frac(-(1+s)*rho) = frac(1-(1+s)*rho) =: a_s   (CONST per s)

VERIFIED on computed records (ext2, k<=301994):
    s=3: frac -> 0.476281   = frac(1-4 rho)=frac(-2.5237)=0.4763  EXACT
    s=4: frac -> 0.845351   = frac(1-5 rho)=frac(-2.1546)=0.8454  EXACT
    s=7: frac -> 0.952562   = frac(1-8 rho)=frac(-4.0474)=0.9526  EXACT
(convergence is itself O(1/k) — absorbed into the rate.)

Therefore at records  P(frac(L rho),y) -> P_s(y)  a FIXED function per s,
IDENTICAL for q and q~ (same walk, same endpoint lattice condition; the
twist only reweights O(1) heights).  It cancels EXACTLY in
Phi = q~/q, and even before cancellation it is a constant absorbed into
L_s.  The quasi-periodic "problem" only affects NON-record n, which the
certificate never samples.

## Correct formulation for the rate proof

State Lemma R2 ALONG THE RECORD SUBSEQUENCE (or with the quasi-periodic
factor made explicit and shown constant at records):

    q_L(0,y)  = G(y) L^{-3/2} P(frac(L rho),y) [1 + O(L^{-1/2}) smooth corr]
    at records frac(L rho)->a_s  =>  P -> P_s(y), common to q and q~
    =>  Phi_{k_j,s} = (H/G)(x_{k_j}) [1 + O(L^{-1})]  =>  |Phi-L_s| <= K_s/L

Sub-lemma (d) becomes: prove the asymptotic holds uniformly on the record
subsequence (equivalently, for frac(n rho) in a shrinking neighborhood of
a_s), with the quasi-periodic factor P extracted and shown common to q,q~.
This is STRICTLY EASIER than a pointwise-in-n expansion — Diophantine
control of frac(n rho) at records does the work.  Alternatively the
transfer-operator/Feynman-Kac route (bb76caba) handles the lattice modes
directly.

## Universal-factor cancellation in the RATIO (all common factors drop)

For the certificate we need the RATIO Phi = q~/q (or ET = z/q), NOT the
marginals.  Every factor that is COMMON to q and q~ cancels EXACTLY:

  * quasi-periodic lattice factor  P(frac(L rho),y)   -> P_s at records, common
  * Gaussian endpoint-density    g_L(y)=exp(-y^2/(2 sig^2 L))  -> identical at
    same endpoint x_L (pinned_llt_proof.md sharp form; for y=O(1) it is
    1 - y^2/(2 sig^2 L) + O(1/L^2), an O(1/L) term that CANCELS in q~/q)
  * leading lattice/span factor  c_lat, (2 pi sig^2)^{-1/2}, V-profile ratio
    (H/G -> L_s handled separately)

So |Phi - L_s| = O(1/L) is governed ONLY by the twist-specific O(1/L)
coefficient (b~/H - b/G plus endpoint drift).  (P-LLT) for the certificate is
therefore really: prove ET_L = z_L/q_L -> ET_inf at rate O(1/L), where the
universal O(1/L) factors have already cancelled.  This is cleaner than proving
each kernel's expansion separately — the ratio isolates the perturbation.
(FK memo §3 already frames it this way; the g_n cancellation is the extra
piece from pinned_llt_proof.md.)

## Status

rt_rate_proof.md §6(d) currently says the quasi-periodic corrections are
"absorbed into the O(1) boundary layer or are o of the smooth terms" —
INCORRECT as stated (they are O(1), not o).  FIX: restrict to the record
subsequence where frac(L rho)->a_s (verified above), extract the common
factor P_s, cancel it in the ratio.  The certificate quantity IS clean —
this is now a precise, provable statement rather than a gap.
