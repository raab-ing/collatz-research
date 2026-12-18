# The ensemble operator — analytic mechanism of rotation-slaving
(extracted from dd_dense_scan3.py, the exact scan recursion)

## The operator

State at length n: per lane w (memory weight), triple (count, real, imag) —
walk count and summed complex weights. Recursion n -> n+1, for lanes w >= mw(n)
where mw(n) = floor(n/alpha)+1, alpha = log2(3):

1. STAY branch: lane w feeds lane w — count and complex mass pass through.
2. INCREMENT branch: lane w feeds lane w+1 — count passes, but complex weight
   rotated by angle
       angle(n, w) = -2pi * 2^(n - alpha*w) / 27.
3. Lanes below the moving boundary mw(n) are dead — no feeding.
4. Output observable: z(n, w) = (real + i*imag)/count per lane.

## The rotation enters at the boundary lane — exact mechanism

At the boundary lane w = mw(n), write w = n/alpha + (1 - {n/alpha}) exactly.
The increment exponent at the boundary is then

    n - alpha*w = n - alpha*floor(n/alpha) - alpha = -alpha*(1 - {n/alpha}),

i.e. **the rotation angle of the complex weight at the boundary lane is exactly
    angle(n) = -(2pi/27) * 2^(-alpha*(1-{n/alpha})),
a periodic function of the rotation phase {n/alpha} alone.**

The interior lanes w = mw(n)+k have exponents shifted by -alpha*k, i.e. angles
geometrically smaller — the same phase-dependent forcing, contracted by 3^-k.
This explains the measured lane structure: interior lanes oscillate with
COMPARABLE OR LARGER amplitude (they integrate more phase-history) but the
forcing spectrum is geometrically contracting in depth — the operator's
depth-contraction, the spectral signature of the ensemble.

## Why rotation-slaving is therefore structural, not incidental

The boundary advancement times are the Beatty sequence of 1/alpha — Sturmian.
The forcing experienced by the ensemble at length n depends on n only through
the rotation phase {n/alpha} (equivalently theta(n) = n*nu mod 1, nu = 1-1/alpha,
the Rayleigh-complementary Beatty frequency). The ensemble state is therefore a
quasiperiodically-forced shear system on the lane lattice:

    state(n+1) = T(theta(n)) state(n),   theta(n) = n*nu mod 1,

with T(theta) a phase-parametrized transfer operator — explicit, infinite but
depth-contracting. The asymptotic invariant object is a section over the
rotation: the measured M-curve. Its discontinuities sit at the orbit points
where the boundary-advancement events occur — explaining the measured jumps
at k*nu mod 1 exactly.

## The research question, precisely

The convergence rate of the ensemble = the convergence rate of the skew-product
orbit toward the invariant section M. For quasiperiodically-forced monotone
contracting systems this is the theory of rotation-cocycle attractors: the
CF of nu enters through the recurrence properties of the forcing orbit —
exactly the Ostrowski/denominator structure. Rational shadows correspond to
PERIODIC forcing (finite orbit): uniform exponential-in-scale convergence with
integer exponents. Irrational forcing: the invariant section is nonsmooth
(strange nonchaotic-attractor-like object — the measured jumps), convergence
is recurrence-organized, and the rate question is the open problem.

This is now a precise mathematical object — quasiperiodically forced shear /
projective cocycle over irrational rotation — with an extensive literature
(Herman, Yoccoz, Avila schools on SL(2,R) cocycles; the monotone-map analogues
are the correct frame here).

## Immediate consequences for the proof program

1. The modulation function M IS the invariant section — measured object,
   now mechanistically explained. Its jumps at orbit points follow from the
   boundary-advancement discontinuities of the forcing.
2. The convergence-rate question = rate of approach to the invariant section.
   NOT a bare ergodic average — consistent with the Brown-Shiue constraint:
   enhanced exponents are legitimate here because section-convergence is a
   contraction property, not a discrepancy property.
3. The CF-transfer step becomes: analyze section-convergence of the forced
   shear as the forcing frequency varies through the CF convergents of nu.
   Rational shadows = finite-section analogues; the convergent ladder is a
   sequence of periodic approximants to the quasiperiodic system — EXACTLY
   the renormalization frame, now with an explicit operator meaning.

## REDUCED-MODEL VALIDATION (this session) — operator confirmed exact

Independent reimplementation of the documented operator (reduced_op_test.py)
matches the trusted DD-validated scan to MACHINE PRECISION at small positions:
diff 1.4e-15 at pos 50, 2.9e-15 at pos 100. The operator formulation is correct.

Depth-cutoff scaling (fixed lane-truncation K, boundary-lane error vs trusted):

| K  | pos 2000 | pos 5000 | pos 10000 |
|----|----------|----------|-----------|
| 24 | 1.3e-01  | 3.8e-01  | 5.2e-01   |
| 48 | 3.5e-04  | 3.0e-02  | 1.1e-01   |
| 96 | 3.8e-14  | 1.4e-06  | 1.1e-03   |

Machine precision requires K ~ 2*sqrt(n): the memory-weight count distribution
spreads DIFFUSIVELY. Consequences:

1. **No finite-dimensional reduction of the full ensemble exists** — the count
   distribution is genuinely infinite-dimensional (diffusive bulk).
2. **BUT the rotation-forcing is boundary-concentrated**: rotation angles contract
   as 3^-k in lane depth k. The phase-sensitive boundary layer is O(1) lanes wide.
3. The mechanistic picture is therefore two-scale: a diffusive bulk count
   distribution (rotation-independent — counts never see the angles) slaved to
   the moving Beatty boundary, plus a thin phase-sensitive boundary layer where
   the complex ratios live. The modulation M is the boundary layer's response
   to the rotation-phased forcing; the bulk provides the ensemble averaging.

This two-scale structure is the correct skeleton for the convergence-rate
theory: the convergence of the ensemble = convergence of the bulk profile
(heat-equation-like, algebraic rates) coupled to the boundary-layer phase
response (rotation-cocycle). The CF enters through the boundary motion;
the diffusion enters through the bulk. Their interaction is where the
exponent structure — integer for rationals, possibly enhanced for the
irrational — must be derived.

## BULK COUNT DYNAMICS — pulled-front identification (this session)

The count distribution c(n,w) — rotation-independent, same DP for all slopes —
is a branching random walk (binary branching: stay/increment) killed below the
moving Beatty boundary. Measured structure (bulk_ts_scan.py, validated across
float64/longdouble and band widths):

1. **Fast regime, n < ~100k**: profile converges toward a quasi-stationary
   traveling wave — mean offset → 3.066 lanes, width → 2.63 lanes — at rate
   EXACTLY 1/n (octave-increment ratios 1.96-1.99). The frozen wave tail is
   geometric with ratio r ~ 0.645 uniform in depth.
2. **Escape regime, n > ~110k**: the wave destabilizes — tail ratio rises
   monotonically toward 1 (0.706 at 120k ... 0.793 at 300k, uniform across
   offsets 8-120), mean offset and width accelerate upward (mean offset 7.3,
   width 7.0 at 1M). Octave increments in the deep regime grow with ratio
   approaching ~1.4 (consistent with sqrt-law growth, not yet stationary).
3. **The escape is structurally real** (float64 = longdouble to all digits)
   and IDENTICAL for irrational and rational slopes to 3+ digits in every
   measured quantity — the bulk is universal; slope arithmetic enters only
   through the boundary-motion phase modulation.
4. **Bulk phase modulation**: mean offset oscillates 0.71 lanes peak-to-peak
   as a function of {n/α} — a sawtooth relaxation curve (rises between
   boundary jumps), with fine jumps locked to the reflected rotation orbit
   {−kν} — same rotation-locking as the z-modulation, opposite phase variable.
5. **PULLED-FRONT SIGNATURE**: a cutoff at offset 256 — where the geometric
   tail mass is ~1e-26, thirty standard deviations out — completely suppresses
   the widening (mean offset at 300k: 3.42 vs 5.19 uncut). Extreme sensitivity
   to leading-edge cutoffs is the defining property of pulled fronts
   (Brunet–Derrida cutoff theory): the front dynamics is driven by the
   exponentially-small leading edge, not by the bulk mass.

Consequences: the ensemble convergence problem IS pulled-front relaxation
theory (Ebert–van Saarloos: universal algebraic relaxation, no exponential
rate). The measured fast-regime 1/n convergence matches pulled-front
relaxation laws. The far-cutoff sensitivity explains the K-scaling truncation
failures of the reduced model. The count bulk, the complex boundary layer,
and the rotation modulation are now three separately-characterized objects;
the remaining synthesis is the coupling of rotation into the front.

## CUTOFF EXPERIMENT VERDICT (session conclusion)

Decisive measurements, irrational and rational identical throughout:

- band-256 fixed cutoff: wave frozen at mean offset 3.067, width 2.63 —
   EXACTLY the quasi-stationary values — all the way to n=1M. Same for
   bands 96/192/384 at 300k.
- sqrt-band (effectively cutoff ~1500 lanes deep where float64 underflows):
   escapes to mean offset 7.35 at 1M.
- Noise injection at 1e-15 (10x natural rounding): zero effect — the dynamics
   is not chaos/noise amplification; tail arithmetic is positive-addition-only,
   accurate in relative terms.

Interpretation: the escape/widening is REAL dynamics of the exact system but
it is driven entirely by the exponentially-small leading edge (mass ~1e-50
and below) — the defining property of a pulled front. Any finite lane cutoff,
however distant, completely stabilizes the quasi-stationary wave because the
leading-edge population that drives the escape is removed. The ensemble count
dynamics is therefore a pulled front in the Brunet–Derrida universality class,
and the deep-time widening law of the exact system is cutoff-controlled and
effectively unmeasurable by direct simulation — a second measurement ceiling,
this time structural to the object itself.

For the main program the secure bulk results are:
1. The quasi-stationary count wave: mean offset 3.067 lanes, width 2.63 lanes,
   geometric tail ratio r ~ 0.645 — exact object, both slopes identical.
2. Convergence toward it at rate exactly 1/n in the fast regime — matching
   the rational z-envelope exponent, supporting the decomposition theory
   (z-convergence baseline set by count-wave relaxation).
3. The bulk is UNIVERSAL — irrational and rational identical in everything —
   all slope-arithmetic structure lives in the complex-weight boundary layer,
   not the counts. The transfer question is thereby further localized:
   it concerns only the rotation response of the phase-carrying weights.
