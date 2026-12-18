# CURRENT RESEARCH FRONT — 2026-12-21 (authoritative, supersedes prior fronts)

## The one-paragraph state

The certificate for the stochastic model has shifted in kind: it is now an
EXTRACTION program, not a research program. Tarasov's October 2026 preprint
(arXiv:2610.33612) contains exactly the pinned killed-walk expansion the
certificate consumes, in exactly the consumed regime (both endpoints near the
boundary), with integer-power relative corrections matching our numerics and
remainders faster than the certificate requires. Every other layer is either
verified (record-locking, fluctuation factorization, twist structure) or a
bounded verification task. No irrationality measure input anywhere. The wall
(divergent positive trajectories) is unchanged and now certified-hard;
Track B closed at 99.66833%.

## Active documents (read in this order)

1. CERTIFICATE_ASSEMBLY_V2.md — the four-layer roadmap, what is done/remaining
2. T1_EXTRACTION_PLAN.md — the critical path: effective constants, dependency
   chain, the import-vs-direct decision
3. ASTRA_ROUND4_BANKED.md — round-4 verification record (Wiener-Hopf exact,
   factorization exact, integer powers, precision bottleneck isolated)
4. TARASOV_HIT.md — what the paper contains and alignment with our numerics
5. CERTIFICATE_UNIFORMITY_TARGET.md — record-locking mechanism + control
   experiment (arithmetic factor caught at non-record lengths)
6. GAP_MODULUS_EXPLORATION.md / ASTRA_ROUND3_BANKED.md — wall state

## Verification scripts (round 4)
certificate/verify_unmarked.py (Wiener-Hopf exact 15/15), verify_factor.py
(rank-1 separability 5 decimals), verify_pinned38b.py (integer powers),
verify_twist.py (twist ratio integer-power convergence), verify_renewal_bounds.py,
verify_marked*.py (marked identity: single-term form fails, conventions open)

## Immediate next actions
  1. Scope the direct Bernoulli renewal-expansion route vs importing the
     Tarasov chain (T1_EXTRACTION_PLAN decision).
  2. If importing: extract Petrov LLT constants for the Bernoulli family.
  3. T3 writing: record-locking rigorous coupling (finite boundary agreement
     + displacement bounds).
  4. T4: twist insertion bounds once kernel constants exist.

## Do not re-litigate
  - mu(log2/log3) < 3: NOT needed anywhere (record-locking + Tarasov route)
  - kernel singularity analysis: bypassed, co-dominant obstruction circumvented
  - half-power terms: absent on lattice classes (finite-support mechanism,
    Tarasov Prop 3.2 even-i structure — matches numerics)
