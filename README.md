# Collatz — a research record

**This is research, not a result.** This repository is the complete working
record of a sustained attack on the Collatz conjecture — exact combinatorics,
certified large-scale computation, random-walk local limit theory, and a
precise map of where the difficulty lives. **Nothing here is a proof of the
conjecture, and no document claims one.** What it contains instead is
something rarer in this problem's long history: honest partial progress with
exact status labels, several results that stand on their own as mathematics,
and a verified account of *why* the problem resists every natural method.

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
  problem rarely yields (`wall/LANDSCAPE.md`, track 6).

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

### 4. The empirical core, explained

The pointwise heart of the conjecture is the growth of min_r(N), the least
seed surviving N steps without coefficient-crossing. It is super-polynomial —
record seeds fit τ(m) ~ 0.45·(log₂m)² — and for the first time the *mechanism*
is explained rather than curve-fit: dangerous-visit rates decay ~a/√t under
meander inflation, so survival is ~2^(−c√t) and the stretched growth law
follows (`wall/STAR_MINR.md`, `wall/COLLATZ_MASTER.md`). Proving min_r grows
super-polynomially is now identifiable as *the* single statement the whole
conjecture reduces to.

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
3. **Hardness is conserved.** Every reformulation we executed — affine
   decomposition, verification polynomials, congruential compression, Witt
   jets — relocated the difficulty without reducing it, invariably onto a
   dimension-uniform lower bound. The problem has a hard kernel that does not
   spread out.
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

* **Prove min_r(N) super-polynomial.** Now the crispest form of the whole
  problem, with a mechanism explanation in hand. Ideas sketched: dangerous-visit
  counting with arithmetic input, martingale methods on the meander height.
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

MIT — see `LICENSE`. Build on anything here freely; attribution appreciated.
If you extend or correct something, we would genuinely like to know.
