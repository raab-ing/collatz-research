# sigma_sturmian_findings.md — numerical guidance for (P-DET)

Direct computation of the sigma-chain partition function Z_m for the ACTUAL
alpha-Sturmian gap word g_v = ceil(alpha v)-ceil(alpha(v-1)) in {1,2}
(alpha=log2 3=1.5849625), exact-enough via float DP + rescaling
(scripts sigma_sturmian.py, sigma_sturmian2.py, sigma_birkhoff*.py).

## Verified
- Exponential rate: Lambda = 2.839535  ==  mu^alpha = 2.839514  (5 digits). GOOD.
- Gap frequencies: g1=0.415, g2=0.585 (= 2-alpha, alpha-1 — the mechanical word).
- logC(m) = m log Lambda - (3/2) log m + A + B/m + (bounded quasi-periodic wiggle).
  Full-range fit (m=1500..4000): A~2.25, B~-84 (B is the smooth O(1/m) coeff,
  NOT directly K_s — different normalization/object).

## CRITICAL: periodic words are BAD models — do NOT use them
For periodic gap words (period p>1), Z_m has strong PERIOD-P OSCILLATIONS:
per-residue B wildly different, fit rms~1e-2 (vs 1e-8 for period-1 all2).
The "arrangement-sensitivity of c1/c0" seen in sigma_birkhoff.py is PHASE
CONTAMINATION, not a real signal.  Periodic approximations to the Sturmian word
do NOT reflect the aperiodic case.  (Consistent with det agent's "fixed-H
truncation loses rate" and "period-product density-dominated" findings.)

## The aperiodic word IS clean (ergodic)
- resid block means ~0.000-0.003 over m=1500..4000 -> NO systematic drift/oscillation.
- resid is a BOUNDED quasi-periodic wiggle (std~0.09, range ±0.17 in logC) —
  the sigma-chain's OWN Sturmian fluctuations, distinct from the lattice
  quasi-periodic factor P(frac(n rho)) (which frozen-env removed).
- This wiggle is O(1) multiplicative and does NOT decay; it is what the
  O(1/m) coefficient proof must ergodic-average over (unique ergodicity of the
  Sturmian rotation).  At certificate RECORDS the relevant phase freezes.

## Numerical-extraction caveat
Windowed fits (m-span 500) are ILL-CONDITIONED: kappa and B swing wildly
(kappa 0.35->248) because the constant wiggle is degenerate with kappa*logm
and B/m over short windows.  B/m DECREASES with m while wiggle is constant,
so deeper m does NOT help isolate B — must average the wiggle explicitly
(ergodic/Birkhoff sum over the gap word, or record-subsequence projection).

## Consequence for (P-DET) proof
The O(1/m) coefficient c1/c0 is a well-defined ERGODIC AVERAGE over the
Sturmian word — the right framework is unique ergodicity / Birkhoff sums of a
local observable, NOT periodic approximation and NOT raw coefficient fitting.
Look for: c1/c0 = lim_{m->inf} (1/m) sum_v F(local gap-word neighborhood)
for an explicit local observable F (renewal/second-moment type).  The
all-g=2 (period-1) benchmark gives a clean B=-2.575 (Catalan-adjacent);
the Sturmian value is the ergodic average of the local corrections.

## Additional caveat: wiggle resists smoothing
Moving-average of logC (W=51..201) reduces rms 0.09->0.002 but leaves B
UNSTABLE (-130,-182,-161) and A drifting — the quasi-periodic wiggle is a
CORRELATED fluctuation (not a simple high-freq oscillation), degenerate with
kappa*logm and B/m.  Precise numerical c1/c0 is elusive at m<=4000; do not
trust any single fitted B.  The certificate's clean rate comes from the
RECORD-projected (phase-frozen) coefficient, which is smooth — extracting it
needs the record subsequence or an explicit quasi-periodic factor in the fit.
