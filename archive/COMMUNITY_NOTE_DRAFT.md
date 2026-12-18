# Memory Saturation in Positive Collatz Coefficient Words:
## an exact-combinatorial problem about additive functionals of admissible words

TECHNICAL NOTE — draft for communication with researchers working on
admissible-word enumeration (Terras/Winkler/Hikawa lineage)
STATUS: working draft, not for distribution without review

---

## 1. The objects

Positive binary words: length n, weight d, with 3^w > 2^p at every prefix
position p of weight w (equivalently prefix length p smaller than alpha*w,
alpha = log2 3). These are the admissible/positive words of the Terras
stopping-time formalism, counted by A076227/A100982 and the sharp binomial
sandwich of Winkler (2026).

The MEMORY functional: additive over 1-positions, geometric in lattice height:

  Y(word) = sum over 1-positions (p, running weight w) of 2^{p-1}/3^{w-1}
          = sum of 2^{-h} over 1-positions,  h = alpha*(w-1) - (p-1)

It arises as the exact error functional in resonance assemblies for
coefficient stopping times (motivation available, but the problem is
self-contained).

## 2. The phenomenon (exact-validated computation)

Over positive words pinned at exact (n,d) on strict upper record layers —
n+4 = k scanning the CF semiconvergents of log2/log3 — mean memory SATURATES:
increments contract as a power law in length, exponent measured ~2.2 across
24 layers up to n ~ 4700, stable and monotone. The contraction is progressive
exact cancellation between two stabilizing gross fluxes (drift vs new-position
accrual), measured tightening 11.8% -> 3.5% -> 1.8% net/gross per octave-ish.

CONTRAST: on the classical objects (length m_r = floor(r*alpha), weight r —
lower-boundary pinning), mean memory GROWS ~1.5*sqrt(r): no saturation.
The saturation is specific to upper-record terminal pinning. Exact-validated
mechanism: mean memory decreases monotonically in terminal clearance height
at fixed length.

## 3. Exact algebraic structure available

- Cocycle: Y(uv) = Y(u) + 2^{-H(u)} Y(v), H(u) = alpha*W_u - |u| (pathwise exact)
- Exact forward-backward decomposition of pinned-ensemble memory totals
  (finite exact sums, no approximation)
- Lattice coset structure: heights at position p on a coset of alpha*Z,
  spacing alpha > 1 — at most one lattice point per unit strip
- The scan layers ARE the semiconvergents: k = 485 + j*1054 (j up to 22),
  intermediate semiconvergents of partial quotient 23 in
  log2/log3 = [0,1,1,1,2,2,3,1,5,2,23,...]


## 3.5 The exact operator form (new — the heart of the matter)

The memory/certificate problem reduces exactly to lattice-walk enumeration:

THEOREM (exact, verified): completion counts depend only on relative heights,
B(p,w;n,d) = G(alpha w - p, n - p, alpha d - n), and G satisfies the exact
first-step recursion
  G(h,r) = [h-1>0] G(h-1,r-1) + G(h+beta,r-1),   beta = log2(3/2)
so height-distribution evolution is iteration of the exact linear operator
  (T g)(h) = [h-1>0] g(h-1) + g(h+beta)
— a MEAN-ZERO skip-free lattice walk (rho*beta - (1-rho) = rho*alpha - 1 = 0
exactly at density rho = 1/alpha), killed at the strip boundary h in (0,1),
on the lattice coset Z + beta Z with beta irrational.

THE CERTIFICATE QUESTION IN ONE SENTENCE:
  what is the equilibration rate (leading nontrivial eigenvalue) of this
  operator — equivalently, the relaxation spectrum of a mean-zero skip-free
  lattice walk with irrational step ratio killed at a unit strip?

Measured value: exponent 2.2 in remaining length (needed for the application:
anything > 1 — enormous slack). The measured relaxation mode is exactly
separable: dep(r,n) = psi(r) chi(n), uniform contraction ratio 5.35 per
scan interval across ALL depths r = 1..144 — a clean single-mode fingerprint.

The count-operator spectral radius reproduces the known entropy growth
(~1.88 windowed vs 2^H2(rho) = 1.9318 bulk) — the frame is validated against
literature enumeration constants.


## 3.6 The 2D lattice-path formulation (native enumeration language)

In (u,s) integer coordinates (weight, position) the problem is exactly:

lattice paths on the ordinary 2D integer lattice Z^2, step set {(0,1),(1,1)},
confined to the irrational-slope half-plane alpha u - s > 0 (alpha = log2 3),
with boundary data (terminal heights) moving along the continued-fraction
semiconvergents of log 2/log 3 — the strict upper records.

The additive functional (memory) is the exact geometric weight 2^{-h} summed
over 1-steps, h the height above the boundary. The certificate application
needs: equilibration/relaxation rate exponent > 1 in length — measured 2.2,
with the relaxation separable and mode shape classical (linear depth profile).

This is the irrational-slope lattice-path enumeration problem in native form,
refined by: (i) exact arithmetic along CF records only — not the general
irrational case; (ii) an additive-functional (not counting) question;
(iii) enormous slack in the required exponent.


## 3.7 The sharp certificate question: monotone local exponents (corrected form)

The certificate application reduces to a single shape property of an exact
enumeration sequence. Along scan layers k_j = 485 + 1054 j, let A(k_j) be the
resonance assembly modulus — an explicit finite linear combination of
fixed-frequency Fourier characteristics of the pinned positive-word ensembles.
The increments d_j = |A(k_{j+1}) - A(k_j)| are measured strictly decreasing at
all 14 computed intervals, and the LOCAL EXPONENTS

  q_j = log(d_j / d_{j+1}) / log(k_{j+1} / k_j)

are measured: floor value 2.062 across the entire range, and STRICTLY INCREASING
over the final 18 consecutive intervals — from 2.062 at k ~ 5755 up to 2.674
at k ~ 23673 (computation extended to k = 24727, machine-precision cross-validated,
increments 9 orders of magnitude above the floating-point noise floor). The
decay is measurably accelerating relative to any fixed power; complex increment
directions are coherent (single dominant real relaxation structure).

WHY THIS IS THE RIGHT SHAPE STATEMENT: power-law-type sequences are log-convex
(ratios d_{j+1}/d_j increase toward 1 — measured true at 12/12 comparisons),
so log-concavity machinery does not apply. But a monotone-nondecreasing local
exponent propagates: future decay is at least power q* in length for any
certified floor q*, and the tail sum over the arithmetic-progression scan
lengths is then bounded by an explicit power series constant. With measured
floor q* = 2.06 the tail beyond k = 24727 is ~1.4 x 10^-3 against a certificate
slack of 4.9 x 10^-2 — margin ~35x — and the monotone increase means the true
margin grows with length.

THE CERTIFICATE LEMMA, sharp form:
  the local exponents q_j are eventually monotone nondecreasing
  (equivalently: increments eventually decay faster than any fixed power
  already attained — a convexity/regularity property of the relaxation tail).

This is a regularity statement about the correction terms of additive-functional
Fourier characteristics along exact lattice-path enumeration sequences — the
correction-term structure of pinned lattice-path ensembles, in exact arithmetic,
along continued-fraction records.


## 3.8 The exact rational shadow (new — a complete proof skeleton in finite algebra)

At the CF approximant 19/12 the problem has an exact periodic shadow: constraint
19w - 12pos > 0 (exact integer arithmetic), increments rationalized to pure
height functions. MEASURED in exact computation: corrections c1/n + c2/n^2 at
machine precision (two terms), increment exponent exactly 2.00 flat, growth rate
the mean-zero entropy channel 2^{19 H2(12/19)} to 0.04%, pinned-count power
n^{-3/2} to 0.01%. The meromorphic correction structure is singularity
cancellation in the ratio — the half-integer counting expansions cancel,
leaving integer powers.

A complete proof skeleton exists (five steps, four classical-or-trivial). The
single nonstandard step: the additive frequency deformation is geometrically
concentrated in a bounded-height boundary layer — a finite-rank-type
perturbation of the kernel singular expansion. Everything else is
Banderier-Flajolet / Bousquet-Melou / transfer-theorem machinery.

THE ASK, sharpest form: execute or correct the singular-perturbation step —
or tell us it is already in the literature. The CF transfer to the irrational
certificate (our application) is our problem, not yours; what we need is the
periodic kernel analysis done right.

---

## 4. The questions

Q1 (certificate-critical, sharp form): are the local exponents q_j of the
assembly increments eventually monotone nondecreasing along semiconvergent
layers? Measured: floor 2.062 everywhere, strictly increasing over the final
18 computed intervals (k up to 24727, exponent reaching 2.674). Monotonicity propagates the certified
power-2 tail bound forward — the certificate closes with explicit constants.
(Equivalent-in-practice form: increment contraction exceeds power 1 in
length — measured exponent ~2.2, never drops below 2.06.)

Q2 (structural): the cancellation — exact identity relating completion-weighted
prefix memory to cocycle-weighted suffix memory. Conjectured: the residual
contracts exactly, controlled by the low-strip coset fine structure.

Q3 (operator analysis): does kernel-method/generating-function machinery for
large-step lattice walks extend to irrational step ratios on lattice cosets?
The walk is mean-zero skip-free — the classical form — but the lattice is
dense-ish (Z + beta Z, beta irrational). Is the equilibration spectrum
accessible to exact enumeration techniques?

Q4 (novel territory): the joint distribution of memory and positivity is
NONUNIFORM (positive words carry proportionally less memory, ratio 0.28-0.54
decreasing in n). Nothing in the literature touches additive functionals of
admissible words — is there existing machinery we have missed?

## 5. What we can offer

- Fully validated exact big-integer enumeration machinery (forward/backward DP,
  positional memory anatomy, frozen across lengths)
- Complete measured anatomy: universal frozen height kernel, strip-forcing
  unification, edge freezing, cancellation arithmetic
- End-to-end numerical validation of the Winkler sandwich (exact matches at
  r = 2, 7, 12 — the record indices)
- The motivating application: this is the sole remaining lemma for a
  scan-only certificate of the coefficient stopping-time conjecture

## 6. References

Terras (1976); Winkler arXiv:2609.22303v4; Hikawa; Hikawa-Nakanishi;
Zenodo prefactor deposit (2026); Hancl-Turek.


## Update — CF transfer experimentally supported, three convergents + endpoint (2026-12-13)

The exact rationalized object has now been constructed and scanned at THREE
convergents spanning a 55x period range — 19/12, 84/53, 1054/665 — with the
irrational scan itself as the endpoint. The exponent-2 structure with
integer-power corrections is identical at all three periods (exponents flat
at 2.003-2.004, integer powers preferred 13-15x over half-integers), and the
correction coefficients converge MONOTONICALLY along the convergent sequence
and continue through the irrational endpoint:

                 re-limit   im-limit   re-c1    im-c1
  19/12          -0.01978   +0.12029   -4.731   +7.042
  84/53          -0.01834   +0.11810   -4.502   +6.984
  1054/665       -0.01791   +0.11756   -4.446   +6.971
  irrational     -0.01636   +0.11758   (scan final layer, direct)

The imaginary parts already agree at the 4th decimal. Extended-length scans in
double-double compensated arithmetic (the reference implementation, after
resolving a noise-amplification artifact that affects ALL double-precision
implementations of the DP at long lengths) confirm the structure is exact:
increments monotone at every interval (2341/2341 and 92/92), exponents flat
2.00 to length ~100000, |A| gap to the irrational value closing by ~16x per
convergent step, and the two-term correction fits machine-precision stable
(rms 6e-13) across all windows. Even the raw Fourier characteristics — not
just the assembly — converge monotonically across convergents. The
specialist ask is unchanged.


## 7. Positioning against the late-2026 landscape (added 2026-12-13)

Independent late-2026 work has converged onto the same structural core this
note is built on, which we take as validation of the reduction:

- Zenodo 10.5281/zenodo.22022716 (Aug 2026): the first-crossing obstruction
  as a Birkhoff sum for irrational rotation by log2 3, controlled at CF
  convergent denominators via Denjoy-Koksma — the same rotation/CF skeleton,
  approached from number theory. Delivers finite exclusion (q >= 7.2e10).
- SSRN 10.2139/ssrn.7745408 (Nov 2026): unconditional descent for first-
  crossing words with <= 81 maximal odd-runs — real partial progress on
  Terras's conjecture via linear forms in logarithms.
- Hikawa (Dec 2026): exhaustive finite verification of crossing layers,
  CF-driven candidate bounds; two-window infinite-stopping-time work with
  Lean-4 verified covers (Zenodo 10.5281/zenodo.24758732, Dec 2026).

WHAT DISTINGUISHES THIS PROGRAM: (i) the object is a closing mechanism, not
a finite exclusion — a certified assembly whose increments are measured
power-2-contracting, with the certificate frame complete modulo the single
shape conjecture C8; (ii) the continued fractions enter as a CONTINUITY
PRINCIPLE (rational convergent ensembles converging to the irrational one),
not only as Diophantine bounds — measured, three convergents plus endpoint;
(iii) the additive-functional Fourier formulation has no counterpart in the
cited work. WHAT WE LACK RELATIVE TO THAT WORK: unconditional partial
theorems (our results are all-or-nothing conditional) and formal verification
culture. We regard the approaches as complementary: their finite-exclusion
machinery constrains the counterexample search space from below; the
certificate, if C8 and the transfer close, eliminates it entirely.

NOTE ADDED: a claimed proof of the full conjecture exists on aiXiv
(2611.01542, Nov 2026) with no independent check recorded as of this writing.
