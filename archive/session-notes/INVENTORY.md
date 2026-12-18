# MASTER INVENTORY — `F:\.dev\math` — hand-verified, file by file
### compiled 2026-12-16 — post-merge layout (mathSUB/, mathSUB2/ inside math/)
### purpose: no duplication, exact capability map, fast-path analysis

Every readable file in the tree is listed here with a one-line content summary and
a status tag. Statuses:
  [PROVED] rigorous self-contained content       [CITED] correct use of published literature
  [VERIFIED] machine/numerically checked exact   [SKETCH] proof architecture, gaps named
  [OPEN] explicitly unfinished                   [NUMERICAL] evidence only, not a proof input
  [ARTIFACT] data/compute artifact               [HONEST-SCOPE] external work disclaiming Collatz

=====================================================================
## 1. ROOT DOCUMENTS (26 md) — the proof spine
=====================================================================

| file | content | status |
|---|---|---|
| README.md | front-door status: certificate PASS, Route A′ essentially complete | updated 12-16 |
| PAPER.md | the writeup: descent reduction proved; assembly defined; rate γ=1 modulo Lemma M; "not a proof of Collatz" — §5 | [SKETCH] |
| COLLATZ_PROOF_PROGRAM.md | classical reduction Collatz ⟺ descent; two missing statements named; NO mention of assembly anywhere | [PROVED for reduction] |
| CONDITIONAL_CERTIFICATE.md | conditional certificate record; all inputs certified; C8 still the open element (corrected 12-15) | [VERIFIED computation] |
| CERTIFICATE_PROOF_SKELETON.md | certificate logical skeleton | [SKETCH] |
| CERTIFIED_ERROR_ANALYSIS.md | crude rigorous FP error bounds, margin 3466× | [VERIFIED] |
| CONJECTURES.md | conjecture ledger | reference |
| LEAN_VERIFICATION.md | lean_cst status: affine algebra machine-checked | [PROVED fragments] |
| AGENTS.md | scanner numerics warnings; verification commands | operational |
| C8_CLOSING_THEOREM.md | why effective rate γ>0 closes C8: sparse CF records, tail arithmetic | [PROVED reduction] |
| C8_FINAL_PROOF.md | **authoritative C8 doc (12-16)**: γ=1 rate assembled; one flagged input P-LLT; certificate PASS 17.5×; Route A′ committed path | [SKETCH+VERIFIED] |
| C8_PROOF.md | Grama–Xiao citable route: GX Thm 3.1 gives γ<1/8 floor, constants nonconstructive | [CITED+SKETCH] |
| C8_GAMMA1_RATE_PROOF.md | the γ=1 assembled proof detail | [SKETCH] |
| C8_SUBLEMMA_PROOFS.md | SL-A…SL-E sub-lemmas | [PROVED/CITED mix] |
| C8_MARKED_LLT.md | the marked pinned LLT — the flagged input written out | [OPEN core] |
| C8_RATE_PROOF_ROUTE_B.md | smooth-mark Route B summary | [SKETCH] |
| G1_REPAIR_DEFERRED_RENEWAL.md | Gronwall repair via defective renewal | [SKETCH] |
| RATE_LEMMA_PROOF.md | rate lemma program R1–R3 + Lemma BC (rational identification at records — proved, machine-verified) | mixed |
| (4 checkpoint zips + .ots) | 12-15 snapshots of spine docs; .ots = opentimestamps proofs | [ARTIFACT] |

**KEY FACT FOR THE FAST PATH: nowhere in the tree is the implication
"assembly positivity ⇒ descent/CST" proved or even precisely stated.
It appears only as the abstract assertion of PAPER.md line 14.
COLLATZ_PROOF_PROGRAM.md does not mention the assembly at all.**

=====================================================================
## 2. ROOT SCRIPTS (86 py + 4 cpp + binaries) — computational machinery
=====================================================================

Scan/certificate pipeline:
  cst_memory_family_scan.cpp/.exe — lane DP scanner (UNTRUSTWORTHY beyond len ~33k, AGENTS.md)
  dd_irr_scan.py / dd_irr_scan_numba.py — double-double compensated scan, TRUSTED reference [VERIFIED]
  dd_rat_scan.py — rational-slope DD reference
  cert_crosscheck.py — independent numpy cross-validation (2.4e-15) [VERIFIED]
  reproduce_certificate.py — one-command certificate reproduction pipeline
  cst_scan_extend.py — scan extension pipeline (assembly track)
  audit_wk_big.py + audit_wk_big.npy/.log — large-scale audit (updated 12-16)
  verify_certificates.py, kernel_gf_exact.py, p4_gf_puiseux.py — GF/kernel exact checks

Core combinatorics (all mirrored in tests/):
  collatz.py, cst.py — accelerated map, trajectories, stopping times
  cst_stopping.py — ordinary stopping consequences of coefficient positivity
  cst_solver.py — z3 SMT adversarial witness search for counterexamples
  cst_necklace/necklace, cst_rotation, cst_inverse_rotation_law — necklace/rotation structure
  cst_inverse_bridge, cst_inverse_freeze, cst_inverse_defects, cst_inverse_layer_certificate —
    inverse realizer machinery incl. freezing [core of realizer-floor track]
  cst_one_defect.py — exact one-defect realizer machinery (Bezout lifts) [basis of my champion work]
  cst_boundary_carry/lift_digits/survivor — boundary inverse-lift exact recurrences [VERIFIED len 512]
  cst_periodic_inverse_limit.py — 2-adic inverse-limit audit tool
  cst_positive_fourier* (5 files) — Fourier characteristics of positive/critical ensembles
  cst_positive_paths/path_realizer/prefix_completion — positive-path enumeration
  cst_critical_* (rigidity, saturation, congruence, fourier) — critical-word structure
  cst_completion_*, cst_concat, cst_chain, cst_charge, cst_cellular, cst_dynamics,
  cst_inheritance, cst_joint, cst_lattice, cst_margin*, cst_placement, cst_recurrence,
  cst_renewal, cst_repetition, cst_residue_tree, cst_reverse_beta, cst_beta,
  cst_semigroup, cst_small_seed_verify, cst_symbolic, cst_tail, cst_terminal,
  cst_two_adic_series, cst_bit_exhaustion, cst_bezout_edges, cst_christoffel_margin,
  cst_cycle_count, cst_exceptional_layers, cst_history_packing, cst_htransition_measure,
  cst_meander_char, cst_normalized_transition, cst_uplift*, cst_variable_renewal,
  cst_visualize, cst_weight_state_exact, cst_word_count, cst_wrap —
  exact combinatorial/algebraic machinery of the parity-word/inverse-residue framework
  [supporting VERIFIED components]
  survival_*.py (4) — survival-probability numerics for Route A-lite

=====================================================================
## 3. archive/ — 67 md + artifact subdirs (artifacts/, bin/, code/, data/, tools/, visualizations/)
=====================================================================

THEORY CORE (the obstruction documents):
  INVERSE_RENEWAL_BRIDGE.md — exact first-crossing criterion r_W > q_W/D_W; "statistical
    Fourier cancellation alone cannot prove the required extremal realizer floors" [KEY]
  QUESTIONS_LANDSCAPE.md — seven questions; Q1 "THE wall"; "the pointwise gap remains the outer wall"
  ADVERSARIAL_REVIEW.md — honest audit: Fourier can't constrain least realizer; divergence open
  RESIDUE_REPULSION.md — pointwise gap x(ρ−1) > M; "residue windows = conclusion in disguise"
  EXCEPTIONAL_CYLINDER_SURVIVAL.md — infinite coefficient-positive mechanical survivor PROVEN to exist
  BOUNDARY_LIFT_ANALYSIS.md — exact carry recurrences; missing lemma c_t non-vanishing;
    memory constant 1/(6 ln2) proved; linear growth can't exclude inverse integer [KEY divergence doc]
  CST_ATTACK.md (5754 lines) — master attack log: §8 one-defect complementarity, eq.135 synthesis,
    §9.7 recursive reduction of critical gaps to one-defect collisions, §9.24 cyclic carry cocycle
  CURRENT_RESEARCH_FRONT.md — research-front log

CERTIFICATE-TRACK ARCHIVE (exploration history, mostly superseded or absorbed):
  ADDITIVE_MEMORY, ALTERNATING_ORBIT_THEOREM, CF_TRANSFER_EVIDENCE, COCOYCLE_ALGEBRAIC_GF,
  COCOYCLE_RATE_PROOF/COCYCLE_RATE_PROOF, COMMUNITY_NOTE_DRAFT, CORRECTION_EXPANSION_ATTACK,
  CRITICAL_FOURIER_PHASE_AUDIT, CRITICAL_MASS_ASYMPTOTIC, CST_RATE_PROOF, DENJOY_KOKSMA_FORMULATION,
  DISCRETE_RESOLVENT_THEOREM, ENDPOINT_GAP_LIMIT, ENDPOINT_RESONANCE_POSITIVITY,
  EXCEPTIONAL_LAYER_ANALYSIS, EXCESS_MEMORY_DECOMPOSITION, FREQUENCY_FAMILY, GRAMAXIAO_C8,
  HEAT_KERNEL_ATTACK, HYBRID_CERTIFICATE_SPEC, KERNEL_SPECTRAL_THEOREM, LEMMA_E_RIGOROUS,
  LEMMA_LADDER, LITERATURE_DK_MAP, LITERATURE_REVIEW, LP_FINDINGS, MEANDER_EDGE_ARCHITECTURE,
  MEMORY_FAMILY_SCAN, MONOTONICITY_ANALYSIS (withdrawn), MO_QUESTION_DRAFT, OPERATOR_FORMULATION,
  PAPER_DRAFT, PAPER_SHADOW_THEOREM, POWER_THREE_RESONANCE (exact affine identity),
  PREFIX_MEMORY_FACTORIZATION, PROOF_SHADOW_THEOREM, PROOF_SKELETON_19_12, PROOF_SKELETON_MEMORY,
  QP_COCOYCLE_FINDINGS, QUESTION_FOR_REVIEW, RATIONAL_C8_PROOF, RATIONAL_EXACT_C8,
  RATIONAL_KERNEL_DERIVATION, RELAXATION_TAIL_ANALYSIS, RENORMALIZATION_PROGRAM/TESTS,
  S1_CANCELLATION_THEOREM (PROVED exponent-5/2 cancellation for periodic family),
  SECTION_EQUATION, SPECTRAL_ANALYSIS, TERMINAL_DYADIC_SUMS (exact ninth-root structure),
  TERMINAL_EDGE_POSITIVITY (conditional), TERMINAL_GAP_DECOMPOSITION, TRANSFER_OPERATOR_ANALYSIS,
  pp2b_draft, step3_proof_draft

=====================================================================
## 4. scratch/ — 70 md + subdirs — Route A-prime completion program + literature integration
=====================================================================

ROUTE A-prime PROOF DOCUMENTS (updated 12-16, the active front):
  routeA_induction.md — bivariate renewal induction architecture
  routeA_upper_proof.md — c_{L,y} <= M L^-3/2 G(y), M~2, bases verified 0.8255 [PROOF-ish]
  routeA_lower_proof.md — mirror lower bound m=0.65, L>=2000, exact DP bases [PROOF-ish]
  routeA_two_term_proof.md — two-term expansion via Cauchy argument [SKETCH per my audit]
  routeA_ET_proof.md — ET via boundary local time, kappa_z renewal refuted [SKETCH]
  routeA_assembly.md / routeA_assembly_spec.md — assembly + target spec
  routeA_constants.md — empirical constants (~5 vs needed 56) [NUMERICAL]
  rt_rate_proof.md / rt_sublemmas.md — second-order pinned LLT skeleton + sublemmas

SUPPORTING MEMOS (all certificate-track): A_lite_survival, Jfraction_survival, R1c/R1d, R2_slope,
  c_tail_ch, cfe_pinned_periodic, cocycle_route, cycle_lemma_memo (cycle-lemma bypass REFUTED),
  det_formula/pllt/rate, dtw_verification, effective_pinned_llt, ergodic_sum, exact_formula,
  fk_rate, gamma1_rate, gf_kernel, gf_route, gwve_citation, lemmaB_rigorous,
  main_agent_verifications (GX verified line-by-line), matrix_cocycle, mobius_cocycle,
  operator_rate, pdet_proof, pinned_llt_memo/proof, quasiperiodic_factor, quasistationary,
  r1c_uniformity_proof (RESOLVED), rate_constants_target, renewal_recursion,
  sig_rate, sigma_sturmian, slc_*, smooth_audit, smooth_reduction_verified (1e-13),
  survival_effective/findings, twist_bound, twist_kernel, u_bridge, u_expansion_audit
  (U-bridge passes audit — no fatal flaw), u_lemma_slc, wh_pllt, wh_resolvent

LITERATURE INTEGRATION (ref_* — the external-attack mirror):
  ref_left-to-solve-hypotheses.md (2880 lines) — harmonic-mass track; equivalence to full Collatz;
    capstone CONDITIONAL lower bound c*log2*N; upper bound missing [KEY]
  ref_forward-density.md — density survey incl. the ceiling argument [KEY]
  ref_stopping-times.md — Terras/Everett/Lagarias/Winkler/Elsenhans ledger
  ref_transfer-operator.md — falsifies external spectral-gap claim
  ref_cycle-dispersion.md — demolishes Parzy false cycle-exclusion
  ref_modular-determinants.md — corrected Karras-de Weger determinant formula
  ref_finite-orbit-statistics.md — orbit-statistics transfer
  collatz_STATE_ref.md — state digest citing research/ docs NOT present on this machine

subdirs: cocycle_route/, cycle_lemma/, gf_route/ (compute artifacts), surv_deep/, surv_x/ (logs);
  beatty.pdf (reference), dtw.html = Denisov-Tarasov-Wachtel paper (citable LLT source)

=====================================================================
## 5. mathSUB/ + mathSUB2/ (merged) — analytic engine + Lean scaffold
=====================================================================

mathSUB/irrational-bridge-U.md (836 lines) — second-order bridge survival expansion;
  passed adversarial audit; constants confirmed
mathSUB/irrational-bridge-ratio.md — ratio GF / natural-boundary analysis (moving pin)
mathSUB/irrational-bridge-smooth.md — smooth-mark expansion (Gronwall gap; repaired by G1 doc)
mathSUB/two-point-bridges.md — two-point walk bridge analysis
mathSUB/collatz-verify/ — Lean 4 + Mathlib scaffold: reduction machinery PROVED sorry-free;
  single hole Proof.lean — endgame receptacle
mathSUB2/SL-E.md (592 lines) — finite first-return matrix, complex-weight contraction [KEY analytic input]
mathSUB2/verify_sl_e.py — spot checks pass

=====================================================================
## 6. literature/ — external packages (all honestly scoped)
=====================================================================

cst-2026/terras-first-crossing-repo/research/ — the 81-run theorem ledger:
  RESEARCH_STATUS sec.11: nothing here solves any conjecture; J* PENDING (r_a=r_b=7);
  582 conditional shells; individual shell certs proved independent of J*
literature/terras-first-crossing/ — second copy
de Jesus preprints: realizer floors (one/two-defect machinery; Omega open);
  noteb1.pdf = Exact Realizer Congruences (expository);
  Beyond_Sturmian_Revision_4 = Bernstein-Lagarias periodicity bridge (divergence-adjacent);
  Collatz_Repetition_Obstruction = forward-repetition relaxation fails (negative)
hikawa_note2 + hikawa_programs — finite candidate-set verification d <= 10000, layer families
stop_at_drop(.tex/.pdf) + stop_at_drop_lean — van Tol/Winkler manuscript + Lean formalization
stern_brocot_v1_13 — huge Lean 4 formalization: cycle-exclusion, entropy barriers, Tao-bridge —
  explicitly do not claim a proof of the full Collatz conjecture
tao_density_v1_1 — Tao Remark 1.16 natural-density upgrade, Lean — density-1 only
realizer_verification — round-3 verification docs
1709src/ — arXiv 1709.03385 source: Deterministic Structures in Coefficient Stopping-Time
  Dynamics — finite-structure results, explicitly does not prove finiteness/equality

=====================================================================
## 7. tests/ (97) / lean_cst/ (5) / data/ (102) / visualizations/ (1)
=====================================================================

tests/ — unit tests mirroring every cst_* module; 338 passing
lean_cst/ — Affine, Block, Completion, Correction, TwoAdic: affine margin identity,
  concatenation correction law, 2-adic separatedness [PROVED fragments]
data/ — scan artifacts: memory-family-scan*, inverse-floor-layer*, boundary*, harmonic-ratios,
  assembly-track*, certificate-crosscheck [ARTIFACT]
visualizations/test-dashboard.html — test dashboard

=====================================================================
## 8. DEPENDENCY MAP + 9. FAST-PATH ANALYSIS
=====================================================================

STRUCTURE:
  COLLATZ = no cycles AND no divergence
    cycles  -> realizer floor r_W > q_W/D_W (pointwise, extremal)
                 -> one-defect << two-defect << inverse-orbit/merger (research/ docs ABSENT)
                 -> champion stratum A0=1 zero-lift: FLOOR >= 1/2 PROVED
                    [mathSUB3/chim_verify — the new effective theorem, 12-16]
    divergence -> c_t non-vanishing + tree completeness (2-adic digit wall)
    certificate track (C8, assembly Fourier positivity): Route A-prime essentially complete
      modulo mechanical writeups — BUT no proved bridge to the realizer floor exists

WHAT THE TREE ALREADY HAS — do not duplicate:
  * exact one-defect machinery incl. Bezout lifts (cst_one_defect.py, CST_ATTACK sec.8)
    — the champion theorem BUILDS ON it
  * certificate machinery to industrial strength — finishing it adds nothing to the logic
  * every needed negative result: cycle-lemma bypass refuted, repetition relaxation refuted,
    log-concavity withdrawn, scanner artifacts mapped

FAST PATHS RANKED:
  PATH 1 (RECOMMENDED) — extend the champion theorem up the one-defect ladder:
    (a) certify exact stratum minimum 0.57141 at (11,5,5) — same machinery, hours
    (b) positive-lift regime fold-in via the nested isometry recursion
    (c) general A0 — the q-uniformity wall; now with a proved finite-computation methodology
  PATH 2 — complete the certificate then face the bridge problem: mechanical but logically
    pointless — the assembly-to-descent bridge does not exist even as a precise conjecture
  PATH 3 — divergence c_t lemma: exact accelerated-Collatz-with-Sturmian-parity; no attack surface
  WILDCARD — the missing research/ documents (294+203 dangling refs): the inverse-orbit merger
    track is the only unreviewed material with real attack surface, IF it exists elsewhere


=====================================================================
## 10. GIT COMMIT 98ff2ea (2026-12-16 05:42) — post-inventory update
=====================================================================

Second commit 'Route A': complete the five mechanical writeups' — ALL
certificate-track, ZERO overlap with the realizer-floor/champion work:

  NEW: C8_ROUTE_A_PRIME_PROOF.md (283 lines) — the assembled Route A' proof:
    Lemma 1 renewal recurrence (proved+verified 3.5e-15)
    Lemma 2 kernel bound (Stirling write-up pending)
    Lemma 3 two-sided c bounds (RIGOROUS, M=2/m=0.65, L>=2000)
    Lemma 4 two-term expansion (PROOF COMPLETE, M_r<=55 effective)
    Lemma 5 ET moment (proved via local-time; kappa_q reduced to ONE
      classical C_M/sqrt(q) meander-survival bound — fluctuation theory,
      explicitly 'not a research wall')
    Lemma 6 K_s extraction + record freezing (L_s frozen per s)
    Certificate closes gamma=0.49 with ~2-4x margin at proof-loose constants
  NEW writeups: routeA_{Mr,kappaq,Fmin,record,basecase}_writeup.md + basecase.py
  Modified: routeA_induction.md, routeA_constants.md, lower_rigorous.py

HONEST BOTTOM LINE OF THAT DOC (unchanged): 'The full Collatz conjecture
additionally requires the pointwise bridge from this distributional rate
bound to individual integers (Q1) — a separate, still-open wall that this
theorem does not address.'

=> Certificate track is now a finished proof program pending one classical
analytic input. It does NOT advance the pointwise realizer floor — the wall
my champion-stratum theorem attacks. No duplication either direction.
