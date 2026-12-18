# Round-3 external review questions — the pointwise wall (2026-12-21)

Self-contained briefing. Two prior external rounds already ran: round 1 (a
reduction review) and round 2 ("coupling leverage", answered positively — the
Garcia–Tal mechanism, target reduced to MERE UNBOUNDEDNESS). A parallel round
produced a higher-abc attack which we evaluated and refuted as circular
(self-referentially entangled with the target). This round is armed with all
dead ends so effort is not wasted re-deriving them.

---

## 1. Setup (precise)

Accelerated map T(n) = n/2 (n even), (3n+1)/2 (n odd). For a seed n, parity
word w = (w_t), odd-count W_t = #odd among first t iterates. Affine identity
T^t(n) = (3^{W_t} n + Q_t)/2^t. Coefficient C_t = 3^{W_t}/2^t. Crossing = first
t with C_t < 1, i.e. W_t < t*gamma, gamma = log_3 2 = 0.6309297535...

CONE WORD: infinite parity word with W_t >= ceil(t*gamma) for ALL t (never
crosses). tau(n) = crossing time (infty if never).

PROVEN EQUIVALENCES (all verified, some machine-checked):

  no divergent positive orbit  <=>  Phi(C_gamma) ∩ Z_{>0} = empty
                               <=>  m_N -> infinity  (MERE unboundedness suffices)

where Phi = Bernstein–Lagarias conjugacy (infinite parity word -> its 2-adic
seed), C_gamma = Cantor-like set of infinite cone words, m_N = least positive
integer surviving N non-crossing steps.

REALIZER FORMULA (exact, verified): the least positive seed generating a given
length-N cone word w with odd steps at positions o_1 < o_2 < ... is

  r_w ≡ −sum_k 2^{o_k} 3^{−k}  (mod 2^N),  taken in [1, 2^N).

(Nontrivial cycles are a separate problem, NOT covered by any of this.)

## 2. Established quantitative facts (measured, high confidence)

- Cone words of length N number ~1.9318^N (entropy rate lambda = 2e^{−D},
  D = D(gamma||1/2) = 0.0347 the KL cost of density gamma for fair bits).
- The realizers of length-N cone words are EQUIDISTRIBUTED in [0, 2^N),
  verified statistically INCLUDING the small end (frac below 0.001*2^N is
  0.0011 at N=20, uniform prediction 0.001). No arithmetic clumping anywhere.
- min_r(N) grows super-polynomially: empirical fit ~e^{0.036N}, matching the
  equidistribution random-extremum prediction e^{DN} = (2/lambda)^N.
  Record: min_r(547) = 898,696,369,947.
- The support is a HARD FLOOR: zero survivors below min_r, uniform above.
- Dangerous non-descent at length k requires a realizer in [V, k^{B+1}] with
  B = 8.616 (Rhin linear-form exponent for |u0+u1 log2+u2 log3| >= H^{−7.616});
  at NON-convergent lengths the danger threshold is only O(k), covered by
  direct verification (done to 2.8e19, covering k < ~180). Hence:

  THE ENTIRE PROBLEM LIVES AT THE CONVERGENT LENGTHS k_j OF log_2 3:
  306, 665, 15601, 31867, 79335, ... where the resonance delta_k = k log2 − q log3
  is small and the danger threshold inflates to ~k^{B+1} ~ 1e21..1e42 — beyond
  any conceivable computation. A theorem is forced; computation cannot close it.

- Borel–Cantelli heuristic: expected #dangerous realizers at length k is
  E ≈ e^{−Dk} k^{B+1} -> 0, summable in k. So divergence is heuristically
  impossible. The wall is converting this expectation into a deterministic zero.

## 3. Rigorous constraint package on a hypothetical divergent orbit (all proved)

If a divergent orbit x_0, x_1, ... exists:

  (i)   Power-saving occupation: #(O ∩ [1,X]) = O(X^beta), beta < 1
        (Garcia–Tal mechanism; self-contained proof verified).
  (ii)  Sum of reciprocals sum_j 1/x_j < infinity.
  (iii) Finite correction budget R_j = sum_{odd i<j} ln(1+1/(3x_i)) ↑ R_inf < inf.
  (iv)  Escape: h_j = a_j ln3 − j ln2 -> +infinity, i.e. the parity word is
        increasingly SUPER-CRITICAL — never mechanical/Sturmian/bounded-discrepancy.
  (v)   Dangerous lengths have summable fractional parts sum {k_r gamma} < inf,
        hence sum k_r^{−7.616} < inf — they concentrate at convergents.
  (vi)  First-crossing intervals are laminar (disjoint or nested; verified).
  (vii) At infinitely many strict future-minima i of h, the suffix orbit seed x_i
        itself has tau = infinity (never-crossing tail extraction — closes the
        reduction rigorously).

## 4. Dead ends — DO NOT re-propose these

1. Structural attacks on the realizer extremum: DEAD. Champions (least-realizer
   words) are large random-like excursions (linear complexity = random,
   count-deviation peaks +18, ~0.37N Hamming from mechanical, max odd-run 13,
   balance 9–23 vs mechanical balance 1). No structure to exploit.
2. Mechanical/Sturmian leverage (Weaver-type, Houze |n−xi|_2 >= n^{−2}): reaches
   only the mechanical point, which MAXIMIZES the realizer — wrong end of the
   distribution. Champions are deep in the cone bulk.
3. Multi-scale CRT over convergent lengths: DEAD — the constraints are a single
   nested 2-adic chain, not independent congruences.
4. Escape-vs-budget tension: TESTED, self-consistent — realizable orbits exceed
   the required escape budget (excess/ln j up to 1.85 vs 0.91 needed). No
   quantitative incompatibility exists in the constraint package as stated.
5. Super-criticality forcing structure: DEAD — periodic word 110-repeat is a
   valid super-critical cone word with max run length 2; escape is compatible
   with bounded runs; realizers stay equidistributed in every excess bin.
6. Higher-abc / radical methods: CIRCULAR. Real champion orbits produce affine
   tuples with LINEAR-in-n quality loss ((H−R)/n ≈ 1.0 -> log3), so the abc-quality
   landscape of Collatz tuples IS the min_r landscape — no independent leverage.
7. x2x3 measure rigidity / ergodic methods: measure-theoretic only (almost-all
   seeds — known since Terras/Everett). Provably cannot constrain the pointwise
   worst case; integrality is never used.
8. Baker/Rhin linear forms alone: the bound decays to zero along the open orbit;
   gives threshold inflation but never a realizer floor.
9. Periodic parity provably impossible for divergent orbits (fixed-point
   obstruction, proved) — but divergent words are necessarily aperiodic AND
   increasingly super-critical, so this excludes nothing that matters.

## 5. THE QUESTIONS

### Q1 (primary — the analytic heart): short-interval counting for cone realizers

The needed theorem in its weakest sufficient form: the number of length-k
cone/first-crossing words whose least realizer falls below k^{B+1} is ZERO for
all large k. Equivalently a quantitative equidistribution bound for the family

  { −sum_k 2^{o_k} 3^{−k} mod 2^k : (o_k) ranges over cone-admissible positions }

with error smaller than the exponentially-decaying expectation e^{−Dk} k^{B+1}.

Note the shape: exponentially-weighted SUBSET SUMS (positions o_k chosen under
an entropy/large-deviation constraint), in the 2-ADIC ring, not the real line.

  (a) Do you know ANY machinery that produces quantitative short-interval or
      extreme-value control for such families — 2-adic harmonic analysis, large
      sieve in Z_2, Bernoulli-convolution techniques, p-adic uniform distribution
      with rates, or otherwise? Be specific: theorem names, authors, whether the
      hypotheses fit.
  (b) If not: is this problem reducible to, or comparable in difficulty to, a
      NAMED open problem (e.g., strong stopping-time bounds, effective
      equidistribution of unipotent/exponential orbits)? A certification that
      the wall is exactly a known hard problem is itself valuable.
  (c) Does the EXPONENTIAL concentration e^{−Dk} of the cone count help? The
      family is thin inside all words — most equidistribution machinery is
      designed for positive-density or algebraic families. Is thinness an
      obstacle or a lever?

### Q2 — exploit the convergent-length concentration jointly

The whole problem lives at the sparse convergent lengths k_j of log_2 3, where
danger requires BOTH (i) resonance delta_{k_j} small (a property of log2/log3's
continued fraction) AND (ii) a realizer below k_j^{B+1} (a property of the cone
family). These are two INDEPENDENT-looking Diophantine conditions that must hold
simultaneously at the same length.

  Is there any simultaneous-approximation / two-dimensional linear-form
  framework in which (i)+(ii) together become impossible or summably rare in a
  PROVABLE sense — e.g., exploiting that the convergents of log2/log3 have their
  own Padé/hypergeometric structure (Rhin-type constructions), or that the
  realizer floor at convergent lengths might satisfy a recurrence? Note: we have
  already verified empirically that realizers do NOT concentrate or lift at
  convergent lengths — pure equidistribution. So the question is whether THEORY
  sees something the numerics cannot reach (loglog-scale effects?).

### Q3 — non-circularity / red-team audit

Attack the reduction chain itself (round 1 found a genuine missing lemma, so
this is productive). Specifically:

  (a) Is "mere unboundedness m_N -> inf suffices" exactly correct as stated,
      including the case split (never-crossing divergence vs crossing-non-descent
      = paradoxical sequences) and the extraction of an infinite never-crossing
      tail from a single divergent orbit?
  (b) The chain currently yields NOTHING beyond restating no-divergence unless
      quantitative input arrives. Is there any consequence of the cone/Cantor +
      conjugacy structure ALREADY available that constitutes non-circular
      progress — a theorem about Phi(C_gamma) that does not trivially decode back
      to "no divergent orbit"? What would count as genuine progress on this
      object in the eyes of the arithmetic-dynamics community?
  (c) Is there any hidden quantifier error in the Rhin-exponent usage
      (B = 8.616 for the danger zone, exponent uniformity in k vs in the seed)?

### Q4 — stress the heuristic, adversarially

The truth of the conjecture here rests on the equidistribution/random-extremum
heuristic, verified only to N = 547 (realizers ~1e12). Extremal statistics can
hide loglog-scale biases invisible at scan range.

  Is there any theoretical mechanism — arithmetic (higher-power congruence
  biases, correlations between the nested lengths), combinatorial (extremal
  dependence in the random-extremum statistic for subset sums), or dynamical —
  that could produce systematically SMALLER least realizers than the
  e^{DN} prediction at large N, WITHOUT violating the bulk equidistribution
  we measured? We are asking for the strongest case AGAINST the heuristic, not
  for comfort.

### Q5 (SEPARATE, model-side — a tractable research problem, lower priority)

Independently of the wall, the program's stochastic-model certificate needs ONE
effective constant: the pinned local limit theorem for a centered skip-free
two-value lattice walk at record lengths, which we reduced exactly to:

  the alternating series  sum_j (−1)^j sqrt(Q_{j+1})/Q_j  over convergent
  denominators Q_j of gamma = log2/log3 converges (equivalently bounded partials).

Empirically it converges decisively (terms decay geometrically; partial
quotients of log2/log3 are tiny vs their denominators — consistent with
irrationality measure ~2). Sufficient condition: mu(log2/log3) < 3 STRICTLY
(non-strict bound mu <= 3 is the best we found cited, Chudnovsky 2026).

  (a) What is the best PROVEN effective irrationality measure for log 2 / log 3
      specifically (not ln 3 alone — the ratio, i.e. simultaneous forms)?
      Is strict sub-3 within reach of current Padé/linear-form methods?
  (b) Short of measure bounds: are there techniques addressing convergence of
      such weighted-convergent series directly?
  (c) At record lengths the walk boundary is RATIONAL (exact rational-slope
      lattice walk). Is there an exact-enumeration + uniform singularity-analysis
      route (kernel method, exact hypergeometric forms) that yields the effective
      pinned expansion with NO Diophantine input at all?

## 6. What a valuable answer looks like

- Specific theorems/techniques with authors and hypothesis-checks (Q1, Q5).
- A rigorous inconsistency or gap in our chain, or confirmation with the exact
  quantifier audit filled in (Q3).
- A concrete mechanism for or against heuristic breakdown (Q4).
- Honest negative knowledge ("this is equivalent to X, open since Y") is
  welcome — it certifies the plateau and redirects effort.
- Please do NOT propose: ergodic/measure methods, structural properties of
  champions, abc-type radical bounds, CRT across lengths, or computation
  scaling — all dead (section 4).
