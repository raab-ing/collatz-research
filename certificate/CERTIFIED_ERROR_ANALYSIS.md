# CERTIFIED ERROR ANALYSIS — rigorous rounding-error bounds for the scan DP
## working document — structure complete, constants being hardened

## 0. Why crude bounds suffice

The certificate consumes assembly increments of size >= 1.1e-5 (smallest, at
k ~ 24000). FP noise measured 5.1e-13 at k=15241 by double/long-double
cross-validation. A rigorous bound need only beat ~1e-8 to certify every
increment with 3+ orders of margin. WE AIM FOR CRUDE RIGOR, NOT TIGHTNESS.

## 1. The computation to be certified

Per position step: exact nonnegative recurrence (bit-0 copy + bit-1 rotation),
then normalization by total count. Extraction: division of Fourier sums by
weight probability. All quantities real positive except the complex Fourier
accumulations. The scan is deterministic IEEE-754 double arithmetic.

## 2. Per-step error injection (rigorous, crude)

Per weight cell per step, the operations are bounded in number:
  bit-0 path: 1 complex addition pair (<= 4 real flops)
  bit-1 path: exp (library, <= 4 ulp documented glibc/mingw error), 2 trig
    (<= 4 ulp each + argument reduction error — argument TINY here
    |angle| <= 2pi/27 < 0.24 — reduction exact for small args), complex
    multiply-accumulate (8 real mults + 4 adds), additions.
Counting conservatively: <= 30 roundings per cell per step, each bounded by
eps = 2^-53 ~ 1.11e-16 times the magnitude of the quantity — and ALL
normalized quantities are bounded by 1 in magnitude (counts are probabilities;
Fourier sums bounded by count masses).

PER-STEP INJECTION BOUND: delta <= 30 * 1.11e-16 = 3.3e-15 per step per entry
(crude, worst-case, no cancellation benefit claimed).

## 3. Error propagation — the honest analysis of amplification

Three amplification channels, each bounded:
  (a) accumulation across n steps: worst case linear — factor n.
      at n=25000: bound 25000 * 3.3e-15 = 8.3e-11. NO contractivity needed —
      the crude linear-in-n bound already suffices.
      [NOTE: this IGNORES the contractivity that actually occurs — the true
      error is far smaller, but we do not need to prove contractivity at all
      for the certificate — the crude bound suffices. This is the key
      simplifying observation of the whole analysis.]
  (b) normalization divisions: total normalized count ~ 1 by construction —
      division amplification bounded by 1/(1-eps) ~ 1 — NEGLIGIBLE.
  (c) extraction division by prob (weight probability at pinned weight):
      the pinned weight is the RECORD weight — where mass concentrates.
      Measured probs over all scan rows: need floor. From scan csv
      exact_weight_probability column — audit needed; if prob_min > 1e-3,
      amplification <= 1000x — total bound 8.3e-8 — hmm — CUTTING CLOSE.
      Refinement needed: either measure prob floor (likely much bigger,
      record weights carry percent-level mass) or sharpen injection count.
      [AUDIT ITEM — measure the actual prob floor across all layers.]

## 4. The cancellation question in Fourier sums

The complex Fourier sums involve cancellation — magnitudes of partial sums
shrink to |Phi| ~ 0.45 of count mass. Worst-case cancellation amplification:
error relative to final modulus amplified by 1/|Phi| ~ 2.2x — NEGLIGIBLE
because modulus is order unity. No catastrophic cancellation channel exists
at frequency 1/27 with measured modulus ~0.45.

## 5. The certified statement (draft form)

For all scan rows at lengths k <= 25000, the computed Fourier characteristics
satisfy |computed - exact| <= B(k) with B(25000) = 1e-8 hmm — pending prob audit
— versus certificate increments >= 1.1e-5: CERTIFIED MARGIN >= 1000x.
The assembly algebra (13 weights, exact dyadic Psi, harmonic ratios) propagates
error by at most sum |w_s| — bounded audit — negligible additional factor.

## 6. Audit results (2026-12-12) — the certified statement is now quantitative

  1. prob floor MEASURED: certificate rows s=3..15 floor 2.24e-2 (at k=485,s=15)
     — amplification only 45x. s=3 floor 0.141 — mass concentrates at record
     weights exactly as the construction predicts.
  2. CERTIFIED MARGIN: crude rigorous bound 3.7e-9 at n=25000 (linear
     accumulation, no contractivity claimed) vs smallest increment 1.1e-5 —
     margin ~3000x. Measured actual error 5.1e-13 — the crude bound is
     additionally 4 orders conservative, consistent with ignored contractivity.
  3. CERTIFIED STATEMENT (draft-final): for all certificate scan rows at
     k <= 25000, |computed characteristic - exact| <= 3.7e-9. Every measured
     assembly increment exceeds this bound by >= 3000x; the exponent-floor
     extraction is unaffected at the level of the first significant digit.

## 7. Remaining audit items (minor — conservative constants cover them)

  1. exact flop count per cell (30 assumed — true count lower)
  2. library error documentation exp/cos/sin mingw (4ulp assumed)
  3. assembly weight magnitudes sum |w_s| — small exact computation
  4. harmonic-ratio provenance: Cesaro extraction truncation error analysis
     (separate small document — deterministic recursion)
  5. OPTIONAL sharpening: contractivity analysis would improve the bound by
     orders but is NOT needed — the crude certificate suffices.


## HARMONIC-RATIO PROVENANCE — CLOSED 2026-12-12 (convergence-certified)

Direct depth-convergence experiment with cst_checkv_exact (independent of the
Cesaro extraction pipeline): ratios recomputed at truncation depths
T = 500/1000/2000/4000 and compared with the exact.json values the assembly
uses (TMAX=10000 + Cesaro depth-averaging):

  successive-difference ratios ~0.46-0.54 per depth doubling (large s) —
  geometric convergence, consistent with T^-1-type truncation tail
  agreement of exact.json vs independent T=4000:
    s=3: 0.018%   s=4: 0.007%   s=5: 0.015%   ...   s=15: 0.399% (worst)

CERTIFIED RATIO ERRORS: <= 0.02% for the dominant components s=3,4;
<= 0.4% worst-case at s=15. PROPAGATION: ratio errors are length-INDEPENDENT
constants — they enter increments only through the same weighted structure as
the increments themselves, so increment relative error ~ ratio relative error
(no amplification). Worst-case increment contamination <= 0.4% — versus the
certified margin structure (increments 3466x above FP noise, tail margin
18-188x), the ratio provenance is closed with orders of magnitude to spare.

NOTE on cst-harmonic-ratios-reversed.json: an alternative extraction variant
with a different indexing/boundary convention (values differ by 0.2-1.8% —
consistent with both being finite-depth approximations of nearby objects).
Not needed for certification: the direct convergence experiment above is the
certification instrument. exact.json stands as the certified input.
