SUPERSEDED 2026-12-11 — see RELAXATION_TAIL_ANALYSIS.md.
The log-concavity route was withdrawn (direction error: increments are
log-CONVEX power-law type). Historical content below.

# MONOTONICITY ANALYSIS — why the decrement monotonicity lemma may be tractable

## 1. The generic relaxation argument

The scan decrements are turnover residuals of the relaxing edge (Updates 61-62).
For ANY linear relaxation system converging to equilibrium, the residual has the
modal form
  residual(t) = sum_i c_i lambda_i^t  (in continuous version: c_i e^{mu_i t})
and once the leading mode dominates — generically eventual — the residual is
monotone in sign and magnitude. EVENTUAL MONOTONICITY IS GENERIC for relaxation
systems; failure requires exactly tuned oscillating-mode interference.

## 2. The obstruction inventory — what could break monotonicity here

(a) complex eigenvalues — oscillating modes. Measured: the count operator has a
    degenerate spectral circle (phase families). BUT those are enumeration
    eigenvalues, not relaxation-chain eigenvalues — the phase families are
    residue-class rotation artifacts, projected out in the physical chain.
(b) lattice/coset quantization noise — heights quantized per position, so the
    "residual" is not smooth. BUT scan layers are CF-structured: the sampling
    is at arithmetic-progression points (j-step 1054) where the coset phase
    structure is CONTROLLED — the CF keystone means sampling phases are not
    generic but arithmetic — and measured noise is small and shrinking.
(c) the second real eigenmode — interference between top two real modes can
    produce at most ONE sign change — hence eventual monotonicity regardless.

## 3. The measured evidence for structural monotonicity

- 14+ consecutive monotone contraction intervals at large scale
- separable mode structure: single-mode dominance already visible (uniform
  contraction ratio constant in r) — the system is ALREADY in the leading-mode
  regime at certificate-relevant lengths
- noise small and shrinking in j — consistent with subleading-mode decay

## 4. Proof routes for the monotonicity lemma, ranked

  (m1) POSITIVITY/TP structure: if the relaxation operator is totally positive
       or sign-regular, eigenvalues are real and interlacing — monotonicity
       follows from classical total-positivity theory. Lattice-walk operators
       with skip-free structure are often sign-regular — CHECKABLE property.
  (m2) log-concavity chain: decrement monotonicity may follow from log-concavity
       of the enumeration sequences — and lattice-path counts are classical
       territory for log-concavity results (many exact theorems exist).
  (m3) direct comparison argument: the turnover bookkeeping is exact algebra —
       monotonicity might be visible directly in the exact cocycle residuals
       without any spectral input.

## 5. Honest assessment

The monotonicity lemma is the right target: it is plausibly provable by
CLASSICAL methods (total positivity, log-concavity) that do not require the
irrational-slope spectral theory at all. If it falls, the certificate closes
with measured-exponent propagation. The exponent value 2.2 vs 1 then needs no
explanation for the certificate — only for understanding.
