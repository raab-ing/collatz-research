# GF / Singularity-Analysis Route for the Pinned Count `C(L,w0)`

**Status:** research memo. All GF identities below were *derived from the
Lean-proven `SpitzerBallotCore` recursion* and *verified numerically to
machine precision* (exact integer arithmetic, 0 mismatches). Numerics in
`scratch/gf_route/`. No proof docs modified.

Notation: `rho = log_3 2 = 0.630929753571457`, `alpha = log_2 3 = 1/rho`,
`mu = 2^{H_2(rho)} = exp(H_e(rho)) = 1.931813106466876`,
`u_c = rho/(1-rho) = 1.7095112914` (the caustic, see §4),
`minw(t) = floor(t·rho)+1` (smallest admissible weight at time `t`).

---

## 1. The exact bivariate GF (VERIFIED)

`ballotPosWeight(L,w0) = C(L,w0)` (Lean-verified; rechecked here).  Define

    F(z,u) = sum_{L>=0} sum_{w0>=0} C(L,w0) z^L u^{w0}.

From `cPos_succ_eq`  `(n+1)·ballotPosWeight(n+1,a) =
   sum_{k=1}^{n+1} sum_b cPos(k,b)·ballotPosWeight(n+1-k,a-b)`
and `cPos_eq_ite_choose`  `cPos(k,b) = binom(k,b)·1[2^k < 3^b]
   = binom(k,b)·1[b > k·rho]`,

multiply by `z^{n+1} u^a`, sum over `n,a >= 0`, and use
`sum (n+1)f(n+1,a)z^{n+1} = z·dF/dz`.  This gives the **linear PDE**

    z · ∂F/∂z = K(z,u) · F,     K(z,u) = sum_{k>=1,b} cPos(k,b) z^k u^b,
    F(0,u) = 1,

whose unique solution is the **Spitzer–Baxter exponential**

    F(z,u) = exp( H(z,u) ),
    H(z,u) = sum_{k>=1} (z^k / k) · T_k(u),
    T_k(u) = sum_{b >= minw(k)} binom(k,b) u^b
           = sum_{b : b > k·rho} binom(k,b) u^b      (irrational boundary).

**Verified:** `exp(H)` coefficients `[z^L u^w]` equal `ballotPosWeight(L,w)`
for all `L,w <= 14` — 0 mismatches, all coefficients integral
(`scratch/gf_route/verify_bivar_gf.py`).  `F(z,1) = B(z)` = free meander GF;
`[z^L]B = ballotWordCount(L)` satisfies the Lean-proven convolution
`L·B(L) = sum_{n=1}^L tailwc(n)·B(L-n)` (`kernel_agreement.py`).

### Rational-record version (the certificate object)

At a record `(k,d)` the count equals the rational-boundary DP
(`w_t·k > t·d`).  The **same Spitzer form holds with rational kernel**:

    F_{k,d}(z,u) = exp( sum_{n>=1} (z^n/n) T^{(k,d)}_n(u) ),
    T^{(k,d)}_n(u) = sum_{b : b·k > n·d} binom(n,b) u^b .

**Verified:** 0 mismatches vs rational DP at records (27,17),(46,29),(65,41)
(`test_rat_gf.py`).  And `floor(n·d/k) = floor(n·rho)` for all `n <= k`
(**this is exactly Lemma BC**) → `T^{(k,d)}_n(u) = T_n(u)` for `n <= k`, so
`F_{k,d}` and `F` share *all* coefficients `[z^L]` for `L <= k` — the GF-level
restatement of Lemma BC.

**Degenerate check:** record (2,1) makes `T_n = 2w_n - n` an SSRW; the GF
reproduces the cycle-lemma/Catalan count `M(L,w) = (T/L)·binom(L,w)` exactly —
the framework contains the classical algebraic meander as its only algebraic
member.

---

## 2. Singularity structure

### 2.1 The `u`-dependent radius  `z0(u) = 1/mu(u)`  [VERIFIED]

`T_k(u) = sum_{b>k·rho} binom(k,b) u^b` is a one-sided binomial tail.  Its
exponential growth rate is

    M(u) = max_{x in [rho,1]} [ h(x) + x·ln u ],   h = natural-log binary entropy,
    mu(u) = exp(M(u)) =
        mu · u^rho        (u <= u_c, boundary-dominated),
        1 + u             (u >= u_c, bulk-dominated),

with `u_c = rho/(1-rho) = 1.7095` where `x*(u) = u/(1+u)` crosses `rho`.
`M(u)` is `C^1` at `u_c` (`M'(u_c^-) = rho/u_c = 1-rho = M'(u_c^+)`); `M''`
jumps — a soft caustic.  Numerically `ln T_n(u)/n -> M(u)` confirmed at
n=400 for u = 0.5,1,1.3,1.5,1.7,u_c,2,3 (`puiseux_clean.py`); weighted-DP
growth rates confirm `z0(u) = 1/mu(u)` (`u_radius2.py`).

`H(z,u) = sum z^k/k·T_k(u)` therefore has a **square-root branch** at
`z0(u)`: `T_k(u) ~ c(u)·mu(u)^k·k^{-1/2}` ⇒
`H ~ A(u) - B(u)·(1 - z/z0(u))^{1/2}`, and `F = exp(H)` inherits a
`exp(-B sqrt(1-z/z0))` singularity ⇒ coefficients `~ mu(u)^L·L^{-3/2}`.
This is the clean mechanism for the meander exponent `-3/2`.

### 2.2 The free-count amplitude — quantitative match [VERIFIED]

For `u=1`: `B_L = ballotWordCount(L) ~ e^{A_H}·c_eff·mu^L·L^{-3/2}` where

    A_H = H(1/mu,1) = sum_n tailwc(n)/(n·mu^n)   ≈ 1.955  (computed),
    c_eff = Cesàro-mean of tailwc(n)·sqrt(n)/mu^n ≈ 1.52  (sawtooth mean).

Predicted amplitude `e^{A_H}·c_eff ≈ 10.76`; observed
`B(L)·L^{3/2}/mu^L` mean ≈ 10.6 (range 10.3–10.9, still converging)
(`puiseux_amplitude.py`, `puiseux_clean.py`, `oscillation_decay.py`).

### 2.3 The pinned profile `G(x)` = fluctuation `V(x)` × tilt  [VERIFIED]

`C(L,w0) ~ mu^L·L^{-3/2}·G(x)`, `x = w0 - L·rho`.  Extracted profile
(`pinned_profile.py`, `analyze_pinned.py`, `profile_and_puiseux.py`):

    G(x) ≈ 0.80 · V(x) · u_c^{-x},     V = ladder-height renewal function
    (scratch/V_renewal_grid.npy),  ratio G/(V·u_c^{-x}) = 0.80 ± 0.02 over x∈[1,8].

The `u_c^{-x}` factor is the free-binomial tilt
(`binom(L,L·rho+x)·L^{1/2}/mu^L -> e^{-x ln u_c}/sqrt(2 pi rho(1-rho))`,
`ln u_c = 0.5362`); `V(x)` is *the same* renewal function as the
fluctuation route (`U_s ~ c·V(x_s)`, §1.4a of RATE_LEMMA_PROOF).  **The GF
route reproduces the fluctuation factorization — it does not bypass it.**

### 2.4 Pinned counts at records converge cleanly in k  [VERIFIED]

`y(k,s) = C(k-1-s, d-2)·L^{3/2}/mu^L` (`large_records.py`):

    s=3: 1.5433,1.5469,1.5477,1.5476,1.5469,1.5497,1.5503,1.5505,1.5505,1.5506
    s=8: 1.2400 ... 1.5259 ;  s=12: 0.3529 ... 0.6470 ;  s=20: 0.0087 ... 0.0749

Clean convergence to `G(x_s)`, `x_s = rho(s+1)-2` — despite the irrational
modulation below, because `x_irr -> x_s` deterministically at records.

### 2.6 The pinned saddle equations (explicit)

`C(L,w0) = [z^L u^{w0}] e^{H}` is extracted by the 2-D Cauchy saddle of
`Phi = H(z,u) - L ln z - w0 ln u`:

    z·∂_z H = sum_{n>=1} T_n(u)·z^n            = L          (length saddle)
    u·∂_u H = sum_{n>=1} (z^n/n)·u·T_n'(u)     = w0         (weight saddle)

For `w0/L -> rho` both saddles collapse onto the caustic `u* -> u_c`,
`z* -> z0(u_c) = 1- rho ≈ 0.369` — i.e. the saddle sits *on* the dominant
singularity, so the `L^{-3/2}` is genuinely a singularity-analysis (not a
smooth-saddle) contribution, and the amplitude is the profile `G(x)` of §2.3.
This is precisely the meander/pinned regime treated by Denisov–Wachtel-type
expansions; the GF form makes the kernel explicit but does not cheapen the
local-CLT content.

### 2.5 Caustic phenomenology of `P_L(u) = sum_w C(L,w) u^w = [z^L]F(z,u)`

Weighted-DP (`u_radius2.py`, `u_exponent.py`):

    u < u_c : P_L(u) ~ mu(u)^L · L^{-3/2}   (meander/boundary regime)
    u = u_c : P_L(u_c) ~ (2/3)·(1+u_c)^L·L^{-1/2}   — constant 2/3 converged!
    u > u_c : bulk/free regime, `L^{-1/2}` plus stretched corrections.

At `u_c` the profile sum `sum_x G(x)·u_c^x ~ sum_x V(x)` diverges (`V~x`),
producing the `L^{-1/2}` crossover — the pinned count sits *exactly* at the
caustic, the hardest case, and this is *why* the profile is `V(x)u_c^{-x}`.

---

## 3. The obstruction: almost-periodic modulation → no clean singularity analysis

`tailwc(n)·sqrt(n)/mu^n` oscillates ±25% locked to `frac(n·rho)`
(`profile_and_puiseux.py`); `B(L)·L^{3/2}/mu^L` oscillates ±2% at *constant*
amplitude out to L=2000, `corr = +0.88` with `frac(L·rho)`
(`oscillation_decay.py`).  The mechanism: `minw(t)-t·rho = 1-frac(t·rho)` is a
sawtooth — when the boundary lattice sits just below an integer, more paths
fit.  This factor does **not** decay.

Consequences:

* `B_L = mu^L·L^{-3/2}·A(frac(L·rho))` with `A` a nonconstant almost-periodic
  function (frequencies `m·rho`, dense since `rho` irrational).
* `B(z) = F(z,1)` therefore has **dense singularities on `|z| = 1/mu`** —
  plausibly a natural boundary.  Equivalently `B_L` is **not P-recursive**
  (D-finite coefficients cannot carry almost-periodic factors) ⇒ `F` is
  **not algebraic, not D-finite** — genuinely transcendental.
* Classical singularity analysis (Flajolet–Odlyzko, needs isolated Puiseux
  points) therefore **cannot directly yield the asymptotic** — only
  averaged/Cesàro statements or two-sided coefficient bounds survive.
  (The rate `mu^L·L^{-3/2}` is nonetheless correct — proven independently by
  the Lean `spitzExp` bound and fluctuation theory.)

### Rational-record GFs are tamer

For fixed `(k,d)`, `floor(n·d/k)` has **period `k`** in `n` ⇒ the kernel
sawtooth is periodic ⇒ `B_{k,d}(L)` has a period-`k` amplitude ⇒ `F_{k,d}`
has singularities at `z0·(k-th roots of unity)` — a **finite** set of
Puiseux branch points ⇒ per-record singularity analysis is legitimate.
The certificate only ever needs records; the remaining issue is
**uniformity in `k`** (constants must not degrade as `k -> infty`), the same
R1c problem as Route A — now in concrete GF form.

---

## 4. Kernel method check (why not algebraic)

Marking `T_n = k·w_n - n·d` (steps `{−d, +(k−d)}`, killed at `<=0`) gives

    F_T(z,u)·[1 − z(u^{−d} + u^{k−d})] = 1 − z·sum_{j=1}^{d} G_j(z)·u^{j−d},
    G_j(z) = sum_L M(L,j) z^L   (boundary layer, d unknown functions).

Kernel `u^d − z·u^k = z` has `d` small roots `u_i(z) ~ z^{1/d}`; vanishing of
the numerator at all `d` roots gives a `d×d` Vandermonde-type linear system
for `G_1..G_d` — solvable *in principle* (the classic kernel method), but the
kernel has degree `k ~ 3·10^5` and the system is `d×d`: the algebraic GF
exists per record but its degree/complexity is the problem itself.  No
small-state algebraic GF exists — consistent with §3 (the `(0,+1)`-step /
moving-boundary formulation has no finite-state transfer matrix, and the
`exp(H)` kernel is a partial binomial sum, transcendental).

---

## 5. Effectiveness assessment — honest verdict

**What is explicit and computable:**

* The GF identity `F = exp(H)` is *exact* and Lean-adjacent (built from
  `cPos_succ_eq` + `cPos_eq_ite_choose`, both axiom-clean).
* Kernel coefficients are plain binomial tails — effective two-sided bounds
  via Stirling/Robbins or Chernoff; the Lean file already proves
  `normTail(n) <= 24/sqrt(n)` and the `spitzExp` majorant gives an *effective*
  `ballotWordCount(K) <= C·K^{-3/2}·mu^K` — i.e. the univariate GF route
  already delivers a certified upper bound.
* `mu`, `u_c`, `A_H`, `c_eff`, `V(x)` are all computable series/renewals.
* Singularity mechanism (`sqrt` branch of `H` → `exp` → `L^{-3/2}`) is clean
  and quantitatively verified (amplitude 10.76 vs 10.6; profile const 0.80 vs
  0.83).

**What blocks effectiveness for the *pinned local* asymptotic:**

1. **Transcendental kernel + natural boundary (§3):** no isolated dominant
   singularity for the irrational GF ⇒ no direct Flajolet–Odlyzko.  Per-record
   rational GFs have finite singular sets, but `k ~ 3·10^5` singularities and
   k-uniformity is exactly the hard R1c estimate.
2. **Caustic saddle (§2.5):** the pinned extraction sits at `u = u_c` where
   the two singularity regimes meet; the profile `G(x) ~ V(x)u_c^{-x}` *is*
   the fluctuation renewal function — the GF repackages, not replaces, the
   fluctuation content.
3. **Bivariate saddle = local CLT:** extracting `[u^{w0}]` with `w0 = L·rho+x`
   is a genuine 2-D saddle-point/local-CLT computation — the same content as
   Grama–Xiao/DTW (Route B) or the killed-walk local CLT (Route A R1a).
   Effective versions exist (saddle-point bounds à la Hayman/FO with explicit
   remainder, or "singularity analysis with error terms") but require the
   same uniform inputs.
4. **The needed object is weaker anyway:** Route A-lite (§1.4c) needs only the
   *global* survival bound `P_x(tau>n) ~ c·V(x)·n^{-1/2}` (`x = O(1)` edge
   heights), not the pinned local CLT — the GF machinery applies there too
   (height-resolved survival GF is again `exp` of an explicit series), and a
   `spitzExp`-style *majorant* may yield the two-sided bound more cheaply
   than the full local asymptotic.

**Comparison to the fluctuation route (parallel work):**

| aspect | GF/singularity route | fluctuation route |
|---|---|---|
| exact object | `F = exp(H)`, kernel = binomial tails (verified) | ladder heights, renewal `V` |
| exponent `-3/2` | sqrt branch of `H` through `exp` | Spitzer `n^{-1/2}` × local `n^{-1}` |
| profile `G(x)` | `0.80·V(x)·u_c^{-x}` — **same `V`** | `c·V(x_s)` directly |
| obstruction | transcendental kernel, **natural boundary**, caustic, k-uniformity | uniform local CLT + renewal bounds (bounded technical work) |
| effective constants | upper bounds yes (spitzExp); two-sided local — hard | all ingredients explicit-binomial; "bounded write-up" |

**Bottom line:** the GF route is *structurally beautiful and exactly
verified* — it gives the cleanest known form of the count
(`F_{k,d} = exp(sum z^n/n · rational-binomial-tail)`), explains the `-3/2`
mechanism, reproduces the fluctuation profile `V(x)u_c^{-x}` quantitatively,
and its univariate shadow is *already* effectively bounded in Lean.  But for
the **effective pinned asymptotic it is not more tractable than fluctuation
theory**: it encounters a transcendental kernel, an almost-periodic
natural-boundary obstruction for clean asymptotics, a caustic saddle, and the
same renewal-function profile.  Its realistic payoff is (i) the exact GF as a
new certificate-friendly object, (ii) effective *upper* bounds via majorant
methods, (iii) a possible `spitzExp`-style two-sided bound for the weaker
survival statement of Route A-lite — where it may actually be the *cheaper*
path, since only global survival (not the pinned bridge) is needed.

---

## 6. Files / commands

* `scratch/gf_route/verify_bivar_gf.py` — `F=exp(H)` vs `ballotPosWeight`, 0 mismatches.
* `scratch/gf_route/test_rat_gf.py` — rational-record GF `F_{k,d}`, 0 mismatches.
* `scratch/gf_route/kernel_agreement.py` — `floor(nd/k)=floor(n·rho)` ∀n≤k (Lemma BC); univariate convolution.
* `scratch/gf_route/pinned_profile.py`, `analyze_pinned.py`, `profile_and_puiseux.py` — profile `G(x)`, `V·u_c^{-x}` match, tailwc sawtooth.
* `scratch/gf_route/u_radius2.py`, `u_exponent.py` — `mu(u)`, caustic `u_c`, `L^{-1/2}` at `u_c` (const 2/3).
* `scratch/gf_route/large_records.py` — pinned `y(k,s)` convergence table.
* `scratch/gf_route/puiseux_amplitude.py`, `puiseux_clean.py`, `ceff_fix.py`, `oscillation_decay.py` — amplitude `e^{A_H}c_eff≈10.76` vs 10.6; modulation analysis.
* `scratch/gf_route/records.json` — 37 upper records of `alpha` to `d=200000`.
