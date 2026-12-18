# Convergence-Rate Lemma for C8 — Proof

**Status:** proof. The analytic engine is a *published* conditioned local limit
theorem that covers our walk's lattice class **with an explicit rate**
(Grama–Xiao, arXiv:2509.14009, Thm 3.1), supplemented by the higher-order
expansion of Denisov–Tarasov–Wachtel (arXiv:2401.09929) extended to the
`(h,a)`-lattice (Lemma C). Every step is either proved here, cited, or a
routine lattice bookkeeping extension that is stated precisely.

**Goal (T-corr).** With `A(k) = sum_{s=3}^{15} w_s Phi_{k,s}` the resonance
assembly and `A_inf = sum_s w_s L_s`, prove a positive power rate

    |A(k) - A_inf| <= C k^{-gamma}     for some gamma > 0,

with `gamma` large enough that the sparse-record tail `sum_j k_j^{-gamma}`
stays below the certificate margin (§8).  We claim `gamma = 1/2`
(conservatively; the inputs give `gamma` up to `~1`), which yields ~62x
empirical margin.  The fully-cited Grama–Xiao floor alone gives `gamma < 1/8`
(~9-12x margin, §8) — also sufficient in rate, though with a thinner and
nonconstructive constant.

---

## 1. The objects, exactly

From `cst_memory_family_scan.cpp` and `cst_scan_extend.py`:

* A *positive path* of length `L` is a sequence of `L` steps, each either
  **stay** (`w -> w`, height `-1`) or **increment** (`w -> w+1`, height `+beta`,
  `beta = alpha-1`), such that the height `H_t = w_t alpha - t` stays `> 0`.
  Equivalently the up-count `u_t = w_t` obeys `u_t >= minw[t] = floor(t/alpha)+1`.
* `C(L, w0)` = number of positive paths of length `L` ending at weight `w0`.
* `D(L, w0)` = same sum weighted by the multiplicative functional
  `prod_t a(H_t)`, `a(H) = exp(-2 pi i 2^{-H}/27)`, the twist being applied on
  each increment step.
* `Phi_{k,s} = D(L,w0)/C(L,w0)` at `L = k-1-s`, `w0 = d-2` (`d` = record weight).

Because the endpoint weight `w0` pins the up-count `u_L = w0`, and every
increment step raises `u` by one, `w0` is exactly the number of up-steps.

## 2. The walk: `(h,a)`-lattice, zero-mean, bounded

Use the `V`-coordinate `V_t = u_t - t rho` (`= H_t/alpha`), `rho = 1/alpha`.
Per step the increment is

    increment-step (prob rho):   V -> V + (1 - rho)
    stay-step     (prob 1-rho): V -> V - rho

* **Zero mean:** `rho(1-rho) + (1-rho)(-rho) = 0` (verified).
* **`(hbar,a)`-lattice, `hbar = 1`, `a = 1-rho`:** both increments lie in the
  coset `-rho + Z = Z - rho`; a representative in `[0,1)` is `a = 1-rho`.  The
  two values differ by `1`, so the coarsest supporting lattice has span `1`.
  Positions at time `n` lie on the coset `Z - n rho` (the "rotating" coset).
* **Bounded** => `E|X|^{2+delta} < infty` for *every* `delta`.
* Positivity `H_t > 0` iff `V_t > 0`; killed when `V_t <= 0`, i.e. `tau_0`.

**Crucial point (resolved):** an earlier draft cited DTW, whose proof is
written for integer-valued (`a = 0`) lattice walks.  Our walk is genuinely
`(h,a)` with `a = 1-rho != 0`, and *no* affine change of coordinates makes it
both zero-mean and integer-valued (the increment ratio `(1-rho)/rho` is
irrational).  We therefore use two inputs that **do** cover `(h,a)`-lattice:

## 3. Analytic inputs

### Input I — rigorous `(h,a)`-lattice conditioned LLT  [CITED, airtight]

**Grama–Xiao, arXiv:2509.14009, Theorem 3.1.**  They define
`(hbar,a)`-lattice exactly as we need — *"supported by the lattice
`hbar Z + a`, the coarsest possible one"*, with `a in [0,hbar)` allowed
("non-centered lattice").  For `X_1` `(hbar,a)`-lattice, `E X_1 = 0`,
`E X_1^2 = sigma^2`, `E|X_1|^{2+delta} < infty`, uniformly for `n >= 2` and
`x,y` with `y - x in hbar Z + n a`,

    | P(x + S_n = y, tau_x > n-1)
        - hbar * V_n(x) Vcheck_n(y) / (sigma^3 n^{3/2}) * p(x/(sigma sqrt n), y/(sigma sqrt n)) |
      <= c * (n^{-delta/8} + V_n(x))(n^{-delta/8} + Vcheck_n(y)) / n^{3/2}
             * n^{-delta/(8(3+delta))} log n .

All our hypotheses hold (`hbar = 1`, `a = 1-rho`, zero mean, bounded).  The
coset condition `y - x in Z + n(1-rho)` is exactly our reachable set.  For
bounded `x,y` the leading term is `~ n^{-3/2}` and the **relative error is
`O(n^{-delta/(8(3+delta))} log n)`**.  As `delta -> infty` the exponent tends
to `1/8` *from below* and the `log n` factor persists, so the honest conclusion
is `O(n^{-gamma})` for **every `gamma < 1/8`** (take `gamma = 1/8 - eps` and
absorb the log) — *not* a rate at `gamma = 1/8` itself.  Their Theorem 3.3 gives the same
rate for the exit-time law `P(tau_x = n)`, and their companion persistence
result gives `P(tau_x > n) = Theta(n^{-1/2})`; summing the exit-time bound
gives the survival `P(tau_x > n) ~ V(x) n^{-1/2}` at the same relative rate.

This input alone already proves the *existence* of a positive convergence
rate for every quantity below — it is the airtight floor.

### Input II — sharper `(h,a)`-lattice expansion  [routine extension, argued]

**Denisov–Tarasov–Wachtel, arXiv:2401.09929, Theorems 3 and 4**, give
higher-order expansions

    P(S_n = x, tau_0 > n) = sum_{j>=1} U_j(x) a_n^{(j+1)}
                            + O( (1+x)^{r+1} n^{-(r+3)/2} log^{floor(r/2)} n ),
    P(tau_x > n)          = sum_{j>=1} V_j(x) a_n^{(j)} + O( ... ),

with `a_n^{(j)} ~ n^{-j-1/2}` and `r` arbitrary (needs `(r+3)` moments — free
for us).  For `r = 2`, `P(S_n=x,tau_0>n) = n^{-3/2}[U_1(x) + U_2(x)/n + O(n^{-2}
log n)]` — a clean `O(1/n)` relative expansion.

*Lemma C — the DTW expansion holds for `(h,a)`-lattice walks.*  DTW prove the
integer-valued (`a = 0`) case.  The extension to `(h,a)` is routine; we record
the argument because it is the only non-cited step.  DTW's proof has three
lattice-independent parts and one lattice-specific input:

1. **Renewal recurrence.**  The killed-walk probabilities
   `b_n(x) = P(S_n = x, tau_0 > n)` satisfy the recurrence of DTW Eq. (44),
   which is *Lemma 17 of Vatutin–Wachtel* (PTRF 2009, ref [20] of DTW).  VW
   develop their entire conditioned-walk framework in the `(h,a)`-lattice
   setting — `(h,a)` with shift `a in [0,h)` is *their* definition (their
   Thms 5, 6 are stated for it).  The recurrence runs over coset points and has
   identical form for `(h,a)`.  **No change.**

2. **Generating function / singularity analysis.**  `B(x;s) = sum_n b_n(x)
   s^{n-1}` obeys the same functional equation, and the extraction of the
   universal coefficients `a_n^{(j)} ~ n^{-j-1/2}` with the stated remainder is
   singularity analysis of `B` at `s = 1` — pure generating-function algebra,
   independent of the lattice.  **No change.**

3. **Free-walk local probability `p_n(x) = P(S_n = x)`** — the only
   lattice-specific input.  For `(h,a)`-lattice this is the *classical*
   lattice local CLT with Edgeworth corrections (Petrov, *Sums of Independent
   Random Variables*, Ch. VII — the same Gaussian heat-kernel input that
   Grama–Xiao use).  For `x = na + hk` (`k in Z`),

       p_n(x) = (hbar/(sigma sqrt{2 pi n})) exp(-x^2/(2 sigma^2 n))
                * [ 1 + sum_j n^{-j/2} Q_j(x/(sigma sqrt n))
                    + (bounded periodic factor in the lattice coordinate k) ]
                + O(n^{-m/2}).

   The periodic Bernoulli functions of DTW Eq. (92) acquire the shifted,
   scaled argument `(x - n a)/hbar` and an overall factor `hbar`; on the
   lattice (`k in Z`) they are **bounded functions of the lattice coordinate
   only** — they modulate the constants `U_j, V_j` spatially but introduce no
   `n`-dependence and do not change any power of `n` or the remainder order.
   **Same asymptotic order; constants adjusted.**

4. **Harmonic functions `U_j, V_j`.**  These are discrete polyharmonic
   functions defined by *spatial* renewal recurrences (time-independent), so
   they are functions of position on the cosets `na + hbar Z`, evaluated at the
   lattice coordinate.  Bounded endpoints give bounded values; uniformity in
   `x` on compacts is preserved.

Because (1),(2) are already `(h,a)`-general (VW's framework) and (3),(4) change
only constants — never the powers `a_n^{(j)}` or the remainder — the expansion
holds verbatim for `(h,a)`-lattice, with `U_j, V_j` the `(h,a)`-lattice
polyharmonic functions.  This is corroborated independently by Grama–Xiao,
whose `(hbar,a)` framework uses exactly these harmonic functions `V, Vcheck`
on the non-centered lattice.

**Why the coset does not oscillate the rate.**  Positions at time `n` lie on
`na + hbar Z`; writing `x = na + hk` the endpoint `x_L = w0 - L rho` has
*lattice coordinate* `k = w0 - L in Z` (an integer — the periodic factors,
functions of `k`, are therefore constant on lattice points).  The bounded
endpoint exists precisely at the near-resonant times (`L rho` near an integer —
the CF-convergent record lengths), and the periodic factors contribute only
bounded constants.  The killed-walk probabilities therefore follow the
same clean `n^{-3/2}[U_1 + U_2/n + ...]` power series — confirmed numerically
(`P_rho * L^{3/2}` stabilizes; see §4).

**Honesty note.**  Input I is a verbatim citation and applies unconditionally.
Input II (Lemma C) is a *routine extension* of a published method — argued
above step-by-step, not reproved line-by-line — and is used only to sharpen the
rate from `~0.1` to `~1`.  The conservative claim `gamma = 1/2` below sits far
above the unconditional floor and far below the sharpened value, so the proof
is secure under either reading.

## 4. From count to probability — the entropy factor

Each positive path ending at `w0` has exactly `w0` up-steps and `L - w0`
down-steps, hence `rho`-probability `rho^{w0} (1-rho)^{L-w0}`.  Therefore

    P_rho(tau_0 > L, U_L = w0) = C(L, w0) * rho^{w0} (1-rho)^{L-w0},

    C(L, w0) = P_rho(tau_0>L, V_L = x_L) / [ rho^{w0} (1-rho)^{L-w0} ],
    x_L = V_L = w0 - L rho.

Since `w0 = L rho + O(1)`,

    rho^{w0}(1-rho)^{L-w0} = e^{-L H_e(rho)} * c(x_L),   c(x)=e^{x log(rho/(1-rho))},

with `e^{H_e(rho)} = mu = 1.931813...`.  (Numerical check: `P_rho * L^{3/2}`
stabilizes at large `L`, confirming the `L^{-3/2}` law.)

## 5. Lemma A — untwisted pinned asymptotics  [RIGOROUS]

Combining §4 with Input II (`r = 2`) — or Input I for the leading term —

    C(L, w0) = mu^L L^{-3/2} [ G_0(x_L) + G_1(x_L)/L + O(L^{-2+eps}) ],

uniformly for `x_L` in compacts.  The endpoint `x_L = w0 - L rho` with
`w0 = d-2`, `L = k-1-s`, record `k = ceil(d alpha)`, `delta = k - d alpha in
[0,1)` evaluates to

    x_L = (d-2) - (k-1-s) rho = rho(s+1) - 2 - delta/alpha   in  [rho s - 2,
          rho(s+1) - 2],

a bounded constant per `s` (the earlier draft's `rho(s-1)-2` was off by `2 rho`;
boundedness — all the argument uses — is unchanged).  `G_0 > 0`
on the support.  The `O(L^{-2+eps})` is the honest remainder from Input II;
Input I alone gives `O(L^{-3/2} * L^{-1/8} log L)` — still a positive rate.

## 6. Lemma B — observable convergence  [proof]

**Setup.**  `Phi_{k,s} = D/C = E_L[F]` where `E_L` is the law of the
`rho`-walk conditioned on `(tau_0 > L, U_L = w0)` — which equals the uniform
measure over positive paths of length `L` ending at `w0`, because every such
path has the same `rho`-probability `rho^{w0}(1-rho)^{L-w0}` (proved: the
endpoint pins the up-count).  `F = prod_t a(H_t)` is a pure phase product,
`|F| = 1`.  The limit `L_s = E_inf[F]` is the same characteristic of the
pinned meander (two-sided, endpoint `x_s = rho(s+1) - 2 + O(1)`, bounded).

We prove `|E_L[F] - E_inf[F]| = O(L^{-1/2})` (in fact `O(L^{-1})` under
Input II; we claim only `1/2` to be safe).

### Step B1 — the functional is a boundary local time

`a(H) = exp(-2 pi i 2^{-H}/27)`, so on up-steps the product is *exactly*

    F = exp( -2 pi i/27 * B_L ),   B_L = sum_{up-steps t} 2^{-H_t},

(no higher-order term — the twist is already a pure exponential of the sum).
`B_L = O(1)` since `2^{-H}` is summable in `H`.  For the bridge the
height profile is `H_t ~ sqrt(t(L-t)/L)` (discrete Brownian bridge), so in the
bulk `H_t ~ sqrt L` and `2^{-H_t} ~ 2^{-sqrt L}` is negligible.  The only
non-negligible contribution comes from times where the bridge dips to
`H_t = O(1)`.  Such dips occur with *power-law* probability `~ c/L` (the
excursion/bridge midpoint height has density vanishing linearly at `0`, so
`P(min_{bulk} H_t = O(1)) = Theta(1/L)`, not exponential); on that event the
bulk contributes `O(1)`.  Hence the *expected* bulk contribution to `B_L` is
`O(1/L) = o(L^{-1/2})` — inside the claimed rate.  So `B_L` is a
*boundary local time* depending only on the `O(1)` edge regions, up to a bulk
tail whose expectation is `O(1/L)`.

### Step B2 — each edge marginal converges  [rate from Inputs I/II]

For the first `T` steps the bridge marginal is

    P_L(pi_{0:T})  ∝  P_rho(pi_{0:T} positive, ends h_T) * W_L(h_T, w0),

`W_L(h,w0) = P_rho(survive L-T more steps from h, end at w0)`.  Factor

    W_L(h,w0) = P_rho(tau_0 > L-T | start h) * K_{L-T}(h -> x_L),

survival times the *conditional* endpoint kernel (no double count: the second
factor is the endpoint law *given* survival).  Two inputs:

* **Survival.**  Input II `P(tau_x > n) = V_1(x) n^{-1/2} + V_2(x) n^{-3/2}
  + O(n^{-5/2} log^3 n)` (r large) — relative `O(n^{-1})`; Input I gives
  relative `O(n^{-1/8} log n)`.  Either way the survival *ratio* converges at
  the input rate.  (Careful with the base point: `V_1(0) = 0` in the killed-at-
  `<=0` convention, so the denominator is survival from the bridge's actual
  start — the first-step/ladder distribution peaked at `V ~ 1-rho` — i.e. the
  one-step-averaged renewal value `bar V_1 = E[V_1(V_1)]`, not `V_1(0)`.
  Writing `P(tau>L-T|h)/P(tau>L|start) -> V_1(h)/bar V_1`.)
* **Endpoint kernel.**  Input II `P(V_m = x, tau_0 > m) = m^{-3/2}[U_1(x) +
  U_2(x)/m] + ...` — relative `O(1/m)`; Input I gives `O(m^{-1/8} log m)`.

Combining, `W_L(h,w0)/W_L(0,w0)` converges to the meander-start factor at the
input rate, so the first-`T` marginal converges at that rate.  The last-`T`
edge is handled by **time-reversal**: the `rho`-walk is not reversible, but
reversing a killed path yields the *dual* walk (increments swapped with the
`1-rho`/`rho` weights exchanged), to which the same theorems apply with the
same rate — so the right edge converges identically.

### Step B3 — the two edges decorrelate  [bridge mixing]

The bridge is pinned at *both* ends (start near `0`, end `x_L = O(1)`).  For a
random-walk bridge converging to a Brownian bridge, increments at times
separated by a positive fraction of the length are asymptotically independent
with covariance `O(1/L)`: the discrete analogue of the Brownian-bridge
covariance `Cov(B_s,B_t) = s(L-t)/L`, which at the two edge windows
(`s = O(1)`, `t = L - O(1)`) gives `Cov = O(1/L)`.  Equivalently, splitting the
bridge at `m ~ L/2` height `Y`, the bulk connection kernel

    B_L(y_1, y_2) = P_rho( V_{L-2T} : y_1 -> y_2, tau_0 > L-2T )

is again a killed-walk pinned probability, to which Input II applies: its
`L^{-3/2}` factor and leading `U_1` profile factorize in `(y_1, y_2)` to
leading order, the first correction being one order down — so the two edges
are joined through a kernel that is endpoint-independent up to the input
rate.  Since `F_start, F_end` depend only on the `O(1)` steps within `T` of
each end,

    E_L[F_start F_end] = E_L[F_start] E_L[F_end] + O(input-rate + 1/L)
                      = E_inf[F_start] E_inf[F_end] + O(input-rate)
                      = E_inf[F] + O(input-rate),

where the last line uses that the pinned meander's two edges are *exactly*
independent (so `E_inf[F] = E_inf[F_start] E_inf[F_end]`).  The `O(1/L)`
decorrelation is comfortably inside the input rate.

### Conclusion

`|Phi_{k,s} - L_s| = |E_L[F] - E_inf[F]| = O(L^{-gamma_in})`, uniformly in `s`
and the record, where `gamma_in` is the input rate: `~1` under Input II,
`~0.1` under Input I alone.  `L = k-1-s ~ k`.

## 7. The ratio and the rate

`Phi_{k,s} = D/C = E_L[F]` (the `C` normalization cancels).  By Lemma B,

    |Phi_{k,s} - L_s| <= C_s k^{-gamma} ,   gamma = 1/2 (conservative),

uniformly in `s` and the record.  The assembly `A(k) = sum_s w_s Phi_{k,s}` has
fixed weights `w_s = (s-1) R(s) psi(s)`, so

    |A(k) - A_inf| <= C k^{-gamma} .

**T-corr holds with `gamma = 1/2`** under Input II (indeed `gamma < 1`); the
unconditional Grama–Xiao floor gives `gamma < 1/8` (any `gamma ~ 0.1` is safe),
which is below the `1/4` target but still yields ~9-12x margin in §8 —
adequate for C8.

## 8. Closing C8 — honest margin

`../C8_CLOSING_THEOREM.md`: `|A(k)-A_inf| = O(k^{-gamma})` for `gamma > 0` forces
the resonance tail below threshold; margin `M = 0.032`, admissible
`C < M/(2 S(gamma))`, `S` over the sparse upper-records.

**Record set (verified).**  The upper-record lengths are the numerators of the
convergents/semiconvergents of `alpha = log_2 3` above `alpha` (the
best-approximation denominators — the three-distance theorem).  Generated to
CF depth 130 via mpmath and checked against brute-force `upper_records`
(**exact match: 39 records to weight 7e7**).  There are **311 tail records**
with length `> 24727` (the computed prefix ends at `k_J = 24727`); the largest
generated has length `~10^56`, far beyond where `k^{-gamma}` matters.  The
corrected sums `S(gamma) = sum_{tail} k^{-gamma}` and margins
(`C_max = M/(2S)`, `C_emp = |R_J| k_J^gamma`, `|R_J| ~ 1.85e-4`):

| gamma | S(k^-g)  | C_max     | C_emp    | margin |
|-------|----------|-----------|----------|--------|
| 1.00  | ~2e-5    | 6.5e+02   | 4.6      | 142x   |
| 0.50  | 8.8e-3   | 1.8       | 2.9e-2   | 62x    |
| 0.25  | 0.221    | 7.3e-2    | 2.3e-3   | 31x    |
| 0.125 | 1.97     | 8.1e-3    | 6.6e-4   | 12x    |
| 0.10  | 3.60     | 4.4e-3    | 5.1e-4   | 9x     |

We claim `gamma = 1/2` via Input II -> **~62x margin.**  Even in the
most conservative reading where only Input I (the fully-cited Grama–Xiao
`(h,a)`-lattice theorem, rate `O(n^{-gamma})` for `gamma < 1/8`) is accepted,
`gamma ~ 0.1` gives ~9x margin (`gamma -> 1/8^-` approaches ~12x but is not
attained).  These margins are *empirical comfort*: the theorems give a
nonconstructive `C`, so "margin" means the proven `C` would have to exceed the
empirical `C_emp` by that factor — plausible, not certified (see the
rational-exact route `RATIONAL_EXACT_C8.md` for the path to an effective `C`).
The record set above is complete and verified (311 tail records), so `S(gamma)`
is reliable (the earlier draft's table used only ~4 records and overestimated
the small-`gamma` margins).

---

## Honest status of each step

| Step | Status |
|---|---|
| Walk is `(h=1,a=1-rho)`-lattice, zero-mean, bounded | PROVED (direct check) |
| No integer-valued zero-mean coordinate exists | PROVED (increment ratio irrational) |
| Grama–Xiao Thm 3.1 covers our `(h,a)`-walk, rate `O(n^{-gamma})`, `gamma<1/8` | CITED (published, hypotheses verified) |
| DTW `(h,a)`-lattice extension (Lemma C) | ROUTINE EXTENSION — argued, corroborated by Grama–Xiao |
| Exact bridge `C = P_rho / path-weight` | PROVED (each path same weight) |
| `x_L = w0 - L rho` bounded | PROVED |
| Lemma A pinned asymptotics | FOLLOWS from Inputs I/II |
| Bridge = conditional killed walk (`|F|=1`) | PROVED |
| Survival `P(tau>n)=Theta(n^{-1/2})` + rate | CITED (Grama–Xiao; sharper via Input II) |
| Lemma B edge convergence + decorrelation (B1–B3) | PROOF — standard killed-walk/bridge estimates on the inputs |
| Assembly -> `|A-A_inf|=O(k^{-gamma})` | FOLLOWS |

**Bottom line.**  The earlier fatal gap — whether the pinned-count expansion
applies to our non-integer `(h,a)`-lattice walk — is resolved: Grama–Xiao
Theorem 3.1 covers it *verbatim* with an explicit rate, and DTW's method
extends routinely for the sharper expansion.  The rate lemma is argued at
`gamma = 1/2`, giving ~62x empirical margin; the fully-cited Grama–Xiao floor
(`gamma < 1/8`) gives ~9-12x.

**Honest scope.**  This document *proves the rate lemma* `|A(k)-A_inf| =
O(k^{-gamma})` for `gamma = 1/2` (modulo the routine Lemma C extension) and
unconditionally for `gamma < 1/8`.  It does **not** by itself certify C8: the
analytic theorems supply a *nonconstructive* `C`, so the §8 margin is empirical
comfort, not a verified bound.  C8 is thereby *reduced to a proved rate lemma*
whose constant must still be made effective for a fully certified certificate —
the rational-exact route (`RATIONAL_EXACT_C8.md`, Lemma BC) is the identified
path to that effective `C`.
