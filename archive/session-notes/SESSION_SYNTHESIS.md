# SESSION SYNTHESIS — the noise-tether campaign (final state)

## Arc of the campaign

1. meander death mechanism localized: death = floor-grazing (E=1, rising, bit 0)
2. champions avoid floor 88-98% of lifespan — survival is floor-AVOIDANCE
3. noise decomposition T^t(m) = rho_t m + n_t — exact; noise = zero-orbit
4. TETHER: orbit values at floor confined to [m, ~4.5m]; noise-at-floor O(1)
5. Baker/Stewart/ensemble/GREM routes all folded in or rigorously closed
6. LOCKING: noise-at-floor quasi-periodic mean 1.585(1-{t gamma})+1.0, tight
7. EXACT IDENTITY: noise = phase * sum_{s odd} 2^{-alpha X_s} — exponential
   functional of negative meander height; deviation identity delta = alpha(X-c)+1
8. deviation-arch: noise dominated by initial bits forever (criticality);
   mid-orbit descent self-suppresses — mechanism fully explained
9. WIDTH proof skeleton: renewal lemmas A-D mapped to C8/SL-E machinery
10. Lemma B proved completely (bulk transparency); Lemma C assembled;
    Lemma D measured (super-geometric tails) + reduced to one uniform estimate
11. return-factor subtlety found: boundary-hovering vs bulk-escape — the
    rigorous proof needs quasi-stationary renewal, but first-epoch dominance
    may simplify it

## The wall — final form, smallest ever

    divergence  ==>  noise-at-floor growth along orbit < floor-contact rate
                 <==  width theorem (measure) + quantifier transfer

    width theorem  <==  Lemma D uniform renewal estimate [ONE analytic gap]
    quantifier transfer  ==  measure-to-pointwise [THE irreducible residue]

## Documents

- NOISE_TETHER_REDUCTION.md  — exact reduction chain sections 1-14
- WIDTH_PROOF_SKELETON.md    — proof architecture + all numerical evidence
- WIDTH_LEMMA_ASSEMBLY.md    — rigorous lemma status, citation mapping
- MEANDER_DEATH_MECHANISM.md — mechanism results A-K
- COLLATZ_MASTER.md          — index of everything

## Next concrete steps (priority order)

1. FIRST-EPOCH uniform estimate: exploit that later epochs compound faster;
   only the first boundary return needs a uniform bound — finite-horizon
   object, possibly tractable directly with Denisov-Wachtel asymptotics.
2. Lemma B/C writeup completion (mechanical).
3. The quantifier-transfer counting comparison: noise-rareness vs cone count
   exponent beta — the arithmetic-free form of the final wall.
