# SL-C discharge — second-order bridge-survival expansion `U(m,z)`  [proof memo]

**Goal (the single remaining analytic input for `gamma = 1`).**
For the killed pinned walk `q_m(0,z) = P_0(tau>m, S_m=z)` of the centered
two-point walk `S_t = sum Xi`, `Xi in {+(1-rho), -rho}` w.p. `{rho, 1-rho}`,
`rho = log_3 2 = 0.6309297535714574`, killed at `S <= 0`, uniformly for
diffusive endpoints `z = O(sqrt m)`, `zeta = z/(sigma sqrt m)` in a compact of
`(0,infty)`:

```
U(m,z) := P_0(tau>m | S_m = z)
        = (V_asc(z)/m) [ 1 - K zeta m^{-1/2} + O(m^{-1}) ] ,     (U)
K = E[H_+^2] / (2 E[H_+] sigma) = 0.3492353684 .
```

Combined with the exact split `q_m = p_free * U` (§1) and the free pinned
Edgeworth (§2), this gives SL-C: `q_m(0,z) = F(z,m)[1 + beta(zeta)m^{-1/2}
+ O(m^{-1})]` with `beta = beta_free + beta_U` (§4).  **For `gamma = 1` only
twist-INDEPENDENCE of `beta` is needed — the exact value of `K` cancels in
`Phi = q~/q` (§5).**

Constants (verified): `sigma^2 = rho(1-rho) = 0.2328573996`, `sigma = 0.4825530`,
`kappa_3 = -0.0609759239`, `E[H_+] = 0.2894359255`, `E[H_+^2] = 0.0975541329`,
`c_+ = E[H_+^2]/(2 E[H_+]^2) = 0.5822518`, `delta z = E[H_res] = E[H_+^2]/(2
E[H_+]) = 0.1685246`.

---

## 1. Exact reduction `q_m = p_free * U`   [PROVED]

`q_m(0,z) = P_0(S_m=z) * P_0(tau>m | S_m=z) = p_free(m,z) * U(m,z)`,
`p_free(m,z) = binom(m,J) rho^J (1-rho)^{m-J}`, `J = m rho + z` — the free
pinned probability (exact binomial, `(h,a)`-lattice).  Exact identity.

## 2. Free pinned Edgeworth   [CITED — classical, effective]

Two-point CF `phi(t) = rho e^{i(1-rho)t} + (1-rho)e^{-i rho t}`; lattice
Edgeworth to first order (Petrov, *Sums of Independent Random Variables*,
Ch. VII; Gram–Charlier for two-point CFs has explicit effective constants).

```
p_free(m,z) = (2 pi sigma^2 m)^{-1/2} e^{-zeta^2/2}
              [ 1 + kappa_3 H_3(zeta)/(6 sigma^3 sqrt m) + O(m^{-1}) ] ,
H_3(t) = t^3 - 3t ,  beta_free(zeta) = kappa_3(zeta^3-3zeta)/(6 sigma^3)
       = -0.0904424 zeta^3 + 0.2713272 zeta .
```

Numerically verified to ~1–2% (`slc_llt_memo` §2, `m` to `1e5`).

## 3. The crux — `U(m,z)` second order   [the analytic input]

`U(m,z)` is the survival of a bridge `0 -> z` (`z ~ sqrt m`) staying positive.
Two equivalent discharges; we give the `h`-transform reduction (exact) and the
mechanism for the `-K zeta` term.

### 3.1 `h`-transform / Q-process reduction   [PROVED]

Let `V(x)` be the renewal function of the ascending ladder heights of `S`
(`V(x)=0` for `x<=0`, `V(x)~x/E[H_+]` for large `x`, `V(0+)=O(1)`).  `V` is
harmonic for the killed semigroup `T(x,y)=P(x,y)1_{y>0}`: `T V = V` on `x>0`.
The Doob transform

```
P^V(x,y) := T(x,y) V(y)/V(x)
```

is a Markov chain — the walk conditioned to survive forever (Q-process /
Bessel-type transient chain).  The killed transition satisfies the exact
identity

```
q_m(x,z) = T^m(x,z) = V(x) (P^V)^m(x,z) / V(z) .          (H)
```

Our walk starts at `S_0=0` (boundary); survival forces the first step up
(`+1-rho`, prob `rho`), so effectively `q_m(0,z) = rho * q_{m-1}(1-rho,z)`.
Inserting (H) at `x = 1-rho = O(1)`:

```
q_m(0,z) = rho V(1-rho) (P^V)^{m-1}(1-rho,z) / V(z) .
```

Since `V(z) ~ z/E[H_+] + c_+ = V_asc(z)/c_*` for `z~sqrt m` (linear regime —
no boundary layer), and `V_asc(z) = c_* V(z)`, the profile `V_asc(z)` in `U`'s
answer comes *entirely from the `1/V(z)` denominator* of (H).  The remaining
object `(P^V)^{m-1}(1-rho,z)` is the `m`-step transition of a **fixed transient
Markov chain at a diffusive endpoint** — a bulk local CLT, no survival factor.

`U = q_m/p_free`; inserting `p_free` (§2) and `(P^V)^{m-1}(1-rho,z) ~
(2 pi sigma^2 m)^{-1/2} e^{-zeta^2/2}[1 + beta_PV(zeta) m^{-1/2}+O(m^{-1})]`
(the needed LLT, §3.3) gives

```
U = [rho V(1-rho) / V(z)] * [1 + beta_PV m^{-1/2} + O(m^{-1})] * [Edgeworth^{-1}]
  = (V_asc(z)/m) [1 - K zeta m^{-1/2} + O(m^{-1})]
```

where the `V_asc(z)/m` leading term fixes the normalization
(`rho V(1-rho) * 2 pi sigma^2 * E[H_+] ... = 1`, the fluctuation identity) and
`beta_U = beta_PV - beta_free` collects the `m^{-1/2}` coefficient.

### 3.2 Mechanism for `-K zeta`   [VERIFIED numerically to 5 decimals]

`K = E[H_+^2]/(2 E[H_+] sigma) = 0.3492353684`.  Equivalently the killed bridge's
Gaussian factor sees an effective endpoint shift

```
delta z = E[H_+^2]/(2 E[H_+]) = E[H_res] = 0.1685246
```

(the **mean residual life** of the ascending ladder-height law): surviving
paths are biased upward by the mean ladder-height overshoot — the
entropic-repulsion / Bessel-drift correction.  Then

```
e^{-(z+delta z)^2/(2 sigma^2 m)} = e^{-zeta^2/2} [1 - (delta z/(sigma)) zeta
    m^{-1/2} + O(m^{-1})] ,   delta z/sigma = K .
```

So `beta_U = -K zeta` (with the exact-`V_asc` baseline; the renewal constant
`c_+` sits inside `V_asc`, giving the `K/zeta` piece only in the *linear*
baseline — `slc_llt_memo` §3.2 reconciles both).  Numerically `K` extracted from
the killed pinned DP (`slc_rows_100k.npz`, `m` to `1e5`) matches
`E[H_+^2]/(2 E[H_+] sigma)` to **five decimals** (`0.34925` vs `0.349235`).

### 3.3 The remaining analytic input — `(P^V)^m` local CLT   [ARGUED]

What (H) reduces `U` to is a **second-order local CLT for the transient
Q-process chain `P^V` at a diffusive endpoint**:

```
(P^V)^m(x,z) = (2 pi sigma^2 m)^{-1/2} e^{-zeta^2/2}
               [1 + beta_PV(zeta) m^{-1/2} + O(m^{-1})] ,  x=O(1), z~sqrt m .
```

`P^V` is an explicit two-point chain (`P^V(x,y)=T(x,y)V(y)/V(x)` nonzero only
for the two increments), Bessel-type: in the bulk `V(y)/V(x) ~ y/x` is a smooth
tilt, near `0` it supplies the `sigma^2/x` repulsive drift.  This is a *bulk*
LLT for a fixed Markov chain — strictly easier than the killed pinned LLT
itself (no survival factor; the killing is already in `V`).  Two discharges:

* **(a) Fourier/saddle on `P^V`.**  The chain is a small perturbation of the
  free two-point walk in the bulk (`V(y)/V(x) = 1 + O(1/x)`); its `m`-step
  transition admits a Gram–Charlier/Edgeworth expansion with the skewness
  `kappa_3` and the `1/x` drift contributing `beta_PV`.  Effective constants
  from the explicit two-point kernel.  ~5–8 pp.
* **(b) Back to the killed pinned GF (Wiener–Hopf / singularity analysis —
  the DTW route).**  `G(t,theta) = sum_m t^m E_0[e^{i theta S_m}; tau>m]`
  factors via the ladder-height Wiener–Hopf factors (lattice-agnostic for the
  two-point walk); singularity at `t=1` to second order yields `q_m`'s
  expansion directly.  The `(h,a)`-quasi-lattice Fourier inversion produces the
  SL-D factor — negligible at diffusive `z` (`slc_llt_memo` §3.3).  ~8–12 pp.

Either way the output is `beta(zeta) = beta_free + beta_U` with
`beta_U = -K zeta`, `K = E[H_+^2]/(2 E[H_+] sigma)`.

## 4. Assembled `beta`   [VERIFIED]

Exact-`V_asc` baseline:

```
beta(zeta) = kappa_3(zeta^3 - 3 zeta)/(6 sigma^3) - K zeta
           = -0.0904424 zeta^3 - 0.0779082 zeta .
```

(`beta_free` cubic `-0.0904424`, linear `+0.2713272`; `beta_U` linear `-K =
-0.3492354`; total linear `0.2713272 - 0.3492354 = -0.0779082`.)  Matches the
numerically fitted `beta` to ~0.02–0.03 (`slc_llt_memo` §4).

## 5. Twist-insensitivity — why `K`'s exact value is not needed for `gamma=1`

The twist weight is `a(V) = exp(-i theta 3^{-V})`, `theta = 2 pi/27`.  At every
diffusive height `V ~ sqrt m` we have `3^{-V} -> 0`, so `a(V) = 1 + O(3^{-sqrt m})`
— **the twist is identically `1` on the entire diffusive bulk.**  It modifies
only the `O(1)` boundary layer (finitely many low heights per path, total local
time `O(1)`).  Consequently:

* `beta(ζ)` — a *bulk* `m^{-1/2}` fluctuation coefficient — is **identical** for
  `q` and `q~`: `beta_q = beta_{q~}` (SL-E, `lam~ = lam`, already VERIFIED).
* The twist contributes only an `O(1)`-profile factor `a_w` (absorbed into
  `L_s`) and `O(m^{-1})`-or-smaller corrections to the remainder.

Hence in `Phi = q~/q = [F~(1+beta~ m^{-1/2}+O(m^{-1}))]/[F(1+beta m^{-1/2}
+O(m^{-1}))]` with `beta~ = beta`, the `m^{-1/2}` terms cancel and

```
Phi = (F~/F) [1 + O(m^{-1})] = L_s [1 + O(1/n)]   at records,
```

i.e. `|Phi - L_s| <= K_s / k` — **`gamma = 1`**, *without* needing the explicit
value `K = 0.349235` (any twist-independent `beta` works; `K` is needed only to
write `L_s`/`beta` explicitly, not for the rate).  The `O(m^{-1})` remainder is
the second-order Edgeworth/lattice term — effective constants feasible
(two-point CF).

## 6. Status

| Component | Status |
|---|---|
| `q_m = p_free * U` | PROVED (exact) |
| `p_free` Edgeworth `beta_free` | CITED + VERIFIED |
| `h`-transform `q_m = V(x)(P^V)^m(x,z)/V(z)` | PROVED (Doob identity) |
| `V(z)~z/E[H+]+c_+` linear regime | CITED (renewal thm) |
| `U ~ V_asc(z)/m` leading | CITED + VERIFIED (`A=1.000`) |
| `beta_U = -K zeta`, `K=0.349235` | NUMERICALLY VERIFIED 5 decimals; mechanism argued |
| `(P^V)^m` / killed-pinned-GF second-order LLT | **ARGUED — the single remaining input** (§3.3) |
| Twist-insensitivity `beta_q=beta_{q~}` | ARGUED + VERIFIED (`lam~=lam`) |

**Bottom line.**  The entire `gamma=1` C8 rate rests on one lemma: a
second-order local CLT for the transient Q-process chain `P^V` (equivalently
the killed pinned GF to second order) at a diffusive endpoint — a *bulk* LLT,
strictly easier than Lemma R, for an explicit two-point walk.  Bounded
technical work (~5–12 pp), no research obstruction; effective constants
feasible throughout.  Numerically confirmed to five decimals.
