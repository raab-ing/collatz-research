# Collatz landscape — complete map after the missing-documents find

Date: 2026-12-16. Status: the "missing" `research/*.md` documents are FOUND — they live in a
public GitHub repository, not on this machine.

## 1. The find

`math\scratch\collatz_STATE_ref.md` is a byte-identical copy (modulo CRLF) of
`docs/STATE.md` in **github.com/1337isnot1337/collatz** (author: Cinna Davis, MIT license,
~2,500 commits, actively developed by multiple agent lanes — README mentions "8 Opus lanes").

Its `../research/*.md` links resolve to that repo's `research/` directory. All 20 cited files
exist there; none exist anywhere under `F:\.dev`. Full clone copied to
`wall/` (23 MB: research/ 41,786 lines, docs/, scripts/, results/,
verification/).

| doc | lines | role |
|---|---:|---|
| lau-density-constants.md | 19,765 | Lau density-constant refinement (now $2^{2^{2^{32}}}$) |
| descent-or-merger.md | 9,686 | merger witnesses, inverse words, run arithmetic |
| first-descent.md | 5,579 | first-descent / coefficient-crossing analysis |
| left-to-solve-hypotheses.md | 2,880 | proofs for community-board hypotheses |
| bounded-merger-obstruction.md | 2,137 | CRT obstruction to bounded merger clocks |
| + 15 smaller docs | ~1,300 | carry-back-height, rational-cycle-minimum, etc. |

## 2. The complete program map (what exists now)

**Track 1 — first descent / descent-or-merger (1337-collatz).** Direct attack on the
conjecture: every n>1 either strictly descends below itself in bounded certificate depth or
merges with a smaller start's orbit (Hercher Lemma 9 / Angeltveit). State: depth-12 certificate
leaves 226/4096 classes; three merger tests cover 82 → 720/36864 mixed classes remain for a
least counterexample; `bounded-merger-obstruction.md` proves NO fixed pair of clocks works
uniformly (CRT family n ≡ −1 mod 2^H, ≡ 1 mod 3^H). Machinery: inverse words, odd/even runs,
ternary/binary reserves, S-unit arguments, carry-back height ceilings.

**Track 2 — first coefficient crossing (de Jesús, `innerlightr-wq/terras-first-crossing`).**
Parity-word realizers; at first crossing ρ_j = 3^{q_j}/2^j < 1, descent iff
n(ρ_j^{−1}−1) > M_w with M_w < (#odd runs). Published: descent at crossing for ≤81 runs
(Thm 8, Zenodo 10.5281/zenodo.24247351); Weaver RS-143 extends to 86. A failure needs ≥87 runs
and ≥10.4 billion shortcut steps. (Consulted as a local copy at upstream HEAD 784c551;
not redistributed here — external third-party project, CC BY 4.0.)

**Track 3 — Lau density constants.** Refines Kenny Lau's explicit positive-density theorem
(arXiv 2610.02635, $2^{2^{2^{163}}}$) down to $2^{2^{2^{32}}}$ in the repo — density only,
not pointwise.

**Track 4 — rStation / stgoa / Left-to-Solve prior art.** 308 rStation papers + 466 stgoa
results + 243 left-to-solve board rows cataloged in `docs/prior-art/` — the repo's own
prior-art audit, including debunked proof claims (Halemane graph limit has a counterexample;
xrchz/CollatzLean had a soundness bug).

**Track 5 — math folder certificate (C8/Route A′).** Assembly positivity, Route A′ essentially
complete, ONE analytic input left (meander-survival bound). Missing bridge: "assembly
positivity ⇒ descent/CST" is proved NOWHERE — confirmed again in C8_ROUTE_A_PRIME_PROOF.md.

**Track 6 — mathSUB3 realizer floor (this workspace).** `one_defect_realizer` computes least
realizers of valuation words 1^U q 1^V — the SAME Terras/de Jesús realizer formalism
specialized to valuation words. Theorem A: exact stratum minimum ratio ρ* = log₂(4095)/21 =
0.5714117969775414, unique minimizer (U,q,V)=(11,5,5) i.e. m=4095. Conjecture B (positive-lift
zero-run bound) is the residual for the full one-defect problem; verified X≤4096.

## 3. The shared formalism

All tracks use the parity/valuation-word realizer picture: a word w of length j with s odd
steps has realizers n ≡ r_w (mod 2^j); T^j(n) = ρ_j n + E_j, ρ_j = 3^s/2^j. Descent at a
coefficient crossing is the inequality n(ρ^{−1}−1) > M_w. The one-defect word 1^U q 1^V is the
simplest nontrivial case; its least realizer size is governed by v2 of an exponential sum —
the object my Chim two-p-adic-log machinery bounds.

## 4. Fast-path assessment (honest)

No track is close to a complete proof; Collatz is a 90-year problem. Marginal-value ranking:

1. **Conjecture B** (mathSUB3): self-contained 2-adic digit conjecture, verified to X=4096,
   clean statement, existing machinery (Chim/isometry). Completing it finishes the ONE-DEFECT
   theorem — a real theorem, but a thin slice of Collatz.
2. **Descent-or-merger residuals** (1337): the actual conjecture, but the remaining gap is the
   hard core (unbounded non-descending orbits); swarm project with baroque conventions.
3. **Certificate bridge** (math): would connect Track 5 to descent but the bridge itself is
   the missing research problem, not a computation.
4. **Realizer floor → descent connection**: worth ONE focused investigation — whether the
   exact minimum ratio 0.5714 controls the coefficient-crossing descent inequality. If the
   one-defect floor is the extremal case of M_w bounds, Track 6 could feed Track 2.

## 5. Open question for direction

Which wall to push: (a) Conjecture B to finish the one-defect theorem; (b) probe the
realizer-floor↔coefficient-crossing connection; (c) engage the 1337 descent-or-merger
residuals; (d) something else.
