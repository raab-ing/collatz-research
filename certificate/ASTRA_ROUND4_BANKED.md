# Round-4 review — verified synthesis (2026-12-21)

GPT-6.3 Astra round 4 (uniform rational-meander asymptotics, twist perturbation,
smooth subset sums). Every load-bearing claim verified numerically BEFORE banking,
per protocol. Verification scripts: `certificate/verify_unmarked.py`,
`archive/scratch/verify_marked*.py`, `archive/scratch/verify_pinned38*.py`, `certificate/verify_factor.py`,
`certificate/verify_renewal_bounds.py`.

## VERDICT: the strongest round yet. The route is structurally sound; the
## certificate now reduces to ONE precise analytic target, sharper than ever before.

---

## 1. Verified exactly / numerically-decisive

### (a) The Wiener-Hopf decomposition of the killed kernel — EXACT (15/15)
For the integer mean-zero walk {+2,-1} w.p. (1/3,2/3), killed weakly below 0:

    K_n(x,y) = sum_{i+j=n} sum_a U^-_i(a) U^+_j(y-x+a)

with U^± the space-time renewal measures of strict-descending / weak-ascending
ladder epochs — verified to exact rational arithmetic on all 15 test cases
(n=1..5, x,y in {0,1,2}). The fluctuation factorization is REAL and exact.
(certificate/verify_unmarked.py)

### (b) The pinned asymptotic factorization eq(38) — VERIFIED to 5 decimals
The leading coefficient matrix a0(x,y) = lim K_n(x,y) n^{3/2} is rank-1
separable: a0(x,y)a0(x',y')/[a0(x,y')a0(x',y)] = 1.00000 on all 7 tested
combinations. The endpoint profiles extracted:
  V^-(x) proportional to x+1 EXACTLY (the walk is skip-free downward —
  the descending renewal function is linear, as theory requires)
  V^+(y) nonlinear (upward jumps skip levels): 1, 1.5, 2.25, 2.875, 3.5625...
(certificate/verify_factor.py)

### (c) NO half-integer powers — the true expansion is integer-power (KEY)
On each accessible lattice class, K_n n^{3/2} = a0 + a1/n + a2/n^2 + ... fits
with rms 1e-9 (n=200..402), while the half-power fit a0+ah/sqrt(n) is 50-100x
worse. The oscillatory half-power corrections are exactly the root-of-unity
(co-dominant singularity) artifacts — they vanish on each accessible
sublattice. This confirms the structural premise behind BOTH GPT's lattice
correction AND our record-locking: on the lattice classes the certificate
samples, the expansion is clean integer-power to all observed orders.

### (d) Renewal bounds — consistent
V^-(x) truncated at t=16: 0.87, 1.58, 2.18, ... — linear growth confirmed,
crude uniform bound (t+1)/eps^2 satisfied with wide margin. Not load-bearing
in its crude form but directionally correct.

### (e) The kernel-singularity correction — confirmed correct (we already knew)
The k kernel singularities are co-dominant (equal amplitude), enforcing lattice
support — GPT is right that "amplitude decay" is false in general, and our
round-4 question anticipated this: the certificate endpoint sums DO have the
decay structure, but GPT's stronger recommendation — bypass the growing-degree
kernel entirely via fluctuation theory — is the better route. Verified
consistent with everything we measured (gf_route cosines with O(1) amplitudes).

## 2. Partially verified / derivation-level gaps

### The marked-kernel identity eq(37) — AS WRITTEN, does not verify;
### corrected two-term form needed
The single-sum form fails exact test (rhs = integer multiples of lhs in simple
cases — overcounting). My reconstructed two-term form (mark distributed over
both renewal factors) passes some cases but not all — the strict/weak
conventions in the Spitzer exponent kernel need further pinning. HOWEVER:
this identity is GPT's DERIVATION TOOL, not the consumed result. The result
it feeds — the factorized asymptotic (38) — is independently verified (b).
The derivation details are fixable homework; the endpoint is sound.
(archive/scratch/verify_marked*.py)

## 3. THE scoping answer — the certificate-precision bottleneck (decisive)

Certificate tail arithmetic requires increments exponent STRICTLY above 1 —
measured 2.0, floored at 2.0 under C8. The exponent-2 increments inherit from
the underlying rate |A(k)-A_inf| = O(k^{-1}) via constant-spacing differencing
(1/k - 1/(k+1054) ~ 1054/k^2). An underlying rate of only k^{-1/2} would NOT
telescope — increments would be O(k^{-1/2}) and the arithmetic-continuation
tail DIVERGES.

GPT's route as presented delivers relative remainder O(n^{-1/2}) in the pinned
kernel — INSUFFICIENT for the certificate as structured. GPT itself flags
exactly this: "if your certificate requires a particular second-order
coefficient or an o(n^{-1}) relative remainder, that additional precision is
not yet established... that is where I would concentrate the next technical
investigation."

BUT the empirical truth (c) is that the expansion continues in integer powers
— the refinement target EXISTS. The certificate now reduces to ONE precise
analytic target:

    ** EFFECTIVE SECOND-ORDER PINNED KILLED-WALK LLT **
    K_n^{(p)}(x,y) = n^{-3/2} [ c(p) V^-(x) V^+(y) + correction/n + ... ]
    with all constants effective and uniform in p on compact sets,
    evaluated on accessible lattice classes (killing the half powers).

This is narrower and sharper than the previous "k-uniformity" framing: the
denominator-uniformity problem evaporates in normalized centered coordinates
(no denominators appear at all); the arithmetic lives only in the endpoint
lattice positions and the boundary sawtooth, both controlled by
record-locking. What remains is purely the order of the expansion.

## 4. Supporting literature already cited by GPT (verification targets)

  - Denisov, Tarasov, Wachtel arXiv:2401.09929 "Expansions for RW conditioned
    to stay positive" — HIGHER-ORDER expansions exist in the literature.
  - arXiv:2610.33612 "Asymptotic Expansions ... with Arbitrary Endpoints"
    (2026 preprint) — exactly the pinned endpoint regime.
  - arXiv:2509.14009 heat-kernel LLT approach.
  The fixed-law uniformity gap GPT flags is real, but the EXPANSION EXISTENCE
  may be importable, with uniformity in p analyzable separately. These are the
  next reading targets.

## 5. The twist machinery (Q2) — sound architecture, deferred verification

The boundary-layer factorization eq(45) — twist ratio factorizes into
finite-window left/right functionals + O(L^{-1/2}) error — and the spatial
truncation (46) with error exponential in cutoff J, are architecturally exactly
what the certificate needs (the twist really is position-local). The warning
(summable != perturbative, the M>4 example) is valid but our twist is a pure
phase — the tractable contractive case. Numerical verification of (45)
deferred: the precision question dominates. The Bogdan-Hansen-Jakubowski
discrete Khasminskii machinery is a real citation trail.

## 6. Wall-side (Q3) — secondary, as expected

The adjacent-swap subset-sum cube observation (10->01 swaps change the gap
numerator by exactly 2^t 3^{q-l}, giving a genuine cube with factoring Fourier
transform) is a real structural observation connecting to Littlewood-Offord
theory — new, worth retaining. But no theorem delivers short-interval
exclusion; correctly deprioritized.

## 7. Where the program now stands — the sharpest formulation ever

CERTIFICATE: reduced to a single effective-analytics target (second-order
pinned LLT with effective constants), with:
  - record-locking handling ALL arithmetic (verified, incl. the control
    experiment catching the arithmetic factor at non-record lengths)
  - the fluctuation factorization handling the structural form (verified exact)
  - integer-power expansion confirmed present (the refinement target exists)
  - literature on higher-order expansions identified
  - no irrationality measure input needed anywhere
WALL: unchanged — gap-modulus + the subset-sum cube are the cleanest
formulations, no leverage.


## CORRECTION/UPDATE (same day, later): the marked identity is now VERIFIED EXACT

The failure of eq(37) as written was real, but the corrected two-term form is
now verified exactly (37/37, certificate/verify_marked4.py + verify_spitzer_measure.py):

  nK_n(x,y) = T1 + T2 with
  T1 = sum_{l+m+j=n, m>=1} sum_{a1+a2<=x} U-_l(a1) B-_m(a2) U+_j(y-x+a1+a2)
  T2 = sum_{l+m+j=n, m>=1} sum_{a<=x, b1+b2=y-x+a} U-_l(a) B+_m(b2) U+_j(b1)

Key ingredients each verified separately:
  - Spitzer measure identity nU_n = sum_j U_j * B_{n-j} EXACT for both ladder
    measures (15/15 descending, 29/29 ascending) � with sign conventions:
    strict-negative B for strict-descending, WEAK-positive B for weak-ascending
    (strict-positive fails exactly at zero-height atoms).
  - the depth constraint a1+a2 <= x (killing) is essential � without it the
    identity overcounts.

CONSEQUENCE: the direct-route foundation is now complete exact combinatorics:
unmarked decomposition + marked identity + renewal measure identities all
verified. The remaining work is asymptotic analysis of pieces that are
individually effective (free kernel Petrov expansion; renewal times with
n^{-3/2} tails; skip-free descending triviality; ascending overshoot is a
finite-state renewal chain). The direct route is now genuinely competitive
with importing the Tarasov chain � see T1_EXTRACTION_PLAN.md.
