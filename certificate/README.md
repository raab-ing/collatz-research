# certificate/ — the stochastic certificate program

Rigorous results about the **stochastic model** of Collatz (random parity),
not about deterministic orbits. Read root `README.md` first.

## Orientation

**Start here:**
- `CERTIFICATE_HONEST_STATUS.md` — the honest audit: what passes, what the
  precise remaining gap is (the effective pinned local limit theorem)
- `CERTIFICATE_ASSEMBLY_V2.md` — the assembly roadmap
- `T1_EXTRACTION_PLAN.md` — the extraction critical path (where work stopped)
- `CURRENT_RESEARCH_FRONT.md` — consolidated research-front state

**The conditional certificate:**
- `CONDITIONAL_CERTIFICATE.md` / `CERTIFICATE_PROOF_SKELETON.md` — the record
- `C8_FINAL_PROOF.md` — authoritative rate-proof document (gamma=1, margin 17.5x)
- `C8_CLOSING_THEOREM.md`, `C8_SUBLEMMA_PROOFS.md`, `C8_GAMMA1_RATE_PROOF.md`,
  `C8_MARKED_LLT.md`, `C8_ROUTE_A_PRIME_PROOF.md` — the C8 line
- `RATE_LEMMA_PROOF.md`, `G1_REPAIR_DEFERRED_RENEWAL.md` — analytic inputs
- `CERTIFIED_ERROR_ANALYSIS.md` — rigorous FP error budget

**The extraction frontier (newest work):**
- `TARASOV_HIT.md` — the literature hit (arXiv:2610.33612 is exactly our object)
- `D2_STIRLING_MEMO.md` — free kernel expansion, coefficients verified
- `D3_ASSEMBLY_SKELETON.md` — assembly mechanism (finite-support vanishing)
- `ASSEMBLY_VALIDATION.md` — end-to-end numerical closure of the leading term
- `T3_SCOPING.md` — record-locking/boundary sensitivity measurements
- `EXACT_RECORD_ENUMERATION.md`, `CERTIFICATE_UNIFORMITY_TARGET.md` — exact
  combinatorics + record-locking
- `ASTRA_ROUND3_BANKED.md`, `ASTRA_ROUND4_BANKED.md` — verified round syntheses
- `QUESTION_ROUND4.md`, `QUESTION_ROUND5.md` — the external-consult questions
- `routeA_*.md`, `rt_*.md` — the Route A' renewal proof line
- `irrational-bridge-*.md`, `two-point-bridges.md` — bridge analysis inputs
- `SL-E.md` + `SL-E-HANDOFF.md` — the finite first-return matrix input
  (read the handoff first — its caveats are load-bearing)

**Pipeline + verification scripts:**
- `reproduce_certificate.py` — one-command reproduction
- `dd_irr_scan.py` / `dd_rat_scan.py` — TRUSTED double-double scan references
- `cert_crosscheck.py` — independent numpy cross-validation
- `verify_*.py` — the extraction program's exact-verification evidence suite
- `data/` — scan artifacts and certified density computations

WARNING: never trust single/double-precision scan output beyond length ~30000.
See root `AGENTS.md` numerics postmortem.
