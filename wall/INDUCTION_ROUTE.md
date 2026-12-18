# INDUCTION_ROUTE.md — a candidate proof architecture for the Meander Realizer Lemma

**Status: conjectural framework, not a proof. Two precise gaps identified.**

## The 2-parameter extremal family

For `n ≥ 1`, `L ≥ 1`, `D ≥ 0` define the margin-dip

```
d_L(n) := max_{1≤i≤L} ( i·ρ − s_i(n) )      (ρ = log_3 2 ≈ 0.6309298)
```

`s_i` = # odd parities among first `i`. `d_L ≤ 0` ⟺ first `L` prefixes all
expanding. Define

```
M(L,D) := min{ n : d_L(n) ≤ D }.
```

- `M(L,0) = m(L)` — the Meander Realizer Lemma target.
- `M(L, 0.369a)` = firsthit of the `a`-shifted scan (`delta_scan.c`):
  `E_a(n) ≥ L ⟺ d_L(n) ≤ a(1−ρ)` since `1−ρ = ln(3/2)/ln3 = 0.36907`.

## The bubble decomposition (exact)

Every expanding word `w` (`d_L ≤ 0`) begins `11` (thr[2]=2). Strip the
leading 1-run `a ≥ 2`: `n = 2^a m − 1`, `T^a(n) = 3^a m − 1 = 2·vp`, and the
parity tail `u'` (length `L−a−1`) is realized by `vp ≈ n(3/2)^a/2`.

**Margin transport (exact):** at corresponding positions,

```
margin_n(global pos a+k+1) = margin_{vp}(k) + (0.369a − 0.631)
```

Each bubble *lifts* the margin by `c_a = 0.369a − 0.631`. Iterating over
`k` bubble levels with total length `A = Σa_j`:

```
n = 2^k · (2/3)^A · skel_n          (exact up to the −1 terms)
skel word length ≈ L − A − k
skel dip budget needed: D_skel ≤ Σ(0.369a_j − 0.631) =: B(A) ≤ 0.369A
```

So `skel_n ≥ M(L−A−k, B(A))` and

```
M(L,0) ≥ min_{decompositions}  2^k (2/3)^A · M(L−A−k, 0.369A).   (R)
```

## Empirical facts supporting the induction

1. **δ-insensitivity of the floor** [delta_scan, N=2×10⁹, L≤450]:
   `c_a := log₂M(L,0.369a)/√L ≈ 1.43–1.54` for ALL `a = 0..12`
   (D up to 4.43). The √L-law exponent is essentially unchanged by
   allowing margin dips — `M(L,D) ~ 2^{c√L}` uniformly in D (tested range).
2. **Total bubble length is small AND expensive**: all 22 records
   (L ≤ 549) have `A ≤ 24`, `k ≤ 4` levels; skeletons are 85–98% of
   length. NEW (`abucket.c`): min realizer with `A ≥ 16` is 2–25× larger
   than unrestricted min at same `L` (L~150–250, N=10⁸); class empty
   below 10⁸ in several buckets — `A` costs ~`(3/2)` per unit.
3. **Budget tightness**: skeleton dip ≈ bubble budget to ~3% — records
   are margin-efficient; no waste.

## The induction conjecture

> **Conjecture (uniform floor).** There is `c > 0` such that for all
> `L` and all `D ≤ c_D·log L`, `M(L,D) ≥ 2^{c√L}`.

If true, strong induction on `L` via (R): for an expanding word of length
`L` with decomposition `(k, A)`,

```
log₂n ≥ k − 0.585A + c√(L−A−k)
```

- If `A = O(log L)`: `(2/3)^A = L^{−O(1)}`, `√(L−A) = √L − o(1)` →
  `log₂n ≥ c√L − O(log L)` — **the √L law survives with constant `c−o(1)`**.
- Large-`A` words need separate treatment (see gap G1).

Sufficient for Collatz (Theorem in COLLATZ_MASTER §3 needs only
`m(L) = 2^{ω(log²L)}`; `2^{c√L}` qualifies).

## The two gaps (corrected — D-range is √L, not log L)

**Correction (2026-12-16):** the skeleton dip budget is `D_skel ≤ 0.369A`
and `A` can be `~√L`, so the induction needs `M(L,D)` bounds for
**`D ~ c_D·√L`**, not `log L`. Still `o(L)` (words remain near-critical,
density deficit `D/L ~ 1/√L → 0`), but `√L` is the walk's own fluctuation
scale — a genuine perturbation, not a trivial extension. Empirical `c(D)`
flatness verified only to `D = 4.43` (`a ≤ 12`); `delta_scan40` (AMAX=40,
`D ≤ 14.8`) running to probe the `D ~ √L` regime at `L ~ 300–450`.

**G1 — bubble-length cost (empirically supported + NEW exact constraint).**
`abucket.c` (N=10¹⁰): min realizer among `A ≥ 16` words is 2–25× the
unrestricted min; class empty below 10⁸ for several `L~250` buckets.
Each `A`-unit costs ~`(3/2)` — matching the recursion's per-level factor.

**PROVED (new, verified 22/22 records): exact unfolded identity**

```
n·3^A = 2^{k+A}·skel_n + Q(a_1,…,a_k)
Q(a) = Σ_{j=0}^{k-1} (2^{a_j}−3^{a_j})·2^{j+A_j}·3^{A−A_{j+1}}   ∈ ℤ
```

(`A_j` = prefix sums; per-level recursion `cur = 2(2/3)^a·vp + (2/3)^a −1`
unfolded; the `−1` errors propagate through *earlier* levels' multipliers.)
Since `n·3^A ≡ 0 (mod 3^A)` and `gcd(2^{k+A},3^A)=1`:

```
skel_n ≡ c(a) := −Q(a)·2^{−(k+A)}  (mod 3^A)     — ONE class, pinned by
                                              the bubble prefix alone
```

So `skel = c(a) + t·3^A`: the skeleton realizer lives on a quantization
lattice of spacing `3^A ~ 2^{1.585A}`. Combined with `skel ≥ M(L_skel,B)`:
- `c(a)` is typically `~3^{A−1}` ⟹ `skel ≳ 3^{A−1}` ⟹
  `log₂n ≥ k − 0.585A + 1.585A = k + A` — **positive linear A-cost**,
  matching the observed high-A penalty;
- the minimizer is *adversarially selected* toward small `c(a)` —
  G1 reduces to: **lower-bound `min c(a)` over bubble sequences**
  (exponential-sum/modular-equidistribution sub-problem, modulus `3^A`).
- Also proved earlier: errors contract geometrically (`2(2/3)^a ≤ 0.889`
  per level) so `E·3^A ∈ ℤ` exactly and `|E| = O(1)` uniformly in `k`.

**Defect data (1043 records, defect.c):** `log₂n = k + A − defect(a)`
with `defect(a) = log₂(3^A/c(a))`: median **1.00 bit**, p90 2.46,
p99 4.68, **max 8.12** — matches `c(a) ~ U[0,3^A)` (defect ~ Exp,
mean ~1.44). Quantization-tight records (`skel = c(a)`) are exactly the
high-`A` ones — the linear `k+A` cost is the *active* constraint there.

**Why large defect can't be exploited (key refinement):** defect only
matters when `c(a) ≥ M(L_skel,B)`; if `c(a) < M` the least class element
above `M` is `c(a)+3^A ~ 3^A` — the skeleton pays `~3^A` *anyway*. So the
operative defect window is `Δ ≈ log₂(3^A/M) ~ 0.3√L`; beyond it the bound
is `log₂skel ≥ 1.585A` defect-free. Effective bound:

```
log₂n ≥ k − 0.585A + min(1.585A − defect, ~log₂M(L_skel,B) + o(1))
     ≥ min(k + A − defect,  k − 0.585A + c(B)√{L_skel})
```

G1 remaining task: min defect over *realizable* bubble prefixes in the
window `[0, Δ]` — #realizable prefixes is itself a killed-walk rarity
(`P(run=a_j) ~ 2^{−a_j}`), plausibly `O(log L)` not `O(√L)`.

**The defect≈Δ sweet spot (composition sampling, 30k×7 cells):**
min defect over random compositions ≈ 0 — but defect→0 means
`c(a)→3^A` = *expensive* residue. The bound `log₂n ≥ k+A−min(defect,Δ)`
is minimized (for the word) at **`defect ≈ Δ = log₂(3^A/M) ~ 0.3√L`** —
`c(a)` landing in `[M, 2M)` mod `3^A`, relative window `~2^{−0.28√L}`.
Expected count needs `#prefixes ≳ 2^{0.28√L}`; compositions give only
`~2^{7–19}` — **marginal**. Empirical records sit at defect ~O(1)
(expensive side): defect≈Δ prefixes are rare/nonexistent at these sizes —
this IS the visible shape of the remaining wall: joint rarity of
(prefix with `c(a)≈M`) × (skeleton word realizable in that class).
Naive floor from this mechanism `~2^{(κ+β−0.3)√L}` vs empirical
`2^{1.53√L}` — the gap is the same wall, now with explicit shape.

## CONDITIONAL THEOREM (2026-12-16) — the sharpest form yet

**Equidistribution confirmed empirically:** `defect_max` over *all*
compositions `(a₁,…,a_k)` with `Σ=A` equals `log₂C(A−k−1,k−1) + O(1)`
exactly as `c(a) ~ U[0,3^A)` predicts (exhaustive: A=24,k=4 → 969 comps,
max defect 11.02 ≈ log₂969+1; 1175 records: defect ≤ 8.12). Since
realizable prefixes ⊂ compositions, `defect(actual) ≤ defect_max(comp)`
gives a VALID adversarial bound:

```
log₂n ≥ max( k + A − log₂C(A−k−1,k−1) ,
             k − 0.585A + c(B)·√{L_skel} )      B = 0.369A − 0.631k
```

(branch 1 = quantization/`skel ≡ c(a) mod 3^A`; branch 2 = meander floor.)

**Minimax computed over the FULL (A,k) grid (A ≤ L, k ≤ A/2):**
worst-case √L-coefficient **0.83–0.89, stable L=200→1000**, located at
`(β≈1.05, κ≈0.15)` — the empirical record region — where the two
branches MEET (b1≈b2). Extremes (`A~L`, `k~A/2`) do not degrade it.

> **If `c(a)` equidistributes mod `3^A` (defect_max = log₂#comp + O(1))
> and `c(D) ≥ c₀ − γD/√L` with `γ ≲ 1`, then `m(L) ≥ 2^{0.83√L}` →
> Meander Realizer Lemma → Collatz.**

Both hypotheses are now explicit finite statements: (i) a discrepancy
bound on the explicit algebraic function `c(a) = −Q(a)·2^{−(k+A)} mod 3^A`
over compositions — certificate-enumerable for `A ≤ ~45`; (ii) the
`c(D)` degradation rate — measured `γ≈0.5`, needs killed-walk perturbation
bound (SL-E territory).

**G2 — uniformity of `c(D)` for `D ~ c_D·√L`.** The `D`-defective meander
is the *same killed walk with boundary shifted down by `D`*: typical
orbits have dip `~0.13L` (n=1's alternating word: `0.13·550 ≈ 71`), so
`D ~ √L ~ 15` is still deep in the near-critical regime — `c(D)` should
stay flat until `D ~ 0.1L`, a huge margin. `D = β√L` sits exactly at the
walk's fluctuation scale: survival probability `~e^{−cβ²}` (constant in
`L`), word count stays `~1.9^L`, floor plausibly persists. This is
precisely the killed-kernel-with-shifted-boundary object of mathSUB2's
SL-E machinery — the distributional side is standard perturbation theory;
the pointwise realizer floor remains the wall, now on a `D`-indexed family.

**G2 degradation mechanism (NEW, from EXPONENT_DICTIONARY + rStation 139):**
in exponent language `D`-defective words have prefix slopes
`≤ θ + Dθ/r ≈ θ + 2.51D/L`. Weaver's first-moment threshold `s* ≈ 1.6418`
(Lagarias–Weiss branching exponent `s·H₂(1/s) = θ`) is where division-
minimality failures become unavoidable; his Table 4 certifies minimality
only up to slope `θ + 1.4e-4` at length 10⁵ letters, and catalogued failing
bands start at slope ≈1.629 (`θ+0.044`). Our defective slope crosses `s*`
at `D* ≈ 0.0226L` — **`D* ≈ 12` at `L=550`, inside `delta_scan40`'s range**.
NOTE: our records contain exponent-3 letters, outside Weaver's `{1,2}`
framework entirely — his catalogued failures don't cover our class.

**G2 MEASURED (margin_scan, N=10⁹→10¹⁰):** `c(D)` is *linear*, not flat:
at `L=256`, `c: 1.48 → 0.79` over `D: 0→20` ⟹ **`γ_eff ≈ 0.51–0.56` stable for `D ≥ 0.37√L`** (the recursion's
operative `B = 0.369A` regime); shallow-`D` noisier (~0.8–1.4).
Consistent with *interpolation between the two known floors*:
`c(D) ≈ c₀ − [(c_m−c_S)/D_max]·D` with `D_max ~ log₃n ~ 0.95√L`, giving
`γ ≈ (1.53−0.95)/0.95 ≈ 0.61` — matching measurement. No `s*` anomaly
visible at `L≤256` (likely large-`L` effect or PSC≠balanced difference).
**`delta_scan40` DONE (N=10¹⁰, D ≤ 14.8, L ≤ 690):** `c: 1.57→1.15` at
L=400, `1.44→1.25` at L=500 — same gentle slope, **no `s*` cliff** even
though `D*≈0.023L` sits inside the scanned range. Degradation is smooth
linear, not thresholded. **The induction needs only `c(D) ≥ c' > 0`
uniformly — far weaker than the measured linear law; ~2× margin on `γ`.**

**Per-record induction test (adecomp 1175 records):** with
`c(D) = c₀ − γD/√L`, `c₀=1.53`, exact budget `B=0.369A−0.631k`: minimum
√L-coefficient **+0.12 (γ=1.0) to +0.45 (γ=0.4), zero violations for
γ ≤ ~1.2**. Empirical `(β,κ)` region: `β≤2.0` always with `κ≥0.15` —
the `+κ(1+0.631γ)` term is what saves high-`A` records. Remaining
unproven corner: `κ→0` (k=O(1)) needs the `n ≥ 2^{a₁}` backstop.

## G1 FINAL FORM (2026-12-16) — the U-channel

Full details in `G1_3ADIC.md`. The residue chain collapsed to a
**shift-radix system on ℤ₃** (all steps verified):

```
U_{[x]+comp} = ⌊U_comp/3^x⌋ + 2^{−(m+2+x+Σ)}     in ℤ₃     [300/300]
defect_bits ≈ log₂(3^{a₀}/w₀),  w₀ = U_{a[1:]} mod 3^{a₀}   [~exact]
P(defect_bits > D) ≈ 2^{−D}                              [measured]
U mod 3^M uniform over all comps: chi²≈df at M≤6          [28,656 exhaustive]
```

`U` is a finite-memory channel: each prepend injects fresh ruler digits
`β=2^{−q}` at the top trits; `U mod 3^M` becomes an explicit function of
the last `~M/x_min` increments. **G1 ⟺ spectral gap of this channel
uniform in M** — equivalently decorrelation of `2^{−q_j}` along the
`q`-walk (2 is a primitive root mod `3^M`; `β` samples generic units).
Weaker suffices: `P(w₀<3^{a₀−s}) ≤ C·3^{−s(1−ε)}`.

**EXACT defect recursion (verified 1500/1500, err 0.0000):** peeling
prepends, `w_j = U_{suf_j} mod 3^{a_j}`; `w_j=0` (prob `~3^{−a_j}`)
passes defect to suffix (`defect += 1.585a_j`); first `w_t≠0` terminates
with `defect = 1.585·(transparent sum) + 1.585a_t − log₂(w_t+ε)`.
Anti-concentration splits two regimes: mixed (`a₀≤cΣ_suf`, channel gap)
vs entropy (`a₀>cΣ_suf`, `w₀≳3^{a₀}/#suf` forced — measured
`min w₀ ~ 3^{a₀}/φ^{Σ_suf}`, defect-cap `~0.69Σ_suf`). Coupled induction
on `A` closes if channel gap + entropy min-spacing hold — full skeleton
in `G1_3ADIC.md` §PROOF SKELETON.

> **If `U mod 3^M` equidistributes (channel spectral gap) then
> `defect_max = log₂#comp + O(1)` ⟹ `m(L) ≥ 2^{0.83√L}` → Collatz
> (with G2's `c(D) ≥ c₀−γD/√L`, measured `γ≈0.5`).**

## Theorem-schema (corrected)

> If (i) `M(L,D) ≥ 2^{c√L}` for all `D ≤ c_D·√L` and all large `L`, with
> `c_D ≥ 0.369·β`, and (ii) the minimizing word's decomposition has
> `A ≤ β√L` with `β < c/0.585`, then `m(L) ≥ 2^{(c−0.585β)√L − O(1)}`
> → **Collatz** (MEANDER_BOUND theorem needs only `m(L) = 2^{ω(log²L)}`).
>
> Self-consistency: recursion maps `(L, D=0)` to `(L'≈L, D'≤0.369A)`;
> need `c(D') ≥ c·(1 − O(D'/√L))`-type control so the constant doesn't
> degrade over `~log L` effective levels. Empirically `c(D)` flat ⇒
> contraction holds with room to spare.

## Why this is the sharpest route

Every prior formulation (realizer floor, τ-descent, meander survival,
2-adic zero-run) is a *single-parameter* statement hitting the same
pointwise wall. The bubble decomposition is the first structure that
*factors* the problem: margin budget vs. realizer cost, with an exact
recursion (R). The induction would prove the floor for the whole
`M(L,D)` family simultaneously — the defective classes are not a
detour but the induction's own state space.

## Immediate next computations

- `delta_scan` to `N=10¹²` (running): `M(L,D)` table to `L≈550`,
  `D ≤ 4.43` — test whether `c(D)` stays flat at scale.
- `delta_scan40` (`AMAX=40`, `N=10¹⁰`, running): `c(D)` to `D ≈ 14.8`
  at `L ~ 300–450` — probes the `D ~ √L` regime the induction needs.
- `abucket` to `N=10¹⁰` (running): `min_n(L, A-bucket)` — quantifies
  the `A`-cost exponent; test whether cost/unit stays ~`log₂(3/2)`.
- Skeleton class: are skeletons themselves `M(L',D')`-records of a
  *smaller* instance (hierarchy bottoming out)?
