# RELAXATION-TAIL ANALYSIS — correction-term structure of the assembly increments
## (corrected replacement for the withdrawn log-concavity analysis)

## 1. The exact object

A(k) = A_inf + E(k), assembly modulus along scan layers, E the correction.
Certificate increments: d_j = |E(k_{j+1}) - E(k_j)|.
Measured: E(k) ~ C/k (power-1 fit, maxresid 5.7e-06 — cst-convergence-evidence),
hence increments ~ C*1054/k^2 — power 2 in length. MEASURED FLOOR 2.06 confirmed.

## 2. What the measured exponent pattern says

local exponents q_j: 2.43, 2.13, 2.08, 2.06, 2.062(min) then strictly rising
2.068 -> 2.219 over the final 9 intervals. Structure reading:
  - early transient: fast-decaying subleading corrections inflate the exponent
  - the floor ~2.06: the true leading correction term emerges (power ~2, i.e.
    power-1 convergence of A plus differencing)
  - the late rise: either (a) leading-coefficient cancellation structure,
    (b) approach to a plateau ~2.2-2.3, or (c) genuinely accelerating decay.
    The extended scan (k to 24727) discriminates: plateau vs continued rise.

## 3. Why correction-to-scaling theory is the classical anchor

The increments are correction terms of pinned lattice-path ensemble
characteristics. Analytic combinatorics computes asymptotic expansions of
lattice-path counts in powers of k^{-1/2} ROUTINELY (kernel method + singularity
analysis). The relaxation-diffusive modes measured in this program (linear
depth profile, gap closing as M^-2) are exactly the diffusive correction
spectrum. The certificate question in classical language:

  the first nonvanishing correction coefficient of the frequency-1/27 additive
  Fourier characteristic, along CF-record pinned layers, has power <-1 in the
  increment (equivalently power <0 in A after differencing beyond power -1 hmm
  — precisely: increment power measured -2.06, need <-1).

Nonstandard ingredients needing care: (i) additive FUNCTIONALS not counts —
the kernel method treats weights through generating-function deformation,
classical but less standard; (ii) irrational slope — bridged by the validated
CF approximant sequence (Update 70); (iii) fixed nonzero frequency 1/27 —
the frequency is FIXED, not scaling with length, so no zero-mode pathology.

## 4. The certificate-sufficient propagation statements, ranked

  (p1) monotone local exponents eventually — measured 9/9 final intervals;
       propagates any floor forward. Strongest shape, least classical support.
  (p2) exponent floor: q_j >= q* > 1 eventually with effective onset —
       measured floor 2.06; this is what the certificate actually consumes.
  (p3) direct asymptotic bound: first nonvanishing correction coefficient of
       power < -1 — the classical analytic-combinatorics form; implies (p2)
       with explicit constants; the REAL target.
  (p4) CF-bridge transfer: exact correction asymptotics at rational slopes
       19/12, 65/41, 84/53, ... with controlled convergence — validated frame.

## 5. Honest assessment

(p3) is the right target and it is mainstream analytic combinatorics EXTENDED
by three nonstandard-but-bridged ingredients. The measured evidence strongly
suggests the coefficient structure is benign (power -2.06, monotone-ish,
25x margin). The proof work is a careful singularity analysis of the additive
generating function — days-to-weeks of specialist work, or a direct question
to the enumeration community.

## 6. Coefficient-level mode structure (Update 80 addition)

The correction is a single universal mode: c1(s) exactly linear in gap sum
(slopes +2.88/-4.46, small residuals). For the analytic attack this means the
correction-to-scaling expansion is ONE mode's half-integer series — not a
multi-mode mixture — simplifying the target singular expansion considerably.
The exponent acceleration at small s is the remaining unexplained feature:
candidate mechanisms (a) half-integer mixing c1/k + c2/k^{3/2} with sign
structure, (b) discrete-spectral component emerging at long lengths. The
acceleration HELPS the certificate either way (floor is what matters).
