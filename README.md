# A computational and analytic attack on the Collatz conjecture

**What this repository is:** the complete working record of a sustained
research program on the Collatz conjecture — exact combinatorics, certified
large-scale computation, random-walk local limit theory, and a precise map of
where the difficulty lives.

**What it is not:** a proof of the conjecture. No document in this repository
claims one. The program's most advanced result is a *conditional* certificate
for a stochastic shadow of the problem, reduced to a single precisely-stated
analytic lemma, with the conditional nature documented honestly throughout.

If you want to build on what is here, read this file, then `SPINE.md` (the
status-tagged inventory), then `PAPER.md` (the publication-facing writeup of
the main line).

---

## The two programs

The repository contains two conceptually distinct research programs, and the
distinction matters:

### 1. The stochastic certificate program — `certificate/`

The **stochastic model** of Collatz replaces deterministic parity with random
bits. Almost everything informal believers invoke — "orbits shrink on average" —
is a statement about this model, not about Collatz itself. This program proves
rigorous theorems about the model, with certified numerics:

* **Exact record enumeration** — a cycle-lemma enumeration theorem for the
  record structure, proved exactly (`certificate/EXACT_RECORD_ENUMERATION.md`).
* **The resonance-assembly certificate** — the assembly modulus `A(k)` along
  record lengths of `log₂3` is verified computationally through `k = 301,994`
  with certified error bounds and independent cross-validation; the
  increments contract at measured exponent floor `2.06` rising to `2.67`.
  Positivity closes **modulo** a power-law rate bound `|A(k)−A∞| ≤ C·k^{−γ}`
  (`certificate/CONDITIONAL_CERTIFICATE.md`, `certificate/C8_FINAL_PROOF.md`).
* **The extraction program** — the in-progress discharge of that rate bound
  through killed-walk local limit theory. Where it stands: the exact
  combinatorial foundation (Wiener–Hopf decomposition, ladder renewal
  structure, marked-kernel identity) is machine-verified in rational
  arithmetic; the pinned-kernel expansion is validated end-to-end including
  its absolute constant (`certificate/ASSEMBLY_VALIDATION.md`); the
  descending ladder side is closed exactly (algebraic generating functions);
  Tarasov's 2026 preprint (arXiv:2610.33612) provides an existence backstop
  for the full expansion. What remains is bounded analytic extraction work,
  mapped in `certificate/T1_EXTRACTION_PLAN.md` — see the honest status note
  in `certificate/CERTIFICATE_HONEST_STATUS.md` on why the residual piece is
  genuine analytic probability, not bookkeeping.
* **Certified density** — exact-integer density computations for the
  coefficient stopping-time ensemble, cumulative density 99.66833% through
  layer 30 (248,369,601,964 classes), in `certificate/data/`.

### 2. The direct attack and the wall — `wall/`

The direct attack on the conjecture itself — realizer floors, descent
certificates, the divergence question. The program's central finding is
**negative knowledge of unusual precision**: not merely that the problem is
hard, but exactly where every natural method dies.

* **Obstruction results** — translation-invariant statistics (Fourier,
  energies, tree geometry) provably cannot prove the minimum law;
  transfer-operator and periodic-parity obstructions (`wall/`).
* **Pseudo-randomness measurements** — the arithmetic structure realizers
  must overcome is equidistributed with Poisson-extremum behavior
  (`wall/GAP_MODULUS_EXPLORATION.md`).
* **The record-locking phenomenon** — along certificate lengths, the
  Diophantine phase `frac(L·log₃2)` does not oscillate but converges, with
  lower/upper record families approaching from opposite sides — discovered
  here and load-bearing for the certificate program.
* **The mathSUB3 parallel track** — an independent proof attempt dissolved
  into this directory: meander bounds, noise-locking analysis, the one-defect
  floor isometry theorem, and the champion-stratum effective floor theorem
  (`wall/chim_verify/`). Its audit produced a finding every continuer should
  know: **the implication "assembly positivity ⇒ descent/CST" is asserted in
  the main-line documents but nowhere in the tree is it proved** — see the
  audit note in `archive/session-notes/INVENTORY.md`. Closing or
  circumnavigating that gap is open work.
* **Exploit ledger** — every attack tried against the wall with rigorous
  verdicts (`wall/EXPLOIT_LEDGER.md`) — a map of dead ends that saves future
  attackers years.

### 3. Verification machinery — `verification/`

* **338 unit tests, all passing** — `cd verification && python -m unittest
  discover -s tests -q`
* **Lean 4 formalizations** — affine margin identity, concatenation
  correction law, 2-adic separatedness fragments (`verification/lean_cst/`,
  `verification/collatz-verify/`)
* **Exact combinatorial machinery** — the parity-word/inverse-residue
  framework (`cst_*.py`) underlying the realizer-floor results

### 4. Related external projects

Two independent third-party projects informed this work and are cited
throughout, but **not redistributed here** (they are their authors' work,
available at their public sources):

* **1337-collatz** — Cinna Davis's first-descent research program:
  first-descent certificates, a CUDA exhaustive verifier (every start below
  2⁵⁰ in 39 seconds on a GTX 1080 Ti), merger-criterion analysis, and refined
  explicit positive-density constants. MIT-licensed at
  <https://github.com/1337isnot1337/collatz>. Our analysis of how it relates
  to this program is `wall/SIBLING_PROJECT_1337.md`.
* **terras-first-crossing** — Elias De Jesús's realizer-bounds manuscript
  project (81-run theorem; Zenodo DOI 10.5281/zenodo.24231555), CC BY 4.0.

---

## Honest status ledger

| Claim | Status |
|---|---|
| Collatz conjecture | **OPEN** — not claimed anywhere in this repo |
| Descent reduction (Collatz ⟺ descent) | proved, elementary |
| Exact record enumeration theorem | proved exactly |
| Certificate computation through k=301,994 | verified, cross-validated, DD-certified |
| Assembly positivity | conditional on the rate bound |
| Rate bound `\|A(k)−A∞\| ≤ C·k^{−1}` | assembled modulo one isolated analytic lemma (effective second-order pinned LLT); foundation now machine-verified, extraction in progress |
| assembly positivity ⇒ CST/descent | **GAP — asserted, not proved** (audit finding) |
| Anything about deterministic Collatz orbits from the stochastic certificate | nothing — the programs are disjoint |

## Reproduction

```bash
# the certificate (scan cross-validation + assembly verdict)
cd certificate && python reproduce_certificate.py

# the test suite (338 tests)
cd verification && python -m unittest discover -s tests -q
```

Scanner build note: use `-static` — dynamic builds pick up an ABI-incompatible
libstdc++ on Windows and corrupt silently. Never trust scanner output beyond
length ~30,000 in double precision; use the double-double reference
implementations. Full details in `AGENTS.md` — the numerics postmortem there
is required reading before trusting any long scan in this repo.

## Directory map

```
certificate/     the stochastic certificate program (docs, pipeline, data, extraction frontier)
wall/            the direct attack: obstructions, hardness results, parallel track, scanners
verification/    combinatorial machinery, tests, Lean projects, verification scanners
literature/      our literature reviews (third-party projects cited, not redistributed)
archive/         derivation history: superseded iterations, scratch workspace, session notes
PAPER.md         the publication-facing writeup of the main line
SPINE.md         the status-tagged inventory of everything
CONJECTURES.md   the numbered conjecture ledger
AGENTS.md        operational warnings (scanner numerics — read before reproducing)
```

## Provenance

This research was conducted in December 2026 as a human-directed program with
AI-assisted derivation, verification, and adversarial auditing across many
sessions. Every load-bearing claim in the main line carries an explicit status
label and, where possible, a machine-checked verification script. Treat
documents labeled SKETCH or NUMERICAL accordingly — the labeling itself is
part of the record.

## License

MIT — see `LICENSE`. Build on anything here freely; attribution appreciated.
