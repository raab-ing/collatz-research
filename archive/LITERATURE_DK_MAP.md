# Literature map — rotation-slaved lattice ensembles and ergodic sums theory
(compiled for the Denjoy-Koksma phase of the program)

## STRATEGIC FACTS FIRST

1. **The irrational-slope lattice path problem is OPEN and marked.** Banderier-Wallner's
   kernel-method paper (arXiv:1606.08412) solves rational slopes and cites their own
   "Lattice paths below a line of irrational slope" as *in preparation, 2016*. As of
   2026 it has never appeared. The leading specialists flagged the exact problem our
   measurements address and have not cracked it in 9+ years. Our measured obstruction
   (rotation slaving => no pointwise limit) is very likely WHY: standard singularity
   analysis assumes amplitudes converge.

2. **log2(3) already exists as a lattice-model exponent with non-existent amplitude.**
   Beaton et al. (self-avoiding walk models, nicholasbeaton.com/papers/BFGG2012.pdf):
   Mellin singularities at s_k = log2(3) - 1 + 2k*pi*i give exponent g = log2(3)
   with oscillatory corrections cos/sin(2*pi*log2 n) — "the leading amplitude does
   not in fact exist". Direct precedent for log-periodic lattice asymptotics at
   exactly our constant.

## A. ERGODIC SUMS OVER ROTATIONS (the Denjoy-Koksma machinery)

- **Dolgopyat-Sarig, "Quenched and annealed temporal limit theorems for circle
  rotations"** (math.umd.edu/~dolgop/QARot13.pdf): the distributional theory of
  sawtooth ergodic sums S_n(alpha,x). Annealed limit is Cauchy; quenched scaling
  limits exist only for measure-zero alpha. THE reference for what ergodic sums of
  our observable class actually do.
- **Dolgopyat-Sarig survey DLT6.pdf** — temporal distributional limit theorems
  framework: fix x, randomize time — exactly the right frame for subsequential
  behavior of our ensemble.
- **arXiv:1705.10550 "Diffusive behaviour of ergodic sums over rotations"** —
  variance of S_L phi along subsequences L_n for BV observables; Denjoy-Koksma
  forces boundedness along q_n so diffusion lives on other subsequences.
- **Avila-Dolgopyat-Duryev-Sarig, cylinder map paper** — geometric renormalization
  for ergodic sums of step functions; infinite staircase methods.
- **Bromberg-Ulcigrai (AIHP 2017)** — temporal CLT using continued-fraction
  renormalization and DYNAMICAL OSTROWSKI EXPANSIONS as a symbolic coding
  framework — the exact machinery transferrable to our object.
- **Beck's CLT** — quadratic irrationals are special (self-similar CF); log2(3)
  is NOT one — ergodic rather than periodic renormalization orbit.
- **Knill-Lesieutre** — Dirichlet series with almost periodic coefficients:
  natural boundary at Re(s)=0 for Taylor series sum g(na) z^n. Explains WHY
  irrational-slope generating functions resist analytic continuation — the
  singularity structure is a natural boundary, not isolated poles.
- **Carrand** — logarithmic bounds for ergodic sums of torus flows, short proof
  of DK-class results.

## B. DISCREPANCY AND CF-EXPLICIT FORMULAS (quantitative tools)

- **Brown & Shiue, "On sums of fractional parts {na+y}" (JNT 1997)** — EXPLICIT
  continued-fraction formulas for the sums C_m(alpha,gamma), with growth/fluctuation
  controlled by the nonhomogeneous CF expansion. The exact quantitative tool for
  computing what our M-observable's ergodic sums do at every scale. Contains
  Kesten's theorem: bounded remainder iff length in Z+alpha Z.
- **Setokuchi-Takashima, "Discrepancies of irrational rotations with isolated
  large partial quotients"** — DIRECTLY relevant to log2(3)'s x23 digit:
  refinements of Schoissengeier's formulas showing single large partial quotients
  cause anomalous, almost-periodic discrepancy behavior — including analysis of
  rotations by log10(a). This is the discrepancy-side signature of the CF scale
  24727 structure we measured.
- **Kesten 1966** — bounded remainder intervals iff length = {j alpha}; formalized
  reconstruction exists (erdosproblems.ai). Dupain 1977 — one-sided (restes
  majores) refinements.
- **Berthe-Reutenauer** — three-distance theorem review: the combinatorial
  structure of rotation orbit partitions — governs the local geometry of the
  lattice our M lives on.
- **Ostrowski digit sum literature** — s_N(alpha) mean values; discrepancy bounded
  by Ostrowski digit sums — the quantitative growth-rate control.

## C. QUASIPERIODIC PINNING/WETTING PHYSICS (the RG precedent)

- **Roughening and wetting review (mpikg 095.pdf)** — interfaces in Penrose-type
  quasiperiodic lattices feel a Fibonacci quasiperiodic potential; wetting in
  quasiperiodic media established as a physics problem with unusual features.
- **"Unusual wetting transitions in 2D quasicrystals" (EPL 1992)** — RG analysis:
  wetting proceeds by almost-discontinuous addition of layers whose thickness
  increases EXPONENTIALLY — log-periodic critical behavior, new universality
  class. The physics precedent for exactly the scale-cascading structure the CF
  frame predicts.
- **"Interface roughening in 2D quasicrystals" (mpikg 045.pdf)** — transfer-matrix
  formulation mapping the interface problem to quasiperiodic SCHRODINGER —
  the exact bridge our CF-transfer step needs: the same mapping exists for the
  pinned lattice ensemble, and the CF-transfer theory of quasiperiodic operators
  becomes importable.

## HOW THIS CHANGES THE PROGRAM

1. The theoretical machinery needed for the transfer step EXISTS and is mature:
   Ostrowski-coding renormalization (Bromberg-Ulcigrai), temporal limit theory
   (Dolgopyat-Sarig), explicit CF sum formulas (Brown-Shiue). What does not exist
   is its APPLICATION to lattice-path enumeration — the junction is unoccupied.
2. The lattice-combinatorics side is confirmed open-by-silence: Banderier-Wallner's
   missing companion paper is evidence the problem resisted the kernel-method
   mainstream. Our measurement of WHY (rotation slaving, no pointwise amplitude)
   is already explanatory progress they don't have.
3. The physics precedent confirms the prediction class: quasiperiodic wetting shows
   exponential layer growth (log-periodicity) — supporting the renormalization-frame
   expectation for our ensemble corrections.
4. Immediate use: Brown-Shiue explicit formulas can be tested against our measured
   M-curve ergodic sums — a concrete verification-or-refutation of the classical
   theory's applicability to our object, computable NOW.

## BROWN-SHIUE / CLASSICAL-VERIFICATION RESULTS (this session)

Verified numerically for nu = 1-1/log2(3):
1. Denjoy-Koksma boundedness: sawtooth sums at convergent denominators q_n stay
   in [-0.48, +0.30] across ALL scales to q=125743 — bounded by Var(h)=1 exactly
   as the theorem requires.
2. The x23 digit signature: max |S_N| in the post-1054 block region (N<12000)
   reaches 4.13 vs 1.27 pre-1054 — the isolated large partial quotient creates
   proportionally larger excursions, consistent with Ostrowski digit-sum control
   (Setokuchi-Takashima territory confirmed in our exact constant).
3. Digit-sum correlation with actual |S_N| positive but slow (log growth).

### THE KEY CONSTRAINT (important theoretical result of the test)

Bare ergodic averages of bounded-variation observables under rotation decay
AT BEST as 1/N — along convergent-denominator subsequences exactly, and slower
(log N / N) at generic positions. Therefore:

**The measured ensemble convergence exponent plateau (~1.5 increments-enhanced)
CANNOT be the behavior of a bare ergodic average.** If the enhancement is real,
it must arise from the ensemble's own structure — most plausibly convergence of
the finite-n renormalization operator toward its fixed point (the M-curve),
not from ergodic averaging of the boundary forcing.

This sharpens the theory target precisely: the object to build is the
renormalization fixed-point convergence theory for the pinned-walk ensemble
operator, with the rotation cocycle as its symbolic-dynamical skeleton
(Bromberg-Ulcigrai Ostrowski coding being the existing template). Classical
ergodic sums govern the modulation M; the convergence rate is a property of
the operator, and that is where CF-dependence can legitimately produce
enhanced exponents.

Alternative simpler hypothesis to keep in view: true envelope exponent is
exactly 1 for both irr and rat, and the difference is purely structural
(recurrence-organized vs uniform convergence). The noise-limited measurements
cannot yet exclude this; the theory must address both cases.
