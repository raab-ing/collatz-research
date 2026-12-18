# R1d — Making Lemma B effective: minimal survival hypothesis and explicit `K_s`

**Status:** findings memo (read-only on proof docs).  All numerics in `scratch/`.
**Bottom line:** the `1/L` rate is real, robust, and essentially *exact*:
`|Phi_{k,s}-L_s| = K_s/k` with `K_s` constant to `~0.1%` over the largest
records `k = 75235…301994` (scan-ext2), `K_s ≈ 31 (s=3) … 60 (s=15)` monotone
in `s`.  Validated DP reproduces the scan to 6 digits.  The cleanest route to
an *explicit* `K_s` is **not** the doc's edge-marginal argument but a
partition-function ratio: `Phi = D/C` where `D` is the *boundary-twisted* killed
walk.  Both `D` and `C` obey the same pinned local-CLT expansion; the twist is a
summable, finite-height perturbation, so it changes only the algebraic
coefficients, never the exponential rate `mu` or the `L^{-3/2}` power.  Then
`|Phi-L_s| = K_s/L` with `K_s` *explicit* in the twisted/untwisted renewal
coefficients.  Empirically `sum_s |w_s| K_s ≈ 13 << 650` (~49× headroom).

---

## 1. Empirical confirmation (new, validated)

* `scratch/b_char_dp.py` recomputes `E[F]=D/C` by an independent forward DP.
  It reproduces the scanner **bit-for-bit to 6 decimals**
  (e.g. `(L,w0)=(5751,3629)`: DP `-0.399626-0.215533j` = scan
  `-0.399626254912973-0.215532609044973j`).  So the scan `char_*` values *are*
  `Phi_{k,s}` at `L = prefix_length = k-1-s`, `w0 = prefix_weight = d-2`.
  The records are CF-convergents: `x_L = w0 - L rho` is *bounded and converges*
  for fixed `s` (e.g. `s=3` clusters at `x_L ≈ 0.523` for the large records;
  `s=10` at `≈ 4.940`), so `L_s` and `K_s` are clean per-`s` constants.
* **The `1/L` rate is essentially exact and uniform.**  With `L_s` extrapolated
  from the three largest records (`k=75235,125743,301994` in `scan-ext2`,
  residuals `~1e-7`), the quantity `|Phi_{k,s}-L_s|*k` is **flat to a few per
  cent over the entire record range `k=485…301994`**: uniform maxima
  `33.3 (s=3) … 61.8 (s=15)`, i.e. `|Phi_{k,s}-L_s| <= ~62/k` for *every*
  record and every `s`, with no finite-size blow-up at small `k`.  The
  asymptotic constants (3-largest-record fit) are
  `K_s = 30.9,31.3,32.4,33.9,35.9,38.3,41.0,43.9,46.9,50.0,53.2,56.5,59.8`
  for `s=3..15` (monotone `~+2.4` per `s`).  An apparent drift to `p~0.9` under
  small-`k` `L_s` extrapolation was traced to `L_s` misestimation, not a
  slower rate.
* `|Phi|` is bounded with no drift (`s=3: 0.450–0.457`; `s=10: 0.536–0.544`) —
  `D` and `C` share the same exponential rate `mu` and the same `L^{-3/2}`
  power, as the perturbation picture predicts.
* First moment of the memory also converges at `~1/L`:
  `E[B_L] -> 13.58` with best-fit exponent `p=0.95`
  (`scratch/b_profile.py`, record endpoints `(L,w0)` for `s=3`).

**Empirical `K_s` and budget.**  Asymptotic `K_s = 31–60`; uniform bound
`|Phi-L_s| <= ~62/k` over all records `k>=485`.  Weights
(`cst_scan_extend.py::assembly`): `|w_3|=0.249, |w_4|=0.124, |w_5|=0.017,
|w_6|=0.020`, rest `<0.006`; `sum_s |w_s| = 0.4218`.  The weighted sum is
dominated by `s=3,4` (`7.7 + 3.9`):

    sum_s |w_s| K_s  ≈  13.3   <<   650        (~49× headroom)

so even a proved `K_s` ~30–50× the empirical value stays under budget — the
doc's "each `K_s` may be `~10^3` loose" is very comfortably true.

## 2. The reframe: `Phi = D/C` as a partition-function ratio

Write the path weight under the `rho`-walk.  Every positive path to `w0` has
`w0` up-steps, so its `rho`-probability is `rho^{w0}(1-rho)^{L-w0}`; therefore

    C(L,w0) = P_rho( tau_0>L , V_L = x_L ) / [rho^{w0}(1-rho)^{L-w0}],
    D(L,w0) = E_rho[ F * 1{tau_0>L, V_L=x_L} ] / [rho^{w0}(1-rho)^{L-w0}],
    Phi_{k,s} = D/C = E_L[F],   x_L = w0 - L rho = O(1)  (bounded per s).

`F = prod_t a(H_t)`, `a(H)=exp(-2 pi i 2^{-H}/27)`, applied on up-steps, with
`H_t = alpha V_t`, `V_t = w_t - t rho`, `alpha=log2 3`.  Hence
`2^{-H_t} = 2^{-alpha V_t} = 3^{-V_t}` and

    B_L = sum_{up} 3^{-V_t},   F = exp(-i theta B_L),  theta = 2 pi/27 ≈ 0.2327.

`D` is the partition function of the **same killed walk with a multiplicative
weight** `a(V_t)` on up-steps.  Because `a(v)-1 = O(3^{-v})` is *summable in
height*, this is a **finite-range (boundary) perturbation** of the transition
kernel: states `V_t = O(1)` are reweighted by a pure phase, the bulk
(`V_t -> infinity`) is untouched.

**Consequences (the mechanism behind the `1/L`):**

* The exponential rate `mu = e^{H_e(rho)} = 1.931813…` and the survival/pinned
  exponent `L^{-3/2}` are *unchanged* — a summable boundary perturbation does not
  move the spectral radius or the fluctuation exponent.  (Confirmed: `|Phi|`
  bounded, no drift.)
* Both partition functions have pinned local-CLT expansions
      C(L,w0) = mu^L L^{-3/2} [ G_0(x_L) + G_1(x_L)/L + O(L^{-2+eps}) ]
      D(L,w0) = mu^L L^{-3/2} [ H_0(x_L) + H_1(x_L)/L + O(L^{-2+eps}) ]
  with *different* algebraic coefficients `(G_j)` vs `(H_j)` — the twist only
  changes the renewal/harmonic functions near the boundary.
* Dividing,
      Phi = (H_0/G_0) * [1 + (H_1/H_0 - G_1/G_0)/L + O(L^{-2+eps})]
          = L_s * (1 + K_s/L + O(L^{-2+eps})),
      L_s = H_0/G_0,   K_s = L_s * (H_1/H_0 - G_1/G_0)   (all evaluated at x_L).

So the `1/L` rate is **forced** by the pinned-LLT expansion — no separate
"edge vs middle" analysis is needed — and `K_s` is *explicit* once the twisted
renewal coefficients are computed.  (Here `L = k-1-s ~ k`, so `K_s/L` vs `K_s/k`
differ by `O(s/k)`, negligible.)

This is the same fluctuation input as the doc's "Input II" (Lemma C, `r=2` DTW)
but applied to the *twisted* walk; the untwisted `C` is already covered by
§2.4.  Extending Input II to the twisted walk is the technical step — plausible
because the perturbation is summable and the walk remains skip-free-downward,
but it is *not* verbatim-cited anywhere yet.

## 3. Minimal survival hypothesis — traced through B1–B3

The doc's Lemma B proves `|E_L[F]-E_inf[F]| = O(L^{-gamma})` via
survival-conditioning.  Tracing what each step actually requires:

* **B1 (boundary local time).**  `F=exp(-i theta B_L)`, `B_L=sum 3^{-V_t}` is
  `O(1)`.  The claim "bulk `2^{-H}~2^{-sqrt L}` negligible; only `O(1)` edge
  regions contribute" is *qualitatively* right (the `3^{-V_t}` weight kills the
  arch) but **quantitatively wrong as stated** — see §4.  B1's real content is
  just that `B_L` is a boundary local time; the *rate* does not come from B1.
* **B2 (edge marginals).**  For the first `T` steps the bridge marginal is
  `P_L(pi) ∝ P(pi positive, ends h_T) * W_L(h_T,w0)` with
  `W_L = P_{h_T}(tau>L-T) * K_{L-T}(h_T -> x_L)` (survival × conditional
  endpoint kernel — *both* factors are needed; survival alone gives only the
  marginal, not the pinned endpoint).
* **B3 (decorrelation).**  Edges separated by a positive fraction of `L` are
  asymptotically independent; the `L^{-3/2}` bulk factor and `U_1` profile
  factorize.  Covariance `O(1/L)`.

**What bound on the survival ratio is needed?**  For the *fixed-window* edge
marginal to converge at rate `r`, one needs, uniformly for `h` in the `O(1)`
edge band and `m >= m0`,

    P_h(tau>m) = V(h) * c * m^{-1/2} * (1 + eps_1(h,m)),   eps_1 = O(m^{-1})   (S)
    P_h(V_m=y | tau>m) = Vhat(y) * c_2 * m^{-1} * (1 + eps_2(h,y,m)),  eps_2 = O(m^{-1})  (E)

(`V` = ascending, `Vhat` = descending ladder renewal functions — computable
binomial/Spitzer series, cf. `scratch/ladder_dp.py`, `spitzer_gf.py`.)  The
kernel ratio then gives `(1-T/L)^{-1}` and survival `(1-T/L)^{-1/2}`, total
`(1-T/L)^{-3/2}(1+O(1/L))`, which is exactly the pinned-LLT content packaged as
two one-sided statements.

**Epsilon rate — the sharp answer.**  `eps = O(n^{-1/2})` is **not enough**:
it would give only `|Phi-L_s| = O(L^{-1/2})`.  `eps = O(n^{-1})` (or any
`o(L^{-1/2})` remainder) is required to reach `O(L^{-1})`.  Equivalently, the
*pinned* statement `q_m(h,x) = V(h)Vhat(x)c_J m^{-3/2}(1+O(m^{-1}))` with
`O(m^{-1})` remainder is the minimal clean hypothesis — it implies (S)+(E) and
is what Input II delivers (`O(L^{-2+eps})`, stronger than needed).

**Two-sided bounds are insufficient.**  The doc's "Sharpened A-lite program"
asks only for `c_low V(x) n^{-1/2} <= P_x(tau>n) <= c_high V(x) n^{-1/2}`.
That pins the *leading shape* but not the constant `c` to relative accuracy
`o(1)` nor the `O(1/n)` remainder — it would give convergence of the marginal
*shape* but not the `1/L` *rate* (at best `O(L^{-1/2})`, and possibly not even
the correct `L_s` unless `c_low=c_high`).  **The program must be upgraded from
two-sided bounds to the sharp asymptotic `(S)`/`(E)` with `O(1/n)` remainder.**
This is the single most important correction to the stated plan.

**Uniformity.**  Only `O(1)` heights are probed (`x_L = O(1)` per `s`; edge band
`h = O(1)`; the twist weight `3^{-V_t}` is negligible for `V_t >> log_3 L`), so
uniformity over `h,x in [0,X_edge]` with `X_edge ~ O(10)` suffices — matching
the survival data (`P_x(tau>n) sqrt(n)` converged by `n~5000`, stable to
`30000`, for `x<=3`; `x`-variation ~10% absorbable).  Large `x` converges
diffusively (`n >> x^2`) but is irrelevant to `F`.

## 4. The middle/shoulder complication (corrects B1 quantitatively)

`scratch/b_profile.py` computes the per-time twist profile
`c[t] = E_bridge[ 3^{-V_t} 1_{up at t} ]` (row-max-scaled forward/backward DP;
validated against `char_dp`).  Findings at record endpoints:

* `c[t] ~ t^{-1.35}` for `t << n`, then levels onto a **middle plateau**
  extending to `t ~ n/2`.  The plateau *height* `c[n/2]` decays `~ n^{-1.45}`
  (`2.4e-3 @988 → 1.9e-4 @5751`, fit exponent `1.45`), while the plateau
  *mass* over `[n/4,3n/4]` decays `~ n^{-0.45}` (`1.36 → 0.61`) — the arch
  (`V ~ sqrt(n)`) still dips to `V=O(1)` with non-negligible probability
  because it is *pinned to return* to `x_L=O(1)`.
* `E[B]` nonetheless converges at `~1/L` (fit `p=0.95`, residual `1e-3`): the
  middle gain is *compensated* by a reduced edge contribution — the return
  conditioning redistributes boundary local time from the edges into the arch
  dips, and the net effect on `B` (and on `F`) is `O(1/L)`.

**Why this does not break the `1/L` rate (but breaks naive B1):** the
shoulder/middle *mass* of `B_L` beyond a fixed edge window `T` decays only
`~ T^{-1/3}` (for `T << n`; plus the `n^{-0.45}` middle plateau), and even
`T ~ n^{2/3}` leaves an `O(1)` middle characteristic factor (`E[F_mid]` was
`0.875→0.934` for `T=n^{2/3}`).  The middle is therefore **not** a negligible
perturbation — but it is *not independent* of the edge either:
`F_all = F_edge F_mid` exactly, and `E[F_all]` converges at `1/L` because the
*whole* local time `B_L` converges.  The correct object is the **global
convergence of the boundary local time** `B_L` (equivalently the twisted
partition-function ratio `D/C`), governed by the pinned LLT at *all* times —
not a fixed-edge marginal argument.

**Resolution via the reframe (§2):** the partition-function route needs no
edge/middle split at all.  `D` and `C` are global objects; the pinned LLT for
`D` already contains every middle dip.  The middle tail is real but its effect
on `D/C` is entirely absorbed into the algebraic coefficients `(H_j)`, which
converge at `1/L` because the LLT remainder is `O(L^{-2+eps})`.  This is why
Route B is the right effective path and why the doc's B1 wording should be
read as "boundary local time" (true) rather than "only `O(1)` edge regions"
(false at finite `n`).

## 5. Explicit-constant roadmap for `K_s`

Under the reframe, `K_s = | L_s * (H_1/H_0 - G_1/G_0) |` at `x_L`.  Ingredients:

1. **Untwisted coefficients `G_0,G_1`** — from the pinned LLT for `C`
   (§2.4 / Input II): spatial renewal recurrences for `U_j,V_j`, `G_0>0`.
   Machinery exists (`ladder_dp.py`, `spitzer_gf.py`); `V(x) ~ x/E[H+]`,
   `E[H+]=0.28944`, `c ~ 0.5` for edge heights.
2. **Twisted coefficients `H_0,H_1`** — same recurrences with the boundary
   kernel reweighted by `a(v)=exp(-i theta 3^{-v})` on up-steps.  Because `a`
   is a pure phase (`|a|=1`, `a->1` in bulk), `H_0` is complex with
   `|H_0/G_0| = |L_s| ~ 0.45`; `H_1/H_0 - G_1/G_0` is the `1/L` coefficient.
   This is the main *new* computation — mechanical extension of the untwisted
   ladder-renewal/Spitzer series to the tilted kernel.
3. **Remainder control** — Input II gives `O(L^{-2+eps})`, far better than the
   `O(L^{-1})` needed; the `eps` in `L^{-2+eps}` only affects the `K_s/L`
   *constant* through higher-order terms, not the rate.

**Budget check.**  `sum_s |w_s| K_s ≈ 13.3` with the empirical `K_s = 31–60`
(dominated by `s=3,4`).  Even `K_s ~ 500` uniformly gives `0.42*500 = 210 <
650`, and `K_s ~ 1500` gives `630 < 650` — so the proved constant may be
~25× the empirical value and still pass.  The binding constraint is
*correctness of the asymptotic*, not sharpness — consistent with the doc's
"~30,000× slack" remark for Route A-lite at `gamma=1`.

## 6. Shortcut assessment — none found

* **Telescoping/product structure:** `F = prod_t a(H_t)` does not telescope —
  `a(H_t)` depends on the running height `V_t`, not on increments, so no
  exact factorization or cancellation.  `B_L` is a genuine boundary local
  time, not a martingale difference.
* **`(h,a)`-lattice / rational-slope structure at records:** the record
  endpoint `x_L = rho(s+1)-2-delta/alpha` is exactly rational (Lemma BC) and
  makes `x_L` *bounded per `s`* — this is what makes `L_s` a clean per-`s`
  constant and `K_s` uniform in the record.  It is a *computational*
  simplification (bounded endpoint ⇒ fixed harmonic coefficient), not a proof
  shortcut: the fluctuation theory is unchanged.
* **Excess coordinate (cleanest reformulation).**  `E_t = W_t - m_t`
  (`m_t = floor(t/alpha)+1` mechanical minimum) is an *integer*, downward
  skip-free walk (`Delta E = b-u in {-1,0,+1}`) with `E_t >= 0` iff positive;
  `E_t=0` is a genuine regeneration level.  The twist becomes
  `2^{-H_t} = 3^{-E_t} 2^{-delta_t}` with `delta_t = alpha m_t - t in (0,alpha)`
  a *deterministic* bounded rotation.  So `B_L = sum_t c_t 3^{-E_t} b_{t+1}`,
  `c_t = 2^{-delta_t} in (1/3,1)` — a **finite-band weighted local time** of an
  integer skip-free walk (only `E_t = 0..~10` matter).  This is the cleanest
  object for fluctuation theory (integer lattice, span 1, skip-free ⇒
  classical renewal theory applies verbatim) and is the recommended
  formulation for any future rigorous write-up.
* **Algebraic identity for `Phi`:** none.  `Phi = D/C` is a ratio of two
  partition functions; its `1/L` coefficient is intrinsically a spectral/
  renewal quantity.

## 7. Honest difficulty assessment

* **What is proved vs conjectured.**  The `1/L` *rate* is empirically
  essentially exact (`K_s` constant to `0.1%` at `k=301994`, validated DP) and
  the partition-function mechanism (§2) explains *why* it must be `1/L` given
  the pinned LLT.  What is **not yet proved** is the pinned LLT *for the
  twisted walk* `D` — Input II is verbatim-cited for the untwisted `C` (§2.4)
  and argued "routine" for `r=2`, but the twist makes the weights complex;
  extending Denisov–Tarasov–Wachtel to the tilted/multiplicative-functional
  partition function is the genuine remaining analytic step.  (Equivalently, in
  Route-A language: the survival marginal `(S)` with `O(1/n)` remainder *plus*
  the endpoint kernel `(E)` — and the *global* local-time convergence that
  handles the middle tail.)
* **Two viable routes.**  (A) Doc's Lemma B: prove `(S)+(E)` and a global
  boundary-local-time convergence — needs the middle-tail argument made
  rigorous (hardest part; my `n^{-0.35}` heuristic for the per-visit survival
  sum fails vs the measured `n^{-1}`, so the local-time convergence is more
  subtle than a naive edge truncation).  (B) Partition-function ratio: prove
  Input II for the twisted `D` and divide — conceptually cleaner, avoids the
  edge/middle split entirely, and yields `K_s` explicitly; the cost is
  extending the DTW machinery to complex tilted weights.
* **Recommendation.**  Pursue **Route B** for the effective constant: it is the
  only route that produces an *explicit* `K_s` (via `H_1/H_0-G_1/G_0`) rather
  than just a rate, and it sidesteps the B1 middle-tail obstruction.  Keep
  Route A's `(S)+(E)` as the fallback if the twisted DTW extension stalls —
  but note it needs the `O(1/n)` remainder (two-sided bounds are insufficient)
  *and* a correct global local-time argument.
* **Risk flags.**  (i) The twisted walk has complex weights — DTW is stated for
  positive walks; the extension must be justified (e.g. via the untwisted
  bridge-measure expectation `E[F]` and perturbation of the killed semigroup,
  where `a(v)-1=O(3^{-v})` is summable).  (ii) `K_s` depends on `x_L` (bounded
  per `s`, but `s` ranges `3..15` with different `x_L`) — the renewal
  coefficients must be evaluated at each `x_L`; uniformity over the finite set
  is fine.  (iii) The empirical `K_s = 31–60` is measured to be *constant* at
  `k=301994`; the *proved* `K_s` will be larger — budget allows ~25× looseness
  (`K_s ≲ 1500` still passes).

## 8. Files / tools produced this session

* `scratch/b_profile.py` (+ `cprof_{988,1976,3000,3952,5000,5751}.npy`) —
  per-time twist profile `c[t]`; `E[B]`, middle/edge masses.
* `scratch/b_char_dp.py` — `E[F_S]` for twist restricted to time set `S`;
  validated vs scanner (6 digits).
* `scratch/b_tail.py`, `b_height_resolved.py` — tail & height-resolved
  decompositions (earlier).
* Analysis scripts run inline (survival `eps` rate, `Phi`/`L_s` fits,
  weights `w_s`, `|Phi|` boundedness).
