# EXPONENT_DICTIONARY.md — semi-parity words ↔ exponent words (Weaver's formalism)

**Status: verified numerically (expword3.py, 4/4 records exact).**

## The encoding

Two orbit coordinatizations of the same Collatz trajectory:

- **Semi-map** (our `e_scan3`/`abucket`/`delta_scan`): odd `n → (3n+1)/2`,
  even `n → n/2`. Parity word `w ∈ {0,1}^L`, `s_i` = #ones in first `i`.
- **U-map / exponent word** (Weaver, rStation): odd `n → (3n+1)/2^{v_2(3n+1)}`,
  visits odd values only. Exponent `a_i = v_2(3U^{i-1}(n)+1) ∈ {1,2,...}`.

**Block encoding (exact):** the semi-word is the concatenation over U-steps of

```
letter a_i  ↦  block  "1" + "0"^{a_i − 1}      (length a_i, one '1')
```

Verified: `recon(exponents)[:Le] == semi_word[:Le]` for all test records.

## Dictionary

| semi-word quantity | exponent-word quantity |
|---|---|
| position `i` | cumulative weight `W_r = Σ_{j≤r} a_j` |
| odd-bit count `s_i` | letter count `r` |
| expanding: `s_i ≥ ⌊iρ⌋+1` (`ρ=log₃2`) | prefix slope `W_r < rθ` (`θ=log₂3`, strict) |
| meander length `L` | total weight `W` (total divisions) |
| leading run of `a` ones (bubble) | run of `a` exponent-`1` letters |
| `0`-bits | interior of exponent-`≥2` letters |
| `d_L(n) ≤ D` (margin dip) | prefix slopes `≤ θ + Dθ/r`-ish (see below) |

**Proof of slope equivalence:** within letter `r`, positions
`i = W_{r−1}+1 … W_r` all have `s_i = r`; the binding constraint is the
block end `i = W_r`: `r ≥ W_r·ρ ⟺ W_r ≤ r/ρ = rθ`. Verified exactly:
first violating letter `r*` gives `Le = ⌈r*θ⌉ − 1` (n=27: r*=37 → Le=58 ✓;
n=270271: Le=163 ✓; n=1126015: Le=223 ✓; n=898696369947: Le=549 ✓).

## Consequences

1. **`m(L)` in Weaver's language:** least `n` whose exponent word keeps
   every prefix slope `< θ` for total weight `L`. Call such words
   *prefix-subcritical* (PSC). Our class ⊋ Weaver's `U`: `U` requires the
   slope bound on **every block** plus a lower rule on short blocks;
   PSC needs only prefixes from the start — interior blocks may violate.

2. **`M(L,D)` in exponent language:** margin dip `≤ D` ⟺
   `r − Wρ ≥ −D` ⟺ `W ≤ (r+D)θ` ⟺ prefix slope `≤ θ + Dθ/r`.
   For `r ~ 0.63L`, `D ~ √L`: slope excess `~ Dθ/r ~ 1/√L → 0` —
   defective words are *asymptotically critical*, sitting an `O(1/√L)`
   band **above** θ.

3. **Connection to Weaver's results (rStation 139, Nov 2026):**
   - Thm 4: balanced words division-minimal for all slopes
     `≤ θ − 1.26e-11` except two explicit rational bands.
   - Thm 5: at θ, every `U`-word of length `≤ 114,186,137,064` is
     division-minimal (computer-assisted; reach grows only linearly).
   - **Above θ their searches already found failing bands** — first at
     `(145/89, 44/27) ≈ (1.629, 1.630)`, from length 145.
   - Our `M(L,D)` defective class lives in the `θ + O(1/√L)` band —
     potentially inside failing-band territory ⟹ `c(D)` degradation
     is not just possible but *expected* once `Dθ/r` reaches a bad
     rational slope. This is a concrete mechanism for G2's wall.

4. **Division-minimality vs. least-realizer:** Weaver's property says `n`
   is the unique smallest ancestor of `U^r(n)` at matched depth among
   min-weight paths — an *endpoint-fiber* statement. Our `m(L)` is a
   *word-realizer* minimum. Adjacent but distinct; his gate/certificate/
   potential machinery is built for exactly this rival-path comparison
   and is the most developed toolkit for the pointwise floor.

5. **Bubble = exponent-1 run:** `A` counts exponent-`1` letters in the
   chain prefix. In exponent language the recursion strips runs of `1`s
   — the cheapest letters — and the cost `~(3/2)` per unit observed
   empirically corresponds to replacing weight-`a` cheap letters by
   heavier structure.

## Orbit-tube reformulation (verified)

`T^i(n)/n ≈ 3^{margin_i}` to high accuracy (semi-map:
`T^i(n) = (3^{s_i}n + K_i)/2^i`, `K_i ≥ 0`). Therefore

```
d_L(n) ≤ D   ⟺   T^i(n) ≥ n·3^{−D}  for all i ≤ L   (up to K_i/n error)
```

**`M(L,D)` = least `n` whose orbit stays in the tube `[n·3^{−D}, ∞)` for
`L` steps.** `m(L) = M(L,0)` = least `n` with `L`-step non-descending
orbit (margin ≥0 ⟹ `T^i ≥ n` exactly, since `K_i ≥ 0`). This is the
"approximate local minimum" statistic of Collatz orbits — connects to
the sibling project's τ-descent machinery (threshold-crossing analysis).

## NEW REDUCTION: `m(L) ≥ S(L)` (stopping-time floor)

An `L`-meander's orbit stays `≥ n` for `L` semi-steps; semi-steps `≤`
raw Collatz steps, so `σ_raw(n) > L`. Hence

```
m(L) = M(L,0) ≥ M(L,D) ≥ S(L) := min{ n : σ(n) > L }   for all D ≥ 0
```

**Empirical (stime_scan, N=10¹⁰): `log₂S(L) ≈ 0.95√L`** to `L~1130`
(c''≈0.95 stable) vs `m(L) ~ 2^{1.53√L}` — meander premium ~0.58.

## UNIFICATION: `M(L,D)` interpolates meander ↔ stopping-time

In log-orbit coordinates the tube `[n·3^{−D}, ∞)` is a *lower boundary*:
`D=0` ⟺ stay above start (meander, hardest); `D ~ log₃n ~ √L` ⟺ stay
above `1` (stopping-time survival, easiest). The family `M(L,D)`,
`D ∈ [0, ~√L]`, interpolates the two extremal problems — **one
recursion covers both floors simultaneously**.

Empirical degradation across the family: `c(0)≈1.53 → c(√L)≈0.95`,
i.e. **`c(D) ≈ c₀ − γ·D/√L` with `γ ≈ 0.6`** — linear, and `γ < c₀`
with ~2.5× margin. This is precisely the Lipschitz bound the induction
needs: `c(D) ≥ c₀(1 − O(D/√L))` keeps the recursion's constant
positive. `delta_scan40` (D ≤ 14.8, L ~ 300–450) tests the linear
regime directly; `D* ≈ 0.023L` (s* threshold) sits far above the
`D ~ √L` range needed — degradation, if any, is gentle.

## Open questions opened by the dictionary

- Does prefix-subcritical (PSC) ⊂ division-minimal at θ for the lengths
  we need? (Weaver's Thm 5 covers `U` only; PSC is incomparable.)
- Can the gate/certificate method be adapted from "every block" to
  "prefixes only"? The prefix condition is *weaker* — fewer constraints
  — so minimality is *harder* to prove (more words, more rivals).
- The `D`-defective band `θ + O(1/√L)`: do failing rational bands
  accumulate at θ from above? If yes, `c(D)` has a computable
  degradation curve — the induction's contraction condition becomes
  explicit.
