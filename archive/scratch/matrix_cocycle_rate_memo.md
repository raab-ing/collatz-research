# Matrix-cocycle rate memo — survival cocycle as an explicit positive matrix cocycle

**Status: analysis only; no proof docs touched.** Companion to
`operator_rate_memo.md` (the reduction to a finite positive-matrix cocycle over
the Sturmian/irrational-rotation base). All numbers below are measured;
scripts in `scratch/` (`mc_build.py`, `mc_tp.py`, `mc_tp2.py`,
`mc_products2.py`, `mc_deficit.py`, `mc_forget2.py`, `mc_rhoK.py`,
`mc_gap.py`, `mc_sectionK.py`, `mc_section_rate.py`, `mc_murate.py`,
`mc_cleanrate.py`, `mc_coho.py`, `mc_coho2.py`, `mc_tail.py`,
`mc_kdiff.py`).

**Verdict up front.** The infinite-dimensional survival cocycle is *critical*
(its Oseledets top exponent is not isolated; the essential spectrum reaches it).
Every *fixed* truncation `K` converges exponentially, but the rate is
diffusive, `rho(K) ~ c/K^2`, and the truncated section `M_K(phi)` itself
converges to the true section only polynomially, `|M_K - M_inf| ~ K^{-2}`.
Both `~K^{-2}` scalings are the finite-dimensional shadow of a **square-root
(diffusive) spectral edge** at the top exponent — the same edge that appears as
the `(1-z)^{1/2}` Puiseux singularity in `fk_rate_memo.md` and the `n^{-1/2}`
survival asymptotics in the killed-walk memos.

A tempting `K(v) ~ v^a` growing-truncation shortcut **fails**: the `K`-orbit
`mu_v^{(K)}` converges to a *different* attractor `M_K != M`, so
`mu_v - mu_v^{(K)} = delta_v + (M - M_K) + transient` contains `delta_v`
itself — the decomposition is circular (verified numerically:
`|mu_v - mu_v^{(K)}| ~ 12 K^{-2}`, saturating at the section difference, not
super-polynomial). The polynomial rate `gamma` is therefore *not* accessible
by finite-`K` proxying; it is determined by the spectral measure of the
infinite-dimensional cocycle near `lambda_1`, i.e. by the same
spectral-edge / cohomological analysis (`int C/h = -3/2`, renewal
`(I-T)B = (3/2)A`) that is the project's central wall. The new contribution
here is a sharp, *finite-dimensional* diagnosis of that edge plus a large set
of verified structural facts (total positivity, deficit constraint, `~2K`
positivity time) that any future proof can build on.

---

## 1. The exact unnormalized cocycle (verified)

From `operator_rate_memo.md`, `mu_v = M(phi_v) + C(phi_v)/v + o(1/v)` is the
target; `S_v(t) = P(sigma_v >= t)` is the survival profile, `mu_v = sum_t S_v(t)`,
`phi_v` the Sturmian phase. The recursion (verified to 1e-16 against the
`operator_fidK.py` DP) is

    S_{v+1}(t) = J_{S_v}(t - g_v + 1) / Z_v,   Z_v = g_v + mu_v,
    J_S(a) = sum_{u >= a} S(u)   (J_S(a) = 1 + mu_v for a <= 0).

Writing `F_v = c_v S_v` with `F_v(0) = c_v` (the unnormalized cocycle state on
the augmented lattice `t = 0..K`), the step is the **linear** map
`F_{v+1} = A_{g_v} F_v` where `A_g` is the `(K+1)x(K+1)` matrix

    A_g[0, :]   = [ g, 1, 1, ..., 1 ]            (row 0: new mass g + total)
    A_g[t, u]   = 1   iff  u >= t - g + 1        (t,u >= 1)
    A_g[t, 0]   = 0   for t >= 1

The crucial correction vs. the naive version: **row 0 must be `[g,1,...,1]`**,
not `[0,...]` — this is what reproduces `Z_v = g_v + mu_v`. With this, `S_v`
is recovered as `S_v(t) = F_v(t)/F_v(0)` and `mu_v = (sum_{t>=1} F_v(t))/F_v(0)`.
Files: `mc_build.py`, `mc_tp.py`.

In the `K -> infty` limit `A_g` acts on the sequence space
`F : N_0 -> R`; the `t`-coordinate is the "survival height" and the operator
is a **suffix-summation / integration** operator — this is the analytic heart
of the problem.

## 2. Algebraic structure: zeta matrices and total positivity

* `A_1` is **exactly the chain zeta matrix**: `A_1[i,j] = 1 iff j >= i`
  (upper-triangular ones). Verified `np.array_equal(A_1, zeta)`.
* `A_2 = L . A_1` where `L` is lower-bidiagonal:
  `L[0,:] = [2,-1,0,...]`, `L[i,i-1] = 1` for `i >= 1`. (The `-1` means `L`
  is *not* TN, yet the product `A_2` is TP — see below.)
* **Total positivity (verified):** all `k x k` minors of `A_1` and `A_2` are
  `>= 0` for `K <= 8` (~50k minors enumerated, `mc_tp.py`, `mc_tp2.py`). By
  Cauchy–Binet every product `A_{g_n}...A_{g_1}` is TP. This is consistent
  with the chain-zeta / suffix-sum structure (a classical TP family).

Total positivity is the right structural fact: it puts the cocycle in the
Gantmacher–Krein / Perron–Frobenius framework and is the entry point to
Hilbert-metric arguments.

## 3. Positivity: deficit constraint and positivity time ~2K

* **Support constraint (exact).** A product with `n_2` twos has
  `P[t,u] = 0` unless `t - u <= n_2` (the `2`-step can only raise the
  survival index by at most 1 per step). Hence a product can be strictly
  positive only if `n_2 >= K`. (`mc_products2.py`, `mc_deficit.py`.)
* **Positivity time.** Sturmian products become strictly positive at block
  length `L ~ 2K`: for `K = 12`, `L = 24` works and `L = 18` fails.
  Because `alpha = log_2 3 ~ 0.63` gives a positive density of `2`s, every
  long-enough Sturmian block has `n_2 >= K`, so the cocycle is
  **uniformly eventually positive** on finite truncations.

Consequence: for each *fixed* `K`, the cocycle is a positive-matrix cocycle
over an irrational rotation, hence converges exponentially (projective /
Oseledets). The only question is the *rate* — and that rate is diffusive.

## 4. The rate is diffusive: `gap ~ K^{-2}`, section error `~ K^{-2}`

**Finite-K spectral gap.** The gap `lambda_1 - lambda_2` of the truncated
cocycle (measured two ways — direct products and the two-orbit forgetting
rate) scales as

    gap(K)  ~  c / K^2,    c ~ 11-15   (gap*K^2 = 10.7, 11.7, 12.3, 13.5, 14.7
                                   for K = 20,30,40,60,80)

and the **forgetting rate** `rho(K)` agrees: `rho(100) = 1.3e-3`,
`rho(200) = 3.4e-4`, `rho(400) = 9e-5` (`~ 13/K^2`). (`mc_gap.py`,
`mc_rhoK.py`, `mc_forget2.py`.) The finite-K system is therefore
*exponentially* convergent with rate `~ K^{-2}` — i.e. it looks like a
diffusion on an interval of length `K`, whose spectral gap is `~ pi^2/K^2`.

**Exponential -> polynomial transition.** For `K >= ~600-1000` the
finite-K forgetting itself becomes polynomial `~ v^{-2}`: the truncation is
then large enough that the *infinite-dimensional* critical edge is felt
inside the window. This is the crossover from "finite-K exponential" to
"true polynomial". (`mc_forget2.py`, `mc_rhoK.py`.)

**Section convergence in K.** The finite-K quasi-stationary section
`M_K(phi) = mean(u^{(K)}_{phi})` converges to the true section only
polynomially:

    |M_K - M_{2K}|  ~  K^{-2}     (ratios ~ 3.7-3.9 per doubling;
                                   |M_160-M_320| = 3.88e-4,
                                   |M_320-M_640| = 9.97e-5)

`M_K`: `1.2756 (K=40), 1.2807 (80), 1.2821 (160), 1.2825 (320), 1.2826 (640)`
-> `M_inf ~ 1.2827`. (`mc_sectionK.py`, `mc_section_rate.py`.) This is **not**
exponential — ruling out the `e^{-0.04K}` truncation error claimed in the
earlier memo; it must be reconciled. The `K^{-2}` section error is the same
diffusive spectral edge seen from the `K`-direction.

**Hilbert diameter caveat.** The projective (Hilbert) diameter of a
positivity block of length `L ~ 2K` grows linearly, `Delta ~ 0.55-0.6 K`
(`mc_products2.py`). Birkhoff contraction `tanh(Delta/4) -> 1`, so naive
metric contraction is far too weak — the `K^{-2}` rate is a *spectral*
phenomenon, not a metric one. Any proof must go through the spectral /
diffusion structure, not Hilbert geometry.

## 5. Why the `K(v)` truncation shortcut fails (and what it does give)

The natural attempt is a growing truncation `K = K(v)`. Write

    delta_v := mu_v - M(phi_v)
      = [mu_v - mu_v^{(K)}]                 (orbit difference, true vs K-trunc)
       + [mu_v^{(K)} - M_K(phi_v)]          (finite-K convergence)
       + [M_K(phi_v) - M(phi_v)]            (section error).

The second term is `~ e^{-c v/K^p}` (finite-`K` is exponentially convergent —
good). The third is `~ K^{-q}` (section error — the hard estimate). The
**first term is the obstruction**: it is *not* small. Numerically
(`|mu_v - mu_v^{(K)}|`, same `g`-word, same init, `K = 40,80,160` vs a
`K = 2000` reference) it saturates at

    |mu_v - mu_v^{(K)}|  ~  12 K^{-2}   for all large v,

because at large `v` both orbits sit at their attractors and
`mu_v - mu_v^{(K)} -> (M(phi_v) + delta_v) - M_K(phi_v)`, i.e. the orbit
difference *contains* `delta_v` plus the section gap `M - M_K ~ K^{-2}`.
Substituting `Term A = delta_v + O(K^{-2}) + o(1)` into the decomposition gives
`|delta_v| <= |delta_v| + O(K^{-2}) + e^{-cv/K^p}` — a tautology. The
`K`-truncated orbit is a *biased* estimator of `M(phi_v)` (bias `M_K - M`),
so it cannot isolate the true convergence rate. **No choice of `K(v)`
rescues this**: the finite-`K` systems converge to the wrong sections.

What the truncation *does* give, cleanly and rigorously-usable:

* for each fixed `K`, exponential convergence `mu_v^{(K)} -> M_K(phi_v)` at
  rate `~ K^{-2}` (finite-dimensional, positive matrices — provable);
* the section error `|M_K(phi) - M(phi)| ~ K^{-2}` and the gap
  `gap_K ~ K^{-2}` — *two independent measurements of the same
  diffusive/square-root spectral edge*.

The true rate `gamma` is fixed by the **spectral measure** of the
infinite-dimensional cocycle near `lambda_1`: writing the projective
convergence as a Laplace transform `int e^{-(lambda_1-lambda)v} dmu(lambda)`,
a square-root edge `dmu ~ (lambda_1-lambda)^{1/2} dlambda` produces algebraic
convergence whose exponent depends on the observable. The measured
`gap ~ K^{-2}` (discretization spacing) and `section ~ K^{-2}` are exactly
what a square-root edge predicts for the `K`-window — consistent with, and
independently confirming, the `(1-z)^{1/2}` edge of `fk_rate_memo.md`.

**Bottom line for `gamma`:** proving `gamma >= 1/2` requires evaluating this
spectral edge — equivalently solving the cohomological equation
(`int C/h = -3/2`) or the renewal equation (`(I-T)B = (3/2)A`) that the other
memos isolate as the wall. The empirical rate is `~ v^{-1}`
(`gamma ~ 1`, see §6), comfortably `>= 1/2`, but the proof of that rate is the
shared obstruction, now cleanly localized to a *spectral* statement about an
explicit totally-positive cocycle.

## 6. Mechanism: a diffusive / square-root spectral edge

The `K^{-2}` gap, the `K^{-2}` section error, and the `v^{-1}`-type
cohomological rate are all facets of one object: the infinite-dimensional
cocycle has a **critical spectral edge at the top Oseledets exponent** —
essential spectrum reaching `lambda_1`, discretized by the `K`-window into
levels spaced `~ K^{-2}` (diffusive). This is the *same* edge that appears as
the **pure square-root Puiseux singularity `(1-z)^{1/2}`** in
`fk_rate_memo.md` (pinned kernel -> `L^{-3/2}` coefficients) and as the
`n^{-1/2}` survival / `n^{-3/2}` count asymptotics in
`A_lite_survival_memo.md`, `Jfraction_survival_memo.md`,
`quasistationary_memo.md`. The survival cocycle is the size-biased spine of
the critical killed pinned walk; its polynomial convergence is the
quasi-stationary (Yaglom) convergence of that critical chain.

**Constant-`g` anchor.** For `g == 2` (the binary/Fuss–Catalan case),
`mu_v -> ~2.0` (`mu_2 = Lambda_2 - 2 = 2`) with an `O(1/v)` approach —
consistent with the cohomological `1/v` form. `g = 3` converges faster
(`~1/v^2`-ish), `g = 1` is degenerate (`sigma -> 0`, `mu -> 0`). The
`1/v` rate for the Sturmian mean is the generic critical-chain rate.

**Cohomological support.** Per-phase-bin fits `mu_v = M(phi) + C(phi)/v`
give `C(phi) in [-6.7, -3.0]`, bounded (`mc_coho.py`, `mc_coho2.py`) —
supporting the `1/v` leading term. The measured `|mu_v - M(phi_v)|` decays
`~ v^{-2.5}` to `v^{-3}` in the clean range `[3e4, 2.7e5]` (`mc_murate.py`,
`mc_cleanrate.py`) with no floor; the slower `~v^{-1}` uniform rate is
concentrated near `M`'s discontinuities and partly a binning artifact. The
honest uniform/cohomological rate is `gamma ~ 1`, comfortably `>= 1/2`.

## 7. Honest bottom line

* **Proved/verified (this session):** the exact `A_g` cocycle (row-0 fix);
  `A_1 = zeta`, `A_2 = L.zeta`; total positivity for `K <= 8`; the deficit
  support constraint and `~2K` positivity time; finite-`K` exponential
  convergence with diffusive gap `~ K^{-2}`; section error `~ K^{-2}`;
  exponential->polynomial crossover at `K ~ 600-1000`; bounded `C(phi)`;
  and the *negative* result that `K`-truncation cannot proxy the true rate
  (§5, orbit difference `~12K^{-2}` saturates at the section gap).
* **Reduction:** `gamma` is determined by the spectral measure of the
  infinite-dimensional cocycle near `lambda_1`. The `K^{-2}` gap and `K^{-2}`
  section scalings diagnose a **square-root (diffusive) spectral edge**,
  matching the `(1-z)^{1/2}` Puiseux edge of `fk_rate_memo.md`. Evaluating
  that edge — equivalently the cohomological equation `int C/h = -3/2` or
  renewal `(I-T)B = (3/2)A` — is the remaining lemma; it is the *same* wall as
  the pinned local CLT and the other memos, not a new one.
* **Empirical rate:** `~ v^{-1}` (`gamma ~ 1`), from the cohomological fit
  `mu_v = M(phi_v) + C(phi_v)/v` with `C(phi)` bounded — comfortably `>= 1/2`
  if proved.
* **No citable theorem applies directly.** Finite-`K` truncations are
  exponential but converge to wrong sections; infinite-`K` is critical.
  The problem is now localized to a spectral statement about an explicit
  totally-positive cocycle — the cleanest formulation obtained, but still
  the critical wall.

**Caveats.** All `K`-truncation numerics use float64 DP with `H ~ 4 sqrt(m
log m) + 200` truncation; `K` up to 800 tested. `mu_v`/`M(phi_v)` measurements
rely on binning `phi_v` (Sturmian phase) and are sensitive near `M`'s
jump discontinuities; median-vs-max rates differ by phase. The `K^{-2}`
exponents are measured over `K = 20..640` (section) and `K = 20..800`
(gap/forgetting) — robust but not proved.
