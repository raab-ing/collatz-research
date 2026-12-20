<div align="center">

# Collatz — a research record

**Exact combinatorics · certified large-scale computation · a precise map of the wall**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Verification](https://github.com/raab-ing/collatz-research/actions/workflows/verification.yml/badge.svg)](https://github.com/raab-ing/collatz-research/actions/workflows/verification.yml)
[![Tests](https://img.shields.io/badge/tests-338%20passing-brightgreen)](verification/)
[![Certificate](https://img.shields.io/badge/stochastic%20certificate-VALID%20·%20193×%20margin-brightgreen)](certificate/)
[![Final assembly](https://img.shields.io/badge/final%20assembly-PASS%20·%2017.5×%20margin-brightgreen)](archive/scratch/assemble_final.py)

[**The Paper**](PAPER.md) · [**Result Inventory**](SPINE.md) · [**Certificate**](certificate/) · [**The Wall**](wall/) · [**Verification Suite**](verification/) · [**Conjectures**](CONJECTURES.md)

</div>

---

**This is research, not a result.** This repository is the complete working
record of a sustained attack on the Collatz conjecture — exact combinatorics,
certified large-scale computation, random-walk local limit theory, and a
precise map of where the difficulty lives. **Nothing here is a proof of the
conjecture, and no document claims one.** What it contains instead is
something rarer in this problem's long history: honest partial progress with
exact status labels, several results that stand on their own as mathematics,
and a verified account of *why* the problem resists every natural method.

![The wall, measured: growth of the least coefficient-surviving seed](assets/hero-minr.png)

## Contents

* [What we actually discovered](#what-we-actually-discovered)
  * [1. Rigorous results about the real Collatz map](#1-rigorous-results-about-the-real-collatz-map)
  * [2. The stochastic model, nearly tamed](#2-the-stochastic-model-nearly-tamed)
  * [3. Negative results of unusual precision — the map of the wall](#3-negative-results-of-unusual-precision--the-map-of-the-wall)
  * [4. The empirical core, unified and mechanized](#4-the-empirical-core-unified-and-mechanized)
  * [5. A numerics discovery independent of Collatz](#5-a-numerics-discovery-independent-of-collatz)
* [What we learned — the honest big picture](#what-we-learned--the-honest-big-picture)
* [Where we're headed — open problems and ideas](#where-were-headed--open-problems-and-ideas)
* [Orientation](#orientation)
* [Reproduction](#reproduction)
* [Related external projects](#related-external-projects)
* [Provenance and license](#provenance-and-license)

If you are looking for the sensational claim, it is not here — and part of
what this program established is a rigorous understanding of why claims of
that kind have always failed. If you want to build on real foundations, read
on.

---

## What we actually discovered

### 1. Rigorous results about the real Collatz map

* **A certified density theorem.** On an explicit union of congruence classes
  of natural density at least **99.66833%** — exact fraction
  1122165646913184 / 1125899906842624 — the ordinary stopping time equals the
  coefficient stopping time, verified class by class through layer 30
  (248,369,601,964 classes at the final layer), with *every* class descending
  and zero exceptions. Independently re-implemented from scratch with exact
  `__int128` arithmetic — the counts reproduce exactly. We also proved this
  line of attack **saturates**: the remaining 0.33% is a heavy tail provably
  unreachable by per-class enumeration, so the theorem is final at 99.66833%
  absent a new idea (`wall/DENSITY_EXTENSION.md`).
* **An exact extremal theorem.** The exact stratum minimum ratio for the
  one-defect realizer problem is ρ\* = log₂(4095)/21 = 0.5714117969775414,
  with unique minimizer — a small but complete theorem of the kind this
  problem rarely yields (`wall/chim_verify/STRATUM_MINIMUM.md`).
* **No divergent orbit has eventually periodic parity** — a rigorous,
  self-contained obstruction theorem: structured/compressible exponent
  configurations cannot sustain divergence (`wall/PERIODIC_PARITY_OBSTRUCTION.md`).
* **The critical mechanical word is excluded from real orbits.** The Sturmian
  word of slope log₃2 — the extremal laminar candidate any proof must confront
  — cannot be the parity word of any positive Collatz orbit, closed via
  Weaver's uniform prefix-source bound (itself line-by-line verified here)
  modulo that published theorem (`archive/CT_NONVANISHING_CLOSURE.md`). The
  same input yields the first proved stratum floor: least realizers in the
  height-1 stratum satisfy minr(1,N) ≥ 2^(N/2−7)
  (`wall/REALIZER_STRATIFICATION.md`).
* **The first non-circular integrality constraints.** Valuation-run laws are
  exact arithmetic: the initial fast-run length is v₂(x₀+1) − 1, the fast step
  is exactly x+1 → 3(x+1)/2, and post-run drops are governed by
  Lifting-the-Exponent — the first exact theorems in the program that use
  integer magnitude essentially, hence the correct *kind* of tool
  (`wall/VALUATION_RUN_THEOREM.md`).

### 2. The stochastic model, nearly tamed

The "randomness heuristic" — replace Collatz's deterministic parities with
coin flips — is the reason everyone believes the conjecture, yet almost
nothing rigorous existed about it in the regime that matters. This program
took it apart:

* **The exact combinatorial backbone is proved and machine-verified in
  rational arithmetic**: Wiener–Hopf decomposition, ladder renewal structure,
  the corrected marked-kernel identity, Spitzer identities, and the exact
  Dwass hitting distribution. The descending ladder side is closed *exactly*
  — the hitting-time generating function is algebraic, φ(s) = s(q + pφ³).
* **The resonance-assembly certificate is verified** through record length
  k = 301,994 with certified error bounds, independent cross-validation
  (two implementations agreeing to 2.4×10⁻¹⁵), and a final assembly margin of
  17.5× — conditional on exactly **one** precisely-isolated analytic lemma:
  an effective second-order pinned local limit expansion at O(1) endpoints.
  Everything else in the chain is proved.
* **The expansion's shape is explained, not just observed.** Killed pinned
  kernels have only integer-power corrections because of a finite-support
  generating-function mechanism — algebra, not delicate cancellation. The
  leading constant is accounted for piece by piece: harmonic functions
  computed from first principles match extracted coefficients to 0.1%,
  including the lattice-span factor 3 (`certificate/ASSEMBLY_VALIDATION.md`).
* **Record-locking** — a genuinely new observation: along certificate lengths,
  the Diophantine phase frac(L·log₃2) does not oscillate as generic
  irrational rotations do, but converges (toward ≈ 0.476281), with lower and
  upper record families approaching from opposite sides. This interaction of
  renewal theory with irrational rotation appears to be undocumented in the
  literature.
* **Lemma BC — the boundary-coincidence miracle.** At each continued-fraction
  record length k, the irrational positivity staircase coincides *exactly*
  with a rational one (⌊jq/k⌋ = ⌊jγ⌋ for all j < k, verified exactly): every
  record-layer pinned walk is an honest integer-lattice killed walk, so the
  irrational-slope problem reduces at each record to a finite rational one —
  the arithmetic fact that makes the entire certificate tractable
  (`certificate/EXACT_RECORD_ENUMERATION.md`). Relatedly, the irrational-slope
  lattice-path problem in general is a *marked open problem* in the
  lattice-path literature (Banderier–Wallner solve rational slopes and flag
  the irrational case) — part of this program's machinery is new mathematics
  in that direction.
* **The s¹-cancellation theorem** — universal n^(−5/2) defect decay for the
  frequency family, proved, with closed-form amplitudes
  (`archive/S1_CANCELLATION_THEOREM.md`).
* **A wider exact-theorem base**, proved and machine-verified along the way:
  the endpoint-gap limit theorem and nonzero endpoint-residue Fourier
  coefficient mod 27 (`archive/ENDPOINT_GAP_LIMIT.md`,
  `archive/ENDPOINT_RESONANCE_POSITIVITY.md`), the exact invariant orbit of
  the period-2 lattice (`archive/ALTERNATING_ORBIT_THEOREM.md`), the discrete
  resolvent theorem with its exact Θ(n^(−5/2)) decay law
  (`archive/DISCRETE_RESOLVENT_THEOREM.md`), the weight-state Fourier phase
  reduction (`archive/GROWING_CYLINDER_AUDIT.md`), and the exact fiber
  structure — realizers of expanding words are doubling orbits, reducing the
  obstruction to one rigid congruence per fiber (`wall/FIBER_ORBIT.md`).
  `SPINE.md` inventories all of it with status tags.

### 3. Negative results of unusual precision — the map of the wall

The program's most durable contribution may be *exactly locating* why the
conjecture is hard, with theorem-grade precision rather than folklore:

* **Spectral methods are provably closed.** The least realizer — the object
  any proof must control — is decorrelated from every observable a transfer
  operator can see: measured correlation ≈ 0.06–0.08 with the entire height
  profile. Thermodynamic formalism yields the ensemble growth rate (λ ≈ 1.88)
  and nothing about the extremum (`wall/TRANSFER_OPERATOR_OBSTRUCTION.md`).
* **Translation-invariant statistics cannot work** — Fourier energies, tree
  geometry, any statistic that does not distinguish an orbit's origin is
  provably insufficient for the minimum law.
* **The closed/open asymmetry** — the cleanest answer we know to "why is
  Collatz hard": cycles obey an *exact* Diophantine equation, so Baker-type
  linear forms in logarithms (Rhin: |Λ| > K^(−13.3)) plus continued fractions
  exclude them — and indeed cycles are excluded through enormous lengths.
  Divergent orbits obey no exact equation; the same bound tends to zero as
  the orbit grows. The one tool that defeats cycles is *structurally*
  powerless against divergence (`wall/WALL_WHY.md`).
* **Density methods are capped** — no density-one result can ever touch the
  measure-zero exceptional set where a counterexample must live (SPINE A14).
* **The last arithmetic coupling is closed** — survival bits at dangerous
  floor configurations in real orbits are exactly fair (0.4995–0.4998 across
  noise bands); there is no coupling left to exploit in that direction.
* **An exploit ledger** — every attack tried, with rigorous verdicts
  (`wall/EXPLOIT_LEDGER.md`). Dead ends mapped are years saved.

### 4. The empirical core, unified and mechanized

The pointwise heart of the conjecture is now unified into a single extremal
statement: the growth of min_r(N), the least seed surviving N steps without
coefficient-crossing (`wall/STAR_MINR.md`). Both open cases of the conjecture
— never-crossing divergence and crossing-without-descent — reduce to it, and
the reduction is proved. Three further findings sharpen what must be proved:

* **A fixed polynomial bound suffices.** The full conjecture follows from
  min_r(N) > N^(C+1) for one explicit constant (the B2 descent threshold,
  C+1 ≈ 8.62) — super-polynomial growth is overkill; the target is barely
  more than polynomial (`wall/TAU_CHI_REDUCTION.md`).
* **Empirically the growth is far faster.** Record seeds through N = 549 are
  consistent with *exponential* growth ~e^{0.0347N} — the prediction of the
  large-deviation cone count (λ = 1.9318 exactly, the KL divergence of the
  critical density) under equidistribution. A competing analysis of the
  meander death mechanism — death exactly localized at floor-grazing events,
  P(die | height ≥ 2) = 0 exactly — derives a stretched law ~2^(−c√N) for
  survival. The scan range does not separate the two; what is robust is that
  every candidate law vastly exceeds the polynomial requirement. The
  obstruction is not the growth rate — it is the extreme-value step from
  ensemble statistics to the minimum (`wall/MINR_GROWTH_SHAPE.md`,
  `wall/MEANDER_DEATH_MECHANISM.md`).
* **The single-orbit condition has real leverage.** Contrary to a first
  reviewer's suspicion, conditioning on one orbit is *not* illusory: the
  coupling mechanism (Garcia–Tal type) supplies provable structure for the
  never-crossing tail (`wall/COUPLING_LEVERAGE.md`).

### 5. A numerics discovery independent of Collatz

Long scans of boundary-riding dynamical recursions corrupt in *every*
double-precision implementation — deterministic, bitwise-reproducible, powered
by continuously re-injected rounding noise interacting with the boundary-death
discontinuity, not by any unstable deterministic direction. Two independent
implementations (C++ sequential, numpy vectorized) agree to 2.4×10⁻¹⁵ below
the onset length and diverge beyond it — so cross-implementation agreement,
not implementation care, is what certifies long scans. The postmortem in
`AGENTS.md` is required reading for anyone doing heavy numerical dynamics.

---

## What we learned — the honest big picture

1. **The stochastic shadow is tractable; the arithmetic original is a
   different problem entirely.** The random model yields to renewal theory
   and local limit theory — this program came within one isolated lemma of a
   complete effective treatment. The deterministic orbit shares none of that
   structure, and no theorem in the model transfers. Anyone who says "Collatz
   is statistically obvious" can now be answered precisely: the statistics
   are a theorem-in-progress about a different object.
2. **Pseudo-randomness is the wall.** Every finite probe of the realizer
   structure returns noise — equidistribution with Poisson-extremum behavior.
   A proof must overpower an object that passes every statistical test, which
   is why the difficulty resembles lower-bound complexity more than classical
   number theory.
3. **Hardness is conserved — and self-reference is the trap.** Every
   reformulation we executed — affine decomposition, verification polynomials,
   congruential compression, Witt jets — relocated the difficulty without
   reducing it, invariably onto a dimension-uniform lower bound. Worse, there
   is a **circularity meta-theorem** (`wall/TRACK_A_PROGRAM.md`): every
   necessary condition derivable from the orbit itself is automatically
   satisfied by the orbit — so no proof can close from inside; an *external*
   theorem using integer magnitude essentially is required. Even the abc-type
   route turns self-referential: the abc-quality of Collatz first-crossing
   tuples *is* the min_r landscape repackaged (`wall/ABC_LINEAR_LOSS_OBSTRUCTION.md`).
   The few genuine leads respect this: valuation-run/LTE integrality and
   Garcia–Tal coupling are the rare tools that are not circular.
4. **The gap nobody closed.** The implication "assembly positivity ⇒ descent"
  — the link that would connect the certificate to Collatz — is asserted in
   the main-line documents but proved nowhere in this tree. We document this
   prominently because it is exactly the kind of gap that dies in silence in
   most research records. Closing it is logically prior work.

## Where we're headed — open problems and ideas

Everything below is precisely stated in the tree, with measured targets.

**Immediate, bounded, real:**

* **The effective pinned LLT** — the single remaining analytic input of the
  stochastic certificate: prove the O(n⁻¹) remainder of the killed pinned
  expansion at O(1) endpoints *with effective constants*. Two routes are
  mapped (Grama–Xiao constant-tracking, ~5–8 pages of analysis; or
  Spitzer/Wiener–Hopf constant extraction). This is genuine but bounded
  analytic probability — a well-posed problem for someone with
  fluctuation-theory expertise, and completing it makes the stochastic
  certificate an unconditional theorem with explicit rates
  (`certificate/T1_EXTRACTION_PLAN.md`,
  `certificate/CERTIFICATE_HONEST_STATUS.md`).
* **Conjecture B** — a self-contained 2-adic digit conjecture, verified to
  X = 4096 with clean statement and existing machinery; completing it finishes
  the one-defect realizer theorem — a thin slice of Collatz, but a real one.
* **The realizer-floor ↔ coefficient-crossing connection** — does the exact
  minimum ratio 0.5714 control the descent inequality? One focused
  investigation, possibly the link between two tracks.

**Deep, open-ended:**

* **Prove min_r(N) > N^(C+1)** — the full conjecture reduced to one explicit
  *polynomial* lower bound (C+1 ≈ 8.62). Empirically min_r dwarfs this; the
  entire difficulty is the extreme-value step from ensemble equidistribution
  to control of the minimum. Ideas banked: dangerous-visit counting with
  arithmetic input, height-stratified floors (the H=1 stratum is already
  proved, one stratum at a time), valuation-run/LTE integrality constraints,
  Garcia–Tal single-orbit coupling.
* **The compressibility frontier.** Periodic parity configurations are now
  excluded — the method is extensible: exclude increasingly compressible
  exponent-word classes and measure where the frontier stalls against the
  measured fact that real orbit words have linear complexity exactly
  ~0.503·n, indistinguishable from random (`wall/REDUCTION_STRUCTURE.md`).
* **The assembly ⇒ descent link** — the missing reduction; either a proof, a
  counterexample to the implication, or a precise understanding of why it is
  equivalent to the full conjecture.
* **The 2-adic dynamical structure** — the extended map on the 2-adic integers
  is ergodic, which is both the obstruction and the object. Whether Syracuse
  dynamics carries exploitable 2-adic invariants or measure rigidity is thinly
  investigated relative to its promise.
* **Origin-distinguishing machinery** — carry-propagation/Witt-jet methods are
  the one attack surface not ruled out by our obstruction results, because
  they see the orbit's origin. Conjectural and missing their crux — but
  unobstructed, which is more than most approaches can say
  (`wall/OPENAI_MACHINERY.md`).

**Our honest expectation:** history's lesson (Fermat) is that problems like
this fall to structural connections built elsewhere, not to direct force. The
most valuable use of this repository may be negative: any future attack can
be checked against the obstruction list *in advance* — the search space is
now pruned by theorems, not just by accumulated failure.

---

## Orientation

* `PAPER.md` — the publication-facing writeup of the main line (read its
  wind-down banner first; it flags the audit finding above).
* `SPINE.md` — the status-tagged inventory of every result: PROVED /
  CONDITIONAL / OPEN / REFUTED / EXTERNAL, with verification notes.
* `CONJECTURES.md` — the numbered conjecture ledger with measured targets.
* `AGENTS.md` — operational warnings, especially the scanner-numerics
  postmortem.

```
certificate/     the stochastic certificate program (docs, pipeline, data, extraction frontier)
wall/            the direct attack: obstructions, hardness results, parallel track, scanners
verification/    combinatorial machinery, 338 tests, Lean projects
literature/      our literature reviews (third-party projects cited, not redistributed)
archive/         derivation history: superseded iterations, scratch workspace, session notes
```

## Reproduction

```bash
# the certificate (scan cross-validation + assembly verdict, ~minutes)
cd certificate && python reproduce_certificate.py
# → CONDITIONAL CERTIFICATE VALID — margin 193x — conditional on Conjecture C8

# the final assembly verifier cited in the paper
python archive/scratch/assemble_final.py
# → VERDICT: PASS, margin 17.5x

# the test suite (338 tests)
cd verification && python -m unittest discover -s tests -q
```

Scanner note: build with `-static` (dynamic builds silently corrupt on Windows
ABI mismatch), and never trust double-precision scan output beyond length
~30,000 — see the numerics postmortem in `AGENTS.md`.

## Related external projects

Two independent third-party projects informed this work and are cited
throughout — not redistributed here:

* **1337-collatz** — Cinna Davis's first-descent program (CUDA exhaustive
  verifier, merger analysis, density constants), MIT,
  <https://github.com/1337isnot1337/collatz>. Our analysis of its relation to
  this program: `wall/SIBLING_PROJECT_1337.md`.
* **terras-first-crossing** — Elias De Jesús's realizer-bounds manuscript
  project (the 81-run theorem; Zenodo DOI 10.5281/zenodo.24231555), CC BY 4.0.

## Provenance and license

Conducted in December 2026 as a human-directed program with AI-assisted
derivation, verification, and adversarial auditing across many sessions.
Every load-bearing claim carries an explicit status label and, where
possible, a machine-checked verification script; documents labeled SKETCH or
NUMERICAL should be treated accordingly — the labeling itself is part of the
record.

## Citing this work

If you build on this repository, please cite it — see `CITATION.cff`
(GitHub renders a citation widget from it automatically):

```bibtex
@software{raab_collatz_research_2026,
  title  = {Collatz — a research record: exact combinatorics, certified
            computation, and a precise map of the wall},
  author = {Raab},
  year   = {2026},
  url    = {https://github.com/raab-ing/collatz-research},
  license = {MIT}
}
```

MIT — see `LICENSE`. Build on anything here freely; attribution appreciated.
If you extend or correct something, we would genuinely like to know — see
`CONTRIBUTING.md`.
