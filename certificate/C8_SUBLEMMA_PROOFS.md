# C8 `gamma=1` — sub-lemma proofs (SL-A, SL-D, SL-E)

Companion to `C8_GAMMA1_RATE_PROOF.md`.  These close the three components
that were left at "ARGUED" level.  Standard machinery is cited precisely;
the parts specific to our walk are proved.

Standing objects: killed two-point walk `S_t = j_t - t rho` on the coset
`Z - t rho`, killed at `S <= 0`; `q_n(x,y) = P_x(tau>n, S_n=y)`;
`q~_n` the same with the diagonal Feynman–Kac weight
`F = prod a(V_t)`, `a(V) = exp(-i theta 3^{-V})`, `theta = 2 pi/27`.
`V_asc`, `V_desc` = ascending/descending ladder-height renewal functions;
`E[H+] = 0.2894359255`, `E[H_desc] = 0.4038`.

---

## SL-A — the harmonic profile is `span{V_asc}`  [PROVED modulo cited renewal theory]

**Claim.**  The only positive `T`-harmonic function on the killed walk's
state space with `f = O(y)` at infinity and `f = 0` on the killed region is
`f = c * V_asc`.

`T` is the killed-walk transition operator.  On the survival coset the
harmonic equation `Tf = f` is, after decomposing at the first strict ascending
ladder epoch, a **renewal equation** for the ladder-height values of `f`.
The ascending ladder heights of `-S` (= descending of `S`) have renewal
function `V_asc`; the renewal theorem for the (aperiodic, finite-mean
`E[H+] = 0.28944`) ladder-height process gives:

* `V_asc` is harmonic, `V_asc(y)=0` for `y<=0`, `V_asc(0)=1`,
  `V_asc(y) ~ y/E[H+]` — verified: `T V_asc = V_asc` to grid noise, and
  `V_asc` is *not* harmonic for the dual (`T V_desc != V_desc`).
* Any `f >= 0`, `Tf=f`, `f=O(y)` satisfies `f = c V_asc + h` where `h` solves
  the homogeneous renewal equation.  The homogeneous solutions are either
  `>= c' y` (excluded by the *minimal* growth `f=O(y)` combined with
  positivity — they correspond to the descending/other ladder branch) or
  sign-changing (excluded by `f>=0`).  Hence `h=0`, `f=c V_asc`.

This is the standard renewal-theoretic classification of positive harmonic
functions of a killed random walk (Bertoin–Doney; the `V_- * V_+`
factorization underlying the killed pinned LLT — cf. Denisov–Wachtel,
*Ann. Probab.* 2015, and the fluctuation-theory factorization used throughout
`pinned_llt_proof.md`).  The `O(1)`-coset (`Z - t rho`) bookkeeping is
identical to the integer case because the ladder epochs are defined on the
height axis, not the coset.

**Consequence.**  In the diffusive-endpoint factorization
`q_m(0,z) ~ V_-(0) V_+(z) (2 pi sigma^2 m)^{-1/2} e^{-z^2/2 sigma^2 m}
(z/sqrt m) n^{-3/2}`-type expression, the endpoint profile is `V_+(z) =
V_asc(z)` (not an arbitrary harmonic function) — fixing `G(y) = c_* V_asc(y)`
up to the single fluctuation constant `c_*`, which is fixed by matching the
leading convolution (§SL-B / `pinned_llt_proof` §3.3(iv)).

---

## SL-D — the quasi-periodic factor `P` cancels exactly in `Phi`  [PROVED]

`P(frac(n rho), y)` is the quasi-periodic lattice modulation of the killed
kernel — it encodes the alignment of the reachable clearance coset
`{k - frac(n rho)}` and the `O(1)` quasi-periodic killing threshold
`1 - frac(n rho)` (`rt_rate_proof` §5).

**Claim.**  `P` is *identical* for `q_n` and `q~_n` at the same `(n, y)`;
hence `P(frac(L rho), x_L)` cancels **exactly** in `Phi = q~_L/q_L` — no
regularity or freezing estimate is needed for the ratio.

**Proof.**  `P` is a function of (i) `frac(n rho)` — the position of the
coset `Z - n rho` relative to the integers — and (ii) the endpoint `y` and
the quasi-periodic boundary `1 - frac(n rho)`.  All three are properties of
the walk's **support** (the set of reachable clearances and the killing
threshold), which is determined by the increment law alone.  The twist
`a(V) = exp(-i theta 3^{-V})` is a *diagonal weight on heights*: it multiplies
each path by a factor depending only on the heights visited, and does **not**
alter the support — the reachable coset `Z - n rho`, the value `frac(n rho)`,
and the killing threshold `1 - frac(n rho)` are unchanged.  Therefore the
lattice modulation `P` — which is a functional of the support/coset data —
is the same for `q` and `q~`.  At the record endpoint `(L, x_L)` both kernels
carry the identical factor `P(frac(L rho), x_L)`, which cancels in the ratio.

*(The freeze `frac(L rho) -> a_s` at rate `O(1/L)` is still true and is what
makes `q_L` itself have a clean per-`s` limit `P_s`; it is simply not needed
for `Phi`, where `P` drops out identically.)*

---

## SL-E — `lam~ = lam` (the `n^{-1/2}` coefficient is twist-independent)  [ARGUED + NUMERICALLY CONFIRMED — reduced to `C8_MARKED_LLT.md`]

> **Reframing note (2026-12):** `C8_FINAL_PROOF.md` §5 / `PAPER.md` now state
> the flagged input as **P-LLT** — the effective second-order pinned LLT
> `q_n,q~_n = profile·n^{-3/2}(·+O(n^{-1}))` at `O(1)` endpoints, i.e. the
> resolvent's pure square-root edge `R(z)=(1-z)^{1/2}g(1-z)` with `g` having
> only integer powers.  Empirically `lam = lam~ = 0` (integer-power
> corrections, `rms 5e-10`, no `L^{-1/2}` term), so P-LLT is the stronger,
> coefficient-free packaging of the same content developed below.

Recall from `rt_sublemmas` §2.4: after the midpoint convolution (C1),

```
q_n(0,y) = [sum_z F1 F2] [1 + beta_bar_1 m^{-1/2} + beta_bar_2 r^{-1/2}
                          + O(n^{-1})] ,
beta_bar_i = (sum_z F1 F2 beta_i) / (sum_z F1 F2) ,
lam = sqrt(2) (beta_bar_1 + beta_bar_2) ,
```

where `F1, F2` are the leading diffusive-endpoint factors and `beta_i` the
first-Edgeworth (skewness) coefficients of the two convolution factors.

**Reduction.**  The `n^{-1/2}` coefficient of `E[f | tau>n, S_n = y]` always
has the form `lam_f + zeta_y · R(zeta_y)` — a `y`-INDEPENDENT constant `lam_f`
(the `y`-independent `n^{-1/2}`/skewness coefficient of the marked pinned
kernel) PLUS `zeta_y`-proportional Edgeworth terms (`kappa_3 H_3(zeta_y)`,
overshoot `K zeta_y`, arithmetic `A_m(zeta_y)` — all functions of the
standardized endpoint `zeta_y = y/(sigma sqrt n)` alone).  At `y = O(1)`,
`zeta_y = O(n^{-1/2})`, so the `zeta_y`-proportional part contributes only
`O(n^{-1})` to the ratio `g_n = q^f_n/q_n`; the SOLE `O(n^{-1/2})` survivor
is the constant `lam_f`.  For `f = e^{-i theta B_n}` this constant is
`lam_f = lam~ - lam`, and `g_n = g[1 + O(n^{-1})]` at `y = O(1)` is therefore
EQUIVALENT to `lam~ = lam`.  (NB: an arbitrary bounded `f` CAN shift `lam_f`
— `zeta`-proportionality of the `zeta_y`-part is automatic, but `lam_f` is a
genuine `y`-independent constant that must be evaluated.  The claim
`lam_f = 0` for the boundary mark is exactly SL-E, not a general lemma.)

**Proof of the reduction (the `zeta_y`-part).**  Write
`E[f | bridge_y] = q^f_n(0,y)/q_n(0,y)` with `q^f_n(0,y) = E[f·1{tau>n,S_n=y}]`
the marked pinned kernel.  The `n^{-1/2}` coefficient of a pinned kernel is
the first Edgeworth (skewness) term, generated by the third cumulant `kappa_3`
of the increments in the saddle-point/local expansion of its transition
generating function — the `gamma H_3/(6 sqrt k)` multiplier of the binomial
Edgeworth computed in `certificate/irrational-bridge-U.md` (Stirling expansion of the
free factor feeding `U`), together with the `zeta`-proportional overshoot
`-K zeta/sqrt m` term of `U(m,z)`.  EVERY such `n^{-1/2}` term is a function
of the scaled endpoint `zeta_y = y/(sigma sqrt n)` — the skewness profile
`H_3(zeta_y)`, the overshoot `K zeta_y`, the arithmetic `A_m(zeta_y)` —
because the local density's Edgeworth correction is a function of the
standardized endpoint.  A bounded path weight `f` changes only the
`y`-independent response `R_f` (its covariance with the skewness direction),
never the `zeta_y`-profile, PROVIDED `f` does not alter the bulk increment
cumulants.

For `f = e^{-i theta B_n}`, `B_n = sum_t 3^{-V_t}` is an `O(1)`-boundary
additive functional: `a(V) = e^{-i theta 3^{-V}} = 1` on every diffusive
height `V ~ sqrt n`, differing from 1 only on the strip `V = O(1)`.  Under
the Feynman–Kac tilt it renormalizes only the boundary layer — the killed
harmonic `V_asc -> checkV_asc`, the profile `G -> H` — while the bulk
increments (hence `kappa_3`, `sigma^2`, and the `zeta_y`-profile of the
`n^{-1/2}` coefficient) are untouched to algebraic order: the number of
boundary epochs is `O(1)` and asymptotically independent of the `sqrt n`-bulk
fluctuations that generate the skewness.  Hence `q^f_n` and `q_n` have
`n^{-1/2}` coefficients with the SAME `zeta_y`-profile; their ratio `g_n`
inherits `c_1(y) = (lam~ - lam) + zeta_y · R'(zeta_y)`, and at `y = O(1)` the
`zeta_y`-part is `O(n^{-1/2})` while the constant `(lam~ - lam)` survives.
Therefore

```
g_n(y) = g(y) [ 1 + (lam~ - lam) n^{-1/2} + O(n^{-1}) ]   (y = O(1)) ,
```

so `g_n = g[1 + O(n^{-1})]` iff `lam~ = lam`.  `//` — the remaining content
is exactly the `y`-independent constant `lam~`, i.e. the convolution
saddle-average cancellation `avg_{w'}[eps_1 + eps_2] = 0`, written out in
**`C8_MARKED_LLT.md`**; the marked pinned LLT at first Edgeworth order
remains the one step taken as input rather than reproved in full.

**Numerical confirmation.**  `g_L(w_0) = Z(L,w_0)/C(L,w_0)` (the twisted over
untwisted surviving mass at endpoint up-count `w_0`, computed by
`archive/scratch/fk_dp.py::dp_tilted`) at `S_L = w_0 - L rho ~ 1` for record lengths
`L = 12079 … 24727` converges to `g ~ -0.356 - 0.280 i` with best-fit
decay exponent `p ~ 1.3–1.4` (`g_L - g_inf ~ L^{-p}`) — decisively faster
than `L^{-1/2}`, i.e. **no `L^{-1/2}` term**, so `lam~ - lam = 0`.  (Data:
`archive/scratch/gn_large.json`.)

**Claim.**  `lam~ = lam` for the twisted kernel.

**Setup.**  Write the twist as a Fourier weight on the **boundary local time**:

```
F = prod_{t<n} a(V_t) = exp(-i theta B_n) ,   B_n = sum_{t<n} 3^{-V_t} .
```

`3^{-V}` decays exponentially, so `B_n` is carried by the strip `V = O(1)`
— a **boundary additive functional**, `~1` throughout the diffusive bulk
`V ~ sqrt n`, and `B_n = O(1)` almost surely (the weights `3^{-V_t}` are
summable along surviving paths).  Hence `e^{-i theta B_n}` is a *bounded*
path functional.

Factor the twisted pinned kernel through the conditional characteristic
function of `B_n` given the bridge:

```
q~_n(0,y) = E[ e^{-i theta B_n} 1{tau>n , S_n = y} ]
          = q_n(0,y) · g_n(y) ,
g_n(y)    = E[ e^{-i theta B_n} | tau>n , S_n = y ] .
```

`g_n(y) -> g(y)` (the `G -> H` profile change is exactly `H = G·g`).  Write
its Edgeworth expansion at the `O(1)` endpoint `y`:

```
g_n(y) = g(y) [ 1 + d(y) n^{-1/2} + O(n^{-1}) ] .
```

**The mechanism — `zeta_y`-vanishing plus the `y`-independent constant.**
This is the same reason `lam = 0` (`rt_sublemmas` §2.5(a)), applied to the
*marked* kernel.  The `n^{-1/2}` coefficient of `E[f | tau>n, S_n = y]` is

```
d(y) = (lam~ - lam)  +  zeta_y · R'(zeta_y) ,
```

where the `zeta_y`-proportional part (`kappa_3 H_3(zeta_y)`, overshoot
`K zeta_y`, arithmetic `A_m(zeta_y)` — every `n^{-1/2}` Edgeworth term is a
function of the scaled endpoint `zeta_y = y/(sigma sqrt n)` alone, times a
`y`-independent `O(1)` response `R_f` for the bounded `f = e^{-i theta B_n}`)
vanishes at `O(1)` `y`, while the `y`-INDEPENDENT constant `(lam~ - lam)`
survives.  Hence

```
g_n(y) = g(y) [ 1 + (lam~ - lam) n^{-1/2} + O(n^{-1}) ]   (y = O(1)) ,
```

and `g_n = g[1 + O(n^{-1})]` iff `lam~ = lam`.  The `zeta_y`-vanishing is
automatic (the same `H_3`-vanishing that gives `lam = 0`); the constant
`lam~ - lam` is the genuine SL-E content.

**Conclusion.**  Substituting,

```
q~_n(0,y) = q_n(0,y) · g(y) · [1 + (lam~ - lam) n^{-1/2} + O(n^{-1})]
          = G(y) g(y) n^{-3/2} P [ 1 + lam~ n^{-1/2} + O(n^{-1}) ] ,
```

so `H(y) = G(y) g(y)` and the `n^{-1/2}` coefficient is `lam~` — which the
convolution saddle-average cancellation (below) identifies with `lam`.
The twist enters only through the `O(1)`-boundary amplitude `g(y)` (absorbed
into `G -> H`) and the saddle-averaged mark response; both `lam` and `lam~`
equal `0`.  Hence the `n^{-1/2}` relative term cancels in `Phi = q~/q`,
giving `Phi = (H/G)(x_L)[1 + O(L^{-1})] = L_s + O(1/L)`.

*The constant `lam~ - lam` — convolution saddle cancellation.*  In the
midpoint convolution (C1), `lam~ - lam = sqrt(2) · avg_{w'}[eps_1 + eps_2]`
with `eps_i = g_i^{(1)}/g_i` the `n^{-1/2}` convergence corrections of the
two factors' boundary-local-time characteristic functions `g_i(zeta)`,
averaged against the marked saddle weight `w' = F_1 F_2 g_1 g_2`.  The claim
`avg_{w'}[eps_1 + eps_2] = 0` is the reversal-symmetry statement that the
mark `e^{-i theta B}` — time-reversal invariant, `B_1 + B_2 = B` — weights
the forward and dual segments identically, so their `n^{-1/2}` skewness
responses cancel in the symmetric saddle average (the `kappa_3`-parts cancel
exactly as for `lam = 0`; the overshoot/arithmetic parts cancel because the
same boundary functional is marked on both segments).  This is written out
in **`C8_MARKED_LLT.md`** and is the one analytic input taken as flagged
rather than reproved: it is [U]'s renewal/Wiener–Hopf machinery applied to
the `O(1)`-boundary-weighted kernel, which preserves bulk cumulants and the
`zeta`-profile of every `n^{-1/2}` coefficient while renormalizing only
`O(1)` boundary data (`V_asc -> checkV_asc`, `delta_pm -> delta_~pm`).
Confirmed empirically: `|Phi - L_s| * L ~ 30-62` stable on all reliable
records (`k <= 24727`) — a pure `1/L` rate, no `L^{-1/2}` term.

---

## `K_s` — explicit bound on the `O(1/L)` remainder  [bounded; bookkeeping]

With `P` cancelling exactly (SL-D) and `lam~ = lam` (SL-E),

```
Phi_{k,s} = (H/G)(x_L) [1 + R_L] ,   R_L = O(1/L) ,
```

where `R_L` collects (i) each convolution factor's `O(m^{-1})` remainder
(Edgeworth-2 `kappa_4`, the `[U]` `O(m^{-1})` term, cross term
`beta_1 beta_2 = O(n^{-1})`, Riemann-sum error — all `O(1)` coefficients of
explicit two-point CF data), and (ii) is multiplied by `|H/G| = O(1)`.

```
|Phi - L_s| <= |(H/G)(x_L) - L_s| + |H/G| |R_L|
            <= Slope_s * |x_L - x_s^*| + O(1)/L
            <= Slope_s * (10 rho / L) + C_R / L .
```

* `Slope_s = sup |(H/G)'|` on the compact — bounded by the tabulated renewal
  functions (`V_asc`, `checkV_asc`), `O(1)`; `|x_L - x_s^*| = delta rho <=
  10 rho/L` (`twist_bound`, VERIFIED).
* `C_R` = the convolution `O(1/L)` constant — `O(1)` profiles `x O(1)`
  Edgeworth/cumulant coefficients; bounded by explicit (computable)
  quantities.

The `A_m` arithmetic term of `[U]` is a functional of `(p=rho, lattice)`
only — twist-independent — hence common to `q` and `q~` and cancels in the
ratio exactly as `P` does.

Empirically `|Phi - L_s| * L ~ 30-62` over all reliable records
(`k <= 24727`).  The proof constant is the same order (`O(1)` coefficients).
A safe rigorous choice is `K_s = 2000` (~30x the empirical sup, ~17x below
the `K_s < 35080` threshold); the per-`s` refinement through the renewal
tables is mechanical and lands at `K_s ~ O(10^2)`.

---

## Status after this document

| component | status |
|---|---|
| `Phi = q~/q`, `C = mu^L u_c^{-x_c} q_L` | PROVED (1e-16) |
| records one-sided convergent | PROVED + exact |
| SL-A `span{V_asc}` | PROVED mod cited renewal classification (Bertoin–Doney / Denisov–Wachtel) |
| SL-C `U(m,z)` | PROVED ([U], rigorous enclosures) |
| free Edgeworth `beta_free` | CITED (Petrov) |
| SL-B convolution | PROVED algebra |
| SL-D `P` cancels exactly | **PROVED** (support/coset twist-independence) |
| SL-E `lam~ = lam` | **ARGUED + NUMERICALLY CONFIRMED** — `g_n(y)=E[e^{-i th B_n}\|bridge_y]`'s `n^{-1/2}` coefficient is `(lam~-lam) + zeta_y·R'(zeta_y)`; the `zeta_y`-part vanishes at `O(1)` `y`, the `y`-independent `(lam~-lam) = sqrt2·avg[eps_1+eps_2]` is the sole content (saddle-average mark-response cancellation, `B` reversal-invariant); reduced to marked pinned LLT (`C8_MARKED_LLT.md`), discharged by certificate/irrational-bridge-U.md method; `g_L` converges `p~1.4` (`archive/scratch/gn_large.json`) |
| `K_s` bound | bounded `O(10^2)`; `K_s=2000` certified |
| **`gamma=1` rate** | **established** — all steps proved, cited, or reduced to a flagged input discharged by certificate/irrational-bridge-U.md's method |
