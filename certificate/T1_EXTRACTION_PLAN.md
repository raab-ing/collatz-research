# T1 extraction plan — effective constants for the pinned LLT (2026-12-21)

The critical-path task. What exactly must be extracted, in dependency order,
to make Tarasov Thm 1 (arXiv:2610.33612) effective for the centered Bernoulli
family. Verified structure facts are in ASTRA_ROUND4_BANKED.md / TARASOV_HIT.md.

## The dependency chain (from reading the proofs)

1. Petrov [26, Chapter VII] local limit expansion — the free kernel expansion
   with explicit-order remainder. Constants are classical-effective in
   principle (moments + characteristic function structure); for lattice
   Bernoulli-type laws everything is explicit. EXTRACTION: moderate.
2. Doney [13] first-passage tail bounds incl. eq (46): P(tau_y > m) <= C y/sqrt(m)
   uniformly in the needed regime. EXTRACTION: moderate; alternative —
   derive directly for the Bernoulli case via the renewal bounds of round 4
   (the epsilon^2 overshoot argument is elementary and fully effective).
3. The uniform pinned envelope P(x+S_n=y, tau>n) <= C xy n^{-3/2}
   (Tarasov eq 17, from [13] Cor 12 + eq 16). NOTE: this is LINEAR in each
   endpoint — better than GPT's crude (1+x)^2(1+y)^2. EXTRACTION: follows 2.
4. The H-class generating-function machinery of [10] (Definition 3.1 class,
   the binomial coefficient expansion with the explicit beta constants) —
   algebraic/explicit, low extraction cost.
5. Denisov-Tarasov-Wachtel [10] Theorem 1.5 — the walk-started-at-zero
   expansion — the deepest input. Its proof rests on the same Petrov chain.
   EXTRACTION: the heavy item.
6. Proposition 3.2 (resolvent expansion coefficient bounds |u_i| <= C y x^i)
   and Proposition 3.3 (remainder) — assembly of the above.

## What the certificate actually needs (weakening that matters)

NOT sharp constants — merely EXPLICIT ones. The certificate tail has margin
~188x (slack 0.049 vs tail 2.6e-4) at the measured exponent; even crude
effective constants are acceptable if they are finite and explicit. This is
the single biggest softening: extraction can use crude-but-explicit bounds
at every step (no optimization, no careful tracking of small losses).

## Alternative shortcut worth evaluating first

Because only the RATE with explicit constant is consumed (not the coefficients),
it may be cheaper to prove the needed second-order remainder directly for the
Bernoulli family via round-4's Wiener-Hopf route: the marked-kernel identity
(once the strict/weak conventions are pinned — see certificate/verify_marked3.py
status) + renewal expansion to second order. The renewal measures for
skip-free-descending are exactly linear (V-(x)=x+1 verified) and the ascending
side is a finite-state renewal chain in the overshoot — both effective to all
orders. This avoids importing the entire Petrov-H-class chain at the cost of
reproving the expansion structure. DECISION NEEDED: import Tarasov chain
(safe, long) vs direct Bernoulli renewal expansion (shorter, more self-contained,
but re-does the expansion proof). Recommend scoping the direct route first —
the renewal objects are already numerically validated in this repo.

## Remaining pieces outside T1
  T2 uniformity in p on compact sets: bounded verification, moments explicit.
  T3 record-locking rigorous coupling: finite boundary agreement (Lemma BC) +
     elementary displacement/Lipschitz bounds (GPT round-4 section 4).
  T4 twist insertion bounds: Duhamel expansion with Layer-1 kernel controls;
     structure verified numerically (certificate/verify_twist.py).

## Direct-route validation log (2026-12-21, same day)

  D1-descending: CLOSED in form. Exact Dwass-type hitting distribution verified
  numerically to ratio 1.0000 at all accessible times: for the skip-free-downward
  walk, P(first hit -1 at n) = (1/n) P(S_n = -1) — exact cycle-lemma structure,
  same backbone as EXACT_RECORD_ENUMERATION.md. The free kernel P(S_n = -1) has
  the effective Petrov expansion — so the descending renewal times are effective
  to all orders. Successive descending epochs are i.i.d. (depths exactly 1).
  D1-ascending: overshoot chain finite-state (overshoot in {0,...,jump-1}) —
  matrix-geometric exact eigen-expansion available in principle (not yet built).
  D2: Petrov free-kernel expansion — the irreducible external input, classical.
  D3: assembly mechanism understood (V± times free kernel + renewal-tail
  correction integrals producing integer powers).

## D2 COLLAPSES for two-point laws (2026-12-21, key simplification)

The increment law is two-point, so the free kernel is EXACTLY binomial:
P(S_n = v) = C(n, (n+v)/span) p^a (1-p)^{n-a}. The entire Edgeworth layer is
therefore explicit Stirling expansion with Robbins-type effective remainder —
NO Petrov characteristic-function analysis needed at all. Verified numerically:
binomial/Gaussian ratio converges with clean 1/n corrections. The derivation is
one sitting of careful algebra (expand log C(n,an+b) by Stirling, exponentiate
the correction series term by term — every constant explicit). This removes
the only external input from the direct route: it is now fully self-contained.

REMAINING direct-route work, final form:
  D1-ascending: overshoot chain — VERIFIED finite-state (strict ascending
    ladder increments only in {1,2}, certificate/ascending_chain.py). Matrix-
    geometric exact expansion to be written out.
  D2: Stirling algebra (above) — no external input.
  D3: convolution assembly + cancellation — the one real analytic crux,
    now isolated in QUESTION_ROUND5.md Q1a.
