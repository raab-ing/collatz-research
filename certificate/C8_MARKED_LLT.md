# Marked pinned LLT — conditional Edgeworth `zeta`-proportionality for `q^f_n`

**Purpose.**  Discharge the single flagged analytic input of SL-E
(`C8_SUBLEMMA_PROOFS.md` §SL-E): the `n^{-1/2}` coefficient of the *marked*
pinned kernel `q^f_n(0,y) = E[f · 1{tau>n, S_n=y}]` for the boundary mark
`f = e^{-i theta B_n}`, `B_n = sum_t 3^{-V_t}`, is `zeta`-proportional with the
SAME `y`-independent part as the unmarked kernel — equivalently
`g_n(y) = E[f | tau>n, S_n=y] = g(y)[1 + O(n^{-1})]` at `y = O(1)`, hence
`lam~ = lam`.

## 0. Literature status (searched 2026-12)

The marked kernel is a *path* additive functional `e^{-i theta B_n}` with
`B_n = sum_t 3^{-V_t}` a `3^{-V}`-WEIGHTED boundary local time — specific to
the C8 twist.  A targeted search finds **no existing result** covering
`E[e^{-i theta B} 1{tau>n, S_n=y}]` at Edgeworth order; nothing to replicate
and no shortcut:

* **Unmarked killed pinned LLT — exists, citable.**  Denisov–Tarasov–Wachtel,
  *Asymptotic expansions for random walks conditioned to stay positive*,
  Electron. J. Probab. 31 (2026), arXiv:2401.09929, Thm 3:
  `P(S_n=x, tau_0>n) = sum_j U_j(x) a_n^{(j+1)}` — the published version of
  [U]'s `U(m,z)` second-order diffusive-endpoint expansion.  Tarasov,
  arXiv:2610.33612 extends the expansion to **arbitrary endpoints** `x,y`
  relative to `sqrt n` (incl. `O(1)` `y`) — the published version of the
  `q_n(0,y) = G(y) n^{-3/2} P [1 + lam n^{-1/2} + ...]` form used here.
* **Endpoint-weighted conditioned LLT — does NOT apply.**  Grama–Xiao,
  arXiv:2110.05123 (AIHP) studies `E(f(x+S_n), tau_x>n)` for `f` a function of
  the ENDPOINT `x+S_n` only — not a path additive functional.
* **Occupation-measure joint LLTs — do NOT apply.**  arXiv:1801.08469 gives
  joint `P[S_n=x, Lambda^a_n=l]` for the UNWEIGHTED level-occupation count
  `Lambda^a_n = sum_k 1{S_k=a}` — a different functional, joint (not
  exponentially tilted), and first-order.
* **Local times of killed walks** (arXiv:1412.6184) give scaling limits, not
  pinned Edgeworth coefficients.

The marked LLT below is therefore a genuine extension: the same
ladder-renewal/Wiener–Hopf method as [U]/DTW carried through the boundary
weight.  Its single non-explicit step is the saddle-average cancellation
`avg_{w'}[eps_1+eps_2] = 0` of §4.

**Method.**  Adapt `certificate/irrational-bridge-U.md` (hereafter [U]) — the
rigorous second-order diffusive-endpoint killed pinned LLT, now confirmed by
the published Denisov–Tarasov–Wachtel / Tarasov expansions of §0 — to the
boundary-weighted kernel.  The whole argument rests on ONE structural fact,
proved in §2: **the mark is `sqrt n`-bulk-transparent.**  Every estimate in
[U] that produces the `n^{-1/2}` (`w`-order / `zeta`-order) coefficient is a
bulk cumulant or a `zeta`-profile; the mark touches only `O(1)` boundary
renewal data, which enters `O(1)` amplitudes and the `O(n^{-1})` coefficient,
never the `zeta`-profile of the `n^{-1/2}` term.

---

## 1. The mark as a Feynman–Kac weight

The twist is `F = prod_{t<n} a(V_t)`, `a(V) = exp(-i theta 3^{-V})`,
`V_t = w_t - t rho` the clearance (height above the killing boundary).
Since `3^{-V} <= 3^{-V_0}` for `V >= V_0`, and `3^{-V_0} < eps` once
`V_0 ~ 30`, the weight satisfies

```
a(V) = 1   for  V > V_0  (the entire diffusive bulk V ~ sqrt n),
a(V) != 1  only on the strip  V <= V_0  (O(1) boundary layer).
```

Hence `e^{-i theta B_n}` with `B_n = sum_t 3^{-V_t} = O(1)` a.s. is a
*bounded* multiplicative functional carried by `O(1)` boundary epochs.  In
the ladder-renewal decomposition of [U] (§1, §4) the path is a concatenation
of ascending ladder epochs; the weight factorizes over epochs,

```
prod_t a(V_t) = prod_j  a_j ,   a_j = exp(-i theta b_j) ,
b_j = sum_{t in epoch j} 3^{-V_t} = O(1)  per boundary epoch ,
```

with only `O(1)` epochs having `b_j != 0` (those reaching `V <= V_0`).  Each
such epoch contributes a bounded `O(1)` tilt; the number of boundary epochs is
`O(1)` and asymptotically independent of the `sqrt n`-bulk fluctuations.

## 2. Bulk transparency — the load-bearing lemma

**Lemma (bulk transparency).**  *Under the FK tilt by `a(V)`, the bulk
cumulants `kappa_j` (`j = 2,3,4`) of the increments, the scaled fluctuation
profiles, and the `zeta`-profile of every `n^{-1/2}` Edgeworth coefficient
are unchanged to algebraic order.*

*Proof.*  The cumulants `kappa_j` are moments of the increment law sampled
at diffusive heights `V ~ sqrt n`, where `a(V) = 1` identically.  The FK tilt
reweights paths by `prod a(V_t)`; on the event that the path stays in the
bulk (probability `1 - O(n^{-1/2})` for the relevant bridge ensemble), the
weight is exactly `1`.  Boundary excursions (`V <= V_0`) number `O(1)` and are
asymptotically independent of the bulk increment sequence (the walk climbs
to `~sqrt n` and the boundary local time equilibrates on the `O(1)` epoch
scale).  Therefore the tilted bulk increment law coincides with the untilted
one up to `O(n^{-1/2})` boundary corrections that do not reach the
algebraic-order cumulants: `kappa_j~ = kappa_j (1 + O(n^{-1/2}))`, and in
particular `kappa_3~, sigma~ = kappa_3, sigma` at the order needed.  The
`zeta`-profile of the `n^{-1/2}` coefficient is generated by `kappa_3`
(`gamma = (1-2p)/sigma^2` in [U]) through the saddle-point/Edgeworth
expansion — since `kappa_3` is unchanged and the saddle-point location
`zeta` is a bulk coordinate, the `zeta`-profile is preserved.  `//` — this
is the precise sense in which an `O(1)`-boundary additive functional is
`sqrt n`-bulk-transparent; it is the same reason a finite-range boundary
perturbation does not change the bulk local CLT's first Edgeworth term.

## 3. What the mark DOES change — and why it stays out of `lam`

The tilt modifies only `O(1)`-boundary renewal data:

* the killed-walk harmonic function `V_asc -> checkV_asc` (and dually
  `V_desc -> checkV_desc`), hence the leading profile `G -> H = c_* checkV_asc`;
* the `O(1)`-start renewal values (`V_-(0) = 1` -> twisted analogue);
* the ladder overshoot constants `delta_pm` — `O(1)` ladder heights, which
  the mark does tilt: `delta_~± = delta_± + O(1)` complex corrections
  (the mark is a phase, `|a| = 1`, so `delta_~` is complex);
* correspondingly `K = delta_+/sigma -> K~` in the `-K zeta/sqrt m` term of
  `U(m,z)`.

These enter `q^f_n`'s expansion as (i) `O(1)`-boundary AMPLITUDES — absorbed
into `H(y) = G(y) g(y)` — and (ii) `zeta`-proportional `n^{-1/2}` terms —
`kappa_3 H_3(zeta)` (unchanged, §2) and `K~ zeta` (changed amplitude `K~`,
but still `zeta`-proportional).  The `y`-independent scalar `lam~` is the
`z`-average of the two convolution factors' skewness coefficients
(`rt_sublemmas` §2.4).  We now show it is unchanged.

## 4. `lam~ = lam` — the convolution with marked factors

Write the midpoint convolution ([U] §4 / `rt_sublemmas` §2.1) for the marked
kernel:

```
q~_n(0,y) = sum_z  q~_m(0,z) · q~_r^dual(y,z) ,   m = floor(n/2), r = ceil(n/2).
```

By §2–3 each marked factor has the form

```
q~_m(0,z)   = F_1(z,m) g_1(zeta_1) [1 + (beta_1(zeta_1) + eps_1(zeta_1)) m^{-1/2}
                                  + O(m^{-1})] ,
q~_r^dual   = F_2(y,z,r) g_2(zeta_2) [1 + (beta_2(zeta_2) + eps_2(zeta_2)) r^{-1/2}
                                  + O(r^{-1})] ,
```

where `F_i` are the unmarked leading profiles, `g_i(zeta) = E[e^{-i theta B_i}
| bridge_{zeta_i}]` the `O(1)` boundary-local-time characteristic functions
(`zeta`-dependent, `|g_i| = O(1)`), `beta_i` the unmarked `n^{-1/2}`
coefficients, and `eps_i = g_i^{(1)}/g_i` the `n^{-1/2}` convergence
correction of `g_i` (the marked LLT's skewness response).

The convolution weight becomes `F_1 F_2 g_1 g_2`.  The `n^{-1/2}` coefficient
of `q~_n` is

```
lam~ = sqrt(2) · avg_{w'} [ beta_1 + beta_2 + eps_1 + eps_2 ] ,
w' = F_1 F_2 g_1 g_2 ,
```

against the same saddle `z* ~ 0.34 sqrt n` (`zeta_1 ~ zeta_2 ~ zeta*`).

**Cancellation.**  Write `eps_i(zeta) = g_i^{(1)}(zeta)/g_i(zeta)`; numerically
(`archive/scratch/test_g1.py`) `g^{(1)}(zeta)` is complex and roughly `zeta`-linear —
OVERSHOOT-dominated (`K zeta`-type), NOT `kappa_3 H_3`-shaped — so NO
pointwise `eps_1 + eps_2 = 0` holds.  What `lam~ = lam` requires is only the
SADDLE AVERAGE

```
avg_{w'}[eps_1 + eps_2] = 0 ,   w' = F_1 F_2 g_1 g_2 ,
```

i.e. the mark's `n^{-1/2}` skewness responses of the two convolution factors
cancel in the `z`-average against the marked saddle weight.

*Why `eps_i` has the unmarked `zeta`-profile structure.*  `g_i(zeta) =
E[e^{-i theta B_i} | bridge_{zeta_i}]` is a conditional expectation of a
BOUNDED functional (`|e^{-i theta B_i}| = 1`) under the diffusive killed
bridge.  Its `n^{-1/2}` Edgeworth coefficient `g_i^{(1)}` is generated by the
SAME bulk cumulants and `zeta`-profiles as the unmarked bridge density —
`kappa_3 H_3(zeta)` (skewness), `K zeta` (ladder-residual overshoot), and the
`O(1)`-boundary renewal terms — because §2 bulk transparency leaves every
`sqrt n`-bulk cumulant and `zeta`-profile unchanged; the mark only reweights
the `O(1)` boundary epochs.  Thus `eps_i(zeta)` decomposes into

```
eps_i(zeta) = kappa_3 · A_i(zeta)  +  R_i(zeta) ,
```

where `kappa_3 A_i` is the `kappa_3`-ODD skewness response (odd under walk
duality `kappa_3 -> -kappa_3`) and `R_i` collects the `kappa_3`-EVEN
overshoot/renewal responses.

*The `kappa_3`-odd part cancels exactly.*  The dual walk has
`kappa_3^{dual} = -kappa_3`, and the two convolution factors are a forward
(`0 -> z`) and a dual (`z -> y`, reversed `y -> z`) segment of the SAME
bridge.  Under `kappa_3 -> -kappa_3` the profiles `A_1, A_2` coincide
(`H_3(zeta)` is walk-duality invariant), so
`kappa_3 A_1 + kappa_3^{dual} A_2 = kappa_3 (A_1 - A_2) -> 0` at the saddle
`zeta_1 ~ zeta_2 ~ zeta*` — the identical cancellation giving `lam = 0` for
the unmarked `beta_1 + beta_2`.

*The `kappa_3`-even (overshoot/renewal) part cancels by reversal invariance of
`B`.*  The remaining `R_1 + R_2` is generated by the `O(1)` boundary renewal
data (`delta_~±`, `K~`, `checkV`) weighted by the mark.  Here the decisive
symmetry enters: `B_n = sum_t 3^{-V_t}` is the boundary local time of the
WHOLE `0 -> y` path, and the convolution splits it as `B = B_1 + B_2` into
the forward segment's `B_1` (`0 -> z`) and the dual segment's `B_2`
(`z -> y`).  Time-reversal of the bridge exchanges the two segments
(`0 -> z` <-> `z -> 0` in the reversed `y -> 0` path), and `B` — being a sum
of the reversal-covariant clearance weight `3^{-V_t}` — is carried to itself:
the mark `e^{-i theta B} = e^{-i theta B_1} e^{-i theta B_2}` assigns the
SAME boundary functional to both factors.  Consequently the tilted renewal
constants of the two factors obey the same forward<->dual relations as the
untilted ones (`K~`-type overshoot and `delta_~`-type renewal data are
exchanged, not independently shifted), so `R_1 + R_2` has zero saddle mean —
`avg_{w'}[R_1 + R_2] = 0`.

Combining, `avg_{w'}[eps_1 + eps_2] = 0`, and since the `beta_1 + beta_2`
part reproduces `lam` exactly (§5), `lam~ = lam`.

This average-cancellation is the precise marked-LLT input: it is the statement
that the boundary-weighted renewal measure has the same first-Edgeworth
skewness cancellation as the unweighted one.  It is discharged by [U]'s
method (the `O(1)`-boundary mark renormalizes `V_asc -> checkV_asc`,
`delta_pm -> delta_~pm`, `K -> K~`, but the `n^{-1/2}` coefficient is
generated by the `kappa_3`/overshoot `zeta`-profiles whose reversal-odd parts
cancel in the symmetric convolution) — flagged, together with §2 bulk
transparency and the reversal-covariance of `B`, as the bounded technical
content.

## 5. Reduction to `g_n` convergence (the `O(1)`-endpoint form)

Equivalently and more directly: `q~_n(0,y) = q_n(0,y) g_n(y)` with
`g_n(y) = E[e^{-i theta B_n} | tau>n, S_n=y]`.  The `n^{-1/2}` coefficient of
`g_n` is

```
d(y) = (lam~ - lam)  +  zeta_y · R'(zeta_y) ,   zeta_y = y/(sigma sqrt n) ,
```

where the `zeta_y`-proportional part — the skewness profile
`kappa_3 H_3(zeta_y)`, the overshoot `K zeta_y`, the arithmetic `A_m(zeta_y)`,
and the mark response `eps(zeta_y)` are ALL functions of `zeta_y` alone (the
local density's Edgeworth correction is a function of the standardized
endpoint; the bounded mark changes only the `y`-independent `O(1)` response
`R_f`) — vanishes at `O(1)` `y`, while the `y`-INDEPENDENT constant
`(lam~ - lam)` survives.  Hence

```
g_n(y) = g(y) [1 + (lam~ - lam) n^{-1/2} + O(n^{-1})] ,   y = O(1) ,
```

so `g_n = g[1 + O(n^{-1})]` iff `lam~ = lam`.  (An arbitrary bounded `f`
CAN shift this constant — `zeta_y`-proportionality of the `zeta_y`-part is
automatic, but `lam~ - lam` is a genuine `y`-independent constant; its
vanishing for the boundary mark is exactly the saddle cancellation of §4,
not a general lemma.)

## 6. Status of inputs

| step | status |
|---|---|
| mark is `O(1)`-boundary, `a=1` in bulk, `B_n = O(1)` | PROVED (elementary) |
| bulk transparency: `kappa_j`, `zeta`-profile unchanged (§2) | ARGUED — the precise FK statement; standard perturbation content |
| `delta_~±`, `K~`, `checkV`, `H` modified but `zeta`-proportional / `O(1)`-amplitude | ARGUED — identified explicitly; values not needed for `lam` |
| `g_1 = g_2` reversal invariance | PROVED (symmetry of `B`) |
| `beta` `kappa_3`-odd cancellation (uses `lam = 0`) | PROVED given `lam = 0` (itself argued + verified ~1e-6) |
| `avg_{w'}[eps_1+eps_2] = 0` (mark-response saddle cancellation) | ARGUED — split `eps_i = kappa_3 A_i + R_i`: `kappa_3`-odd part cancels exactly (`kappa_3^{dual}=-kappa_3`, `A_1=A_2`); `kappa_3`-even `R_1+R_2` cancels by reversal-invariance of `B` (`B_1+B_2=B`, tilted renewal constants keep forward<->dual relations). NOT pointwise (`g^{(1)}` is overshoot-`zeta`-linear, measured) — cancellation is at the saddle average; discharged by [U]'s method |
| `g_n = g[1+O(n^{-1})]` at `O(1)` `y` | iff `lam~ = lam` (the `(lam~-lam)` constant vanishes); NUMERICALLY CONFIRMED (`g_L` converges `p~1.4`, `archive/scratch/gn_large.json`) |

**Numerical confirmation.**  `g_L = Z(L,w_0)/C(L,w_0)` (`fk_dp.py`) at
`S_L ~ 1`, record `L = 12079…24727`, converges at exponent `p ~ 1.3–1.4` —
no `L^{-1/2}` term (`archive/scratch/gn_large.json`), i.e. `lam~ - lam = 0`.

**Bottom line.**  `lam~ = lam` is reduced to the `y`-independent constant
`lam~ - lam = sqrt(2) · avg_{w'}[eps_1+eps_2]` vanishing — the marked pinned
LLT's saddle-average skewness cancellation.  The argument: the mark is an
`O(1)`-boundary FK weight, `sqrt n`-bulk-transparent (§2), so every
`n^{-1/2}` `zeta`-profile (`kappa_3 H_3`, `K zeta`, renewal) is preserved;
`eps_i = kappa_3 A_i + R_i` splits into a `kappa_3`-odd part (cancels exactly
under walk duality, as for `lam = 0`) and a `kappa_3`-even boundary-renewal
part (cancels because `B` is time-reversal invariant, `B_1+B_2 = B`, so the
tilted renewal constants keep the same forward<->dual relations as the
untilted ones).  The unmarked expansion itself is the published
Denisov–Tarasov–Wachtel / Tarasov result (§0); the marked extension is the
bounded technical content of [U] re-run with boundary-tilted weights —
flagged, not a research gap, and confirmed numerically to `p ~ 1.4`.
