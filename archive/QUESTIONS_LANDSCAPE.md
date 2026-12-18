# The seven questions and what the literature says (2026-12-13 survey)

Dependency-ordered inventory of everything that must be answered to complete
the proof, with the state of the art for each. Sources cited inline.

## Q1. The pointwise bridge: ensembles -> individual integers

THE wall — every program (ours, rStation, SSRN run-bounds, Zenodo Birkhoff)
states the same limitation in the same words.

KEY POSITIVE FINDING: for objects that ARE rotation cocycles, the pointwise
bridge EXISTS and is classical:
- Denjoy-Koksma inequality: Birkhoff sums of bounded-variation observables
  over irrational rotations are bounded by Var(f) at convergent lengths q_n,
  for EVERY point x — uniform, not a.e. (Herman 1979). Ostrowski expansion
  extends control to all lengths N, cost = sum of Ostrowski digits.
- Unique ergodicity of irrational rotations: convergence for every point.
- Kesten bounded remainder sets: intervals of length in Z + alpha Z have
  BOUNDED discrepancy — and the critical slope structure of log_2(3) lives
  exactly there.
The gap: arbitrary survivor words are not rotation codings. But the EXTREMAL
(worst-case) survivors are mechanical/Sturmian — exactly the rotation
codings where pointwise control is strongest. The bridge problem thus
concentrates on the non-mechanical deviations, not on the cocycle part.

## Q2. C8 — monotone increments with exponent >= 2

KEY REDUCTION FINDING: log-concavity / higher Turan inequalities for
combinatorial sequences are PROVEN FROM precise asymptotic expansions with
error control (DeSalvo-Pak method; partition function literature; unimodal
sequences 2023). Monotonicity of increments is not an independent mystery —
it is a CONSEQUENCE of the correction expansion once established with error
terms, plus finite verification of small cases. C8 therefore reduces to the
same singular-perturbation/execution step as everything else — it does not
need a separate idea.

## Q3. CF transfer

Confirmed solved-type in quasiperiodic operators:
- Jitomirskaya-Last: ac spectrum recovered asymptotically from periodic
  approximants along the CF expansion (Last's conjecture, analytic case).
- Continuity of measure of spectrum under rational approximation — the
  Aubry-Andre conjecture was proved exactly this way.
Renormalization frame (Ostlund-Rand-Sethna-Siggia 1983; vector-field
renormalization): the convergent sequence is the renormalization orbit of
the rotation; for NON-periodic CFs (log_2(3) is one) the renormalization
trajectory is ergodic rather than convergent — meaning observables acquire
log-periodic modulation rather than clean limits. THIS IS THE PREDICTED
EXPLANATION of our measured exponent acceleration (2.062 -> 2.674): the
irrational ensemble renormalizes through ever-finer CF scales as length
grows — a fixed rational shadow cannot reproduce this because its CF
terminates. The port to lattice-walk enumeration remains genuinely novel —
no literature.

## Q4. Full asymptotic expansions for conditioned walks — SOLVED LITERATURE

- arXiv:2610.33612 (Oct 2026): full asymptotic expansions for
  P(x+S_n=y, tau>n) in powers n^{-j-1/2}, arbitrary endpoints, harmonic
  function V(x), explicit coefficient growth bounds.
- arXiv:2412.09145: Edgeworth expansions for normal deviations of walks
  conditioned to stay positive.
- arXiv:2509.14009: local limit theorems via heat kernel approximation.
- Exponential functionals: discrete exponential functionals of random walks
  (Dufresne-Yor type); Brownian excursion area moments (Airy distribution,
  explicit recursions — Louchard/Takacs/Flajolet/Janson).
The expansion exists in half-integer powers, and the ratio cancellation
then explains our integer powers mechanically. NOT in the literature
verbatim: additive functionals with GEOMETRIC height weight under the
conditioned law — the joint endpoint/functional expansion we need. All
tools exist; the execution is specialist work, exactly as assessed.

## Q5. Upstream reduction links — internal engineering, no literature needed.

## Q6. Verification of rStation theorems

Papers 87/91/101 are agent-written, agent-cross-inspected, NOT human
reviewed; no external verification exists. Their effective decay rates are
numerically testable against our DD-validated scan data — cheap, valuable
either way. NOTE: no Collatz paper has been selected for rStation's
human-curated spotlight page, while results in other problems have been —
the human reviewers have not yet endorsed any Collatz claim.

## Q7. Extremal near-miss structure

Sturmian/mechanical words ARE the extremal objects: balanced, minimal
discrepancy, bounded remainder, uniquely ergodic subshift, factor frequencies
controlled by the three-distance theorem. rStation already exploits this
("two-thirds source bound for critical Sturmian itineraries", "finite
approximation bounds for mechanical itineraries"). A putative infinite
survivor at exact slope is a mechanical-type object — the pointwise problem
is finite-dimensional in disguise at the extremum, the infinite-dimensionality
lives in the deviations from it.

## The master reduction after this survey

Everything now funnels into ONE executable step plus ONE novel idea:
1. EXECUTABLE (specialist, all tools in literature): joint expansion of
   endpoint distribution and geometric-height additive functional for the
   conditioned mean-zero walk at rational slope — yielding the correction
   expansion with error control, hence C8/monotonicity, hence the fixed
   slope theory completely.
2. NOVEL (ours alone): the CF-renormalization transfer — porting
   convergent-continuity to lattice-walk ensembles, now with the
   renormalization frame as the guide and the log-periodic acceleration as
   the target signature to reproduce analytically.
3. The pointwise gap remains the outer wall, but the Denjoy-Koksma/Sturmian
   analysis shows exactly where it is thinnest: at the mechanical words,
   where uniform pointwise control already exists.
