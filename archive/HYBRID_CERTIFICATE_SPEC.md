# HYBRID CERTIFICATE SPECIFICATION — exact requirements engineering
## what must be certified, with numbers, and the minimum theorem strength needed

> **STATUS (consolidation): SUPERSEDED as a standalone spec.** Its role is now
> filled by `CONDITIONAL_CERTIFICATE.md` (the conditional theorem),
> `C8_CLOSING_THEOREM.md` (the exact rate statement + corrected margins), and
> `CONJECTURES.md` (the numbered conjectures). The "n ~ 4697 / 24 layers /
> n_j = 481+1054j" figures below are from an earlier scan depth; the current
> computed prefix runs to k = 24727 over the sparse CF record set (see
> `C8_CLOSING_THEOREM.md` §2). Retained for the requirements-engineering
> reasoning (sections 3, 5) — the (c2) monotonicity idea evolved into Conjecture
> C8's monotone-local-exponent formulation.

## 1. The certificate object (from the reduction chain)

The scan-only certificate requires: the resonance-assembly error tail is bounded
by the dominance margin +0.032. The error tail decomposes over scan layers as

  Tail(j0) = sum over scan layers j >= j0 of (magnitude decrement at layer j)

The certificate closes if, for a certified j0: Tail(j0) < 0.032 minus certified
contributions hmm — with all finite layers up to j0 handled by exact computation.

## 2. Measured values (exact computation, validation-complete)

- magnitude decrements contract at exponent ~2.2 in length across 24 layers
- tail beyond largest computed layer (n ~ 4697): measured-estimated 0.001-0.004
- margin: 0.032 — slack factor 10-30x already at current computation depth
- memory-mean increments track the same exponent

## 3. The minimum tail theorem needed

A theorem of the form: for scan layers j >= J,
  |decrement_j| <= C * n_j^{-q}
with EXPLICIT C, q > 1, and J — no matter how crude C or how small q (any q > 1).

Note the slack structure: even q = 1.05 with enormous C plausibly closes the tail
because lengths grow geometrically (x1054/1054 per step) — the sum of n_j^{-q}
over the geometric j-progression converges with ratio 1054^{-q} per term hmm hmm

KEY ARITHMETIC: scan layer lengths n_j = 481 + 1054j hmm — nearly arithmetic in j!
the tail sum over j of (481+1054j)^{-q} converges for any q > 1 with rate
controlled by the arithmetic progression — pure exact analysis, no probability.
For q = 2.2 measured: tail beyond j0 ~ integral — explicit finite constants.

## 4. What must be certified computationally

  (a) exact decrement values at all layers up to j0 — interval arithmetic on
      the exact big-integer DP (machinery exists, needs interval wrapping)
  (b) the exponent fit: consecutive-interval exponents measured 2.19-2.26 —
      certify a LOWER bound q_min over the measured range
  (c) the tail transfer: an effective theorem converting the measured
      contraction into the infinite tail bound

## 5. The crux — what theorem is (c)?

Honest assessment: (a) and (b) are pure engineering. (c) is where mathematics
is irreducibly needed — SOME effective statement that the contraction cannot
reverse. Options in ascending strength:
  (c1) RIGOROUS crude bound: decrement_j <= polylog-or-power envelope from the
       lattice-walk structure — requires the spectral input (paths A)
  (c2) MONOCTONICITY theorem: decrements eventually monotone in j — measured
       true over 14+ consecutive intervals — if provable, the tail is bounded
       by geometric comparison with the measured exponent
  (c3) finite-certification-plus-extrapolation with explicit error propagation
       — weakest, arguably not rigorous mathematics but engineering evidence

(c2) IS THE KEY INSIGHT: if monotonicity of decrement contraction is provable
(or even monotone-EVENTUALLY with effective onset), the measured exponent over
the certified range propagates to the infinite tail with NO spectral theory.
Monotonicity may be far more tractable than the exponent itself — it is a
sign/ordering statement, not a quantitative one.

## 6. Immediate engineering backlog (no new mathematics needed)

  1. interval-arithmetic wrapper for cst_pinned_exact — certified bounds
  2. extend exact computation to layers j = 5..8 (n ~ 5751-8913) — brute force
     but bounded; each layer strengthens the certified exponent floor
  3. certified monotonicity window: verify decrement monotonicity holds over
     the extended range — turning (c2) from measured to certified-evidence
  4. write the certificate assembly document with the exact logical chain

## 7. The honest logical status this engineering produces

A certificate conditional on (c2)-type monotonicity — or, if monotonicity is
proven, an unconditional computer-assisted certificate. Either way the
reduction chain becomes fully explicit: every remaining assumption stated as
a single numbered conjecture with exact quantitative content.


## 8. Certification status update (2026-12-12)

RESOLVED: scanner build integrity (static linking — DLL shadowing was the only
issue). DEAD END DOCUMENTED: naive interval arithmetic on the iterative DP.
VALIDATED: double/long-double agreement 5.1e-13 max at k=15241, linear error
growth — noise 2×10^7 below the smallest increment. STILL NEEDED for full
rigor: contractivity theorem written out (Hilbert-metric contraction of the
normalized positive recursion), error-propagation arithmetic through the
assembly weights (small — 13 gap sums — exact or interval tractable), and
certified extraction of the exponent floor. The numerical evidence is at
certification quality in practice; the remaining work is the rigorous error
THEORY, not more precision.
