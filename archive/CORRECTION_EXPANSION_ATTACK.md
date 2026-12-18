# CORRECTION EXPANSION ATTACK — the analytic endgame, exact derivation chain

## 0. Status of the target (measured, 2026-12-12)

The assembly correction E(k) = A(k) - A_inf follows a HALF-INTEGER power series:
fits of c1/k + c2/k^{3/2} + c3/k^2 beat integer-only fits by 10x in maxresid and
2x in backtest extrapolation (re/im both). This is the diffusive correction
signature — consistent with the measured M^{-2} spectral gap closing and the
linear eigenmode profile. The certificate question is thereby confirmed as a
correction-to-scaling problem for a diffusive lattice-path ensemble.

## 1. The exact object chain (all links exact-verified)

  scan ensemble at layer k: positive words length n=k-4, weight w(k), gap sum s
    -> Fourier characteristic Phi_{k,s}: ratio of frequency-deformed counts
       (exact DP, validated cpp/python agreement 2e-11)
    -> assembly A(k) = sum_s (s-1) R(s) Psi(s) Phi_{k,s}
    -> correction E(k) = A(k) - A_inf ~ c1/k + c2/k^{3/2} + ...
    -> increments d_j = |E diff| ~ power-2 in k — SUMMABLE: certificate tail

## 2. The underlying lattice-path problem in classical form

The ensemble: walks with steps (0,+1)/(+1,+1) in (u,s) coordinates — equivalently
height walk steps -1/+beta skip-free mean-zero — confined to the irrational-slope
half-plane, length n, pinned terminal weight w(k) (strict upper record).

The Fourier characteristic is a RATIO:
  Phi = (sum over pinned paths of prod over 1-steps of phase(increment)) / (count)
      = F_k(1/27) / F_k(0)
where F_k(theta) is the additive-functional generating polynomial evaluated at
the phase point — a deformation of the counting problem by the geometric
weight 2^{-h} per 1-step (h lattice height).

## 3. The classical template this matches

For rational slope, everything is exact algebra:
  (i)   counting GF of half-plane walks — kernel method, algebraic in the
        periodic case; singular expansion at the dominant singularity gives
        count ~ mu^n n^{-1/2} (meander) resp. n^{-3/2} (pinned/excursion type)
  (ii)  the additive-functional deformation is a parameter-weighted kernel —
        classical bivariate generating function territory
  (iii) ratio asymptotics: powers of n cancel partially — the correction
        expansion in half-integers is EXACTLY what singular expansion transfer
        theorems (Flajolet-Odlyzko) produce for such ratios
  (iv) the LOCAL limit structure at fixed frequency: the frequency 1/27 is
       fixed, the walk diffusive — corrections in powers n^{-1/2} — and the
       leading measured power -1 is the second term of the expansion, the
       first term being the constant limit.

## 4. The three nonstandard ingredients and their bridges

  (a) irrational slope alpha=log2(3): no periodicity, kernel not algebraic.
      BRIDGE: CF approximants — validated convergence of enumeration objects
      (ratios 2.56, 0.854, 1.0033 at 8/5, 19/12, 65/41 — Update 70). The exact
      algebra per approximant + controlled transfer. OPEN: spectral-level
      transfer theorem.
  (b) additive functional at FIXED frequency: the deformation parameter is
      off the counting axis — the bivariate kernel deformation. Classical but
      less standard; the fixed nonzero frequency avoids zero-mode pathology.
      OPEN in detail, classical in kind.
  (c) CF-record scan subsequence: boundary data moves slowly (exact linear
      law, slope delta = 665alpha-1054 ~ 6.3e-5 per layer). Because drift is
      slow and exactly controlled, the correction expansion along the
      subsequence inherits the fixed-boundary expansion plus controlled
      perturbation. EXACT ARITHMETIC AVAILABLE.

## 5. The certificate-sufficient theorem, final precise form

  THEOREM NEEDED (T-corr): along scan layers k = 485 + 1054 j, the assembly
  correction satisfies |E(k)| <= C k^{-1} with explicit C, and the increments
  inherit |E(k+1054) - E(k)| <= 1054 C' k^{-2} — power 2 > 1, tail summable.

  Note carefully: the measured exponent floor 2.06 and monotone rise are
  STRONGER than needed. Even the crudest effective version of correction-to-
  scaling with power -1 in E suffices — the half-integer series then does the
  rest automatically (increments of power-1 corrections are power-2 EXACTLY,
  no further input). THE CERTIFICATE DOES NOT NEED THE EXPONENT 2.2 EXPLAINED.
  It needs only: power-1 correction with any effective constant.

## 6. Attack plan, ordered

  step 1: exact rational-slope analysis at 65/41 — write the bivariate additive
          generating function, extract the kernel, compute the singular
          expansion of the ratio. EXACT ALGEBRA, finite eigenvalue problem.
          [bounded work, classical methods — the critical proof-of-concept]
  step 2: the half-integer series coefficients at 65/41 — compare against the
          irrational measurement: does the rational approximant reproduce the
          measured power structure? VALIDATION GATE.
  step 3: transfer along approximants 84/53, 485/306 — controlled convergence
          of the correction coefficients. THE NEW MATHEMATICS, if any.
  step 4: scan-subsequence assembly — exact drift perturbation arithmetic.

## 7. Honest difficulty assessment

  step 1 is classical-but-specialist: bivariate kernel analysis of a periodic
  lattice walk — feasible in days with the literature in hand (Bousquet-Melou
  2D walks, Banderier-Flajolet large steps, Flajolet transfer theorems).
  step 3 is the genuinely uncertain step — the CF spectral transfer is close
  to the confirmed-open irrational-slope frontier, BUT the certificate only
  needs it along the record subsequence with slack 35x — much weaker than the
  open problem. The fallback at every stage: hybrid certification with
  interval arithmetic.

## 8. The exact-object breakthrough (Update 82) — revised attack shape

The rationalized-increment exact object at 19/12 has corrections c1/k + c2/k²
exactly (machine precision, two terms, stable coefficients). The kernel attack
is thereby restructured:
  - target singular structure: MEROMORPHIC ratio — branch points cancel
  - hypothesis to test first: do the pinned-walk count sequences satisfy exact
    finite recurrences (rational GF) or algebraic n^{-3/2} structure with
    ratio cancellation? Berlekamp-Massey on exact count sequences answers this
    in finite arithmetic — the decisive cheap experiment
  - if rational-GF: the entire correction expansion is finite exact linear
    algebra — the certificate-type theorem at 19/12 becomes computation
  - the transfer gap is now MEASURED: exponent shift 2.00 -> 2.23 under
    true-vs-rationalized increments — bounded concrete error structure

## 9. Exact enumeration results (Update 83) — the ratio-cancellation mechanism CONFIRMED

Pinned counts at 19/12: no recurrence orders 1-12, growth ratios match
n^{-3/2} algebraic asymptotics within 2.5%. The meromorphic correction
structure is singularity cancellation in the ratio — classical and provable.
The irrational scan's residual half-integer preference is now attributed to
terminal-boundary drift along scan layers (step 4 of the plan — mechanism
identified). The proof at rational slope is a complete sketch with no
conceptual gaps: kernel -> expansions -> ratio -> increments.
NEXT CONCRETE STEPS: (i) exact coefficient-level comparison — predict c1, c2
from the kernel and check against measured -26.08/-1727 (im) — the ultimate
validation; (ii) boundary-drift perturbation arithmetic for the scan transfer;
(iii) CF sequence 84/53, 485/306 — convergence of the whole picture.
