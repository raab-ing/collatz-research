# Meander Structure — record-word anatomy and the exponent-walk reformulation

Empirical study of the least realizers `m(L) = min{n : E(n) ≥ L}` (firsthit table,
`e_scan3` scanner, `chim_verify/`). All statements below are verified computationally
on the record set; proofs marked where elementary.

## 1. Record data

Distinct record-holders `n` (each sets `firsthit[L]` for a range of `L`), `n ≤ 2×10⁹`:

| n | E(n) | log₂n | leading 1-run a | v₂(n+1) |
|---|------|-------|------|------|
| 27 | 58 | 4.75 | 2 | 2 |
| 703 | 80 | 9.46 | 6 | 6 |
| 10087 | 104 | 13.30 | 3 | 3 |
| 35655 | 134 | 15.12 | 3 | 3 |
| 270271 | 163 | 18.04 | 6 | 6 |
| 362343 | 164 | 18.47 | 3 | 3 |
| 381727 | 172 | 18.54 | 5 | 5 |
| 626331 | 175 | 19.26 | 2 | 2 |
| 1027431 | 182 | 19.97 | 3 | 3 |
| 1126015 | 223 | 20.10 | 7 | 7 |
| 8088063 | 245 | 22.95 | 9 | 9 |
| 13421671 | 286 | 23.68 | 3 | 3 |
| 20638335 | 291 | 24.63 | 7 | 7 |
| 26716671 | 297 | 24.67 | 9 | 9 |
| 56924955 | 307 | 25.76 | 2 | 2 |
| 63728127 | 375 | 25.93 | 9 | 9 |
| 217740015 | 394 | 27.70 | 4 | 4 |
| 1200991791 | 397 | 30.16 | 4 | 4 |
| 1827397567 | 432 | 30.77 | 6 | 6 |

Fit: `log₂ m(L) ≈ 1.4·√L` remains stable (L=432: predicted ~29, actual 30.8).

## 2. Structural facts (verified)

**F1. Leading 1-run = v₂(n+1).** The first `a` parity bits of `n`'s orbit are all
odd-steps ⟺ `n ≡ −1 (mod 2^a)`, and the maximal such run is exactly `v₂(n+1)`.
Elementary: `T(2^a m − 1) = 3·2^{a−1}m − 1 ≡ −1 (mod 2^{a−1})`, induction on `a`.
Cost: forces `n ≥ 2^a − 1` — a bubble of length `a` buys `a` meander bits at
realizer cost `2^a` (linear exchange, exponentially expensive per bit —
records keep `a ≤ 9`).

**F2. Bubble recursion (exact).** If `w = 1^a·u` is a parity word and
`n = 2^a·m − 1`, then `T^a(n) = 3^a·m − 1` and the tail `u` is the parity
word of `3^a·m − 1`. Verified 6/6 on records. Note `3^a m − 1` is even
(`m` odd) — the skeleton is a *tail*, not itself an expanding word.

**F3. Density pinned at critical.** Record words have odd-density
`s_L/L ≈ 0.6319–0.6330` vs critical `ρ = log₃2 ≈ 0.630930`; skeleton (after
stripping `1^a`) density ≈ 0.618–0.630. Min meander margin
`min_i (s_i − iρ) ∈ [0.04, 0.37]` — the walk repeatedly nearly contracts.

**F4. NOT mechanical/Sturmian.** Skeletons vs best mechanical word of slope
≈ρ: Hamming mismatch 32–42% (≈ random for density-0.63 words). The records
are genuine one-sided meander survivors, not balanced mechanical words.

## 3. Exponent-word reformulation

Parity word `1 0^{a₁−1} 1 0^{a₂−1} …` bijects to exponent word
`(a₁, a₂, …)` where `a_j = v₂(3·U^{j−1}(n)+1) ≥ 1` under the accelerated
odd-map `U`. `L = Σa_j` (T-length), `u ≈ L/1.585` U-steps.

**Expanding ⟺ exponent walk below θ-line:** at U-step boundaries the
condition `3^{s_i} > 2^i` becomes `S_j = Σ_{k≤j} a_k < j·θ`, `θ = log₂3 ≈
1.5849625`. Verified: record walks achieve `max_j S_j/(jθ) ∈ [0.989, 0.9998]`,
increasing toward 1 — the records are the deepest large-deviation survivors
of the exponent walk with step law `P(a=k) = 2^{−k}` (mean 2 > θ, so typical
orbits cross above θ = contract; survivors stay below = grow).

This is the *same* killed-walk object as the certificate track, in the
variable where slope `θ = log₂3` is critical — the regime of rStation
paper 139 (balanced words, slopes `α ≤ θ − 1.3·10⁻¹¹` proved minimal;
one-sided family `U` covers non-balanced words with two rules).

## 4. Consequences for the m(L) lemma

- Sufficient condition (MEANDER_BOUND.md): `m(L) ≥ 2^{C(log L)²}` for the
  Baker-constant `C` — quasi-polynomial, vastly weaker than empirical
  `2^{1.4√L}`.
- The realizer `r_w ≡ −K_L·3^{−s_L} (mod 2^L)` small ⟺ the {2,3}-sum
  `K_L + r·3^{s_L} = q·2^L` has a solution with `r < 2^{C(log L)²}` —
  exponential Diophantine, same wall as Conjecture B / B2.
- Bubble decomposition reduces the problem to skeleton words (density
  ≈ρ, no long initial 1-run) — the "hard core" is a near-critical
  one-sided meander of length `L−a`.

## 5. Open sub-questions (ordered by leverage)

1. Does any rStation/Weaver/de Jesús result bound least realizers of
   *one-sided subcritical* exponent words (walk below θ, not balanced)?
   (literature subagent running)
2. Is `m(L)` achieved by a self-similar word family (optimal bubble/skeleton
   tradeoff)? The `a ≤ 9` bound on records suggests bubbles saturate early.
3. Can the exponent-walk survival count `~λ^u` be made effective enough to
   bound the *minimum* realizer via residue equidistribution?
4. Weaver-style drift bound in the subcritical regime — his Thm 1 gives
   `2^{N/2}` for exact Sturmian-β; does the method survive one-sided
   constraints?

=====================================================================
## ADDENDUM — residue distribution of realizers (2026-12-16, residue_dist.c / tail_dist2.c)
=====================================================================

Enumerated ALL expanding words length L ≤ 32 (up to 41.3M words at L=32),
computed every least realizer r_w = (−K_L·3^{−s_L}) mod 2^L exactly.

**Finding R1 (bulk uniformity).** The residue CDF is uniform-density to
4 decimals for all thresholds above ~2^{L/2}: #{r_w < 2^t} =
cnt·2^{t−L}·(1 ± 0.001) for t ≥ 17 at L=32. Mean log2 r = L − 1/ln2
exactly (log-of-uniform). NO smooth depletion of the lower tail.

**Finding R2 (record floor).** The minimum is set by a sparse set of
record realizers, not by bulk statistics: at L=32, min r = 27 with only
~10 words below 2^10. The count function transitions from "few records"
to "perfect uniform density" around t ≈ 15–20 — the transition scale is
set by the record hierarchy, not by 2^L/E_L.

**Finding R3 (crossover).** Record-floor law log2 m(L) ≈ 1.53√L crosses
the uniform-minimum prediction log2 ≈ 0.0501·L at L ≈ 930. For L < 930
the observed minimum EXCEEDS the uniform prediction (depletion ~2^{11}
at L=549); for L > 930 even perfectly uniform residues would yield
m(L) ≥ 2^{ω(log²L)} automatically. Either continuation of the √L law
or a transition to the uniform 2^{0.05L} law satisfies the required
Meander Realizer Lemma — the lemma fails ONLY if residues become
pathologically concentrated near 0, which R1 rules out at L ≤ 32.

**Implication.** The realizer problem is NOT a bulk-distribution
problem. It is exactly: bound the extreme lower tail = show no small
orbit sustains a meander = a large-deviation statement about the
orbit's own parity/exponent sequence. Bulk equidistribution (R1) is
evidence the mechanism is orbit-rigidity, not word combinatorics.

=====================================================================
## ADDENDUM 2 — bubble recursion into defective words (verified)
=====================================================================

Every expanding word starts "11" (thr[2]=2 forces s_2≥2), so leading
1-run a ≥ 2 always. For w = 1^a·(rest), n = 2^a m − 1 (m odd), and
T^a(n) = 3^a m − 1 = 2·vp with

    vp = (3^a m − 1)/2 ≈ n·(3/2)^a / 2      [LARGER than n for a ≥ 2]
    n  ≈ 2·(2/3)^a · vp.

The parity tail u = w[a+1..] satisfies a RELAXED expanding condition:
with s'_j = odd-count in u-prefix j, expanding at position a+j reads
3^{a+s'_j} ≥ 2^{a+j} ⟺ 3^{s'_j} ≥ 2^j·(2/3)^a, i.e. density deficit
δ_a = a·log_3(3/2) ≈ 0.369a below critical ρ. And u = 0·u' where u' is
the parity word of vp — so u' (length L−a−1) is realized by vp and is
"expanding up to constant deficit δ_a".

Verified 12/12 records: tailmatch 100%, vp/n = (3/2)^a/2 to 3 digits.

**Hierarchy.** Define m_δ(L) = least realizer of a length-L word whose
prefix odd-counts satisfy s_i ≥ iρ − δ (δ-defective expanding). Then

    m(L) = m_0(L) ≥ min_a  2(2/3)^a · m_{δ_a}(L − a − 1),   a ≥ 2.

The class {m_δ} is closed under the recursion (deficit adds). A uniform
lower bound m_δ(L) ≥ 2^{g(L,δ)} with g growing in L for FIXED δ-range
would close the lemma — but δ_a grows with a, so the recursion trades
length for deficit. Whether the hierarchy yields a bound depends on
controlling m_δ at large δ — open. This is the sharpest structural
recursion found; it converts the pointwise problem into a 2-parameter
(recursion on length × deficit) problem.
