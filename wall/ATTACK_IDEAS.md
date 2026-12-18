# Attack ideas on the least-realizer wall — log & verdicts

Four candidate routes to get over/through the `min_r` wall, generated after the
quantitative sharpening in `TAU_CHI_REDUCTION.md` (near-resonant separation).
Each gets a verdict: **PROVED**, **REFUTED/dead-end**, or **OPEN** with the
blocking gap. Attacked 2026-12-19 after literature/GitHub scouring.

## Prior-art scouring result (2026-12-19) — a whole program exists

The least-realizer/coefficient-crossing problem has an active 2026 research
community. Key sources, none of which closes the gap:

- **Rozier–Terracol, "Paradoxical behavior in Collatz sequences"** (arXiv:2502.00948,
  Disc. Math. 349 (2026) 115167). Paradoxical = crossing-non-descent (my B2).
  Rigorous: Cor 4.3 ones-ratio window `log2/log(3+h⁻¹) ≤ q/j < log2/log3` (h =
  harmonic mean of odd terms); Cor 4.4 harmonic-mean bound ⟹ finitely many
  paradoxical sequences per fixed length. They derive the SAME Rhin linear-form
  bound `0 < jlog2−qlog3 < (q/3)e^{−j/(αβ)}` and get finiteness only
  *conditionally* on a polylog delay conjecture. Conjecture 6.1: no paradoxical
  first term > 4614.
- **De Jesús, "Realizer Bounds and Repetition Constraints at the First
  Coefficient Crossing"** (hexagonmath 2611.00459). Every eligible realizer
  descends when the first-crossing word has ≤81 maximal odd runs; counterexample
  needs ≥82 runs, 10,439,860,591 steps (the index-21 convergent of log₂3).
  Repetition: initial square UU in a failing word has |U|<35 log₂k. **States
  plainly: the open inequality is exactly the least-realizer/threshold comparison.**
- **Houze, "Sharp Exit Bounds for the Critical Sturmian Parity Word"** (SSRN
  7671945, LEAN-VERIFIED). For the upper mechanical/Sturmian word `e` of slope
  log₃2 (the unique infinite parity seq keeping coefficient C_j∈[1,3]): every
  integer n≥2 exits the corridor within ⌊log₂(n²)⌋+1 steps ⟺ the 2-adic realizer
  ξ of e satisfies **|n−ξ|₂ ≥ n⁻²** (effective, exponent 2). Uses factor-complexity
  pigeonhole; [1,3] is exactly critical (growth rate log₃(3/3)=0), exponential for
  K>3. Caveat: corridor [1,3] ≠ the cone [1,∞); "none of the results bears
  directly on the convergence of Collatz orbits."
- **De Jesús, "Irrationality Exponents and Transcendence of the 3x+1 Conjugacy
  Map on Sturmian Words"** (hexagonmath 2611.00108, Lean exists). Classifies the
  2-adic irrationality exponent μ₂(Φ(c_γ)) of mechanical-word realizers via
  López–Stoll determinants; finite ⟺ γ bounded partial quotients. At critical
  slope γ=log₃2, A(γ)=max(1,γlog₂3)=1 exactly. Plus: Allikvere (transcendence),
  Bondurant-David (irrationality), López–Stoll 2009 (base conjugacy-map results),
  "Exact Realizer Congruences and Rational-Shadow Bounds" (valuation-word form).
- **GitHub**: innerlightr-wq/terras-first-crossing (computational, states its
  limits plainly), whouxe82/hypothesis-m-lean, innerlightr-wq/number-theory.

**Net:** this is exactly the Ridout/2-adic-approximation machinery the review
pointed to — BUILT and partly Lean-verified — but it addresses the *critical/
mechanical* realizer (one point or thin structured family), while the wall is the
*least* realizer over the exponentially-branching cone. Uniformity over the
Cantor family remains the unproved ingredient. No shortcut closes the gap.

## Champion structure correction (verified numerically)

L549 champion count-deviation `W−γt` balloons to **+18.1** mid-orbit (t≈423,
peak coefficient ~4.4×10⁸) then falls back to +0.62 at the crossing; it is
always positive (min +0.11, grazing critical) but is a **large excursion ending
near-critical**, NOT near-critical or near-mechanical throughout. Champions are
NOT in any bounded corridor [1,K] — coefficient is unbounded.

## Context (the sharpened target)

Dangerous (non-descending) realizers obey `r_w ≲ q/(3δ_k)` where
`δ_k = k log2 − q log3`, `q = ⌊kγ⌋`. Ordinary exits (`δ_k` bounded below) give
only `O(k)` linear danger. The polynomial danger zone `O(k^{B+1})` arises only
at **near-resonant exits** where `k` is a convergent/semiconvergent of
`log₂3` (equivalently `δ_k ~ k^{−B}`). So the hard cases concentrate at a
sparse, Diophantine-structured sequence of lengths — the same CF scan layers
as the certificate track.

---

## Idea 1 — convergent-length realizer structure
At convergent length `k_j` of `log₂3` (where `2^{k_j}≈3^{q_j}`), prove no
first-crossing word has realizer `r_w ≤ k_j^{B+1}`. Does the near-resonance
force a closed form / recurrence in the realizer sum `r_w = −Σ 2^{o_i}3^{−i}`
constraining how small it can be?

**Verdict: DEAD END as a mechanism — the premise is refuted by equidistribution.**

The correct kernel (convergent lengths are where the danger threshold
`~k^{B+1}` inflates, so non-descent danger concentrates there) was ALREADY in
the reduction — Idea 1 adds no new leverage beyond it. The specific hope —
that resonance `2^k≈3^q` forces a closed form / recurrence in the realizer sum
constraining its size — is refuted by the equidistribution finding (see
SYNTHESIS): the realizer `r_w = −Σ2^{o_i}3^{−i} mod 2^k` depends on the
odd-position arrangement `o_i`, not on the resonance (a property of `(k,q)`).
Measured realizers are equidistributed at convergent and ordinary lengths
alike — resonance does not push them up or down. The resonance inflates the
*threshold*, never the realizer. So there is no resonance-induced realizer
floor to exploit.

## Idea 2 — mechanical-perturbation realizer bound
Near-critical words are close to the mechanical/Beatty word of slope `log₃2`
(exact mechanical realizer is huge, ~10¹⁵ at length 50). Champions ride the
critical slope yet have small realizers. If perturbing a mechanical word
within the cone *forces the realizer up*, polynomial-small dangerous realizers
are excluded. Is there a theorem on the realizer map's local behavior near
mechanical?

**Verdict: DEAD END as conceived — but redirects to the correct hard problem.**

Reasoning, now backed by the literature + numerics:

1. The mechanical-word machinery EXISTS and is quantitative: Houze proves
   `|n−ξ|₂ ≥ n⁻²` for the critical mechanical realizer ξ (Lean-verified), i.e. no
   integer can track the exact mechanical parity word for more than ~2log₂n
   steps. So exact-mechanical realizers ARE large — confirming my earlier finding.
2. BUT this does not constrain the least realizer, for two independent reasons:
   (a) **Champions are not near-mechanical.** Verified: the L549 champion is a
   large excursion (count-dev peaks at +18, unbounded coefficient, ~0.37N Hamming
   from the mechanical word). Mechanical is the critical-density rigid word;
   champions are critical-density random-arrangement words deep in the cone bulk.
   (b) Houze's bound is about EXACT tracking of one point ξ; it is trivially
   satisfied by champions, which diverge from ξ almost immediately.
3. The deeper point: **mechanical words MAXIMIZE the realizer; the wall is the
   MINIMUM.** The mechanical/Sturmian irrationality-exponent program measures the
   wrong end of the realizer distribution. Even a perfect theorem that
   "perturbing mechanical forces the realizer up" would only control a measure-zero
   ideal, not the exponentially-many bulk words where the least realizer lives.

Useful residue: the *framework* — 2-adic irrationality exponents μ₂ of realizer
values — is the right language. The honest open problem is a UNIFORM such
exponent over the whole cone Cantor family (or over critical-density words of
arbitrary arrangement), not the single mechanical point. That is precisely the
review's "uniform exponent over the Cantor family" obstruction. No existing
theorem provides it. So Idea 2 is a dead end *as a route*, but it correctly
identifies irrationality-exponent uniformity as the missing ingredient.

## Idea 3 — multi-scale criticality over-determination
A champion surviving to length `k` is near-critical at every prefix across all
convergent lengths ≤ k, so it sits in a small residue class mod `2^{k_j}` for
many `j`. CRT / pigeonhole over these sparse congruences may bound how small
such a multiply-constrained seed can be — a covering argument avoiding the
transfer operator.

**Verdict: DEAD END — false premise (nested, not independent, constraints).**

The constraints at different lengths are NOT independent CRT conditions: the
length-`j` parity word is a PREFIX of the length-`k` word, so the residue
`mod 2^j` is fully determined by the residue `mod 2^k`. Everything is a single
nested 2-adic chain — the word bits are determined hierarchically (`r_w mod
2^{o_j+1}` depends only on `o_1..o_j`). CRT requires coprime moduli with
independent constraints; here there is exactly one congruence chain, so there
is no over-determination to exploit. Additionally the champion data refutes
"near-critical at every prefix": champions are big excursions (count-dev
peaks +18), not multiply-critical. The correct reframing of what this idea was
groping for is the equidistribution/extreme-value problem (see SYNTHESIS).

## Idea 4 — contrapositive detector / exponent stress-test
A divergent orbit forces `min_r = O(N^{8.616})` on a subsequence. Empirically
`min_r ~ 2^{1.5√N} ≫ N^{8.616}`. Stress-test the exponent: if growth ever
slows toward polynomial, that's evidence for a divergent orbit — a concrete
falsifiable signature. (Empirical, not a proof.)

**Verdict: CORRECT but inherently empirical — sharpen it to convergent lengths.**

Refinement from the reduction + equidistribution: a divergent orbit requires,
at infinitely many convergent lengths `k`, a first-crossing word with realizer
in the danger zone `≤ k^{B+1}`. Under equidistribution the EXPECTED number of
such realizers is `~e^{−Dk}·k^{B+1}` (D=0.0347), which decays exponentially and
is summable — so the divergence signature is precisely a BREAKDOWN of
equidistribution at convergent lengths: realizers repeatedly landing far below
the random-extremum prediction. Currently there is NO such signature — measured
realizers are equidistributed including at the small end. This is genuine
(weak) evidence against divergence, but it is a monitoring tool, not a proof:
it can never certify the negative, only detect the positive.

---

## SYNTHESIS — the real picture that emerged (2026-12-19)

Attacking the four ideas converged on a single sharp fact that reframes the
whole problem and explains the `min_r` growth law quantitatively.

### The realizers are equidistributed (verified)

Survivors in `[1,2^N)` ARE exactly the realizers of the length-N cone words.
Measured at N=20 (27328 survivors), their distribution in `[0,2^N)` is
statistically uniform **including the small end that governs `min_r`**:

  frac below 0.001·2^N = 0.0011  (uniform: 0.001)
  frac below 0.010·2^N = 0.0095  (uniform: 0.010)
  frac below 0.100·2^N = 0.0986  (uniform: 0.100)

No arithmetic clumping, no small-end bias, no structural gap. The least
realizer is a genuine **random-extremum statistic**.

### The growth law is explained by entropy (quantitative agreement)

A cone word keeps odd-density `≥ γ = log₃2 ≈ 0.631` at every prefix. Since
`γ > 1/2`, this is a large deviation for a fair-coin word, with KL cost

  D(γ‖½) = γ ln(2γ) + (1−γ) ln(2(1−γ)) = 0.0347.

Hence the cone-word count grows at rate `λ = 2e^{−D} = 1.93` strictly below 2
(matches DP measurement ~1.9), and equidistribution gives

  min_r(N) ≈ (2/λ)^N = e^{D·N} = e^{0.0347·N}.

The empirical exponential fit was **e^{0.036·N}** — close agreement. So the
super-polynomial growth of `min_r` is REAL and is fully accounted for by
(sparsity of cone words) × (equidistribution) — no hidden arithmetic structure.

### Why this is exactly the wall

Dangerous non-descent at length k requires a realizer in `[V, k^{B+1}]` (above
the verification floor V, below the inflated threshold). The EXPECTED count is

  E ≈ e^{−Dk}·k^{B+1} → 0  exponentially,

and `Σ_k E` converges — the Borel–Cantelli finiteness heuristic (the same one
Rozier–Terracol use). So divergence is heuristically impossible. **But this is
an expectation over a deterministic set.** Converting it to a proof requires
showing the ACTUAL count in the short interval `[V, k^{B+1}]` is zero — a
quantitative short-interval / extreme-value bound. Bulk equidistribution does
NOT control the minimum of a deterministic set: even perfect statistical
uniformity is compatible with one abnormally-small outlier, and ruling out that
outlier is equivalent to the original problem.

### The honest reformulation of the missing theorem

  **Quantitative equidistribution / short-interval bound for cone realizers:**
  the number of length-k first-crossing words whose least realizer lies below
  `k^{B+1}` is zero for all large k. Equivalently a large-sieve / exponential-sum
  bound on the realizer distribution strong enough to control the extreme tail —
  error smaller than the exponentially-decaying expectation `e^{−Dk}k^{B+1}`.

### Net verdict on the four ideas

| Idea | Verdict |
|------|---------|
| 1 convergent realizer | Dead end as mechanism; real content (convergent concentration of the *threshold*) already in the reduction. Resonance does not constrain the realizer. |
| 2 mechanical perturbation | Dead end. Mechanical = MAX realizer (wrong end); champions are non-mechanical bulk words. Machinery exists (Houze, exponent 2) but targets the critical point, not the minimum. |
| 3 multi-scale CRT | Dead end. False premise — nested single 2-adic chain, no independent CRT constraints. |
| 4 contrapositive detector | Correct but empirical-only. Sharpened: divergence = equidistribution breakdown at convergent lengths. No such signature observed. |

**The four structural ideas all collapse because the realizer extremum has no
arithmetic structure — it is a random extremum.** The one genuine lever is
analytic: quantitative equidistribution / short-interval counting for cone
realizers. That is the precise analytic heart of Collatz, and it is the correct
target for the final external question.

---

## UPDATE — the final external question answered the coupling angle positively

The fifth angle implicit in Idea 4 — "does single-orbit coupling give leverage
beyond independent extrema?" — was put to GPT-6.3 Astra. Answer: **YES, genuine
provable leverage** (see `COUPLING_LEVERAGE.md`, math verified). Main consequence:
the exact target is **mere unboundedness `m_N→∞` ⟺ no divergence**, and the
never-crossing-tail extraction lemma missing from the first review is now supplied
via Garcia–Tal sparsity → summable reciprocals → coefficient-height escape →
infinite cone suffixes. This validates the structural picture in this file while
relocating the objective from growth-rate to existence.

---

## FOLLOW-UP (2026-12-19): the super-criticality attack — DEAD END

Tested the crispest impossible-constraint candidate: escape (`a_j−γj→∞`) forces
structure a finite positive-integer realizer cannot supply. **It does not.**

1. **Odd-run constraint confirmed**: a run of ℓ consecutive odd steps at value x
   requires `x ≡ −1 mod 2^ℓ`, i.e. `x ≥ 2^ℓ−1`; max run length at x is `log₂(x+1)`
   (verified, 0 violations).
2. **But escape does NOT force long runs.** The periodic word `110`-repeating is a
   valid cone word with density 0.667>γ, max run length 2, and excess `a_j−γj`
   growing *linearly* (since 2/3−γ>0). So escape is fully compatible with bounded
   runs — the density→runs gap is fatal.
3. **Real champions confirm it**: the L549 champion's max odd-run length is 13 in
   both halves of the orbit — runs do not grow.
4. **No excess→realizer tension**: binning length-19 cone survivors by super-critical
   excess, the large min-realizers in high-excess bins are exactly the
   equidistribution sampling prediction (18 points in [0,2^19) → min≈2^19/18), not a
   structural forcing. Realizers stay equidistributed within every excess bin.

**Conclusion:** super-criticality imposes no structure that a finite integer cannot
supply. This was the last standing structural impossible-constraint candidate; it is
dead. Combined with Ideas 1–3 (dead) and Idea 4 (empirical-only), the structural /
arithmetic attack on the least-realizer problem is exhausted. The wall is the pure
2-adic arithmetic avoidance problem `Φ(C_γ)∩Z_{>0}=∅`, and the coupling constraints
(budget/escape/rotation/laminar) are mutually consistent consequences of divergence
— they cannot self-contradict, and no divergence-independent impossible constraint
has been found.

One thin quantitative refinement survives: finite correction budget (`Σ1/x_j<∞`)
forces escape *faster than logarithmic* (`a_j−γj ≳ (1+ε)log₃j`), since
`x_j ≈ x_0·3^{a_j−γj}` and the reciprocal sum must converge. This is a consistent
sharpening of the enemy's shape, not a contradiction.
