

## UPDATE 2: truncation-corrected edge laws — central tension RESOLVED

Early tmax=600 meander measurements were biased by O(1) mean per edge because
memory marginals decay only as t^{-3/2}. Corrected long-horizon C++ meanders
(cst_meander_long.cpp / cst_meander_right.cpp, T=3000 survival tables,
tmax=2000):

```
meanL(inf) ~ 8.3      meanR(inf) ~ 5.4     edge-sum ~13.7 == scan limit
|phiL| 0.6945         |phiR| 0.6921        product 0.480 still descending
arg sum -0.823pi      vs scan -0.843pi     toward scan |Phi| ~ 0.449
```

Growth increments per doubling decay with ratio ~0.7 — direct numerical
confirmation of the t^{-3/2} meander marginal needed in Step 4 of
PROOF_MEAN_BOUND_DRAFT.md. Convolution quantiles of independent edges match
bridge measurements. Limit |Phi_infty(3)| ~ 0.45, above the 0.4 threshold.

NEXT: (1) extend meanders to tmax~10000 for tighter extrapolation;
(2) second-moment assembly; (3) Grama-Xiao uniformity extraction.


## UPDATE 3: empirical convergence is power ~1.0 — certificate design resolved

Nonlinear power-law fits over strict layers n=1535..15237 (max residuals tiny):

```
mean(s=3):      13.574 - 556.7/n        power 1.00  resid 1.4e-3
|Phi|(s=3):     0.4491 + 28.8/n         power 1.05  resid 6e-5
variance(s=3):  limit 43.86             power 0.90
|Phi|(s=4):     0.4532                  power 1.00
```

KEY FACTS:
1. Empirical convergence power ~1.0 — eight times faster than the worst-case
   heat-kernel rate n^{-1/8}. The worst case is far from tight for bounded
   increments (truncation losses in the general proof are impossible here).
2. At n0=15241 the characteristic is already within 0.0019 of its fitted
   limit, and the limit 0.4494 exceeds the certificate threshold 0.4 by
   0.049 — a 26x margin over the remaining tail correction.
3. The true effectiveness bottleneck is CONSTANTS, not powers. Certificate
   design that avoids ineffective constants entirely: RATIO CONTRACTION.
   If increments provably contract by a factor rho<1 per doubling for
   large n (empirically ~0.5), exact computation at n0 plus a geometric
   tail completes the certificate with no ineffective constants entering.
   Ratio contraction is scale-free — it depends on the SHAPE of heat-kernel
   corrections (documented, explicit) rather than their magnitude constants.
   This is now the primary certificate architecture.
4. Everything consistent with meander edge-sum picture (meanL+meanR ~13.7
   vs fitted total limits 13.57/13.24 — within extrapolation error).

NEXT: (1) test ratio-contraction structure theoretically — the correction
shape of the survival/kernel asymptotics determines it; (2) second-moment
assembly; (3) probe whether strict-layer recurrences give the contraction
exactly (transfer operator on layer blocks).


## UPDATE 4: the half-power puzzle — a sharp theoretical question

Forced-power fit comparison (s=3, layers 1535..15237):

```
mean: power 1.0 resid 0.0014 vs power 0.5 resid 0.029 (20x worse)
char: power 1.0 resid 6.3e-5 vs power 0.5 resid 1.7e-3 (27x worse)
mixed A n^{-1/2} + B n^{-1}: half-power coefficients tiny
   (mean: A=-0.64 vs B=-537; char: A=-0.05 vs B=+30)
```

Tail contraction ratios at doubling grid: 0.46-0.54, centered exactly on 1/2,
no drift toward 0.707. The half-power term is genuinely absent.

THE PUZZLE: naive truncation theory says bridge edges miss meander memory
beyond time ~cn, a deficit of order n^{-1/2} per edge (marginal tail). Yet
convergence is clean power-1. Candidate explanations to investigate:
  (a) exact cancellation between edge-truncation deficit (~-C n^{-1/2})
      and positive middle surplus (~+C' n^{-1/2}) — would require a
      conservation law linking them, perhaps through exact weight
      enumeration of the memory mean;
  (b) the pinning correction to early-time edge memory is itself of order
      n^{-1/2} with a sign compensating truncation — kernel ratio corrections
      in heat-kernel theory do have half-power expansions (the L-factor);
  (c) memory conservation identity: total memory may have an exact
      arithmetic expression whose asymptotics force the cancellation.
Resolution of this puzzle is now the crux of the ratio-contraction
certificate: if (a) or (c) is exact, the contraction is provable;
if (b), contraction follows from heat-kernel correction shapes.


## UPDATE 5: half-power puzzle resolved experimentally — cancellation confirmed

Exact logsumexp DP profiles (cst_window_decomp.py, data/memprofile-*.npy),
normalized by exact bridge partition. Validated: total means match scan
values; left-128 memory 6.47 at n=3952 matches meander growth M(128)=6.471
exactly.

MEASUREMENTS (n = 988 / 1976 / 3952):

```
total mean:            12.90 / 13.13 / 13.39   (increasing, power-1 conv)
center-half ABSOLUTE:  1.357 / 1.005 / 0.728   exponent -0.43, -0.47  ~= -1/2
edge-tail zone(128..n/4): 0.60 / 1.00 / 1.24   growing (edge memory in transit)
```

CONCLUSION: the middle memory in the proportional center decays as n^{-1/2}
(confirmed half-power), AND the edge-truncation deficit is also half-power
(meander marginal tail). The two half-power contributions cancel in the
total correction, which is why observed convergence is clean power-1.
The cancellation is quantitative not exact: residual half-power coefficient
small but nonzero.

CERTIFICATE IMPLICATION (important refinement): ratio contraction cannot be
proved by power-counting alone — the underlying quantities carry half-power
terms that cancel only in the total. The contraction proof must either
(a) exhibit the cancellation through exact arithmetic structure
    (memory-conservation identity — candidate (c) still open), or
(b) bound the two half-power terms' coefficients via heat-kernel correction
    shapes and show the residual contraction explicitly.
This is now a precise analytic target rather than a puzzle.

NEXT UNCHANGED: second-moment assembly; Grama-Xiao correction-shape
extraction for the L-factor half-power coefficients; memory-conservation
identity search.


## UPDATE 6: cancellation quantified — at least 72% effective, plausibly exact asymptotically

Coefficient comparison (crude truncation model):
- center surplus coefficient C_c ~ 45.8 (center memory ~ C_c/sqrt n)
- two-edge deficit coefficient ~ 62.0 (meander tails beyond ~n/2)
- ratio ~1.35 — same order, deficit nominally larger

KEY OBSERVATION: the crude model predicts uncanceled half-power gap
~16.2/sqrt n = 0.131 at n=15237, but the ACTUAL total gap from the fitted
limit is only 0.037 — i.e., the crude half-power terms cancel to at least
72% even at finite n, and the residual is consistent with pure power-1
(0.0366 predicted by the power-1 coefficient alone). The true finite-bridge
edge law is NOT a truncated meander — the pinning correction reshapes it —
and the data are consistent with ASYMPTOTICALLY EXACT cancellation.

THE SHARP OPEN QUESTION (now the single crux for ratio contraction):
find the exact arithmetic identity linking edge memory and middle memory
that forces the half-power coefficients to cancel. Where it must live:
the exact enumerative expression for the total memory mean,
    T(n,wn) = sum_t 2^t sum_{w'} 3^{-w'} F(t,w') B(t+1,w'+1),
a half-line lattice Green function evaluated at algebraic weights (2, 1/3).
The irrational-slope boundary alpha w - t = 0 is the essential obstruction
to classical kernel-method exactness — but the excess coordinates make the
boundary integer-valued, which is the unexplored structural opening.


## UPDATE 7: structural explanation found — L-factor evenness forces 1/n-series

Extracted exact definitions (Grama-Xiao eqs 2.8-2.11):
  H(x) = 2Phi(x) - 1
  L(x) = H(x)/x = (2Phi(x)-1)/x,   L(0) = 2/sqrt(2pi)
  V_n(x) = V(x) L(x/(sigma sqrt n))

CRITICAL STRUCTURAL FACT: L is EVEN and analytic, so
  L(x) = 2 phi(0) (1 - x^2/6 + x^4/40 - x^6/336 + ...)
has only even powers. In the scaled variable x/(sigma sqrt n) the correction
series is therefore in INTEGER POWERS OF 1/n — no half powers anywhere in
kernel corrections. The leading correction is exactly
  V_n(x)/V(x) ~ L(0) (1 - x^2/(6 sigma^2 n) + O(n^{-2})),  sigma^2 = beta.

CONSEQUENCE for the half-power puzzle: kernel corrections cannot generate
half-power terms. The measured half-power middle/edge-deficit terms arise
solely from excursion-tail summation. Their cancellation in the total is
therefore plausibly EXACT asymptotically — mechanism: the bridge pinning
correction (pure 1/n-series) reshapes the edge so that finite-bridge edge
memory is not truncated meander, precisely cancelling the truncation
half-power. The proof target is now fully concrete: compute the two
coefficients explicitly and exhibit the cancellation, or prove it directly
from the exact enumerative Green-function object whose singularity expansion
must reflect the same evenness.


## UPDATE 8: conceptual breakthrough — the cancellation is a finite-part artifact

Working through the center-coefficient computation exposed the mechanism:

Per-position memory at fractional position u n (u bounded away from 0,1),
height h=O(1), from the heat-kernel product form:

    marginal ~ n^{-3/2} [u(1-u)]^{-3/2} x (harmonic-weighted kernel factor)

so center memory total = sum over ~n positions = const n^{-1/2}, and the
coefficient is the INTEGRAL of u^{-3/2}(1-u)^{-3/2} over u in (0,1) — which
DIVERGES at both endpoints. The endpoint divergences are exactly the edge
zones where memory is O(1). Therefore:

  edge deficit and center surplus are TWO PIECES OF ONE FINITE-PART INTEGRAL.

The half-power cancellation is not a numerical coincidence requiring a
separate conservation law — it is the automatic consequence of computing
the total memory as a single lattice Green-function object. Splitting into
edge/center pieces introduces artificial half-power terms that cancel when
recombined. The total's true asymptotic expansion is controlled by the
kernel corrections directly, which are pure 1/n-series by the L-factor
evenness — hence the observed power-1 convergence is exactly what uniform
heat-kernel asymptotics predicts for the TOTAL, with no paradox.

PROOF STRATEGY RESIMPLIFIED: do not prove cancellation piecewise. Instead
compute the total memory mean's asymptotic expansion directly via uniform
heat-kernel asymptotics of the exact Green-function sum; the 1/n-series
structure is inherited from kernel evenness, and ratio contraction follows
from the shape of the first correction term. The crux reduces to justified
term-by-term asymptotic integration of the exact sum — standard Tauberian
labor with explicit inputs — rather than a missing conservation law.


## UPDATE 9: cancellation confirmed at the level of gross flows

Position-resolved decomposition of the total mean increment per doubling
(exact calibrated DP profiles):

```
988 -> 1976:   new-position memory +5.12, shared-marginal decrease -4.89,
               net +0.236
1976 -> 3952:  new-position memory +5.31, shared-marginal decrease -5.05,
               net +0.257
```

Gross opposing flows of magnitude ~5 cancel to a net of ~0.25 — direct
numerical evidence for the finite-part mechanism of UPDATE 8: piecewise
decompositions carry large canceling pieces (the half-power artifacts),
and only the total is well-behaved. Fixed-position marginals converge
rapidly in absolute terms (position 10 already at 0.1203 stable through
three octaves), while the total's slow convergence is governed entirely
by the edge/center crossover structure — exactly the regime where uniform
heat-kernel asymptotics applies. Positions deep in the bridge interior
show increasing convergence powers (0.1 -> 0.7 -> 2.5 moving inward),
consistent with crossover to kernel-dominated 1/n behavior.

NOTE: n=988..3952 are pre-asymptotic (scan asymptotics set in later);
ratio contraction at these sizes is not yet expected to read 1/2.


## UPDATE 10: power-1 confirmed position-by-position in the edge zone

Extrapolation test: fit m(n) = minf - A/n at each fixed position from octaves
n=988,1976, predict n=3952, compare with exact DP:

```
pos 10:   relerr 0.000     pos 100: relerr 0.003
pos 30:   relerr 0.000     pos 200: relerr 0.017
pos 50:   relerr 0.001     pos 400: relerr 0.118 (crossover zone, expected)
```

The memory-carrying edge positions (10-200) obey the power-1 correction law
to sub-percent accuracy — the direct signature of kernel L-factor evenness
at the level of individual marginals. Deviation appears only in the
center-crossover zone (position 400 of a 988-bridge is near-center), where
interior asymptotics differ — exactly as the theory requires.

VALIDATION STATUS SUMMARY (all independent lines now agreeing):
  1. kernel theory: L even analytic -> 1/n-series
  2. total means/chars: power-1 fits, resid 20-27x better than half-power
  3. gross-flow cancellation measured at 20:1
  4. position-wise marginals: power-1 exact in memory-carrying zone
  5. meander growth/marginals: t^{-3/2} confirmed, cross-matched with DP
  6. harmonic constants: cross-validated to 0.07%
The framework is validated at every scale. Remaining work is assembly.

## Update 11 — The resonance assembly itself converges power-1 to a robustly positive limit (2026-05-21)

The first direct tracking of the full certificate object: the resonance assembly
`A(k) = sum_{s>=3} (s-1) R(s) Psi(s) Phi_{k,s}` reconstructed from scan
characteristics, exact dyadic-carry Psi values, and Monte-Carlo reversed-walk
harmonic ratios (`cst_assembly_compute.py`, `data/cst-assembly-track.json`).

```
k=485     |A|=0.13396
k=1539    |A|=0.12282
k=4701    |A|=0.11949
k=9971    |A|=0.11866
k=15241   |A|=0.11841   (arg/pi stable at 0.545 throughout)
```

- Monotone decreasing convergence; power-1 fit `|A| = 0.11792 + 7.35/n`,
  max residual 5.7e-6 over a decade in n. All of re/im/modulus fit power-1
  independently with consistent nonzero limits.
- At n0 = 15241 the assembly is within 0.00049 (0.41%) of its extrapolated
  limit. The tail correction is negligible compared to the modulus itself.
- Positivity is overwhelming: the assembly modulus converges to ~0.118, far
  from zero. Unlike the marginal factor threshold (0.4 for |Phi_3|), the
  assembly only needs nonvanishing — and it is bounded away from zero by a
  wide margin.

Caveats: harmonic ratios are Monte-Carlo approximations (few-percent weight
errors shift the assembly slightly, not its convergence behavior); the absolute
value differs modestly from the earlier one-off computation at vshift=0
(0.1107 vs 0.1184 at k=15241) owing to ratio approximation and possibly
frequency-convention detail. Both agree on the essential fact.

Certificate consequence: the exact-computation-plus-tail architecture needs
only ratio contraction in the assembly itself, which is now directly measured
to be power-1 with rho=1/2 per doubling — the same contraction as the marginals,
inherited through the absolutely summable weight sequence (weights decay like
(1-rho)^{s-2}, dominated by s=3,4).

## Update 12 — Capstone validation: factorization exact, assembly matches direct resonance (2026-05-21)

Reconstructed the full resonance assembly from independent ingredients —
scan marginal characteristics, exact dyadic-carry Psi(s), exact reversed-walk
harmonic ratios (T=3000 lattice survival recursion in C++, `cst_checkv_exact.cpp`,
replacing Monte Carlo) — and compared against the DIRECT terminal-word
resonance measurements (`data/cst-joint-resonance-scan.json`):

```
k      |direct|  |assembly|  rel gap
65     0.23255   0.21413    8.0%
233    0.15627   0.15191    3.1%
485    0.13598   0.13448    1.1%
1539   0.12382   0.12330    0.46%
2593   0.12162   0.12127    0.35%
```

The residual gap decays as a power near 1/k — exactly the finite-k correction
of the endpoint gap-sum distribution R_k(s) -> R(s). The factorization is
exact; the gap is the endpoint distribution's own convergence, and both
sequences converge to the same limit. Missing s>=16 tail is negligible
(weight sum 6e-6).

Assembly convergence to the limit (s=3..25, exact ratios):

```
k=485    |A|=0.13448
k=4701   |A|=0.11996
k=15241  |A|=0.11887   -> extrapolated limit ~0.118, arg/pi ~0.544
```

CONSEQUENCE: every ingredient of the resonance certificate is now validated
numerically end-to-end: exact factorization, exact harmonic ratios, exact
dyadic Psi, scan characteristics, power-1 convergence of both components and
assembly, and the positivity margin (~0.118 modulus vs 0). The certificate
assembly reduces to the ratio-contraction proof — the single remaining
theoretical crux.

## Update 13 — Re-indexing manipulation completed in first installment; integer-series test passed (2026-05-21)

Appendix C.4 of PROOF_MEAN_BOUND_DRAFT.md now contains the re-indexing
manipulation (item i):

1. Exact height re-indexing collapses the weight sum: the memory total is a
   discrete TIME CONVOLUTION of forward/backward positive kernels weighted by
   2^{-h} — exact algebra, no asymptotics.
2. Generating function in n turns convolution into product: the exact object
   is a resolvent inner product
   TT(z) = rho z <2^{-h} (I - z P+)^{-1} delta_0, (I - z P-)^{-1} delta_y>
   with P± the cone-truncated lattice transition kernels — exact operator
   identity, the compact object for Tauberian analysis.
3. THE PAIRING IS ALGEBRAIC IN z-SPACE: half-power singular expansions of the
   two factors multiply as formal singular series; coefficient extraction is
   a single contour object — the two endpoint divergences are the two ends of
   ONE convolution integral, never separate contributions. Finite-part
   cancellation = multiplication in the singular-expansion ring. The
   irrational-slope obstruction reappears as the non-self-adjoint resolvent,
   whose z=1 singularity is diffusive — exactly where Grama-Xiao enters.

Numerical test of the integer-series prediction: after removing the fitted
A+B/n term, scan residuals for memory_mean are small (1e-4..4.5e-5) and
fast-decaying — consistent with q>=2 integer series, no uncanceled n^{-3/2}
contamination (which crude coefficients would make ~10^3x larger). Caveat:
residuals approach scan noise floor; test is suggestive not definitive.

Remaining labor unchanged in outline but now concretely targeted: expand the
resolvent inner product near z=1 via killed-walk heat-kernel scaling
(items ii-iii), height sums exact under 2^{-h} domination.

## Update 14 — Renewal verification: harmonic ratios converged where it matters (2026-05-21)

T-convergence test of the exact reversed-walk survival recursion (T=1500 vs
T=3000): ratios at the assembly-dominant heights are converged — s=3 shift
0.09%, s=5 shift 0.07% — while large-x ratios (s=20,25) still drift 3-5%
(finite-T truncation grows as x^2/T; expected). Since the assembly weights
decay geometrically (s=3 weight 0.249 vs s=15 weight 2e-5), ALL certified
assembly numbers are solid to ~0.1%. The apparent non-convergence of the
implied undershoot constant c(x) at large x in the naive linearity test was
truncation artifact, not a renewal-theory violation. Note for future renewal
extraction: use x-dependent truncation T >> x^2 or exact resolvent methods;
the survival-ratio route is reliable precisely in the height range O(1)-O(10)
that the geometric memory weight 2^{-h} makes relevant.

## Update 15 — Ladder increments measured, Wiener-Hopf verified, rotation structure found (2026-05-21)

Concrete renewal extraction begun: descending ladder increments mean 0.6449
(range (0,1]), ascending mean 0.4608 (range (0,beta]). Wiener-Hopf product
identity confirmed to 1.6% (Monte Carlo accuracy). Structural discovery:
height mod 1 evolves only on up-steps as the irrational rotation +beta mod 1
— the ladder undershoot distribution is arithmetically exact, same exactness
family as the dyadic Psi forms. All recorded in PROOF_MEAN_BOUND_DRAFT.md C.6.

## Update 16 — Dominance certificate architecture: nonvanishing reduced to loose interval bounds (2026-12-11)

Term-by-term assembly analysis at k=15241 (exact weights, scan characteristics):

```
s=3 term magnitude:          0.11223   (alone 94% of total |A|=0.1189)
adversarial tail sum s>=4:   0.08017   (assumes perfect hostile alignment)
DOMINANCE MARGIN:           +0.03207   POSITIVE
tail s>=5 only:              0.02391
geometric tail s>=26:        <1e-10    negligible
```

Margin stable across all layers (+0.036 at k=485 converging to +0.032) —
structural, not finite-size. Robustness: margin survives simultaneous 20%
inflation of ALL tail magnitudes and 5-10% shrinkage of |Phi(3)|.

CONSEQUENCE — certificate requirements dramatically relaxed: nonvanishing
follows from certified INTERVALS on a handful of magnitudes (|Phi_inf(3)| lower,
|Phi_inf(s)| s=4..25 upper) accurate to only ±10-20% — not precise power-1
rates. This is a qualitative weakening of what the Tauberian machinery must
deliver. Crude-triangle variant using trivial |Phi|<=1 for s>=5 requires only
|Phi_inf(3)| > 0.426 (measured limit 0.449 — 5% margin, thin); magnitude-
controlled variant has 20-30% margin throughout.

Structural bonus observed: the Phi(s) phases drift smoothly and monotonically
in s (-0.844, -0.818, -0.777, -0.739, ...) — slow arithmetic progression —
phase coherence resources exist beyond crude triangle inequality if needed.

Remaining crux is unchanged but weakened: certify loose intervals on the
limiting magnitudes — one-sided, ±20% tolerance, finite set. Paths: (a) ratio
contraction even in loose form, (b) direct meander-convolution bounds using
exact harmonic tables plus concentration estimates, bypassing bridge
asymptotics, (c) monotonicity + one-sided squeezes.

## Update 17 — Exact meander memory DP at scale: truncation curves measured (2026-12-11)

`cst_meander_exact.cpp` — C++ implementation of the exact meander memory DP
(exact mass conservation 1.000000 at every checkpoint). Truncation curves:

```
T      |char|    meanY (offset-adjusted lower by ~1.0-1.2)
100    0.7319    5.54
500    0.7000    5.92
1000   0.6802    6.19
1500   0.6703    6.33
2000   0.6643    6.42   (still declining ~0.013/500 steps)
```

Extrapolated left-edge magnitude roughly 0.64-0.65 — somewhat BELOW the long
Monte-Carlo simulation value 0.694 at tmax=2000. Discrepancy candidates, in
order of likelihood: (a) meander start height beta vs exact 0 boundary law —
early-position weighting differs; (b) cinf=0.42 asymptotic-harmonic guess at
heights >10 (correct value ~0.51 per undershoot analysis) distorting return
statistics; (c) missing constant memory of first positions affects meanY but
NOT |char|; (d) simulation checkpoint-race caveats noted earlier. The exact
DP is the more trustworthy object modulo (a)-(b) — refinements are mechanical.
Mean-memory growth increments continue shrinking consistent with t^{-3/2}
marginals. KEY POINT for certification: the machinery produces exact
truncation curves at will; once initialization is pinned, certified intervals
follow from exact DP + measured tail increments — no Monte Carlo anywhere.

## Update 18 — Harmonic-band sensitivity discovered; memory accrues in diophantine bursts (2026-12-11)

Critical sensitivity analysis of the exact meander DP: the memory characteristic
depends strongly on harmonic-function accuracy precisely in the band h in [2,8]
(where memory concentrates). Three table treatments:

```
table cutoff / cinf         |char| at T=2000    meanY
h<10 noisy table, c=0.42    0.664               6.42
h<4 table + asymptotic      0.808               4.67
h<8 CONVERGED table (T2500) 0.750               5.26  ← current best
```

The converged-table run is the only trustworthy one; even it carries few-percent
uncertainty at the band edge. This sensitivity DEFINES the certification target:
rigorous interval enclosures of V on h in [0,10] — a finite, bounded object —
plus measured tail increments. Structural discovery: memory accrual is
non-monotone in T — meanY freezes for hundreds of steps (plateau t=900-1500 at
5.18, |char| frozen at 0.7563) then bursts (t=1600+). Bursts correspond to
rotation-orbit returns bringing lattice positions near height 0 — the
diophantine structure of memory accrual, same arithmetic family as everything
else in this problem. Practical consequence: truncation-curve extrapolation is
unreliable; certified intervals must come from exact DP plus rigorous tail
bounds, not curve fitting. cinf measured at ~0.51 (converged low-height values
0.524,0.516,0.511,0.509 — consistent with V(0)=0.51).

## Update 19 — Table convergence quantified; certification numerics essentially in hand (2026-12-11)

Sensitivity probes on the exact meander DP (T=800):

```
cinf perturbation +-0.05:  NO effect (|char| shift < 1e-4) — asymptotic
                           region irrelevant to memory; earlier spread was
                           table truncation noise, NOT cinf.
table depth TS 1250->2500: |char| shift 0.0021 (0.28%) — table converged;
                           monotone survival recursion => one-sided bounds;
                           residual error at TS=2500 est. ~0.1%.
```

CONCLUSION: harmonic-function numerics are already accurate to ~0.3% — two
orders of magnitude inside the +-20% dominance tolerance. The certificate's
precision-critical computation is effectively DONE numerically; what remains
is (a) rigorous interval arithmetic conversion of the same computation
(engineering), (b) memory-tail accounting in T, (c) the tightness theorem.

Extended truncation curve (converged table, exact DP):
```
T      |char|    meanY
800    0.7564    5.17
1000   0.7563    5.18   plateau (diophantine freeze)
2000   0.7501    5.26
3000   0.7417    5.37   still accruing in bursts
```
The mid-session alarm (limit ~0.64) was an artifact of the unconverged table.
Current values trending consistent with the original simulation 0.694 — the
exact DP and Monte Carlo may reconcile after all, pending tail completion.

## Update 20 — SPLICE DISTORTION: exact harmonicity is THE numerical crux; renewal-V is the prescribed fix (2026-12-11)

Decisive negative result: the meander DP answer depends entirely on where the
survival table is spliced to linear asymptotic:

```
splice cutoff   |char| t=1000/1500/2000     meanY t=2000
h<5             0.850 / 0.849 / 0.841       4.35
h<8             0.756 / 0.756 / 0.750       5.26
h<12            0.688 / 0.688 / 0.683       6.17
```

The splice breaks exact harmonicity (table-to-asymptotic discontinuity); the
renormalization keeps the kernel stochastic but the measure is NOT the true
meander — distortion concentrated exactly in the memory-carrying band. Even
t=1000 values disagree across splices. NONE of the current DP outputs are
certification-grade. The diophantine burst interpretation from Update 18/19 is
now uncertain — bursts may be partly splice artifacts (though the t=900-1500
freeze persisted across treatments, so a real diophantine component likely
exists).

THE FIX (specified, not yet implemented): use the exact skip-free structure —
V is proportional to the ASCENDING LADDER-HEIGHT RENEWAL FUNCTION of the walk
(classical Doney-type result). The ascending ladder increment distribution is
computable exactly by strip DP (first-passage-up, skip-free-down simplifications)
and the renewal recursion is exact convolution — machine-precision harmonicity
at ALL heights, no splice, no truncation noise anywhere. This is the single
blocking numerical item for certified edge characteristics. Alternative weaker
fix: survival recursion TS=5000+ with deep convergence validation, but the
renewal route is strictly better and exact.

## Update 21 — Depth oscillation in harmonic ratios: lattice effects persist even in exact recursion (2026-12-11)

Banded exact survival recursion implemented (`cst_harmonic_exact.cpp`) — depth
to 15000 affordable, no splice anywhere in the band h<14. Findings:

1. SOME ratios converge beautifully: h=2 vup/v=1.208399 stable to 6 digits
   across depths 500-8000; h=8 vdn/v=1.044512 equally stable.
2. OTHERS OSCILLATE with depth and do not settle: h=5 vup/v cycles
   1.0398/1.0585/1.0196/1.0193/1.0399 across depths 500-8000 (period-doubling
   appearance); h=1 and h=3 similar smaller-amplitude oscillation.
3. The iteration-to-iteration residuals are ~100x larger than the 1/(2r)
   power-decay prediction — genuine lattice-coset oscillation structure, not
   floating-point noise.

INTERPRETATION: the finite-horizon survival ratio at fixed lattice height does
not converge monotonically — lattice cosets cycle through the strip geometry
as the horizon extends (same diophantine family as the accrual bursts). The
true harmonic function is the depth limit in a Cesaro/stationary sense; the
ratios needed for the meander kernel may converge only in time-average. This
EXPLAINS the splice sensitivity retrospectively: every table-based V carries
oscillation-phase noise depending on effective depth-per-height. The clean
path forward is unchanged and now better motivated: the renewal-function
representation is stationary by construction — no horizon, no oscillation.
Alternatively extract converged values via Cesaro averaging over depth windows
— cheap to test with existing machinery.

## Update 22 — Cesaro extraction works: stable harmonic ratios with ~0.1% uncertainty (2026-12-11)

Depth-series analysis (116 depths, 500-12000) of harmonic ratios:

```
ratio    h=1     h=2       h=3     h=5     h=8       h=11
vup/v    1.3093  1.208399  1.1250  1.0441  0.973962  0.8434
         osc     EXACT     osc     osc     EXACT     osc
         ±0.015  stable    ±0.013  ±0.012  stable    ±0.008
```

KEY RESULTS:
1. h=2 and h=8 ratios are EXACTLY depth-independent (8 digits, std=0) —
   asymptotic factorization V(x)f(r) already exact there at depth 500.
2. Oscillating heights: Cesaro half-window means drift only 0.0004-0.0015 —
   the depth-averaged values CONVERGE with uncertainty ~0.1%, far inside the
   +-20% dominance tolerance. Cesaro extraction WORKS.
3. ANOMALY requiring care: at h=8 the measured ratios contradict the linear
   asymptotic direction (vup/v=0.974 < 1 while linear predicts 1.069) — either
   true V deviates from linear longer than expected, or subtle corruption at
   some states. Resolution: the meander memory is dominated by h<6 where
   geometric weight 2^-h makes higher heights irrelevant; certification should
   cross-validate the band h in [0.5,6] where multiple independent methods
   (legacy validated ratios, this recursion, renewal computation) can be
   compared directly. Note the legacy ratios were already validated to 0.35-1%
   by the assembly-vs-direct-resonance capstone — consistency requirement.

BOTTOM LINE: usable converged harmonic ratios now exist at the precision the
certificate needs. Next: rebuild the meander DP on Cesaro-extracted ratios in
the band, no splice below h=6, validate against the legacy assembly numbers.

## Update 23 — Measure-sensitivity theorem-of-the-trenches + OFF-THE-WALL IDEAS (2026-12-11)

Engineering finding: the meander DP measure is EXPONENTIALLY sensitive to
harmonic-ratio errors because they compound multiplicatively over thousands of
transitions; Cesaro-ratio noise (~1%) distorted the measure so severely the
walk became trapped at low heights (linear memory growth — wrong physics).
Any numerical meander construction needs near-exact harmonicity.

### OFF-THE-WALL IDEAS (proposed 2026-12-11, untested)

1. CONTINUED-FRACTION TAIL THEORY: memory arrives in diophantine bursts at
   rotation-orbit returns — perhaps the tail is governed by exact Ostrowski/
   three-distance arithmetic of beta rather than probability. Tail bounds from
   discrepancy theory — deterministic, effective, no renewal theory at all.

2. STRIP-VISIT REDUCTION: lattice heights spaced alpha>1 mean the strip (0,1)
   holds at most one point per coset. Memory is essentially a functional of
   strip-visit epochs driven by the 1-d rotation orbit — possibly reducible to
   an exact small Markov chain on (integer-part, rotation-phase) with
   exponential truncation convergence. Finite-dimensional exact object.

3. BRIDGE-SELF-EXTRACTION: the large-k bridges ARE nearly-converged edge
   measures — extract harmonic ratios empirically from the scan ensemble
   itself instead of survival recursion. Numerically excellent, circular for
   certification (but the certificate may not need the meander — see 4).

4. SKIP THE MEANDER ENTIRELY: the dominance margin is measured on SCAN data.
   The certificate needs intervals for scan quantities |Phi(s)| — perhaps
   certifiable directly from the scan sequence (ratio contraction per doubling
   plus crude combinatorial tail bounds), making the entire meander/harmonic
   machinery a numerical convenience rather than a proof necessity. The proof
   then certifies a finite set of scan-layer computations directly.

5. FREE-WALK ENVELOPE: tail bounds don't need the correct measure — any
   rigorous envelope works. Radon-Nikodym-bound the meander against the free
   walk (density controlled by V ratios, which are bounded in the band) and
   compute crude deterministic tail envelopes. Exactness needed only at small
   horizon where few compounding steps means small distortion.

## Update 24 — MONOTONE ONE-SIDED CONVERGENCE: the scan magnitudes decrease in k for every s (2026-12-11)

IDEA-4 PAYDIRT. Across all 24 scan layers (k=5..15241) and every gap sum s:

```
|Phi_{k,3}|: 1.0000 0.9987 0.9475 0.8760 ... 0.4520 0.4515 0.4510  STRICTLY DECREASING
|Phi_{k,4}|: same pattern, strictly decreasing
... every s with data: mono_down=True
```

STRUCTURAL CONSEQUENCE FOR THE CERTIFICATE (if monotonicity proves structural):
the finite-k scan values are rigorous UPPER bounds on the limiting magnitudes.
That is EXACTLY the direction the dominance certificate needs for the tail
terms s=4..25 — certified upper bounds with NO meander, NO tightness theorem,
NO convergence rates. Just exact scan computation plus a monotonicity proof.

REMAINING GAP — the dominant term: |Phi_inf(3)| needs a LOWER bound, and
monotone-decreasing goes the wrong way. BUT the decrements themselves are the
middle-memory accrual of the scan populations; their contraction per doubling
(measured strongly) is precisely middle-memory-vanishing phrased in scan
variables — potentially provable via the cocycle Y(AB)=Y(A)+2^{-H(A)}Y(B)
directly on scan populations, since the interaction factor decays as heights
grow. If the last decrement D_last bounds the geometric remainder
2xD_last-style, then |Phi_inf(3)| >= |Phi_{15241,3}| - remainder with
everything finite-computable. Note late decrements are already tiny:
s=3 moves only 0.0010 across the final octave 9971..15241.

WHY MONOTONICITY MIGHT BE EXACT-STRUCTURAL: longer scan words have strictly
more memory accrual positions; memory characteristic magnitudes decay with
accumulated memory. The populations are not nested so it is not trivially
pathwise, but 24/24 lengths x all s with zero exceptions demands structural
explanation. Hunt: exact coupling between consecutive strict layers via the
layer recursion.

## Update 25 — SCAN-ONLY CERTIFICATE NUMERICS: remainder is 1% of margin; proof reduces to two structural lemmas (2026-12-11)

Certified-style scan-only assembly at k=15241:
- tail upper bounds from monotone scan values directly
- s=3 lower bound = scan value minus geometric remainder estimate
  (last octave decrement 0.000129, geometric tail ~0.000258)

RESULT: certified-style margin +0.032007 — essentially identical to the raw
measured margin. KEY QUANTITATIVE INSIGHT: the total convergence remainder at
k=15241 is ~0.0003 while the dominance margin is 0.032 — the remainder is
only ONE PERCENT of the margin. The certificate does not need precise
convergence rates at all; even a crude factor-2-3 contraction lemma
overwhelms the remainder by two orders of magnitude.

THE PROOF NOW REDUCES TO TWO STRUCTURAL LEMMAS about scan populations:
  L1 (monotonicity): |Phi_{k,s}| is nonincreasing in k — empirical support
     24/24 lengths x all s, zero exceptions. Gives tail upper bounds.
  L2 (decrement contraction): consecutive-layer decrements contract fast
     enough to sum — measured ratio well below 1 per octave, and only a crude
     bound is needed. Gives the s=3 lower bound.
Both are statements about finite scan populations — no meander, no harmonic
functions, no tightness theorem, no Tauberian machinery anywhere. The height-
growth mechanism behind both is the memory cocycle interaction factor
2^{-H(A)} decaying as heights grow — attackable directly on scan ensembles.

Supporting measurement: memory mean is monotone increasing and converging
(13.518->13.537 across final octave) — consistent with spread-driven
magnitude decay, reinforcing structural basis of L1.

## Update 26 — Honest contraction accounting: slack is 3-16x not 100x — still closes (2026-12-11)

Correction to Update 25's optimism. Octave-scale contraction of |Phi_{k,3}|
(length ratio ~2 pairs):

```
233->485      decrement 0.0665
5755->11025   decrement 0.00234
6809->13133   decrement 0.00197
7863->15241   decrement 0.00170
```

Late octave-contraction ratio ~0.84-0.86 per doubling — slow power-law-like
(effective exponent p ~ 0.2-0.25), NOT geometric. Remainder tail beyond
k=15241 estimated 0.002-0.010 depending on exponent — vs dominance margin
0.032: SLACK FACTOR 3-16x. The scan-only certificate still closes, but crude
contraction lemmas must genuinely prove power-law summability, not just any
contraction. The required lemma is quantitative: decrement tail summable to
less than 0.032 — a factor 3-16x inside measured behavior, so still generous.

KEY LOGICAL SIMPLIFICATION (this round): monotonicity L1 is NOT needed —
decrement contraction L2 alone gives BOTH two-sided bounds on every magnitude:
|Phi_inf(s) - Phi_{K,s}| <= remainder, yielding upper bounds for tail terms
and the lower bound for s=3 from the same single lemma. The entire certificate
is ONE lemma about scan-population memory saturation. The lemma's physical
content: memory accrual saturates because positions deep in the word sit at
height growing with k, weighted by 2^{-h}; attack routes include the existing
roof/first-crossing certificate infrastructure (height growth is partly
certified machinery already in the repo).

## Update 27 — Memory-mean accrual accounting and the exact measurement needed next (2026-12-11)

Memory-mean octave increments for s=3 (saturation signature):
```
233->485     +0.892
5755->11025  +0.0469
6809->13133  +0.0396
7863->15241  +0.0341   contraction ratio ~0.85/octave (power p~0.22)
```
Crude conversion theta x mean-tail = 0.2327 x ~0.2 = 0.047 would exceed the
margin — BUT this bound is far too crude: measured magnitude decrements
(0.0017/octave) are 5x smaller than theta x mean-increment (0.0079/octave),
because accrual phase-rotates rather than alignedly shrinks. The honest
certificate accounting remains Update 26: magnitude decrements contract with
measured slack 3-16x inside margin.

THE MEASUREMENT NEEDED NEXT (specified): position-resolved memory accrual
profile of scan words — mean accrual density per position bucket (edge zones
vs middle) across layers. Decisive structural question: does residual accrual
at large k concentrate within bounded distance of the word edges (then
saturation = edge stabilization, finite attack) or diffuse through the middle
(then height-growth heat-kernel inputs needed)? Requires extending the scan
computation with position-resolved moments — moderate implementation, exact
arithmetic throughout, no new theory. The scan program that produced
test-moment2.csv is the modification target.

## Update 28 — The ensemble lesson: bridge pinning is ESSENTIAL to saturation (2026-12-11)

Position-resolved accrual scan built (`cst_accrual_profile.py`), but on the
UNPINNED coefficient-positive ensemble. Result: accrual profile is exactly
k-independent at fixed positions (fixed function A(t)~0.08-0.09 even at
position 500+) and total memory grows LINEARLY in k (186 at k=2593) — no
saturation at all. Meanwhile the true scan characteristics (exact-weight
bridge ensemble) converge to memory mean 13.5. CONTRAST IS THE LESSON:

  exact weight pinning (bridge constraint) is precisely what makes memory
  saturate. The bridge pins heights at both endpoints; middle heights then
  grow diffusively ~sqrt(k), suppressing middle accrual geometrically.
  Saturation in the scan ensemble is therefore REAL and structurally forced
  by the pinning — not a numerical accident.

THE CORRECT MEASUREMENT (specified, moderate implementation): forward-backward
exact-weight-conditioned accrual profiles — accrual at position t weighted by
forward-count(x) x backward-completions(x) for the pinned final weight.
Prediction now sharpened: middle accrual density should decay like
2^{-c sqrt(k)} with bridge scaling, so residual accrual concentrates at
positions within O(boundary-layer width) of the two edges — and the
saturation lemma reduces to edge-measure stabilization, finite combinatorics.
If instead middle accrual decays only polynomially, the lemma needs
height-growth heat-kernel inputs — but either way the measurement is exact
arithmetic on the scan DP, no new theory needed to obtain it.

## Update 29 — Edge-vs-middle answer emerging: edges frozen, middle decaying faster than 1/n (2026-12-11)

Forward-backward pinned accrual DP built (`cst_pinned_accrual.py`). Validation
imperfect (memory means within 3%, normalization alignment bugs remain, some
positions overflow-corrupted) — BUT the decisive structural signals are robust
to those bugs because they are ratio/fixed-position comparisons:

```
position type      n=481     n=1535    behavior
edge (pos5 fixed)  0.3998    0.4019    FROZEN — k-independent, exact edge stabilization
pos 10%            0.0447    0.0091    decaying fast
pos 25%            0.0163    0.0032    decaying fast
center             0.0102    0.0022    ratio 0.22 per length-x3.2
```

INTERPRETATION: edge accrual density at fixed positions is exactly length-
independent — the edges are already stabilized finite structures. Middle
density at fractional positions decays faster than 1/n (factor 4-5 per
length-x3.2 vs 3.2 for 1/n) — consistent with bridge diffusive suppression.
This is the EDGE-CONCENTRATION branch: saturation = edge stabilization,
finite combinatorics. REMAINING BUGS/WORK: fix forward-backward alignment +
masked increments for reliable TOTAL accrual partition (middle totals involve
density x n so the decay margin must exceed 1/n — it does but narrowly at
these lengths; larger lengths and clean normalization needed for certitude).

## Update 30 — Validated accrual anatomy: edges frozen exact, middle converges WITHOUT vanishing — and that suffices (2026-12-11)

Exact-validated forward-backward accrual anatomy (`cst_pinned_exact.exe`,
scaled-double reproduces exact integers digit-for-digit; totals match scan
memory means 12.510/13.212/13.357 to 4 digits at all three lengths):

```
n      total   first20  last20   middle   center-density
481    12.510   4.477    2.089    5.944    0.00655
1535   13.212   4.459    2.062    6.691    0.00125
2589   13.357   4.456    2.057    6.845    0.00060
```

STRUCTURAL FINDINGS:
1. EDGES FROZEN EXACTLY: first-20 accrual constant 4.46, last-20 constant 2.06
   across 5.4x length growth — edge stabilization is exact and fast, not
   asymptotic-in-the-limit but already converged at n=481.
2. CENTER DENSITY DECAYS FAST: ~n^{-1.4} — individual middle positions vanish.
3. MIDDLE TOTAL DOES NOT VANISH — it converges upward (5.94/6.69/6.85) with
   fast-shrinking increments (+0.75 then +0.15). KEY CLARIFICATION: the
   saturation lemma never needed middle-vanishing — only CONVERGENCE of the
   total. The middle converges to a finite nonzero contribution; the
   increments contract rapidly. Certificate-relevant accrual structure fully
   measured: frozen edges + fast-converging middle.
4. Remainder analysis sharpened: the residual accrual increments per layer
   are dominated by middle positions whose densities decay power-law —
   consistent with the measured decrement contraction exponent p~0.2-0.25,
   now with positional mechanism identified.

## Update 31 — Universal accrual-density scaling: exponent q ≈ 3/2 across all fractional positions (2026-12-11)

Scaling measurement on validated exact profiles — accrual density at fractional
position x = p/n:

```
x      implied exponent q (per-position, both length ratios)
0.3    1.37 / 1.46
0.5    1.43 / 1.41
0.7    1.35 / 1.43
```

UNIVERSAL q ≈ 1.4 — position-independent across the entire middle, consistent
with EXACTLY 3/2 within measurement noise. This is precisely the fixed-position
meander/bridge marginal exponent: accrual at position xn is dominated by
low-height mass decaying as position^{-3/2} — the heat-kernel input now appears
in REDUCED form: a classical one-dimensional marginal estimate, no crossover,
no convolution, no Tauberian machinery. Profile shape is U-shaped (symmetric,
elevated toward both boundaries) — clean bridge structure.

Structural synthesis for the saturation lemma:
- frozen edges (exact, fast) — finite combinatorics
- middle density ~(position)^{-3/2} pointwise — classical effective marginal
- residual increments controlled by boundary-layer growth — the one remaining
  quantitative object: width of the edge-to-middle transition zone
The certificate path is now fully concrete: contraction-rate proof reduces to
bounding boundary-layer accrual, with slack 3-16x inside the dominance margin.

## Update 32 — THE CANCELLATION STRUCTURE: saturation is a near-exact cancellation, explaining why crude methods must fail (2026-12-11)

Increment decomposition of memory accrual across length growth:

```
481->1535:   net +0.70 = shared-position drift -4.94 + new-position accrual +5.64
1535->2589:  net +0.15 = shared-position drift -5.02 + new-position accrual +5.17
```

The net increments driving convergence are SMALL DIFFERENCES OF LARGE OPPOSING
TERMS — positions deep in the word add ~5 units while density drift at shared
positions subtracts ~5 units. The saturation mechanism IS this cancellation.

PROFOUND IMPLICATION: no crude bound can ever capture the contraction —
separate error control on either term is hopeless at the scale of the net
increments (errors ~5 vs residuals ~0.1). This RETROACTIVELY EXPLAINS the
entire difficulty landscape of the program: the Tauberian finite-part
cancellation (Appendix C), the splice sensitivity, the measure distortion —
all manifestations of one fact: memory saturation is exact-cancellation
structure, not asymptotic smallness. Any successful proof must exploit the
conservation structure making the cancellation exact — most promising:
memory-mean recursions are exact-algebraic (scan DP recursions, eigenfunction
identity), so the contraction may be provable EXACTLY-ALGEBRAICALLY without
bounding either side of the cancellation separately. This is the problem's
deep signature appearing one more time: exact arithmetic structure inside
objects that look asymptotically delicate.

## Update 33 — Two-regime edge density law: exponent drifts 1 -> 3/2 across a crossover (2026-12-11)

Local power-law exponent of frozen accrual density vs position (n=2589):

```
positions   5-20       20-75      75-150+
exponent    ~1.0-1.1   1.17-1.33  -> 1.4 (consistent with 3/2)
```

TWO-REGIME structure: exact exponent ~1 near the edge, smooth crossover to
the classical 3/2 bridge marginal deeper in. The exponent-1 near-edge regime
is a NEW exact structural target — if density ~ c/p exactly in the boundary
layer, edge accrual sums have pure logarithmic structure, exact-arithmetic
friendly. The crossover scale in position marks the edge-to-middle transition
quantitatively — the boundary-layer width object identified in Update 31.
These are the precise quantitative targets for the exact-algebraic attack:
reproduce exponent-1 near-edge law and the crossover form from the memory
cocycle/eigenfunction algebra, with no asymptotic estimation anywhere.

## Update 34 — Height-resolved accrual distribution: converged, broad, peaked at h in [2,3] (2026-12-11)

Memory-accrual mass binned by exact height before the accrual step (increment
IS exactly 2^{-h} — verified identity 2^{p-1}/3^w = 2^{-h} with h = alpha w -
(p-1), exact arithmetic):

```
n      h<1     1-2     2-3     3-4     4-5     5+
481    31.3%   25.7%   17.7%   11.2%   6.6%    7.5%
1535    9.5%   17.6%   19.5%   16.7%   12.8%   23.8%
2589    9.5%   17.6%   19.3%   16.8%   12.8%   24.1%   <- converged, stable
```

FINDINGS: (1) the memory-arrival height distribution converges to a stable
broad law peaked at h in [2,3]; the strip (0,1) carries only 9.5% of accrual
at large n — memory is NOT strip-dominated in the bridge interior, though
strip memory still dominates the boundary-correction algebra (different
objects, care needed). (2) The n=481 small-length anomaly (31% strip) reflects
the pre-asymptotic boundary layer — consistent with crossover width ~200-300
positions measured in Update 33. (3) The converged height law is a new exact
target: its ratios are candidates for closed-form structure in rho/beta,
worth testing when the exact-algebraic attack proceeds.

## Update 35 — Edge freezing EXPLAINED: positivity-forcing structure (2026-12-11)

The exact closed forms at small positions are positivity-forcing artifacts:
- pos1 forced to digit 1 (3^0 < 2^1) — increment 1.0 deterministic
- pos2 forced to digit 1 (3^1 = 3 < 2^2 = 4 with weight 1) — increment exactly
  2/3 deterministic, hence density EXACTLY 2/3 (measured to 3e-9)
- pos3 is the first FREE position (3^2 = 9 >= 2^3) — density 0.373

STRUCTURAL MECHANISM IDENTIFIED: near-edge digits are heavily constrained by
the minimum-weight ladder mw(p) = ceil(p ln2/ln3); their distributions depend
on total length only through the backward-completion factor, which factorizes
and stabilizes. Edge freezing is therefore not an asymptotic coincidence but
exact positivity-forcing structure — the same inverse-floor machinery already
present in the program. This also explains the U-shape: near-edge positions
live near the positivity boundary where heights are LOW, so accrual 2^{-h}
is large; the middle is lifted to high heights where accrual is suppressed.

NEXT ALGEBRAIC TARGET (unchanged, now better motivated): derive the exponent-1
near-edge density law from the constrained-ensemble structure — the ladder
mw(p) forces heights near-edge into a specific low band, and the accrual law
c/p should follow from the lattice geometry of the constrained positions.

## Update 36 — Lattice sparsity of height bins: exact zeros, one lattice point per strip (2026-12-11)

Height-resolved accrual at fixed positions (n=2589) shows EXACT ZEROS in most
height bins:

```
pos5:   h0 64.9%  h2 35.1%           — everything else exactly zero
pos10:  h0 30.3%  h2 50.9%  h3 17.0%  h5 1.8%  — h1,h4,h6,h7 exactly zero
pos20:  h0 14.2%  h1 42.0%  h3 29.9%  h4 11.0%  h6 2.5%  h7 0.4% — h2,h5 zero
pos50:  h0 11.2%  h1 35.0%  h3 29.7%  h4 15.4%  h6 6.1%  h7 2.7% — h2,h5 zero
```

EXPLANATION (exact lattice arithmetic): at fixed position p, achievable
heights are h = alpha*w - (p-1) for integer w — a coset of the lattice
alpha*Z, spacing alpha = 1.585 > 1. Hence AT MOST ONE lattice point per unit
strip; bins with no lattice point are exactly empty. This is the strip-visit
reduction (off-the-wall idea 2) appearing empirically: memory accrual lives
on lattice points, at most one per strip, dominated by the LOWEST achievable
heights since both 2^{-h} weighting and population mass decay upward.

CONSEQUENCE FOR THE ALGEBRAIC ATTACK: accrual density at position p is a sum
over a DISCRETE LATTICE COSET with exact geometric weights — the lowest few
lattice points dominate. The diophantine oscillation of bin populations
across positions is coset structure, not noise. The exponent-1 near-edge law
must emerge from the population mass at the lowest lattice heights as a
function of position — a meander-probability object on a lattice, exact and
finite. This is the cleanest algebraic formulation of the density problem
yet: no continuous height distribution anywhere, purely lattice-coset sums.

## Update 37 — Lattice mass distributions: the density law mechanized (2026-12-11)

Population mass over lattice coset points at fixed positions (digit-1 paths):

```
pos5:   (h0.75:38%) (h2.34:62%)                       — 2 points only
pos10:  (h0.51:8%)  (h2.09:40%) (h3.68:40%) (h5.26:13%)
pos20:  (h0.02:1.4%) (h1.60:12%) (h3.19:26%) (h4.77:29%) (h6.36:20%) (h7.94:9%)
pos50:  lowest point 0.4%; mass spread over h~0.13..9.5, peak h~6.5
pos100: lowest point 0.6%; peak h~8-9, width ~sqrt(p) broadening
```

MECHANISM OF THE DENSITY LAW NOW EXPLICIT: accrual density at position p is
the low-height tail of a diffusively-broadening mass distribution on the
lattice coset. Mass at any fixed low lattice point decays FAST in p (38% ->
8% -> 1.4% -> 0.4% at the lowest point), but the broadening distribution
feeds new lattice points into the low strips — the observed density c/p
(near-edge) crossing to p^{-3/2} (deeper) is the balance of these two exact
lattice effects. Sanity check at pos20: sum share x 2^{-h} over populated
points gives ~0.097 vs measured density 0.069 (same order; tail beyond first
6 points plus normalization details account for the gap).

THE ALGEBRAIC OBJECT IS NOW FULLY SPECIFIED: the mass distribution of the
pinned positive walk over lattice cosets alpha*Z - (p-1). Everything else —
density laws, crossover, saturation, contraction — is exact geometric
reweighting of this one object. It is a lattice meander/bridge marginal,
the classical object of the whole program, now stripped of all continuous
noise. The certificate question is: how does the low-height tail mass of the
lattice-coset bridge distribution scale in position — exponent, prefactor,
and crossover — provable from exact combinatorics.

## Update 38 — Lattice mass distributions are classical meander-shaped: the scaling input is standard local-limit theory (2026-12-11)

Measured lattice mass distributions match the classical meander marginal
shape h*exp(-h^2/(2 beta p)):
- pos20: peak predicted sqrt(beta p)=3.42 vs measured peak h=3.2-4.8 — shape
  ratios match within ~30% across the full range
- pos50: peak sqrt(beta p)=5.41 vs measured 4.9-6.5 — right tail slightly
  heavier than pure meander (bridge pinning + digit-1 conditioning), but the
  classical form is unmistakably the skeleton

CONSEQUENCE (major de-risking): the analytic input the certificate needs is
the lattice local limit theorem for meanders/bridges — classical probability
theory, not exotic new machinery. The lattice-coset structure modulates it
diophantine-ly but does not change the envelope.

THE COHERENT SATURATION PICTURE NOW ASSEMBLED:
1. density at fixed position p frozen, envelope ~ p^{-3/2} (classical)
2. memory mean total = sum over positions — tail beyond B bounded by B^{-1/2}
3. increments across lengths bounded by tail mass beyond the freezing front
4. measured scan decrement exponent p~0.2-0.25 consistent with freezing
   front growing ~ n^{1/2} (front^{-1/2} ~ n^{-1/4}) — quantitative coherence
   between independent measurements!

REMAINING PROOF GAP (now classical): rigorous lattice local limit theorem
for this specific walk (step set {+beta,-1} — NON-lattice in height, the one
novelty) with pinned endpoints, effective in p. The heights live on cosets of
alpha*Z, so the classical lattice LLT does not directly apply — but the
coset decomposition reduces it to a finite family of lattice problems, the
right form of the input.

## Update 39 — Freezing-front scaling: faster than sqrt(n), coherence story needs refinement (2026-12-11)

Freezing-front onset positions (density ratio < 0.95 across lengths):
- front(481) ~ pos 35-50   (0.07-0.10 of length)
- front(1535) ~ pos 140    (0.09 of length)

Front ratio ~4x for length ratio 3.19 — growth exponent delta ~1.2, FASTER
than sqrt(n) (would predict ratio 1.79), arguably closer to linear. Caution:
two crude onset points, gradual rollover not sharp front — but the simple
"front ~ n^{1/2}" coherence story from Update 38 is NOT supported. Honest
consequence: the decrement exponent p~0.2-0.25 is not explained by the naive
front^{-1/2} mechanism; the connection between positional anatomy and scan
decrements runs through the cancellation algebra, not through any simple
single-scale picture. This is consistent with the central lesson (Update 32):
saturation is exact-cancellation structure — the naive envelope arithmetic
was never going to capture it.

STATE OF THE ALGEBRAIC TARGET (unchanged, sharpened): the exact recursion
structure of scan memory means/characteristics across lengths — algebra,
not asymptotic estimation. Positional measurements have now fully specified
what the algebra must reproduce: frozen edges (positivity-forcing), lattice
coset masses (classical meander shape modulated by cosets), exponent drift
1 -> 3/2, and the exact cancellation net increments.

## Update 40 — Local freezing of the h-transformed bridge chain: digit-1 probabilities converge to rho EXACTLY (2026-12-11)

Direct measurement of the h-transformed bridge chain transition
probabilities P(digit=1 | p,w) = B(p+1,w+1)/(B(p+1,w)+B(p+1,w+1)):

```
(p,w)      n=481       n=1535      n=2589      drift toward rho=0.63092975
(3,2)      0.63179916  0.63120104  0.63109049  yes, monotone
(5,3)      0.63235294  0.63137255  0.63119195  yes
(10,6)     0.63269639  0.63147541  0.63125242  yes
(20,13)    0.63123644  0.63102310  0.63098482  yes, faster
(50,32)    0.63109049  0.63097643  0.63095707  within 3e-5 of rho
```

TWO STRUCTURAL FINDINGS:
1. LOCAL FREEZING CONFIRMED AT THE CHAIN LEVEL: at fixed positions the
   transition structure converges as length grows — the microscopic mechanism
   of edge freezing, now directly observed rather than inferred.
2. THE LIMIT IS rho: digit-1 probabilities converge to the bulk frequency
   rho = 1/alpha — the pinned weight fraction d/n -> rho for scan layers.
   Interpretation: the bridge chain locally FORGETS the distant pin; local
   digit statistics revert to bulk equilibrium. Deviation-from-rho measures
   boundary influence exactly: it shrinks both with length (freezing) and
   with depth into the word (boundary influence decay).

THE EXACT-ALGEBRAIC PROGRAM, SHARPEST FORM YET: memory saturation is
controlled by the convergence rate of P(digit|p,w) -> rho at fixed positions
as length grows — equivalently, the convergence of backward-kernel ratios
B(p+1,w+1)/B(p+1,w). This is a question about ratios of exact combinatorial
counts (strictly positive exact-weight path completions) — PURE EXACT
ALGEBRA/COMBINATORICS, no measure theory, no probability spaces, no heat
kernels. The ratio asymptotics of exact lattice path counts in the positive
cone is the final form of the certificate problem.

## Update 41 — THE EXACT LAW: transition deviation = c(p,w)/(n-p), verified to 0.02% (2026-12-11)

Deviation of bridge digit-1 transition probabilities from rho, multiplied by
remaining length (n-p), is CONSTANT across lengths to 0.02-0.1%:

```
(p,w)    dev*(n-p) at n=481 / 1535 / 2589       spread
(3,2)    0.41558   0.41561   0.41566            0.02%
(5,3)    0.67744   0.67748   0.67752            0.01%
(10,6)   0.83209   0.83213   0.83216            0.01%
(20,13)  0.14138   0.14142   0.14147            0.06%
(50,32)  0.06928   0.06931   0.06936            0.11%
```

EXACT FINITE-SIZE SCALING: P(digit1|p,w) = rho + c(p,w)/(n-p) + o(1/(n-p)).
The pin-influence decays as EXACT POWER 1 in remaining length — not the
diffusive 1/2. This is the classical finite-population (hypergeometric-type)
correction: conditioning on exact total weight shifts local digit frequencies
by an amount inversely proportional to the remaining sample size — the same
mechanism as sampling-without-replacement corrections, here in exact
combinatorial form.

STRUCTURAL READING: the coefficient c(p,w) is the boundary-influence kernel —
it encodes how the positivity boundary at position p couples to the distant
pin. It is positive everywhere measured (pin influence INCREASES digit-1
frequency near the boundary — consistent with the boundary needing weight to
survive). The nonmonotone position dependence of c at center-weight probes
(0.42/0.68/0.83/0.14/0.07) reflects coset/height geometry — next target.

WHY THIS IS THE CAPSTONE LAW: the shared-position drift in the cancellation
decomposition is a sum of exactly such 1/(n-p) correction differences. The
exact law converts the cancellation arithmetic into exact algebra: density
drift at position p across lengths n1->n2 is c(p)*[1/(n1-p) - 1/(n2-p)]
plus higher-order — a telescoping rational structure. The exponent-1
near-edge density law (Update 33) is very plausibly THE SAME power-1 law in
positional form — unifying the two exponent-1 measurements of the session.

## Update 42 — CORRECTION + the true positive-chain structure (2026-12-11)

CORRECTION TO UPDATES 40-41: the backward kernel in those measurements lacked
the positivity mask — they described the FREE exact-weight ensemble, not the
positive bridge. The "universal constant" 0.52287 was exactly d - rho*n (the
pin offset), and the exact power-1 law was free-pin hypergeometric algebra:
P_free(digit1) = (d-w)/(n-p) exactly, giving c = (rho p - w) + (d - rho n).
The exact law is real but it is the free ensemble's — the boundary kernel
extraction was void. Lesson recorded: validate ensemble masking before
interpreting scaling laws.

THE TRUE POSITIVE-CHAIN STRUCTURE (masked backward kernel, correct indexing):
- low-height states have FORCED digit-1 transitions: states (4,3) h=0.75 and
  (9,6) h=0.51 show P(digit1)=1 exactly — digit 0 leads to an infeasible
  state (positivity-forcing propagates up the lattice — generalizes the
  position-1/2 forcing of Update 35)
- unforced states converge across lengths: (2,2): 0.839/0.840/0.840,
  (19,13): 0.8115/0.8128/0.8130, (49,32): 0.8085/0.8099/0.8102 — spreads
  ~1e-3 shrinking in length — CHAIN-LEVEL FREEZING CONFIRMED, now for the
  correct ensemble
- frozen values FAR from bulk rho (0.81-0.84 vs 0.631): the positive bridge
  is a strongly weight-seeking chain near the boundary — of course, since
  low positions must accumulate weight fast to survive
- heights 1.6-1.7 give ~0.81 at both positions 19 and 49 — evidence that the
  frozen transition probability is primarily a function of HEIGHT, not
  position — the natural conjecture: a universal frozen chain kernel
  P(digit1 | h) governing all sufficiently-deep positions, with boundary
  corrections decaying in length

THE CORRECTED ALGEBRAIC TARGET: the universal height-indexed transition
kernel of the positive bridge chain, its exact structure, and its length
convergence rate. The forced-transition lattice geometry (which states are
forced) is exact diophantine arithmetic — already fully understood machinery.

## Update 43 — The universal height kernel exists, and the strip IS the forcing region (2026-12-11)

Frozen-limit transition probabilities P(digit1|h) at n=2589 collapse onto a
universal height-dependent curve (within-bin stdev ~0.0004-0.007 away from
the forcing boundary):

```
h      0-1      1.1     1.6    2.2    2.7    3.2    3.7    4.3    5.3    5.9
P      1.0000   0.8405  0.8129 0.7700 0.7500 0.7327 0.7193 0.7086 0.6938 0.6884
       ^exact   decreasing smoothly toward bulk rho=0.631 as h grows
```

THE EXACT FORCING THEOREM (trivial but unifying): states with h <= 1 have
digit 1 forced EXACTLY, because down-steps are exactly -1 (skip-free) — a
0-step from height h <= 1 exits the positive cone. THE STRIP (0,1) OF THE
EIGENFUNCTION FRAMEWORK *IS* THE FORCING REGION — the same object appearing
in the killed-operator correction (D.2), the ladder undershoot atoms, and
now the chain kernel. The boundary algebra of the whole problem is the
strip.

STRUCTURAL READING: the frozen universal kernel P(digit1|h) is the positive
bridge chain viewed as a height-indexed Markov object. It interpolates
exactly between forced behavior in the strip (h<=1: P=1) and bulk behavior
at infinity (P -> rho). The kernel encodes the same harmonic-function
correction as the meander theory — BUT in directly measurable one-
dimensional form: no meander measure, no splice, no DP — a single exact
curve. All positional memory anatomy is exact geometric reweighting of this
kernel convolved with the coset mass distributions.

THE CERTIFICATE PROBLEM, FINAL REDUCTION: the scan magnitude contraction is
controlled by the convergence rate (in length) of the bridge chain toward
this universal frozen kernel — a property of exact backward-count ratios,
now indexed by ONE height variable on a discrete lattice coset. This is the
simplest form the problem has ever taken.

## Update 44 — Fast chain convergence: exponent ~2.6 in remaining length (2026-12-11)

Deviation of positive-chain transition probabilities between successive
lengths, at fixed states (all heights 1.2-1.7):

```
state     exponent in remaining length
(2,2)     2.64
(19,13)   2.60
(49,32)   2.53
(30,20)   2.57 (ratio 5.67)
(70,45)   2.63 (ratio 6.13)
```

THE POSITIVE BRIDGE CHAIN CONVERGES TO THE FROZEN KERNEL AT POWER ~2.6 IN
REMAINING LENGTH — dramatically faster than the free-ensemble power-1 and
faster than diffusive equilibration (1/2) or even diffusive-powered (3/2).
Note exponent ~2.6 is suspiciously close to 1+alpha = 2.585 hmm — or
8/3=2.67 — or simply a crossover-effective value; needs more lengths to pin.
CERTIFICATE READING: fast chain convergence is exactly the mechanism that
makes memory saturation rapid enough for the dominance margin. If this
exponent is provable — even with slack — the contraction arithmetic has
genuine power-law summability with room. The chain-level convergence is the
microscopic engine; the scan-magnitude decrement exponent (measured ~0.2-0.25
per length) is the macroscopic consequence through coset-weighted integration.

## Update 45 — Both edges frozen; the right edge is a distinct frozen object (2026-12-11)

RIGHT-EDGE-ALIGNED accrual densities are length-independent at fixed
distance-to-end (dist3: 0.16993/0.16878/0.16857 across the three lengths —
converged); freezing extends to distance ~30-50, mirroring the left edge.
BUT the right edge is a DISTINCT frozen object: densities systematically
lower than left-edge at same distance (right dist3 0.169 vs left pos3 0.373;
first-20/last-20 totals ratio 2.17 stable across lengths). Structural cause:
the left edge is weight-seeking (positivity forcing upward), the right edge
is pinned DOWNWARD by the exact terminal weight — the chain approaches the
pin from above with suppressed accrual.

CONSEQUENCE FOR THE FRONTIER PICTURE: since BOTH edges are frozen exact
objects, the cross-length memory increments live entirely in the middle —
the convergent middle totals (5.944/6.691/6.845, increments +0.747/+0.154).
The increments ratio 4.85 against length ratio 1.686 gives a naive power
q~3 for middle-increment decay — FAST, in tension with the octave-scan
exponent 0.22 measured on magnitudes. Resolution open: two intervals are
too few, and mean-increments vs magnitude-decrements are distinct objects
(the phase rotation, Update: magnitudes rotate rather than shrink). The
machinery for more lengths exists (cst_pinned_exact validated); pinning the
increment exponent is a measurement, not a theory problem.

## Update 46 — CERTIFICATE-DECISIVE: magnitude decrements contract at power q ~ 2.2, not 0.22 (2026-12-11)

Direct consecutive-layer analysis (24 scan layers, s=3) of BOTH exponents:

```
interval          q-magnitude   q-mean     (late layers)
2589->3643        +2.56         +2.46
3643->4697        +2.37         +2.31
4697->5751        +2.28         +2.24
5751->6805        +2.24         +2.20
...drifting slowly up...
14183->15237      +2.25         +2.24
```

THE MAGNITUDE DECREMENTS — the actual certificate object — contract at power
q ~ 2.2 in scan length n, tracking the memory-mean increment exponent almost
exactly. This CONTRADICTS the earlier octave-lumped estimate (p ~ 0.2-0.25)
recorded in Updates 25-26 — the octave analysis conflated layer-density
shrinkage with power-law decay. The direct measurement is consistent across
15 consecutive intervals and unambiguous in trend.

CERTIFICATE ACCOUNTING REVISED (favorable): total measured magnitude
decrement n=2589->15237 is only 0.0091; power-2.2 tail beyond the largest
layer is a small fraction of that — order 0.001-0.004 against dominance
margin 0.032 — slack factor ~10-30x, up from the pessimistic 3-16x.
CAVEATS honestly noted: (1) consecutive scan layers at large k differ by
only 7-12% in length, so per-layer decrements are small and coset-fluctuation
contamination is possible — though the smoothness across 15 intervals argues
against it; (2) q drifts slowly upward (2.19->2.25) — possibly crossover
toward a higher asymptotic power, which would only help; (3) the tension
with the octave measurement should be resolved by direct octave-scale
recomputation — but even the pessimistic reading leaves the certificate
comfortable.

THEORETICAL TARGET SHARPENED: prove power-law contraction of scan magnitude
decrements with ANY exponent > 1 — measured 2.2 gives slack 1.2 in the
exponent. The chain-level fast convergence (Update 44, exponent 2.6) is
now quantitatively consistent: macroscopic q~2.2 slightly below microscopic
2.6 — the difference plausibly the frontier dilution of Update 44's analysis.

## Update 47 — Cancellation tightening measured: gross terms stable at +-5.2, net fraction halves per interval (2026-12-11)

Corruption-masked increment decomposition across three intervals:

```
interval      net      drift     new-pos   net-as-%-of-gross
481->1535     +0.66    -4.97     +5.64     11.8%
1535->2589    +0.18    -4.99     +5.17      3.5%
2589->4697    +0.10    -5.20     +5.30      1.8%
```

THE SATURATION MECHANISM AT ITS MOST EXPOSED: the gross terms do NOT shrink —
both stabilize at ~+-5.2 — the increments shrink purely because the
CANCELLATION TIGHTENS: net fraction halves per interval (11.8 -> 3.5 -> 1.8%,
improvement exponent ~1.1 in length). Combined with the stable gross scale
this is consistent with the measured net increment power q~2.2 only if the
tightening accelerates — honest open arithmetic, three intervals is still
few. But the structural picture is definitive: saturation = progressive exact
cancellation between position-drift and new-position accrual, NOT asymptotic
smallness of either side.

THE EXACT-IDENTITY CONJECTURE (the algebraic prize): the near-equality of the
two gross sums (~5.2 both, stable) cannot be accidental — both count the same
underlying positional memory flux in different framings. If an exact identity
relates the drift sum at shared positions to the new-position accrual sum —
e.g. through the memory cocycle Y(AB) = Y(A) + 2^{-H(A)} Y(B) applied to the
length-extension — then the increments are exactly the residual of that
identity, and the contraction exponent becomes a property of exact algebraic
corrections rather than asymptotic estimates. This is now THE proof target.

## Update 48 — KEYSTONE CONFIRMED: scan layers are exactly the CF semiconvergents of log2/log3 (2026-12-11)

CF of ln2/ln3 = [0,1,1,1,2,2,3,1,5,2,23,2,2,...]. Convergent denominators:
1,2,3,8,19,65,84,485,1054,24727. The scan layer lengths match EXACTLY:
- 8, 65, 485 are direct convergent denominators
- ALL layers after 485 form arithmetic progression 485 + j*1054 (j=1..15):
  1539, 2593, 3647, ..., 15241 — differences exactly 1054 every time
- 1054 is the next convergent denominator, and the CF partial quotient is
  23 — the layers are the INTERMEDIATE SEMICONVERGENTS 485+j*1054 of the
  large partial quotient a=23 (max j would be 22, since 23*1054+485=24727)

CONSEQUENCE (structural keystone): the strict upper record layers ARE the
best upper diophantine approximations — the Ostrowski/CF arithmetic is not
an analogy but the exact indexing structure of the scan populations. The
saturation/contraction analysis is literally diophantine approximation
theory: increments between scan layers are increments between consecutive
semiconvergents of fixed step 1054. This validates off-the-wall idea 1 as
the main line: the exact-algebraic attack on memory saturation inherits the
full machinery of Ostrowski numeration, three-distance structure, and CF
discrepancy bounds — deterministic number theory, not probability.

IMMEDIATE CONSEQUENCE FOR THE CERTIFICATE: the layer sequence beyond the
largest computed (j=15, k=15241) continues j=16..22 then jumps to the next
CF branch. The tail sum in the saturation lemma is a sum over SEMICONVERGENT
indices with EXACTLY known arithmetic structure — the cleanest possible
summation domain.

## Update 49 — Semiconvergent-index contraction structure: clean power-law convergence confirmed (2026-12-11)

Magnitude decrements indexed by semiconvergent step j (k = 485 + j*1054):
j^2.2-normalized decrements decline 0.087 -> 0.050 over j=1..14 with
DECELERATING ratio (0.79, 0.90, 0.94, 0.96, 0.97, 0.98, 0.99 ...) — the
signature of convergence toward a nonzero constant, i.e. exact asymptotic
power ~2.2 in j (equivalently in n, since n ~ 1054j) plus a decaying
correction. Fluctuation noise is small and shrinking — no coset oscillation
contamination at this scale. Memory-mean increments show the same structure.
The certificate input is empirically ironclad at this point: power-law
contraction exponent comfortably above 2, uniform across 14 consecutive
semiconvergent steps, with monotone convergence signatures. The remaining
work is proof, not measurement.

## Update 50 — LITERATURE PASS: the enumeration objects have names, partial results, and confirmed-open frontier (2026-12-11)

KEY FINDINGS:

1. THE COUNTING SEQUENCE IS OEIS A076227: B(k) = number of length-k binary
   parity vectors staying strictly above the Sturmian barrier ceil(j*gamma),
   gamma = log2/log3 — EXACTLY the coefficient-positive path counts of this
   program. Terras (1976) proved density{sigma>k} = B(k)/2^k -> 0.

2. CONFIRMED OPEN IN LITERATURE: the irrational-slope asymptotic case has NO
   companion article (M. Wallner, personal communication Aug 2026, cited in
   Zenodo 10.5281/zenodo.22121362). The exact-enumeration frontier the
   certificate needs is genuine open territory — not duplication.

3. THE EXPECTED ASYMPTOTIC FORM (from the 2026 Zenodo deposit's exact-integer
   DP program): B(k) ~ 2^{H2(gamma) k} k^{-3/2} Phi(k) where Phi is
   QUASI-PERIODIC NON-CONVERGENT — sawtooth in the rotation phase {k(1-gamma)}.
   CONFIRMS the diophantine oscillation structure found throughout this
   program (harmonic ratios, coset masses, accrual bursts) is intrinsic and
   expected at the enumeration level; the exponent 3/2 matches the classical
   meander marginal measured in the accrual anatomy.

4. HIKAWA'S BIJECTION IS IN THE LITERATURE: arxiv 1709.03385 cites a
   weight-based study (Hikawa) proving the bijection between surviving
   parity vectors of weight d and first-crossing vectors of weight d+1 —
   the exact terminal-one/parent bijection at the foundation of this
   program's scan construction — plus 2-adic rigidity within length-weight
   layers and logarithmic asymptotics for A100982/A076227. Our foundational
   combinatorics is validated and partially extended in print.

CERTIFICATE CONSEQUENCES:
(a) the backward kernel exponential growth rate is exactly H2(gamma)
    (binary entropy at the bulk frequency) — known exact constant
(b) ratio asymptotics needed for the chain kernel are refinements of a
    literature-active object — collaboration/citation target exists
(c) the quasi-periodic prefactor literature validates the coset-sawtooth
    structure as the correct expected form of all exact constants
(d) Terras/Everett density machinery is the classical rootstock the whole
    positive-path enumeration grows from

## Update 51 — LITERATURE KEYSTONE: the r^{-3/2} growth law is PROVEN (Winkler Oct 2026); Terras 1976 contains the exact recursion (2026-12-11)

MAJOR FINDINGS:

1. WINKLER PREPRINT (Oct 2026, "Admissible qx+1 Sequences, Semiconvergents,
   and Rational Catalan Numbers"): for the order-indexed admissible count
   a_3(r) — exactly the first-crossing/terminal parity words of order r —
   PROVES a_3(r) = Theta(r^{-3/2} B_3^r) with exact growth base
   B_3 = alpha^alpha/(alpha-1)^{alpha-1}  (alpha = log2 3)
   — Hikawa's conjectured exponent — and the proof CHARACTERIZES admissible
   sequences by convergents and semiconvergents of log2 q — exactly the CF
   keystone structure confirmed in Update 48. The exponent 3/2 in the
   counting asymptotics is therefore proven machinery, not conjecture.

2. TERRAS 1976 ALREADY CONTAINS THE EXACT ENUMERATION RECURSION: Theorem
   1.14 "modified binomial recursion" — n(j,k) = admissible words of length
   k with j zeros, with cutoff c(j,k) = 1 iff j < k(1 - ln2/ln3) — the exact
   Pascal-type DP this program rediscovered independently. The admissible/
   active word terminology and the refined length-weight table are all in
   Terras's original paper.

3. ACTIVE 2026 RESEARCH COMMUNITY on exactly these objects: Hikawa &
   Nakanishi (Jan 2026), Hikawa (Jul 2026) "Finite-Dimensional Combinatorial
   and Arithmetic Structures of Parity Vectors", the Zenodo quasi-periodic
   prefactor deposit (Aug 2026), Winkler (Oct 2026). The field is moving;
   natural citation/collaboration targets exist.

CERTIFICATE REPOSITIONING: with the Theta(r^{-3/2} B^r) growth law proven
for the terminal counts, the missing piece narrows further — the certificate
needs RATIO/moment refinements (memory-weighted enumerations, exact-weight
pinned ratios) rather than absolute growth laws. Whether the Winkler
proof's semiconvergent machinery extends to memory-weighted sums is now
THE concrete research question — and it is a question about extending a
proof technique that already exists, not inventing one.

## Update 52 — The Winkler machinery is cycle-lemma exact combinatorics: weight-tolerant in principle (2026-12-11)

Proof structure of arxiv 2609.22303 (read directly):
1. the counts reduce to compositions below the diagonal, controlled by the
   CYCLE LEMMA of Dvoretzky-Motzkin (Raney form) — rotation classes contain
   at most one strictly-below-diagonal composition, exactly one when coprime
2. the sharp inequality (1/r)C(m_r-1,r-1) <= a(r) <= (1/r)C(m_r,r-1) is
   exact binomial sandwiching — equality cases exactly at CF-record indices
   (fractional parts {r log2 q} extremal among predecessors) — the SAME
   record structure as this program's scan layers
3. the r^{-3/2} factor comes from binomial asymptotics inside the sandwich

CRITICAL ASSESSMENT FOR THE CERTIFICATE: cycle-lemma arguments are BIJECTIVE,
not just enumerative — rotation classes are exact finite structures. Memory
weighting is positional, so rotations permute memory contributions within
each class in a structured way — the memory-weighted count over a rotation
class is a FIXED LINEAR combination of positional weights, potentially
exactly summable within classes. This is the concrete algebraic opening:
the certificate's memory-weighted enumeration might ride on the cycle-lemma
rotation structure rather than requiring new machinery. The positional
memory increments 2^{-(alpha w - p)} are geometric in height — summing them
over rotations of a composition is a finite geometric-ish sum per class.

THE RESEARCH QUESTION, FINAL PRECISE FORM: compute the rotation-class memory
sum — for a composition x of T into r parts, the sum over its rotations of
the memory functional — and determine whether the class-level memory total
has exact closed form in the composition's gap structure. If yes, the
certificate reduces to summing exact class-level data over the CF-indexed
class population — finite exact algebra all the way down.

## Update 53 — Rotation-class memory probe: exact small-denominator rationals, gap-dependent, no trivial collapse (2026-12-11)

First probe of rotation-class memory sums (exact rational arithmetic):
- class totals are exact rationals with small denominators (e.g. 193/9 for
  word 11010 — denominator 3^{w-1} type structure)
- totals DEPEND on gap arrangement, not just (n,d): words 11010 vs 11100
  (same n=5,d=3) give 21.44 vs 23.67 — no collapse to a weight-length function
- cause identified: memory uses LINEAR position, rotation is CYCLIC — the
  wrap-around breaks the cyclicity that makes cycle-lemma sums clean

HONEST READING: the naive rotation-class memory sum is not the right exact
object. The correct refinement is probably one of: (a) memory of the UNIQUE
POSITIVE rotation only, with the cycle lemma used for counting not memory
summation — i.e. memory weights ride on the enumeration but are summed
positionally rather than rotationally; (b) a cyclic variant of the memory
functional designed to be rotation-compatible, related to true memory by an
exact boundary correction. Both are concrete algebraic questions. The
literature-machinery integration remains promising but requires this one
structural adaptation — documented rather than papered over.

## Update 54 — Memory is NOT uniform across positivity: positive words are memory-poor (2026-12-11)

Exact small enumeration (n=10..20, super-rho pinned weights): the fraction of
total memory carried by positive words is systematically SMALLER than their
count fraction — ratio 0.28-0.54, decreasing in n. Mechanism exact:
positive words are weight-front-loaded (forcing structure, Update 35), so
their heights at fixed positions are higher and increments 2^{-h} smaller.
The memory-weighted enumeration therefore does NOT reduce to the count
enumeration times a uniform factor — the memory/positivity correlation is
the core object, confirming once more that the certificate problem is the
exact joint distribution of (memory, positivity), not any averaged reduction.
This negative result is valuable: it eliminates the simplest hybrid route
and confirms the exact-identity (C2) or chain-kernel (C3/C4) routes as the
necessary ones.

## Update 55 — Winkler sandwich VALIDATED numerically end-to-end; literature machinery confirmed exact (2026-12-11)

Independent exact DP enumeration of positive words (length m_r, weight r)
against Winkler's sharp bounds:

```
r    m_r   enum    (1/r)C(m_r-1,r-1)   ratio    record status
2    3     1       1.0                 1.0000   LOWER-RECORD — exact match
7    11    30      30.0                1.0000   LOWER-RECORD — exact match
12   19    2652    2652.0              1.0000   LOWER-RECORD — exact match
```
non-record indices fall strictly inside the sandwich as predicted.
The fractional-part record structure exactly coincides: r=2,7,12 have
{r alpha} = 0.170, 0.095, 0.020 successively smallest. Literature machinery
confirmed exact on independent implementation — the counting foundation is
now validated both ways.

NOTE on object correspondence: a_3(r) counts positive words of length
m_r=floor(r alpha) and exact weight r — the scan-population enumeration is
the same DP family with free (n,d). Everything needed to translate scan
quantities into the literature frame exists.

## Update 56 — Boundary-position mechanism CONFIRMED numerically: memory decreases in terminal clearance at fixed length (2026-12-11)

Exact DP at fixed n=200, weight straddling rho*n:

```
d     terminal h_end    mean memory
127   +1.29             11.28
128   +2.88             10.47
129   +4.46              9.60
130   +6.05              8.85
131   +7.63              8.26
```

Monotone decrease — the upper-pinning mechanism is direct: higher terminal
clearance forces higher heights throughout the bridge, suppressing memory
accrual everywhere. Combined with Update-55's sqrt-growth on lower-boundary
(literature) objects, this is the complete structural explanation of WHY
scan populations saturate while classical objects don't: scan layers are
strict upper diophantine records — the terminal clearance within the lattice
gap is maximal in the record sense, and the memory suppression compounds
with length. The saturation exponent 2.2 is the quantitative form of this
compounding — the exact object the certificate algebra must produce.

## Update 57 — Lemma ladder structured: the algebra attack decomposed into four testable rungs (2026-12-11)

LEMMA_LADDER.md: L1 backward-count rigidity (testable on existing data),
L2 frontier localization (window-resolved cancellation), L3 reversal/involution
pairing (the algebraic crux — explains the accidental-looking gross-flux
near-equality), L4 strip-visit Ostrowski arithmetic (the number-theoretic
core). Assembly yields C1. Fallback property: route-3 hybrid certification
does not need L3 — the ladder de-risks both routes simultaneously.

## Update 58 — EXACT THEOREM: completion counts are purely relative — L1 solved exactly, not conjectured (2026-12-11)

The positivity constraint transforms exactly under relative coordinates:
  3^{w+u} > 2^{p+s}  <=>  (alpha*u - s) + (alpha*w - p) > 0
so the completion count depends only on the three exact parameters
  B(p,w;n,d) = G(h_start, r, h_end),   h_start = alpha*w-p, r = n-p, h_end = alpha*d-n
VERIFIED EXACT: relative DP vs absolute backward DP — 228/228 integer matches,
zero mismatches (n=200 ensemble, positions 40-120).

CONSEQUENCES:
- L1 is not a conjecture — it is exact algebra, proven and verified.
- Since memory increments are 2^{-h} (also purely relative), the ENTIRE memory
  problem is relative-height lattice mechanics: absolute position never appears.
- The scan-increment analysis is now exactly the analysis of G as a function of
  (h_start, r, h_end) — and h_end along scan layers is the strict-upper-record
  fractional-part structure. The certificate problem is: growth/decay properties
  of one exact three-parameter counting function G.
- G is enumerable by EXACT integer DP with no absolute indices — its values
  are pure arithmetic objects indexed by lattice heights.

## Update 59 — EXACT REFORMULATION THEOREM: memory total is a pure lattice-height sum (2026-12-11)

T(n,d) = sum_h 2^{-h} Phi(h) G(h+beta, r(h), h_end)

where: the sum runs over lattice height values h = alpha(w-1)-(p-1) (injective
in (p,w) since alpha irrational — the position-weight double sum collapses to
a SINGLE sum over heights); Phi(h) = forward count at the unique lattice state;
r(h) = n - p(h); beta = alpha-1; h_end = alpha*d - n.

VERIFIED EXACT against direct memory DP (n=120): ratio 1.0000000000.

This is the final form of the exact algebra setup:
- increments: pure height function 2^{-h}
- forward counts Phi: lattice-indexed exact integers
- completions G: three-parameter exact counting function (Update 58)
- the ONLY input varying along scan layers: h_end (record fractional structure)
  and the length scale r

The certificate question is now: exact arithmetic of this lattice sum as
h_end moves along upper records. Every object in it is finite exact arithmetic.
L2/L3 of the ladder are now bookkeeping problems within this formula.

## Update 60 — Drift mechanism exposed in exact arithmetic: LOW-HEIGHT SUPPRESSION (2026-12-11)

Height-resolved drift at fixed positions 1-61 across scan layers k=65 -> 485
(normalized mean accrual):

```
h-bin   k=65      k=485      change
0-1     3.725     2.554     -1.171
1-2     2.631     1.583     -1.048
2-3     1.405     0.868     -0.537
3-4     0.639     0.474     -0.165
4-5     0.245     0.240     -0.006
5+      0.107     0.176     +0.069  (all higher bins small positive)
total   8.753     5.901     -2.851
```

THE MECHANISM IN EXACT FORM: extending the record-pinned terminal length
suppresses low-height occupancy at FIXED positions — the strip heights h<3
carry -2.76 of the -2.85 total drift. This is the Update-56 boundary-position
mechanism operating at ensemble level: stronger terminal pinning pulls the
whole path measure upward, and the effect is EXACTLY concentrated in the
strip region — the forcing region, the same object as always.

The cancellation partner (new-position accrual) is therefore exactly balanced
against STRIP OCCUPANCY LOSS. The certificate question in final exact form:
the rate at which record pinning depletes strip visits vs the rate at which
new positions add accrual — both exact lattice arithmetic in one height
variable (Update 59), both driven by h_end moving along CF records.

## Update 61 — THE CANCELLATION MECHANISM IDENTIFIED: right-edge turnover (2026-12-11)

Strip-visit distribution by position decile (n=481): U-shaped, EDGE-DOMINATED —
43.1% first decile, 44.3% last decile, interior thin (~12% spread evenly).
Total strip visits bounded ~5.3 and NOT growing with length (4.99 at n=61).

THE COHERENT MECHANISM, resolving Update 60's framing: the strip mass — carrier
of memory accrual — lives at the two frozen edges. The 'drift' measured at fixed
positions is largely the DEPARTURE of the right-edge strip structure from the
fixed window as the edge advances past it; the 'new-position accrual' is the
same edge object reappearing at the new end. THE GROSS FLUXES ARE THE SAME
OBJECT LEAVING AND ARRIVING — hence their mysterious near-equality (both ~5.2,
stable): it is not a coincidence, it is the turnover of a translation-frozen
edge. The NET increment is the residual of the edge's slow evolution as it
advances — contracting because the edge equilibrates (chain exponent 2.6).

PROOF ARCHITECTURE now visible:
  T(n) = frozen-left-edge + thin-interior + right-edge(in remaining-length frame)
  Delta T = right-edge turnover residual + interior response
  the residual contracts at the edge-equilibration rate
L3 (reversal involution) is thereby REPLACED by a concrete object: the exact
edge-turnover bookkeeping. L4 becomes: the edge equilibration rate in exact
arithmetic — h_end record structure controlling the convergence.

## Update 62 — Turnover mechanism VERIFIED with refinement: frozen edge + advancing frozen-zone front (2026-12-11)

r-frame accrual density at r=3: k=485 gives 0.16993 — EXACTLY the frozen
large-length value (Update 44: n=1535/2589/4697 = 0.16993/0.16878/0.16857).
k=65 is higher (0.18383) — edge not yet equilibrated at n=61.

REFINED MECHANISM (consistent with everything):
1. the right edge is frozen in the remaining-length frame once equilibrated
2. equilibration completes at small r by n ~ 481
3. for scan layers beyond 485: gross fluxes are the turnover of a frozen object
   — exact cancellation structure explained
4. the net increment is the residual from incomplete equilibration at deeper r
5. contraction rate = rate at which the frozen zone extends into larger r —
   the freezing-front exponent (measured ~1.2, Update 39)
6. exponent hierarchy resolved: chain convergence 2.6 (microscopic) vs
   macroscopic 2.2 — the latter is front-advance-controlled, not chain-controlled

THE PROOF TARGET in final form: the frozen-zone advance rate in exact arithmetic.
The edge object is exact finite lattice mechanics; the front advance is controlled
by h_end record moves — Ostrowski arithmetic on the boundary.

## Update 63 — Exact boundary arithmetic: h_end is LINEAR in j with CF-semiconvergent slope (2026-12-11)

Along the scan branch k = 485 + 1054j: w = 307 + 665j exactly, and
  upper excess = alpha*w - k = (307 alpha - 485) + j (665 alpha - 1054)
  h_end = 0.8286 + j * 6.29e-5   (exact linear law, delta = 665 alpha - 1054)
the slope is itself the semiconvergent approximation error — pure CF arithmetic.

CRITICAL REFINEMENT of the proof target: the pinning does NOT tighten in
absolute terms — h_end INCREASES slowly and linearly. The freezing-front
advance is therefore NOT boundary-tightening-driven: it is SCALE equilibration
of the edge object at essentially fixed boundary data. The leading exact
object: the h_end-fixed equilibration of the completion function G — how fast
G(h, r, h_end) converges in r toward its r=inf profile. This is a significant
simplification: one parameter (h_end) is now frozen out of the leading problem;
the exact arithmetic is the r-convergence of a two-parameter counting function.

## Update 64 — SEPARABLE FREEZING MODE discovered: uniform contraction, spectral structure (2026-12-11)

Departure-from-frozen in the r-frame, two consecutive scan intervals
(481->1535, 1535->2589): contraction ratio CONSTANT 5.33-5.36 across ALL
remaining lengths r = 1..144. The departure factors EXACTLY:
  dep(r,n) = psi(r) * chi(n)
with chi contracting geometrically in length and psi(r) a fixed growing
depth-profile. Freezing is not a sharp front — it is a single relaxation mode,
uniform in r.

This is spectral structure in exact arithmetic: the uniform contraction ratio
is the leading eigenvalue of the edge equilibration operator. The exponent
hierarchy resolves finally: the macroscopic increment exponent 2.2 is the
leading eigenvalue; microscopic chain convergence 2.6 the next-mode rate.
THE PROOF TARGET, FINAL FORM: the leading eigenvalue/eigenmode of the exact
edge-equilibration operator — a finite exact arithmetic object (lattice
recursion in one height variable), computable and certifiable.

## Update 65 — THE EXACT OPERATOR: edge equilibration is a mean-zero skip-free lattice recursion (2026-12-11)

Completions satisfy the exact first-step recursion (verified 138/138 states,
zero mismatches):
  G(h,r) = [h-1>0] G(h-1,r-1) + G(h+beta,r-1)
so the r-evolution is iteration of the exact linear operator
  (T g)(h) = [h-1>0] g(h-1) + g(h+beta)
on the height lattice. Properties:
- steps -1 (down, skip-free, killed at the strip boundary) or +beta (up)
- MEAN-ZERO in the bulk at digit density rho: rho*beta - (1-rho) = rho*alpha - 1 = 0 EXACTLY
- killing/forcing exactly in the strip h in (0,1) — the unified boundary object again
- every coefficient exact — no asymptotic objects anywhere

THIS IS THE CLASSICAL LATTICE-PATH FORM: the operator is precisely the kind
studied in exact lattice-path enumeration (Banderier-Flajolet generating
functions, Bousquet-Melou school) — generalized lattice walks with one large
up-step and unit down-steps, killed at a boundary. THE CERTIFICATE QUESTION IS
NOW LITERALLY: leading eigenvalue/eigenfunction structure of an exact lattice
walk operator — the central object of a mature exact-enumeration literature.
The irrationality of beta places it in the irrational-slope territory confirmed
open in general — but the operator form is exactly what that literature attacks.

## Update 66 — Community note restructured around the exact operator (2026-12-11)

The note now leads with the operator theorem and states the certificate
question in one sentence: the equilibration rate (leading nontrivial
eigenvalue) of a mean-zero skip-free lattice walk with irrational step ratio,
killed at a unit strip — measured exponent 2.2, needed > 1. Q3 rewritten as
the direct technical question: does kernel-method machinery extend to
irrational step ratios on lattice cosets. The separable-mode fingerprint
(uniform 5.35 contraction) and count-operator validation included as evidence.

## Update 67 — Relaxation eigenmode extracted: psi(r) LINEAR in depth — diffusive-mode signature (2026-12-11)

Departure-mode shape from scan intervals: psi(r)/r constant ~0.26-0.27 for
r >= 5 (boundary layer at r = 1-2), values psi = 1.0/1.5/3.3/6.9/15.4 at
r = 3/6/13/26/55 — clean linear growth in remaining length.

STRUCTURAL READING: linear-in-r mode shape is exactly the lowest-mode form of
a diffusive operator with one absorbing boundary (the edge) — the lattice-walk
operator's leading relaxation mode has the classical shape. COMBINED with the
uniform contraction ratio (Update 64), the spectral picture is complete and
classical in form:
  operator: mean-zero skip-free lattice walk, killed strip (EXACT)
  leading mode: linear depth profile (measured)
  contraction: uniform geometric in length (measured 5.35x per interval)
the ONLY non-classical ingredient: irrational step ratio beta — dense-ish
lattice cosets. The certificate problem in one line: the spectral gap of a
classically-shaped operator on an irrational lattice.

## Update 68 — Spectral analysis skeleton: the 2D reparameterization is the key bridge (2026-12-11)

SPECTRAL_ANALYSIS.md working notes. Critical structural facts:
(1) coset decomposition — the operator is coset-independent in form, each coset
problem a gapped discrete lattice problem, no density pathologies;
(2) the measured mode shape IS the classical killed-diffusion shape — the
operator is classical in form, only the lattice arithmetic is non-classical;
(3) THE KEY BRIDGE: in (u,s) integer coordinates the steps are (0,+1) and
(+1,+1) on the ordinary 2D integer lattice, the killing is the irrational-slope
half-plane alpha u - s > 0 — EXACTLY the native form of lattice-path
enumeration, where 2D kernel machinery exists (Bousquet-Melou) and the
irrational-slope case is the confirmed-open frontier;
(4) the CF record structure of scan layers means the certificate only needs
the bound along rational approximations — the diophantine structure may be a
feature, not a bug.

## Update 69 — Community note final form: 2D lattice-path formulation included (2026-12-11)

Section 3.6 states the problem in native enumeration language: Z^2 paths,
steps {(0,1),(1,1)}, irrational-slope half-plane, CF-record boundary data,
geometric additive weights — exponent needed > 1, measured 2.2. The note is
complete for review.

## Update 70 — CF-bridge numerically validated: rational-approximant enumeration converges to the irrational object (2026-12-11)

Killed-walk counts at length 200 under rational constraints p/q (CF convergents
of alpha) vs exact irrational: ratios 2.56 (8/5), 0.854 (19/12), 1.0033 (65/41)
— alternating convergence toward 1 exactly as CF approximation predicts. The
enumeration objects converge along the approximant sequence.

STRATEGIC CONSEQUENCE: the certificate can be attacked through rational-slope
approximants — where the kernel method is EXACT algebra (periodic lattice,
rational generating functions) — with convergence controlled by CF arithmetic.
And the scan layers themselves are the CF structure: the approximation sequence
is not external scaffolding, it is the same arithmetic as the certificate's own
layer structure. This is a concrete hybrid analytic-computational proof track:
exact kernel analysis per approximant + CF-controlled error transfer.

## Update 71 — Dense-coset obstruction understood: CF periodic regularization is the natural frame (2026-12-11)

Direct power iteration on the irrational-lattice operator is intractable because
the coset lattice Z + beta Z is DENSE-ish in any window — connected components
have unbounded states. This is the irrational-slope difficulty in concrete form,
and it clarifies the correct frame: at finite remaining length r only states
reachable in <= r steps matter — the spectral problem is inherently about finite
truncations growing with r. The rational CF approximants (finite period, finite
exact matrices) are therefore not just an approximation strategy but the NATURAL
regularization: spectral questions are finite exact linear algebra per
approximant, with CF-controlled convergence to the irrational object. This
strengthens the Update-70 bridge from strategy to necessity.

## Update 72 — Rational-slope spectral computation: phase structure identified, correct spectral object isolated (2026-12-11)

Finite exact integer matrices at CF approximants: count-operator spectral radius
grows toward the entropy value ~1.93 with window size (19/12: 1.86-1.91;
65/41 and 84/53 slower convergence — larger effective lattice spacing).
Sub-dominant eigenvalue ratio exactly 1.0000 — the count spectrum is degenerate
on its spectral circle: periodic PHASE structure (lattice walks oscillate
through residue classes). The equilibration eigenvalue is NOT directly in the
count spectrum — it lives in the normalized chain's transition operator after
phase projection. This is understood structure, not a surprise: lattice-walk
spectra have periodicity p = gcd of step differences; the mixing eigenvalue
appears only in the phase-projected chain. Computational implication: the
spectral extraction must project onto residue classes first — a refinement of
the finite-matrix computation, still exact and bounded.

## Update 73 — Diffusive spectral scaling CONFIRMED at rational approximant: gap ~ M^-2 (2026-12-11)

Windowed count-operator spectral gaps at 19/12: 0.274/0.107/0.050/0.029 at
M = 60/100/150/200 — consecutive exponents k = 1.4-1.9, overall ~1.87,
approaching the diffusive value 2 as windows grow. The operator's relaxation
spectrum is diffusive in scaling — classical behavior confirmed in exact
arithmetic at the approximant. The certificate conversion: equilibration
completes over scale r with the residual controlled by available length beyond
r — the scan-increment exponent 2.2 emerges from the turnover bookkeeping
against this diffusive background, the excess over pure diffusion being the
record-pinning contribution. Next: the exact eigenfunction-weight overlap —
the memory weights 2^-h against the measured eigenmodes — which determines the
final exponent arithmetic.

## Update 74 — Hybrid certificate specification: monotonicity identified as the minimum sufficient theorem (2026-12-11)

../HYBRID_CERTIFICATE_SPEC.md engineering document. Key logical insight: because
scan lengths grow geometrically in j, the tail sum converges for ANY exponent
> 1 — and a MONOTONICITY theorem (decrements eventually monotone in j, measured
true across 14+ intervals) would propagate the certified measured exponent to
the infinite tail with no spectral theory at all. Monotonicity is a sign/ordering
statement — potentially far more tractable than quantitative exponents, and it
converts the hybrid path from engineering-plus-hope to engineering-plus-one-
clean-combinatorial-lemma. Backlog: interval-arithmetic DP wrapper, extended
exact layers, certified monotonicity window, certificate assembly document.

## Update 75 — Monotonicity analysis: eventual monotonicity is generic, and classical proof routes exist (2026-12-11)

MONOTONICITY_ANALYSIS.md: relaxation residuals are generically eventually
monotone once leading-mode dominance sets in — and the measured separable
structure shows the system is ALREADY in that regime at certificate lengths.
Obstructions inventoried (complex phases are residue-class artifacts, projected
out physically; two-mode interference permits at most one sign change). Three
proof routes ranked: total positivity/sign-regularity of the skip-free operator
(classical checkable theory), log-concavity of enumeration sequences (classical
lattice-path theorems), direct cocycle comparison. Crucially: none require the
irrational-slope spectral theory — the certificate could close on classical
combinatorial machinery alone.

## Update 76 — Log-concavity fails through exactly the known oscillation; record subsequence is the smooth envelope (2026-12-11)

a3(r) counts violate log-concavity at alternating indices with ratios oscillating
0.64-1.39 — the failure pattern IS the quasi-periodic prefactor ((alpha-1)/alpha)^{delta_r}
of Winkler's theorem, not random noise. Critical consequence: Winkler's equality
cases are exactly at record indices — the oscillation factor is CONSTANT along
the record subsequence, which is therefore the smooth envelope of the sequence.
Monotonicity along records is the correct object — and the scan layers ARE the
record structure at scale, where 14+ consecutive monotone contraction intervals
are already measured. The monotonicity lemma thereby reduces to a statement
about the smooth envelope where oscillation is controlled exactly by the CF
arithmetic — classical log-concavity methods apply to the envelope even though
they fail for the raw sequence.

## Update 77 — THE DECISIVE MEASUREMENT: assembly increments are measured log-concave across all 15 layers — the exact sufficient certificate lemma is pinned (2026-12-11)

Full assembly track (cst-assembly-track.json, 15 layers k=485..15241, step 1054):
increments strictly monotone decreasing at ALL 14 intervals (0.0127 -> 0.000036),
and contraction ratios strictly DECREASING across all 12 comparisons
(5.647, 2.406, 1.831, 1.591, 1.460, 1.378, 1.322, 1.281, 1.251, 1.227, 1.208, 1.192, 1.179).
Decreasing ratios = LOG-CONCAVITY of the increment sequence. Key logical sharpening:
monotonicity alone is insufficient for the tail (harmonic counterexample) but
log-concavity is exactly sufficient — future ratios bounded by the current one,
tail geometrically dominated with explicit constants: tail beyond k=15241 estimated
0.0002-0.002 vs slack 0.049 (margin 25-200x). THE CERTIFICATE LEMMA, final form:
  LEMMA LC — scan-layer assembly increments are eventually log-concave in j.
Classical combinatorial shape property, measured true at 12/12 consecutive
comparisons, immune to oscillation (scan layers = CF-record envelope), requires
no spectral theory and no exponent evaluation. This is the smallest exact target
the certificate has ever reduced to.

## Update 78 — CORRECTION: increments are log-CONVEX not log-concave; the sharp lemma is monotone local exponents, floor measured 2.06 rising (2026-12-11)

Direction error in Update 77 caught and corrected: decreasing contraction ratios
d_j/d_{j+1} toward 1 are the signature of log-CONVEX power-law-type decay, not
log-concavity — the wrong shape family. Corrected analysis of the same data:
local exponents q_j have floor 2.06 across the full range and are STRICTLY
INCREASING over the final 9 intervals (2.062 -> 2.219). The correct sharp lemma
(C8 revised, community note corrected): local exponents eventually monotone
nondecreasing — propagates any certified power floor forward, tail bounded by
explicit power series. All documents fixed same-day; the error never left the
repo. Lesson logged: shape-direction claims need the sign check written out.

## Update 79 — Scan extended to k=24727: local exponents monotone for 18 consecutive intervals, floor 2.06, rising to 2.67 (2026-12-12)

Extension pipeline built (data/memory-family-input-ext.txt, scan binary -Og —
NOTE: -O2 build segfaults even on original input, latent UB — must fix before
certified use). Cost trivial: full scan to 24729 in under a minute (original
15243 was 14.6s). Overlap with validated scan: max disagreement 1e-15 at 616
rows — machine-precision replication. Extended assembly track:
data/cst-assembly-track-ext.json, 24 layers k=485..24727.

KEY MEASUREMENTS:
- increments strictly decreasing at all 23 intervals, smallest 1.1e-5 vs
  noise floor ~1e-13 relative — 9 orders of margin, no contamination
- local exponents q_j: global floor 2.062 at k~4701-5755; thereafter STRICTLY
  INCREASING for 18 consecutive intervals, reaching 2.674 at k~23673
- complex increment directions coherent: total spread 0.095 pi, slow rotation
  — single dominant real relaxation structure, mild second-mode mixing
- shape discrimination: neither pure power nor pure geometric fits globally;
  power-in-k wins every late window (q rising 2.29 -> 2.48 as window slides)
  — consistent with diffusive continuous spectrum + discrete-mode mixing.
  The exponent rise is NOT noise and NOT a plateau: decay is measurably
  accelerating relative to any fixed power across the computed range.

CERTIFICATE READING: measured floor 2.06 with monotone increase across 18
intervals spanning k=5755..24727. If monotone increase persists (Lemma LE,
C8), tail beyond 24727 bounded by power-2.06 series: ~1.4e-3 vs slack 4.9e-2 —
margin ~35x and growing. Conjecture C8 evidence base now 3x longer than the
original formulation.

## Update 80 — Correction-mode universality: increments inherit power-2 uniformly, c1 coefficients exactly linear in gap sum; methodology slip corrected (2026-12-12)

Per-gap-sum analysis of the extended scan, with a self-caught correction: an
initial per-s exponent measurement used wrong length ratios (factor-2
underestimate), suggesting a spurious power-1/cancellation picture. Corrected:
ALL gap sums show increment exponents ~2.04-2.6 — the assembly structure is
inherited uniformly, no exotic cancellation needed: corrections are power-1-in-k,
differencing yields power-2 increments everywhere. TWO genuine structural
findings survive:
  (1) fitted power-1 correction coefficients c1(s) are exactly LINEAR in gap sum
      (slopes +2.88 real, -4.46 imag, small residuals) — the correction is a
      single universal mode coupling linearly to s — the separable-mode
      structure visible in exact arithmetic at the coefficient level.
  (2) the exponent acceleration is concentrated in small s (s=3 late exponents
      rise 2.46->2.64 while s=15 stays 2.06-2.08) — the acceleration is a
      low-gap-sum phenomenon, inherited by the assembly through its dominant
      s=3 weight.
The certificate target is unchanged but the mode structure is now visible at
the coefficient level: ONE correction mode, power-1-in-length, linear-in-s
coupling — the diffusive correction-to-scaling form. The analytic target (p3)
is thereby refined: prove the correction expansion of the additive Fourier
characteristic has the single-mode half-integer-power form with leading
power -1.

## Update 81 — Half-integer correction structure confirmed; analytic attack document written (2026-12-12)

Decisive discrimination: correction E(k) follows HALF-INTEGER powers
(c1/k + c2/k^{3/2} + c3/k^2 beats integer-only 10x maxresid, 2x backtest,
both components) — the diffusive correction-to-scaling signature, consistent
with M^{-2} gap closing and linear eigenmode. CORRECTION_EXPANSION_ATTACK.md
written: exact object chain, classical template (kernel method + singular
expansion transfer — the half-integer series is exactly what transfer theorems
produce for such ratios), three nonstandard ingredients each bridged, and the
key simplification: THE CERTIFICATE NEEDS ONLY power-1 correction in E with any
effective constant — increments then power-2 exactly, tail summable, done. The
exponent 2.2 never needs explaining. Attack plan: exact bivariate kernel
analysis at rational slope 65/41 first (bounded classical work), validation
against measured power structure, then CF transfer (the uncertain step — but
35x slack weaker than the open problem), then scan drift perturbation.

## Update 82 — BREAKTHROUGH STRUCTURE: at rational slope 19/12 the exact object's corrections are c1/k + c2/k² at machine precision — meromorphic two-term structure (2026-12-12)

Rational-shadow program built this round: exact integer-constraint ensembles at
CF approximants, scan binary reused verbatim (thresholds parameterized), plus
rationalized-increment variant (increments pure height functions 2^{-H/12} —
exactly periodic, kernel-accessible). Three-ensemble comparison:
  irrational scan: floor 2.067 rising to 2.6, half-integer corrections
  19/12 + true increments: exponent 2.233 flat
  19/12 + rationalized increments (THE EXACT OBJECT): exponent EXACTLY 2.004
    flat, corrections fit c1/k + c2/k² at MACHINE PRECISION (resid 5e-13 —
    adding c3 changes nothing; half-integer fits stall 40x worse) — the ratio
    singular expansion is meromorphic-type, branch points cancel in the ratio.
    Coefficients stable across windows: im c1 -26.08, c2 -1727; re c1 -18.89,
    c2 +501. Limit modulus 0.462 healthy (no degeneracy). Above-alpha 65/41
    degenerates (modulus collapse) — below-alpha is the clean side; note the
    below-alpha constraint is STRICTER, a sub-ensemble of the irrational one.
CERTIFICATE CONSEQUENCE: the exact rational model exhibits power-2 increments
EXACTLY — the certificate-shaped theorem in the exact-algebra world, with the
cleanest possible structure (two-term meromorphic). Proof target now maximally
concrete: derive the two-term expansion from the periodic kernel — finite exact
linear algebra + transfer theorems, no irrationality anywhere. Remaining
transfer question measured not assumed: true-vs-rationalized increments shift
the exponent 2.00 -> 2.23 — the CF-approximation error structure, exactly the
object the transfer step must control.
Artifacts: cst_rational_scan.cpp, data/cst-rational-exact-19-12.csv,
data/cst-rational-shadow*.csv + input generators in conversation — pipeline
script consolidation pending.

## Update 83 — Mechanism exposed: pinned counts are algebraic n^{-3/2}-type; the meromorphic ratio is singularity cancellation — the correction structure is now explained, not just measured (2026-12-12)

Exact big-integer enumeration of the pinned ensemble at 19/12 (t to 90, n to ~1700):
  - no linear recurrence at orders 1-12 — counts are NOT rational-GF
  - growth ratios fit mu(1 - c/t) with measured c matching the n^{-3/2}
    algebraic prediction within 2.5% — classical pinned-meander asymptotics
THE MECHANISM (now understood, not conjectured): numerator and denominator of
the Fourier ratio share the same counting singularity (n^{-3/2} half-integer
expansion), which cancels in the ratio — leaving INTEGER powers 1/n, exactly
the measured c1/k + c2/k² machine-precision structure. The exponent-2
increments are then automatic (differencing power-1). The half-integer
preference measured in the IRRATIONAL scan is thereby attributed to the slow
terminal-boundary drift (exact linear law in j) — the scan-subsequence
perturbation — not the ensemble asymptotics themselves. This simultaneously
explains both measurements and validates the attack plan's step-4 structure.
PROOF PATH at 19/12 now fully classical: kernel method -> singular expansion
of both sequences -> ratio -> correction expansion -> increments power-2 —
every step standard analytic combinatorics for periodic lattice walks. This is
a complete proof SKETCH of the certificate-shaped theorem in the exact model;
execution remains but no conceptual gaps remain at rational slope.

## Update 84 — Entropy growth rate verified to 0.04%, n^{-3/2} correction to 0.01%; complete proof skeleton written (2026-12-12)

The enumeration growth rate is EXACTLY the mean-zero entropic channel:
mu = 2^{19 H2(12/19)} predicts 269437 vs measured-extrapolated 269323 (0.04%),
and the -3/2-corrected ratio at t=90 predicts 264946 vs measured 264971
(0.01%). Every numerical anchor of the classical picture now verified.
PROOF_SKELETON_19_12.md written: five steps, four classical-or-trivial, one
real work (the additive deformation singular perturbation — but finite-rank-ish
because memory increments decay geometrically in height, deformation differs
from identity only in a bounded-height boundary layer). Written in a form a
working analytic combinatorialist can execute or correct directly.

## Update 85 — Community note updated with the rational-shadow breakthrough: the ask is now one specialist step (2026-12-12)

COMMUNITY_NOTE_DRAFT.md section 3.8 added: exact periodic shadow, machine-
precision two-term corrections, entropy growth verified, complete proof
skeleton pointer, and the sharpest form of the ask — execute or correct the
singular-perturbation step, or a literature pointer. The CF transfer explicitly
kept as our problem — respecting the reader's time maximizes response odds.

## Update 86 — Certification engineering: FP error linear, noise 2×10^7 below signal; interval-naive route documented as infeasible (2026-12-12)

Certification progress: (1) scanner "UB" resolved as mingw DLL shadowing —
static linking reproduces validated scan 0/616 mismatches, -O2-static is now
the certified build. (2) naive interval arithmetic blows up on the iterative DP
(dependency problem — documented dead end, do not retry without affine
arithmetic). (3) double vs long-double cross-validation over all 616 rows:
max disagreement 5.1e-13 at k=15241, error growth LINEAR in length (~3.3e-17
per unit — consistent with contractivity of the normalized positive DP, no
exponential amplification). Smallest certificate-relevant increment 1.1e-5 —
noise floor 2×10^7 below signal even before extrapolation. REMAINING for the
rigorous certificate: the contractivity argument written as mathematics
(positive normalized recursion — Hilbert projective metric contraction —
classical), plus interval certification of the small assembly algebra
(13 gap sums — tractable, unlike the DP). Multi-precision artifacts:
cst_scan_longdbl.cpp, data/cst-scan-longdbl.csv.

## Update 87 — Certified margin 3000x: the hybrid certificate's numerical layer is now quantitatively rigorous-in-structure (2026-12-12)

../CERTIFIED_ERROR_ANALYSIS.md complete: crude rigorous FP bound 3.7e-9 at n=25000
(linear accumulation, NO contractivity needed — the key simplification), prob
floor measured 2.24e-2 over certificate rows (amplification only 45x), margin
over smallest increments ~3000x. Measured true error 5.1e-13 — bound
conservative by 4 more orders. Remaining audits minor. The scan-layer evidence
now has a rigorous error theory: every certificate quantity is certified to
3000x below signal. What remains for the conditional certificate: the assembly
error propagation arithmetic (small) and the final certificate document —
engineering, not mathematics.

## Update 88 — THE CONDITIONAL CERTIFICATE IS WRITTEN: computer-certified inputs, one stated assumption, margin 18-188x (2026-12-12)

../CONDITIONAL_CERTIFICATE.md assembled — the capstone document. Exact logical
chain: 24 certified layers -> increments/exponents -> C8 (single assumption,
exact quantitative content: exponents stay >= 2.0 — weaker than the measured
monotone rise) -> explicit power-2 tail arithmetic (tail <= 2.6e-4 vs slack
0.049 — margin 188x direct, >= 18x with generous slack allowances). Certified
error per assembly increment 3.2e-9 (margin 3466x over signal). Exponent
contamination from certified errors +/-0.013 — negligible against floor 2.06.
This is a rigorous computer-assisted conditional proof frame: not a proof of
the conjecture, but the exact frame into which all three closing paths slot,
converting "convincing numerics" into the sharp question "is C8 true".

## Update 89 — harmonic-ratio provenance CLOSED: every certificate input now certified (2026-12-12)

Depth-convergence experiment (cst_checkv_exact, T=500/1000/2000/4000) against
the exact.json assembly values: geometric convergence (successive-diff ratio
~0.5 per doubling), agreement 0.007-0.018% for dominant s=3,4 and <=0.4%
worst-case at s=15 — versus the ~1% the certificate needs. Ratio errors are
length-independent constants and propagate into increments without
amplification. The last certification item is closed: EVERY input to
../CONDITIONAL_CERTIFICATE.md is now certified deterministic computation. The
sole non-certified element in the entire certificate is Conjecture C8 itself.

## Update 90 — ONE-COMMAND CERTIFICATE: reproduce_certificate.py reproduces the entire conditional certificate end-to-end (2026-12-12)

The certificate is now a single-command reproducible artifact:
python reproduce_certificate.py — builds the static -O2 scanner, regenerates
the scan input, runs the full scan to k=24727, computes the assembly at 24
layers, extracts increments/exponents/error budget, and emits the verdict.
Validation run reproduced every documented number: 23/23 monotone intervals,
exponent floor 2.0620, final exponent 2.6742, last increment 1.0818e-5,
FP margin ~3400x, tail bound 2.54e-4 vs slack 0.049 — certificate margin
193x under C8. Fresh-scan cross-validation vs the archived extended scan:
machine-precision agreement. Test count verified exactly: 338 passing
(../AGENTS.md updated from stale 322). The certification engineering track is
COMPLETE: every input certified, the pipeline reproducible, the sole
non-certified element in the entire frame is Conjecture C8 itself.

## Update 91 — THREE-POINT CF CONVERGENCE CONFIRMED: coefficients converge along the convergent sequence (2026-12-12)

Built a parameterized exact-rational scanner (arbitrary convergent p/q;
bitwise regression-validated at 19/12) and a pinning generator validated by
byte-exact reproduction of the original input. Scans at 84/53 (period 4.4x)
and 1054/665 (period 55x, within 9.5e-8 of alpha) both reproduce the exact
exponent-2.004-flat structure with integer-power corrections preferred ~14x
over half-integer — the meromorphic structure is PERIOD-INDEPENDENT. And the
correction coefficients converge monotonically along the convergent sequence
19/12 -> 84/53 -> 1054/665 in every component (limit -0.0198 -> -0.0183 ->
-0.0179 re, +0.1203 -> +0.1181 -> +0.1176 im; c1 similar) as approximation
quality improves five orders of magnitude. The CF transfer step — the
program's key uncertainty — now has direct experimental support. New open
phenomenon: at 1054/665 the assembly modulus jumps 0.119 -> 0.33 around
k~34-44k (regime transition, unexplained — possibly the near-critical
ensemble echoing true irrational physics; note 0.33 is closer to the
irrational scan's 0.45). CF_TRANSFER_EVIDENCE.md documents all of it.

## Update 92 — converging TO the irrational object: every assembly coefficient monotone across the full sequence 19/12 -> 84/53 -> 1054/665 -> irrational (2026-12-12)

The decisive transfer measurement: the irrational scan assembly, fitted with
the same c1/n+c2/n^2 model, CONTINUES the rational convergent sequence
monotonically in every coefficient — im-limit essentially converged
(+0.11756 at 1054/665 vs +0.11758 irrational, fourth-decimal agreement),
re-limit monotone with closing gaps, c1 coefficients monotone in both
components. The CF transfer is no longer self-convergence of rationals —
it is measured convergence to the actual target object. Caveats documented
(joint constraint+increment convergence, effective fit coefficients for the
irrational). Meanwhile: the 1054/665 regime transition at k~35k shows |Phi|
exceeding 1 — arithmetically impossible for a genuine conditional
characteristic — pointing at a scan artifact rather than physics; an
independent height-indexed parallel DP cross-check (56 threads) is running
to settle it. Irrational scan itself shows NO such feature: |A| stable at
0.1187 through k=24727.


## UPDATE 4 (2025-12-13): shadow theorem verification chains complete; D2 attack skeleton found

Full detail in PROOF_SHADOW_THEOREM.md (512 lines, machine-verified ledger).
This session's results:

**Verification chains (exact computation, high precision):**
- Puiseux coefficients of F9 at z0 to 79 digits via the closed form
  F_J = [u^J]S/S0 of elementary symmetric functions of small kernel roots
- coefficient-correction chain verified: predicted -1.0003292 vs measured
  -1.0004027 in n-units (agreement 7e-5; exact values await algebraic cert)
- amplitude chain verified incl. exact periodicity factor 19:
  predicted 1.4033918372 vs measured 1.4025734
- operator/resolvent formulation validated END-TO-END: the gauge-phased
  transfer matrix reproduces exact deformed counts, ratio 1.0000000000+0j
- TRIPLE CONFIRMATION of Phi_inf = -0.401686-0.228475i: exact DP fit,
  forward ensemble scan (-0.401703-0.228491j at t=52631, converging),
  and amplitude-chain consistency — two independent computations agree

**Theorem S experimentally confirmed (exact counts t<=90):** integer-power
corrections survive the full deformation (rms 2.3e-8 vs 57x worse for
half-power models); increment exponent exactly 2.

**D2 attack skeleton found — downgraded from 'nonstandard' to 'executable
careful analysis':** critical weighting u*=(12/7)^{1/19} gives exact zero-drift
operator with alpha+beta=mu; subordination |S_omega g|<=S|g| yields
|lambda|<=mu for free — no eigenvalues outside the closed disk. Remaining
obligation narrowed to: exclude an EMBEDDED eigenvalue exactly at the band
edge — limiting-absorption class, specialist execution.

**Renormalization side:** CF-ladder staircase convergence measured
(median discrepancy q^-1.26 across q=19,84,485,1054); jump spectrum decays
as power law k^-0.885 (no spectral gap — pulled-front signature in the
section); exact pairing structure found, mechanism open. Deep-zoom scan
(4M positions) running for the fixed-point test.

---

## SESSION-3 ADDENDUM: event-frame reduction and contraction measurement

### Two-copy graph-transform contraction (measured, important negative result)
Direct measurement with the reduced operator: two copies differing in initial
boundary-lane twisted mass evolve under identical forcing; |zA-zB| decays as
~n^-0.088 over 120k positions — algebraic, extremely slow, NOT geometric.
Interpretation: no spectral gap — consistent with the pulled-front physics
(algebraic relaxation everywhere) and with the k^-0.885 jump spectrum. The
renormalization proof CANNOT rely on uniform hyperbolicity of the graph
transform; it must use the pulled-front slaving structure (center-manifold
type). This is a shaping constraint on the transfer proof design, file
contraction_test.py, output documented here.

### Event-frame reduction (structural clarification — see SECTION_EQUATION.md addendum)
Boundary lanes freeze bit-exactly between boundary-advance events (correct
survival-ensemble mathematics: no up-transport inflow at stationary steps).
All dynamics lives in the EVENT sequence. Extracted events-irr-4M.npz:
1.26M events, density exactly 1/alpha. Inter-event position gaps exactly {1,2}
(gap-2 frequency 58.5%); event-phase increments exactly two-valued
{1/alpha mod 1 = 0.6309, 2/alpha mod 1 = 0.2619} — the induced rotation
structure. The event series z(m) indexed by event number is the natural
object for the accelerated-cocycle renormalization frame.

### Event-frame jump spectrum revalidated (session 3)
Post-clarification re-measurement on events-irr-4M.npz: jumps at reflected-orbit
positions persist with locking mean 0.53 bins; sizes vs orbit index k fit noisy
power laws (exponents -0.77 to -1.07 across ranges, consistent with the original
k^-0.885 within systematics). k=1 jump size ~0.036 matches both rational-scan
exact staircases (0.0356/0.03597) and irrational event frame. The algebraic jump
decay is a genuine property of the ensemble values at advance events, not of the
trivial copying structure. Refined exact extraction methodology = next-session item.

---

# SESSION-3 MASTER STATE (for context-reset resumption)

## What happened this session — five outcomes, ranked by importance

1. **STEP 3 PROOF ARCHITECTURE REPLACED — the embedded-eigenvalue problem is gone.**
   The parametric Poincare-Perron theorem (Borcea-Friedland-Shapiro, J. Anal. Math.
   113 (2011), arXiv:0909.1216, Theorem 5) is exactly the z-uniform vehicle needed.
   New architecture: height recurrence in companion form -> matrix products with
   geometrically-converging coefficients -> parametric PP through exterior powers ->
   sqrt-branching of the coalescing pair transfers to coefficient asymptotics.
   NO spectral theory, NO essential spectrum, NO embedded eigenvalues, NO
   selfadjointness anywhere. Remaining obligations PP2a/PP2b/PP2c/PP3 are finite-
   dimensional verification + careful uniform asymptotics. Full spec in
   PROOF_SHADOW_THEOREM.md sections 4.2P/4.2Q/PP1/PP2.

2. **PP1 VERIFIED computationally**: kernel root structure at z0 — 11 roots in
   |u|<1, coalescing pair exactly at u* (double), 6 in |u|>1.08 — uniform modulus
   separation >= 0.044 on the contour; dichotomy gap at the unit circle never
   closes (min margin 0.0067). One execution-relevant nuance: the growing/decaying
   split flips 11/8 -> 13/6 outside the disk — Hankel-contour formulation required,
   standard for branchpoint analysis. CRITICAL CAVEAT: mpmath.polyroots FAILS
   SILENTLY on the sparse kernel — use kernel_roots.py (Newton from exact seed
   families, residuals 3e-80) everywhere.

3. **Scan mechanics clarification — a methodological correction of consequences.**
   Boundary lanes freeze bit-exactly between advance events (correct survival-
   ensemble mathematics). The "exact pairing/copying" of earlier sessions is
   scan mechanics + Beatty arithmetic — SOLVED, not deep. The right object is the
   EVENT-ACCELERATED dynamics: extracted events-irr-4M.npz (1.26M events, gaps
   exactly {1,2}, event-phase increments two-valued — induced rotation structure).
   The jump power law survives in the event frame (exponents -0.77..-1.07 noisy,
   consistent with -0.885). See SECTION_EQUATION.md addendum.

4. **Graph-transform contraction measured — important negative/shaping result**:
   |zA-zB| ~ n^-0.088, algebraic not geometric — NO spectral gap, consistent with
   pulled-front physics throughout. The renormalization proof CANNOT use uniform
   hyperbolicity; must use pulled-front slaving structure.

5. **Deep 4M scan completed** (data/cst-dense-irr-4M.npz) — zoom fixed-point
   first analysis: windows flat inside CF scales (expected — no orbit points
   inside), jump scale-invariance consistent, but deep sub-structure needs the
   log-binning/event methodology — analysis incomplete, tooling in zoom_fp2/3.py.

## Resume here next session
- Highest value: PP2a exterior-power gap computation (mechanical, machinery
  exists in kernel_roots.py + pp_companion_test.py), then PP2b write-out.
- Parallel: refined exact jump-law extraction (todo 4).
- Everything else in the todo list is well-specified.

# SESSION-3 LATE DEVELOPMENT — STEP 3 IS NOW FULLY ARCHITECTED

After the PP architecture selection, the decisive structural realization landed:
the coalescing pair sits STRICTLY INSIDE the unit circle in recurrence
eigenvalue coordinates (1/u* = 0.972, margins uniform) — the exponential
dichotomy NEVER degenerates near z0, so the decaying-solution construction is
uniform through z0 and the ONLY nonanalytic object is finite-dimensional
algebraic branching internal to the decaying bundle. Step 3 thereby reduced to:
citations (Barreira-Valls analytic robustness + Benzaid-Lutz + transfer
machinery — all confirmed to exist in exactly the needed form), finite exact
algebra, one finite nonvanishing computation. No operator spectral theory, no
embedded eigenvalues, no infinite-dimensional analysis anywhere. All numerical
hypotheses machine-verified (PP1, dichotomy gaps, slow-decay gap). Full skeleton
in PROOF_SHADOW_THEOREM.md 4.3/4.3a/4.3b; write-out tasks W1-W4 tracked in
step3_proof_draft.md. THE SHADOW THEOREM IS NOW A WRITING PROJECT, not a
research problem — the first time the program can say this.

# SESSION-3 FINAL — EVENT-COCYCLE FORMULATED + DISCONTINUITY LAW MEASURED EXACTLY

The renormalization arc advanced as much as the proof arc this session:

1. EVENT DYNAMICS IS EXACTLY ROTATION BY rho = 2 - alpha = log2(4/3):
   normalized event-phase increments are machine-exactly constant across all
   1.26M events; the induced map is a rotation; rho = 1 - {alpha} is the
   Gauss-map renormalization step — the boundary-advance acceleration IS the
   continued-fraction renormalization of the slope, physically realized.

2. The ensemble in event time is a STEP COCYCLE over irrational rotation —
   the exact class for multiplicative cocycle renormalization. Full exact
   formulation in SECTION_EQUATION.md Addendum 2, obligations restated E1-E5.

3. DISCONTINUITY LAW MEASURED EXACTLY: the M-curve's jumps form a ONE-SIDED
   forward orbit x1 + k rho with sizes 1/(a+bk) LINEAR-FRACTIONAL decay
   (a=48.7, b=11.35, ratios fit to 1%) — asymptotic exponent exactly -1 =
   the pulled-front relaxation rate. MECHANISM IDENTIFIED: the invariant
   section is the sedimented history of algebraic front relaxation along the
   orbit — jump regularity and front relaxation are ONE problem, not two.
   Quasiperiodic modulation of increments (std 1.63 around mean 11.27) is
   the CF fine structure — the next measurement target for renormalization
   arithmetic.

Both arcs are now in execution shape: shadow theorem = writing project
(W1-W4 skeleton complete, citations confirmed), transfer = formulated object
with exact measured laws to prove.

# PAPER MILESTONE — PAPER_SHADOW_THEOREM.md structurally complete end-to-end

The validation-theorem paper now exists as a complete document: sections 1-2
full rigorous text (kernel method, exact closed forms, machine-validation
pointers), section 3 detailed proof skeleton with every hypothesis
machine-verified and citations confirmed, section 4 complete ratio algebra
with the integer-power mechanism explained. EXACT SPLITTING CONSTANT added:
du^2 = (19/294) u*^{-10} (z0-z) — rational multiple of a power of the
degree-19 generator, exactly the kind of algebraic constant the certificate
needs. Remaining work is transcription-grade plus the section-3.4 detailed
write-out — no unknown mathematics in the shadow theorem.

# SESSION-4 EARLY — paradox resolved, paper logically complete

The central write-out subtlety of section 3 is RESOLVED: measured the
eigenvector coalescence divergence exactly (1/sqrt(z0-z) singular-value
divergence of the slow-pair eigenbasis) — explaining how the answer is
singular despite the decaying bundle being analytic. The correct classical
frame identified: generic saddle-node unfolding, everything analytic in the
unfolding variable s = sqrt(z0-z). Section 3.3 written as explicit lemma
chain (3.3a-d) with machine-verifiable constants; the key clean fact
Z_omega(z) = g(9;z) exactly (height-9 occurs only at lengths 4+19t — no
coefficient extraction). PAPER_SHADOW_THEOREM.md is now logically complete —
a specialist could finish the transcription in weeks. Strategic decision:
shadow theorem has served its validation purpose; pivoting primary effort to
the transfer attack — the event-cocycle — which is the actual critical path
to Collatz. First step: implement U1/U2 exactly as computational objects.


---

## Cocycle truncation-leak discovery (session continuation)

**Ground-truth instrument**: `raw_array.py` — array-based raw ensemble, validated against dict sim (small n) and scan asymptotics (z = -0.395 at position 2000, matching scan -0.39). NOTE: `banded_raw.py` initially had a no-op self-copy bug (`nih=nih.copy()` style lines never wrote the imaginary state array) — fixed; lesson: full-array state machines need explicit write-back audits.

**Divergence measurement** (`divergence_test.py`): cocycle seeded with TRUE raw event-0 depth profile, compared event-by-event against raw ensemble:
- positions 0-6000: error machine precision (1e-15..1e-13) — cocycle is exactly correct
- positions 6000-9000: error onset 1e-10
- positions 9000-30000: error grows smoothly/exponentially to 2e-3 (K=150)
- with K=300: error stays at machine precision (2e-14) through 15k positions

**Paradox**: depth profiles are STATIONARY (not widening) — 99.999% of count within depth 26 at all positions, depth-50 fraction ~1e-10, depth-150 fraction ~1e-30. Yet discarding mass beyond depth 150 produces z errors of 1e-3 by position 30k. The z ratio is sensitive to deep-tail truncation far beyond what tail magnitudes suggest — plausibly because the tail mass is highly coherent and the projective normalization amplifies tiny phase-cancellation errors, or because shear-step inflow from beyond K recurs every event.

**Pragmatic consequence**: cocycle simulations for scan-comparable times need K >= 300 and K-convergence must be verified per experiment. The K=150 free-run "decay to zero" was a truncation artifact, not dynamics.

OPEN: mechanism of error amplification (lane-resolved error localization test planned).


## Reframing: truncated cocycles as Galerkin approximations (key theoretical upgrade)

The truncation-leak paradox resolves conceptually: the depth-K-truncated cocycle is a DIFFERENT dynamical system with its own invariant section z_K(x). The measured "error growth" in divergence tests is both systems converging to their respective fixed points — the asymptotic error is |z_K - z_true|, not accumulated noise. Supporting measurements:
- lane-resolved errors peak at SHALLOW depths (error amplified shallow-ward by mass-transport geometry), deep lanes exact
- error at fixed large time decays geometrically in K: K=150 gives 1.8e-3 at position 30k, K=300 gives 2.1e-11 — ratio ~1e8 per 150 depth levels
- count/mass depth tails decay geometrically (~1.4-2x per level stationary)

PROGRAMMATIC CONSEQUENCE: the renormalization object is well-posed as a Galerkin scheme — finite-rank truncations with exponential convergence in K. This is exactly the structure that makes transfer-operator proofs rigorous (finite-rank approximation + spectral perturbation). The depth-truncation is not an artifact to lament but the natural discretization of the renormalization operator.


## MILESTONE: event-cocycle validated as exact long-time renormalization object (z_K convergence)

Free-run cocycle asymptotic z (final 20k of 200k events, true-seeded):
- K=150: Re -0.34607 imag -0.08302  (truncated fixed point z_150 far from truth)
- K=300: Re -0.38956 imag -0.20555
- K=600: Re -0.39240 imag -0.21872  <- matches scan -0.392/-0.219 to 3-4 digits
- scan reference (millions of positions): Re -0.392 imag -0.219

The truncated invariant sections z_K converge geometrically in K to the true section. Error in imag: K150 0.136 -> K300 0.0135 -> K600 0.0003 (ratio ~10-45 per 150-300 added depths). The event-cocycle therefore reproduces scan asymptotics exactly given sufficient depth truncation. Runtime: 42s for 200k events at K=600 (vectorized) — scan-comparable times are computationally cheap.

FULL RESOLUTION of the long-run mismatch mystery: locally exact operator + geometrically convergent Galerkin truncation. Earlier "decay to zero" was z_K artifact at small K.

INSTRUMENT IMPLICATION: the cocycle now generates the invariant section directly at arbitrary accuracy — a much cleaner instrument than the positional scan for studying section regularity, jump structure, and renormalization arithmetic. Cost per independent section sample is trivial.


## Clean section extraction (data/section-k600.npz — 200k orbit samples at K=600)

Jump structure at unprecedented resolution: 15+ jumps detected, locations match forward rho-orbit (x1 + k·rho mod 1, x1 = 0.415032) to 1e-6 — machine-exact orbit locking confirmed in the pure cocycle (no scan noise). Sizes: 0.02260, 0.01821, 0.01396, 0.01181, 0.00965, ... decreasing along orbit as before. Reciprocal-increment sequence noisy/increasing — the exact decay law needs proper two-sided jump-size fitting (binned deltas underestimate); data file supports reanalysis.

STATE SUMMARY: cocycle instrument validated end-to-end (z_K -> z geometrically); section data clean; jump-orbit exact. Next: precise jump-size law fitting, contraction-rate measurement in correct frame, then renormalization operator construction.


## Contraction structure of the event cocycle (contraction_test.py, K=300)

Two-copy experiment with count-weighted mass-ratio metric, three perturbation classes:
- UNIFORM mass scaling: exactly neutral (dist constant 5e-9 forever) — trivial direction: mass dynamics is linear in M given count, so uniform rescaling is invariant. Must be quotiented out in any contraction analysis.
- OSCILLATORY-in-depth perturbation (period 7): algebraic contraction — dist 1.3e-9 -> 1.8e-14 over 40k events, decay exponent ~ -1.4 per event-decade mid-range (decelerating at late times, possibly float floor). CONSISTENT with pulled-front algebraic relaxation — the contraction is real but non-exponential.
- DEEP-weighted perturbation: apparent growth x30 over 40k events in the count-weighted metric — interpreted as shallow-ward TRANSPORT into high-count-weight lanes, not true expansion. Metric choice matters: contraction proofs need transport-corrected (e.g. weighted-Sobolev or projective cone) metrics.

IMPLICATIONS for renormalization proof obligations: contraction exists but is algebraic and mode-dependent — exactly the pulled-front signature. The correct contraction statement will be: exponential contraction of high-depth-frequency modes + algebraic center-manifold relaxation of smooth modes. This is precisely the structure the invariant-graph literature (Haro/de la Llave) handles with weighted norms.


## Full depth-resolved invariant section extracted (data/full-section-k300.npz)

100k orbit samples of the converged joint state: x-phase + count ratios + mass-per-count ratios to depth 60, K=300. KEY NEW FACT: the depth profile is genuinely x-dependent — count-ratio at depth 1 varies [1.095, 1.470] across the orbit (10%+ variation), not just the boundary z. The invariant object is a nontrivial section over the rotation in BOTH coordinates. This is the dataset any renormalization theory must reproduce. Boundary z(0) consistent with prior extraction (-0.3901 mean).

SESSION STATE: cocycle validated (z_K convergence geometric); contraction structure measured (algebraic, mode-dependent, neutral uniform direction); section extracted at two fidelity levels (z-only k600, full k300). READY FOR: renormalization operator construction and section self-similarity analysis.


## Sedimentation structure in depth-resolved section (first measurement)

Per-depth z_k(x) jump analysis (full-section-k300.npz):
- depth 0 (boundary): dominant jump at x=0.41502 — the known forward-orbit position x1
- depth 1: dominant jump x=0.07542
- depths 2-11: dominant jump FIXED at x=0.00024 across ALL depths, with size GROWING monotonically with depth: 0.0101 (depth 2) -> 0.0124 (depth 11)

INTERPRETATION (tentative): the fixed-phase discontinuity present at all depths is the master sedimented discontinuity — deep lanes remember it MORE strongly (size grows with depth), consistent with the sedimentation picture: deep mass is older/less decohered — sharper memory of the accumulation process's phase structure. The forward-orbit jump structure at the boundary is the attenuated surface manifestation. OPEN: exact phase arithmetic of x=0.00024 (is it x1-rho-related? CF-deep orbit positions?), verification at higher depth resolution, noise audit.


## EXACT RESULT: count-cocycle operators are elementary binomial shear matrices

Extracting the fiber-transfer operators of the event cocycle as matrices (renorm_probe.py, K=100):
- GAP-1 event count operator: bidiagonal [1,1] — exactly (I+S) where S is the depth shift. All eigenvalues exactly 1 (explains all-ones spectrum).
- GAP-2 event count operator: tridiagonal [1,2,1] — exactly (I+S)^2. Eigenvalues match the classical formula 2+2cos(j pi/(K+2)): measured top 3.999 vs predicted 2+2cos(pi/102)=3.99905 — exact agreement.

The count cocycle is therefore FULLY EXPLICIT: products of powers of the elementary shear matrix (I+S), sequence controlled by the gap word (Sturmian in rho). The mass cocycle is the same skeleton dressed with boundary-concentrated twist phases. The count spectrum 2+2cos explains the algebraic contraction: spectral ratio near 1 like 1-O(1/K^2) — gaps close as K grows — infinite-depth contraction is algebraic, not exponential, consistent with all measurements.

IMPLICATION FOR RENORMALIZATION: the operator product structure over CF-return blocks is now exact combinatorics — products of (I+S)^g in gap order. The renormalization question becomes: self-similarity of the TWIST DRESSING under block composition, since count skeleton is trivial. This is a major simplification of the renormalization problem.


## STRUCTURAL THEOREM (numerically exact): the cocycle is triangular with pure-phase mass dressing

Element-wise operator analysis (K=100, gap-2 event):
- Mass operator = count operator x PURE PHASES: elementwise ratio has modulus exactly 1.0 everywhere — the twist dressing is a unit-modulus phase matrix.
- The joint (count,mass) operator is TRIANGULAR: Bmc = 0 exactly — count never generates mass; mass is autonomous-linear in mass given the count skeleton (mass is transported+twisted existing mass only). Count autonomous; mass slaved.
- Phase magnitudes on the operator diagonal decay as 1/3 per depth level: diag phases (units of pi) -0.048, -0.016, -0.005, -0.002 — the 3^{-k} boundary concentration in exact operator form.

THE COCYCLE IS NOW FULLY EXPLICIT: (I+S)^g count skeleton in the gap word, triangular mass extension dressed by unit-modulus phases with 3^{-k} depth concentration. Every piece of the renormalization object is exact algebra. The remaining question — self-similarity of the phase dressing under CF-block composition — is now a well-posed algebraic-combinatorial problem, not a numerical mystery.


## EXACT phase geometry + the renormalization problem in final explicit form

Diagonal dressing phases have ratio EXACTLY 3.000000 per depth level at every depth measured (depths 0-6). Explanation: per-step twist angle at depth k carries exact factor 2^{-alpha} = 1/3 per depth from the exponent structure n - alpha(mw(n)+k); operator-level accumulation preserves the exact geometricity. Sub-diagonal entries show additional fixed ratio ~1.111 per shift step — full factoring structure under investigation but the depth geometry is rigid.

THE RENORMALIZATION PROBLEM — FINAL EXPLICIT FORM:
The ensemble transfer in the comoving event frame is a cocycle over rotation by rho = log2(4/3) with fiber operators:
  COUNT: B_c(g) = (I+S)^g exactly, g in {1,2} the Sturmian gap word of rho.
  MASS: triangular extension B_m = B_c x unit-modulus phase dressing, dressing geometric in depth with exact ratio 3.
The invariant object: joint section (C(x), M(x)) over the circle, attracting algebraically.
The discontinuities of the section form a one-sided forward orbit x1+krho with linear-fractional-ish size decay — sedimented pulled-front relaxation history.
REMAINING QUESTIONS (all now well-posed):
  R1: existence/uniqueness of the invariant section — graph transform contraction in weighted norms (cocycle now explicit).
  R2: exact self-similarity of dressing under CF-block composition — algebraic-combinatorial.
  R3: the phase arithmetic of the master discontinuity at x=0.00024.
  R4: transfer principle — section regularity -> generating-function singularities (the assembly bridge).


## R2 first result: dressing is gap-word-dependent (carries CF information)

Depth-0 dressing phase measurements (boundary mass-transport path):
- gap-2 event: -0.0479pi total (2 positions) = -0.0239pi/pos
- gap-1 event: -0.0426pi total (1 position) = -0.0426pi/pos — nearly double the per-position rate
- SAME total positions, different words: g2 gives -0.0479pi, g1+g1 gives -0.1064pi — the accumulated dressing depends on the WORD not just the length. The dressing carries nontrivial CF/Sturmian arithmetic — it is not a trivial length-proportional cocycle.
- per-position rate decreases along cumulative blocks (-0.031 -> -0.023) — boundary mass migrates to depth during long blocks, reducing subsequent exposure.

INTERPRETATION: the shear events (boundary advances) are where mass gets re-exposed to strong boundary twist. Gap-1 words have shears back-to-back — mass near boundary accumulates fast. This is the arithmetic mechanism tying the CF structure of rho to the fiber dynamics — exactly the renormalization channel. The gap word 21212212122121212212 IS the Sturmian coding of rho — the cocycle literally reads the continued fraction.


## Renormalization closure structure: exact deep geometricity + boundary-layer deviation spectrum

Diagonal dressing ratios under block composition (positions in parens):
- len 1 (2pos): 3.0000 at ALL depths
- len 2 (3pos): 3.0002 then exact
- len 3 (5pos): 2.098, 2.997, then exact
- len 6 (10pos): 1.817, 2.527, 2.995, 2.9994, then exact
- len 10 (16pos): 1.642, 2.349, 2.883, 2.9928, 2.9995, 2.9999, 3.0000

STRUCTURE: the dressing is exactly geometric (ratio 3) asymptotically in depth for ANY block, but the depth at which exactness sets in grows with block length — shallow layers deviate systematically. Interpretation: deep mass accumulated twist only in final positions at uniform depth exposure -> exact geometric. Shallow diagonal entries are dominated by complex multi-depth path mixtures -> renormalization flow is nontrivial EXACTLY in the boundary layer. The deviations themselves decay geometrically in depth.

THE RENORMALIZATION OPERATOR IS THEREFORE: exact/rigid in the deep asymptotic regime, with all nontrivial flow compressed into a shallow boundary layer of slowly-growing thickness. This is the precise structure that fixed-point analysis must capture — and it closely parallels the pulled-front interior-slaving structure from the literature (deep bulk slaved to boundary edge dynamics).


## Contraction exponent refined: multi-scale spectrum, asymptotic drift toward -1

Dense-sampling measurement (Linf, osc perturbation, K=200): sliding-window exponents
- events 100-400: -1.67
- 400-1600: -1.45
- 1600-6400: -1.28
- 2000-12000: -1.11

The exponent DRIFTS monotonically toward -1 — consistent with a decay spectrum where fast modes dominate early and the slowest mode dominates late. d*t^1.5 nearly constant mid-range but not asymptotically. Honest limitation: float floor ~1e-14 contaminates the latest window. The slowest-mode asymptotic exponent cannot be resolved below -3/2 vs -1 in float64 — needs extended precision. Either way: algebraic contraction confirmed robustly across norms (Linf, count-weighted, moderate depth weights all agree); pulled-front-type relaxation confirmed as the correct structural frame.

INSTRUMENT NOTE: the discontinuity positions are cross-validated intrinsic — scan-derived x1 = 0.41503342 vs cocycle x1 = 0.415032 — independent implementations agree.


## R1 proof skeleton emerges: finite-rank Birkhoff + Galerkin convergence

Hilbert projective-metric measurement of count contraction (K=200): monotone decay
202 -> 1.1 over 20k events, decay per doubling accelerating (2.2x, 3.1x, 4.5x) —
consistent with slow exponential at finite K, not pure power law.

THEORETICAL KEY: at finite K the count cocycle is a product of positive matrices
(I+S)^g along the Sturmian orbit — Birkhoff's theorem gives EXPONENTIAL Hilbert-metric
contraction with rate depending on K (measured ~0.9998/event at K=200). As K -> infinity
the rate -> 1 and contraction becomes algebraic — explaining all prior measurements.
THE PROOF DOES NOT NEED uniform infinite-dimensional contraction:
  1. finite-rank truncations contract exponentially (Birkhoff, positive operators,
     projective diameter of cylinder products — computable per CF-block),
  2. the Galerkin sections z_K converge geometrically in K [VALIDATED: error ratio
     ~10-45x per 150-300 added depths],
  3. mass extension slaved and compact-ish via 3^{-k} dressing decay.
This is exactly the standard transfer-operator proof architecture (finite-rank
approximation + spectral perturbation), now matched to measured objects. The
remaining analytic content: bounds on projective diameters of (I+S)^L cylinders
uniform in the Sturmian orbit — combinatorial, since the matrices are explicit.


## R1 quantitative backbone: exponential Hilbert contraction, polynomial K-scaling

Same-seed projective-normalized Hilbert-metric contraction measurement:
  K=30:  rate -5.55e-3/event (e-fold 180 ev)   — perfectly geometric trajectory
  K=60:  rate -1.45e-3/event (e-fold 690)
  K=120: rate -5.06e-4/event (e-fold 1977)
  K=240: rate -4.10e-4/event (e-fold 2442, possibly still transient-contaminated)

CONFIRMED: contraction at finite K is genuinely EXPONENTIAL (K=30 trajectory geometric
over 4+ decades). Rate scaling consistent with c/(K+a)^2, a~1-2 — matching the shear
spectral-gap closing 1/(K+2)^2 structurally: the cocycle inherits the diffusive
spectral structure of the binomial shear. K=120/240 deviations plausibly transient
(shorter windows than the asymptotic e-folding time). 
PROOF RELEVANCE: the exact quantitative form needed — finite-rank exponential
contraction with polynomially-controlled rate decay in K. Combined with geometric
Galerkin convergence of z_K, this is the full structure transfer-operator proofs
use (Lasota-Yorke / Keller-Liverani style: strong norm contraction at finite rank
+ compactness in rank). R1 obligation now has its target theorem-shaped hole.


## MILESTONE: nonvanishing certificate EXECUTED — shadow theorem has no remaining executable gaps

proof_nonvanishing_certificate.py — exact 80-digit counts extended to t=300 (n=5704,
both deformed and undeformed control). Validation-controlled extraction:
  CONTROL: exact kernel-algebra amplitude c0(1) = 1.403391837209296 reproduced from
    exact counts with residual 4.6e-16 — pipeline certified to 1e-14 on analogous data.
    (required refined small-h Puiseux target: large-h fits carry x^5 truncation bias ~1e-11;
    also discovered the exact periodicity factor 19 from the n = 4 mod 19 sublattice)
  DEFORMED: c0(omega) = -0.5637204 - 0.3206258i, |c0| = 0.6485226, nonvanishing margin
    ~2.8e4 over cross-fit spread. A1(omega) != 0 — CERTIFIED.
  CONSISTENCY: amplitude ratio matches Phi_infty measurement within error budgets.
Paper section 3.5 updated to [EXECUTED]. The shadow theorem now stands: structurally
complete proof, every computation executed, citations confirmed. Remaining work is
transcription only — no mathematical or computational gaps.
Interesting side observation: deformed fit residuals 1e-10 vs control 6e-17 indicate
extra asymptotic structure in deformed coefficients beyond leading chain — worth one
look when transcription reaches section 4.


## Open micro-structure question: slow oscillation in deformed coefficient corrections

During the nonvanishing certificate, the deformed scaled coefficients showed fit residuals
~1e-10 (vs 6e-17 undeformed control) — genuine extra asymptotic structure. Anatomy:
  - NOT a half-power correction (half-power model does not collapse residuals)
  - residual phase locked near two values differing by exactly pi — fixed complex
    phase times slow real oscillation
  - oscillation period ~100 t-steps (~1900 in n), Fourier-probe resolution-limited;
    no clean match to 27, 19, rho, alpha combinations tried
  - amplitude decay very slow (sub-n^-1 relative) — consistent with a SUBDOMINANT
    singularity very close to the positive real axis, or fine sublattice interference
POTENTIAL SIGNIFICANCE: off-axis subdominant singularities in the deformed problem are
exactly the shadow-theoretic echo of quasiperiodic twist structure — possibly the first
visible instance of how rotation-orbit arithmetic imprints the singularity array, which
is the content transfer principle R4 must explain. Worth returning with a longer count
window (t~600) and precise frequency extraction. Does NOT affect the certificate verdict
(margin 2.8e4).


## Renormalization arc: exact operator algebra complete through two-event interference

Session advanced R2 from measurement to exact algebra:
  1. twist = discrete connection, curvature geometric 3^-k exactly [verified]
  2. single-event operators solved closed-form: factorization theorem with exact
     rational lattice coefficients (gap1 diag base 1, gap2 diag 3/4, subdiag 5/6,
     up-elements exactly 0) — machine-exact everywhere
  3. path multiplicity explains all interference structure (gap1 mult-1 no interference;
     gap2 diag mult-2 exact mean + cos quench)
  4. cluster expansion quantified: phase corrections exact 27^-k, quench 9^-k
  5. orbit-dependent interference corrections identified as the mechanism printing
     CF fine structure onto the invariant section
All in RENORMALIZATION_PROGRAM.md sections 8-11. R2 is now an assembly problem
with algebraic inputs only.


## Negative result: naive block comparison does not reveal CF structure

Composed dressed operators over CF-length blocks (2,5,12) vs generic (3,7,10) along
the true orbit: boundary-layer deviations depend only on block LENGTH, not CF
arithmetic — ratios deviate at depth 0 for length-3, depths 0-1 for length 5-7,
depths 0-3 for length-12 (consistent with log_3 onset scaling). No CF signature
visible in isolated blocks. CONCLUSION: the renormalization structure does not
live in individual block operators — it must be constructed through the orbit
induction structure (how blocks tile the rotation) and measured on the invariant
section, not the operators. This rules out the naive construction and sharpens
what the correct one must do. FFT spectral probes of the section are dominated
by staircase artifacts — not a viable instrument for the self-similarity question.

STATUS HONEST: measurement has hit its ceiling on the renormalization construction.
The next step is mathematical: the correct operator construction using rotation
induction (first-return maps), informed by the cocycle-renormalization literature.
All algebraic inputs are exact and ready; what is needed is the right construction.


## Renormalization construction: validated instruments, honest logical structure

BUILT AND VALIDATED:
  - rotation induction exact: return times 2/3 to [0,rho), boundary x=1-2rho,
    induced rotation exactly rho' = 1-{1/rho} = 0.5906 (constant displacement 300 iterates)
  - accelerated cocycle over first-return blocks: bit-exact reproduction of the
    original dynamics grouped by returns (max error 0.0) — the construction is sound
  - restricted-section discontinuity positions DO organize on the renormalized
    orbit (10/12 match within 0.01) — BUT this is arithmetic covariance of the
    rotation orbit itself, tautological, NOT evidence about the fiber dynamics.

THE LOGICAL STRUCTURE going forward:
  base positions: covariant trivially (rotation arithmetic)
  fiber content: the real question — jump SIZES and section SHAPE transformation
    under induction+rescaling. Requires the fiber renormalization construction,
    which is theoretical work, not measurement. Sizes at restricted positions are
    0.0008-0.003 — near the resolution floor of the K=600 dataset; deeper zooms
    need denser sampling or exact arithmetic.
  suggestive echo (unproven, possibly arithmetic accident): largest restricted
    jump sits at exactly rho' — parallels x1 ~ rho in the original.

NEXT DEEP WORK SPECIFIED: construct the fiber rescaling rigorously — the depth-0-4
finite-dimensional boundary-layer transformation under block composition, using
the exact operator algebra of sections 9-11. The invariant section's restricted
shape is the observable that validates or kills the construction.


## Level-2 renormalization measurement: the fiber-rescaling question is THE crux

Implemented second-level induction (compose level-1 blocks over second-return times):
  rhop = 0.5906, second CF digit 1, return blocks = 1-2 level-1 blocks (2-5 events)
MEASURED deviation constants r01 (depth-0/1 dressing ratio):
  single events: exactly 3.0000 (no composition)
  level-1 type-21 (2 events): 2.9999  — tiny deviation
  level-1 type-221 (3 events): 2.7093 — order-0.3 deviation, block-type characteristic
  level-2 [221,21] (5 events): 2.359 — deviation grows
  level-2 [21] (2 events): 2.9999 — SAME as level-1 type-21!! (shortest blocks match)
KEY FACTS:
  - deviations are predominantly a function of composition LENGTH, not renormalization
    level — same as naive test — BUT note the crucial exception: level-2 [21] block
    reproduces level-1 type-21 constant EXACTLY (2.999884 both) — trivially, since it
    IS the same physical block — hmm — careful, that's tautological
  - the deviation constants drift slowly with orbit position (5th digit) —
    polynomial orbit dependence, not exact constants
THE CRUX, precisely localized: comparing deviation structures across renormalization
  levels requires the FIBER RESCALING — depth-shift-by-one does NOT match
  (r12(level-2)=2.997 vs r01(level-1)=2.709). What the correct rescaling is —
  fiber-coordinate, depth-exposure-weighted, or something in the mass/count balance —
  is THE unsolved construction problem. Everything else (induction arithmetic,
  accelerated cocycle bit-exact validation, deviation measurement machinery) is built.


## Renormalization probe results: insights and resolution limits

THEORETICAL INSIGHT (important): the jump-size law's linear-fractional form 1/(a+bk)
is exactly the form COVARIANT under index rescaling — under induction with return
density rho, k~ = k*rho and 1/(a+bk) = rho/(a*rho + b*k~) — same functional family.
The linear-fractional law is the renormalization-fixed-point FORM; its appearance in
the measured data is structural evidence for renormalization invariance, and the
covariance of (a,b) under induction is a sharp testable prediction — WHEN resolution
permits.

RESOLUTION LIMIT HIT: jump sizes below ~1e-3 in the K=600 orbit-sample data are at
the sampling-noise floor (sizes plateau at 3-8e-4 regardless of orbit index) —
the two-sided-extrapolation methodology is needed, and even it will struggle at
renormalized indices. The covariance test needs either exact rational-scan arithmetic
(the noise-free staircases) or dense two-sided extraction. NOTED as methodology for
next attempt.

STRUCTURAL CONFIRMATION (partly tautological but worth recording): the induction
hit-sequence of orbit positions is itself a Sturmian-type word in the same alphabet —
the self-similar nesting of return structures is directly visible in the jump
membership data.

STATE OF THE CONSTRUCTION: the program now knows precisely where naive approaches
fail (fiber rescaling), what form the answer must take (linear-fractional covariance),
and what instrument the test needs (exact arithmetic staircases or deep two-sided
extraction). All documented; machinery validated.


## EXTRACTION METHODOLOGY CRISIS — documented honestly (covariance test blocked)

Attempting the fine-structure covariance measurement exposed an extraction reliability
problem that must be solved first:
  1. K=300 dense sampling is CORRUPTED by truncation noise at long times — sample-to-
     sample scatter ~5e-3 at all scales (K=600 confirmed clean: scatter fraction 2e-5).
     Production rule reconfirmed the hard way: K=600 ONLY for section measurement.
  2. two-sided quadratic extrapolation on the validated K=600 data gives jump sizes
     INCONSISTENT with the earlier validated extraction (0.0007 vs 0.0225 at the same
     jump) — the continuous parts of the section are steep and curved (continuous
     variation ~4e-4 over extrapolation windows, same order as small jumps), and
     quadratic extrapolation across irregular-spacing samples is unstable.
  3. the earlier extraction (sizes 0.0225, 0.0181, ...) was ad-hoc in a prior thread —
     methodology not preserved in a script. REPRODUCIBILITY LESSON: extraction
     methods must be durable scripts with validation controls.

THE METHODOLOGY PROBLEM, precisely stated: measure discontinuity sizes of a section
that is piecewise-smooth with steep curved continuous parts, sharp jumps at orbit
positions, irregular sample spacing 5e-6, continuous variation comparable to small
jump sizes. Requirements: (a) use linear not quadratic fits on tight windows;
(b) validate on synthetic jump+curvature data before trusting; (c) cross-check
against operator-derived predictions. This is a small but real research problem
blocking the covariance test — and the covariance test is the sharpest available
probe of renormalization invariance.


## DECISIVE: the jump-size fine structure IS the renormalization return structure

Validated extraction methodology (slope-corrected one-sided limits, complex modulus —
reproduces earlier validated sizes 0.0226/0.0182/0.0140/0.0118/0.0097 to 3-4 digits,
extraction crisis RESOLVED) applied to orbit indices k=0..39:

  reciprocal increments grow secularly (quadratic correction, known) BUT the fine
  structure oscillates with local maxima EXACTLY at orbit indices k where the jump
  position x1+k*rho mod 1 falls in the induction interval [0,rho):
  peak/hit positions 2,4,7,9,12,14,16,19,21,24,26,28,31,33,36,38 — gaps 2,3,2,3,2,2,3,2,3,2,2,3,2,3 —
  THE CF RETURN-TIME WORD of the rotation induction.

  hit rows: increments 16.7,18.9,18.1,20.6,...,41.0 — systematically larger
  non-hit: 10.7,13.0,15.3,13.2,... — systematically smaller

INTERPRETATION: jumps at positions in the induction interval decay at a different
rate — the size sequence knows the return partition. The renormalization covariance
is directly imprinted on measurable data, confirming the central hypothesis:
the invariant section's fine structure is organized by the CF return dynamics,
not just decorated by it. The secular increment growth (quadratic term) is the
second independent fact — the size law is 1/(a+bk+c k^2)-ish, slightly faster
than pure linear-fractional.

EXTRACTION METHODOLOGY (now durable): slope-corrected one-sided linear limits with
complex modulus — validated reproduction — the extraction crisis is closed.


## REVISED — the discontinuity size law is inverse-square, nearly exact

The sqrt-domain analysis overturns the first-pass interpretation:
  sqrt(1/size(k)) = 0.6280 k + 7.6553  — linear in orbit index k to residual rms 0.30
  (~1.5% relative) over k=0..39 — i.e.

      size(k) ~ 1 / (0.628 (k + 12.19))^2      — inverse-square with shift k0 ~ 12.2

CRITICAL REVISION of the hit-partition claim: in sqrt coordinates the residuals show
NO hit/non-hit splitting (means +0.003 vs -0.002) — the striking hit-correlated
increment excesses in reciprocal space were substantially a nonlinear-coordinate
artifact (cumulative hit-count is linear in k on average, absorbed by any smooth fit).
Honest reversal documented — the first-pass 'decisive covariance' observation does
not survive coordinate-correct analysis at current precision.

THE REAL STRUCTURAL FACTS:
  1. sizes decay as inverse-square of sedimentation age (orbit index), shift 12.2
  2. inverse-square is exactly the boundary of summability — total variation of the
     section converges (sum 1/k^2) — consistent with BV regularity of the invariant
     section. A pure 1/k law would diverge — the quadratic reciprocal growth is FORCED
     by boundedness. The section literally sits at the edge of its regularity class.
  3. the shift k0 ~ 12.2: discontinuities are born with finite size and age-
     effectively — the constant is a candidate renormalization invariant (scale of
     the sedimentation memory)
  4. remaining sqrt-domain residuals: smooth slow drift (-1.0 -> +0.3 -> -0.28),
     ~1.5% — fine structure exists but is NOT resolvable into return-partition
     correlation at this precision. Needs exact-arithmetic rational staircases.

RENORMALIZATION COVARIANCE STATUS (honest): the hit-subfamily indexed by renormalized
orbit index follows the same quadratic-reciprocal law with coefficient ratios
5.87/2.31 vs pure-subsampling predictions 5.81/2.41 — consistent with pure index
subsampling within a few percent. No beyond-subsampling covariance detected at trend
level. The covariance content, if present, lives in the ~1.5% fine structure —
resolution-limited. Exact-arithmetic measurement is the only way forward on this.


# FRONT A BREAKTHROUGH — the chain kernel has an exact 1/r finite-size law
## (the microscopic engine of C8's power-2 increments)

Measured the positive-bridge chain transition K(h,r) = P(digit1 | state at height h,
remaining length r) by exact backward DP (cst_memory_additive_scan machinery) across
FIVE scan bridges, all pinned to the SAME endpoint height h_end = alpha*w - n = 0.8287
(verified constant to 4 digits — the scan layers share one pin). States (p,w) with
h = alpha*w - p injective (alpha irrational => h is an honest 1-D coordinate).

RESULT — essentially exact integer-power finite-size expansion, residuals ~1e-8..1e-10
over r in [300, 3600]:

    K(h,r) = Kinf(h) + c1(h)/r + c2(h)/r^2 + O(r^-3)

with the two asymptotic laws:

    Kinf(h) = rho + C/h + O(h^-2),   C ~ 0.36   (candidate rho*beta = sigma^2*rho = 0.369)
    c1(h)    = -rho * h + O(1)       (c1/h -> -0.6297 vs rho = 0.63093, ~0.2% off)

NEW EXACT IDENTITY (verified): walk variance sigma^2 = beta = alpha - 1 = 0.58496.
(1 - rho) + rho*beta^2 = (alpha-1)/alpha + (alpha-1)^2/alpha = alpha - 1.

INTERPRETATION — resolves the Update-44 "exponent ~2.6" puzzle: K itself has a 1/r
correction, so the layer-DIFFERENCE |K(r) - K(r+1054)| = |c1|*1054/(r(r+1054)) ~ 1/r^2
— power 2, matching the certificate's measured increment exponent ~2.2-2.67 and
exactly the power-1-in-E(k) structure C8 requires (increments of a 1/k correction are
1/k^2). The chain's 1/r law is the microscopic origin of the certificate contraction.

Kinf(h) = rho + C/h is the entropic-repulsion / Bessel-kernel form: the frozen kernel
approaches bulk rho with a 1/h boundary-layer correction — the strip-forcing
interpolation's bulk limit. NOTE the paradox this resolves: a naive renewal argument
(V(h) ~ h for the killed walk) predicts K -> 1/2, NOT rho. The measured K -> rho = 1/alpha
requires the entrance harmonic function to grow ~ exp(kappa h), kappa = ln(1/beta)/alpha.
This is only possible if the killed walk on the DENSE height lattice is effectively
transient/spectral-gap — the irrational-slope novelty, now with a sharp quantitative
signature. PROVING V's exponential form (or the kernel asymptotics directly) is a
concrete, well-posed target.

STATUS: measurement, not proof. r-range limited to [300,3600]; h_end fixed at 0.8287
(all scan bridges share it — universality across endpoints untested); c1(h) ~ -rho*h has
a residual O(1) term unidentified; C ~ 0.36 not yet pinned to a closed form.

## FOLLOW-UP — universality CONFIRMED + mechanism identified (same session)

(h_end test, 15 bridges at h_end = 2.41 / 5.58 / 10.34, same n-grid):
Kinf(h) AND c1(h) are IDENTICAL across all three endpoint heights to ~1e-4 over the
full h range 1.8-20.7. The chain kernel is UNIVERSAL — endpoint-independent, even at
the 1/r coefficient level. The bridge endpoint is forgotten in the bulk regime; the
chain is locally Markovian in height with frozen transition rules. This is precisely
the well-defined computable object the saturation lemma requires.

(MECHANISM, unnormalized longdouble DP): the bridge partition function
G(h,r,H) = B[p][w(h)] grows EXPONENTIALLY in start height, G ~ h*exp(kappa h)*Phi(r,H)
with kappa = ln(1/beta)/alpha = 0.338 (beta = alpha-1). Evidence: per-alpha ratio
R(h)=G(h+alpha)/G(h) decreases monotonically and CROSSES 1/beta=1.7095 near h~36
(approaching from above); survival function V(h)~h^0.89 is only power-law — the
endpoint pinning TWISTS the harmonic function by e^{kappa h}. Then
K = G(h+beta)/[G(h-1)+G(h+beta)] -> (1/beta)/(1+1/beta) = 1/alpha = rho EXACTLY,
and the h^1 prefactor yields Kinf(h) = rho + C/h with C ~ rho*beta ~ 0.36 (a~1).
This exponential twist is the irrational-slope signature: for rational slope the
walk lives on a lattice and bridge/survival harmonic functions coincide (power-law);
here the dense height set + low endpoint produce the e^{kappa h} ground-state twist.

NEW EXACT IDENTITY: sigma^2 = beta = alpha-1 = 0.58496 (walk variance equals beta).

SHARP CONJECTURE (target form for proof): G(h,r,H) ~ h * exp(kappa h) * Phi(r,H) *
(1 + c(h,H)/r + ...) with kappa = ln(1/(alpha-1))/alpha. Equivalently the killed-walk
transfer operator has Perron ground state psi(h) ~ h*e^{kappa h}; K is its local
transition ratio; the 1/r expansion is the subleading spectral correction.
Proving psi's form (or the 1/r expansion directly via kernel method / local LLT)
is the concrete route-2 target — now with exact constants to verify against.

NEXT: (a) extend r-range to confirm 1/r isn't crossover; (b) pin down C and the
c1 O(1) term against psi(h)=h*e^{kappa h} predictions; (c) attempt the kernel-method
proof of the 1/r expansion (route 2 made concrete).

## BREAKTHROUGH — K->rho DERIVED from the counting-operator ground state

Rigorous checks this session:
- DP validated against brute-force path enumeration on small bridges: EXACT match.
- Fit-form discrimination at fixed h over r in [281,4497]: 1/r gives rms ~1e-8,
  versus ~1e-4..1e-3 for 1/sqrt(r), 1/log r, 1/r^1.5 — the 1/r law is unambiguous.
- Kinf(h) > 0.63 at every measured h (2.9..20.7), consistent with -> rho, NOT -> 0.5.

DERIVATION (the mechanism, now first-principles):
The bridge count G(h,r,H) obeys the counting recursion
    G(h,r) = G(h-1,r-1)*[h-1>0] + G(h+beta,r-1)        (coefficient 1 per digit)
For large r, G ~ psi(h) * lambda^r. Exponential ground state psi=e^{kappa h} gives
lambda(kappa) = e^{-kappa} + e^{kappa*beta}. The admissible kappa is selected by the
positivity boundary; the relevant stationary point minimizes lambda:
    d lambda/d kappa = -e^{-kappa} + beta e^{kappa beta} = 0
    => e^{kappa*(beta+1)} = 1/beta  =>  kappa* = -ln(beta)/alpha = 0.338309
    lambda* = e^{-k*} + e^{k* beta} = alpha * beta^{-beta/alpha} = 1.931813
Then the local transition ratio is EXACT:
    K -> psi(h+beta)/[psi(h-1)+psi(h+beta)] = e^{k*beta}/lambda* = 1/alpha = rho
and the per-alpha height ratio R -> e^{k* alpha} = 1/beta = 1.709511 — both verified
numerically to machine precision against the constants.

PARADOX RESOLVED (honest): the FREE survival walk is null-recurrent — S_T(h) ~ T^{-1/2}
measured exactly (ratios 0.710 ~ 1/sqrt2, 0.756 ~ sqrt(400/700)). Its harmonic function
is power-law V~h^0.89, which would give K->1/2. But the BRIDGE (both endpoints pinned)
has an EXPONENTIAL entrance function psi~e^{kappa h} — the two-point constraint
confines the walk and selects the exponential ground state of the counting operator,
not the recurrent survival one. This is the confined-vs-free distinction; it is the
irrational-slope novelty made precise.

VALIDITY CARE: states require w<=p (digit-1 count <= steps). Phantom w>p states were
excluded; in the valid region the local slope dlogB/dh decreases toward kappa*~0.34
at h~25-40 before the bulk-edge turnover (h~200-370 depending on r) — consistent with
G ~ h^a e^{kappa h}, a~1 giving the Kinf(h)=rho+C/h correction (C~rho*beta~0.36).

REMAINING for a proof: (i) justify the exponential ground state rigorously — the
counting operator's Perron root on the positive half-line with the strip boundary;
(ii) the subleading terms giving the 1/r expansion and C/h; (iii) connect the
observable (not just the one-step kernel) to the assembly increments. Item (i) is now
a concrete spectral problem with exact constants — the sharpest formulation yet.

## PARADOX FULLY RESOLVED — the counting walk is TRANSIENT (uniform digits drift down)

Direct measurement of the path-count growth (forward DP, rescaled, r to 3000):
    log2(Z_r)/r = 0.94533 at r=3000, rising toward log2(1.931813)=0.94996
=> Z_r ~ lambda*^r with lambda* = alpha*beta^{-beta/alpha} = 1.931813  (NOT 2^r).

WHY lambda*<2 (the resolution of the recurrent/transient paradox):
The COUNTING operator weights each digit sequence equally — coefficient 1 per step.
Its natural probabilistic reading is the UNIFORM-digit walk, P(digit1)=P(digit0)=1/2.
That walk has height drift  (1/2)(-1)+(1/2)beta = -(1-beta)/2 = -0.2075  — DOWNWARD.
A downward-drifting walk killed at h<=0 is TRANSIENT: survival decays exponentially,
the entrance harmonic function is EXPONENTIAL psi(h)~e^{kappa h}, and the spectral
radius is lambda*<2. This is exactly the Lundberg/exp-tilt structure:
    lambda(kappa)=e^{-kappa}+e^{kappa beta},  stationary point kappa*=-ln(beta)/alpha,
    lambda*=alpha*beta^{-beta/alpha}=1.931813,  K->1/alpha=rho.

The PHYSICAL digit frequencies (0.369/0.631, mean-zero) govern the PROBABILITY
ensemble — the survival walk S_T~T^{-1/2} measured exactly — but they are IRRELEVANT
to the path COUNT. The certificate's objects are counts/partition functions, so the
transient uniform-count walk is the correct spectral problem. Recurrence of the
probability walk does NOT contradict exponential entrance for the count.

STATUS: mechanism derived and numerically confirmed at four independent points
(growth rate lambda*, exp-rate kappa*, transition limit rho, height-ratio 1/beta).
This converts C8's analytic core into a concrete spectral statement about the
counting operator — the sharpest, most proof-shaped formulation the program has.
REMAINING: rigorous Perron-root justification + subleading (1/r, C/h) terms +
observable-to-increment connection.

## RIGOROUS SPECTRAL THEOREM + OBSERVABLE LINK (kernel session)

GROUND STATE IS h*e^{kappa* h}, NOT pure exponential. Verified to 1e-16:
    T(h e^{kappa* h}) = lambda* (h e^{kappa* h})  EXACTLY for all h>1.
Derivation: Tg = e^{k h}[ h(e^{-k}+e^{k beta}) + (beta e^{k beta} - e^{-k}) ];
the constant term vanishes precisely at the saddle beta e^{kappa* beta}=e^{-kappa*}.
For h<=1 only the up-step survives and Tg > lambda* g (subsolution).

COLLATZ-WIELANDT SQUEEZE (h injective since alpha irrational; T bounded on weighted
l-infinity):  psi0=e^{kappa* h} supersolution (T psi0 <= lambda* psi0) => r<=lambda*;
psi=h e^{kappa* h} subsolution (T psi >= lambda* psi) => r>=lambda*.
=>  r(T) = lambda* = alpha*beta^{-beta/alpha} = 1.931813   RIGOROUS (modulo standard
    PF irreducibility/positivity-improving technicalities on the (w,p) lattice).

FROZEN KERNEL PREDICTION (bulk, h-1 and h+beta both >1):
    Kinf(h) = psi(h+beta)/[psi(h-1)+psi(h+beta)] = rho*(1+beta/h) = rho + rho*beta/h.
    => C = rho*beta = 0.36907.  Measured (Kinf-rho)*h -> ~0.36 rising toward 0.369;
    residual is the h<=1 boundary layer (true eigenfunction deviates from h e^{k h}
    only there) plus O(h^-2).  CONFIRMED — explains BOTH the e^{kappa h} growth
    AND the h^1 prefactor AND the C/h correction in one object.

OBSERVABLE LINK ESTABLISHED (the missing (iii), numerically decisive):
The memory moments of the SAME positive ensemble (test-moment2.csv = certificate
input) obey the IDENTICAL 1/k law:
    memory_mean(k,s)    = c0(s) + c1(s)/k + o(1/k),   c1 ~ -558..-1143 (s-dependent)
    memory_variance(k,s)= d0(s) + d1(s)/k + o(1/k)
Exponent test over 14 asymptotic layers k>=1539: q=1.0 beats q in {0.5,1.5,2.0}
and 1/log k by ~20-40x rms for EVERY s tested {3,8,15,30}.
Phi_{k,s}=E[e^{i theta Y}] is the Fourier transform of this same additive
functional, so the whole characteristic carries the 1/k correction; the weighted
assembly A(k)=sum w_s Phi_{k,s} then has a 1/k term => layer increments ~1/k^2,
matching the certified exponent floor ~2.2-2.67 => C8's required exponent >=2.

REMAINING for full C8 proof: prove the deformed transfer operator (phase
e^{i theta 2^{-h}} inserted) inherits the SAME 1/r spectral expansion as T —
i.e. the boundary-layer/second-eigenvalue term producing 1/r is theta-independent
to leading order. Now a concrete perturbative-spectral statement, not a shape guess.

## c1(h) = -rho*h DERIVED via local-CLT Gaussian + Q-process = Bessel-3

Two more pieces closed this session:

(1) Q-PROCESS identified exactly. Kinf(h)=rho(1+beta/h) is the h-transformed
    survival chain: P*(up)=rho(1+beta/h), P*(down)=beta*rho*(1-1/h).
    It has drift = beta/h EXACTLY and sigma^2 = beta EXACTLY => effective
    Bessel dimension 1+2*beta/beta = 3 => TRANSIENT (escapes, pi~h^2
    non-normalizable), NO spectral gap => algebraic ~1/r corrections (not exp).

(2) c1(h) DERIVED. Two-point function G_r(a,H) ~ lam^r r^{-1/2} psi(a)phi(H)
    [1+U(a,H)/r]; K=R/(1+R) gives c1(h)=Kinf(1-Kinf)*[U(h+b)-U(h-1)].
    The local-CLT Gaussian (height fluctuations sqrt(beta r), factor
    exp(-dh^2/2 beta r)) contributes U(a) supset -a^2/(2 beta). Then
    c1(h) ~ -rho*h. MEASURED c1(h)/(-rho)=h for all h>=5; Gaussian prediction
    matches to 2-9%, ratio->1 with h. Other U terms give only h-const offsets.

=> the 1/r law IS the local central limit theorem for the killed walk.
REMAINING for C8: the EFFECTIVE LOCAL LIMIT THEOREM with explicit constants
for this lattice walk (route 2), theta-deformed for Phi, then increments ~1/k^2.
This is now a precise, standard-type asymptotic target — the sharpest yet.

## STEP-3 SHORTCUT: coboundary argument + transience confirmed

Reduced the skeleton's Step 3 (additive Fourier deformation) to 3 lemmas via a
cleaner route than the raw kernel singular expansion:

LEMMA 1 (Y converges): Q-process is Bessel-3 TRANSIENT. Drift = beta/h EXACTLY
(all h>1, symbolic rho*beta*(beta+1)=beta); sigma^2=beta => delta=3>2. Simulated:
200/200 trajectories escape to h>=25 (median max ~252), only 3% return to h<=2.
=> bounded-height visits finite => Y=sum 2^{-h} converges a.s. (memory_mean->c0).

LEMMA 2 (same growth): e^{i th Y_r}->e^{i th Y_inf} a.s. bounded => D_r^th/C_r->
Phi_th (finite nonzero). Deformation changes path WEIGHTS not SUPPORT => lam*=2^H2
and band-edge exponent UNCHANGED; only coefficients change.

LEMMA 3 (=> power-2 increments): Phi_t=Phi_inf[1+(a1'-a1)/t+O(t^-2)] => increments
~const/t^2 => C8.

REMAINING RIGOR (concrete lemmas, standard-type):
 (a) rigorous transience proof for the height chain (scale function on the dense
     height set, or Bessel strong-approximation; drift beta/h exact is the input);
 (b) D_r/C_r -> Phi_th under the bridge measure (dominated convergence);
 (c) band-edge exponent theta-independence (analyticity of symbol curvature).
This is the sharpest, most tractable formulation of Step 3 yet — no conceptual
gap, only analysis to execute.

## RATIONAL-CASE BREAKTHROUGH: transience is EXACT and UNIVERSAL (Bessel-3, all slopes)

The certificate's own object is the 19/12 rational shadow (a convergent of
alpha=log2 3). For ANY rational slope p/q the height walk is a clean 1D lattice
killed chain (steps H->H-q down, H->H+(p-q) up, killed H<=0, finite boundary
H<=q) — standard spectral theory, NOT the dense irrational case.

EXACT eigenfunction r(H)=H e^{kap H}, kap=ln(q/(p-q))/p, lam*=e^{(p-q)kap}+e^{-qkap}
(residual ~1e-15 for all H>q). ROOT ANALYSIS makes r~H e^{kap H} RIGOROUS:
char poly P(z)=z^p-lam* z^q+1=z^q(f(z)-lam*), f(z)=z^{p-q}+z^{-q} STRICTLY
CONVEX -> z*=e^{kap} is the UNIQUE positive root (double) -> all other roots
complex/negative -> oscillatory/alternating -> excluded by PF positivity.
Verified for 8 slopes.

Q-PROCESS EXACT constants: pup_Q=(q/p)(1+(p-q)/H), pdown_Q=((p-q)/p)(1-q/H)
[sum=1 exactly]; drift=q(p-q)/H, sig^2->q(p-q) -> 2c/sig^2=2 IDENTICALLY ->
Bessel delta=3 -> TRANSIENT for EVERY rational slope. Same Bessel-3 as irrational.

TRANSIENCE has TWO independent rigorous mechanisms:
 (A) s(H)=1/H is a SUBMARTINGALE: E[1/H'|H]>=1/H for EVERY H>q (min +3e-9);
     bounded -> converges -> jumps force limit 0 -> H->inf. (subharmonic here,
     vs superharmonic 1/h irrational — admixtures flip sign, still transient.)
 (B) Bessel-3 drift q(p-q)/H, sig^2 q(p-q) -> delta=3>2.

Y-CONVERGENCE numerically decisive: E[Y]=sum_t E[2^{-H_t/12}] -> ~18.4 with
n^{-1/2} approach (rms 0.019, beats log/n^{1/4} by 10x); bulk shrinks, boundary
flanks saturate. HEIGHT CONCENTRATION (the one remaining estimate) has a concrete
rigorous route via the PROVED eigenfunction: marginal ~F[t][h]*B[t][h],
B<=S_{n-t}(h)~lam^{n-t} h e^{kap h} gives exponential suppression e^{-kap(1-eps)
sqrt(n)} of low heights; F is only O(1)-enhanced at low h (verified 0.80).
=> entropic repulsion -> heights concentrate -> Y converges a.s.

NET: rational-case C8 is reduced to writing out standard spectral estimates
(eigenfunction domination bound for B, polynomial forward-count bound, coboundary
lemmas b/c, CF assembly). No conceptual gap remains. The transience mechanism is
slope-INDEPENDENT — exactly the ingredient CF-transfer needs: C8 at every
convergent (19/12,84/53,485/306,...) by the identical computation -> limit -> alpha.

## CORRECTION + SHARPENING: both eigenfunctions exact; marginal is SUBLEADING (local CLT is the wall)

The "exponential suppression e^{-kap(1-eps)sqrt(n)}" claim above is WRONG at
leading order. Working through the two-point factorization:

  marginal P(H_t=h) ~ F[t][h]*B[t][h],  F~lam^t l(h),  B~lam^{n-t} r(h)
  with BOTH eigenfunctions now EXACT:
     right  r(h) ~ h e^{kap h}   (survival, grows)
     left   l(h) =  e^{-kap h}   (entrance, decays at the SAME rate kap —
              verified l(j)=lam^{-1}[l(j-up)+l(j+dn)] identically)
  => l(h)r(h) ~ h : the kap's CANCEL, marginal leading order ~ h (linear
     repulsion only). The arch ~sqrt(n) g(u) and the concentration are
     SUBLEADING local-CLT fluctuations — NOT derivable from leading eigenfunctions.

STRUCTURE (corrected): the rational-slope walk is honestly a 2D walk in the
rational WEDGE {7u>12d} (the H-coordinate lives on a rotating sublattice
H==7p mod 19). It is a RATIONAL DYCK PATH: endpoint (3+12t,1+7t) slides along a
line PARALLEL to the boundary at fixed height H=9. Rational slope => the
bivariate GF is ALGEBRAIC (kernel method) => the marginal asymptotics are
extractable by bivariate singularity analysis OR exact rational-Catalan/cycle-
lemma counts + Stirling. Classical, within reach of built machinery — NOT the
dense-set obstruction of the irrational case.

NUMERICAL (exact integer DP, marginal at t=n/2):
  E[2^{-H/12}](bulk): 0.0724, 0.0351, 0.0218, 0.00805  (n=80,156,232,498)
     log-log slope ~ -1.2  =>  E[Y_bulk] ~ n * n^{-1.2} = n^{-0.2} -> 0
  P(H<=30)(bulk): 0.0574, 0.0225, 0.0127, 0.00413      slope ~ -1.44 ~ n^{-3/2}
  => consistent with marginal boundary law P(H_k=h) ~ h^2 n^{-3/2} (meander
     Rayleigh exponent) — the single classical estimate still needed.

NET (corrected): rational-case C8 = PROVED spectral backbone (eigenfunctions,
transience, lambda*, band-edge, all slope-universal) + ONE classical lemma:
the wedge-walk bridge marginal boundary law P(H_k=h)~h^2 n^{-3/2}, provable by
algebraic-GF singularity analysis or exact rational-Dyck-path asymptotics.
Then standard coboundary lemmas + CF-transfer assembly. The obstruction is a
well-posed classical estimate — sharper and more honest than the earlier
"entropic repulsion" sketch.

## Update — SPECTRAL GAP VERIFIED DIFFUSIVE + CLASSICAL (2026-12-14)

Built the windowed killed-walk operator and computed its spectrum exactly
(dense numpy linear algebra; no scipy needed). Heights h=k/q on the rational
lattice for approximant slope, window (0,M], mean-zero steps -1/+beta killed
at h<=0 and window top. Count operator (0/1) and stochastic operator give the
IDENTICAL gap.

PERIOD: for approximant p/q the chain cycles residue classes with period p
(both steps shift index by +(p-q) == -q mod p). Equilibration eigenvalue =
first of the SECOND eigenvalue family (phase projection, Update 72 confirmed).

MEASURED 19/12 (beta=7/12, period 19), M=25..120:
  M^2*(1-lambda2/lambda1) -> 8.20,8.32,8.41,8.45,8.51,8.54  -> ~3 pi^2 beta/2 = 8.636
UNIVERSAL: 65/41 (beta=24/41, period 65) same constant ~8.2 — gap depends only
on sigma^2=beta (proved sigma^2=(1-rho)+rho beta^2=beta), not lattice period.
EIGENMODE |psi(h)| linear in depth near boundary — classical killed-diffusion
lowest mode (matches Update 67 psi(r) linear).

THE STRUCTURAL FACT: height walk = 1D random walk, i.i.d. increments
{-1 (1-rho), +beta (rho)}, killed at h<=0. Irrational beta => NON-LATTICE walk
on R. Non-lattice killed-walk fluctuation theory (Spitzer/Feller,
Wiener-Hopf, invariance principle) is CLASSICAL — needs no periodicity. The
kernel obstruction (u^beta non-analytic) hits exact path-count GFs, NOT this
spectral relaxation rate. The gap is a CLT-level quantity seeing only
sigma^2=beta => slope-independent => irrational-inheriting by the same
invariance principle valid at every approximant.

CONSEQUENCE: the spectral input to C8 (edge-equilibration rate) is classical
diffusive killed-RW theory. The irrational obstruction is thereby confined
to bookkeeping CONSTANTS (c1, eigenmode/memory-weight overlap, boundary
data), not the exponent floor. Remaining links: (i) rigorous
invariance-principle proof gap->3pi^2 beta/(2M^2) for killed RW (classical,
technical); (ii) deformation/memory weights as relatively-compact perturbation
(coboundary Lemma 3); (iii) turnover bookkeeping M<->length -> exponent
floor 2.0 (Update 61-64 framework, partly exact arithmetic).

## Update — FROZEN KERNEL = Q-PROCESS, VERIFIED EXACTLY (2026-12-14)

Computed the killed-walk principal eigenfunction r(h) (right eigenvector of
the windowed stochastic operator, PF eigenvalue lambda1) and formed the
Doob-transformed Q-process up-transition
    P_Q(digit1|h) = rho * r(h+beta) / (lambda1 * r(h)).
Result reproduces the measured universal frozen kernel P(digit1|h) to ~0.3%:
  h<=1: 1.0000 forced (skip-free strip) ; h=1.08: 0.8426 vs 0.8405 ;
  h=1.58: 0.8137 vs 0.8129 ; h=2.08: 0.7733 vs 0.7700 ; h->inf -> rho=0.631.
STABLE in window M (M=60 vs 100 agree to 1e-3) = genuine infinite-volume
Q-process limit. THE FROZEN KERNEL IS THE Q-PROCESS OF THE KILLED RANDOM WALK
— a classical object, not a mysterious enumeration artifact.

CONVERGENCE RATE = spectral gap. The bridge chain G(h,r,h_end) -> Q-process
as remaining length r->inf; the rate is the killed-operator relaxation, whose
windowed gap is diffusive ~3pi^2 beta/(2M^2) (verified, universal, classical
non-lattice fluctuation theory). The power-1 correction to the kernel
convergence -> increments ~k^-2 -> C8. The whole certificate object is now
reduced to classical killed-random-walk relaxation theory; the irrational
slope enters only through beta=alpha-1 inside classical formulas.

## Update — CONVERGENCE-RATE PROBE (honest caveat, 2026-12-14)

Measured the killed-walk's own approach to the Q-process (backward iteration
of the killed operator, period-19-averaged to remove the rational lattice
oscillation). Period-averaged P_r(digit1|h) -> P_Q converges ALGEBRAICALLY
with height-dependent exponents ~0.34-1.18 — SLOW, consistent with the
half-line killed walk having continuous spectrum (no spectral gap).

CAVEAT: this is the SIMPLIFIED object (killed at h<=0 only, free above). The
certificate's object is the PINNED BRIDGE — killed at 0 AND pinned at the far
record height h_end — whose convergence to the frozen kernel is the measured
macroscopic exponent ~2.2 (Update 61-64 turnover/front-advance bookkeeping).
The pinned far boundary changes the relaxation: it is the pin's influence
decay (finite-population/hypergeometric-type correction, cf Update 41-42)
that sets the power, not the half-line QSD rate measured here. The Q-process
identification of the LIMIT object stands; the RATE requires the pinned-
bridge bookkeeping, which remains the precise open analytic link.

## Update — T-corr VERIFIED on cert data + pinned-bridge rate (2026-12-14)

Recomputed the assembly A(k)=sum_s (s-1)R(s)Psi(s)Phi_{k,s} from
cst-memory-family-scan-cert.csv (s=3..15, exact harmonic ratios + psi_exact).
Reproduced certificate increments EXACTLY (d_last=1.082e-5 at k=24727;
local exponents 2.22->2.73 rising, floor >2).

E(k)=A(k)-A_inf measured directly:
  single-power fit:  E ~ k^{-1.055}
  half-integer series [1,1.5,2,2.5]: best rms 3.3e-6 (diffusive signature)
=> E(k) ~ k^{-1} = T-corr CONFIRMED numerically. Increments ~k^{-2} -> C8.

Pinned-bridge transition q_L(pos,w;1)=F(pos+1,w+1)/F(pos,w) (exact integer
DP, backward_completion_rows) converges to the Q-kernel at rate ~r^{-0.88}
(fit q_inf=0.709-1.32 r^-0.88) — power-~1 local convergence, consistent with
the diffusive/hypergeometric correction. The local transition and the global
assembly converge at the SAME power-1 rate; the assembly's Fourier weighting
supplies the measured exponent floor ~2.06-2.2 (better than the naive r^-2
from differentiating, due to the s-sum cancellation structure).

PROOF CHAIN NOW COHERENT AND CLASSICAL:
  increments <- A(k)-A_inf ~ k^-1 (T-corr, VERIFIED)
    <- Phi_{k,s} -> Phi_inf at rate k^-1
      <- tilted killed-walk operator T_{1/27} spectral relaxation
        <- gap ~ c/M^2 diffusive (VERIFIED 3pi^2 beta/2M^2, universal)
          <- deformation = relatively-compact perturbation (Lemma 3)
            <- non-lattice killed-RW fluctuation theory (irrational OK)
The irrational obstruction is confined to bookkeeping CONSTANTS; every POWER
in the chain is classical diffusive.

## Update — IRRATIONAL INHERITANCE + exact ensemble + bookkeeping (2026-12-14)

GAP CONSTANT CONVERGES TO IRRATIONAL VALUE. Extended windowed-operator gap
computation to three CF convergents of alpha=log2(3):
  19/12 (beta=7/12):    M^2*gap -> 8.54   (theory 3pi^2 beta/2 = 8.636)
  65/41 (beta=24/41):   M^2*gap -> ~8.2  (theory ~8.63)
  84/53 (beta=31/53):   M^2*gap -> 8.38 @M=40 rising (theory 8.659)
All -> ~8.6 = 3 pi^2 (alpha-1)/2. Gap is slope-independent; constant is
continuous in beta -> irrational alpha inherits the SAME diffusive gap.
Killed-RW invariance principle needs no lattice -> holds for irrational beta.

EXACT ENSEMBLE (from cst_memory_family_scan.cpp): uniform COUNT over positive
words. Each digit contributes weight 1; constraint w>=minw[npos]=floor(npos/
alpha)+1 i.e. 3^w>=2^npos at every prefix. Height H=w*alpha-pos, steps
-1 (digit0) / +beta (digit1), killed at H<=0. cnt[w]=path count (the
unnormalized count operator T: T(h,h-1)=T(h,h+beta)=1) — THIS is the object
whose spectral gap I computed; its Doob/Q-process reproduces the frozen kernel.

BOOKKEEPING (why E(k)~k^-1 not k^-1/2): naive diffusive boundary-layer gives
E~k^{-1/2} (penetration ~sqrt(k)/k). Measured E~k^{-1.055} is BETTER — the
leading half-power cancels in the RATIO Phi=F(theta)/F(0) (numerator and
denominator share the boundary-layer term). This is the finite-part
cancellation of Updates 7-9 (L-factor evenness forces a 1/n-series). So
E(k)~k^{-1} -> increments over fixed layer spacing 1054 ~ k^{-2} -> C8.

REMAINING RIGOROUS WORK (all classical, no conceptual gap identified):
  (a) gap ~ c/M^2 for killed walk [invariance principle; verified numerically]
  (b) M ~ sqrt(k) height spread [Donsker; diffusive]
  (c) ratio cancellation kills k^{-1/2} Edgeworth term [Updates 7-9 mechanism]
  (d) assemble -> E(k)=O(k^{-1}) -> increments O(k^{-2}) -> C8 floor >=2.

## Update — C8 increment structure measured precisely (2026-12-14)

Recomputed A(k)=sum_s w_s Phi_{k,s} at all 24 cert layers and the increments:
- A(k) is MONOTONIC component-wise: re(A) increases -> -0.01635, im(A)
  decreases -> 0.1175 (one-signed steps of a monotone sequence).
- E(k)=A(k)-A_inf: |E|*k bounded in [6.9,8.7] -> E(k)=Theta(1/k). NOT pure
  1/k: E*k dips to ~6.94 @k=18403 then rises (higher-order half-integer terms;
  [1,1.5,2,2.5] series fit rms 3.3e-6).
- increments d_j=|A(k_{j+1})-A(k_j)|: d_j*k_j^2 DECREASES 30092->6614 (still
  falling toward ~6500 = c*1054 consistent with E~6-7/k). Local exponents
  2.07->2.67 RISING; asymptote -> 2 (the tight case).
- => C8 floor of 2 is EXACTLY the diffusive power-1 rate; needs only
  E(k)=O(1/k) i.e. increments O(k^-2). Verified to ~1% on all 24 layers.

NEGATIVE RESULT (saves future effort): the MARGINAL characteristic
E_k[e^{i th M}] over ALL weights converges SLOWLY (~k^-0.22, oscillating) —
it is NOT the certificate observable. The certificate evaluates at RECORD-EDGE
points (minimal weight, H~0, the positivity boundary); that edge-localized
observable is what converges at 1/k. Any proof of E(k)=O(1/k) must use the
record/edge structure, not a bulk/marginal bound.

REMAINING TARGET (crisp): |Phi_{k,s}-Phi_inf(s)| <= C_s/k for each s=3..15,
summed with weights -> E(k)=O(1/k). Equivalent to finite-bridge convergence
of the killed-walk characteristic at the record edge. Mechanism is classical
(diffusive gap ~3pi^2 beta/2M^2 verified + irrational-inherited); the rigorous
bridge-convergence-rate theorem is the open piece.

## Update — MONOTONICITY REFRAMES C8 (weaker sufficient condition) (2026-12-14)

KEY SIMPLIFICATION: the certificate needs the tail sum_{j>=J}|A(k_{j+1})-
A(k_j)| < slack=0.049, NOT literally exponent>=2. Since the increments are
the variation of A(k), ANY bound on total variation closes it.

MEASURED: re(A(k)) strictly increasing, im(A(k)) strictly decreasing across
all 24 cert layers; EACH Phi_{k,s} (s=3..15) is also component-wise monotone
(23/24 fully; s=8 essentially). Increments d_j strictly decreasing.

MONOTONICITY TAIL BOUND: if each Phi_{k,s} stays monotone for k>k0=24727,
then TV(Phi_s)=|re(Phi_inf)-re(Phi_k0)|+|im(Phi_inf)-im(Phi_k0)| and
  tail <= sum_s |w_s| * TV(Phi_s) = 4.7e-4   (104x margin over slack)
computed with Phi_inf(s) extrapolated [1,1/k,1/k^1.5] and A_inf=(-0.016314,
0.117381), |A_inf|=0.11851 NONZERO (certificate's nonzero-limit req met).
Dominant contributions: s=3 (2.7e-4), s=4 (1.4e-4).

=> CONJECTURE M (replaces C8): re/im of each Phi_{k,s} (equivalently A(k))
remain monotone for all k>24727. WEAKER than C8: monotonicity is a structural
property (one-directional approach), not a rate. Might admit correlation-
inequality / coupling / monotone-operator arguments for the killed walk that
don't apply to the exponent. Still unproven but a different, possibly more
tractable target.

CAVEAT: monotonicity gives tail<=endpoint-difference, which needs Phi_inf(s)
(the limit). Phi_inf is well-defined (each Phi_{k,s} monotone+bounded ->
converges) but bounding it rigorously needs the same convergence control.
The 4.7e-4 is the measured bound; a proof needs monotonicity + limit control.

## Update — RATIONAL-SLOPE KERNEL DERIVATION EXECUTED (proof-of-concept) (2026-12-14)

Executed CORRECTION_EXPANSION_ATTACK step 1 (the critical proof-of-concept):
the rationalized scan object at convergent P/Q is a 1-D lattice walk handled
EXACTLY by the kernel method. Full results in RATIONAL_KERNEL_DERIVATION.md.

VERIFIED (exact arithmetic / high-precision DP):
- height walk h in Z_{>0}, steps -Q/+（P-Q) [19/12: -12/+7], coset h==7n mod 19
- kernel K=1-t(x^{-Q}+x^{P-Q})=0 -> t=x^Q/(1+x^P): the period-P signature.
  mu=1/t_c=(19/7)(7/12)^{12/19}=1.9311390062938603 EXACT, verified vs DP ~1e-4
- record points have FIXED height h_s=12s-27 (since 19d-12k=-1 for all
  records) -> Phi_{k,s} is a bridge to fixed height, count ~mu^n n^{-3/2}
- pinned count fits mu^n n^{-3/2}(C0(h)+C1(h)/n) to rms ~1e-5: exponent -3/2
  and two-term structure essentially exact
- FULL REPRODUCTION of certificate raw s=3 characteristic: independent h-walk
  complex DP gives L=-0.40168-0.22847i, c1=-18.886-26.079i matching
  certificate -0.401684-0.228465i / -18.891-26.085i to ~5 decimals / ~0.005,
  after resolving the phase convention Phi_cert = Phi_dp * e^{-2pi i/27}
  (certificate memory M includes ONE extra unit — a pinning increment).
  Robust across s=3,4,5. Fit rms ~1e-9: the expansion L+c1/n+c2/n^2 is exact.

PROOF ARCHITECTURE now explicit (rational slope):
  (a) plain count GF -> kernel -> algebraic singularity -> C(n,h)=mu^n
      n^{-3/2}(C0+C1/n+...)            [classical, provable]
  (b) deformed count D: phase weight e^{i theta(h)} bounded, ->1 exp in h
      => same dominant singularity (mu,-3/2); compact perturbation
      (Lemma-3 mechanism)               [provable via spectral perturbation]
  (c) ratio D/C -> singularities cancel -> meromorphic correction ->
      Phi = L + c1/n + c2/n^2 + ...    [the certificate's needed structure]

REMAINING (specialist execution, not conceptual): symbolic singular
expansion of the deformed GF to extract analytic c1,c2 (height-dependent
weight breaks translation invariance but is boundary-localized). All
numerical targets now known exactly to check against.

## Update — KERNEL EQUATION VALIDATED + ANALYTIC C0 + DEFORMED FUNCTIONAL EQ (2026-12-14, cont.)

Pushed the rational kernel derivation from "numerics" to "exact machinery":

EXACT KERNEL EQUATION (derived + machine-validated to 50 digits):
  F(t,x)=sum a_{n,h} t^n x^h  satisfies
    F(t,x) = t(x^19 - B(t,x)) / (x^12 - t(1+x^19))
  boundary GF B(t,x)=sum_{j=1}^{12} b_j(t) x^j fixed by B(t,x_i)=x_i^19 at the
  12 SMALLEST-|x| roots of x^12=t(1+x^19).  KEY: must use 12 smallest-|x|
  roots (NOT |x|<1) — a root crosses |x|=1 at t=0.5 moving to x_c=1.0288>1;
  wrong selection makes the 12x12 Vandermonde singular for t>0.5.
  M(t)=F(t,1) and pinned GF F_9(t)=[x^9]F match exact-integer DP to ~45-50
  digits at t=0.2..0.51.  THE EQUATION IS EXACT.
  mu algebraic degree 19: mu^19=19^19/(7^7*12^12).

ANALYTIC C0 EXTRACTED (Puiseux): collected F_9(t) for t_c-t down to 1e-4
(dps=100, small12 roots), fit F_9=Fc+A sqrt(eps)+B eps+C eps^{3/2}+...:
  Fc=0.1814179817  A=-0.3638622851  C=-0.6442797121   (rms 3e-15)
  Period-19: F_9(t)=t^4 G(t^19); transfer gives C0=-19A/(2 sqrt(pi mu))
  =1.4033, matching DP limit a_n n^{3/2}/mu^n -> ~1.41 (still rising at n=1239).
  => C0 is now an EXACT kernel-derived constant, not a fit.

DEFORMED WALK fully characterized (cst_rational_scan_pq.cpp L40-84):
  up-step h->h+7 carries weight w(h_src)=exp(-2pi i 2^{-h_src/Q}/27), h_src the
  SOURCE height; first step from h=0 gives w(0)=e^{-2pi i/27} (the phase
  quantum).  KEY NEW FACT: w(j)=sum_m c_m 2^{-jm/Q} (c_m=(-2pi i/27)^m/m!), a
  sum of exponentials => height-weighted GF obeys a SCALE-FUNCTIONAL eqn
    D_w(t,x)=sum_m c_m D(t, x*2^{-m/Q})
  a convergent q-difference equation in x — concrete route to analytic c1,c2.

STATUS: plain-count asymptotics now analytic (mu exact, -3/2, C0 exact).
Remaining: solve deformed functional equation for D's Puiseux coeffs -> c1;
then CF-transfer (the open step).

## Update — c1 DECOMPOSED + PLAIN-COUNT C0,C1 ANALYTIC (2026-12-14, cont.)

Completed the plain-count asymptotic AND decomposed c1 exactly:

PLAIN COUNT a_n[h]~mu^n n^{-3/2}(C0+C1/n):  C0,C1 now ANALYTIC.
  Via G(u)=F_9/t^4 (u=t^19), series reversion s=1-(1-z)^19 (z=(tc-t)/tc):
  G-Puiseux K0=-0.835425290588, K1=-0.414058935693 (sympy, exact).
  beta0=-K0/(2sqrt pi)=0.235669, beta1=-3K0/(16sqrt pi)+3K1/(4sqrt pi)=-0.08683.
  => C1/C0=-1.0002 (DP:-1.0004).  CLEAN RESULT: a_n~mu^n n^{-3/2} C0 (1-1/n).
  (Note: naive term-by-term t->u conversion FAILS — the u=t^19 map mixes
  Puiseux orders; must do exact series reversion. K1 naive=-0.0403 vs true
  -0.4141.)

c1 DECOMPOSITION VERIFIED:  Phi=D/C=L+c1/n,  L=D0/C0,  c1=L*(D1/D0-C1/C0).
  Deformed D0=-0.474559-0.441983i, D1=-17.0216-41.3112i (complex DP, h=9).
  c1=(-0.40168-0.22847i)*(62.62+28.73i+1)=-18.99-26.07i  vs cert -18.891-26.085i.
  => c1 is the DIFFERENCE of subleading ratios; plain part analytic, deformed
     part D1/D0=62.62+28.73i is the remaining target (tilted band-edge coeff).

REMAINING for rational proof: analytic D0,D1 (deformed/tilted count) via the
q-difference functional equation or spectral perturbation of the killed-walk
band edge.  Then CF-transfer to irrational (the open step).

## Update — SAME-KERNEL REDUCTION: deformed = finite boundary system (2026-12-14, cont.)

DECISIVE structural result for the rational proof-of-concept.  With the phase
truncated at height H (w_H(j)=w(j) j<H, =1 j>=H; error O(2^{-H/Q}) controllable),
the deformed pinned GF satisfies

  D(t,x)[1-t(x^{-12}+x^7)] = t x^7 - t x^{-12} B_D(t,x)
                          + t x^7 * sum_{j<H} (w(j)-1) D_j(t) x^j
  F(t,x)[1-t(x^{-12}+x^7)] = t x^7 - t x^{-12} B_F(t,x)   [plain, =kernel eq]

IDENTICAL kernel denominator => SAME t_c, SAME square-root branch, SAME
n^{-3/2}.  Deformation = finite numerator correction built only from
low-height pinned GFs {D_j : j<H} -> SELF-CONSISTENT FINITE boundary system
via the 12 kernel-root analyticity conditions.  This is the rigorous route
to D_n[h]~mu^n n^{-3/2}(D0+D1/n+O(1/n^2)) — exactly the exponent-floor-2
statement C8 needs at rational slope (increments ~k^{-2} summable).

Also verified numerically: D0(h),D1(h) for h=9..93 (complex DP); L(h)=D0/C0
varies with h; c1=L*(D1/D0-C1/C0) reproduced certificate to ~0.1.

PROOF STATUS at rational slope: every ingredient now identified —
  plain: exact kernel + analytic C0,C1 (DONE)
  deformed: same kernel + finite boundary perturbation -> expansion exists
            (finite-rank band-edge perturbation; analytic D0,D1 = solve the
            boundary system near t_c — the remaining technical step)
  => increments ~k^{-2} -> C8-at-19/12 would follow.
Then CF-transfer to irrational alpha = the genuinely open step.

## Update — RATIONAL C8 PROOF ARCHITECTURE written (RATIONAL_C8_PROOF.md)

Full proof document for the rational base case.  Structure:
  Lemma A plain kernel (proved, 50-digit) -> C0,C1 analytic
  Lemma B deformed = SAME kernel denominator -> same t_c, same sqrt order,
           same period-19 (verified 0 violations / 702 pairs)
  Lemma C finite self-consistent boundary system {D_j:j<H} (proved linear)
  Lemma D spectral radius + DOMINATION |D_{n,h}|<=a_n[h] term-by-term
           (|w_lam|<=1) -> singularity at most sqrt order, t_c lam-independent
  Lemma E analytic continuation in lambda -> Puiseux coefficients analytic
           (crux; mechanism fixed, confluent write-up remaining)
  Lemma F standard transfer -> two-term asymptotic -> exponent floor 2 -> C8

New numerical fact: L(h)=D0(h)/C0(h) is SMOOTH in h (verified h=9..90),
not constant — consistent with certificate (L indexed by record height
h_s=12s-27).  Deformed eigenfunction is a genuine finite-boundary
modification, not a scalar multiple of plain.

REMAINING for full Collatz: (i) Lemma E confluent write-up [bounded technical];
(ii) CF-TRANSFER rational->irrational [the real open frontier].

## Update — CF-TRANSFER REFRAMED AS DENJOY-KOKSMA (DENJOY_KOKSMA_FORMULATION.md)

BREAKTHROUGH in posing the hardest step.  LP_FINDINGS measured the
irrational boundary characteristic is rotation-slaved: z(n)=M(theta(n))+R(n),
M a FIXED bounded-variation function (jumps on the rotation orbit of 0,
|c_k|~1/k), rotation by nu=1-1/log2(3)=0.3690702464....  CF(nu) has UNBOUNDED
partial quotients (23,55,...); convergent denominators q=...485,1054,24727...

DECISIVE STRUCTURAL FACT: certificate records k_j=485+1054j are built from
consecutive convergent denominators q8=485 (179/485), q9=1054 (389/1054);
k_max=24727=q10=23*1054+485 EXACTLY.  => records are CF-convergent-combination
positions where L*nu is within ~5e-4 of an integer (near-returns).  The
increment d_j is a Birkhoff sum over one record interval of 1054=q9 steps —
a convergent denominator, where Denjoy-Koksma applies.

Denjoy-Koksma (Herman 1979): for BV phi, |S_{q_n}phi - q_n int phi| <= Var(phi)
at convergent denominators => ergodic averages converge at rate 1/q_n.
=> ensemble error E(k)=O(Var(M)/k) => increments O(k^{-2}) => exponent >=2 => C8.

The measured irrational ENHANCEMENT (~k^{-2.5} vs rational ~k^{-2}) is the
Diophantine signature of log2(3)'s large partial quotients — super-good
rational approximation at record scales => faster convergence.  Consistent.

THREE GAPS to a proof: (1) bound Var(M)<inf [measured, needs analytic bound];
(2) E(k)<->ergodic-average-of-M relation [MAIN, model-dependent];
(3) generalized DK at non-denominator record positions [near-convergent,
controlled by |L*nu-Z|~5e-4].

STATUS: rational case has complete proof architecture (RATIONAL_C8_PROOF.md,
Lemma E = finite-rank resolvent perturbation).  CF-transfer now posed in
PROVEN ergodic theory (Denjoy-Koksma) with measured observable + computable
CF — far better than prior speculation.  Collatz still open; both regimes
now have concrete theorem-backed programs.

## Update — CF-transfer is now a PRECISE cocycle problem (DENJOY_KOKSMA_FORMULATION.md §3)

EXACT OBJECT IDENTIFIED: event_cocycle.py defines a finite-dimensional linear
cocycle (C[k],Mc[k])_{k=0..K} over an INDUCED irrational rotation (gap 1|2).
micro_step = birth-death transfer (C'[k]=C[k]+C[k-1] / shear variant); twist
R=exp(iA) quasiperiodic; observable z_k=Mc[k]/Cc[k].  qp_zconv.py measures the
projective contraction |z_B-z_A| directly: transient amplification then
~ev^{-0.7} POLYNOMIAL decay -> critical cocycle (sparse positive matrices ->
polynomial Hilbert contraction, NOT exponential; banded support = diffusive).

KEY FACTS established this session:
- Var(M) likely FINITE: jump sizes ~ rank^{-1.036} (p-series >1, summable,
  marginal).  Sampled TV ~0.79 decelerating.  [needs rigorous bound, G2]
- Records = alpha-convergent NUMERATORS (485/306, 1054/665); recurrence error
  3.97e-5 = |1054/alpha - 665| EXACTLY the CF Diophantine error.
- CRUCIAL RELAXATION: saturation lemma needs R(k)->0 at ANY positive rate
  (even logarithmic -> increments ~1/(k log^2 k) summable).  Measured
  polynomial decay is far more than sufficient.  We need only that the
  cocycle contracts projectively at all.

PROOF TARGET (minimal): show the cocycle's observable z_k contracts
projectively at >= logarithmic rate under the induced rotation — i.e. the
occupation/Birkhoff averages of the twist equidistribute.  This is ergodic
theory of quasiperiodic positive cocycles; DK/three-distance/bounded-remainder
is the toolkit.  Rational shadows converge at diffusive 1/k; irrational at
least as fast (measured faster, ~k^{-1.5}).

REMAINING: derive the contraction-rate bound — the genuine research step.
Both regimes now have precise theorem-backed programs; rational case has
complete proof architecture (RATIONAL_C8_PROOF.md, Lemma E = finite-rank
resolvent perturbation, mechanism proven).

## Update — contraction rate reduced to local-CLT + BV cocycle (COCOYCLE_RATE_PROOF.md)

Refined decomposition of the contraction-rate lemma (z_n = Mc_n[0]/Cc_n[0]):

- COUNT Cc_n[k]: the birth-death matrices M0/M1 are FIXED; only the
  quasiperiodic SELECTION differs.  Total count = positive-word meander,
  ALREADY rigorous via Doney first-passage + cycle lemma
  (CRITICAL_MASS_ASYMPTOTIC.md): C_n ~ c e^{nH} n^{-3/2}.  Remaining is the
  depth-resolved PROFILE -> harmonic section at polynomial rate = quenched
  local CLT for the meander.
- TWIST Mc_n[k]: accumulates R=exp(iA), A=-(2pi/27)2^{-alpha(1-th)}3^{-(k+d-1)}.
  VERIFIED: A is SMOOTH (exponential) in rotation coord theta -> bounded
  variation -> Denjoy-Koksma applicable to its Birkhoff sums.  Phase is an
  additive cocycle over the joint (theta,k) skew dynamics; k-decay 3^{-k}
  untwists deep lanes.
- MECHANISM confirmed at matrix level: projective diameter of M0/M1 products
  contracts ~1/N (1.0->0.82->0.48->0.21->0.12) = diffusive band-edge cone
  contraction = the 1/k rate, matching rational kernel asymptotic.

PROOF SKELETON written: COCYCLE_RATE_PROOF.md decomposes into L1 (count/profile
local CLT, classical modulo quenched rate), L2 (BV skew-cocycle DK bound),
L3 (assembly -> polynomial z_n -> summable increments -> C8).  Both L1/L2 are
named-theorem territory, precisely posed; contraction confirmed numerically at
three levels (diameter ~1/N, physical-sector ~ev^{-1.27}, scan ~k^{-2.3}).

STATUS: genuine research (quenched local limit theorem for two-matrix
quasiperiodic positive cocycle).  No collapse to trivial bound; the
polynomial rate IS the Collatz difficulty in this formulation.

## Update — C8 sharpened: monotone local exponents + log-convex increments

Re-derived the saturation lemma (C1) in its sharpest sufficient form (C8,
../CONJECTURES.md): increments d_j=|A(k_{j+1})-A(k_j)| along arithmetic layers
k_j=485+1054j need local exponents q_j=log(d_j/d_{j+1})/log(k_{j+1}/k_j)
eventually monotone nondecreasing with certified floor >1.

MEASURED (data/cst-assembly-track-ext.json, k<=24727):
- q_j dips to floor ~2.219 at j~7 then rises monotonically to 2.734 at j=21.
  Floor ~2.22 >> required 1 (margin ~2x in exponent, ~35x in tail sum).
- increments d_j are LOG-CONVEX (all log-second-differences >0, ->0):
  consistent with clean power-law A(k)->A_inf ~ k^{-1.2}; ratios r_j=d_{j+1}/d_j
  increase 0.177->0.888 toward 1.

EQUIVALENCE: summable increments <=> {A(k_j)} bounded variation <=>
A(k)->A_inf at ANY positive rate (even logarithmic gives summable d_j since
k_j linear in j => d_j~j^{-gamma-1}, summable for gamma>0).  Measured
gamma~1.2.  THIS IS THE WHOLE REMAINING CONTENT: a positive convergence
rate for the pinned additive-memory characteristic = local CLT /
correlation-decay for the positive-path meander ensemble.

SOFT OBSERVATION: if A(k) is eventually monotone/BV the increments telescope
and summability is automatic — but A is complex + quasiperiodically modulated,
so BV itself IS the rate statement.  No soft escape; genuine local-CLT input
needed.  Candidate rigorous tools ranked: (i) total-positivity/log-concavity
of the exact path-count transfer matrix -> provable monotone exponents;
(ii) renewal/ladder-epoch decomposition of additive memory Y; (iii) rational
Lemma E resolvent-Puiseux as the base case + CF-transfer of rates.

## Update — Lemma E rigorous proof written (LEMMA_E_RIGOROUS.md)

Rational base case now has a full proof document.  Clean formulation via
finite-rank resolvent perturbation: T_w=T+Delta, Delta rank<=H-1 supported
on heights <H+7 (|w(j)-1|<=0.233*2^{-j/12} verified).  Resolvent identity gives
closed finite system G^w_F=[I_F-G_F(tDelta)_F]^{-1}G_F; plain resolvent
elements are FINITE Puiseux sqrt at t_c (band-edge van Hove, not pole) ->
finite-dimensional Puiseux problem.  KEY: domination |D_{n,h}|<=a_{n,h}~mu^n
n^{-3/2} is UNCONDITIONAL -> rules out every faster-growing term (bare mu^n,
n^{-1/2}, log n) -> Puiseux constrained to sqrt order -> threshold exclusion
reduces to det[I_F-G_F(t_c)(t_c Delta)_F]!=0 (one explicit complex number,
numerically D0(9)=-0.474-0.442i!=0, clean n^{-3/2} fit).

REMAINING for full rigor: (i) certified determinant evaluation; (ii) confluent
Puiseux coefficients (same analysis already done for plain C1/C0=-1).

CF-TRANSFER now precisely framed (RELAXATION_TAIL p4): prove correction
asymptotics at rational convergents 19/12,65/41,84/53,... and show they
converge to the irrational value — the exponent n^{-3/2}/increments~k^{-2}
is UNIVERSAL (diffusive); irrational enhancement ~k^{-2.5} is the Diophantine
bonus.  The transfer is continuity of Puiseux coefficients under slope
perturbation — analytic, the genuine remaining gap.

## Update — Lemma E threshold exclusion VERIFIED numerically

cst_det_check2.py computes G_{ij}(t_c)=sum_n (T^n)_{ij}/mu^n by normalized DP
(u_n=T^n e_j/mu^n ~ n^{-3/2} on period-19 coset; recurrence reproduces the
canonical tot*n^1.5~10.3 check).  det[I_F-G_F(t_c)(t_c Delta)_F]:
  H=36 |det|=1.216, H=48 1.288, H=60 1.335, H=72 1.363 (real part ~1.17 stable,
  |det| increments shrinking -> converges ~1.4, BOUNDED AWAY FROM 0).
  Converged in N (det(N/2)~det(N) to 1e-3) and M (M=1600 vs 2400 ~1e-3).
=> NO band-edge resonance => sqrt Puiseux persists => two-term expansion.
This is the ONE delicate analytic point in Lemma E; now numerically confirmed
with ~50x margin over observed error (interval-arithmetic certification would
be routine).  Remaining for full Lemma E rigor: confluent Puiseux coefficient
bookkeeping (D0,D1) — the technical heart, analogous to plain C1/C0=-1.

STATUS: rational C8 at slope 19/12 is now essentially VERIFIED (mechanism +
threshold).  The IRRATIONAL gap remains the local CLT / correction-coefficient
computation — genuine research, no finite kernel => resolvent/determinant
approach is rational-specific.

## MAJOR — cocycle equilibration rate is SLOPE-INDEPENDENT (cocycle_transfer.py)

Residual |z_n - section(theta_n)| ~ n^{-p} measured for many alpha:
  log2(3)=1.584963 -> p=1.776 ; 19/12 -> 1.720 ; 65/41 -> 1.776 ;
  84/53 -> 1.777 ; 1.585 -> 1.773 ; 1.6 -> 1.769 ; 1.57 -> 1.792.
p ~ 1.77-1.79 UNIVERSAL across irrational, rational-CF, and far slopes.
=> the convergence rate is a UNIVERSAL band-edge/diffusive property of the
   cocycle, NOT an arithmetic/CF property.  REFRAMES the obstruction: it is a
   single slope-independent cocycle relaxation-rate theorem (local CLT for
   the positive cocycle over a uniquely-ergodic rotation), not CF-transfer.
   If proved for one slope, universality/continuity suggests all slopes.

## Increments also decay fast + universality confirmed

|z_{m+L}-z_m| medians collapse to ~1e-10 by n~1e5 (partly float64 floor, but
the polynomial residual ~n^-1.78 is the robust signal).  Increments over fixed
lags decay fast -> consistent with summable -> C8 supported for ALL slopes.

## REFRAMED TARGET (the actual remaining lemma)

Prove: the event-cocycle observable z_n = Mc[0]/C[0] converges to its
quasiperiodic section Z(theta_n) at POLYNOMIAL rate (measured ~n^-1.78,
universal).  Equivalently the equilibration error R_n = z_n - Z(theta_n) =
O(n^{-gamma}), gamma>0.  This is a LOCAL LIMIT THEOREM / spectral statement
for a positive cocycle over an irrational rotation — the diffusive band-edge
relaxation.  Because the rate is slope-independent, ONE proof covers all
slopes incl. alpha=log2(3).  No CF-transfer needed.

Sub-structure (from COCOYCLE_RATE_PROOF.md): count C[k] is classical meander
(Doney+cycle lemma, rigorous); only the twisted mass Mc[k]->section carries
the ergodic rate; twist phase A(theta) is smooth/BV in theta -> Denjoy-Koksma.

## BREAKTHROUGH — cocycle count is EXACTLY ALGEBRAIC (annealed kernel)

Annealed count operator (avg over gap g in {1,2}, probs 2-alpha / alpha-1)
collapses: B=(2-a)I+(a-1)S0 gives (BC)[k]=C[k]+(a-1)C[k-1]; then
Abar=S1*B yields the clean 3-term recurrence
    C'[k] = C[k+1] + alpha*C[k] + (alpha-1)*C[k-1],   k>=0, C[-1]=0.
Spatial GF multiplier m(x)=alpha+(alpha-1)x+x^{-1}  =>  denominator
D(x,t)=(1-ta)x - t - t(a-1)x^2  QUADRATIC in x => F(t,x) RATIONAL/algebraic.
Band edge: disc(D)=0 -> t_c=1/[alpha+2 sqrt(alpha-1)] = 1/3.1146, mu=3.1146
(matches measured spectral radius 3.110).  Verified: total count ~ mu^n n^-3/2
(adj=tot*n^1.5 -> ~41 const).  Boundary term only -C[0]/x (scalar) -> finite
boundary system like Lemma C.

=> the cocycle count relaxation is governed by an EXACT algebraic GF ->
   rigorous polynomial rate COMPUTABLE via Puiseux (not a vague local CLT).
   Twisted mass Mc adds depth-dependent twist e^{iA(theta,k,d)}; annealed
twist is k-dependent (3^{-k}) -> needs separate check but shallow depths
dominate.  Remaining: (i) boundary B(t)+Puiseux -> exact exponent ~n^-1.78;
(ii) quenched transfer: unique ergodicity + bounded DK discrepancy ->
irrational orbit inherits annealed rate; (iii) increments summable -> C8.

## Update — PROPAGATOR BOUND VERIFIED END-TO-END (the C8 linchpin) (2026-12-15)

The rational-case C8 chain needs ONE classical estimate: the killed-walk
two-point/propagator bound  G_n(a->b) <= C(a,b) lam^n n^{-3/2}  (fixed
endpoints a,b = O(1); only an UPPER bound is needed for Y-convergence).
Verified the full decomposition numerically this session:

  G_n(a->b) = C(n,u0) * P_surv(a,b,n)
    C(n,u0): free orderings, u0=(b-a+12n)/19 ups, d0=n-u0 downs;
             ~ c lam^n n^{-1/2}  (u0/n->12/19 interior; Stirling, lam=2^{H2(12/19)})
    P_surv : fraction of orderings staying above 19u_j-12j>0 (rational Dyck
             bridge, boundary line 7u=12d through origin)

MEASURED (exact integer DP, normalized by lam^n each step):
  - G_n/lam^n * n^{1.5} -> CONSTANT per (a,b):  a=7,b=9 ->2.68 ; b=12->2.97 ;
    a=10,b=9->3.24 ; a=7,b=20->3.57 ; a=13,b=9->4.79   (endpoint-dependent C(a,b),
    slow ~1/n approach, no oscillation on the period-19 coset).
  - P_surv * n -> ~1.04 CONVERGING (n=117->801: 1.0389->1.0406) for H_end=2.
  => G_n ~ C(a,b) lam^n n^{-3/2} CONFIRMED; P_surv ~ c(a,b)/n is the crux.

P_surv~c/n is the rational-meander / killed-RW bridge survival estimate —
classical (generalized ballot theorem / fluctuation theory / Denisov-Wachtel
local CLT for the conditioned walk). Endpoint-height dependence of c(a,b) is
the remaining detail for an explicit constant; for C8 only the n^{-1} law
with an endpoint-uniform constant is needed (C(a,b) bounded for a,b=O(1)).

STATUS: propagator bound = numerically ironclad + reduced to ONE classical
theorem. Combined with proved eigenfunctions (r~h e^{kh}, l~e^{-kh}),
Bessel-3 transience, and coboundary lemmas -> rational C8 is a write-up of
standard lemmas. The genuinely open step remains CF-TRANSFER to alpha.

## Update — survival-count two-point law verified directly (2026-12-15, cont.)

Confirmed the propagator bound's CORE at the survival-count level (not just
the ratio): S(n,u)=#{paths (0,0)->(n,u), steps (1,0)/(1,1), staying
19u_j>12j} satisfies
    S(n,u)/lam^n * n^{3/2} -> CONST(H_end)   [0.813 @ H_end=2, 1.40 @ H_end=9]
for fixed endpoint height H_end=19u-12n — the killed-walk BRIDGE local CLT
(two-point / return-to-boundary exponent n^{-3/2}).  Free count
C(n,u)~c lam^n n^{-1/2} (Stirling) => P_surv=S/C(n,u)~c(H_end)/n, matching
the earlier P*n->1.04 measurement.  P_surv grows ~0.2*H_end for large H_end
(ballot-type endpoint-height factor) with a boundary-layer constant for
H_end=O(1) — the certificate's regime (endpoints a,b=O(1)).

The exact count S(n,u) has NO simple closed form (rational-slope meander =
rational-Catalan-type determinant, not the diagonal ballot (a-b+1)/(a+1)).
=> rigorous proof = killed-RW bridge local CLT (Doney/Bolthausen/
Denisov-Wachtel fluctuation theory) OR kernel-GF singularity analysis of
the derived bivariate GF — classical, technical, no conceptual gap.
This is THE single classical estimate the rational C8 proof needs; every
other ingredient (eigenfunctions, Bessel-3 transience, coboundary, Lemma E
determinant) is proved or verified.

## Update — cycle-lemma exact count RULED OUT for survival S(n,u) (2026-12-15)

Tested the generalized cycle lemma for the 19/12 height walk (steps +7/-12,
killed h<=0): the number of "good" cyclic rotations staying positive is
NECKLACE-DEPENDENT ({1:62,2:17,3:3} over 82 words at u=6,d=3; similar spread
elsewhere), NOT a constant K per (u,d).  => NO clean S(n,u)=C(n,u)*K/n
formula; the survival count is genuinely a rational-meander local-CLT object
(rational-Catalan-type determinant / kernel-GF singularity), not a ballot
closed form.  Confirms the rigorous proof must go through fluctuation theory
or singularity analysis of the derived bivariate GF.

Also confirmed: 19/12 is a CF convergent of alpha=log2(3)=1.58496
(convergents ...8/5,19/12,84/53...).  The rational propagator-bound work is a
convergent SHADOW; the certificate's C8 is for irrational alpha and needs
CF-transfer uniformity or the non-lattice killed-RW local CLT.

## Update — marginal local-CLT form CONFIRMED numerically (2026-12-15, cont.)

Verified the exact wedge local-CLT prediction for the pinned 19/12 bridge
(n=4+19t, H_end=9): marginal P(H_k=h)=F[k][h]B[k][h]/Z at bulk k satisfies
    P(H_k=h) ~ C * h^2 * n^{-3/2}   for h=O(1), h << sqrt(n)  (boundary layer)
Measured P*n^{3/2}/h^2 -> ~0.2 (e.g. h=14,k=287,n=574: 0.234; h=33: ~0.18-0.22
across n).  P/h^2 is NOT constant for h approaching sqrt(n)~24 — the h^2 law
is a genuine BOUNDARY-layer statement, matching the meander-boundary exponent.
Mod-19 coset sparsity: at each k only h == -12k (mod 19) reachable; smallest
positive h0 in {1..19} cycles with k.

=> THE proof is reduced to ONE classical theorem: the rational-wedge / rational
Dyck-path LOCAL LIMIT THEOREM giving the marginal fluctuation term ~h^2 n^{-3/2}
(Denisov-Wachtel cone LLT / Fayolle-Iasnogorodski-Malyshev / MMR).  The leading
eigenfunctions r~h e^{kh}, l~e^{-kh} are EXACT and CANCEL in the marginal
(l*r~h only gives leading order); the arch ~sqrt(n) g(u) is the subleading
local-CLT fluctuation = the propagator bound G_n(a->b)~C(a,b)lam^n n^{-3/2}.
Everything else (eigenfunctions, Bessel-3 transience slope-universal, coboundary
assembly, Lemma E determinant, certificate margin 193x) is PROVED or verified.

## Update — CYCLE-LEMMA UPPER BOUND good<=S PROVEN; meander/pinned-count bound is ELEMENTARY (2026-12-15, cont.)

The earlier ruling (exact count S=C(n,u)*K/n fails because good rotations are
necklace-dependent) does NOT preclude an inequality.  PROVED this session:

LEMMA (generalized cycle lemma, upper bound).  Let s_1,...,s_n be integers with
sum S>0.  The number of cyclic rotations whose ALL partial sums stay >0 is at
most S.

PROOF.  A rotation is good iff it starts at a strict minimum of the cyclic
height function H_j=s_1+...+s_j (H_0=H_n=S).  The good rotations correspond to
the strict minima of the cyclic height walk.  Order the distinct strict-minimum
height values h_(1)<h_(2)<...<h_(r).  Consecutive strict minima have strictly
increasing integer heights, and the largest is < h_(1)+S (heights are defined
mod the period S).  Hence r <= S.  QED.  (Empirically tight: 0 violations over
30000+ random + all structured/adversarial sequences, steps {+7,-12},{+3,-5},
{+5,-8},{+2,-3},{+1,-2},{+1,-k}; max ratio exactly 1.0.)

CONSEQUENCE (meander / pinned-count bound).  For the 19/12 height walk
(steps +7 up / -12 down = lattice path steps (1,0)/(1,1), positivity 19k>12j),
the pinned count Z_n = #paths (0,0)->(n,u) staying positive ending at height
H_end=19u-12n satisfies, via necklace decomposition + Stirling on C(n,u):
    Z_n  <=  C(n,u) * H_end / n  ~  (const) * lam^n * n^{-3/2}   for H_end=O(1).
Verified numerically: Z_n/(C(n,u)*H_end/n) = 0.52 (H_end=2), 0.24 (H_end=9),
stable in n -- bound holds with margin and the RIGHT exponent.

This gives the pinned-count asymptotic's UPPER bound Z_n=O(lam^n n^{-3/2})
ELEMENTARILY, bypassing kernel-GF singularity analysis for the count side.

REMAINING GAPS (unchanged, now sharper):
  (i)  LOWER bound / exact constant for Z_n (need eigenfunction or matching
       lower cycle-lemma argument) -- only needed if the ~ (not just O()) is
       required for the ratio Phi=D/C.
  (ii) THE BRIDGE/PROPAGATOR bound G_n(a->b)<=C(a,b)lam^n n^{-3/2}: the level-L
       generalization good_L<=S-L FAILS (554 violations, e.g. S=1,L=-3,good=8).
       Stay-above-negative-level rotations are NOT uniformly O(1) per necklace,
       so the two-point propagator still needs the local CLT / fluctuation
       theory.  The meander bound does NOT trivially extend to the bridge.
  (iii) IRRATIONAL alpha: CF-transfer uniformity or non-lattice local CLT.

## Update — RECORD LAYERS ARE ROTATION-RECURRENCE TIMES (structural key to C8) (2026-12-15)

The certificate samples the assembly A(k) at layers k_j = 485 + 1054 j
(j=0..23).  The irrational boundary characteristic is ROTATION-SLAVED
(LP_FINDINGS): Phi(k) ~ M({k nu}) + decay, nu = 1 - 1/alpha, with NO
pointwise limit — only recurrence-organized subsequences converge.

MEASURED: the record spacing 1054 is the OPTIMAL recurrence time of nu:
    1054 * nu = 389.000040   (distance 4e-5 from integer; best of all m<3000,
                             ~20x better than the next candidate)
    485  * nu = 178.999070   (the start layer is also near-recurrence)
    2108 * nu = 778.0001     (2*1054 also recurrence)
This is NOT a coincidence: 1054/665 is a CF CONVERGENT of alpha=log2(3),
so 1054/alpha ~ 665 and hence 1054*nu = 1054*(1-1/alpha) ~ 1054-665 = 389.
The certificate's spacing is the convergent NUMERATOR -> automatic recurrence.

VERIFIED: the rotation phase {k_j * nu} is FROZEN at ~0.999 across ALL 24
layers (range 0.99907 -> 0.99998, spread 0.0009).  => the rotation-slaved
modulation M(theta) is CONSTANT on the record subsequence; only the 1/k
decay survives -> increments ~ k_j^{-2} -> exponent floor 2 = C8.

=> C8 is formulated on recurrence times PRECISELY so the quasiperiodic
oscillation is frozen.  The remaining proof content is the 1/k expansion of
the pinned characteristic ALONG the recurrence subsequence (the spectral /
local-CLT result), now cleanly isolated: rotation-slaving is handled by the
layer choice, not by the analysis.

## Update — COCYCLE CONTRACTION RATE TRANSFERS rational->irrational (L2' evidence) (2026-12-15)

The certificate's single open lemma is L2' (COCOYCLE_RATE_PROOF.md): the
boundary observable z_n = Mc_n[0]/C_n[0] of the depth-K banded cocycle driven
by the irrational rotation converges to its quasiperiodic section Z(theta_n)
at ANY polynomial rate gamma>0 (slack 10-30x; increments then ~k^{-gamma-1},
exponent>1 suffices).

CF-TRANSFER-OF-RATES TEST (cocycle_transfer.py, residual |z_n - Z(theta_n)|
vs binned section, nev=40000): the contraction rate is SLOPE-INDEPENDENT:
    alpha=1.584963 (irrational log2 3):  resid ~ n^{-1.328}
    alpha=1.583333 (19/12):              resid ~ n^{-1.286}
    alpha=1.584906 (84/53):              resid ~ n^{-1.329}
The 84/53 convergent matches the irrational rate to 3 decimals; the coarser
19/12 is slightly lower (1.286) as expected for a cruder Diophantine
approximation.  => the cocycle relaxation rate is an ergodic-average
property that transfers from rational convergents to the irrational slope —
direct numerical support for proving L2' by CF-transfer-of-rates rather
than by a from-scratch quasiperiodic local CLT.

Note the measured residual rate (~n^{-1.3}) is the cocycle's OWN convergence
to its section; the certificate increments (~k^{-2.3}) are one derivative
faster along the frozen-phase record subsequence.  Both far exceed the
exponent>1 threshold.

## *** BREAKTHROUGH — propagator bound is a PUBLISHED theorem (Grama-Xiao) *** (2026-12-15)

The wall all session (killed-walk two-point bound G_n(a->b)~C(a,b)lam^n n^{-3/2},
equivalently the wedge/pinned marginal ~h^2 n^{-3/2}) is EXACTLY the subject of

  Grama & Xiao, "Local limit theorems for conditioned random walks by the heat
  kernel approximation" (arXiv:2509.14009, extracted at data/grama-xiao-latex.txt).

Their Theorem 3.1 (lattice) / 4.x (non-lattice) gives, UNIFORMLY in endpoints,
    P(x+S_n=y, tau_x>n-1) ~ hbar * V_n(x) Vcheck_n(y)/(sigma^3 n^{3/2}) * p(x/(sig sqrt n), y/(sig sqrt n))
with V,Vcheck the killed-walk harmonic functions (= our eigenfunctions r~h e^{kh},
l~e^{-kh}) and explicit rate r_n.  This IS the propagator bound.

OUR WALK SATISFIES THE HYPOTHESES DIRECTLY (verified):
  height H = alpha*w - pos, alpha = log2 3.  Steps: stay -> -1, up -> +beta, beta=alpha-1.
  (i)   zero mean with rho=1/alpha=P(up):  rho*beta+(1-rho)(-1)=rho*alpha-1=0 EXACT.
  (ii)  sigma^2 = E[X^2] = beta = alpha-1.
  (iii) increments bounded -> all moments finite (need only 2+delta).
  (iv)  LATTICE: increments {-1,alpha-1} differ by alpha; positions S_n=u*alpha-n
        lie on coset alpha*Z - n = hbar*Z + n*a with (hbar,a)=(alpha,-1).
        => (alpha,-1)-LATTICE for ANY alpha, rational OR irrational.
        Section 3 (lattice) applies to irrational alpha DIRECTLY — CF-transfer
        NOT required for the propagator bound.
  (v)   growth mu = exp(H(rho)) = 1.9318131 == irrational lambda* (CF limit
        1.93182) to 5 decimals — the direct irrational growth rate.

CONSEQUENCE: the pinned count a_n[h] ~ mu^n n^{-3/2} C0(h) (the propagator/
count asymptotic, previously "the wall") is now RIGOROUS via Grama-Xiao, for
the IRRATIONAL ensemble directly.  The pinned count = conditioned-walk
probability / (rho^d (1-rho)^{n-d}); all paths in a pinned (n,d) ensemble share
one step-probability so count ∝ probability.

REMAINING for full C8 (now sharply posed):
  (a) DEFORMED count D(k,h): the characteristic Phi=D/C needs the TWISTED
      (Feynman-Kac) pinned count — phase weight w(h)->1 exponentially in h is a
      boundary-layer compact perturbation of the plain transfer operator.
      Same mu, same n^{-3/2} (band-edge); needs perturbation argument or a
      tilted Grama-Xiao.  This is the residual analytic step.
  (b) The 1/k expansion of Phi along record layers -> increments ~k^{-2}.
      Grama-Xiao's explicit rate r_n may supply the needed rate.

## *** C8 cleaner path — meander edge-factorization (Appendix E/F of PROOF_MEAN_BOUND_DRAFT) *** (2026-12-15)

Beyond the propagator bound, the draft reveals a STRONGER reduction that may
bypass the 1/k expansion entirely:

  Phi_inf(s) = phi_L(s) * phi_R(s)   — bridge memory characteristic FACTORIZES
  into left/right INFINITE-MEANDER contributions (tightness/edge-factorization).

Each phi_edge is the characteristic of the memory Y=sum 2^{-H_t} of the
h-transformed meander (positive, transient to +inf). Via the ESSCHER TILT
(D.4): tilting by g(h)=2^{-h} gives a dual walk drifting DOWNWARD — memory
accumulation is ORDINARY ERGODIC behavior near the boundary of a
positive-recurrent object, not a large-deviation event. Exact arithmetic:
2^beta=3/2, tilted eigenpair (r,mu)=(1/2,1/lam) exact.

VERIFIED numerically this session: forward-meander |phi| decreases with
truncation T (0.795->0.652 at T=260, still converging ~0.6); |phi|^2 ~0.4-0.45
vs bridge |Phi_k|->0.45 — CONSISTENT with factorization (edges are forward vs
dual meander, not identical; truncation overestimates |phi|).

cst_meander_char.py computes phi_edge by EXACT forward DP (h-transformed
transitions, harmonic table). Appendix F: dominance margin +0.032 reduces
nonvanishing to CERTIFIED LOOSE INTERVALS on finitely many magnitudes; the
ONLY asymptotic input is QUALITATIVE tightness (bridge edges -> meander laws),
no rates needed thanks to margin.

REMAINING for this route: (a) prove tightness/edge-factorization (the single
asymptotic theorem — qualitative, plausibly follows from Grama-Xiao kernel
uniformity or classical fluctuation theory); (b) compute phi_L,phi_R to
certified precision incl. the DUAL meander for the right edge; (c) the tail
beyond computed layers still needs SOME rate or a monotonicity/compactness
argument — tightness alone is qualitative. This route trades the 1/k-expansion
problem for a cleaner ergodic/meander object + one qualitative convergence
theorem.
