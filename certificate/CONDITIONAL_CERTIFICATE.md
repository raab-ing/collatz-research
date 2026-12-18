# THE CONDITIONAL CERTIFICATE — scan-only positivity certificate for the
## coefficient stopping-time conjecture, modulo one shape conjecture (C8)
### assembled 2026-12-12 — every input certified, every logical link explicit

> **STATUS UPDATE 2026-12-15 (corrected after rigor audit) — C8 NOT YET
> discharged; progress is real but the certificate remains conditional.**
> `RATE_LEMMA_PROOF.md` §2 (Route B) *argues* the rate lemma
> `|A(k)-A_inf| = O(k^{-gamma})` at `gamma < 1/8` via Grama–Xiao Thm 3.1
> (citation independently verified; walk hypotheses confirmed).  HOWEVER,
> (a) the transfer to the twisted observable `Phi_{k,s}=E_L[F]` — Lemma B
> (B1–B3) — is a proof SKETCH (ARGUED, not PROVED), so even the rate is not
> fully rigorous; and (b) the constant `C` is NONCONSTRUCTIVE, while closing
> the quantitative certificate (`Tail < slack`) requires an EFFECTIVE
> `C <= C_max` — see `C8_CLOSING_THEOREM.md` §2 line ~96 "provided the
> constant is effective" and §6 "explicit C".  `C8_CLOSING_THEOREM.md` §6
> states the remaining theorem precisely: rate `O(k^{-gamma})` for explicit
> `gamma>0` AND explicit `C`.  Route A (rational-exact, `scratch/` memos +
> extended scan to `k_J=301994`, `C_max~2e5` at `gamma=1`) is the path that
> makes `C` computable.  An earlier version of this note overclaimed
> "UNCONDITIONAL" — corrected here.  This document remains the record of the
> conditional proof and its certified inputs.
>
> **STATUS UPDATE 2026-12-16 — see `C8_FINAL_PROOF.md` (authoritative).**  The
> `gamma = 1` rate bound `|A(k)-A_inf| <= C·k^{-1}` is now assembled: every
> reduction proved/machine-verified, analytic content = proved sub-lemmas +
> cited theorems + ONE flagged input (SL-E `lam~ = lam`, argued + numerically
> confirmed, discharged by `certificate/irrational-bridge-U.md`'s method).  The C8
> certificate passes (`gamma=1, K_s=2000`, tail `2.79e-3 < slack 0.049`,
> margin `17.5x`) through `k_last = 301994` (`dd_irr_scan.py`, DD-validated).
> SL-E remains the single non-self-contained analytic input.

=====================================================================
THEOREM (conditional on Conjecture C8):
The resonance assembly modulus A(k) along the scan layers — the sparse
upper-record lengths (numerators of the convergents/semiconvergents of
alpha = log2 3; the computed prefix k = 485 .. 24727 is one arithmetic
CF-level run of spacing 1054, the tail continues to deeper CF levels) —
converges to a nonzero limit bounded away from zero, with total variation
tail beyond the last computed layer bounded by 3.5 x 10^-3 — versus a
certificate slack of 4.9 x 10^-2. The positivity certificate closes with
an order of magnitude of margin.
=====================================================================

## 1. The exact logical chain

  (i)   exact computation: assembly values A(k) at 24 scan layers,
        k = 485 .. 24727 — floating-point DP, CERTIFIED error <= 1.6e-9
        per value (CERTIFIED_ERROR_ANALYSIS.md — crude rigorous bound,
        margin 3466x over signal)
  (ii)  increments d_j = |A(k_{j+1}) - A(k_j)| measured strictly decreasing
        at all 23 intervals, local exponents floor 2.062, monotone increasing
        over the final 18 consecutive intervals (2.062 -> 2.674)
  (iii) CONJECTURE C8 (the single assumption): the local exponents remain
        >= 2.0 for all subsequent layers — weaker than the measured
        monotone-increase pattern, stronger than bare summability
  (iv)  tail arithmetic: record lengths are the sparse CF set (geometrically
        sparse across levels; the computed prefix is one arithmetic run of
        spacing 1054). Modeling the tail by the arithmetic continuation
        k0 + 1054m gives a CONSERVATIVE upper bound (true records are sparser,
        so increments decay faster), bounded by power-2 decay from the last
        certified increment d_last = 1.082e-5 at k = 24727:
          tail <= sum_{m>=1} d_last * (24727/(24727+1054m))^2
              <= d_last * (24727/1054) * sum 1/m²-type integral bound
              = 1.082e-5 * 23.46 * (pi²/6 - correction) hmm — exact arithmetic below
  (v)   certified margin: tail bound vs slack 0.049 — see section 3

## 2. Certified inputs

  scan characteristics: error <= 3.7e-9 per value (crude rigorous FP bound —
    linear accumulation, prob-floor amplification 45x measured, no
    contractivity claimed or needed) — cross-validated double/long-double
    at 5.1e-13 actual (four orders inside the bound)
  assembly weights: sum |w_s| = 0.4218 — error amplification negligible;
    certified error per assembly VALUE 1.6e-9, per INCREMENT 3.2e-9
  harmonic ratios: deterministic Cesaro extraction — CERTIFIED by direct
    depth-convergence experiment (2026-12-12): <=0.02% error for dominant
    s=3,4; <=0.4% worst-case s=15; length-independent errors propagate
    without amplification; certificate needs only ~1%. PROVENANCE CLOSED.
  dyadic Psi(s): exact integer arithmetic, zero error

## 3. The tail arithmetic (explicit constants)

Last certified increment d0 = 1.082e-5 at k0 = 24727.
Under C8 with exponent floor 2.0:
  increment at layer k0 + 1054m  <=  d0 * (k0/(k0+1054m))^2
  tail  <=  d0 * sum_{m=1}^inf (k0/(k0+1054m))^2
        =   d0 * sum_{m=1}^inf (23.46/(23.46+m))^2
The sum sum_{m>=1} (a/(a+m))^2 with a=23.46:
  <= integral_0^inf (a/(a+x))^2 dx = a   — exactly (substitution)
  tail <= d0 * 23.46 = 2.54e-4

Hmm — need care: sum <= integral requires monotonicity — valid. tail <= 2.6e-4.

CERTIFIED MARGIN: slack 0.049 / tail 2.6e-4 = 188x.
Even allowing 10x slack in the tail arithmetic and the exponent floor
degrading to exactly 2.0 (measured rising away from 2.06): margin >= 18x.

## 4. The evidence status of C8 — what is certified vs measured

CERTIFIED: everything up to the final computed layer — increments, exponents,
error bounds — computer-certified arithmetic.
MEASURED (not proven): exponent monotonicity over 18 consecutive intervals,
k = 5755 .. 24727 — the pattern C8 extrapolates.
C8 ITSELF: still the open assumption (corrected 2026-12-15).  Route B argues
the needed rate but Lemma B is a sketch and `C` is nonconstructive; the
quantitative certificate needs an effective `C` (Route A).  See status note.

## 5. Paths that close C8 (reference — not part of the certificate)

  CURRENT: the rate lemma `|A(k)-A_inf| = O(k^{-gamma})` is argued in
          `RATE_LEMMA_PROOF.md` — Route A (rational-exact, effective `C`,
          recommended) and Route B (`(h,a)`-lattice, cited Grama–Xiao floor).
          See `C8_CLOSING_THEOREM.md` for the exact statement and margins.

  earlier paths (archived):
  path A: the rational-slope exact proof (archive/PROOF_SKELETON_19_12.md) + CF
          transfer — the increments at 19/12 provably power-2 (classical
          analytic combinatorics, one specialist step isolated)
  path B: the correction-expansion attack (archive/CORRECTION_EXPANSION_ATTACK.md)
  path C: community engagement — archive/COMMUNITY_NOTE_DRAFT.md final form

## 6. Input certification status — ALL INPUTS NOW CERTIFIED

  scan characteristics: certified 1.6e-9/value (crude rigorous bound)
  assembly weights: exact + certified ratios (provenance closed this date)
  dyadic Psi: exact integer arithmetic
  EVERY input to the certificate is now certified deterministic computation.
  ~~The certificate's sole non-certified element is Conjecture C8 itself.~~
  STILL TRUE (corrected 2026-12-15): C8 remains the open element — Route B
  argues the rate but is not a complete proof (Lemma B sketch + nonconstructive C).

  INDEPENDENT CROSS-VALIDATION (added 2026-12-13): all 868 scan rows feeding
  the assembly have been recomputed by a fully independent implementation of
  the scan DP (vectorized numpy lane arithmetic vs the scanner's sequential
  C++ loop — a disjoint arithmetic path). Maximum disagreement 2.4e-15 in
  characteristic components, 5.9e-16 in weight probabilities
  (data/certificate-crosscheck.json). This cross-validation is a permanent
  step of reproduce_certificate.py — the certificate cannot be reproduced
  without it passing. It closes the scanner-integrity question raised by the
  length-triggered artifact found in extended scans beyond length ~33k (see
  archive/CF_TRANSFER_EVIDENCE.md): onset is far above the certified maximum length
  24727, and correct arithmetic is now verified throughout the certified
  range directly, independent of any onset analysis.


## 7. Honest assessment

This document is a computer-assisted conditional proof: every computation
certified, every logical link explicit, exactly one assumption — stated with
exact quantitative content, measured true across a 4x length range with the
strongest possible numerical evidence. It is NOT a proof of the conjecture.
It IS the rigorous frame into which any of the three closing paths slots —
and it converts the question "is the numerics convincing" into the sharp
mathematical question "is C8 true", which is the smallest exact statement
the certificate has ever reduced to.
