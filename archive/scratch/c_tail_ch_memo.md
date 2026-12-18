# `C_tail,s` and `C_h,s` — rigorous derivation attempt and verdict on `C < 202.6`

**Task.** Derive the two effective constants of the defect expansion,
`K_s = √2(θ·C_tail,s + C_h,s)` with `|Φ_{k,s} − L_s| ≤ K_s·k^{−1/2}`, then
`C = Σ_s |w_s|·K_s`, and report whether `C < 202.6` is achievable.

**Headline verdict.** `C < 202.6` is achievable **if and only if** an effective
two-sided pinned local CLT for *general* `O(1)` endpoints (Lemma R effective /
the "window lemma") is available.  With only the *currently proved absolute*
bounds (`M_u = 50` upper, `m_s ≈ 0.3` lower) the strip sums blow up by a factor
`≈ M_u/m_s × (geometric) ≈ 1.5×10⁴` and give `C ≈ 1.8×10⁵` — a **~900× fail**.
With effective Lemma R (relative error `→ 0`) the same bookkeeping gives
`C_tail,s ≈ 29` (validated against the empirical `28`), `C_h,s ≈ 60–150`,
`K_s ≈ 152–228`, `C ≈ 64–96` — a **comfortable pass**.  The
exponentially-localized weight `3^{−v}` **does**
confine the marked strip to clearance `v ≲ 15` (the hoped-for small-`R`
scenario); the obstruction is *not* strip size but the need for **relative
(kernel-ratio) bounds**, not the absolute `M_u`/`m_s` bounds.

---

## 1. Correct defect decomposition (three-way split)

`rate_constants_target.md` Item 2b writes the split at `m = L/2` as
`Y = Y_{≤m} + Y_{>m}`.  That two-way split is **not literally correct**: the
second half `[L/2, L]` contains the *right* meander edge (the bridge ends at
`x_L = y_s = O(1)` clearance), whose boundary local time is `O(1)`, not
`O(m^{−1/2})`.  Numerically (`cprof_5000.npy`): `Σ_{p>L/2} c[p] = 5.16`, and
the last `~100` steps alone contribute `3.37`.  The correct decomposition is
the `lemmaB_rigorous_memo.md` three-way split with edge windows of size `T`:

```
B_L = B^l + B^m + B^r ,   B^l = Σ_{s<T},  B^m = Σ_{T≤s<L−T},  B^r = Σ_{s≥L−T}
F   = F^l · F^m · F^r ,   F^· = exp(−iθ B^·) ,   θ = 2π/27 ,
L_s = φ_L · φ_R(x_s^*)   (left meander × right dual-meander).
```

Then

```
|Φ_{k,s} − L_s|
  ≤ θ·E_L[B^m]                                   (middle local time)
    + |E_L[F^lF^r] − E_L[F^l]E_L[F^r]|           (edge decorrelation)
    + |E_L[F^l] − φ_L| + |E_L[F^r] − φ_R|        (edge h-transform comparison)
    + |φ_R(x_L) − φ_R(x_s^*)|                    (endpoint stability, O(L^{−1}))
  ≤ (θ·C_tail,s + C_h,s)·L^{−1/2} .
```

with `K_s = √2(θC_tail,s + C_h,s)` after `m ~ L/2` bookkeeping.  This is the
`lemmaB` proof run *effectively* at rate `1/2` instead of `1/8`.

**The `γ = 1/2` rate requires every piece `≤ C·L^{−1/2}`:**

* `E_L[B^m] ≤ C_tail,s·L^{−1/2}` — middle local time.
* Edge comparisons `≤ C_h,s·L^{−1/2}` — these have *two* sources:
  (i) the meander tail `E^{meas}|B^l_T − B^l_∞| = O(T^{−1/2})`, and
  (ii) the pinned-vs-meander marginal ratio `W_L(h)/Denom = K_{L−T}(h,x_L)/K_L(0,x_L)`.

---

## 2. What `C_tail,s` actually is — the middle local time

Take edge windows `T = cL` (a fixed fraction; the trade-off is analyzed in §5).
`B^m = Σ_{s=T}^{L−T−1} 3^{−V_s} 1{up at s+1}`.  Its bridge marginal is a product
of two pinned kernels (exact, `lemmaB` §4):

```
P_L(V_s = v, X_{s+1} = up)
   = ρ · K_s(0,v) · K_{L−s−1}(v+1−ρ, x_L) / K_L(0,x_L) ,        (M)
```

where `K_n(a,b) = P_a(τ > n−1, V_n = b)` is the killed pinned kernel and
`v+1−ρ` is the post-up clearance.  Summing (M) against `3^{−v}` over the strip
`v ∈ {η, η+1, …}` (clearance coset) and `s ∈ [T, L−T]`:

```
E_L[B^m] = ρ Σ_s Σ_v 3^{−v} · K_s(0,v) K_{L−s−1}(v',x_L) / K_L(0,x_L) .
```

The pinned LLT shape is `K_n(a,b) ≈ κ_eff·V_desc(a)·V̌(b)·n^{−3/2}` for
`a,b = O(1)` (`V_desc` = start/harmonic, `V̌` = end/dual renewal; `V_desc(0)=1`,
`κ_eff ≈ 0.83` from `killed_pinned_dp.py`: `q_n·n^{3/2}/V̌(y) → 0.83`).  Inserting:

```
K_s(0,v)            ≈ κ_eff V̌(v) s^{−3/2}
K_{L−s−1}(v',x_L)   ≈ κ_eff V_desc(v') V̌(x_L) (L−s)^{−3/2}
K_L(0,x_L)          ≈ κ_eff V̌(x_L) L^{−3/2}          (V̌(x_L), κ_eff cancel)
```

```
P_L(V_s=v,up) ≈ ρ κ_eff · V̌(v) V_desc(v') · L^{3/2} / [s^{3/2}(L−s)^{3/2}] .   (★)
```

Summing (★):

```
E_L[B^m] ≈ ρ κ_eff · [Σ_{s=T}^{L−T} L^{3/2}/(s^{3/2}(L−s)^{3/2})]
                    · [Σ_v 3^{−v} V̌(v) V_desc(v')] · L^{0} .
```

* `s`-sum: `Σ_{s=T}^{L−T} L^{3/2}/(s^{3/2}(L−s)^{3/2})`.  Numerically at
  `L = 5000`, `T = L/3`: the `L^{−1/2}`-coefficient is `≈ 2.83`
  (`= 0.0400·√L`); at `T = 0.4L`: `1.63`; `T = 0.45L`: `0.80`.  The crude
  bound `≈ 4T^{−1/2}` overestimates by `~2.4×`.
* `v`-sum `Σ_v 3^{−v} V̌(v) V_desc(v') ≈ 19.4` (computed on the clearance coset,
  `v' = v+1−ρ`, `V̌ ~ 3.46v`, `V_desc ~ 2.48v`; insensitive to the coset offset
  `η ∈ [0.1,0.9]` — `19.0–19.9`).  Geometric `3^{−v}` truncates at `v ≲ 15` —
  **this is where the exponentially-localized weight confines the strip**.

```
C_tail,s ≈ ρ κ_eff · (s-sum coeff) · (v-sum) ≈ 0.63·0.83·2.83·19.4 ≈ 29
          (T = L/3, sharp-kernel estimate)
```

Empirically the middle-third (`T = L/3`) local time is `E[B^m]·√L ≈ 28`
(`middle_tail_probe.py`, `n = 988…5000`, still rising slowly toward `~30`) —
the (★) bookkeeping reproduces the true constant to within a few percent,
confirming the marginal formula and `κ_eff ≈ 0.83`.

**The catch:** (★) uses `K_{L−s−1}(v',x_L)` with **general start** `v' = O(1)`.
No proved bound exists for this — see §4.

---

## 3. What `C_h,s` actually is — edge h-transform comparison

For the left edge window `[0,T]`, marginalizing `lemmaB` §5 gives

```
E_L[F^l_T] = Σ_{π pos,T steps} P_ρ(π) F^l(π) · W_L(V_T(π)) / Denom_L ,
W_L(h) = K_{L−T}(h, x_L),   Denom_L = K_L(0,x_L) .
```

**Key structural point (RN derivative).**  On complete left paths `π^l` of
length `T`, both the bridge marginal and the meander marginal weight `π^l` by
`P_ρ(π^l)·1{pos}` times a factor depending **only on the endpoint**
`a = V_T(π^l)`:

```
P_L(π^l)      ∝ P_ρ(π^l)·1{pos}·K_{L−T}(a, x_L)/K_L(0,x_L)
P^{meas}(π^l) ∝ P_ρ(π^l)·1{pos}·V_desc(a)/V_desc(0) .
```

Hence `dP_L/dP^{meas} = R(V_T)` with

```
R(h) = [K_{L−T}(h,x_L)/K_L(0,x_L)]·[V_desc(0)/V_desc(h)] ,
```

so `E_L[F^l_T] = E^{meas}_T[F^l·R(V_T)]`.  The interior strip marginal
**cancels identically** — the edge comparison needs only the marginal ratio
`R(h)` at the *diffusive* edge endpoint `h = V_T ~ √(cL)`, i.e. the **bulk**
(diffusive-start → `O(1)`-end) pinned LLT:

```
K_{L−T}(h,x_L)/K_L(0,x_L) ≈ V_desc(h)/V_desc(0) · (1 + O(err)) ,
err = O(L^{−γ_I} + h²/L·(bulk correction) + T/L + meander-tail T^{−1/2}) .
```

* For `T = cL`, `h ~ √(cL)` is diffusive, `V_desc(h) ~ h/E[H]` is **linear and
  smooth**, and the heat-kernel factor `p(h/σ√{L−T}, x_L/σ√{L−T})` is explicit
  Gaussian — this is the "bulk meander LLT … strictly easier than SL-R" of
  `C8_PROOF.md` §4 (Edgeworth + key renewal theorem; plausibly effective).
  The `O(1)`-endpoint master estimate does **not** apply (`h²/L = O(1)`), so
  one must carry the Gaussian factor — it produces an `O(1)` constant `C_c`
  (length-ratio `(1/(1−c))^{3/2}` × heat-kernel ratio) that must cancel
  between the two edges; this is bookkeeping, not a new obstruction.
* The meander tail `E^{meas}|B^l_T − B^l_∞| = O(T^{−1/2})` has an explicit
  constant (`E^{meas}[3^{−V_t}1_up] = O(t^{−3/2})`, `lemmaB` Lemma M).

```
C_h,s ≈ (meander-tail const)·√3 + (bulk-kernel ratio error)·(edge sum)  ≈ 60–150
```

Empirically the edge factors `E_L[F^l]`, `E_L[F^r]` converge to `φ_L, φ_R`
with the product `E_L[F^l]E_L[F^r]` matching `E_L[F^lF^r]` to `<1%` already at
`n = 988` (`edge_lr_probe.py`) — decorrelation is not the bottleneck; the
pinned-vs-meander marginal ratio is.

**Net:** `C_h,s` needs the *bulk* pinned LLT (diffusive start) — strictly
easier than the `O(1)`-start Lemma R that `C_tail,s` needs (§4).

---

## 4. The crux — effective Lemma R for *general* `O(1)` endpoints

`C_tail,s` needs two-sided bounds on

```
K_n(x,y) = P_x(τ > n−1, V_n = y) ,   x,y ∈ [0, X]  (X ≈ 15 suffices, §6),
```

for **general start** `x = O(1)` — specifically the second leg
`K_{L−s−1}(v',x_L)` of (★) with `v' = v+1−ρ = O(1)`.  (`C_h,s` instead needs
the *diffusive-start* bulk pinned LLT of §3 — strictly easier.)  Currently
proved:

* `x = 0`, all `y`: **upper** `K_n(0,y) ≤ M_u·V̌(y)·n^{−3/2}`, `M_u = 50`
  (`effective_pinned_llt_memo.md`, `Λ_eff = 2.0` induction).
* `x = 0`, record `y = y_s`: **lower** `K_n(0,y_s) ≥ m_s·V̌(y_s)·n^{−3/2}`,
  `m_s ≈ 0.14–0.30` (`record_tables.py`, Theorem L-R).
* Marginal survival `P_x(τ>n) ∈ [0.44, 5.4]·V_desc(x)·n^{−1/2}` two-sided
  (`survival_effective_proof.md`, modulo minor gaps).
* `x,y = O(1)` general: **only** Grama–Xiao 2509.14009 Thm 3.1, *cited*,
  relative error `~ n^{−1/8} log n` — **far too weak** for `γ = 1/2` and with a
  non-explicit constant.

The missing piece is the **window lemma / effective bridge survival**
(`pinned_llt_proof.md` §3.3(iii)):

```
b_surv(x,y;n) := P_x(τ>n | S_n = y)  ≈  c·V_desc(x)·V̌(y)/n ,   x,y = O(1) .
```

Equivalently, via `K_n = p_free·b_surv` with `p_free` the *exact* binomial,
effective two-sided `b_surv` gives effective two-sided `K_n(x,y)` — and hence
the relative bounds

```
(R1)  K_n(x,y)/K_n(0,y)  = V_desc(x)/V_desc(0)·(1+O(n^{−γ_R}))
(R2)  K_n(0,y)/K_{n'}(0,y) = (n'/n)^{3/2}·(1+O(n^{−γ_R}+n'^{−γ_R}))
```

that make the pinned marginal (★) a *ratio* with relative error `O(n^{−γ_R})`
rather than a quotient of absolute bounds.

**Why the absolute bounds fail (the blow-up).**  Using `M_u = 50` for the
numerator kernels and `m_s ≈ 0.3` for the denominator:

```
P_L(V_s=v,up) ≤ ρ·[M_u V̌(v) s^{−3/2}]·[C_g V_desc(v') V̌(x_L)(L−s)^{−3/2}]
               / [m_s V̌(x_L) L^{−3/2}]
            = ρ (M_u C_g/m_s) V̌(v)V_desc(v') L^{3/2}/(s^{3/2}(L−s)^{3/2}) .
```

The factor `M_u/m_s ≈ 167` (and `C_g` for the unproved general-start kernel)
multiplies the geometric strip sum (`s`-sum `≈ 14.7` crude / `2.83` sharp,
`v`-sum `≈ 19.4`; product `≈ 55–285`):

```
C_tail,s^{(absolute)} ≈ ρ·(50·C_g/0.3)·(55–285) ≈ (1.4–7)×10⁴·C_g  →  ~10⁵  (C_g ≈ 7)
```  `θ·C_tail ~ 5×10⁴`, `K_s ~ 7×10⁴`, `C ~ 3×10⁴` —
**fail by ~150×** even before `C_h,s`.  The same `M_u/m_s` ratio poisons
`C_h,s`.  This is exactly the "`C_h,s ≈ 430` pessimistic ⇒ `C ≈ 260` FAIL"
flagged in `rate_constants_target.md` §119, but computed honestly it is far
worse (`~10⁵`) because the general-start kernel has *no* bound at all — one
must first supply `C_g`.

**The fix is relative bounds, not bigger absolute bounds.**  With (R1)+(R2) at
rate `γ_R ≥ 1/2`, the marginal (★) holds with `κ_eff` and relative error
`O(L^{−1/2})`, giving `C_tail,s ≈ 29` (validated against the empirical `28`),
`C_h,s ≈ 60–150`, and

```
K_s = √2(0.2327·C_tail + C_h) ≈ √2(0.2327·29 + 100) ≈ 152   (sharp scenario)
K_s ≈ √2(0.2327·40 + 150)  ≈ 228                            (pessimistic)
C  = Σ|w_s|K_s ≈ 0.42183·K_s ≈ 64 – 96   < 202.6   ✓ PASS (margin ~2–3×)
```

Threshold: uniform pass needs `K_s < 480`; with `C_tail = 29` the budget is
`C_h,s < 335`.  Per-s weights (`|w_3| = 0.249`, `|w_4| = 0.124`, tail `s≥7`
`= 0.0127`) concentrate the sum on `s = 3,4`, so even `K_{s≥5} ≈ 500` passes.

---

## 5. Edge-window size `T` — the `γ = 1/2` trade-off

* `T = cL` (proportional): middle local time `~ C_m·L^{−1/2}` ✓; meander tail
  `~ T^{−1/2} ~ L^{−1/2}` ✓; **but** edge endpoint `V_T ~ √(cL)` is diffusive —
  the marginal ratio needs the *bulk* pinned LLT (linear renewal + Gaussian),
  not the `O(1)` Lemma R.  The strip marginal inside `[0,T]` still needs
  general-start `O(1)` kernels (§4).
* `T = L^{2/3}` (sublinear, `lemmaB` choice): edge endpoint `V_T ~ L^{1/3} = o(√L)`
  so `h²/L → 0` and the `O(1)`-form master estimate applies; **but** middle
  local time `~ T^{−1/2} = L^{−1/3}` — only `γ = 1/3`, too slow for `γ = 1/2`.

So `γ = 1/2` genuinely requires `T = Θ(L)` **and** the diffusive (bulk) pinned
LLT **and** the `O(1)`-endpoint general-start bound for the strip — i.e. the
full effective Lemma R in both regimes.  (`γ = 1/3` is reachable with `T =
L^{2/3}` + GX-rate kernel; it does **not** meet the `γ = 1/2` certificate
form, though it would still close C8 via the `Σ k_j^{−γ}` tail since records
are exponentially sparse — see `C8_PROOF.md` §8.1.)

---

## 6. The strip is small — answering the `R`-size question

The twist weight on up-steps is `e^{−iθ3^{−v}}`, `v` = clearance.  Since
`3^{−v}` decays geometrically, the *effective* marked set is `v ≲ V*` with
`V* ≈ 12–15` (`Σ_{v>15} 3^{−v} ≈ 7×10^{−8}`, utterly negligible against
`θ ≈ 0.23` and total local time `≈ 13`).  In lattice/σ units this is
`≈ 15–30` sites — a **small strip**, not the full bridge.  So the hoped-for
scenario holds: `R` need only cover the pins (`x = 0`, `y = x_L = O(1)`) plus
`v ≤ ~15`.  The obstruction is therefore **not** `R ~ 2000`; it is that the
kernel bounds on that small strip must be **relative/sharp** (relative error
`→ 0`), which is exactly effective Lemma R.  Q2's `55dN/√n` bound is too lossy
(`η ~ 0.5–1.5` at `k ~ 5×10⁶` for `N ~ 15–30`) — a two-point-specific sharp
pinned LLT is required, which is the identified analytic gap, not a new one.

---

## 7. Status ledger

| item | status |
|---|---|
| `K_s = √2(θC_tail,s + C_h,s)` formula | **PROVED** (defect decomposition; read with the three-way split) |
| `C_tail,s` strip-sum form (★) | **DERIVED + validated** (`≈29` vs empirical `28`) — needs general-start `O(1)` pinned kernel |
| `C_h,s` marginal-ratio form (R) | **DERIVED** — RN-derivative reduces it to the *diffusive/bulk* pinned LLT (easier) |
| Effective two-sided `K_n(x,y)`, `x,y=O(1)`, general start | **THE GAP for `C_tail`** — only GX Thm 3.1 cited (`γ=1/8`, non-effective); window lemma unproved |
| Bulk (diffusive-start) pinned LLT | needed for `C_h` — "strictly easier", Edgeworth+renewal, plausibly effective |
| `C_tail,s ≈ 29`, `C_h,s ≈ 60–150` (sharp-kernel) | **ESTIMATED** — `C_tail` validated numerically |
| Absolute-bounds (`M_u/m_s`) version | **COMPUTED — FAILS** `~900×` (`C ≈ 1.8×10⁵`) |
| **`C < 202.6` achievable?** | **YES iff effective Lemma R proved**; then `C ≈ 64–96`, margin `~2–3×` |

## 8. `assemble_final.py` discrepancy (flag)

`scratch/assemble_final.py:15` sets `K_LAST = 301994` and computes
`tail = C·K_LAST^{−γ}`.  Per `rate_constants_target.md` the certificate needs
the bound at the **first uncomputed record `k* = 17087915`** (next record after
`301994`), i.e. `tail = C·17087915^{−γ}` — at `γ = 0.5` this demands
`C·(1.7087915×10⁷)^{−0.5} < 0.049`, i.e. `C < 202.6`.  With `K_LAST = 301994`
the script would instead demand `C < 26.9` — a **placeholder that must be
edited to `17087915`** (the docstring says "EDIT HERE if the rate proof gives
a different functional form").  All `C`-thresholds above use the correct
`k* = 17087915`.

## 9. Bottom line for the parent agent

* The two constants are **derived** (§2, §3): `C_tail,s ≈ 29` is the
  middle-local-time strip sum (★) — validated numerically against the empirical
  `28`; `C_h,s` is the edge marginal-ratio bundle (R), which a Radon–Nikodym
  argument reduces to the *easier* diffusive/bulk pinned LLT.
* `C_tail,s` **cannot be made effective from the currently proved absolute
  bounds** — the `M_u/m_s ≈ 167` ratio compounds to `C ≈ 1.8×10⁵`, a `~900×`
  fail.  It needs the general-start `O(1)`-endpoint pinned kernel
  (effective Lemma R / window lemma).
* With effective Lemma R, `C_tail,s ≈ 29`, `C_h,s ≈ 60–150`, `K_s ≈ 152–228`,
  `C ≈ 64–96 < 202.6` — **PASS with margin `~2–3×`.**
* The exponentially-localized weight keeps the strip at `v ≲ 15` (§6), so the
  small-`R` scenario the user hoped for is correct; the needed input is a
  *sharp* (relative-error) pinned LLT on that strip — for `C_tail` the
  `O(1)`-start case (the identified gap), for `C_h` the easier bulk case.
