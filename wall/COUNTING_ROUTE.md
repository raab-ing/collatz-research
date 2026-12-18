# COUNTING_ROUTE.md — the equidistribution attack on the Meander Realizer Lemma

**Status: framework + quantitative predictions; the quenched step remains open.**

## 1. Exact setup

Semi-parity word `w ∈ {0,1}^L` ↔ residue `r_w ∈ [0, 2^L)` is a **bijection**
(`realizer_threshold.py`): `n mod 2^L` determines the first `L` parities;
each word has exactly one residue class. Hence

```
m(L) = min { r_w : w expanding, |w| = L }   ⊂ [0, 2^L)
```

and the Meander Realizer Lemma (`m(L) ≥ 2^{C(log L)²}`) is *literally* the
statement:

> **No expanding word has residue `< 2^{C(log L)²}`** — i.e. no integer
> `n < 2^{C(log L)²}` has meander length `E(n) ≥ L`.

## 2. The count `N(L)` — annealed side, Cramér-verified

Margin walk `X_i = s_i − iρ`: steps `+a = 1−ρ = 0.36907` (bit 1) and
`−b = −ρ = −0.63093` (bit 0), fair bits. Survival `= meander`.

Exponential tilt `λ* = log(b/a)/(a+b) = 0.5362` equalizes the walk;
`M(λ*) = 0.96591` ⟹ survival rate `I = −log₂ M(λ*) = 0.05004` bits/step.

```
N(L) ~ 2^L · M(λ*)^L · L^{-1/2}  =  2^{0.9500 L} / √L        [annealed]
```

Matches the earlier route-2 estimate `min ~ 1.036^L = 2^{0.0504L}` exactly
(`2/1.036 = 1.9317` vs `2·0.96591 = 1.9318`). The exponential rate is the
classical Cramér/tilt rate — **rigorous-izable** via killed-transfer
spectral theory (mathSUB2 SL-E machinery territory: the (i,s)-lattice
walk has steps E/NE with a Sturmian slope-ρ boundary — quasi-periodic,
but subadditive arguments should give the same rate).

## 3. The crossover — NEW quantitative prediction

If surviving residues were equidistributed in `[0,2^L)`:

```
min r_w ~ 2^L / N(L) ~ 2^{0.05 L} · √L        (EXPONENTIAL)
```

Empirical record floor: `m(L) ~ 2^{1.53√L}` (SUB-exponential).
They cross at `0.05L = 1.53√L` ⟹ **`L* ≈ 935`** — and the observed
residue-distribution crossover sits at **`L ≈ 930`** (master doc §5b).
Two independent analyses predicting the same length is a strong
consistency check.

**Interpretation:** the √L law is a *record-floor* regime — the true
min-realizer is an extreme statistic of the residue map, not the bulk.
Beyond `L*`, IF equidistribution holds, `m(L)` becomes exponential
`2^{0.05L}` — and EITHER regime satisfies `m(L) ≥ 2^{C(log L)²}` with
enormous margin (`0.05L` and `1.53√L` both ≫ `(log L)²`).

## 4. What the proof actually needs (weakened target)

The required bound `2^{C(log L)²}` is exponentially below the empirical
floor `2^{1.53√L}`. The ONLY failure mode is a conspiracy:

> surviving residues cluster in `[0, 2^{C(log L)²})` — i.e. some tiny
> `n` has an anomalously long meander.

Equivalently `#{n < 2^{C(log²L)} : E(n) ≥ L} = 0` for large `L`.
Annealed expectation: `2^{C log²L} · 2^{−0.05L} → 0` — margin is
exponential-vs-polylog. **The wall is now purely quenched**: show the
parity words of `n < 2^{C log²L}` don't conspire into `Surv(L)`.

## 5. Relation to the induction route

Both routes need the same analytic core — a lower bound on `M(L,D)` —
but the counting route reframes it as a discrepancy statement about a
*killed-walk set* (`Surv(L)` has ~`2^{0.95L}` elements, defined by a
local constraint) rather than an extremal realizer problem. The
`D`-defective family `Surv(L,D)` interpolates to `S(L)` (stopping
time) at `D ~ √L` — same unification as `M(L,D)`.

## 6. SL-E applicability assessment

- SL-E gives rigorous `n^{-3/2}` asymptotics for killed *bridges* with
  boundary marks on **lattice** walks. Our margin walk is lattice in
  `(i, s_i)` coordinates (steps `(1,0)`, `(1,1)`) with a **Sturmian**
  boundary `s_i > iρ` — not a fixed strip, but the marks formalism
  (Section 2, "more general marks") may absorb the quasi-periodic
  boundary height `⌈iρ⌉` as a mark on the strip index.
- SL-E output = path counts `q_n^D(y)` — the **annealed** side only.
  The min-realizer is quenched; SL-E alone cannot close the gap.
- Value if adapted: a *rigorous* `N(L,D) ≤ 2^{0.951L}` upper bound —
  a real component of any counting proof, and it would certify the
  annealed side of the first-moment argument.

## 7. Honest status

- Proved/numerically solid: bijection, `N(L)` exponential rate
  (Cramér), crossover `L*≈935`, both regimes satisfy the target.
- Open: (a) rigorous `N(L)` upper bound (SL-E adaptation — plausible);
  (b) residue non-conspiracy for `n < 2^{C log²L}` — **the wall**,
  same difficulty as before but with exponential margin and a clean
  discrepancy formulation.
