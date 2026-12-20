# Literature sweep — 2026-12-16/17

External check for anything new or missed: arXiv, GitHub, Research Station,
Left to Solve, ProofAtlas/Hexagon/Zenodo, OpenAI.  Cross-checked against our
own documents and against the sibling project's prior-art audit
(the external 1337-collatz repository by Cinna Davis — MIT license,
github.com/1337isnot1337/collatz — `docs/prior-art/`, snapshot Dec 6–16).

## 0. Process note (why this file exists)

Every finding below is recorded here so nothing depends on chat context.
`SPINE.md` is the status index; this file is the dated sweep log.  When a
sweep finds something actionable it gets promoted into `SPINE.md` §A/§B or a
dedicated analysis doc (as `CT_NONVANISHING_CLOSURE.md` was).

## 1. Sibling project discovered (was invisible to SPINE.md)

1337-collatz (Cinna Davis's external research repo — consulted then as a
local extracted copy, upstream at github.com/1337isnot1337/collatz) with ~20 `research/*.md` threads on
descent/merger/first-descent/density and a serious `docs/prior-art/`
operation: stgoa/collatz audited result-by-result (305 main results, 200 PRs,
independent Python replay), Left-to-Solve tree inventory (240 hypotheses,
166 open, each assessed), Research Station TSV through paper **307**,
proof-claims audits (found a concrete counterexample to AIDoctrine's
certificate axiom).  Its `docs/STATE.md` tracks a "Track-B density-factor"
audit building on Lau's theorem.  **This is the most active pointwise
(density→descent) attack extant and should be mined, not duplicated.**

## 2. Headline result of the sweep — c_t lemma CLOSED

Weaver rStation papers **84** (effective) and **85** (ineffective `11/6+η`),
Nov 2 2026: `|Φ(s)−y|₂ ≥ 2^{−14}y^{−2}` for every Sturmian word `s` of slope
`β = log_3 2`, every positive integer `y`, all intercepts/conventions.
Our boundary word `b` verified Sturmian (complexity `L+1`, Beatty
`⌊j·log_2 3⌋`, density `β`).  ⟹ no positive integer realizes `b` ⟹ `X ∉
Z_{≥0}` ⟹ `c_t` never stabilizes.  Full writeup:
`archive/CT_NONVANISHING_CLOSURE.md`.  **Status: closed modulo independent
verification of Weaver's draft** (elementary argument; audits reported).

## 3. New items since the prior-art snapshot (Dec 8–15, 2026)

| Item | Date | What it is | Relevance |
|---|---|---|---|
| arXiv:2612.19161 | Dec 8 | "Denominator-weighted thermodynamic formalism for the Collatz map" | Gibbs measures on valuation histories; integer interpretations via Haar transfer. New angle on our frequency/ensemble machinery. |
| arXiv ~2612 (size-gap graph) | Dec 12 | Power-saving sparsity `O(M^{1−δ})`, cofinite SCCs, acyclicity⟹Collatz reductions | Graph-theoretic; conditional implications only. |
| hexagonmath 2612.02463v1 | Dec 15 | Millner, "Fixed-time small-value counts for Collatz-type maps" | Power-saving fixed-time counts; one theorem Lean-checked. Density-side. |
| hexagonmath 2612.01860v1 | Dec 14 | Younso, "Individual first landings and joint passage times" | Landing-probability bounds + Lean finite descent estimate. |
| **arXiv:2603.11066v7** | Mar 2026, **rev Dec 14** | Chang (Stanford/QuadriumAI), "Exploring Collatz Dynamics with Human-LLM Collaboration", 233 pp | ~10¹⁴ experiments, 630 results, "Paradigm Exhaustion Theorem": every distributional→pointwise framework hits an irreducible obstruction. **Closest external statement to our pointwise wall.** Not peer-reviewed; treat claims individually. |

## 4. OpenAI check

`github.com/openai/math` — 752 manuscripts / 380 families / ~42% Lean,
internal-model outputs on open problems.  **Zero Collatz content** (full-text
grep of CONTENTS.md + history.md).  The only OpenAI-linked Collatz result
remains **Mazur's ProofAtlas paper (Sep 5, 2026, developed with OpenAI
Codex)**: fixed positive proportion reaches 1 within `10.46 ln n` steps,
Lean-checked — already in 1337-collatz prior-art, and superseded
quantitatively by Lau/AxiomProver (Oct, explicit `D_A` constant) which our
`lau-density` track builds on.

## 5. Gaps in 1337-collatz prior-art (uncatalogued as of Dec 16)

- **Angermund, arXiv:2506.19115** (Jun 2025) — two-operator calculus on
  arithmetic progressions; closed formula for seeds realizing a prescribed
  parity word + affine invariant forbidding infinitely many odd moves.
  Directly relevant to first-descent/parity-word work.
- **Monks, arXiv:2508.10153** (Aug 2025, v5 Nov) — `q`-analogs: conjugacies
  between `T` on `Z_2` and maps on `F_2[[q]]`; polynomial-orbit formulation.
- **arXiv:1110.3465v?** — "On the solution of the Collatz problem", revised
  Dec 2025, claims full solution.  Almost certainly flawed (LLN-style step);
  catalog as a claim to refute, not a result.
- **Kawasaki, arXiv:2502.20642** — fixed-point-theorem "application" to
  Collatz; the metric-space argument cannot deliver the conjecture.  Bogus class.
- **McKenna, "Ghost Cycles of the Syracuse Map"** (Mar 2026, Zenodo
  10.5281/zenodo.18949342; repo `mysticflounder/collatz`) — 2-adic periodic
  orbits + exceptional set; relevant to divergence track.
- **De Jesús papers** (already in `literature/cst-2026/`): "Beyond Sturmian
  Words" Rev 4 (periodicity conjecture for Sturmian + Rote sequences —
  antecedent of Weaver 84) and `noteb1` (realizer congruences, expository).
- **Claimed Lean proofs** (bogus-pattern class, catalog for the record):
  `adityabagchi2002-boop/...` (Dec 2025), `3me3/collatz-conjecture-proof`
  (Apr 2025), `Shinsuke-Hamaji/collatz-proof-lean4` (Oct 2026 — already
  audited in proof-claims.md: Tree3D gap identified).
- **Weaver paper 143 v1** — accepted Nov 14, 2026: improves first-coefficient-
  crossing bound 81 → **86 runs**.  Our J*/582-shell work used the 81-run
  version; the 86-run strengthening is catalogued in coefficient-crossing.md.

## 6. Density landscape status (unchanged ceiling, sharper frontier)

Best known: **natural-density-one** descent below every diverging `f(n)`
(Allikvere Zenodo v2 + Mazur ProofAtlas, Jul 2026; Tao v7 corrections
Jul 16).  Quantitative positive lower density: Lau/AxiomProver explicit
(`1/D_A`, `D_A = 2^{2^{2^{163}}}`-scale) + Shaik polylog-target refinement
(Oct).  Structural ceiling stands: density results leave a density-0
exceptional set that could contain all counterexamples — our §A14 MAP.

## 7. Action items

1. **Verify Weaver 84** — the load-bearing citation for the c_t closure.
   Its proof is elementary; an independent line-check (or Lean) makes the
   closure unconditional.  Candidate: replicate the state-counting +
   square argument, or commission review via the 1337-collatz replay pattern.
2. **Feed the uncatalogued items (§5) into 1337-collatz prior-art** — that
   repo's AGENTS.md wants prior-art in `docs/prior-art/` topic files.
3. **Mine `1337-collatz/research/`** — descent-or-merger, first-descent,
   carry-back-height threads are the live pointwise attack; compare against
   our realizer-floor `r_W > q_W/D_W` obligation before duplicating effort.
4. **Read Chang 2603.11066v7 §C** — the paradigm-exhaustion claim is the
   external analogue of our five-wall map; check whether its "irreducible
   obstruction" list matches ours or misses a route.

## Addendum 2026-12-17 — Niu, "Parity vectors and paradoxical sequences" (arXiv:2605.13886v1)

Directly on our framework (accelerated map, parity vector `V_j`, coefficient
`C_j=3^{q_j}/2^j`, coefficient stopping time `τ`, ordinary stopping `t`).

- **"Paradoxical" `Ω_k(n)`** = `T^k(n)≥n` with `C_k<1` = exactly our
  crossing-non-descending (B2) case. Their `R_w = r_w·2^k/(2^k−3^q)` descent
  threshold **independently confirms our `q_W/D_W` floor** — same critical
  `n`, different coordinates.
- **Theorem 4**: closed-form count `N_par(k)` of paradoxical sequences —
  simulation-free enumeration (their `max(0,⌊(R_w−n_w*)/2^k⌋+1)` per word).
- **Theorem 7**: bounded-length paradoxical sequences have density zero,
  explicit constant `C(K)=ΣN_par(k)` — density result, same wall as ours.
- **Theorem 9 (numerical)**: paradoxical reduced ratios `q/j` are
  best-approximation **convergents/semiconvergents/Stern–Brocot mediants of
  `log_3 2`** — the SAME "dangerous regime = approximants of γ" structure we
  found independently (our `J*`/upper-approximant set). Now cross-validated
  from the paradoxical side. Verified only `n≤10^7`, conjectured generally.
- Authors explicitly claim no progress toward Collatz/CST — consistent with
  our (★) wall: all their results are density/enumeration, not pointwise.

Net: independent confirmation of the B2 threshold formula and the
convergent-dangerous-regime structure. No new attack on (★).

## Addendum 2026-12-18 — mined 1337-collatz `research/` (action item 3)

Read `descent-or-merger.md` (9.7k lines), `carry-back-height.md`,
`bounded-merger-obstruction.md`, `first-descent-residue-reduction.md`,
`modular-returns.md`, `transfer-operator.md`.  Findings:

- **Same wall, second formulation.** Their induction route (Hercher Lemma 9 /
  Angeltveit): a least counterexample `n>1` must satisfy `T^j(n)=T^i(w)` for a
  positive `w<n` ("merger") or descend directly.  `first-descent-residue-
  reduction.md` is *literally our realizer framework*: for a length-`j` parity
  word `w` with `s` odds, starts form one class `n=r_w+k·2^j`, and if
  `3^s<2^j` the whole class descends iff `T^j(r_w)<r_w` — `r_w` is our `r(w)`,
  and "control the least representative" is our `min_r`.  They state the
  identical obstruction: *"no argument shows every start lies in a class whose
  least representative descends."*
- **Same decorrelation.** `modular-returns.md`: Everett's identity gives
  uniform displacement mod `2^k` on every parity class — *"supplies no
  information about its sign on positive integer starts."*  Matches our
  `corr(log r, height)≈0.06` obstruction.
- **Lower-bound constructions.** `bounded-merger-obstruction.md` builds
  explicit CRT progressions where *every* smaller visitor needs unbounded
  even-cost (`Θ(log N)`), first descent pinned at clock 59 — a constructive
  analogue of our exponential `min_r` growth.
- **Machinery we lack.** carry-back-height uses the rational `p`-adic Subspace
  Theorem + `S`-unit equations + dyadic-shadow/ternary-valuation bookkeeping,
  but only for **bounded run counts** — "no bound for a family of mixed
  witnesses with unbounded run count."  Same unbounded-`N` gap as our `min_r`.
- **Their transfer-operator note** debunks Janik's spectral-gap claim
  (`‖Af‖²/‖f‖²` ratio is `1/3`, not `1/9`); drift bound "remains open for an
  individual Collatz trajectory" — same conclusion as our
  `TRANSFER_OPERATOR_OBSTRUCTION.md`.

**Net:** two independent research programs (ours + theirs) plus the full
Terras/Lagarias/De Jesús/Manoharan/Niu/Weaver/Hercher/Angeltveit literature all
terminate at the identical pointwise statement — every orbit descends or its
least parity-class representative does.  The obstruction is confirmed
fundamental, not an artifact of either approach.

## Addendum 2026-12-18 (b) — corrected `min_r` growth law + Nashida bound

**Growth-law correction.** Refit `log₂(min_r)` vs `N` on
`cst-positive-inverse-floor-transitions-1e10` (23 record rows, `N`=survival
length, `floor`=`min_r`): log-log exponent `β≈0.50–0.55` stable on every
subset, `f/√N≈1.48` flat, `f/N`↓, `f/log₂N`↑.  So **`min_r(N) ~ 2^{1.45·√N}`**
— a *stretched* exponential (super-polynomial, beats every `N^A`; NOT the
`2^{N/15}` pure-exponential I previously claimed).  Inverting gives the
extremal stopping time **`τ(m) ~ 0.45·(log₂ m)²`** — quadratic in `log m`,
ruling out `τ~C·log m` (`τ/log₂m` drifts 6→13.8).  (★) is therefore *more*
comfortably true than stated, and needs only the weak `T(M)=o(M^{0.07})`.

**Nashida, "Strict improvement of the Terras-type bound"** (Zenodo
23019994, r7 Sep 2026): improves Lagarias Thm F — at most
`x^{1−c−ε}` integers `n≤x` have an orbit never dropping below `n`
(`c=1−H(1/log₂3)=0.05`), via **Bugeaud's bound for linear forms in two
`m`-adic logarithms** (`m=8`).  Still a *counting/density* bound on long-τ
integers — cannot see the least element `min_r`.  Same wall.

**Open sub-question surfaced:** `τ(n)>K` ⟺ `n mod 2^K ∈ S_K` (cone residues)
— a *union of residue classes*, so `{τ>K}` is exactly periodic and the count
`#{n≤M:τ>K}` is exact (`≈M·(λ/2)^K`).  Proving `min_r>K^A` = showing `S_K`
avoids `[1,K^A]` — the realizer arithmetic distribution, still the wall.

## Addendum 2026-12-19 (c) — external review: logical-status correction + Ridout pointer

An external mathematical review of the `(★)` formulation (full text in
session log) confirmed the obstruction is real but caught a **logical
overstatement** in our writeup, now corrected in `SPINE.md`/`STAR_MINR.md`:

- **`(★)` is one-way, not equivalent.** `(★) ⟹ Collatz` via the proved
  bridges, but Collatz implies only the *unquantified* `min_r(N)→∞` (finite
  crossing time per orbit; bounded `min_r` ⇒ one fixed seed with infinite
  crossing time). Collatz gives **no** growth rate. `(★)` is an effective
  strengthening, not a reformulation.
- **Sub-polynomial, not polylog.** `(★) ⟺ T(M)=max_{m≤M}τ(m)=M^{o(1)}`.
  Our earlier `τ(m)≲(log m)^{1+ε}` claim was wrong: super-poly `min_r`
  yields `τ(m)<m^{1/A}` for *every* `A` (sub-polynomial), and a polylog
  `τ=O((log m)^p)` is a *stronger* sufficient condition giving
  `min_r≥exp(cN^{1/p})`. Corrected.
- **Coverage caveat (valid).** Coefficient crossing alone does not imply
  descent; the never-crossing bridge needs the lemma that every divergent
  orbit yields a never-crossing tail or falls under the B2
  crossing-non-descent case.

**Closest existing technology identified:** Ridout / Adamczewski–Bugeaud
type `(p)`-adic approximation and irrationality measures for automatic or
morphic `(p)`-adic numbers. The realizer sum `r_w=−Σ_k 2^{o_k}3^{−k}` is a
lacunary `2`-adic series; if the cone realizers reduced to **one** critical
Beatty/mechanical `2`-adic limit, a finite effective irrationality exponent
for integer approximants would give exactly the needed `min_r` lower bound.
**Two obstacles remain:** (i) least realizers must be *proved* extremal/
mechanical rather than merely observed (champions ride the critical slope
but are algorithmically random — no proven extremality theorem); (ii) the
cone is a Cantor family of exponentially many branches, so a *uniform*
irrationality exponent over the whole family is required — no theorem of
that uniform kind is currently available. Net: still the same wall, but the
Ridout/Bugeaud `(p)`-adic-approximation framework is the sharpest known
reduction target and worth tracking.
