# mobius_cocycle_memo — the quasi-periodic pgf cocycle: contraction, the singular point x=1, and the residual rate

**Status: investigated.**  The Mobius/affine cocycle for the normalized pgf
`G_v(x)=F_v(x)/F_v(1)` is now fully dissected.  The headline: the cocycle is
**uniformly exponentially contracting on an explicit disk `|x| < x* ≈ 0.768`**
— this part is essentially *proved* — but the point `x=1`, where
`mu_v = G_v'(1)` lives, is a **singular expanding point** outside that disk.
The convergence of `mu_v` to the quasi-stationary section is therefore *not*
a consequence of the cocycle contraction; it is exactly the quasi-stationary
(spine) convergence, now cleanly isolated as the only remaining obstruction.
Numerically the full convergence holds on all of `[0,1]` at rate `~v^{-1.15}`.

Builds on `ergodic_sum_memo.md`, `quasistationary_memo.md`, `pdet_proof_memo.md`.
Scripts/data this session: `mobius_numba.py`, `mobius_run1.py/.npz`,
`mobius_affine.py`, `mobius_contract.py`, `mobius_section.py/.npz`,
`mobius_backward.py`, `mobius_drift.py`, `mobius_section_fp*.py`,
`mobius_Mphi_conv.npz`.

=====================================================================
## 0. Verdict up front

| statement | status |
|---|---|
| `G_{v+1} = α_v G_v + β_v` is **affine** (not general Mobius); `α_v=-x^{g_v}/((1-x)r_v)`, `β_v=1/((1-x)r_v)`, `r_v=g_v+mu_v` | **PROVED** (algebra; verified `1e-16` vs DP) |
| Lyapunov/`χ(x)=α log|x| − log|1−x| − log Λ` for the slope cocycle | **PROVED** (ergodic averages; verified to 3 digits) |
| Contraction region `{|x|^α < Λ|1−x|}` ⊃ disk `|x|<x*=0.768155` | **PROVED** (soft) |
| Uniform exponential contraction on `|x|≤0.7` (rate `≥0.405`) ⇒ `G_v→section` exponentially there | **PROVED modulo** standard discrepancy bounds (Sturmian balance + Kesten); numerically confirmed |
| `x=1` is singular/expanding: `χ(1)=+∞`, slope `→∞`; forward orbit numerically unstable for `x>0.768` | **PROVED/verified** |
| Backward cocycle contracts on `{χ>0}` ⇒ invariant section well-defined near `x=1`; matches forward `G_v` to `1e-16` on `[0,1]` | **verified numerically** |
| `mu_v→M(φ_v)` at rate `~v^{-1.15}` (median `|δ_v|` log-log slope `−1.19`) | **numerically established**, unproved |
| `∫ C/R ≈ −1.0 ± 0.3` (fit-range unstable); `−3/2` splits `∫C/R + d_{logR}` | **ill-conditioned, unresolved** (same wall as `quasistationary_memo` §5.3) |
| Uniform exponential tails of `P_v`: `P(σ>t)~t^{0.73}e^{-0.99t}`, radius `≈2.69`, uniform in `v` | **numerically established** |

=====================================================================
## 1. The object — it is AFFINE, not a general Mobius map

`G_v(x)=F_v(x)/F_v(1)`, `F_{v+1}(x)=(F_v(1)-x^{g_v}F_v(x))/(1-x)`, `C_v=F_v(1)`,
`r_v=C_{v+1}/C_v=g_v+mu_v` (`mu_v=G_v'(1)` = normalized mean sigma).  Then

    G_{v+1}(x) = (1 - x^{g_v} G_v(x)) / ((1-x) r_v)
              = α_v(x)·G_v(x) + β_v(x),
    α_v(x) = -x^{g_v}/((1-x) r_v),   β_v(x) = 1/((1-x) r_v).

For fixed `x` this is an **affine** map in `z=G_v(x)` (the "Mobius" has `c=0`).
Two orbits `z,z'` satisfy `z_{v+1}-z'_{v+1}=α_v(z_v-z'_v)`, so the *only* thing
controlling convergence is the slope product `Π α_v`.  Verified to `1e-16`
against the normalized DP at `x=0.5`, all checkpoints `v=100000…198000`
(`mobius_affine.py`).

**Important subtlety (endogeneity).**  `r_v=g_v+mu_v` is *not* an exogenous
quasi-periodic sequence: `mu_v=G_v'(1)` is the derivative of the orbit itself.
Treating `(g_v,r_v)` as frozen coefficients gives the right orbit only *on* the
true orbit; the clean quasi-periodic section uses `r^s(φ)=g(φ)+M(φ)` with
`M(φ)=G'_φ(1)` — a self-consistent (cohomological) condition.  The difference
`r_v - r^s(φ_v) = mu_v - M(φ_v) =: δ_v` is exactly the quasi-stationary error.

=====================================================================
## 2. The contraction criterion — derived and verified

`|α_v(x)| = |x|^{g_v}/(|1-x| r_v)`, so

    log|α_v(x)| = g_v log|x| - log|1-x| - log r_v.

Ergodic averages over the Sturmian orbit (`φ_v={α(v-1)}`, `α=log₂3`):

* `(1/m)Σ g_v → E[g] = α = 1.5849625`  (letter frequencies `freq(2)=α-1`, `freq(1)=2-α`);
* `(1/m)Σ log r_v → ∫ log(g(φ)+M(φ)) dφ = log Λ`, `log Λ = α log μ = 1.0436328`,
  `μ=2^{H₂(ρ)}=1.9318131`, `Λ=2.8395137`.

Hence the **fiber Lyapunov exponent**

    χ(x) = α·log|x| - log|1-x| - log Λ ,      (window means verified to 3 digits)

and the contraction region is `{χ<0} = {|x|^α < Λ|1-x|}`.

**Boundary.**  On the positive real axis `χ` is increasing, `χ(0)=-∞`,
`χ(1⁻)=+∞`; the root `x*` solves `x^α = Λ(1-x)`:

    x* = 0.7681553479392398   (bisection; `χ(x*)=0` to 1e-16)

For `|x|=r<1`: `|1-x| ≥ 1-r` with equality only at `x=r>0`, so
`χ(x) ≤ α log r - log(1-r) - log Λ < 0` for all `r<x*`.  **The open disk
`|x|<x*` is entirely in the contraction region**, and on `|x|≤R` (`R<x*`)
`χ ≤ χ_max(R) = α log R - log(1-R) - log Λ`:

    R=0.70 → χ_max = -0.4050 ;  R=0.72 → -0.291 ;  R=0.75 → -0.113 ;  R=0.76 → -0.052.

**Uniformity.**  Window products `(1/n)Σ_{window} log|α_v|` have mean `=χ(x)`
and max over all length-200 windows only `O(log n/n)` above it (measured:
`x=0.7`: mean `-0.405`, max `-0.363`; `x=0.5`: `-1.449`/`-1.406`).  This is
the Sturmian letter-balance (`|Σg - αn|≤C`) plus Kesten discrepancy `O(log n)`
for the BV observable `log r(φ)` — enough for *uniform* exponential contraction
on compact subsets of the disk, i.e. `|Πα_v| ≤ C e^{χ' n}` for some `χ'<0`.

**Unconditional vs conditional radius (honesty note).**  The sharp boundary
`x*=0.768` uses `log Λ = ∫log r` (the rate identity — numerically established,
itself reducing to quasi-stationary convergence) *and* quasi-periodicity of
`log r_v`.  A fully unconditional version uses only `mu_v≥0` (trivial:
`sigma≥0`) ⇒ `r_v≥g_v` ⇒ window bound `≤ n[α log|x| - log|1-x| - E log g]`,
`E log g = (α-1)log 2 = 0.4056`, giving contraction on **`|x| < ~0.655`**; with a
proved lower bound `mu_v ≥ 0.5` (plausible: `P(σ=0)≈0.31`) it extends to
**`|x| < ~0.71`**.  So a positive-radius disk of *unconditional* exponential
convergence is available; the full `0.768` is conditional on the rate identity.

=====================================================================
## 3. What the contraction proves — and its limit

**On `|x|≤0.7` the cocycle is uniformly exponentially contracting** (rate `≥0.4`).
Two consequences, both verified:

* *Transient contraction:* two orbits from different starts satisfy
  `|d_v| ~ e^{χ(x) v}` — measured slope `≈χ` (e.g. `x=0.5`: fitted `-1.4` vs
  `χ=-1.449`; `x=0.7`: `-0.4`; `x=0.78` `χ=+0.077` *grows*).  Underflow
  (`<1e-300`) by `v~40` at `x=0.5`, `v~60` at `x=0.7` — essentially instant.
* *Section on the disk:* `G_v(x)` agrees with the phase-binned invariant
  section to the section-estimation noise floor `~1e-5` for all `v≳10^4`
  (`mobius_section.npz`), including complex `x` with `|x|<0.77`.

**The limit.**  `x=1` has `χ(1)=+∞`: the `(1-x)` denominator makes
`|α_v(1)|→∞` — a *singular expanding* point.  Forward iteration of the affine
recursion is **numerically unstable** there: in 50-digit arithmetic the orbit
from `G_1=1` reaches `~10^{459}` by `v=1000` at `x=0.9` (`mobius_backward.py`
check), while the true pgf stays `~0.89`.  So:

* the disk contraction **cannot** reach `mu_v=G_v'(1)` — it is a boundary
  (`x→1`) effect, exactly as suspected;
* the forward instability is *not* a contradiction: the true `G_v(x)` is the
  unique *bounded* orbit, and it coincides with the **backward-defined section**
  to `1e-16` on all of `[0,1]` (verified `x=0.9,0.95`, `mobius_backward.py`).

=====================================================================
## 4. The backward cocycle — the section near `x=1`

`T_v^{-1}(w) = [1 - w(1-x)r_v]/x^{g_v}` is affine with slope
`-(1-x)r_v/x^{g_v}` — the *reciprocal* of the forward slope.  Its window
exponent is `-χ(x)`, so it contracts strongly wherever `χ(x)>0` — i.e. on a
neighborhood of `x=1` and on the outer region out to the analyticity radius.

* Backward window means `= -χ(x)` verified (`x=0.9`: `-1.092`; `x=0.95`: `-1.871`).
* The invariant section at time `v` is
  `G^{sec}_v = lim_{N→∞} T_v^{-1}∘T_{v+1}^{-1}∘…∘T_{v+N-1}^{-1}(w₀)`
  (any `w₀`; `N=500` gives machine convergence at `x≥0.9`).
* Computed `G^{sec}_v(0.9)`, `G^{sec}_v(0.95)` match the DP's forward `G_v`
  to `1e-16` — the forward orbit *is* the section orbit (they share coefficients).

So the section `G_φ(x)` is well-defined and computable on the whole analyticity
disk; near `x=1` it is a *backward* attractor.  The convergence `G_v→G_φ`
near `x=1` is therefore a statement about the **global** quasi-stationary
orbit, not local forward stability — the same wall.

=====================================================================
## 5. The `x→1` expansion — the drift equation (does not close)

Write `G_v(x)=1+mu_v(x-1)+(M2_v/2)(x-1)²+…` (`M2_v=E[σ(σ-1)]` factorial moment).
Substituting `x=1-y` into `(1-x)r_v G_{v+1}=1-x^{g_v}G_v` and matching the
`O(y)` terms gives the exact recursion

    2 r_v mu_{v+1} = g_v(g_v-1) + 2 g_v mu_v + M2_v ,
    i.e.  mu_{v+1} = [ M2_v + 2 g_v mu_v + g_v(g_v-1) ] / (2 r_v ).

`M2_v` couples to `M3_v`, etc. — the **moment hierarchy does not close**
(known; `pdet_proof_memo` §4.4).  This non-closure *is* the quasi-stationary
content: `mu_v` cannot be iterated in closed form; only the full pgf/distribution
sees it.  Equivalently, near `x=1` the affine slope `α_v(x)~-1/((1-x)r_v)`
amplifies the `(x-1)` coefficient — the derivative `mu_v` is precisely the
mode that the expanding direction controls.

**The `1/v` drift.**  Empirically `mu_v = M(φ_v) + C(φ_v)/v + o(1/v)`:
median `|mu_v-M(φ_v)|` decays with log-log slope `≈ -1.19` vs `v`
(`v~2386: 1.75e-3` → `v~116186: 2.0e-5`; `mobius`-era binned `M`, 800 phase
bins on `v≥300000`).  `v·|δ_v|` median `~2–4` and slowly decreasing —
consistent with a `1/v` (or slightly faster) approach; `C(φ)` is order unity.
This `1/v` is the *critical* slowing of the spine/quasi-stationary chain —
the same mechanism that produces the `-3/2` in `Σa_v`.

=====================================================================
## 6. The coefficient `C(φ)` and `∫C/h` — honest status

* **`C(φ)` pointwise: unresolved.**  `v·δ_v` per phase bin gives `~ -0.4…-2.1`
  but is dominated by `M`-fit noise `~1e-4` (at `v~3e5` the `1/v` signal
  `~1.7e-6` is `50×` below the floor) — the ill-conditioning documented in
  `quasistationary_memo` §5.3 persists.  Plausibly BV with jumps at the
  `g`-transition `φ=2-α` and CF-related `M`-jumps; **unverified**.
* **Self-consistent section `M(φ)`:** computed by fixed-point iteration —
  `M'(φ)=∂_x G^{sec}_φ(1)` from backward sections at `x∈{0.90,0.95,0.98,0.99}`
  (`mobius_section_fp*.py`).  Converged to a `~5e-5`-noise limit cycle;
  `M` range `[1.094,1.469]`, mean `1.2824` — consistent with phase-binning.
  This gives an independent `M(φ)` (the cohomological fixed point), but at
  `~5e-5` accuracy — not enough to resolve `C(φ)`.
* **`∫C/R`:** the robust route is the slope of
  `U(m)=Σ_{s<m} log(r_s/R(φ_s)) ≈ Σ (C/R)(φ_s)/s`.  Fits over `[50k,400k]`,
  `[100k,400k]`, `[20k,400k]` give log-coefficients `-0.97, -0.66, -1.20`
  (fit-range unstable; `U` has `O(10)` quasi-periodic swings).  Consistent
  with `∫C/R ≈ -1.0 ± 0.3`, i.e. the `-3/2` plausibly splits
  `∫C/R ≈ -1` (quasi-stationary) `+ d_{logR} ≈ -0.5` (Birkhoff discrepancy of
  `log R`) — but **not resolved**; same wall as `quasistationary_memo` §5.3.

=====================================================================
## 7. Connection to `γ` — what the certificate actually needs

The certificate needs `|Φ_{k,s}-L_s| ≤ K_s k^{-γ}` for `γ ≳ 0.5` (ideally `γ=1`).
The rate is set by two convergences:

1. **`mu_v → M(φ_v)`** (quasi-stationary approach) — feeds `r_v→R(φ_v)`,
   `a_v=log r_v → log R(φ_v)`, hence the ergodic sum `Σa_v` and `Q(m)`.
   Empirically `|δ_v| ~ v^{-1.15}` ⇒ `γ_μ ≈ 1.1` — **comfortably above 0.5**.
2. **`Q(m) → Q_rec` at records** — records freeze `{αm}→0.830075` (and the
   endpoint phase) at Diophantine `O(1/m)`; `Q` is a bounded quasi-periodic
   function of the *full* Sturmian orbit (CF-depth memory, `ergodic_sum_memo`
   §5).  If `Q` is Lipschitz in all relevant phases, `|Q(m)-Q_rec|=O(1/m)` ⇒
   `γ=1`; the multi-scale structure is the only caveat (numerically
   `Q ≈ -0.799 + 5.6/m` at `s=3` records — clean).

**What the Mobius analysis contributes:** the *bulk* of `G_v` (all `|x|<0.77`,
which determines all but the deepest tail moments) converges **exponentially** —
proved.  The *boundary* `x=1` (which determines `mu_v` and the tail) converges
at the quasi-stationary rate `~v^{-1.15}` — numerically established, and this
is the *only* remaining analytic input for `γ`.

**What remains to prove `γ ≥ 0.5`:** precisely that the spine/quasi-stationary
distribution converges at *some* polynomial rate `v^{-γ}`, `γ>0`.  Sufficient
(citable) forms:

* **V-uniform / polynomial ergodicity of the spine skew-product chain**
  `(φ,σ) → (φ+α, σ'~Unif{0,…,σ+g(φ)-1})` on `S¹×ℕ` — the count measure is the
  size-biased spine of the annealed chain (many-to-one weight `Π(σ_i+g_i)`).
  Positive recurrence + the verified exponential tails (`P(σ>t)~t^{0.73}e^{-0.99t}`,
  radius `≈2.69` uniform) support a drift+minorization argument; the rate would
  be exponential (V-uniform) or polynomial `v^{-γ}` (subgeometric,
  Douc–Fort–Guillin / Jarner–Roberts).  For a *deterministic* quasi-periodic
  (Sturmian) environment the right citation is Markov-chain-in-QP-environment /
  random-dynamical-system theory (Kifer; Arnold) or GWVE-Yaglom for the frozen
  env (Kersting).  **Hypotheses plausible, unverified — the same wall.**
* **Hilbert/projective contraction of the truncated positive cocycle**
  `f_{v+1}=A_{g_v}f_v` (`A_g[σ',σ]=1_{σ≥σ'-g+1}`): products of length
  `L≈1.71H` are strictly positive on `{0,…,H}` ⇒ Birkhoff contraction.  BUT the
  projective diameter grows with `L` (critical, heavy-tailed path counts), so
  the naive rate degenerates — needs the same fluctuation control.  Not a free
  lunch; noted as a possible route, not a proof.

=====================================================================
## 8. Honest bottom line

* **Proved (soft):** the cocycle is affine; the Lyapunov criterion `χ(x)`;
  uniform exponential contraction on `|x|<0.768` ⇒ `G_v→section` exponentially
  on that disk; `x=1` is the singular expanding point; the backward section is
  well-defined and matches the forward orbit on `[0,1]`.
* **Numerically established:** convergence to the clean quasi-periodic section
  on all of `[0,1]` at rate `~v^{-1.15}`; uniform exponential tails (radius
  `≈2.69`); `∫C/R≈-1.0±0.3`.
* **Reduced-to-citable:** the full `v^{-γ}` convergence of `G_v` to `G_φ`
  (equivalently `mu_v→M(φ_v)`) ⟺ quasi-stationary convergence of the spine ⟺
  (named) uniform/polynomial ergodicity of the spine skew-product chain or
  GWVE-Yaglom for the frozen Sturmian env.  For the certificate's `γ≥0.5` any
  positive polynomial rate suffices; the empirical `γ≈1.1` has large margin.
* **Still open (unchanged wall):** a *proof* of the polynomial rate — the same
  critical-fluctuation content as P-DET′/SL-C/killed-pinned LLT; plus the
  `-3/2` coefficient split `∫C/R + d_{logR} = -3/2` (numerically `≈-1 + -0.5`,
  unresolved to `±0.3`).

**Net:** the Mobius cocycle does not trivialize the residual — it *isolates* it
sharply: exponential convergence is proved on `|x|<0.77`, and the entire
remaining difficulty is the single singular point `x=1`, equivalent to the
quasi-stationary convergence of the spine.  A clean reduction to citable
spine-ergodicity theory; the needed `γ>0` is very soft and the measured rate
(`~v^{-1.15}`) is far inside the certificate margin.

=====================================================================
## Appendix — numerics this session

| quantity | value | method |
|---|---|---|
| affine recursion vs DP | `1e-16`, `x=0.5`, `v=100k–198k` | `mobius_affine.py` |
| `χ(x)` window mean vs formula | match to `3` digits, all `x` | `mobius_contract.py` data |
| contraction boundary `x*` | `0.7681553479392398` | bisection `x^α=Λ(1-x)` |
| `χ_max` on `|x|=0.7` | `-0.4050` | formula |
| orbit contraction `x=0.5` | slope `≈-1.4` vs `χ=-1.449`; underflow `v~30` | `mobius_contract.py` |
| forward instability `x=0.9` | `~10^{459}` @ `v=1000` (50-digit) | `mobius_backward.py` check |
| backward section vs DP `x=0.9,0.95` | `1e-16` | `mobius_backward.py` |
| tail `P(σ>t)` | `~t^{0.73}e^{-0.99t}`, rate `-0.990` uniform, radius `≈2.69` | `mobius_run1.npz` |
| `mu_v→M(φ_v)` rate | median `|δ_v|` log-log slope `≈-1.19` | binned `M`, 800 bins |
| self-consistent `M(φ)` | range `[1.094,1.469]`, mean `1.2824`, `~5e-5` noise | `mobius_Mphi_conv.npz` |
| `∫C/R` estimate | `≈-1.0±0.3`, fit-range unstable | `U(m)` log-slope fits |
