# Exact enumeration of first-crossing and pinned cone words at record lengths

**Status: theorem with proof, numerically verified to machine precision at all
record lengths tested (k ≤ 569). Originated in the GPT-6.3 Astra round-3 review
(`ASTRA_ROUND3_BANKED.md` §1); proofs written out and verified here. This is a
rigorous exact result — no Diophantine input beyond the finite record condition.**

Notation: `γ = log_3 2 = ln2/ln3 = 0.6309297535…` (irrational). Parity words are
binary words length k; `W_j` = number of ones among the first j positions.
Crossing at step j means `3^{W_j} < 2^j`, i.e. `W_j < jγ`. A word is
**first-crossing at length k** if it does not cross at any step `j < k` but
does cross at step k. A word is a **cone word of length k** if it does not
cross at any step `j ≤ k`.

---

## Theorem 1 (lower records)

Let `k` be a **strict lower fractional-part record** of γ:

    {kγ} < {jγ}   for all 1 ≤ j < k,

and put `q = ⌊kγ⌋`, `θ = {kγ}`. Then:

  (a) `⌊jq/k⌋ = ⌊jγ⌋` for all `1 ≤ j ≤ k−1` — the irrational lattice boundary
      coincides EXACTLY with the rational boundary of slope q/k throughout the
      interior.
  (b) `gcd(q,k) = 1`.
  (c) Every first-crossing word of length k has exactly q ones.
  (d) The first-crossing words of length k are precisely the strict rational
      excursions of slope q/k — exactly one rotation per cyclic necklace.
  (e) **The number of first-crossing words of length k is exactly**

          |E_k| = (1/k)·C(k, q).

### Proof

(a) Write `γ = q/k + θ/k` (since `kγ = q + θ`). For `1 ≤ j ≤ k−1`:

    jq/k = jγ − jθ/k,   with  0 < jθ/k < θ < {jγ},

the last inequality being the record property. Writing `jγ = m + f` with
`f = {jγ}`, we have `jq/k = m + (f − jθ/k)` with `f − jθ/k ∈ (0,1)` (strictly,
since everything is irrational). Hence `⌊jq/k⌋ = m = ⌊jγ⌋`. ∎

(b) Suppose `d = gcd(q,k) > 1` and put `k' = k/d`, `q' = q/d`. Then

    k'γ = kγ/d = (q + θ)/d = q' + θ/d,

and since `0 < θ/d < 1` the fractional part is `{k'γ} = θ/d < θ = {kγ}`.
But `k' < k`, contradicting the strict record property. Hence `d = 1`. ∎

(c) Since `1 < k` the record property at `j = 1` gives `θ < {γ} = γ`. Then

    (k−1)γ = q + θ − γ ∈ (q−1, q),

so `⌈(k−1)γ⌉ = q`. Non-crossing at step `k−1` forces `W_{k−1} ≥ (k−1)γ`, and
since `W` is integral `W_{k−1} ≥ ⌈(k−1)γ⌉ = q`. Crossing at step k means
`W_k < kγ = q + θ`, so `W_k ≤ q`. Since `W_k ≥ W_{k−1} ≥ q`, conclude `W_k = q`. ∎

(d) Define the centered walk `Y_j = W_j − jq/k`. Interior non-crossing at step j
means `W_j ≥ ⌈jγ⌉`. Because gcd(q,k)=1, `jq/k` is never integral for
`1 ≤ j ≤ k−1`, so `W_j > jq/k ⟺ W_j ≥ ⌊jq/k⌋+1 = ⌈jq/k⌉`; and by (a)
`⌈jq/k⌉ = ⌈jγ⌉` throughout the interior. Hence interior non-crossing is EXACTLY
the strict rational excursion condition `Y_j > 0` for `1 ≤ j ≤ k−1` (with
`Y_k = 0`). By the rational cycle lemma (Raney/Dvoretzky–Motzkin generalized to
rational slope; valid because gcd(q,k)=1), each cyclic necklace of a `(q,k)`-
composition word contains exactly one rotation satisfying this strict interior
positivity. The first-crossing words satisfy it, hence they are the excursion
rotations; conversely every excursion rotation is interior-non-crossing and has
`W_k = q < kγ`, hence is first-crossing at k. The correspondence is bijective. ∎

(e) Since gcd(q,k)=1 no necklace has a nontrivial period, so every necklace has
exactly k distinct rotations and the number of necklaces of `(q,k)`-words is
`(1/k)C(k,q)`. By (d) this is exactly `|E_k|`. ∎

## Theorem 2 (upper records — pinned cone words)

Let `k` be a **strict upper fractional-part record**: `{kγ} > {jγ}` for all
`1 ≤ j < k`, and put `q = ⌈kγ⌉`. Then the number of cone words of length k
pinned at the minimal endpoint `W_k = q` is exactly

    (1/k)·C(k, q).

Proof: dual to Theorem 1. Writing `γ = q/k − θ'/k` with `θ' = 1 − {kγ}`, the
ceil identity `⌈jq/k⌉ = ⌈jγ⌉` for `1 ≤ j ≤ k−1` follows from the upper-record
property `1−{jγ} > 1−{kγ}`; coprimality follows identically; the pinning is
minimal since cone requires `W_k ≥ kγ` i.e. `W_k ≥ ⌈kγ⌉ = q`; the same cycle
lemma applies. ∎ (Numerically verified exactly at k = 3,11,19,84,569 with exact
integer arithmetic — `ASTRA_ROUND3_BANKED.md` §1.)

## Theorem 3 (effective expansion, no Diophantine input)

For fixed `p ∈ (0,1)`, integers k, and bounded real s with `kp+s ∈ ℤ`, writing
`v = p(1−p)`, `H(p) = −p ln p − (1−p) ln(1−p)`:

    (1/k)C(k,kp+s) = e^{kH(p)}/(√(2πv)·k^{3/2}) · ((1−p)/p)^s
                     · [1 + C1(p,s)/k + O_p(k^{−2})],

    C1(p,s) = −(s² + (1−2p)s)/(2v) + (1 − v^{−1})/12,

with remainder uniform in bounded s. (Uniform Stirling expansion of the three
factorials, Taylor-expanded at `p`; numerically verified, residuals decaying
like `k^{−2}` — `certificate/verify_astra_part2.py`.) At convergent record lengths
`s ∈ {−θ, 1−θ}` is `O(1/k)` so the twist factor is `1 + O(1/k)` and the
expansion is completely effective. **No irrationality-measure input anywhere.**

---

## Numerical verification log

  - Floor identity (a): verified exactly, all lower records k ≤ 485. ✓
  - gcd(q,k) = 1: all lower records k ≤ 485. ✓
  - `|E_k| = (1/k)C(k,q)`: exact match at k = 5,8,27,46,65,149 (including the
    33-digit value at k=149); FAILS at non-record lengths — the record condition
    is necessary. ✓ Note k=46 yields 38,036,848,410, exactly the Track-B
    layer-28 scan count: the scan layers ARE these numbers, an independent
    cross-validation of both.
  - Pinned count at upper records: exact match k = 3,11,19,84,569 (exact integer
    arithmetic, zero ceil-identity violations). ✓
  - Stirling C1: residuals consistent with O(k^{−2}), shrinking in k. ✓
  - Odd-count squeeze (c): at k=27 all 312455 first-crossing words have exactly
    W_k = 17. ✓

Scripts: `certificate/verify_astra_round3.py`, `verify_astra_part2.py`,
`verify_astra_exact.py`.

## Significance and honest scope

  - The certificate's combinatorial objects at record lengths are exact
    rational-slope meander counts with finite singularity structure — the
    Diophantine arithmetic term is a boundary-approximation artifact, absent
    at records. What remains open for the certificate is k-UNIFORM control of
    the meander asymptotics and the (position-dependent) twist — see
    `ASTRA_ROUND3_BANKED.md` §2. This theorem is the exact anchor.
  - The exact counts also give the Track-B scan layer sizes in closed form at
    convergent lengths — a rigorous crosscheck, though the scan content
    (per-class descent) remains the non-enumerative part.
  - Scope: model-side / enumerative content. This does not bear on the
    pointwise wall (`m_N → ∞`) directly.
