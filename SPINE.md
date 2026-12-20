# SPINE — honest inventory of the Collatz program

> **REORGANIZATION NOTE (2026-12-17 wind-down):** path references in this
> document were migrated to the reorganized layout at archival. For the record,
> the pre-reorganization layout mapped as follows: Mapping: certificate-track docs
> and `scratch/routeA*`/`rt_*` are now in `certificate/`; wall/attack docs in
> `wall/`; `scratch/` is now `archive/scratch/`; `tests/` is `verification/tests/`;
> `mathSUB/` memos are in `certificate/` and its Lean project in
> `verification/collatz-verify/`; `mathSUB2/SL-E.md` is `certificate/SL-E.md`;
> `mathSUB3` is dissolved — its documents are in `wall/` (parallel track) and
> `archive/` (process material); all third-party material (the 1337-collatz and
> terras-first-crossing external projects, paper copies, preprint sources) was
> removed in the final audit — those works are cited at their public sources
> (see `literature/README.md`).
> The status labels and mathematical content below remain accurate.


One-page map of what exists, what is proved, what is conditional, and what is
open.  Every entry carries its verification status.  Compiled 2026-…; this
document is the authoritative inventory — when in doubt, trust the linked
source over any summary.

Status labels: **PROVED** (machine-verified or self-contained proof) ·
**COND** (proved modulo a named open input) · **OPEN** (reduced to an explicit
statement, unproved) · **REFUTED** (argument known false, kept for record) ·
**MAP** (structural result/ceiling, not a proof step).

---

## A. PROVED results (real theorems)

Rows marked **[EXTERNAL]** are third-party theorems this program uses as
inputs/constraints — they are **not** results of this repository and their
documents are not redistributed here; they are cited with their upstream
sources. Everything unmarked is this program's own work.

| # | Result | Where | Verification |
|---|--------|-------|--------------|
| A1 | Route A′ two-term asymptotic: `c_{L,y} = L^{−3/2}[F(y,θ_L) + r]`, `|r| ≤ M_r L^{−1/2}` | `certificate/routeA_two_term_proof.md` | Cauchy argument; `c_S` cancels on θ-fibers |
| A2 | `ET_L → ET_∞` at rate `L^{−1/2}` (γ = ½) | `certificate/routeA_ET_proof.md` | uses A1 + κ_q bound |
| A3 | Killed-bridge bound `κ_q(s→y) ≤ C(θ)/q^{3/2}` (edge `q^{−1/2}` × survival `q^{−1/2}`) | `certificate/routeA_kappaq_writeup.md` | two-factor split PROVED; survival = classical fluctuation estimate (Kemperman/Dvoretzky–Motzkin), constant `C_M` not yet displayed |
| A4 | `M_r ≤ 55` effective; certificate constant chain `M_r→M_Λ'→K_ET→K'_s→C` | `certificate/routeA_Mr_writeup.md`, `routeA_constants.md` | arithmetic, margins tabulated |
| A6 | `F_min ≥ 0.65·G` | `certificate/routeA_Fmin_writeup.md` | one line from Lemma 3 |
| A7 | Record freezing: `L_s = phase·ET_∞(θ_{*,s},y_{*,s})` per `s` | `certificate/routeA_record_writeup.md` | empirical table recorded |
| A8 | Base-case tables reproduced exactly (`sup=0.8255`, `inf=0.7666`) | `certificate/routeA_basecase_writeup.md`, `routeA_basecase.py` | script, permanent |
| A9 | **Certificate closes**: `C(0.49) ≈ 3.3`, margin ~4–7× at proof-loose `M_r` | `certificate/routeA_induction.md`, `C8_ROUTE_A_PRIME_PROOF.md` | full chain; **COND on A3's `C_M` only** |
| A10 | **[EXTERNAL — de Jesús]** 81-run theorem: counterexample needs ≥82 maximal odd runs | Elias De Jesús, *terras-first-crossing* (CC BY 4.0; Zenodo 10.5281/zenodo.24247351) — upstream documents `research/EIGHTYONE_AUDIT.md` etc.; not in this repo | published theorem; its companion verifier (`verify_81_runs.py`, 31/31 checks) was run locally as corroboration — **not** an independent reconstruction |
| A11 | **[EXTERNAL — de Jesús]** J\* exhaustiveness — `K < J*` (582 shells unconditional) | same upstream project, `research/JSTAR_C6_CLOSURE.md` | direct finite enumeration reported upstream; not independently reconstructed in this repository |
| A12 | Mechanical boundary word exists, coefficient-positive forever | `archive/EXCEPTIONAL_CYLINDER_SURVIVAL.md` | one-line proof (`3^{w_t} > 2^t`) |
| A13 | Carry recurrence exact + endpoint/memory asymptotics (`M_t/w_t → 1/(6 log 2)`) | `archive/BOUNDARY_LIFT_ANALYSIS.md`, `cst_boundary_carry.py` | validated to length 512, zero failures |
| A14 | Density literature ceiling: density-1 results cannot reach all nonconvergent starts | analysis per the external 1337-collatz prior-art survey (upstream: github.com/1337isnot1337/collatz `docs/prior-art/forward-density.md`) | MAP — proven ceiling of that approach |
| A15 | **`c_t` non-vanishing lemma — CLOSED, verified** | `archive/CT_NONVANISHING_CLOSURE.md` + `archive/WEAVER84_INDEPENDENT_CHECK.md` | `b` Sturmian slope `log_3 2` + Weaver's uniform prefix-source bound `m(w) ≥ 2^{N/2−7}` ⟹ no positive integer realizes `b`; Weaver Thm 1 line-by-line verified 2026-12-17 |
| A16 | **Lemma BC — boundary coincidence at records**: at every certificate record `(k,d)`, irrational boundary `wα>n` and rational `wk>nd` have *identical* integer solutions `∀n≤k` ⟹ `A(k)=A_rat(k;d/k)` **exactly** | `archive/RATIONAL_EXACT_C8.md` §2–3 | proved for convergents (best-approximation argument, self-contained); **0 mismatches to k=301994** incl. semiconvergents (empirical; three-distance remark) — dissolves the `(h,a)` lattice obstruction, DTW applies verbatim, effective `C` trackable |
| A17 | **Unconditional rate floor**: `|A(k)−A_∞| = O(k^{−γ})` at `γ<1/8` via published Grama–Xiao Thm 3.1 | `archive/CST_RATE_PROOF.md`, `archive/GRAMAXIAO_C8.md` | cited theorem, nonconstructive constant — citable unconditional floor independent of Route A′ |
| A18 | **C8 at rational slope 19/12** + shadow theorem `Φ_t=Φ_∞+c₁/n+c₂/n²+O(n^{−3})` integer powers | `archive/LEMMA_E_RIGOROUS.md`, `archive/RATIONAL_C8_PROOF.md`, `archive/PROOF_SHADOW_THEOREM.md`, `archive/PAPER_SHADOW_THEOREM.md` | argued end-to-end; sole residue = numerically certified determinant `~1.17+0.70i` (~50× margin) + interval-arithmetic upgrade pending |
| A19 | `liminf F_k/C_{k−1} > 0` along strict upper records | `archive/CRITICAL_MASS_ASYMPTOTIC.md` | proved via Doney + cycle lemma |
| A20 | Terminal-edge factor `|B_∞| ≥ 0.0892324` (interval certificate) + endpoint Fourier coefficient mod 27 nonzero | `archive/TERMINAL_EDGE_POSITIVITY.md`, `archive/ENDPOINT_RESONANCE_POSITIVITY.md` | interval arithmetic; conditional on published Grama–Xiao lattice LLT |

## B. OPEN obligations (explicit statements, unproved)

| # | Statement | Where | Status |
|---|-----------|-------|--------|
| B1 | ~~**`c_t` cannot eventually vanish**~~ **CLOSED + VERIFIED** ⟺ `X = −Σ_j 2^{⌊j·log₂3⌋}/3^{j+1} ∉ Z_{≥0}` ⟺ no orbit has parity word `b` | `archive/CT_NONVANISHING_ANALYSIS.md` + `CT_NONVANISHING_CLOSURE.md` + `WEAVER84_INDEPENDENT_CHECK.md` | `b` is literally Weaver's lower mechanical word slope `β=log_3 2`, `ρ=0`; Weaver rStation-84 Thm 1 `|Φ(s)−y|₂ ≥ 2^{−14}y^{−2}` ⟹ no positive integer realizes `b`. **Independently verified 2026-12-17**: Lemmas 2–4 checked line-by-line (sound), residue formula `q_t=B(v)` matches exactly, rStation reviewer Accept + Fourier Wren no-gap inspection agree |
| B2 | **Realizer floor** `r_W > q_W/D_W` (pointwise) | `archive/INVERSE_RENEWAL_BRIDGE.md`, `archive/CST_ATTACK.md` §8.2/§9.24, `archive/REALIZER_FLOOR_B2_ANALYSIS.md`, **`archive/B2_MINR_REDUCTION.md`** (2026-12-17) | **OPEN** — reduced to **(★) `min_r(N)` super-polynomial** (see D.5). Proved bridges: `r_W ≥ min_r(k−1)`; threshold `= M_k/(3^{{kγ}}−1) = O(k^{C+1})` (`M_k=O(k)` via `α_i≤i/γ`, `{kγ}≥k^{−C}` Baker). Bubble premise refuted (audit k≤26: tall bubbles safe, argmin = small-realizer words). Prior structure: rigid word class (`d=⌊kγ⌋`), dangerous = `log₂3` approximants (J*), Weaver Cor-6 `D_word=o(√k)`, §10 corridor `W_t ≥ tγ − O(log(t/n))`, λ≈1.92<2 |
| B3 | **Pointwise bridge (Q1)**: distributional Fourier nonvanishing ⇒ extremal realizer floors | `archive/QUESTIONS_LANDSCAPE.md` Q1 | **OPEN** — "THE wall"; no document derives descent from it |
| B4 | Harmonic-mass upper bound: "conflicting upper bound or new restriction on paired marks" | external 1337-collatz analysis (upstream: github.com/1337isnot1337/collatz `research/left-to-solve-hypotheses.md`) | **OPEN** — conditional lower bound proved (`c·log₂N` divergence if counterexample exists) |
| B5 | Route A′ residual: display the classical constant `C_M` in the `κ_q ≤ C(θ)/q^{3/2}` survival bound | `certificate/routeA_kappaq_writeup.md` §3 | **ESSENTIALLY CLOSED 2026-12-17**: `C_M(C_g)` existence as finite `q`-independent constant is rigorous classical fluctuation theory (`P(bridge min≥−h)=C_M(h)/q·(1+o(1))`, `C_M=U(h)`·CLT-normalization, Feller/Spitzer/Baxter) → `κ_q≤C(θ,s)/q^{3/2}` unconditional, `ΣB_q` converges. Literal "O(1) good cyclic arrangements" claim was FALSE for real increments; correct object = expected bridge local time near min (`#good=#{S_k≤minS+C_g}`, `E[#good]→~12` for `C_g=1`). Only remaining refinement: displayed numerical `C_M` via Spitzer series (not a proof gap) |

## C. REFUTED / dead ends (kept for record — do not retry)

- `j − aα ≥ 1/a` argument — **REFUTED** (documented in the external de Jesús project's `research/RESEARCH_STATUS.md` §8 — upstream, not in this repo).
- Subadditivity of `T` (`cap(t) = 7/3 + 0.94⌊(t−8)/8⌋` step function) — **REFUTED**; bypassed by direct enumeration (A11).
- Memory-growth magnitude obstruction — **dead** (§5 of `BOUNDARY_LIFT_ANALYSIS.md`: critical rate is self-consistent).
- Lattice-cylinder extinction — **impossible** (A12: survivor exists).
- Density approach to full Collatz — **capped** (A14).
- Older certificate skeleton (`CERTIFICATE_PROOF_SKELETON.md`): dominance measured `+0.032`, saturation lemma was its open core — **superseded by Route A′** (A1–A9); kept as alternate architecture.

## D. What a complete proof requires (the honest gap)

Every track terminates at a **pointwise** statement.  Concretely, a complete
proof needs at least one of:

1. **B2 + coverage**: prove `r_W > q_W/D_W` for all realizer floors AND extend
   shell coverage beyond `K < J*` (currently `J* ≈ 1.26×10²²`, a bounded window)
   to all integers — plus handle orbits that never cross.
2. **Divergence coverage**: `c_t` is now closed (A15).  The never-crossing
   sub-case is reduced exactly to **(NC): every orbit's coefficient eventually
   drops below 1** (`τ(n) < ∞ ∀n` ⟺ `min_r(N) → ∞`; `archive/NEVER_CROSSING_REDUCTION.md`,
   floor `~2^{L^{0.6}}` computed to `N=546`) — still open, pointwise-equivalent.
   Remaining: crossing-non-descending orbits (B2 floor) + whether *every*
   divergent trajectory is captured (`EXCEPTIONAL_CYLINDER_SURVIVAL.md`
   "critical logical caveat") + non-mechanical boundary behaviors.
3. **B4**: the harmonic-mass upper bound — the only track claiming full
   equivalence to Collatz; its missing piece is a genuine research problem.
4. **B3**: the pointwise bridge — would connect Route A′'s proved distributional
   results to actual descent; no document derives it.

**Unified reduction (2026-12-17, `archive/B2_MINR_REDUCTION.md`):** items 1–2
now share a single pointwise core.  With `min_r(N) = min{m : τ(m) ≥ N}` (least
`N`-step non-crossing seed), proved bridges give:

- `B2 ⟸ min_r(k−1) > threshold(k)`, `threshold = M_k/(3^{{kγ}}−1) = O(k^{C+1})`
  (`M_k = O(k)` proved via `α_i ≤ i/γ`; `{kγ} ≥ k^{−C}` effective via Baker).
- `(NC) ⟸ min_r(N) > N^A` for **any fixed `A > 0`** — a never-crossing orbit
  satisfies `x ≥ min_r(N) ∀N`, so one polynomial lower bound forces `x`
  unbounded.

Hence **both B2 and (NC) follow from (★): `min_r(N)` super-polynomial** —
equivalently the realizers of the surviving cone never cluster below any
polynomial mod `2^N`.  Empirical `min_r ~ 2^{1.45·√N}` (**stretched
exponential**, corrected 2026-12-18 from an earlier `2^{N/16}` claim; the
records fit `f=log₂ min_r ≈ 1.45√N` robustly, equivalently extremal orbits
have `τ(m) ~ 0.45·(log₂ m)²`) gives vast margin; the obstruction is proving
the growth (the equidistribution wall, now in minimal form).  `min_r > poly`
is **equivalent** to a *sub-polynomial* max stopping-time bound
`T(M)=max_{m≤M}τ(m)=M^{o(1)}` (i.e. `τ(m)` smaller than every fixed power
`m^{1/A}`) — **not** polylogarithmic.  A polylog bound `τ(m)=O((log m)^p)`
is a *stronger* sufficient condition (it gives `min_r ≥ exp(cN^{1/p})`,
stretched-exponential), not an equivalent one — corrected 2026-12-19 after
external review.  Direction is one-way: `(★) ⟹ Collatz`, while Collatz
implies only the unquantified `min_r(N)→∞` (every orbit reaches 1 forces
finite crossing time; bounded `min_r` would give one fixed seed with
infinite crossing time).  `(★)` is an effective strengthening, not a
reformulation.  Realizer has a verified closed form in odd positions only:
`r_w ≡ −Σ_k 2^{o_k}·3^{−k} (mod 2^N)` (`REALIZER_ODDPOS.md`), reframing
`min_r > B` as a `2`-adic small-residue / inhomogeneous Diophantine
approximation problem.

**Sharpened 2026-12-18 (`TAU_CHI_REDUCTION.md`):** the B2 threshold is only
*polynomial* `O(k^{μ+1})` (`μ≈13.3` Rhin / our Baker `{kγ}≥k^{−C}`), so the
binding requirement is `min_r(N) > N^{μ+1}` — a **fixed polynomial**, *not*
super-polynomial.  `(NC)` needs only `min_r→∞`.  Reframed via **Terras'
coefficient stopping time conjecture `τ(n)=χ(n)` = exactly B2**; De Jesús
(arXiv:2611.00459v2) proves descent for `≤81` odd-runs, counterexample needs
`≥82` runs.  Manoharan (arXiv:2612.collatz-repeat-parity) confirms the whole
field hits the identical least-realizer/survivor-exclusion wall.  Target:
prove `min_r > N^{μ+1}` (equivalently `τ(m)=O(m^{1/(μ+1)})`), still open.

None of B1–B4 is a matter of more computation or writeup — each is an open
mathematical problem, several of which are Collatz-hard special cases.

**Audit note (2026-12-17, full archive sweep):** every archived document was
re-examined for a missed complete proof or an unmarked implication from the
certificate to descent.  Result: **no document claims or contains a complete
proof**, and **no document derives descent/CST from the assembly
nonvanishing** — `INVERSE_RENEWAL_BRIDGE.md` states explicitly that
"statistical Fourier cancellation alone cannot prove the required extremal
realizer floors," and the Lean scaffold (`verification/collatz-verify/`) has
exactly one `sorry`: `collatz_odd_descent`, the descent statement itself.
The certificate/distributional side is *further along than previously
credited* (A16–A20: Lemma BC, unconditional `γ<1/8` rate, rational-slope C8,
shadow theorem, terminal-edge certificate) — but that side was never the
bottleneck; the pointwise wall B3/B2 is unchanged and confirmed open by every
source including the workspace's own honest-status notes.

## E. Document map (which files matter)

**Read first:** `README.md` → `COLLATZ_PROOF_PROGRAM.md` → this file.

**Route A′ (renewal/certificate):** `certificate/routeA_induction.md` (master),
`routeA_two_term_proof.md`, `routeA_ET_proof.md`, `routeA_kappaq_writeup.md`,
`routeA_Mr_writeup.md`, `routeA_Fmin_writeup.md`, `routeA_record_writeup.md`,
`routeA_basecase_writeup.md`, `routeA_constants.md`,
`C8_ROUTE_A_PRIME_PROOF.md` (consolidated).

**Realizer-floor (external — de Jesús, terras-first-crossing, CC BY 4.0):**
`RESEARCH_STATUS.md`, `TRANSFER_THEOREM.md`, `EIGHTYONE_AUDIT.md`,
`JSTAR_C6_CLOSURE.md`, `SECOND_SHELL_THEOREM.md` — documents of the upstream
project consulted as constraints; not redistributed in this repository.

**Divergence/boundary:** `archive/EXCEPTIONAL_CYLINDER_SURVIVAL.md`,
`archive/BOUNDARY_LIFT_ANALYSIS.md`, `archive/CT_NONVANISHING_ANALYSIS.md`,
`archive/CT_NONVANISHING_CLOSURE.md`, `archive/WEAVER84_INDEPENDENT_CHECK.md`,
`archive/ADVERSARIAL_REVIEW.md`.

**External/sibling:** `LITERATURE_SWEEP_2026-12.md` (dated sweep log),
`SIBLING_PROJECT_1337.md` (1337-collatz mining vs our floor obligation).

**Landscape:** `archive/QUESTIONS_LANDSCAPE.md`, `archive/INVERSE_RENEWAL_BRIDGE.md`;
the external 1337-collatz density/hypothesis/stopping-time analyses consulted
are upstream at github.com/1337isnot1337/collatz (see `literature/README.md`).

**Companions:** the irrational-bridge method memos (`certificate/irrational-bridge-*.md`)
and the SL-E lattice proof (`certificate/SL-E.md`).  **External sibling project:**
Cinna Davis's 1337-collatz — descent/merger/density research repo with its own
prior-art audit — upstream at github.com/1337isnot1337/collatz;
see `wall/SIBLING_PROJECT_1337.md` and `literature/LITERATURE_SWEEP_2026-12.md` §1.
**External mirror:** `mathSUB3` (re-verification copy —
not part of this tree).

**Verification:** `python -m unittest discover -s tests -q` (96 files);
`cd lean_cst && lake build`; repo scripts per `AGENTS.md`.

---

*The program has real proved components (Section A) and a precise map of the
obstruction (Section B/D).  It does not contain a proof of the Collatz
conjecture, and no document should be read as claiming one.*
