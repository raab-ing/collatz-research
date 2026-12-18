# Champion (small-realizer) words are random-like, NOT structured (2026-12-19)
## Kills the structure-synthesis crack mechanism; confirms crack = pure equidistribution.

### Test
Measured parity words of record-survivor (smallest-realizer / champion) seeds vs controls.
- Linear complexity L/n (Berlekamp-Massey): champions 0.50-0.515, random control 0.500.
- Sturmian balance defect: champions 9-23, mechanical slope-gamma word balance = 1.

Seeds: 898696369947, 122354060455, 270271, 1126015, 27, 703, 10087 — ALL random-like.

### Why this matters (the crack logic)
Weaver's theorem (A15) excludes small realizers for STURMIAN/critical words because they
are collision-free/balanced. The hope was that the actual smallest realizers (min_r records)
might also be structured/near-periodic/near-Sturmian, so that Weaver-type or periodic-type
obstructions extend to them. THIS TEST REFUTES THAT: the dangerous small-realizer words are
maximally UN-structured (random-like, highly unbalanced). They are exactly the words Weaver's
machinery CANNOT reach, and exactly the words the periodic obstruction cannot reach.

### Consequence
There is NO structural shortcut in the min_r problem. The least realizer is small because of
pseudo-random equidistribution statistics of the cone-realizer set, not because of any
algebraic/combinatorial structure in the realizing word. Hence:
  - min_r(N) > N^{mu+1} is EQUIVALENT to a genuine equidistribution/small-residue theorem
    for the 2-adic realizer set { -sum 2^{o_k} 3^{-k} mod 2^N : w cone word }.
  - This is the hardest version of the wall: no compression, no periodicity, no balance to exploit.
  - Positive framing: random-like objects SHOULD equidistribute, so the truth of min_r >> poly
    is reinforced; but proof requires controlling the distribution, the longstanding open core.

### Net assessment
Confirms the crack is a pure equidistribution problem (x2x3 / inhomogeneous Diophantine
territory). Structural attacks (periodic, Sturmian, compressibility, abc) are all exhausted
or inapplicable. The only remaining genuine angles are (a) analytic equidistribution and
(b) the harmonic-mass track B4 (the only track claiming full equivalence to Collatz).
