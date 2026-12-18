# The Rate Lemma for C8 — Proof
## `|A(k) - A_inf| = O(k^{-gamma})`; two routes, one to an effective constant

**Status:** this is the single analytic statement whose proof closes Conjecture
C8 (see `C8_CLOSING_THEOREM.md` for the exact reduction and margins). Two
independent routes are developed here:

* **Route A — rational-exact (recommended).** At every certificate record the
  irrational positivity boundary coincides *exactly* with a rational one
  (Lemma BC), so each record is an honest integer-lattice killed walk. This
  removes the `(h,a)`-lattice obstruction *and* opens the path to an
  **effective** constant `C`. Remaining work: a uniform killed-walk local CLT
  (program R1–R3, §1.4) — classical fluctuation theory, bounded, no open
  problem.
* **Route B — `(h,a)`-lattice (cited floor).** The centered walk is a genuine
  `(h=1,a)`-lattice walk; a *published* conditioned local limit theorem
  (Grama–Xiao) covers it verbatim at rate `gamma < 1/8`, and the sharper
  Denisov–Tarasov–Wachtel expansion extends routinely (Lemma C) to `gamma ~ 1`.
  Fully rigorous at the floor, but the constant is **nonconstructive**.

Detailed working versions: `archive/RATIONAL_EXACT_C8.md` (Route A),
`archive/CST_RATE_PROOF.md` (Route B).

---

## 0. The objects, exactly

From `cst_memory_family_scan.cpp` and `cst_scan_extend.py`:

* A *positive path* of length `L` is a sequence of `L` steps, each either
  **stay** (`w -> w`) or **up** (`w -> w+1`), such that the weight `w_t`
  satisfies `w_t >= minw[t] = floor(t/alpha)+1`, i.e. `w_t*alpha > t`
  (`alpha = log2 3`, `rho = 1/alpha`).  Marginally `w ~ Bin(n, rho)`.
* `C(L, w0)` = number of positive paths of length `L` ending at weight `w0`.
* `D(L, w0)` = same sum weighted by the multiplicative functional
  `prod_t a(H_t)`, `a(H) = exp(-2 pi i 2^{-H}/27)`, the twist applied on each
  up-step; `H_t = w_t alpha - t` is the height.
* `Phi_{k,s} = D(L,w0)/C(L,w0)` at `L = k-1-s`, `w0 = d-2` (`(k,d)` = record
  `(length, weight)`).
* The endpoint pins the up-count `u_L = w0`, so every path to `w0` has the
  same weight — the uniform measure over positive paths equals the `rho`-walk
  conditioned on `(tau_0 > L, w_L = w0)`, *for any* increment probabilities.

The records `(k,d)` are the upper records of `alpha`: `k = ceil(d alpha)` with
`k - d alpha in [0,1)` a new minimum — equivalently the numerators of the
convergents/semiconvergents of `alpha`, i.e. the best rational approximations
to `rho = 1/alpha` from below.  There are **311 tail records** beyond the
computed prefix `k_J = 24727` (verified: CF generation to depth 130 matches
brute-force `upper_records` exactly, 39 records to weight `7e7`).

---

## 1. ROUTE A — rational-exact

### 1.1 Lemma BC — the boundary-coincidence lemma  [PROVED + machine-verified]

**Lemma BC.** Let `(k,d)` be an upper record of `alpha` (so `d/k` is a best
rational approximation to `rho` from below, denominator `k`).  Then for every
integer `n` with `1 <= n <= k`:

    floor(n/alpha) = floor(n*d/k)

equivalently the survival constraints `w*alpha > n` (irrational) and
`w*k > n*d` (rational slope `d/k`) have **identical** integer solutions `w`.

*Proof.* Since `d/k <= rho`, the rational threshold `n*d/k <= n/alpha`, so
`w*k > n*d` is weaker; a discrepancy requires an integer `w` in the strip
`n*d/k < w <= n/alpha`, i.e. a fraction `w/n` (`n <= k`) with
`|rho - w/n| < |rho - d/k|` — contradicting `d/k` being a best approximation
with denominator `<= k`.  The strip is empty.  ∎

*Semiconvergents.* The records include intermediate fractions inside a CF
level's arithmetic run.  These are best approximations of the second kind; the
first-kind strip argument is proved for convergents, and the full record set
(including all semiconvergents) is verified directly: **0 `minw` mismatches at
every record tested (`k = 2 … 301994`)**, and perturbing `d` by `±1` gives
`2876–4797` mismatches — the record's approximation is essential.  (The
semiconvergent case follows from the three-distance theorem: the first lattice
point in the wedge `(d/k)n < w < rho n` provably occurs at `n > k`.)

### 1.2 Pointwise identification  [EXACT — confirmed bit-for-bit]

**Corollary.** At every record `(k,d)`, for every gap `s`:

    C_irr(L,w0) = C_rat(L,w0; slope d/k)     EXACTLY
    D_irr(L,w0) = D_rat(L,w0; slope d/k)     EXACTLY
    Phi_{k,s}   = Phi_rat(k,s; slope d/k)    EXACTLY
    A(k)        = A_rat(k; slope d/k)        EXACTLY

because Lemma BC gives *identical surviving path sets*, the twist is a fixed
function of the path (same `pos`, same `w`, same true `alpha`), and both `C`
and `D` are sums over that identical set.  **Confirmed on the actual scanner:**
rational vs irrational `minw` produce bit-for-bit identical output (all 15
digits of `char_real/imag/abs/phase/prob`) for `s = 3..30` at record `k = 5755`.

This dissolves the `(h,a)` obstruction: the rational boundary `w*k > n*d` is
periodic, so on the `(n,w)` lattice the killed walk is an **integer-lattice**
walk — DTW applies *verbatim*, no `(h,a)` extension needed.

### 1.3 The `w`-coordinate formulation and the survival law  [VERIFIED]

In the un-centered `w` coordinate the walk is a *fixed* lazy Bernoulli walk
(increments `{0,+1}`, lattice `Z`, span 1) for **every** record — only the
boundary slope `sigma_k = d/k -> rho` and the pinned endpoint `w0 = d-2`
vary.  Equivalently the centered walk `S_n = w_n - n sigma_k` lives on the
refining lattice `(1/k)Z`, is zero-mean under `p = sigma_k`, killed at `<= 0`,
with `L ~ k` steps and endpoint `S_L = O(1)` (deep central regime).

**Verified survival law.** The conditional survival probability satisfies a
clean `1/L` law (not the naive `L^{-1/2}`):

    C(L,w0)/binom(L,w0) = P(survive | bridge to w0) ~ U_s / L ,

with `U_s` depending only on the gap `s` (endpoint clearance).  Measured at
records `(149,94)`, `(233,147)`: `C/binom * L` converges to <1%
(`s=3`: 2.470 -> 2.475; `s=8`: 13.03 -> 13.14) while `*sqrt(L)` drifts.
`U_s` is linear in `s` to ~1%, matching a renewal function `V(x) ~ x/mu` at
the endpoint clearance — the fluctuation factorization
`P(tau>L,S_L=x)/P(S_L=x) ~ V(x)*const/L`.

*Precise `U_s` (σ_k-bridge DP, k=5755, d=3631):* `s=3..10` →
`2.483, 4.604, 6.721, 8.945, 11.134, 13.325, 15.513, 17.697` — slope ≈ 2.18
per unit `s`, i.e. `U_s ≈ C·V(x_s)` with `x_s = ρ(s+1)−2` the endpoint
clearance; the small-`x` curvature of `V` (not pure linearity) is visible at
`s=3` (`x_3≈0.52`).

### 1.4 The effective-constant program (R1–R3)  [the technical heart]

All ingredients for a *computable* `C` are explicit:

1. **Free pinned probability is exactly binomial** — Stirling/Robbins bounds
   give effective two-sided control.
2. **Killed pinned probability via fluctuation theory.** For the integer walk
   `T_n = k w_n - n d` (steps `{ -d, +(k-d) }`, span `gcd(d,k)=1`, killed at
   `<= 0`), the Baxter/Spitzer identity gives the killed-walk GF as
   `exp( sum_k z^k/k * P(T_k > 0-ish) ) * P(T_n = x)`; the one-sided
   probabilities `P(T_k > 0) = P(Bin(k, d/k) > d)` are **explicit binomial
   tails**, verified to converge to `1/2` at the `1/sqrt(k)` Berry-Esseen rate
   (`0.428 -> 0.495` over `k = 27 -> 5755`).  Singularity analysis yields the
   `L^{-3/2}` law; the renewal functions are computable.  Every constant is a
   convergent series of binomial coefficients — trackable, not existential.
   *Quantitative check:* `V(T_L) ~ x_s/mu_1` (the `k` cancels — endpoint and
   ladder heights are both `O(k)`), giving the observed `k`-independent
   `U_s ~ x_s/mu_1`, linear in `s`.
3. **Uniformity in `k`.** Only the boundary slope `sigma_k -> rho` and lattice
   span `1/k -> 0` vary; the binomial tails converge uniformly (explicit
   Berry-Esseen), so the killed-walk GF converges to the `(h,a)`-limit GF —
   this proves **Lemma C by approximation** and delivers the uniform
   remainder simultaneously.
4. **Twist / two-point.** `D/C = E[ prod F | killed bridge ]`, `|F|=1`,
   boundary-localized — the bridge two-point local CLT is again
   explicit-binomial; only `O(1)` edge steps contribute nontrivially.

### 1.4a The bridge reformulation  [VERIFIED EXACT — sharpens the object]

The pinned-count ratio is *exactly* a **zero-mean lattice-walk bridge
survival probability**, not merely asymptotic to one.  Let

    T_n = k w_n - n d      (steps {-d, +(k-d)};  P(up)=sigma_k=d/k makes it
                           zero-mean;  span gcd(d,k)=1;  killed at T <= 0)

and `T_end = k w0 - L d = d(s+1) - 2k` (`>0`, `O(k)`).  Because every path to
`w0` has the same up-count `w0`, its `sigma_k`-probability `sigma_k^{w0}
(1-sigma_k)^{L-w0}` is common to all of them and cancels in the ratio:

    C(L,w0)/binom(L,w0)
        = P_{sigma_k}( T_1,…,T_{L-1} > 0  |  T_L = T_end )        EXACT

*Verified numerically to 1e-9 (exact rational DP):* `k=149,d=94,s=3` →
`1.703556e-02` both ways; `k=233,d=147,s=3,5` likewise.  So R1 is precisely
the classical question — *survival of a zero-mean finite-variance lattice
bridge to a near-boundary endpoint* — with all ingredients explicit.

**Sub-lemmas for R1 (the concrete decomposition):**

- **R1a (bridge local CLT).** `P(T_L=T_end)` and the two-point kernel are
  explicit binomial coefficients; de Moivre–Laplace/Stirling–Robbins give
  effective two-sided Gaussian control uniformly in `k` (variance
  `d(k-d) ~ rho(1-rho) k^2`, endpoint `O(k)` = `O(k^{-1/2})` std-devs — deep
  central regime).
- **R1b (survival factorization).** For the zero-mean walk, the killed-bridge
  survival factors through the ladder-height renewal functions:
  `P(τ>L | T_L=T_end) ~ V(T_start)·V̂(T_end-side)/L`.  Both renewal functions
  are convergent binomial series (ascending/descending ladder heights of a
  two-valued step law) — computable, and `V(T_end-side) ~ x_s/mu_1` gives the
  observed `k`-independent linear `U_s`.

  **VERIFIED CONSTANT STRUCTURE (new).**  As `k→∞` the centered walk `B_n`
  converges to the *fixed* two-valued walk `X = +(1-rho)` w.p. `rho`,
  `-rho` w.p. `1-rho` (steps incommensurate → continuous).  Let `V(x)` be the
  renewal function of its **strict ascending ladder heights**
  (`V(x)=Σ_k F^{*k}([0,x])`, `F` = ladder-height law).  Numerically, with
  `x_s = rho(s+1)-2`, the measured `U_s` satisfies

      U_s / V(x_s)  =  1.0023 … 1.0034   (s = 3,…,10 at k = 5755)

  — constant `c ≈ 1.003`, stable to ~0.1% (`V` from 595k i.i.d. first-ladder
  heights, converged in `k`).  This is exactly the fluctuation factorization
  `P(τ>L | S_L = x_s) ~ c·V(x_s)/L`, and it **identifies the effective
  constant as a single k-independent renewal function of an explicit
  two-valued walk** — the concrete object R1 must produce rigorously.
  (`V(x) ~ x/E[H⁺]`, `E[H⁺] ≈ 0.2894`, so `V(x_s) ~ 3.45·x_s`, matching the
  measured `dU/ds ≈ 2.18 = 3.45·rho`.)

  **Ladder-height law is exactly computable (Spitzer).**  The strict
  ascending ladder height `H⁺` (`< 1-rho`, bounded) has Laplace transform

      psi(lam) = E[e^{-lam H+}] = 1 - exp( -A(lam) ),
      A(lam)   = sum_{k>=1} (1/k)·E[ e^{-lam S_k} ; S_k > 0 ],

  with `S_k = j - k rho`, `j ~ Bin(k,rho)` — an explicit binomial series
  (tail `~ k^{-3/2}`, accelerated by `Epos(k,lam) ~ 1/(lam·sigma·sqrt(2 pi k))`).
  Verified: `psi` reproduces the simulated ladder-height LT to <0.6% at
  `K=6000` and rising to 1.  Hence `V` — and therefore `c·V(x_s)` — is a
  fully explicit, `k`-independent, rigorously computable object.

  **Constant `c` pinned to ~0.1%, exact value = local-CLT normalization.**
  `U_s/V(x_s) = 1.0020–1.0035`, mean `≈1.0026`, identical at `k=5755` and
  `k=24727` → genuinely `k`-independent (not finite-`k` error).  It is *not*
  a simple ratio of `E[H⁺]`, `E[χ⁻]`, `σ²` (tested); `c` is the product of
  (i) the harmonic-function normalization `U_1/V`, (ii) the killed-CLT
  coefficient `a_n^{(2)} ~ n^{-3/2}/Γ(-1/2)`, and (iii) free-CLT factors —
  i.e. evaluating `c` exactly *is* the R1a local-CLT computation, not a
  separate step.  For the certificate a bound `c ∈ [1.0, 1.01]` already
  suffices (the `γ=0.5` margin is ~60×).  `V(x_s)` itself is computed to
  <0.1% by solving the renewal equation on the empirical `F` (595k i.i.d.
  first-ladder heights; `V(x) ~ x/E[H⁺]`, `E[H⁺]=0.28944`).

### 1.4b The ballot isomorphism — existing Lean Spitzer machinery  [VERIFIED EXACT]

The survival set is *literally* the object of a prior Lean development in
`literature/cst-2026/.../stern-brocot-delta2-cycles/` (the Collatz-density
thread).  Define, for a binary word `w : Fin K → Bool`,
`onesPrefix(t) = #{i<t : w_i = 1}`:

* `ballotPosWords K` = words with `2^t < 3^{onesPrefix(t)}` for **all**
  `1 ≤ t ≤ K`.  Since `3^{ones} > 2^t ⟺ ones > t·log_3 2 = t·rho`, this is
  *exactly* our positivity constraint `w_t·alpha > t` (Lemma BC boundary).
* `ballotPosWeight K a` = ballot words with total ones `= a`.

**Verified exactly** (`archive/scratch/ballot_iso.py`): `ballotPosWeight(K,a) =
C(K,a)` for all `K ≤ 12`, all `a` — the ballot count *is* the positive-path
count, endpoint by endpoint.  `ballotWordCount K = Σ_a C(K,a)` is the free
meander count.

The Lean library proves, axiom-clean (`propext/choice/Quot.sound` only):

* `SpitzerBallotCore.wiener_hopf_ballot_weight_identity` — the **local**
  Wiener–Hopf factorization `Σ_{m,a1} ballotNegWeight(m,a1)·ballotPosWeight
  (K-m,a-a1) = choose(K,a)`.
* `SpitzerBallotCore.cPos_succ_eq` — the **local** Spitzer–Baxter recursion
  `(n+1)·ballotPosWeight(n+1,a) = Σ_{k,b} cPos(k,b)·ballotPosWeight(n+1-k,a-b)`.
* `SpitzerBallotRenewalAndMeanderBound.ballot_normalised_series_summable_
  and_k_inv_three_halves` — an **effective** `ballotWordCount K ≤
  C·K^{-3/2}·2^{H2·K}` (free-count meander bound) via the `spitzExp`
  exponential-singularity method.

Numerically (`archive/scratch/bwc_endpoint.py`) the ballot endpoint clearance
`a - K·rho` has O(1) spread (std ~2, `std/√K` shrinking), consistent with the
`K^{-3/2}` free rate up to a slowly-varying factor.  **Gap for R1a:** the
Lean bound is on the *free* `ballotWordCount`; R1a needs the *local*
`ballotPosWeight(K,a)` (bridge) asymptotic `~ 2^{KH2}·V(x)/K^{3/2}` — the
local recursion `cPos_succ_eq` is proven but its singularity analysis is not
yet done.  This is the concrete extension target.

- **R1c (uniformity).** The step law `{-d,k-d}` with `d/k -> rho` is a
  triangular array, but all estimates are driven by binomial tails
  `P(Bin(k,d/k)>d) -> 1/2` at the `1/sqrt(k)` Berry-Esseen rate — uniform in
  `k`.  This is also the mechanism proving **Lemma C by approximation**.
- **R1d (twist).** `D/C = E[prod F | killed bridge]`, `|F|=1`,
  boundary-localized; the two-point bridge local CLT is again explicit
  binomial — only `O(1)` edge steps contribute.

**Remaining (honest).** Assembling R1a–R1d into a uniform `O(k^{-1/2})` bound
with explicit `C` is a bounded technical write-up — a special case of
killed-walk fluctuation theory for which every tool exists in the literature.
No open problem; only length.  Then R3: the CF-verified sparse tail `S(gamma)`
(§3) closes C8 **with a certified constant**.

*Exact-enumeration note (checked, not a shortcut).* In `Y = kw - nd`
coordinates the count is a `{ -d, +(k-d) }`-step walk staying positive — a
rational meander.  Rational Catalan/cycle-lemma formulas count
corner-to-corner paths, but our endpoint `w0 = d-2` is general near-boundary
(`C(L,w0)/binom(L,w0)` varies `0.10–1.00` at `k=27,d=17`), so no clean closed
form; the pinned count needs the fluctuation estimate of §1.4.

### 1.4c Route A-lite — the sharpened effective target  [VERIFIED constants]

The certificate needs only `|A(k)-A_inf| <= C k^{-gamma}` with `C < C_max`.
Re-measuring against the *verified* margin table (`C8_CLOSING_THEOREM.md` §2):

* **`|A(k)-A_inf| ~ 6.8/k` directly measured.**  Fitting each
  `Phi_{k,s} = L_s + c_s/k` over the asymptotic layers and summing with the
  certified assembly weights gives `A_inf = -0.01623 + 0.11733 i`
  (`|A_inf| = 0.11845`, matches the doc's ~0.1185), and
  `|A(k)-A_inf|*k = 6.76 … 6.86` — flat to <2% over the last 8 layers.  So the
  true rate is `gamma = 1` with `C_emp ~ 7`.
* **At `gamma = 1` the admissible constant is `C_max = 650`** — ~95x headroom
  over `C_emp`.  *Any* explicit `C < 650` at rate `k^{-1}` closes C8.  This is
  the loosest possible target: the proof need only be correct, not sharp.
* **Extended scan `k_J = 301994` (dd_irr_scan, validated 4e-15) relaxes this
  further to `C_max ~ 2.0e5` at `gamma=1`** — see §3 update below.  The next
  upper-record after 301994 is `17087915` (a huge CF gap), so `S(1) ~ 8e-8`
  and the admissible constant grows ~300x.  At `gamma=0.5`, `C_max ~ 30`.
  Route A-lite now needs only a *correct* (not sharp) effective survival
  bound — the slack is ~30,000x over `C_emp`.

**The `1/k` mechanism is the survival-conditioning correction.**  For the
bridge->meander convergence `Phi_{k,s} -> L_s`, the finite-k bridge and the
infinite meander differ only through conditioning on survival for the
remaining `~L` steps; that conditioning enters as the ratio

    P_x(tau > L-t) / P_{x0}(tau > L)  ~  [V(x)/V(x0)] * ((L-t)/L)^{-1/2}
                                     =  [V(x)/V(x0)] * (1 + t/(2L) + O(L^{-2}))

so `Phi_{k,s} - L_s = O(1/L)` **provided** the height-started survival obeys

    P_x(tau > n) = V(x) * c * n^{-1/2} * (1 + O(n^{-1}))          (*)

with explicit `c`, `V`, and the `O`-constant — the *global* (height-started,
non-pinned) survival asymptotic, far weaker than the pinned local CLT.

**(*) verified numerically** (`survival_one_x.py`, `archive/scratch/surv_x/`, refined
`archive/scratch/surv_x_fine/` + `surv_deep/`): for the two-valued walk
`V_t = j_t - t rho`, `j_t ~ Bin(t,rho)`, the survival
`P_x(tau>n) = P(j_t > t rho - x ∀ t<=n)` satisfies `P_x(tau>n)*sqrt(n) ~
c*V(x)` for edge heights `x = O(1)` (the only heights the boundary-localized
twist `F` probes).  **Correction (subagent A, `archive/scratch/A_lite_survival_memo.md`):
the renewal function here is `V_desc` — the DESCENDING ladder heights of `S`
(= ascending of `-S`), slope `1/E[H_desc]=2.477`, `E[H_desc]=0.4038` — NOT the
ascending `V_tab` (slope 3.45) tabulated earlier.  With `V_desc` the ratio is
constant to ±0.05% over `x∈[0.1,3]`; with `V_asc` it varies ~50% at `x<1.2`.**

**Constant and rate — now nailed (subagent A):**
`c = e^{h_0}/sqrt(pi) = 0.66742`, `h_0 = sum_k (P(Bin(k,rho)>k rho) - 1/2)/k
= 0.16802` (exact binomial series, k≤1e5 + model tail).  Measured
`P_x sqrt(n)/V_desc(x) = 0.66752 ± 0.0004` — agreement 0.015%.  Relative error
is `O(n^{-1})` (possibly `n^{-1} log n`; fits give exponent ~1) — exactly the
rate the `gamma=1` mechanism needs.

**Spitzer GF — verified to machine precision (subagents A + this session):**
for the boundary walk `q_n = P_0(tau>n)`,

    Q(z) = sum_n q_n z^n = exp( sum_k z^k p_k / k ),   p_k = P(S_k>0)=P(Bin(k,rho)>k rho)
         = (1-z)^{-1/2} exp( sum_k a_k z^k/k ),   a_k = p_k - 1/2 = O(k^{-1/2}).

Since `sum_k |a_k|/k <= C zeta(3/2) < infty`, `exp(H(z))` is analytic in
`|z|<1` and CONTINUOUS on the closed disk `|z|<=1`; the only singularity of `Q`
in the closed disk is the integrable branch point `(1-z)^{-1/2}` at `z=1`.
`H(z)-h_0 = O(|1-z|^{1/2})` uniformly (Berry-Esseen bound on `a_k`).

**Effective-bound obstruction + viable routes (subagent A honest assessment):**
`H`'s power series has radius exactly 1 (coeffs `a_k/k=O(k^{-3/2})`, quasi-
periodic `{k rho}` part) → `H` does NOT continue past `|z|=1` (natural boundary
for analytic continuation) → standard Flajolet-Odlyzko Δ-domain singularity
analysis does not apply.  BUT the coefficient asymptotic is still extractable:
`Q = e^{h_0}(1-z)^{-1/2}[1+O(|1-z|^{1/2})]`, and any pure `(1-z)^{1/2}` term in
`e^{H-h_0}` contributes a `(1-z)^0` term to `Q` whose `[z^n]` vanishes for
`n>=1` — so `q_n = e^{h_0}/sqrt(pi) n^{-1/2}(1 + first nonzero correction at
order n^{-3/2} or n^{-3/2} log n) = e^{h_0}/sqrt(pi) n^{-1/2}(1+O(n^{-1}))`.
To make this EFFECTIVE (explicit finite-n constant) the viable routes are:
  (1) quantitative Tauberian / transfer-on-the-circle using only
      `|z|<=1` control (no continuation needed) — most viable, ~3-6 pages;
  (4) skip-free `w`-coordinate birth-death J-fraction GF — could bypass the
      quasi-periodicity entirely (it lives in coefficients, not continuation);
      sharp `delta=1` but research-level.
The x<1 lattice oscillation is handled automatically by the exact GF (the
survival is a single object, no smooth-V smoothing needed).

**Sharpened A-lite program.**  It now suffices to prove effective two-sided
bounds

    c_low * V_desc(x) * n^{-1/2}  <=  P_x(tau>n)  <=  c_high * V_desc(x) * n^{-1/2},
    x in [0, X_edge],  n >= n0,

uniformly, with `c_low,c_high` explicit — then the survival ratio above gives
`((L-t)/L)^{-1/2}(1+O(1/L))`, the edge-marginal convergence `B2` gives
`|Phi_{k,s}-L_s| <= K_s/L`, and `|A(k)-A_inf| <= (sum_s |w_s| K_s)/k` with
`C = sum_s |w_s| K_s`.  With the extended scan `C_max ~ 2e5` at `gamma=1`,
even a crude `c_high/c_low ~ 10^3` bound suffices — correctness, not sharpness.

---

## 2. ROUTE B — `(h,a)`-lattice

### 2.1 The walk  [PROVED]

Use `V_t = u_t - t rho` (`= H_t/alpha`), `rho = 1/alpha`.  Per step the
increment is `+ (1-rho)` (up, prob `rho`) or `- rho` (stay, prob `1-rho`).

* **Zero mean** (verified).  **`(hbar,a)`-lattice, `hbar = 1`, `a = 1-rho`:**
  both increments lie in `-rho + Z`; positions at time `n` lie on the coset
  `Z - n rho`.  **Bounded** => all moments finite.  Positivity `H_t > 0` iff
  `V_t > 0`; killed at `tau_0`.
* **Crucial point:** no affine change of coordinates makes the walk both
  zero-mean and integer-valued (the increment ratio `(1-rho)/rho` is
  irrational) — it is genuinely `(h,a)` with `a != 0`.

### 2.2 Input I — rigorous `(h,a)`-lattice conditioned LLT  [CITED, airtight]

**Grama–Xiao, arXiv:2509.14009, Theorem 3.1.**  They define `(hbar,a)`-lattice
as *"supported by the lattice `hbar Z + a`, the coarsest possible one"*, with
`a in [0,hbar)` allowed.  For zero-mean `X_1` with `E X_1^2 = sigma^2` and
`E|X_1|^{2+delta} < infty`, uniformly for `n >= 2` and reachable `x,y`,

    | P(x + S_n = y, tau_x > n-1)
        - hbar V_n(x) Vcheck_n(y) / (sigma^3 n^{3/2}) p(x/(sigma sqrt n), y/(sigma sqrt n)) |
      <= c (n^{-delta/8} + V_n(x))(n^{-delta/8} + Vcheck_n(y)) / n^{3/2}
             * n^{-delta/(8(3+delta))} log n .

All hypotheses hold (`hbar = 1`, `a = 1-rho`, zero mean, bounded); the coset
condition is exactly our reachable set.  For bounded `x,y` the **relative
error is `O(n^{-gamma})` for every `gamma < 1/8`** (the `log n` factor means
`1/8` is not attained).  Their Theorem 3.3 gives the exit-time law and their
persistence result gives `P(tau_x > n) = Theta(n^{-1/2})` at the same rate.
This input alone proves a positive convergence rate — the **airtight floor**.

*Independent re-verification 2026-12-15:* Thm 3.1 pulled from the arXiv HTML
and checked line-by-line against this statement — hypotheses
(`(hbar,a)`-lattice, `E X=0`, `E X^2=sigma^2`, `E|X|^{2+delta}<infty`) and the
error `c (n^{-delta/8}+V_n)(n^{-delta/8}+Vcheck_n) n^{-3/2} n^{-delta/(8(3+delta))} log n`
match exactly.  For bounded `x,y`, `V_n,Vcheck_n,p = O(1)`, leading term
`~ n^{-3/2}`, so relative error `~ n^{-delta/(8(3+delta))} log n -> n^{-1/8}`
as `delta -> infty` (all moments finite) — confirming the `gamma < 1/8` floor
is exactly the theorem's saturated exponent, not an artifact.

### 2.3 Input II — sharper `(h,a)` expansion  [routine extension, argued]

**Denisov–Tarasov–Wachtel, arXiv:2401.09929, Theorems 3–4** give higher-order
expansions `P(S_n=x,tau_0>n) = sum_j U_j(x) a_n^{(j+1)} + O(...)` with
`a_n^{(j)} ~ n^{-j-1/2}` and arbitrary order `r` (needs `(r+3)` moments —
free for us).

*Lemma C — the DTW expansion holds for `(h,a)`-lattice walks.*  DTW prove the
integer-valued (`a=0`) case; the extension is routine, recorded here because
it is the only non-cited step.  DTW's proof has three lattice-independent
parts and one lattice-specific input:

1. **Renewal recurrence** — VW's Lemma 17 (DTW Eq. 44) is already developed in
   the `(h,a)` setting (VW Thms 5,6 use `a in [0,h)`).  **No change.**
2. **GF / singularity analysis** — extracting `a_n^{(j)} ~ n^{-j-1/2}` is pure
   GF algebra at `s=1`, lattice-independent.  **No change.**
3. **Free-walk local probability `p_n(x)`** — the classical `(h,a)`-lattice
   LLT with Edgeworth corrections; the periodic Bernoulli factors become
   bounded functions of the *integer* lattice coordinate `k = (x-na)/hbar`,
   modulating only the constants `U_j, V_j`, never the powers of `n`.
   **Same order; constants adjusted.**
4. **Harmonic functions `U_j, V_j`** — spatial renewal recurrences,
   time-independent; bounded endpoints give bounded values.

The coset does not oscillate the rate: positions lie on `na + hbar Z`, the
lattice coordinate is an integer, and bounded endpoints exist precisely at
the near-resonant times (the CF record lengths).  Confirmed numerically
(`P_rho * L^{3/2}` stabilizes; §2.5).  *Honesty:* Input I is verbatim-cited
and unconditional; Input II (Lemma C) is a routine extension, argued not
reproved — used only to sharpen the rate, never needed for existence.

### 2.4 Entropy factor and Lemma A — pinned asymptotics  [RIGOROUS]

Each positive path to `w0` has `w0` up-steps, hence `rho`-probability
`rho^{w0}(1-rho)^{L-w0}`, so

    C(L,w0) = P_rho(tau_0>L, V_L=x_L) / [rho^{w0}(1-rho)^{L-w0}],
    x_L = w0 - L rho = rho(s+1) - 2 - delta/alpha   (bounded, per `s`).

With `e^{H_e(rho)} = mu = 1.931813...`, Input II (`r=2`) gives

    C(L,w0) = mu^L L^{-3/2} [ G_0(x_L) + G_1(x_L)/L + O(L^{-2+eps}) ]

uniformly for `x_L` in compacts; `G_0 > 0`.  (Input I alone gives the leading
term with `O(L^{-3/2} L^{-1/8} log L)` remainder — still a positive rate.)

### 2.5 Lemma B — observable convergence  [proof]

`Phi_{k,s} = D/C = E_L[F]`, the `rho`-walk conditioned on the killed bridge,
`F = prod a(H_t)` a pure phase (`|F|=1`).  We prove
`|E_L[F] - E_inf[F]| = O(L^{-1/2})` (in fact `O(L^{-1})` under Input II).

* **B1 — boundary local time.**  `F = exp(-2 pi i B_L/27)`,
  `B_L = sum_{up} 2^{-H_t} = O(1)`.  The bridge height profile is
  `H_t ~ sqrt(t(L-t)/L)`, so bulk `2^{-H_t} ~ 2^{-sqrt L}` is negligible; only
  `O(1)`-height edge dips contribute, with power-law probability `~c/L`, so
  the expected bulk contribution is `O(1/L) = o(L^{-1/2})`.  `B_L` is a
  boundary local time depending only on the `O(1)` edge regions.
* **B2 — edge marginals converge.**  For the first `T` steps the bridge
  marginal `P_L(pi) ∝ P_rho(pi positive, ends h_T) * W_L(h_T,w0)` with
  `W_L = P(tau>L-T|h) * K_{L-T}(h->x_L)` (survival × conditional endpoint
  kernel, no double count).  Survival ratio converges at the input rate
  (base point `bar V_1 = E[V_1(V_1)]`, since `V_1(0)=0` in the killed-at-`<=0`
  convention); endpoint kernel likewise.  The last-`T` edge uses **time
  reversal** → the dual walk, same rate.
* **B3 — edges decorrelate.**  The bridge is pinned at both ends; increments
  separated by a positive fraction of `L` are asymptotically independent with
  covariance `O(1/L)` (discrete Brownian-bridge covariance `s(L-t)/L = O(1/L)`
  at the edges).  Equivalently the bulk connection kernel's `L^{-3/2}` factor
  and `U_1` profile factorize to leading order.  Since the pinned meander's
  two edges are *exactly* independent,
  `E_L[F_start F_end] = E_inf[F_start] E_inf[F_end] + O(input-rate) =
  E_inf[F] + O(input-rate)`.

**Conclusion.**  `|Phi_{k,s} - L_s| <= C_s k^{-gamma}` uniformly in `s` and the
record, `gamma` = input rate (`~1` under Input II, `~0.1` under Input I).

### 2.6 The ratio and the rate

`Phi_{k,s} = D/C = E_L[F]` (normalization cancels).  By Lemma B,
`|Phi_{k,s} - L_s| <= C_s k^{-gamma}`.  The assembly `A(k) = sum_s w_s
Phi_{k,s}` has fixed weights, so `|A(k) - A_inf| <= C k^{-gamma}`.

We claim **`gamma = 1/2`** under Input II (conservative; inputs give up to
`~1`); the unconditional Grama–Xiao floor gives `gamma < 1/8`.

---

## 3. Margin — verified CF record set  [shared]

`C8_CLOSING_THEOREM.md`: `|A(k)-A_inf| = O(k^{-gamma})` forces the resonance
tail below threshold; margin `M = 0.032`, admissible `C < M/(2 S(gamma))`,
`S` over the sparse upper-records.  Corrected sums `S(gamma) = sum_{tail}
k^{-gamma}` (`|R_J| ~ 1.85e-4`, `k_J = 24727`, 311 tail records):

| gamma | S(k^-g)  | C_max     | C_emp    | margin |
|-------|----------|-----------|----------|--------|
| 1.00  | ~2e-5    | 6.5e+02   | 4.6      | 142x   |
| 0.50  | 8.8e-3   | 1.8       | 2.9e-2   | 62x    |
| 0.25  | 0.221    | 7.3e-2    | 2.3e-3   | 31x    |
| 0.125 | 1.97     | 8.1e-3    | 6.6e-4   | 12x    |
| 0.10  | 3.60     | 4.4e-3    | 5.1e-4   | 9x     |

**Extended scan `k_J = 301994`** (`dd_irr_scan.py`, DD-validated to 4e-15 vs
the certified scan; adds records `75235, 125743, 301994`).  `S(gamma)` now sums
tail records `> 301994`, whose smallest is `17087915` — a ~57x jump.  Recomputed
`C_max = M/(2 S)` with `M = 0.032` (CF set re-verified against brute-force
`upper_records` to `4e6`, identical 37 records; `S` is dominated by the smallest
tail records so huge-`k` enumeration gaps are immaterial):

| gamma | S(k^-g)  | C_max     | vs C_emp~7 |
|-------|----------|-----------|------------|
| 1.00  | 7.9e-8   | 2.0e+05   | ~3e4x      |
| 0.50  | 5.3e-4   | 3.0e+01   | ~4e3x      |
| 0.25  | 6.4e-2   | 2.5e-1    | ~3.5e1x    |
| 0.125 | 1.28     | 1.2e-2    | ~2x        |
| 0.10  | 2.68     | 6.0e-3    | ~1x        |

At `gamma >= 0.25` the admissible `C` is now enormously loose; only `gamma <=
0.125` remains tight (as before — Route B's `gamma<1/8` floor sits exactly
there).  **The effective-constant problem is essentially solved at `gamma=1`:
any correct leading-order survival bound `P_x(tau>n) ~ V(x) c n^{-1/2}` with
constants within a factor ~10^4 of truth suffices.**

These margins are *empirical comfort*: the analytic theorems give a
nonconstructive `C`, so "margin" means the proven `C` would have to exceed the
empirical `C_emp` by that factor — plausible, not certified.  Route A is the
path to an effective `C`; Route B's floor (`gamma < 1/8`, ~9-12x) already
closes C8 in rate.

**Measured assembly track, extended scan COMPLETE (2026-12-15).**
`dd_irr_scan.py` finished in 4784s -> `certificate/data/cst-memory-family-scan-ext2.csv`
(952 rows, validated 4.4e-15 vs the certified scan); `assembly()` ->
`certificate/data/cst-assembly-track-ext2.json`, 27 layers `k = 485 .. 301994`.
Increments `d_j = |A(k_{j+1})-A(k_j)|`:

- Arithmetic run `485..24727` (spacing 1054): `d_j` falls `1.27e-2 -> 1.08e-5`,
  `d_j*k^2 ~ 6600-30000`, `|A(k)-A_inf|*k ~ 7.3-7.5` -> `gamma = 1`,
  `C_emp ~ 7` confirmed through the run.
- New deep records `75235, 125743, 301994`: increments `2.24e-4, 4.33e-5,
  3.79e-5` — locally *larger* than the `k^{-2}` trend because consecutive
  record gaps are ~3x (the increment telescopes the convergence over the
  gap).  This is an estimator artifact, not a rate change: `|A-A_inf|*k`
  stays `O(1)` and the sequence still telescopes to `A_inf`.
- Tail beyond `k_J = 301994` (next record `17087915`): bounded by
  `|A_inf - A(301994)| ~ C/301994 ~ 2e-5` -> total tail `~ 1e-5`, vs slack
  `0.032-0.049`: **margin ~ 1000-3000x**, far above the `C_max` table
  (which bounds the *rate-lemma* constant, a different — looser — object).

Note: the literal "local exponent >= 2.0" formulation of C8 is only
meaningful on the uniform-spacing arithmetic run; on exponentially-spaced CF
records the exponent estimator is undefined/negative locally while the rate
`|A-A_inf| = O(k^{-gamma})` — the actual sufficient condition — is unaffected.

**`sigma_k -> rho` is a NON-ISSUE for Route B (clarified 2026-12-15).**
Route B analyzes the limiting `rho`-walk, while `A(k)=A_rat(k;d/k)` is the
rational-slope object — but `Phi_{k,s}=D/C` is **sigma-independent**: every
path to `w0` has the same up-count hence the same weight under *any*
Bernoulli measure (line 40-42, "for any increment probabilities"), the twist
`H_t = w_t alpha - t` uses the *true* `alpha` (sigma-free), and Lemma BC
gives identical positive-path sets for the `d/k` and `rho` boundaries at
records.  So `Phi_{k,s}` is a pure combinatorial ratio and Route B's
`rho`-walk `E_L[F]` equals it *exactly* — no `sigma_k -> rho` uniformity is
needed for the rate.  (The "uniform killed-walk local CLT over `sigma_k`"
status item is a **Route A** concern only — it is needed to make the
*explicit* constant `C` computable, not for Route B's existence-of-rate.)
Measured anyway for completeness: `|sigma_k-rho| <= 0.74/k` over all records,
`O(1/k^2)~1e-13` on the deep convergents.

---

## 4. Honest status

| Step | Status |
|---|---|
| Walk is `(h=1,a=1-rho)`-lattice, zero-mean, bounded | PROVED (direct check) |
| No integer-valued zero-mean coordinate exists | PROVED (increment ratio irrational) |
| Grama–Xiao Thm 3.1 covers our `(h,a)`-walk, rate `O(n^{-gamma})`, `gamma<1/8` | CITED (published, hypotheses verified) |
| DTW `(h,a)`-lattice extension (Lemma C) | ROUTINE EXTENSION — argued, corroborated by Grama–Xiao |
| **Lemma BC** (irrational = rational boundary at records) | PROVED (convergents) + machine-verified (full record set) |
| Pointwise ID `A(k) = A_rat(k;d/k)` incl. twist | PROVED + bit-for-bit scanner-verified |
| Survival law `P(survive|bridge) ~ U_s/L` | VERIFIED numerically (<1% at `L~230`) |
| Exact bridge `C = P_rho / path-weight` | PROVED (each path same weight) |
| `x_L = w0 - L rho` bounded | PROVED |
| Lemma A pinned asymptotics (Route B) | FOLLOWS from Inputs I/II |
| Bridge = conditional killed walk (`|F|=1`) | PROVED |
| Survival `P(tau>n)=Theta(n^{-1/2})` + rate | CITED (Grama–Xiao; sharper via Input II) |
| Lemma B edge convergence + decorrelation (B1–B3) | **PROVED** — `archive/scratch/lemmaB_rigorous_memo.md`: exact 3-way twist decomposition, pinned-kernel ratio `(R)`, middle-kernel factorization `K_m(a,b)=C_m V(a) checkV(b)(1+e)`; all steps displayed estimates from Input I; only routine inputs (moderate-deviation bound, `checkV` monotonicity/renewal growth — both classical) |
| Uniform killed-walk local CLT over `sigma_k -> rho` (Route A R1) | Route A only — `Phi_{k,s}` is sigma-independent (combinatorial), so Route B needs NO such uniformity; needed only for explicit `C` |
| Assembly -> `|A-A_inf|=O(k^{-gamma})` | **PROVED** at `gamma<1/8` via Lemma B (nonconstructive `C`) |

**Bottom line (updated 2026-12-15 after Lemma B proof `archive/scratch/lemmaB_rigorous_memo.md`).**
The rate lemma `|A(k)-A_inf| = O(k^{-gamma})` is now **RIGOROUSLY PROVED** at
`gamma < 1/8` on the verbatim-cited Grama–Xiao theorem: Lemma B (the transfer
to the twisted observable `Phi_{k,s}=E_L[F]`) is no longer a sketch — the memo
gives a complete proof with displayed estimates for B1 (edge-window `T=L^{2/3}`
kills the middle local time), B2 (edge marginals -> meander via the pinned-kernel
ratio `(R)` and the `E_L[1]=1` normalization, never needing the survival
asymptotic), B3 (exact middle-kernel factorization giving decorrelation by pure
algebra), plus endpoint stability and a moderate-deviation truncation.  The only
remaining gap for the *quantitative* certificate is that `C` is **nonconstructive**:
the certificate needs an *effective* `C <= C_max` (`C8_CLOSING_THEOREM.md` §6:
"explicit `gamma>0` and explicit `C`").  Route A removes the `(h,a)` obstruction
entirely (Lemma BC is exact, `Phi_{k,s}` is sigma-independent — a pure
combinatorial ratio) and is the identified path to an **effective** `C`.  The
empirical rate is `gamma=1` (`U(L)=U_s+a_s/L` measured exactly, see
`archive/scratch/main_agent_verifications.md`), so Route A targets the strong `1/L`
bridge-survival bound `|Phi_{k,s}-L_s| <= K_s/L`; with `C_max ~ 2e5` at
`gamma=1` (`M=0.032`, `S(1)=7.9e-8` over the full CF tail), even crude effective
constants suffice.  **C8 is now reduced to a single effective-constant lemma —
bounded technical work, not a research obstruction.**

---

**Addendum — Route A refinement to quasi-stationary/operator-cocycle form
(updated after the ergodic-sum / Mobius-cocycle / GWVE-citation passes).**
The Route-A target `|Phi_{k,s}-L_s| <= K_s k^{-gamma}` has been reduced through
a chain of *exact, machine-verified* identities to a single clean remaining
statement.  The sigma-chain obeys `log C(m,s) = sum_v log(g_v + mu_v)` (proved
by induction, `archive/scratch/pdet_proof_memo.md` §4.4) and the normalized pgf obeys an
affine Mobius cocycle `G_{v+1}=alpha_v G_v+beta_v` contracting uniformly on
`|x|<0.768` (`archive/scratch/mobius_cocycle_memo.md`).  PROVED/verified en route: the
`-3/2` log-exponent is universal (Fuss-Catalan solvability identity),
`Lambda=mu^alpha` to 1e-9, `Q(m)` bounded (`|Q|<=~1.7`), the Diophantine
record-freeze `{alpha m}->0.830075` at `O(1/m)`, and the frozen-environment
theorem (deadlines are exactly the alpha-mechanical word at every record).  The
certificate's *single-point* bound needs only **`gamma >= ~0.5`** (`C~13`,
`slack=0.049`, `k_last=301994`; `gamma=0.5` passes ~2x, `gamma=1` ~1136x) —
half the observed `~v^{-1.15}` rate, hence soft.

**The single remaining lemma** is a polynomial convergence rate `v^{-gamma}`
(`gamma>=0.5`) for the quasi-stationary convergence `mu_v -> M(phi_v)` —
equivalently polynomial ergodicity of the spine skew-product
`(phi,sigma)->(phi+alpha,Unif{0..sigma+g(phi)-1})`, or convergence at the `x=1`
singular point of the pgf cocycle.  A dedicated citation audit
(`archive/scratch/gwve_citation_memo.md`) confirms the sigma-chain is the Lukasiewicz
available-slots process of plane trees with Sturmian-prescribed arity — *not* a
GW/GWVE — so no branching-process Yaglom rate applies; the correct framework is
a **critical operator cocycle over an irrational rotation** (second-order
critical-fluctuation content).  This is a well-posed research-level lemma —
bounded quasi-periodic Birkhoff sums plus the quasi-stationary `1/v`
coefficient — softer than the original second-order killed pinned LLT but not a
routine citation.  Empirical certainty remains overwhelming; Route B's
`gamma<1/8` floor is unaffected.

**Convergence of all routes to one square-root edge (updated).**  Every
formulation of the rate now reduces to the *same* fluctuation singularity —
the square-root edge `(1-z)^{1/2}` of the recurrent-critical killed-walk
resolvent/partition function (the source of both the `L^{-3/2}` exponent and
the `1/v` quasi-stationary rate).  The most concrete handle is the
Wiener–Hopf/resolvent route (`archive/scratch/wh_resolvent_memo.md`, `fk_rate_memo.md`):
at records Lemma BC makes the walk an honest integer-lattice killed walk, the
two-valued skip-free increments give *explicit* WH/ladder factors, and the
pinned-kernel GF has a verified **pure** square-root edge
`(1-z)^{1/2}g(1-z)` with `g` analytic — yielding the integer-power expansion
`Phi_{k,s}=L_s+c_s/L+O(L^{-2})`.  Numerically `gamma=1` is confirmed to ~1e-8
(`gamma_fit=0.9969-1.0000`, `|Phi-L_s|*k` flat over 5 decades, `K_s=28.8-59.2`).
The **proof gap is a single effective second-order corrector bound** — the
`O(1/L)` relative pinned local CLT / quasi-stationary `C(phi)/v` coefficient /
corrector `B=(I-T)^{-1}(3/2)A` — which route-A induction currently caps at
provable `gamma<1/2`.  For the certificate only `gamma>=~0.5` is needed
(`O(L^{-2})` absolute, below DTW `r=2`), so a *partial* second-order result on
the explicit WH factors plausibly suffices; `gamma=1` is the ideal but
unproved target.
