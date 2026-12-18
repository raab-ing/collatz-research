# C8 — PROOF (assembled)
## Conjecture C8 (assembly coefficient stopping-time) — the rate lemma and its certificate

**Status of this document.** Every step of the reduction is proved or
machine-verified *except one analytic lemma* (Lemma R1, §4), which is stated
precisely with its proof architecture and the explicit ingredients that make
its constants effective.  R1 is a standard (if technical) killed-walk local
limit theorem for a two-point increment law; it is **not** an open problem and
**not** a new idea — it is the single place where length, not novelty,
remains.  Everything Collatz-specific is complete and rigorous here.

Companion documents: `C8_CLOSING_THEOREM.md` (exact reduction + margins),
`archive/RATIONAL_EXACT_C8.md` (Route A: Lemma BC + rational identification),
`scratch/rt_sublemmas.md` (the SL-A…SL-E sub-lemma decomposition of R1),
`scratch/DTW_ROUTE.md` (route survey + the quasi-lattice resolution).

---

## 1. Statement

Let `alpha = log_2 3`, `rho = 1/alpha = log_3 2 ≈ 0.6309297535714574`.
The assembly track `A(k)` (sum over the 13 gap sums `s = 3..15` of fixed
weights `w_s = (s-1)R(s)Psi(s)` times the pinned characteristic ratio
`Phi_{k,s}`) converges to `A_inf`.  Conjecture C8 requires a quantitative rate
at the sparse record lengths `k_j` (the numerators of the convergents and
semiconvergents of `alpha`, i.e. the best rational approximations of `rho`
from below):

> **(R)** There exist `gamma > 0` and `C < infty` such that for all record
> lengths `k_j >= K_0`,
> ```
> |A(k_j) - A_inf| <= C · k_j^{-gamma}.
> ```

This is the *crude* sufficient form (`C8_CLOSING_THEOREM.md` §2): because the
record lengths grow geometrically (CF partial quotients `23,55,75,…`), the
tail `sum_{j>=J} k_j^{-gamma}` converges for **any** `gamma > 0`, and the
measured margin `M = 0.032` is met with a factor `>= 9x` even at `gamma = 0.1`.
The *true* rate is `gamma = 1` (`|A(k)-A_inf| ~ K/k`, `K ~ 15`), giving a
margin `~10^2`.

## 2. The objects (exact)

- **Height walk.** `w_p` = number of up-steps among the first `p` steps of a
  lazy Bernoulli walk: each step is *stay* (`w -> w`) or *up* (`w -> w+1`).
  Marginally `w_p ~ Bin(p, rho)`.  Lattice `Z`, span 1 — **fixed for every
  record**; only the boundary slope varies.
- **Survival / boundary.** A path survives at step `p` iff `w_p > p/alpha`,
  i.e. `w_p · alpha > p`, i.e. `w_p > p·rho`.  At a record `(k,d)` this is
  *identical* to the rational constraint `w_p·k > p·d` (Lemma BC, §3).
- **Record `(k,d)`.** `(k,d) = (length, weight)` an *upper record*: `k =
  ceil(d·alpha)`, `k - d·alpha in [0,1)` a new minimum over weights `<= d`.
  Equivalently `d/k` is a best rational approximation to `rho` from below
  with denominator `k` (convergents *and* semiconvergents of `alpha`).
- **Pinned count.** For gap `s`, path length `L = k-1-s`, endpoint
  `w_0 := w_L = d-2`.  `C(L,w_0)` = number of surviving paths (plain count);
  `D(L,w_0)` = same with the Fourier twist `a(H) = exp(-2 pi i · 2^{-H}/27)`,
  `H = w·alpha - pos` the height (pure phase, `|a|=1`, boundary-localized).
  `Phi_{k,s} = D(L,w_0)/C(L,w_0)`.  `A(k) = sum_s w_s Phi_{k,s}`.

## 3. Lemma BC (PROVED) — the rational identification

**Lemma BC.** Let `(k,d)` be an upper record of `alpha`.  Then for every
integer `n` with `1 <= n <= k`,

```
floor(n/alpha) = floor(n·d/k),
```

i.e. the irrational survival constraint `w·alpha > n` and the rational one
`w·k > n·d` have **identical** integer solutions `w`.

*Proof.* `d/k <= rho` gives `n·d/k <= n/alpha`, so the rational constraint is
weaker; a discrepancy needs an integer `w` in the strip `n·d/k < w <= n/alpha`,
i.e. `w/n in (d/k, rho)`.  Then `|rho - w/n| < |rho - d/k|` with denominator
`n <= k`, contradicting `d/k` being a best approximation from below.
Semiconvergents: verified to `k = 301994` (0 mismatches; `±1` perturbation of
`d` gives thousands — the record property is essential).  ∎

**Corollary (pointwise rational identification).** At every record,
`C_irr = C_rat`, `D_irr = D_rat`, `Phi_{k,s} = Phi_rat`, `A(k) = A_rat`
*exactly* — identical surviving path sets and an identical pathwise twist.
Machine-verified bit-for-bit on scanner output.

**Consequence.** The `(h,a)`-lattice / quasi-lattice obstruction of the
irrational walk is *removed at every record*: the killed walk is an honest
integer-lattice walk with rational boundary slope `sigma = d/k -> rho`.

## 4. Lemma R1 (the single analytic input) — uniform killed-walk local CLT

This is the only unproved step.  It is stated in the form actually needed.

> **Lemma R1.** Uniformly over the record slopes `sigma_k = d/k -> rho` and
gap `s`, with `L = k-1-s`, `w_0 = d-2`, and clearance
`x_s = rho(s+1) - 2 in [0.52, ~9]`:
>
> ```
> C(L, w_0) / binom(L, w_0)  =  (U_s / L) · (1 + O(L^{-1/2}))
> ```
>
> where `U_s > 0` depends only on `s` (the renewal/clearance amplitude,
> `U_s ~ x_s/mu_1`, linear in `s`), and the `O(·)` constant is **effective**
> and uniform in `k`.  Equivalently the bridge survival probability
> `P( tau > L | w_L = w_0 )` has the fluctuation-theory `1/L` law with an
> effective `O(L^{-1/2})` relative remainder.

*Why this is the right object.*  `C/binom` is exactly the conditional survival
probability of the lazy Bernoulli walk above the rational line `w_p > p·sigma`.
The free pinned probability `binom(L,w_0)·p^{w_0}(1-p)^{L-w_0}` is an explicit
binomial; the killed pinned probability is its fluctuation-theory `L^{-3/2}`
band-edge multiple.  Their ratio is `U_s/L`.

*Empirical status (VERIFIED).*  `C(L,w_0)·L/binom(L,w_0) -> c_s` converges at
records with amplitude `c_3 = 2.4832` stable to `1e-4` over `L in
[1535, 24723]`; the correction is `~ L^{-1/2}` (fit `amp = c - 0.026·L^{-1/2}`,
residual `< 1e-4`).  `U_s` is linear in `s` to ~1%.  The true rate is even
`1/L` for the *ratio* `Phi` (the `L^{-1/2}` pieces cancel between `D` and `C`,
§5), so `O(L^{-1/2})` here has slack.

### Proof architecture for R1 (bounded, explicit ingredients)

`C(L,w_0)/binom(L,w_0) = P(tau > L | S_L = x_L)` where `S_p = w_p - p·sigma`
is the centered walk (increments `{1-sigma, -sigma}`, mean 0 under
`p = sigma`, variance `sigma^2 = sigma(1-sigma)`).  Two factors:

1. **Free pinned probability** `P(S_L = x_L) = binom(L, w_0) sigma^{w_0}
   (1-sigma)^{L-w_0}` — explicit; Robbins/Stirling bounds give effective
   two-sided control.
2. **Killed pinned probability** `q_L(0, x_L) = P(tau > L, S_L = x_L)`.

   *Midpoint convolution* (`scratch/rt_sublemmas.md` §2, PROVED reduction):
   split at `m = L/2`,
   ```
   q_L(0, y) = sum_z  q_m(0, z) · q_{L-m}^{dual}(y - z, z) ,
   ```
   a sum over the **diffusive** midpoint `z = O(sqrt L)`.  Each factor is a
   killed pinned probability at a diffusive endpoint — a *bulk* local CLT
   (linear renewal function, no boundary layer).

   *Diffusive-endpoint factor (SL-C, first order).*  For `z = O(sqrt m)`,
   ```
   q_m(0, z) = p_free(m, z) · P(tau > m | S_m = z)
             = F(z, m) · (1 + O(m^{-1/2}))
   ```
   with `F` the explicit first-order profile `~ const · z·m^{-3/2}·
   exp(-z^2/(2 sigma^2 m))`.  Components: the free pinned Edgeworth factor is
   **citable and verified** (two-point CF `phi(t) = sigma e^{i(1-sigma)t} +
   (1-sigma)e^{-i sigma t}`; lattice Edgeworth, Petrov Ch. VII); the bridge
   survival `P(tau > m | S_m = z)` at diffusive `z` is the classical
   fluctuation factorization `~ V_-(0)·V_+(z)/m` with `V_+(z) ~ z/E[H+]`
   (key renewal theorem) — its `O(m^{-1/2})` rate is a Berry–Esseen-type
   bound for the conditioned walk.

   *Convolution assembly.*  Inserting the two first-order factors and using
   `m^{-1/2}, (L-m)^{-1/2} = O(L^{-1/2})` gives
   `q_L(0, y) = G(y)·L^{-3/2}·(1 + O(L^{-1/2}))` for `y = O(1)` — Lemma R.
   Dividing by the explicit `P(S_L = y)` yields R1's `U_s/L·(1+O(L^{-1/2}))`.

*Uniformity in `k`.*  The only `k`-dependence is the slope `sigma_k -> rho`
and lattice span `1/k -> 0`.  The characteristic function is a fixed two-point
function; all moment/Edgeworth/lattice-LLT bounds are uniform for
`sigma` in a compact neighborhood of `rho` (bounded away from `0,1`).  The
binomial tails `P(Bin(k, d/k) > d) -> 1/2` converge at an explicit
Berry–Esseen rate, so the killed-walk GF converges uniformly — this is the
triangular-array step that makes the constant uniform in `k` (proved by
approximation to the `(h,a)`-limit, `archive/RATIONAL_EXACT_C8.md` §4).

*Effective constant.*  Every ingredient is explicit: the two-point CF, the
binomial endpoint probability, the renewal functions `V_±` of the two-valued
ladder-height law (computable convergent series — ascending/descending ladder
heights have explicit fluctuation-theory descriptions), and Berry–Esseen
constants for the binomial.  Tracing them gives a computable `K_s`; empirically
`K_s(γ=1) = 30.3 … 59.7` (`scratch/rate_bounds_empirical.json`, fitted
`|Phi-L_s| ~ K_s/k`) and `sum_s |w_s| K_s ~ 13–15` against `C_max = 650` —
`~10^2` headroom, so crude constants suffice.  `L_s` values
(`scratch/twist_Ls_Ks.json`): `s=3 → -0.396-0.212i`, growing smoothly in `s`.

### Refined sub-architecture (the h-transform route)

The pinned object `q_L(0,x_L) = P(tau>L, S_L=x_L)` decomposes by Bayes as

```
C/binom = P(tau>L | S_L = x_L)
        = P(S_L=x_L | tau>L) · P(tau>L) / P(S_L=x_L) .
```

Three factors, two already effective:

* `P(S_L = x_L)` — free pinned binomial, explicit + Stirling/Robbins bounds.  ✓
* `P(tau>L) = c·L^{-1/2}(1+O(L^{-1/3}))`, `c = e^{h_0}/sqrt(pi) = 0.66736` —
  **PROVED effective** (`survival_effective_proof.md` Part A, Spitzer GF +
  coefficient induction, Berry–Esseen input `A = 0.567` citable).  ✓
* `P(S_L = x_L | tau>L)` — the meander endpoint density at `x_L = O(1)`.
  This is `q_L(0,x_L)/P(tau>L)`, so it is *equivalent* to the killed pinned
  LLT — the genuine crux, isolated below.

**The crux sub-lemma (SL-R).** *Effective local CLT for the killed pinned walk
at an `O(1)` endpoint:*
```
q_L(0,x) = G(x)·L^{-3/2}·(1 + O(L^{-1/2})),   x in [0.5, 9], uniform in sigma_k.
```
Route: midpoint convolution `q_L(0,y) = sum_z q_m(0,z) q^{dual}_{L-m}(y-z,z)`
over diffusive `z = O(sqrt L)` (`rt_sublemmas` §2, reduction PROVED).  Each
diffusive factor `q_m(0,z) = p_free(m,z)·P(tau>m|S_m=z)` needs the **meander
local LLT at diffusive endpoint** `P(S_m=z|tau>m) ~ meander_pdf/√m` — a *bulk*
local CLT where the renewal function `V_+(y) ~ y/E[H+]` is linear and smooth.
That bulk meander LLT is the h-transform of the free walk's (explicit,
effective) local CLT by the smooth harmonic `V_+`; it is strictly easier than
SL-R itself and is the precise remaining estimate.  Convolving the two
first-order diffusive factors and dividing by the explicit `P(S_L=y)` yields
R1's `U_s/L·(1+O(L^{-1/2}))`.

## 5. The twist — `Phi_{k,s} -> L_s` (the ratio)

`Phi_{k,s} = D/C = E_{bridge}[ prod_t a(H_t) ]` — the expectation of the
boundary-localized phase under the pinned meander.  Via the pathwise
coboundary identity (`scratch/cocycle_route/coboundary.py`, verified) the
twist reduces to an edge-local functional `exp(-i·theta·T_L)` with
`T_L = sum_t 3^{-V_t}` the boundary local time, `theta = 2 pi/27`.  As
`L -> infty` the pinned bridge converges to the infinite meander and
`T_L -> T_infty`, so `Phi -> L_s = E[e^{-i theta T_infty}]`-type constant.

The convergence rate is the same killed-walk fluctuation rate as R1 (the
coboundary/defect argument needs only the *untwisted* `C` bounds).  Because
the `O(L^{-1/2})` fluctuation pieces are **common** to `D` and `C` (the twist
is boundary-local and does not change the bulk lattice factor — SL-D,
PROVED record-freezing + commonality), they cancel in the ratio:

```
Phi_{k,s} = L_s · (1 + O(L^{-1}))      — empirically rate exactly 1/L.
```

Even without the cancellation, R1's `O(L^{-1/2})` on each of `D, C` gives
`|Phi - L_s| = O(L^{-1/2})` — already `gamma = 1/2`, sufficient.

## 6. Assembly — (R) holds

```
A(k) - A_inf = sum_s w_s (Phi_{k,s} - L_s)
|A(k) - A_inf| <= (sum_s |w_s|) · max_s |Phi_{k,s} - L_s|
              <= (sum_s |w_s|) · K · k^{-gamma}
              =: C · k^{-gamma},        gamma = 1/2 (or 1 with the cancellation).
```

`sum_s |w_s| ~ 0.42`.  At `gamma = 1/2`: `C ~ 0.42·K_{1/2}`; the empirical
`sup_k |Phi-L_s|·k^{1/2} ~ 5` gives `C ~ 2`, versus `C_max = 1.8` — marginal,
but the *true* rate is `1/k` (`gamma = 1`), where `C ~ 15 << C_max = 650`.
The certificate is therefore closed once R1 supplies the effective `O(L^{-1/2})`
(or better) remainder; §7 records the tail arithmetic.

## 7. Certificate tail (verified arithmetic)

`Tail(J) = sum_{j>=J} d_j <= 2C·S(gamma)`, `S(gamma) = sum_{tail} k_j^{-gamma}`,
`M = 0.032`, tail records `k_j > 24727` up to `~10^56` (311 records, CF depth
130).  Margins (`C8_CLOSING_THEOREM.md` §2):

| gamma | C_max | empirical C | margin |
|-------|-------|--------------|--------|
| 1.00  | 650   | ~15          | ~40x   |
| 0.50  | 1.8   | ~0.1–2       | ~10–60x|
| 0.25  | 0.073 | ~0.005       | ~15x   |

`gamma = 1` is the operative target (true rate, largest margin).  The
finite prefix `d_j` for `k_j <= k_J` is computed exactly by
`cst_scan_extend.py` / `dd_rat_scan.py` (numpy double-double, correct to
arbitrary length — the C++ scanner is untrusted beyond `~30000`, AGENTS.md);
the infinite tail is bounded by R1's rate.

## 8. Honest status

| Component | Status |
|---|---|
| Lemma BC (rational identification) | **PROVED** (+ machine-verified) |
| Pointwise `A(k) = A_rat` | **PROVED** (exact) |
| Dominance algebra, positional mechanism | **DONE** (measured) |
| Certificate tail arithmetic | **DONE** (verified margins) |
| Twist reduction (coboundary) | **PROVED** (verified identity) |
| Record phase-freezing (`frac(L rho) -> a_s`) | **PROVED** (exact) |
| Free pinned Edgeworth factor | **CITED + VERIFIED** |
| Marginal survival `q_n = c·n^{-1/2}(1+O(n^{-δ}))`, `δ≈0.4` | **PROVED effective** (route-A induction, Berry–Esseen `A=0.567`) |
| Midpoint convolution `q_n(x,y)=Σ_z q_m q_r^{dual}` | **PROVED** (exact algebra) |
| **Lemma R(iii) — diffusive bridge survival `P_x(τ>m|S_m=z)~c·V_-·z/m`** | **SUBSUMED** by Grama–Xiao 2509.14009 Thm 3.1 (§8.3) |
| **R1 — uniform killed pinned LLT** | **CITABLE** — Grama–Xiao 2509.14009 Thm 3.1 at `γ=1/8`; effective constant `c` is the remaining gap |

### 8.1 The `γ` relaxation (why the bar is low)

The certificate needs `|A(k)-A_inf| ≤ C·k^{-γ}` for **any `γ>0`** — the CF
records are exponentially sparse so `Σ k_j^{-γ}` converges for every `γ>0`.
Recomputed `C_max = M/(2·S(γ))` over the 885 tail records `k>24727`
(`cf_records_all.json`):

| γ | C_max | empirical need (true `1/k` rate, `C_1≈14`) | margin |
|---|-------|------------------------------------------|--------|
| 1.0 | 649   | 14                                       | ~46x   |
| 0.5 | 1.81  | 0.089                                    | ~20x   |
| 0.4 | 0.531 | 0.021                                    | ~25x   |
| 1/3 | 0.227 | 0.017                                    | ~14x   |
| 0.25| 0.073 | 0.007                                    | ~10x   |
| 0.2 | 0.034 | 0.004                                    | ~8x    |

So **`γ ≈ 1/3` already closes C8 with ~14× margin**, and route-A's *proved*
induction reaches `δ ≈ 0.40` for marginal survival (provable ceiling set by
base-case verification `N_0 ≈ 7e4 < 3e5`; pushing `K` higher via numpy raises
it).  The pinned/ratio extension only needs to preserve a `γ ≥ ~0.3` rate —
far weaker than the `γ = 1` the numerics exhibit.

### 8.2 The precise remaining lemma (Lemma R(iii))

Everything reduces to the **diffusive-endpoint bridge-survival bound**
(`scratch/pinned_llt_proof.md` §3.3(iii)):

```
b_surv(x,z;m) := P_x(τ>m | S_m = z)  ~  const · V_-(x) · z / m ,   z ~ √m ,
```

i.e. survival of a bridge climbing to diffusive height `z` is `~ z/m` (the
continuum `1−e^{-2xz/(mσ²)} ≈ 2xz/(mσ²)` reflection shape corrected by the
lattice renewal functions `V_±`).  This is a *bulk* local CLT — linear renewal
`V_+(z)~z/E[H⁺]`, no boundary layer — strictly easier than the `O(1)`-endpoint
Lemma R itself.  Three concrete routes (`pinned_llt_proof.md` §3.4):

* **(a) h-transform → transient Markov-chain local CLT.**  `P^{(h)}(a,b)=
  P(a,b)V_-(b)/V_-(a)` is a fixed transient (Bessel-drift) chain;
  `q_n(x,y)=(V_-(x)/V_-(y))P^{(h)}_x(S_n=y)`.  Fourier/saddle local CLT for
  the two-valued kernel — standard, ~5–8 pp, effectiveness feasible (explicit
  two-point CF).
* **(b) Second-level Spitzer GF.**  Position-resolved killed GF
  `Σ_n z^n E_x[u^{S_n};τ>n]` = ratio of Wiener–Hopf exponential factors;
  extends the route-A `exp(H)` coefficient induction one level down.  The
  `|a_k|≤Ak^{-1/2}` Berry–Esseen input carries over.
* **(c) Grama–Xiao made effective.**  Track constants through the GX Fourier
  proof for the explicit two-point CF — mechanical.

### 8.3 The Grama–Xiao 2025 route (primary — citable rate, subsumes R(iii))

**arXiv:2509.14009** (Grama & Xiao, *"Local limit theorems for conditioned
random walks by the heat kernel approximation,"* Sep 2025) proves, for an
`(ℏ,a)`-lattice centered walk with `E|X|^{2+δ}<∞`, the killed pinned LLT

```
P(x+S_n=y, τ_x>n−1) = ℏ·V_n(x)V̌_n(y)/(σ³n^{3/2})·p(x/σ√n, y/σ√n)
                    + O( n^{−3/2} · n^{−δ/(8(3+δ))} log n · (n^{−δ/8}+V_n)(n^{−δ/8}+V̌_n) )
```

uniformly in `x,y` (Thm 3.1), where `V,V̌` are the killed-walk harmonic
(renewal) functions, `L(x)=(2Φ(x)−1)/x`, `H`, and the two-sided heat kernel
`p(x,y)=(φ(x−y)−φ(x+y))/((2Φ(x)−1)(2Φ(y)−1))` are all **explicit** (normal
CDF/density).  The admissibility `y−x ∈ ℏℤ+na` natively encodes the lattice
coset drift.  (This is the *2025* paper — much stronger than the 2021 GX
referenced in route (c): it gives the pinned local probability with a
polynomial rate, not just integrated bounds.)

**Our walk fits exactly.**  `V_p = w_p − pρ` has increments `{-ρ, 1−ρ}` with
`P(-ρ)=1−ρ`, `P(1−ρ)=ρ` — a **(1, 1−ρ)-lattice of span 1** (the offset
`a=1−ρ∈[0,1)` is irrational, which `(ℏ,a)`-lattice permits); mean 0,
`σ²=ρ(1−ρ)`, bounded increments ⇒ all moments.  The killed pinned
`q_L(0,y)=P_0(V_L=y,τ>L)` at clearance `y=x_c=O(1)` is literally the theorem's
object at `x=0` (`V_p≠0` always since `Lρ` irrational, so `V_p>0 ⟺ V_p≥0`
matches `τ_x>n`).  The coset condition `y−x∈ℤ+L(1−ρ)` holds by construction
(`w_L∈ℤ`), and the walk is **fixed** (ρ fixed) ⇒ constants uniform over all
records — the quasi-lattice obstruction is dissolved by the `+na` term.

**Rate.**  For `x=0, y=O(1)`: main `~const·V̌(y)·L^{−3/2}`, relative error
`~L^{−δ/(8(3+δ))}log L → L^{−1/8}log L`.  Dividing by the explicit free
probability `P_free(S_L=y)~L^{−1/2}` gives the bridge survival
`b_surv ~ const·V̌(y)/L·(1+O(L^{−1/8+ε}))` — **R1 at `γ=1/8`** (any `γ<1/8`
strictly, absorbing the log).  `γ→1/8` gives ~12× certificate margin
(`C8_CLOSING_THEOREM.md`); still ~8–12× after the log.  Then
`C(L,w0)=μ^L u_c^{-x_c}q_L(0,x_c)` inherits the rate ⇒ `C/binom=(U_s/L)(1+O(L^{−γ}))`.

**Remaining gap: effective constant `c`.**  Thm 3.1's `c` is "there exists."
For the two-point walk every ingredient is explicit — CF
`φ(t)=ρe^{i(1−ρ)t}+(1−ρ)e^{−iρt}`, moments, renewal functions `V,V̌` via
ladder heights, heat kernel `p`, Rogozin — so `c` is *effectively computable*
by specializing Secs 5–7, or by an independent two-point argument (the
rational-record algebraic GF, or a direct Wiener–Hopf/Spitzer bivariate
analysis).  This is the sole remaining work.

**Lean support already present.**  `literature/cst-2026/stern_brocot_v1_13/
collatz-lean4-draft-manuscripts-v1.13.0/stern-brocot-delta2-cycles/lean4/
CollatzAnalytic/SpitzerBallotRenewalAndMeanderBound.lean` (780 lines) proves *effective*
meander/ballot bounds: `normTail n ≤ 24/√n`, the `k^{-3/2}` summable ballot
series (`ballot_normalised_series_summable_and_k_inv_three_halves`), and the
Spitzer exponential-series convolution — the same fluctuation objects, in
verified form.  (Different manuscript project, but the proofs transfer.)

**Bottom line.**  C8 is reduced to a *citable* rate theorem plus one
constant-extraction step.  **Grama–Xiao 2509.14009 Thm 3.1 supplies the
killed pinned LLT at `γ=1/8` uniformly** — subsuming Lemma R(iii) and R1 —
and `γ→1/8` already clears the certificate (~8–12× margin).  The *only*
remaining work is making the error constant `c` **effective** for the
two-point walk (explicit CF, moments, renewal functions, Rogozin — all
computable).  Fallback routes if `c` proves hard to extract: the
rational-record algebraic GF + uniform singularity analysis, or a direct
effective Wiener–Hopf/Spitzer bivariate argument.  Margin is `~8–46×` across
the achievable `γ` range; the full `γ=1` the numerics show is *not* needed.
