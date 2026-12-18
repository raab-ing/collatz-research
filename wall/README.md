# wall/ — the direct attack and the hardness map

The direct attack on the Collatz conjecture itself — and the precise negative
knowledge the program accumulated about why it is hard. Nothing here is a
proof of the conjecture; the most valuable content is the obstruction map.

## Orientation

**The wall itself:**
- `WALL_MAP.md`, `WALL_WHY.md`, `WALL_ATTACK.md` — what the wall is
- `TRACK_A_PROGRAM.md` — the divergence-wall attack program
- `EXPLOIT_LEDGER.md` — every exploit tried, with rigorous verdicts
- `COUPLING_LEVERAGE.md` — the single-orbit coupling mechanism (verified)

**Obstruction results:**
- `PERIODIC_PARITY_OBSTRUCTION.md`, `TRANSFER_OPERATOR_OBSTRUCTION.md`,
  `ABC_LINEAR_LOSS_OBSTRUCTION.md` — method-class impossibility results
- `GAP_MODULUS_EXPLORATION.md` — the pseudo-randomness measurements
  (equidistribution + Poisson extrema) any proof must overpower

**Reductions and realizer-floor work:**
- `REDUCTION_STRUCTURE.md`, `TAU_CHI_REDUCTION.md`
- `REALIZER_ODDPOS.md`, `MINR_GROWTH_SHAPE.md`, `STAR_MINR.md`
- `DENSITY_EXTENSION.md` — certified density results about actual Collatz
- `ORBIT_3FREE.md`, `VALUATION_RUN_THEOREM.md`

**The mathSUB3 parallel track (dissolved into this directory):**
- `COLLATZ_MASTER.md` — the parallel track's consolidated state
- `MEANDER_PROOF.md`, `MEANDER_BOUND.md`, `MEANDER_STRUCTURE.md`,
  `MEANDER_DEATH_MECHANISM.md` — the meander line
- `NOISE_LOCKING_THEOREM.md`, `NOISE_TETHER_REDUCTION.md` — noise locking
- `LIFETIME_ANCHOR.md`, `FIBER_ORBIT.md`, `G1_3ADIC.md` — anchor/fiber analysis
- `omega/ONE_DEFECT_ANALYSIS.md` — the one-defect floor: exact reductions +
  isometry theorem + the effective barrier quantified
- `chim_verify/` — the champion-stratum effective floor theorem + full
  computation record (exact integer/2-adic arithmetic)
- `OPENAI_MACHINERY.md` — assessment of the Witt-jet/adelic machinery line

**Compute tools:** scanner C sources in this directory and `scanners/`;
the verification-critical coupled scanners live in `verification/`.
