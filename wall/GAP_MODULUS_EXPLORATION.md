# Gap-modulus displacement object — exploration results (2026-12-21)

Follow-up exploration of the object introduced in ASTRA_ROUND3_BANKED.md §3.
Verdict: **validated as a faithful reformulation with genuinely new structure,
but the equidistribution wall reappears in the new variable — no leverage found.**
Banked as thorough negative-with-structure. Scripts: `archive/scratch/gapmod_*.py`.

## The object (all algebra verified exactly)

`P(w) = Σ_{l=1}^q 2^{t_l} 3^{q-l}` (t_l = position of l-th odd step), `Δ_k = 2^k − 3^q`.

  - `P(w) = Δ_k·n + 2^k·d` exactly (eq 23, verified on real orbits).
  - `D(w) := [2^{−k}P(w)]_{Δ_k}` satisfies `d ≡ D(w) (mod Δ_k)` (eq 24, verified).
  - CRT unification: since `2^{−k} ≡ 3^{−q} (mod Δ_k)`, `D(w) ≡ S(w) = Σ 2^{t_l}3^{−l}`
    — the displacement residue mod Δ and the realizer residue mod 2^k are TWO FACES
    of the SAME integer combination S(w). gcd(2^k, Δ) = 1, so S(w) mod 2^k·Δ
    is a single CRT object encoding both constraints. This is a clean structural
    fact, new to the program.
  - Rotation orbit: `D(ρw) ≡ (3^b/2)D(w) (mod Δ_k)`, verified 206/206 random words.
    At coprime records, first-crossing words = canonical rotations, one per necklace
    (this is exactly why their count is the rational Catalan number C(k,q)/k).
  - Danger is ONE-SIDED at scale: when `|d| < Δ` (true for large k since `d = O(k)`
    in the danger case), non-descent ⟺ `D(w) ∈ [0, ck)` exactly. Small negative
    displacements (near-miss descenders like seed 27, d = −4 at k=59) sit near the
    TOP of the ring, `D ≈ Δ − |d|` — the two sides are cleanly separated.

## Empirical findings (k=27 exhaustive, 312455 words; all lengths ≤ 20)

  - `D/Δ` equidistributed in bulk, KS-consistent (deviation 0.001 vs noise floor 0.0018).
  - Normalized minimum `minD/(Δ/M)` fluctuates around 1 (range 0.25–2.46 over
    lengths 5–27) — consistent with a Poisson random extremum, NO systematic
    avoidance or enhancement of the small end.
  - At k=27: min D = 40 vs danger window [0,27] — the extremum is within striking
    distance of the window at small lengths, consistent with small-scale danger
    being statistically possible-but-absent (verified range).
  - Rotation orbits spread the ring (avg min/max position 0.05/0.95), so SOME
    rotation of almost every necklace is small — but danger constrains the
    CANONICAL rotation, whose rank within its orbit is typical (mean rank 12.85
    vs uniform 13.0).
  - Curiosity (unexplained, probably orbit-combinatorics artifact): the canonical
    rotation is the orbit minimum in 6.85% of necklaces vs naive 1/k = 3.7%.
    The naive baseline is wrong for multiplicatively-linked orbit points; not
    pursued further since absolute bulk uniformity is exact regardless.

## Honest conclusion

The reformulation is faithful and structurally richer than the original — the
CRT unification and the rotation orbit are real new objects, and the modulus
`Δ_k` correctly encodes the resonance (small exactly at convergent lengths).
But measured behavior is equidistributed-random in the new variable too:
the wall reappears as the same extreme-value problem. Nothing here contradicts
the hardness certificate (even `f(k) = loglogloglog` exclusion would settle
divergence). The object remains the best-defined wall target the program has;
what is missing is any mechanism constraining the small end — the same missing
ingredient as before, now in cleaner packaging.
