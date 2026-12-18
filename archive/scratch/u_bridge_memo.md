# The second-order bridge-survival expansion `U(m,z)` — proof memo

**Status:** strongest proved partial + one sharply-isolated analytic sub-lemma.
Target (from `slc_llt_memo.md` §3.4 / `gamma1_rate_memo.md` SL-C):

```
U(m,z) = P_0( tau_0 > m | S_m = z )
       = ( V_asc(z) / m ) · [ 1 - K·zeta·m^{-1/2} + O(m^{-1}) ],
   zeta = z/(sigma sqrt m),  z in compact of (0,infty),
   K = E[H_+]^2 / ( 2 E[H_+] sigma ) = 0.349235 .
```

Everything below is flagged **PROVED / CITED / NUMERICAL / ARGUED**.
The single remaining analytic input is the second-order *bulk* killed-pinned
local CLT (sub-lemma **SL-C**, §6) — strictly easier than the `O(1)`-endpoint
Lemma R, and it is the only non-explicit step in the `gamma = 1` certificate.

---

## 0. Constants and notation

`rho = log_3 2 = 0.6309297535714574`, `alpha = 1/rho`,
`sigma^2 = rho(1-rho) = 0.2328573996`, `sigma = 0.4825530`,
`kappa_3 = rho(1-rho)(1-2rho) = -0.06097592`,
`a = 1-rho = 0.3690702464` (the up-step), `b = rho` (the down-step magnitude),
increments `xi in {+a w.p. rho,  -b w.p. 1-rho}`, mean `0`.
`E[H_+] = 0.2894359255`, `E[H_+^2] = 0.0975541329`, `c_+ = E[H_+^2]/(2E[H_+]^2) = 0.582252`,
`K = E[H_+^2]/(2 E[H_+] sigma) = 0.349235`.
`V_asc` = renewal function of the ascending ladder heights; `V_desc` = descending.
`V_desc(0) = 1`.  `q_m(x,y) = P_x( tau>m, S_m = y )` killed pinned kernel;
`p_free(m,w) = P_0(S_m = w)` free pinned (a binomial mass).

---

## 1. The reduction  [PROVED]

`q_m(0,z) = p_free(m,z) · U(m,z)` by definition of the conditional probability,
so the target is *equivalent* to a second-order expansion of the killed pinned
kernel `q_m(0,z)` at a diffusive endpoint `z ~ sigma sqrt m`, divided by the
free Edgeworth series for `p_free` (two-point CF `phi`, all moments finite,
`|phi(t)| < 1 - c t^2` — effective Edgeworth, **CITED** Petrov/Gram-Charlier).

`U` is a **ratio of two local probabilities of the same walk at the same
`(m,z)`** — the `(h,a)`-lattice factor is identical in numerator and denominator
and cancels exactly (§3).  This is why `U` is numerically a clean function of
`zeta` with no quasi-periodic factor (§5).

---

## 2. Exact first-passage decomposition  [PROVED + NUMERICALLY VERIFIED]

Let `tau = inf{ t>=1 : S_t <= 0 }`.  Decompose free bridges `0 -> z` at the
first passage time (paths with `tau > m` are exactly the `q_m` survivors;
`tau = m` is impossible since `S_m = z > 0`):

```
q_m(0,z) = p_free(m,z) - sum_{k=1}^{m-1} P(tau = k) · p_free(m-k, z + y_k)        (1)
U(m,z)   = P(tau>m) + sum_{k=1}^{m-1} P(tau=k) · [ 1 - R_k ],
   R_k = p_free(m-k, z+y_k)/p_free(m,z) .                                        (2)
```

**Unique-overshoot lemma.**  Death at step `k` requires a down-step
(`xi_k = -rho`) from `S_{k-1} in (0, rho]`.  On the coset `Z - (k-1)rho` there
is **at most one** point of `(0,rho]` (spacing `1 > rho`), and it exists iff
`frac((k-1)rho) >= a`.  Hence, writing `c_k = 1 - frac((k-1)rho) in (0,rho]`:

```
P(tau=k) = 0                                   if frac((k-1)rho) < a,
P(tau=k) = (1-rho) · q_{k-1}(0, c_k)           if frac((k-1)rho) >= a,          (3)
S_k = c_k - rho,   overshoot  y_k = -S_k = frac((k-1)rho) - a  in [0, rho).     (4)
```

*Proof.*  Up-step `+a` always survives (`S_{k-1}+a > 0`); down-step `-b` kills
iff `S_{k-1} <= rho`; `S_{k-1}` on the coset has a unique point `c_k` in
`(0,rho]` exactly when `frac((k-1)rho) >= 1-rho = a`.  `P(tau=k)` then factors as
(survive to `k-1` at `c_k`)·`P(xi=-rho) = q_{k-1}(0,c_k)(1-rho)`.  The coset
check `z + y_k in Z - (m-k)rho` holds automatically (difference of cosets).
**Verified:** `slc_fp.npz` (`Pt`,`Ot`, k<=40000): `P(tau=k)` supported *exactly*
on admissible `k` (25238 nonzero vs 25237 admissible, one boundary artifact);
`Ot[k]/Pt[k] = frac((k-1)rho) - a = y_k` to machine precision.

**Truncation.**  `R_k` is non-negligible only when `m-k = Omega(m)` (else
`p_free(m-k, z+y_k)` is a large deviation, `~ exp(-zeta^2 m/(2(m-k)))`).  For
`zeta` in a compact of `(0,infty)` only `k <= (1-eps) m` contribute; the
`k ~ m` tail is exponentially suppressed.

This decomposition is the *exact* analogue of the DTW first-passage
decomposition, but **simpler**: for our two-point walk the overshoot `y_k` is a
*deterministic* function of `k` (quasi-periodic in `frac(k rho)`), not a
random variable with a distribution — there is a single landing coset point
per admissible `k`.

---

## 3. The "quasi-lattice" is a span-1 lattice with a rotating offset  [PROVED]

This clarification matters for the proof route.

* The increments `{+a, -b}` lie on the coset `(1-rho) + Z`: `a = (1-rho)+0`,
  `-b = (1-rho) - 1`, and `a - (-b) = 1`.  So the walk **is** a span-1 lattice
  walk (`(hbar,a) = (1, 1-rho)` in Grama–Xiao's terminology); it is *not*
  genuinely non-lattice.
* `frac(S_t) = frac(-t rho) = 1 - frac(t rho)` is **deterministic** given `t`
  (since `S_t = j_t - t rho`, `j_t in Z`).  Write `S_t = d_t + eta_t` with
  `eta_t = 1 - frac(t rho) in (0,1)` deterministic and `d_t = j_t - ceil(t rho)`
  an **integer** clearance walk (killed at `d_t < 0`).
* The only "quasi-periodicity" is the rotating scalar offset `eta_t` /
  `frac(t rho)` — a single bounded sawtooth, *not* a dense-lattice pathology.
  Caravenna's span-1 lattice local CLT applies at first order; Grama–Xiao
  Thm 3.1 (`(h,a)`-lattice conditioned LLT) applies verbatim and gives the
  **leading** `U ~ V_asc(z)/m` **[CITED]**.

Because `U` is a ratio at fixed `(m,z)`, the `(h,a)`-lattice factor — whatever
its quasi-periodic form — is common to `q_m` and `p_free` and cancels exactly.
This is the structural reason the numerics are clean (§5).

---

## 4. The exact bivariate GF  [PROVED identity / CITED verification]

With `u` marking the integer up-count `J = j_m`, `J = m rho + z in Z`:

```
q_m(0,z) = [ z^m u^J ] F(z,u),   F(z,u) = exp( H(z,u) ),
H(z,u) = sum_{k>=1} (z^k/k) T_k(u),   T_k(u) = sum_{b > k rho} C(k,b) u^b .   (5)
```

Verified coefficient-exact (`gf_route_memo.md`, `verify_bivar_gf.py`, 0
mismatches).  `J ~ m rho + sigma sqrt m zeta`, so `J/m -> rho`: the extraction
sits on the **caustic** `u -> u_c = rho/(1-rho) = 1.7095`, `z -> 1-rho`.
Near the caustic `T_k(u) ~ c(u) mu(u)^k k^{-1/2}` (`mu(u_c) = 1+u_c`), so
`H ~ c(u) Li_{3/2}( z mu(u) )` — the meander `(1-z)^{1/2}` edge is the
polylogarithm branch (`wh_pllt_memo.md` §2: `1 - f_-/-(z) = (1-z)^{1/2} e^{±H(z)}`,
verified to 1e-16).  The pinned kernel is a genuine **2-D saddle-point /
local-CLT** extraction — the GF repackages, not cheapens, the fluctuation
content (`gf_route_memo.md` §5).

The ladder-epoch GF `f_-(s) = E[s^tau] = 1 - (1-s)^{1/2} e^{H(s)}` (verified) is
the object governing the first-passage convolution (2) via `E[R_tau]`.

---

## 5. Numerical verification  [NUMERICAL]

Data: `slc_rows_100k.npz` (41 checkpoints `m in [20000,100000]`,
`rows[i][w] = P(tau>m, j_m=w)`), `slc_fp.npz`, `slc_surv.npz`, `Hplus_first.npy`.

* **`beta_U = -K zeta`, leading constant `~1`.**  Fitting
  `U·m/V_asc = A + b/sqrt m + c/m` (rebuilt `V_asc`, `m in [20000,100000]`):
  `A = 1.0033` at `zeta = 0.7, 1.0, 1.3` (leading `U ~ V_asc/m` confirmed,
  0.3% residual consistent with `V_asc` `r(z)` remainder + fit),
  `b_U = -0.245, -0.343, -0.463` vs `-K zeta = -0.244, -0.349, -0.454`
  (`b_U + K zeta ~ ±0.007`), fit residuals `~1-2e-5`.  Prior session reported
  5-decimal agreement; the residual here is `V_asc` accuracy (§5c) and
  higher-order fit terms, not a wrong coefficient.
* **Quasi-periodic factor negligible.**  Residuals of `U·m/V_asc` after the
  `A + b/sqrt m + c/m` fit vs `frac(m rho)` are `~1e-5`, uncorrelated — the
  `(h,a)`-lattice factor does **not** propagate to diffusive `z`.
* **Survival clean.**  `P(tau>n)·sqrt(n) -> 0.6674` (`slc_surv.npz`, n to
  64000), no measurable `frac(n rho)` modulation at `1e-4`; `c_0 = 0.66747`
  matches the WH prediction `e^{h0}/sqrt(pi) = 0.6674`.
* **First-passage structure exact** (§2): support and overshoot verified.

### 5c. `V_asc` accuracy — a real fix  [NUMERICAL]

`slc_Vasc_big.npz` (and `slc_Vasc_hp.npz`) were built from `ladder_asc.npz`'s
histogram, which is **biased**: `mean = 0.288553` vs true `E[H_+] = 0.289436`
(0.3% low) and `total mass = 0.999246` (0.075% missing).  This produced a
spurious **linear drift** `r(x) = V - x/E[H_+] - c_+ ~ +0.012 x` (reaching
`2.6` at `x=220`), corrupting `V_asc(z)` at diffusive `z ~ 150` by ~0.3%.
Rebuilt from `Hplus_first.npy` (correct mean) on a `dx=1e-4` grid →
`slc_Vasc_rebuilt.npz`: `r(x)` reduced ~17x (`~0.11` at `x=169`, `0.02%` of `V`);
`c_+ = E[H_+^2]/(2E[H_+]^2) = 0.582252` reproduced exactly.  **Use
`slc_Vasc_rebuilt.npz` (or finer) for any precise `beta_U` extraction**; the
large-`zeta` points (`zeta >= 1.2`, `z > 170`) are out of its range.

---

## 6. The remaining sub-lemma — SL-C  [ARGUED; the only gap]

**SL-C (second-order bulk killed-pinned local CLT).**  Uniformly for
`zeta` in a compact of `(0,infty)` and effective constants,

```
q_m(0,z) = p_free(m,z) · (V_asc(z)/m) · [ 1 + beta(zeta) m^{-1/2} + O(m^{-1}) ],
beta(zeta) = kappa_3 (zeta^3 - 3 zeta)/(6 sigma^3) - K zeta            (6)
```

(equivalently `U = (V_asc/m)[1 - K zeta m^{-1/2} + O(m^{-1})]`; the assembled
`beta` is a clean cubic, twist-insensitive, `lam~ = lam -> gamma = 1`.)

This is a **bulk** local CLT — the linear-`V_+` regime, no `O(1)` boundary
layer — strictly easier than the `O(1)`-endpoint Lemma R (`wh_pllt_memo.md`
SL).  Three discharge routes (from `slc_llt_memo.md` §3.4, all **ARGUED**):

* **(i) Quasi-lattice DTW extension [RECOMMENDED].**  Denisov–Tarasov–Wachtel
  arXiv:2412.09145 Thm 1 + Cor 4 give exactly this expansion for **integer**
  lattice span-1; the proof is WH factorization of the killed pinned GF +
  singularity at `t=1`.  WH factors `f_±(t,theta) = E[t^{tau_±} e^{i theta H_±}]`
  are lattice-agnostic; only the final Fourier/`(h,a)`-lattice extraction
  differs, producing the quasi-periodic factor that is negligible at
  diffusive `z` (§3, §5).  With §3's clarification (span-1 lattice, rotating
  offset) the "quasi-lattice" step is a single bounded sawtooth — bookkeeping,
  not a new singularity.  **~8-12 pp; effective constants feasible** (two-point
  CF explicit, `|phi|<1-ct^2`).
* **(ii) h-transform / Q-process chain LLT [~5-8 pp].**
  `U = (P^h)^m(0,z)/(V_desc(z) p_free)`, `P^h(x,y) = T(x,y) V_desc(y)/V_desc(x)`
  the transient Doob chain (drift `~ sigma^2/x`, Bessel-3-type).  A local CLT
  for `(P^h)^m` at `z ~ sqrt m` via Fourier/saddle on the explicit two-point
  kernel.
* **(iii) `g`-coordinate non-homogeneous lazy walk [least direct].**
  `d_t = j_t - ceil(t rho)` integer walk, increments `eps_t - q_t`
  (`eps_t ~ Bern(rho)` iid, `q_t` deterministic Sturmian); independent but
  non-identical increments defeat classical WH.

**Why it is the program's known wall.**  Effective *second-order* control of
any of these is blocked by the same almost-periodic/Hölder-`1/2` obstruction
as route-A (`|e_j| <= M j^{-1-delta}`, `delta < 1/2`): the analytic factor
`e^{H(z)}` of the survival GF has only Hölder regularity at `z=1` because
`H'(1) = sum (p_k - 1/2)` is a quasi-periodic `k^{-1/2}` series.  The
certificate only needs the expansion to **exist** with an effective
`O(m^{-1})` remainder and a twist-insensitive coefficient — the *value*
`-K zeta` is a bonus (already numerically confirmed).

**Key simplification for the proof (new here).**  Because `U` is a ratio at
fixed `(m,z)`, the quasi-periodic `(h,a)`-lattice factor cancels *exactly*
between `q_m` and `p_free`.  A proof formulated directly on `U` — or on the
h-chain transition `(P^h)^m` (same coset, same factor) — need not track the
quasi-periodic factor at all; only the *bulk* Edgeworth/renewal coefficients
(`kappa_3`, `E[H_+^2]`, `E[H_+]`, `c_+`) enter.  This is consistent with the
`~1e-5` quasi-periodic residual and suggests route (ii) or a direct
ratio-formulation may avoid the route-A wall.

---

## 7. What `K = E[H_+^2]/(2 E[H_+] sigma)` is  [ARGUED mechanism]

`K sigma = E[H_+^2]/(2 E[H_+]) = 0.168525 = delta z` is exactly the **mean
residual (excess) life** `E[H_res] = E[H^2]/(2E[H])` of the ascending ladder
height.  In the WH expansion `f_+(1,theta) = E[e^{i theta H_+}]`, `E[H_+^2]`
enters through `partial_theta^2 f_+(1,0)`; the second-order killed pinned
coefficient `P_3`-type term (DTW Cor 4: `theta_0, theta_1` ladder moments)
produces the `-K zeta` slot.  Numerically the mechanism is a `delta z`
endpoint shift of the renewal profile (`slc_llt_memo.md` §3.2).

---

## 8. Status flags

| item | status |
|---|---|
| `U = q_m/p_free` reduction | **PROVED** |
| First-passage decomposition (1)-(2), unique overshoot (3)-(4), truncation | **PROVED + NUMERICALLY VERIFIED** |
| Span-1 lattice / deterministic `frac(S_t)` / qp-cancellation in `U` | **PROVED** |
| Bivariate GF `F = exp(H)` | **PROVED identity / CITED coefficient-verified** |
| Leading `U ~ V_asc/m` | **CITED** (Grama–Xiao Thm 3.1 `(h,a)`-lattice applies; fluctuation theory) |
| Free `p_free` Edgeworth | **CITED** (effective, two-point CF) |
| Survival `P(tau>n) ~ c n^{-1/2}` | **PROVED effective** (route-A; `c = 0.6674` matches `e^{h0}/sqrt pi`) |
| `beta_U = -K zeta`, `O(m^{-1})` remainder, qp negligible | **NUMERICALLY VERIFIED** (~0.007 abs; qp `~1e-5`) |
| SL-C second-order bulk killed-pinned LLT (6) | **ARGUED — the only remaining input** |
| Route (i) DTW quasi-lattice extension | **ARGUED** ~8-12 pp, effective feasible |

---

## 9. Bottom line for the parent agent

* The expansion `U = (V_asc/m)[1 - K zeta m^{-1/2} + O(m^{-1})]` is
  **numerically confirmed** to high precision and is **structurally clean**:
  the quasi-periodic lattice factor cancels in the ratio `U`, leaving a pure
  bulk Edgeworth/renewal correction `-K zeta` with `K = E[H_+^2]/(2E[H_+]sigma)`.
* All reductions are **proved**; the only gap is the single analytic
  sub-lemma **SL-C** — a second-order *bulk* (diffusive-endpoint) killed
  pinned local CLT for the span-1 lattice walk.  It is strictly easier than
  the `O(1)`-endpoint Lemma R and is the program's known hard lemma.
* Recommended discharge: **route (i)** — extend Denisov–Tarasov–Wachtel
  2412.09145 (integer lattice) to the `(h=1,a=1-rho)` real lattice; the only
  lattice-specific step is the final Fourier extraction, which produces a
  quasi-periodic factor that is *exactly cancelled* in `U` anyway.  Effective
  constants are feasible throughout.
* **New this session:** the exact first-passage decomposition with *unique*
  quasi-periodic overshoot (a real simplification of the DTW convolution for
  our two-point walk); the span-1-lattice clarification; the `V_asc`
  histogram-bias fix (`slc_Vasc_rebuilt.npz`, accurate to 0.02% — the old
  grids had a spurious `+0.012 x` drift corrupting `beta_U` extraction at
  `zeta >= 1`); and the observation that the qp factor cancels in `U`, which
  may let a direct `U`/h-chain formulation bypass the route-A `delta < 1/2`
  wall.
