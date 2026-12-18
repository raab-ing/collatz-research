# The descent inequality `x(ρ_k − 1) > M` — cleanest form of the coefficient-stopping obstruction

**Status.** Research note. Not a proof of Collatz or of the coefficient
stopping time conjecture. It rewrites the Canonical Descent Property as a
single two-variable inequality, identifies *where* it is tightest (good
rational approximations to `log₂ 3`), and records equivalent modular forms.
The inequality itself is **open** and is the same hard core as CDP.

## 1. Setup

Fix a layer `n ≥ 1` and an admissible odd-position vector `α`. Write

- `d = n+1`, `k = σ_n` (the least integer with `2^k > 3^d`),
- `P = 3^d`, `D = 2^k − 3^d > 0`,
- `S = Σ_{j=1}^{d} 3^{d−j} 2^{α_j}` (correction), `M = S/3^d` (memory),
- `ρ_k = 2^k/3^d > 1` (the overshoot ratio; `ρ_k − 1 = D/3^d`).

The canonical representative and image are

```
    x = (−3^{−d} S) mod 2^k ,   1 ≤ x < 2^k ,
    y = T^k(x) = (3^d x + S)/2^k .
```

CDP is `y < x`; by `CST_ATTACK.md` §3 it is equivalent to `τ = χ`, hence to
the nonexistence of nontrivial cycles.

## 2. The descent inequality

> **Lemma (exact).** `y = (x + M)/ρ_k`, and
> ```
>     y < x   ⟺   x(ρ_k − 1) > M   ⟺   x > M/(ρ_k − 1) = S/D .
> ```

**Proof.** `y = (3^d x + S)/2^k = (x + S/3^d)·(3^d/2^k) = (x+M)/ρ_k`.
Then `y < x` ⟺ `x + M < ρ_k x` ⟺ `M < (ρ_k − 1) x`. And
`M/(ρ_k − 1) = (S/3^d)/(D/3^d) = S/D`. ∎

So CDP is exactly:

```
    the overshoot gain (ρ_k − 1) must beat the memory-to-realizer ratio M/x.
```

The orbit value after the coefficient-stopping segment is the realizer `x`
*plus* the memory `M`, compressed by the overshoot `ρ_k`. Descent fails only
if the memory `M` is large relative to `x(ρ_k − 1)`.

## 3. Where it is tightest — good approximations to `log₂ 3`

`ρ_k` depends only on the layer (`k = σ_n` is the least `2^k > 3^d`), and
`ρ_k − 1 = D/3^d` is small exactly when `(n+1)·log₂ 3` lies just below an
integer — i.e. at the **convergents/semiconvergents of `log₂ 3`**:

```
   n=10  rho_k-1=0.480   margin~241
   n=12  rho_k-1=0.315   margin~34
   n=14  rho_k-1=0.169   margin~21
   n=16  rho_k-1=0.039   margin~3.8   <- best approximation so far
   n=28  rho_k-1=0.025   (even better; layer too large to enumerate)
```

The descent margin `x(ρ_k − 1)/M` **decreases toward the best
approximations**. At `d = 17` (`ρ_k = 1.039`) it bottomed at `≈ 3.8`; at
`d = 29` (`ρ_k − 1 = 0.025`) it is tighter still. This is the precise sense
in which the difficulty of Collatz concentrates at good rational
approximations to `log₂ 3` — the same Diophantine obstruction underlying the
81-run theorem, the `J*` cutoff, and Hikawa's layerwise verification.

## 4. The margin data

Descent margin `x·D/S = x(ρ_k − 1)/M` (descent ⟺ `> 1`):

| layer `n` | `ρ_k − 1` | classes | min margin | tightest `x`, `S/D` |
|---:|---:|---:|---:|---|
| 10 | 0.480 | 961       | 241.7 | 511, 2.11 |
| 12 | 0.315 | 8 045     | 33.9  | 159, 4.68 |
| 14 | 0.169 | 51 033    | 20.9  | 283, 13.6 |
| 16 | 0.039 | 312 455   | **3.81** | 251, 65.97 |
| 18 | 0.848 | 1 900 470 | 55.1  | 111, 2.02 |

(Note `n = 18` has `ρ_k − 1 = 0.85`, a *poor* approximation, so the margin
recovers — confirming the margin tracks approximation quality, not layer
size.)

## 5. Equivalent modular forms — a caution

Two further exact reformulations were derived and verified:

- `u = (S·3^{−d}) mod D`: descent ⟺ `u·3^d ≥ S` ⟺ `t ≥ 0` in `u·3^d = S + tD`.
- `ρ = (S·2^{−k}) mod 3^d`: one has `ρ = y` (when `y < 3^d`), and descent ⟺
  `ρ > S/D`.

**Caution.** These are *equivalent* to descent, not independent sufficient
conditions: `u > M ⟺ t ≥ 0 ⟺ ρ > S/D ⟺ y > S/D ⟺ x > S/D` collapses to the
same inequality. A residue-window argument that appears to give a
"certificate" is the conclusion in disguise. They remain useful as
alternative *word-only* formulas for descent, but do not relax the problem.

## 6. The danger budget decays — a rigorous lemma

For each admissible word `c` write the dangerous window size as `S_c/D` (the
realizer `x_c` is dangerous iff `x_c ≤ S_c/D`). If realizers were equidistributed
mod `2^k`, the expected number of dangerous classes would be

```
    B_n = Σ_c (S_c/D)/2^k = (Σ_c S_c)/(D·2^k)  =:  "danger budget".
```

**Lemma (budget decay).** `B_n → 0` as `n → ∞`. In fact `B_n = O(n^{C}·r^n)`
for some `r < 1` and effective `C`.

**Proof sketch (all steps effective).**
- *Word count.* Positions `α_i ≤ κ(i−1) ≤ 1.585(i−1)`, so the `n` free
  positions are chosen from `≤ 1.585 n` values:
  `#A_n ≤ C(⌈1.585 n⌉, n) = O(2.85^n)`.
- *Correction size.* `2^{α_i} ≤ 3^{i-1}`, so each term of
  `S = Σ_i 3^{n+1-i} 2^{α_i}` is `≤ 3^n`, giving `S ≤ (n+1)·3^n`. Hence
  `Σ_c S_c ≤ (n+1)·(2.85·3)^n = (n+1)·8.55^n`.
- *Gap-modulus.* `D·2^k = 3^{n+1}(ρ_k−1)·2^k ≥ 9^{n+1}(ρ_k−1)`.
- *Diophantine floor (Baker).* `ρ_k − 1 = e^Λ − 1 > Λ`, where
  `Λ = k ln 2 − d ln 3 > 0` is a linear form in two logarithms. Baker's
  effective lower bound gives `Λ > d^{−C}` for an absolute effective `C`,
  hence `ρ_k − 1 > (n+1)^{−C}`.

Combining,

```
    B_n ≤ (n+1)·8.55^n / (9^{n+1}·(n+1)^{−C})
        = O( (8.55/9)^n · (n+1)^{C+1} ) → 0      since 8.55/9 < 1.
```

`B_n` was computed exactly by dynamic programming on the position tree (no
enumeration): it peaks at `n = 16` (`B ≈ 0.126`, the `ρ_k = 1.039` convergent)
and decays thereafter — `n = 28 → 0.056`, `n = 40 → 0.042`, `n ≥ 60 → < 10^{-3}` —
consistent with the `(8.55/9)^n` rate.

**Honest scope.** `B_n → 0` bounds the *expectation* under equidistribution;
it does **not** by itself prove `#dangerous = 0`, because the realizers `x_c`
are determined by `S_c` and could in principle cluster in the window. Closing
that gap — proving the realizers do not conspire — is exactly the missing
complementarity lemma and is the same hard core as CDP. What the lemma does
establish rigorously is that the *total danger budget* vanishes, using the
same Baker linear-forms machinery that underlies the literature's cycle
bounds; it pinpoints that any counterexample must live in a set whose
equidistributed mass is provably `o(1)`.

## 7. Fiber structure — realizers are geometric progressions

Group admissible words into **fibers**: fix all positions except the last
`α_{n+1} = j`, which ranges over a consecutive interval
`j ∈ (α_n, κ(n)]`. Since `S = 3T + 2^j` (`T` = prefix sum) and
`x = (−3^{−d}S) mod 2^k`, the realizers along a fiber satisfy

```
    x_j = A + C·2^j   (mod 2^k)      ⟺      x_{j+1} ≡ 2x_j − A (mod 2^k),
```

a **doubling recurrence** with fiber constants `A, C` (`C ≡ −3^{−d}·(unit)`).
Verified exactly: differences `x_{j+1}−x_j` double mod `2^k` at every step.

Consequently the realizers in each fiber form a geometric progression
`{A + C·2^{j_0}·2^t : t = 0,…,|J|−1}` of length `|J| = O(n)` — *not*
equidistributed (ratio `2` shares the modulus's prime), but rigidly structured.
The dangerous condition becomes: does the geometric progression
`A + C·2^{j_0+t} mod 2^k` meet the moving window `[1, (3T+2^j)/D]`?

This reorganizes the equidistribution gap: instead of `~2.85^n` independent
residues, the realizers are `~2.85^n / O(n)` geometric progressions of length
`O(n)` each. A proof that no progression term lands in its window is a
question about doubling-map orbits mod `2^k` — potentially more tractable than
raw equidistribution, since ratio-`2` dynamics on `ℤ/2^k` is well understood
(ultimately periodic, 2-adic contraction). This is the most concrete handle
found so far on the repulsion mechanism; it is not yet a proof.

## 8. Realizer inheritance — the obstruction is a coherent 2-adic web

**Theorem (verified, 0 mismatches through layer 14).** For an admissible word
`α = (α_1,…,α_{n+1})` at layer `n`, let `x` be its canonical realizer and
`x'` the realizer of its prefix `(α_1,…,α_n)` at layer `n−1`. Then

```
    x ≡ x'   (mod 2^{α_{n+1}}) .
```

*Proof.* `S = 3T + 2^{α_{n+1}}` (`T` = parent sum `S_{n−1}`), so
`x = (−3^{−d}S) mod 2^k = A + C·2^{α_{n+1}} mod 2^k` with
`A = (−3^{−n}S_{n−1}) mod 2^{σ_n}`. Since `A ≡ x' (mod 2^{σ_{n−1}})` and
`α_{n+1} < σ_{n−1}`, reducing mod `2^{α_{n+1}}` kills the `C·2^{α_{n+1}}`
term and gives `x ≡ A ≡ x' (mod 2^{α_{n+1}})`. ∎

**Consequence.** The realizers form a *coherent 2-adic chain*: each child's
residue mod `2^{last position}` is inherited from its parent. The canonical
realizer `x ∈ [1, 2^{σ_n})` is a finite truncation of a single 2-adic object
built bit-by-bit down the word tree — connecting directly to the 2-adic
formulation of Collatz (`../COLLATZ_PROOF_PROGRAM.md` §7.3).

**Recursive danger characterization.** Since `α_{n+1} ≤ κ(n) = σ_{n−1}−1`,
the parent satisfies `x' < 2·2^{α_{n+1}}`, so `x' mod 2^{α_{n+1}} ∈
{x', x' − 2^{α_{n+1}}}`. If the child is dangerous (`x ≤ B_n := S/D`, and
`B_n ≪ 2^{α_{n+1}}` since `α_{n+1} ≥ n`), then `x' mod 2^{α_{n+1}} = x ≤ B_n`,
hence

```
    dangerous child  ⟹  x' ∈ [1, B_n] ∪ [2^{α_{n+1}}, 2^{α_{n+1}} + B_n] ,
```

i.e. the **parent realizer is either tiny or within `B_n` of the power of two
`2^{α_{n+1}}`** (`x'` odd `⇒` the offset is an odd `r ≤ B_n`). Applying the
same argument to `x'` (using `x' ≡ x'' mod 2^{α_n}` and `2^{α_{n+1}} ≡ 0
mod 2^{α_n}`) propagates the condition upward: *every* ancestor realizer must
lie within `B_n` of a power of two `2^{α_{·}}` (or be tiny).

So a single dangerous class would force an entire ancestry of realizers —
each within `B_n = O(n^C)` of a prescribed power of two — a rigid arithmetic
web. This is the self-similar core of the obstruction: the dangerous
condition reproduces at every scale, which is precisely why the problem
resists a one-shot argument.

**Near-miss data.** The conditions are *nearly* satisfiable: at layer 12 the
closest approach is `|x' − 2^{α_{n+1}}| = 5` (`x' = 262139 = 2^{18} − 5`).
Realizers do land within single digits of powers of two — so dangerous
configurations are genuine near-misses, not vacuously excluded. This is the
quantitative face of the ~3.8 descent margin: the conjecture holds because
the alignment never *quite* completes, and any proof must show why the last
few bits never fall into place.

## 9. The precise open statement

> **Descent-floor conjecture (equivalent to CDP).** For every admissible `α`,
> ```
>     x(ρ_k − 1) > M ,   i.e.   x > M/(ρ_k − 1) .
> ```

At the best approximations (`ρ_k − 1 ~ c/q²`, `q` the denominator of
`log₂ 3`), this demands `x ≳ M q²/c`. The realizer `x` is a residue mod
`2^k ~ 3^d`; proving it is large enough *precisely at the convergent layers*
is exactly the missing complementarity lemma — and is where Baker-type
bounds on `|k − d·log₂ 3|` are needed. This is the same wall as the rest of
the program; the contribution here is the clean two-variable form
`x(ρ_k − 1) > M` and the identification of the convergent layers as the
binding constraint.

## 10. Scope

- Proving the inequality for **all** first-crossing words gives `τ = χ` → no
  nontrivial cycles. It says nothing about **divergence**, the deeper half
  (`../COLLATZ_PROOF_PROGRAM.md` §7.4).
- The margin is genuinely thin at convergent layers (~3.8 observed, tighter
  at `d = 29`), so this is where a counterexample would first appear — and
  where any proof must do its work.
- **Small-realizer structure.** If `x ≤ S/D` (dangerous), then also
  `y = (x+M)/ρ_k ≤ S/D`: a dangerous class would have *both* endpoints of its
  coefficient-stopping segment bounded by `S/D = O(n^{C})` (polynomial, by
  Baker). Empirically the smallest realizer stays ~10× above the window
  (`min x = 251` vs `min S/D = 25.4` at `n = 16`), so no dangerous class has
  been seen — but a proof must exclude a polynomial-sized realizer landing in
  the window, which is exactly the equidistribution gap.
