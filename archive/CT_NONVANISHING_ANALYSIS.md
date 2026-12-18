# The `c_t` non-vanishing lemma — reduction, closed form, and audit

Companion to `BOUNDARY_LIFT_ANALYSIS.md` §6.  This document records a complete
reduction of the missing lemma to a single explicit 2-adic statement, a closed
form for the inverse limit, and a deep finite audit.  It also records honestly
why the remaining step is a genuine open problem.

## 1. The lemma and its exact equivalent forms

**Lemma (target).**  On the mechanical boundary branch,
`c_t = b_t ⊕ (v_t mod 2)` cannot vanish for all `t ≥ T`, for any `T`.

Write the carry state as

```
3^{w_t} x_t + q_t = 2^t v_t,     0 ≤ x_t < 2^t,
```

with `x_{t+1} = x_t + c_t 2^t`.  Then `X = lim x_t ∈ Z_2` has binary digits
exactly `c_t`.  Three equivalent formulations, all proved:

**(a) 2-adic form.**  `c_t` eventually vanishes ⟺ `X` has finite binary
expansion ⟺ `X ∈ Z_{≥0}`.  (Negative integers have eventually-all-ones
expansions, so they are already excluded.)

**(b) Parity-realizability form.**  Suppose `c_t = 0` for `t ≥ T`.  Then
`x_t = N` is constant for `t ≥ T`, `N = x_T < 2^T` is a positive integer, and
the endpoint recurrence collapses to

```
v_{t+1} = v_t/2        (b_t = 0,  requires v_t even)
v_{t+1} = (3v_t + 1)/2 (b_t = 1,  requires v_t odd)
```

i.e. `v_{t+1} = (3^{b_t} v_t + b_t)/2` — **one Collatz step driven by the bit
`b_t`**, well-defined exactly when `v_t ≡ b_t (mod 2)`, which is the `c_t = 0`
condition itself.  Since `X ≡ x_t (mod 2^t)` for *every* `t` (including `t < T`,
because `x_T ≡ x_t mod 2^t`), the integer `N` satisfies `N ≡ x_t (mod 2^t)` for
all `t`, hence produces the parity prefix `b_1…b_t` for every `t`: the **full**
word, not merely a tail.

> **Lemma ⟺ no positive integer has a Collatz orbit whose parity sequence is
> the mechanical word `b`.**

The drift check: `w_t/t → ρ = log_3 2` gives mean log-step
`−(1−ρ)log 2 + ρ(log 3 − log 2) = −log 2 + ρ log 3 = 0` — the word sits exactly
at the critical density, which is *why* it is the boundary word.  A realizing
orbit would have `v_t = Θ(t)` (linear divergence), consistent with §5 of the
parent document — magnitude gives no contradiction.

**(c) Series form (new).**  Unrolling `x_t ≡ −q_t·3^{−w_t} (mod 2^t)` and using
`q_t = Σ_{k=1}^{w_t} 3^{w_t−k} 2^{α_k}` (`α_k` = position of `k`-th 1-bit)
gives, in `Z_2`,

```
X = − Σ_{k≥1} 2^{α_k} / 3^k .
```

The 1-positions of `b` are the Beatty sequence `α_k = ⌊(k−1)·log_2 3⌋`
(verified: `b`'s ones sit at `0,1,3,4,6,7,9,…`), so

```
X = − Σ_{j≥0} 2^{⌊jα⌋} / 3^{j+1},     α = log_2 3 = 1.5849625007…
  = −(1/3)·Σ_{j≥0} 2^{−{jα}}   (the summand is the rational 2^{⌊jα⌋}/3^j,
                                which equals the real number 2^{−{jα}} ∈ (1/2,1]).
```

These summands are exactly the normalized memory terms `u_t` of §3 of the
parent document; `X = −M_∞` is the **2-adic total memory** — the real series
diverges (`u ~ 0.24` each) while the 2-adic series converges (valuation
`⌊jα⌋ → ∞`).  Verified numerically: `X ≡ x_t (mod 2^t)` at all checkpoints to
length 4000 (`cst_ct_deep_audit.py series`).

## 2. What was computed

`cst_ct_deep_audit.py` runs the exact carry recurrence with gmpy2 (cross-checked
against `cst_boundary_carry.py` at length 300):

| length | density of `c_t` | longest zero run | window density range |
|---|---|---|---|
| 512 (prior audit) | 0.5362 | 13 | — |
| 50 000 | 0.4977 | 15 | [0.479, 0.512] |
| 300 000 | 0.5006 | 19 | [0.479, 0.523] |
| 131 072 (digits saved) | 0.4993 | 18 | — |

At 131 072 digits the sequence is statistically indistinguishable from fair
coin flips: maximal factor complexity through `k = 12`, geometric zero-run
distribution, longest zero run `18 ≈ log2(131072) ≈ 17`.  This is the expected
signature of a *generic* 2-adic integer — exactly what `X ∉ Z_{≥0}` looks like —
but it is evidence, not proof.

`cst_ct_rational.py` performs 2-adic rational reconstruction on `X mod 2^131072`
(full extended-Euclid scan): the minimal-height `p/q` consistent has height
`≈ 2^50521` — astronomically larger than any "nice" constant, and below but near
the random-2-adic expectation `≈ 2^65536`.  No low-height rational exists; `X`
behaves as a genuine 2-adic irrational.  (Again: evidence, not proof —
irrationality of a specific 2-adic is not decidable by finite reconstruction.)

## 3. Equivalent arithmetic form

Set `E_t = 2^t v_t = 3^{w_t} N + q_t` under the hypothesis.  Then

```
E_{t+1} = 3^{b_t} E_t + b_t·2^t,     E_0 = N,
```

and `c_t = 0` for `t ≥ T` is equivalent to the single congruence

```
E_t ≡ b_t·2^t   (mod 2^{t+1})     for all t ≥ T,
```

i.e. `v_2(E_t) ≥ t` with bit `t` equal to `b_t`.  Iterating, `v_t mod 2^m` is
*forced* by the window `b_t…b_{t+m−1}` (the parity-vector bijection
`Z/2^m ≅ {0,1}^m`): the hypothesis determines `v_t` modulo every `2^m`, hence
determines `v_t` as a 2-adic integer — which is consistent because `v_t` is an
ordinary integer.  This is why no finite/local obstruction exists: the system
is always consistent in `Z_2`; the only question is whether the limit `X` is an
ordinary integer.

## 4. Strategies tried and why they do not close

- **Finite forcing factor.**  One might hope a factor `U` of `b` forces a lift
  digit `c = 1` inside every occurrence.  Impossible: `c_s` depends on
  `v_s mod 2`, which depends on `v_T mod 2^{s−T+1}` — unboundedly much state.
  Within any window where parities are *assumed* to match `b`, they match by
  construction (the parity-vector bijection).  The system has no finite
  obstruction; it is a genuinely infinitary 2-adic condition.
- **Growth/magnitude.**  §5 of the parent document: the critical rate is
  self-consistent (`M_t/w_t → 1/(6 log 2)` exactly balances the `+1` feedback).
  Confirmed again: `v_t = A_t(N + M_t)`, `A_t = 3^{ε_t} ∈ [1,3)`, `M_t ~ 0.15 t`,
  so `v_t = Θ(t)` — a slowly divergent orbit, not a contradiction.
- **Modular obstructions (mod 2^k, mod 3, …).**  All automatically consistent:
  `v_t mod 4` is forced by `(b_t, b_{t+1})`, `mod 8` by three bits, etc.; mod 3
  the residues are forced by `b`'s pattern alone.  Everything is determined,
  nothing contradicts.
- **81-run theorem.**  Complementary, not applicable: `b` is coefficient-positive
  *forever* (`3^{w_t} > 2^t` always), so a `b`-orbit never produces a
  first-crossing word at all — it lives entirely in the boundary cylinder that
  the run theorem does not cover.
- **Rationality shortcut.**  If `X` were rational, `c_t` would be eventually
  periodic.  Reconstruction finds no small-height rational; but proving `X`
  irrational is exactly as hard as the lemma (rational non-integer `X` would
  *also* prove the lemma, since its digits are then periodic with infinitely
  many 1s — only `X ∈ Z_{≥0}` kills it).

## 5. Honest status — SUPERSEDED by `CT_NONVANISHING_CLOSURE.md`

The reduction below stood as of this document's writing; the lemma is now
**closed** via Weaver's mechanical-itinerary bound (see the closure
document).  The text is preserved for the record.

The lemma is now a **single explicit statement**:

> `X = −Σ_{j≥0} 2^{⌊j·log_2 3⌋}/3^{j+1} ∈ Z_2` is not a nonnegative integer.

Equivalently: the critical-density Sturmian parity word `b` is not realized by
any positive Collatz orbit — a special case of the 2-adic Collatz /
parity-realizability problem.  A positive-integer `X` would *be* a divergent
Collatz trajectory (parity `b`, linear growth `v_t ~ 0.15–0.45·t`), so the lemma
is a genuine special case of the conjecture, not an easier lemma.  No elementary
proof is currently known; the plausible routes are (i) self-similarity of `b`
(Sturmian ⟹ morphic; the carry system may conjugate to a substitution on `c_t`,
making non-vanishing decidable), or (ii) an Ostrowski-automatic decision
procedure for the parity-realizability predicate.

**Finite evidence (not proof):** `c_t` is coin-flip-random to length 300 000+
(density `→ 1/2`, geometric zero runs, max run `≈ log2 n`); `X` admits no
low-height rational approximation.

## 6. Artifacts

- `cst_ct_deep_audit.py` — exact carry recurrence (gmpy2), bit generator verified
  against `cst_boundary_survivor.py`; `series` mode verifies the closed form.
- `cst_ct_rational.py` — 2-adic rational reconstruction.
- `data/cst-ct-deep-audit.json` — statistics through length 50 000.
- `data/cst-ct-digits-131k.txt` — the first 131 072 lift digits `c_t`.
