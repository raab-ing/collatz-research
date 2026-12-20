# External sibling project analysis — 1337-collatz vs our floor obligation

> **Attribution.** 1337-collatz is a third-party research project by
> **Cinna Davis**, MIT-licensed, at <https://github.com/1337isnot1337/collatz>.
> It is **not** part of this repository and is not redistributed here; this
> document is our own analysis *about* that external project. Files it
> references (`STATE.md`, `research/*.md`, `docs/prior-art/`) live in the
> upstream repository.

Date: 2026-12-17.  Source: the upstream 1337-collatz repository
(read-only mining; STATE.md + research threads + prior-art index).
Purpose: determine whether their pointwise (descent/merger/realizer-floor)
program closes, subsumes, or illuminates our open obligation
**`r_W > q_W/D_W`** (realizer floor for shell words) and the pointwise
bridge Q1.

## 1. Headline finding

**No thread states or proves our floor inequality.**  But three threads have
the *same logical shape* — "least positive representative of a word-defined
cylinder must exceed a threshold computed from the word's affine data" — and
their status confirms the obligation is a recognized open step, not a gap in
our formulation:

| Their thread | Their exact criterion | Status |
|---|---|---|
| `research/first-descent-universal-block.md` (mixed-suffix affine criterion) | `2^t(n−T^{a+t}(n)) = Pu + Q`, descent iff **`u > −Q/P`** — literally threshold `q_W/D_W` on least legal cofactor | Criterion PROVED exact; uniform "least cofactor exceeds threshold" step **OPEN** (they state: mixed suffixes can have `P>0, Q≤−P`, so least representatives may fail) |
| `research/first-descent-residue-reduction.md` | Word `w` realized by one class `n = r_w + k·2^j`; whole class descends iff `T^j(r_w) < r_w` when `3^s < 2^j` | Finite reduction PROVED; **no uniform bound on `j` or on `r_w`** — explicitly open (`T^8(7)=8` despite `243/256<1`) |
| `research/first-descent.md` §§4009–4138 | Subspace-Theorem floors: `log₂(x+1) > (1−ε)N` for words with ≤B maximal odd runs; `U·δ^{1/μ} > 2^{−εq}` for near-critical realizations | PROVED, asymptotic, **family-restricted** (bounded displaced-odd clocks / bounded runs) |

**Assessment**: their `u > −Q/P` and our `r_W > q_W/D_W` are the same
obligation in different coordinates.  Both sides have the exact criterion;
neither has the uniform inequality.  Their open step ("control exceptional
least representatives") is our open step.

## 2. What they have that we should import

**Subspace-Theorem floor machinery** (`first-descent.md` §§4046–4138,
`carry-back-height.md` eq. 97–100): the only *proved* route either project
has to least-realizer lower bounds.  Pattern: write the shifted endpoint
`3^p·t + C ≡ 0 (mod 2^n)`, bound the product of linear forms at places
`∞, 2, 3`, invoke the rational `p`-adic Subspace Theorem to exclude
exponentially-small `δ`, yielding floors `U > 2^{(1−ε)q}` or
`U·δ^{1/μ} > 2^{−εq}`.  Requirements: near-critical weight
(`Λ = 3^p/2^q → 1`), dominance margin `m − k·log₂(3/2) ≥ cq`, bounded
clock-group spans.  **If our `r_W` can be written as least `t` with
`3^p t ≡ −C (mod 2^n)` for word-computed `C`, this yields floor-of-our-shape
results for restricted word classes** — a concrete technique transfer worth
attempting on the shell words our 582 certificates cover.

## 3. Obstructions they proved that bear on us

- **`bounded-merger-obstruction.md` (PROVED)**: CRT family
  `n ≡ −1 (mod 2^A), n ≡ 1 (mod 3^B)` defeats *every* clock-bounded merger
  witness (`a ≤ A, b ≤ a+B`) — an explicit infinite family where no
  bounded-depth smaller-start merger exists.  Analogue: our floor inequality
  cannot be proved by any uniform bounded-depth realization argument.
- **`first-descent-residue-reduction.md`**: `T^8(7) = 8` with coefficient
  `3^5/2^8 = 243/256 < 1` — coefficient-crossing alone does NOT force descent;
  least representatives can evade.  Matches our own finding that the
  coefficient margin is necessary but not sufficient.
- **`carry-back-height.md`**: fixed-run merger ceiling `B^{log₂3+o(1)}` per
  STATE — proved ceiling on what bounded-run families can achieve.
- **"Dispersed words remain"** (STATE): their `log₂ U ≥ q − o(q)` floor only
  holds under bounded clock-grouping; unbounded displaced-odd counts open —
  the same structural limitation our `J*`/shell analysis hits.

## 4. Their gaps = our gaps (convergent evidence)

- No uniform bound on `j` / least representatives anywhere.
- No pointwise supply of smaller-start mergers: every merger result is
  finite-budget, density-one, or obstruction-side.  Repeatedly stated open:
  "finding a qualifying merger on each actual orbit remains open."
- No analogues of our 81-run theorem / dangerous-site / `J*` machinery —
  our shell-certificate layer is ahead of theirs on that axis.
- They have NO density ceiling problem (they don't do density) but equally
  no density results to leverage.

## 5. Concrete next actions from this mining

1. **Attempt the Subspace-Theorem floor transfer** onto our shell words:
   express `r_W` as a least residue `3^p t ≡ −C (mod 2^n)` and check whether
   the bounded-clock-grouping hypothesis holds for the 582 certified
   shells.  If yes → a *proved* floor-of-our-shape for a restricted class,
   strictly extending what either project has.
2. **Read `descent-or-merger.md` §"least inverse-residue representatives"**
   in full — flagged by the mining pass as containing "fractional clearance
   thresholds," the deepest relative of our floor shape; needs a targeted
   second pass (the file is very long).
3. **Cross-check their CRT obstruction against our shells**: does the
   `n ≡ −1 (2^A), n ≡ 1 (3^B)` family intersect any of our 582 certified
   word classes?  If a certified shell contains such a start, our
   certificate would be vacuous there — worth a computational check.
4. Feed their uncatalogued prior-art items (see
   `LITERATURE_SWEEP_2026-12.md` §5) into their `docs/prior-art/` per their
   AGENTS.md conventions — or keep the list here if we don't write into
   their tree.
