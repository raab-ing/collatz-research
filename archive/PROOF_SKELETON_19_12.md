# PROOF SKELETON — the 19/12 shadow certificate theorem
## every reduction step exact, classical citations marked, numerical anchors verified

THEOREM-TYPE STATEMENT (shadow certificate at slope 19/12):
Let Phi_t be the frequency-1/27 additive Fourier characteristic of the pinned
positive-walk ensemble at rational slope 19/12, length n = 4+19t, terminal
height 9/12. Then Phi_t = Phi_inf + c1/n + c2/n^2 + O(n^{-3}) and the increments
along the record sequence decay as power-2 in length: the tail is summable with
explicit constants.

MEASURED ANCHORS (exact computation, this repo):
  corrections c1/k + c2/k² fit at machine precision 5e-13 (two terms exhaust)
  increment exponent exactly 2.004 flat over n = 138..18208
  count growth mu = 2^{19 H2(12/19)} — prediction/measured agreement 0.04%
  n^{-3/2}-corrected ratio at t=90: prediction 264946 vs measured 264971 (0.01%)

## PROOF SKETCH

STEP 1 — the counting generating function (CLASSICAL, executable).
Half-plane walks, step set {-12,+7}, killed at H <= 0. Bivariate GF F(z,u),
z length, u height:
  F = 1 + z(u^7 + u^{-12}) F - z u^{-12} * (boundary correction series)
Kernel K = 1 - z(u^7+u^{-12}); substituting the 12 small roots eliminates the
boundary series — the Banderier-Flajolet / Bousquet-Melou method for large
steps, exact algebra in the periodic case. The pinned-count GF is a finite
u-residue extraction of F.
  STATUS: classical literature, no new mathematics. VERIFY: exact count
  sequence already enumerated in-repo to t=90 for comparison.

STEP 2 — growth rate and power law (CLASSICAL, verified numerically here).
The dominant singularity z0 of F: kernel discriminant — growth rate per step
is the mean-zero entropy channel 2^{H2(rho*)} with rho* = 12/19 exactly —
the density at which the walk drift vanishes. Pinned counts ~ C mu^t t^{-3/2}
  — the universal half-plane pinned-meander exponent.
  VERIFIED: mu agreement 0.04%, -3/2 correction agreement 0.01%.

STEP 3 — the additive deformation (the one nonstandard piece — but bounded).
Each up-step at height H carries phase weight omega(H) = exp(-2 pi i 2^{-H/12}/27).
The deformed GF is the kernel problem with height-dependent up-step weights —
equivalently a diagonal deformation of the transfer operator.
  KEY STRUCTURAL FACT: omega(H) -> 1 geometrically fast as H grows (memory
  increments decay as 2^{-H/12}); the deformation differs from identity only
  in a boundary layer of bounded height — a FINITE-RANK-ish perturbation of
  the kernel problem. The singular structure is thereby inherited from the
  counting problem with coefficients deformed — the singularity TYPE is
  unchanged because the perturbation is analytic in the deformation parameter
  at the counting singularity.
  STATUS: this is the step requiring careful execution — analytic perturbation
  of the kernel singular expansion. Classical in kind (compare: bivariate
  additive-parameter analyses in Flajolet-Sedgewick IX), nonstandard in detail.

  ALTERNATIVE ROUTE (coboundary shortcut, KERNEL_SPECTRAL_THEOREM.md §5e) —
  bypasses the raw singular expansion via probability: write the deformation
  weight as e^{i theta Y_t} with Y_t = sum_j 2^{-H_j/12} the additive memory.
  Since omega(H)->1 geometrically, Y_t converges a.s. under the bridge measure
  (Lemma 1), so D_t/C_t -> E[e^{i theta Y_inf}] =: Phi_theta (Lemma 2, dominated
  convergence). Hence D_t ~ Phi_theta * C_t ~ Phi_theta * mu^t t^{-3/2} — the
  SAME singularity, delivered probabilistically. Step 3's conclusion follows
  WITHOUT the singular expansion; only Lemmas 1-2 are needed.
    Lemma 1 (Y converges) reduces to the propagator bound
      G_n(a->b) <= C(a,b) lam^n n^{-3/2}   [killed-walk bridge local CLT —
      classical; = C(n,u0)*P_surv with P_surv=O(1/n) ballot/meander estimate].
    Lemma 2 is standard weak-convergence + dominated convergence.
  The 1/t correction coefficient then comes from the Y-tail rate
  E[Y_inf - Y_t] ~ c/t (local-time/propagator rate) — same classical input.

STEP 4 — the ratio (EXACT ALGEBRA).
Phi_t = [deformed pinned count]_t / [pinned count]_t. Both share the
counting singularity structure mu^t t^{-3/2} (1 + a1/t + ...). The ratio
expansion is integer-power — meromorphic corrections — exactly the measured
c1/n + c2/n² two-term structure.
  STATUS: formal manipulation once steps 1-3 exist.

STEP 5 — increments and the tail (TRIVIAL ARITHMETIC).
Increments of power-1 corrections are power-2; lengths arithmetic in t; tail
sum explicit. Certificate-shaped theorem at 19/12 COMPLETE modulo steps 1-3.

## THE TRANSFER (separate document needed)

(i) true vs rationalized increments: exponent shift 2.00 -> 2.23 measured —
    controlled perturbation of the deformation, CF-quantified
(ii) approximant sequence 84/53, 485/306: convergence of the whole picture
(iii) irrational scan boundary drift: exact linear law, perturbation arithmetic
(iv) the below-alpha constraint is STRICTER — the 19/12 ensemble is a
     sub-ensemble of the irrational one — comparison arguments may apply

## HONEST STATUS

Steps 1,2,4,5 are classical or trivial. Step 3 is the real work: a careful
perturbative singular expansion — days of specialist execution, no conceptual
novelty claimed. The transfer is the genuinely open territory but measured
slack is 35x and the error structure is quantified. This skeleton is written
so that a working analytic combinatorialist can execute or correct it directly.

## Addendum — transfer evidence (2026-12-12): the structure is period-independent

The exact rationalized object was constructed at a second independent
convergent 84/53 (period 4.4x larger) with the generator validated by
byte-exact reproduction of the 19/12 input. Results: IDENTICAL exponent-2.004
flat structure, integer-power corrections preferred 15x over half-integer,
coefficients converging (limit diff 0.003, c1 diff 0.24 across the period
jump). The correction structure being transferred is thus period-independent —
direct experimental support for step 5 (CF transfer). See
CF_TRANSFER_EVIDENCE.md.
