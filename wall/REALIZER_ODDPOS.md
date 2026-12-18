# Realizer formula (odd-positions form) — verified

For a parity word `w = (p_0,...,p_{N-1})` of length `N`, the **realizer**
`r_w` is the unique residue `mod 2^N` whose Collatz orbit has those parities
(the "seed residue" / least representative of the class). Derived and
verified computationally this session.

## Derivation

Write the accelerated orbit `2^t n_t = 3^{W_t} n + B_t` with
`W_t = sum_{s<t} p_s`. Unrolling `A_t = 2^t n_t = 3^{p_{t-1}} A_{t-1} + 2^{t-1} p_{t-1}`
gives, at `t = N`,

    2^N n_N = 3^{W_N} n + sum_{s<N} 2^s p_s 3^{W_N - W_{s+1}}.

Reducing mod `2^N` kills `2^N n_N`; since `3` is a unit mod `2^N`,

    n ≡ - sum_{s<N} p_s 2^s 3^{-W_{s+1}}   (mod 2^N).

Only odd steps contribute (`p_s = 0` terms vanish). If `o_k` denotes the
position of the `k`-th odd parity, then `W_{o_k+1} = k`, giving the clean form

    **r_w ≡ - sum_{k=1}^{W_N} 2^{o_k} · 3^{-k}   (mod 2^N)**

where `o_k in [k-1, ~k/gamma]` are the odd positions (`gamma = log_3 2`).

## Verification

- All `2^1+...+2^6 = 126` words of length `<= 6`: formula reproduces the
  orbit's actual parity word exactly (0 failures).
- All `2114` cone residues `S_16`: `realizer(parity_word(n)) == n`.

## Why it matters / what it does NOT give

- `r_w mod 2^k` depends only on the first `k` parities (terms with `o_k >= k`
  vanish mod `2^k`), consistent with the prefix-fixing property.
- For cone words the odd positions are forced dense (`o_k ~ k·log_2 3`), so
  each summand `2^{o_k} 3^{-k}` is `O(1)` in real size — a heuristic for why
  realizers cluster below the uniform prediction `2^{0.09 N}`.
- **But** `log r_w` is empirically decorrelated from every meander statistic
  (area, max height, `W_N`; correlations ~0.02). The small-realizer bias is
  real yet not explained by cone geometry — it is an arithmetic property of
  the weighted `2`-adic sum.
- `min_r(N) > B` ⟺ no cone word has `sum_k 2^{o_k} 3^{-k} ≡ -[1,B] (mod 2^N)`,
  i.e. no cone word makes the `2`-adic series `S(w)` land `2`-adically close
  to a small positive integer. This is an inhomogeneous `2`-adic Diophantine
  approximation / small-residue problem — the same least-realizer wall,
  now in its sharpest `Z_2` form. It connects to the `x2x3` / Furstenberg and
  `S`-unit territory the sibling program already exploits (and is stuck on).

Script: `realizer_formula.py` (this session's check, inline).

## Hierarchical bit determination (verified)

Since `o_k` is strictly increasing, the terms with `o_k < M` are exactly
`k < j` where `j = #{k : o_k < M}`. Hence for **every** `j`,

    r_w ≡ -sum_{k<j} 2^{o_k} 3^{-k}  (mod 2^{o_j+1})        (verified: 500/500)

is determined by the first `j-1` odd positions alone — the low `o_j+1`
bits of `r_w` are fixed before the `j`-th odd is even placed. This gives
a valid branch-and-bound rule for `min_r > B`: once `o_j > log2 B`, if
the determined residue `d = r_w mod 2^{o_j+1}` satisfies `d >= B` then
`r_w >= B` for **every** extension (later odds have valuation `>= o_{j+1}`
and cannot change `d`), so the whole subtree prunes.

**Feasibility (negative).** Strong pruning needs `2^{o_j} >> B`, i.e.
`j ~ log2(B)/1.585` odd positions — by which point the cone-prefix tree
already has `~lambda^{1.585 j}` nodes (`~10^{14}` for `B = 10^{11}`), and
the early pruning factor is only `B/2^{o_j} ~ O(1)`. The rule is correct
but does not beat the forward seed scan (`fast_minr_scan`), which remains
the efficient route to records. Kept for completeness — it is the
sharpest form of the "realizer bits are determined progressively" fact.
