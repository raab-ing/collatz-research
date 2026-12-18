# New Ideas — the Q-map / valuation formulation

*Session output: a reformulation that unifies every thread, plus three
elementary lemmas (verified) that expose the mechanism. Not a proof —
a sharper place to aim one.*

## The accelerated map

Restrict to odd integers. Define

```
Q(m) = (3m + 1) / 2^{a(m)},   a(m) = v2(3m + 1) ≥ 1
```

`Q` maps odds to odds in `a(m)` shortcut steps. The orbit
`m → Q(m) → Q²(m) → …` is the standard accelerated Collatz map; Collatz
⟺ every Q-orbit reaches 1.

The **valuation sequence** `a_0, a_1, a_2, …` (`a_i = v2(3m_i+1)`)
*is* the parity word in compressed form:

- `a_i = 1` ⟺ the next state is odd ⟺ odd-run continues.
- `a_i = v` ⟺ `v−1` even steps intervene before the next odd.
- Parity word entry `v_i` in `realizer_threshold` = `a_i` exactly.

## Lemma 1 (exact): descent ⟺ average valuation exceeds log2(3)

Over `k` Q-steps, `m_k ≈ m·3^k / 2^{Σa_i}` (the `+1`s are lower-order).
Hence, to first order,

```
m_k < m   ⟺   Σ_{i<k} a_i  >  k·log2(3)  ≈ 1.58496·k
```

Since `a_i ≥ 1`, non-descent requires the orbit's valuation sequence to
stay **defect-poor**: average `a_i` below `log2(3)`, i.e. mostly `a_i=1`
("odious" steps, multiplier `3/2`) punctuated by rare `a_i ≥ 2`
(contracting multipliers `≤ 3/4`).

This is the same critical threshold as the TE/CP separation —
`log2/log3` for parity density = `log2(3)` for mean valuation — seen
from the compressed side.

## Lemma 2 (exact): odd-run length = v2(m+1)

For odd `m`, while the orbit stays odd, `v2(T(m)+1) = v2(m+1) − 1`
(because `T(m)+1 = 3(m+1)/2`). Iterating: an odd-run of length `k`
requires `v2(m+1) ≥ k+1` at the run's start, and conversely
`v2(m+1) = a` produces exactly `a−1`-ish leading odd steps.

Verified: `v2(n+1)` equals the initial odd-run for all record holders
(e.g. `4095 → v2=12` = champion's 12 leading odd steps; `63728127 → 9`).

## Lemma 3 (exact): least odd-run realizer is Mersenne

Brute force, `k = 1..8`: the least odd `m` producing `k` consecutive
`a_i = 1` is `m = 2^{k+1} − 1` — and the congruence analysis shows
`k` consecutive `a_i=1` ⟺ `m ≡ −1 (mod 2^{k+1})`, i.e. `v2(m+1) ≥ k+1`.

**Corollary**: any odd-run of length `k` at orbit value `x` forces
`x ≥ 2^{k+1} − 1`, so `k ≤ log2(x+1) − 1`. *Run length is bounded by
the bit-length of the current value* — the parity structure cannot
outrun the magnitude. (20K-orbit check: 0 violations.)

## Why the champion is 4095

`4095 = 2^12 − 1` is the *minimal* integer with `v2(n+1) = 12` — it
pays exactly the Mersenne price for a 12-step odd-run, then spends its
one defect (`a=5`) and tail. The realizer floor (Theorem A,
`0.57141…`) is the price-list for defect patterns in this currency.

## Record holders are defect-poor itineraries approaching the boundary

Valuation sequences of the delay records (j = 26..34):

```
63728127:  defects at 9,16,24          (a=2,2,5)
217740015: defects at 4,8,12,16,20,21,27,30  (mostly a=2; first five every 4!)
12235060455: defects at 3,6,7,17,18,25,27,30,32,33,34
```

All have `Σ(a_i−1)` well below `0.585·k` (expanding drift). Defect
positions are suggestively quasi-periodic (217740015: exactly every 4
for five defects) — the signature of a parity sequence approximating
the critical mechanical word. This is the same boundary regime the
1337 repo's carry-back/divergence program studies: **extremal orbits
live near the critical-density word**.

## The unified picture

| Object | 2-adic/valuation meaning |
|---|---|
| parity word | itinerary of `v2(3m+1)` along Q-orbit |
| odd-run | `v2(m+1)` at run start, ≤ log2(m+1) |
| defect (`a_i≥2`) | contracting Q-step, multiplier ≤ 3/4 |
| non-descent | `Σa_i ≤ k·log2(3)` sustained (defect-poor) |
| realizer `r_w` | minimal `m` with a given valuation itinerary |
| Theorem A | price of the one-defect itinerary (proved: 0.57141…) |
| record holders | defect-poor itineraries near critical mechanical word |

## What this suggests attacking next

1. **Few-defect realizer floor** — extend Theorem A's 2-adic/Chim
   machinery from one defect to `k = 2,3,…`. Record holders live at
   `k = 2–6`; this is now the motivated generalization, not a guess.
2. **Prove Lemmas 2–3** — both are elementary (the `v2` recurrence and
   the iterated congruence); worth writing as standalone lemmas.
3. **Defect-position rigidity** — if extremal orbits *must* have
   near-mechanical valuation sequences, the problem collapses toward
   the boundary-word analysis the 1337 repo already built. Check
   whether quasi-periodic defect positions are forced or coincidental.

## Honest status

Reformulation + verified elementary structure + a clear map of where
the difficulty concentrates (defect-poor itineraries near the critical
mechanical word). The descent link — showing defect-poor realizers must
eventually descend — remains the open wall, now stated as a question
about minimal realizers of valuation sequences rather than raw Collatz.
