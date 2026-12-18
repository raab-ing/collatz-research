# Certificate proof skeleton — scan-only nonvanishing certificate
(consolidated 2026-12-11, Updates 24-47; supersedes meander-based architecture)

## THEOREM TARGET
Nonvanishing of the resonance assembly A(k) = sum_s (s-1) R(s) Psi(s) Phi_{k,s},
via dominance: the s=3 term stands out from the tail by measured margin +0.032.

## REDUCTION CHAIN (all links validated numerically, exact arithmetic)

### Layer 1 — dominance algebra [DONE, measured]
margin +0.032 robust across layers k=485..15241; certified intervals loose
(+-10-20%) suffice. raw measured margin equals certified-style margin because
convergence remainder is ~1% of margin.

### Layer 2 — saturation lemma [THE single remaining proof obligation]
  sum_{k'>k} |Phi_{k',s} - Phi_{k,s}| < margin, s=3..25
MEASURED: magnitude decrements contract at power q~2.2 in scan length
(15 consecutive intervals consistent, Update 46); tail beyond largest layer
order 0.001-0.004 — slack 10-30x. SUFFICIENT TARGET: any exponent > 1.

### Layer 3 — positional mechanism [DONE, measured]
memory accrual anatomy fully measured and validated to exact integers:
- edges frozen exactly (positivity forcing, Update 35); left/right edges
  distinct frozen objects, ratio 2.17 stable
- middle converges without vanishing; density exponent drifts 1 -> 3/2
- lattice coset structure: heights on alpha-cosets, one lattice point per
  strip, exact zeros (Update 36)
- mass distributions classical meander-shaped modulated by cosets (Update 38)

### Layer 4 — chain structure [DONE, measured; asymptotics REFINED]
positive bridge chain has universal frozen height kernel P(digit1|h):
- exact forcing in strip h<=1 (P=1): THE STRIP IS THE FORCING REGION
- smooth interpolation to bulk rho at height infinity
- K(h,r) = Kinf(h) + c1(h)/r + c2(h)/r^2 + ... : EXACT 1/r finite-size law
  (residuals ~1e-10, r in [300,3600], all bridges pinned h_end=0.8287)
- Kinf(h) = rho + C/h + O(h^-2), C~0.36;  c1(h) ~ -rho*h
- layer-DIFFERENCES ~ c1*1054/r^2 hence the old "exponent ~2.6" reading;
  the 1/r law is the microscopic origin of C8's power-2 increments
  (sigma^2 = beta = alpha-1 exactly; see CURRENT_RESEARCH_FRONT front-A update)

### Layer 5 — cancellation structure [DONE, measured; algebra OPEN]
increments are exact cancellations: gross terms stable +-5.2, net fraction
halves per interval (11.8% -> 3.5% -> 1.8%). Saturation = progressive
cancellation tightening, never asymptotic smallness.

## THE OPEN ALGEBRAIC CORE (the proof, final form)
EXACT-IDENTITY CONJECTURE: the drift sum at shared positions and the
new-position accrual sum are linked by an exact identity (candidate vehicle:
memory cocycle Y(AB) = Y(A) + 2^{-H(A)} Y(B) applied to length extension,
possibly combined with reversal symmetry of exact-weight path counts).
The increments are the identity's residual; the contraction exponent is a
property of exact algebraic corrections.

## ROUTES TO CLOSE (ranked)
1. direct: exact cocycle/reversal algebra on exact-weight positive counts
   (finite combinatorics, the problem's home turf)
2. sufficient: prove decrement power > 1 via lattice local limit theorem for
   positive exact-weight paths with effective convergence rate (classical
   probability, one novelty: coset decomposition)
3. fallback: hybrid numerical-rigorous — certify interval arithmetic on the
   exact DP at large finite lengths + crude power-law tail (slack now 10-30x,
   needs only exponent > 1 with effective constants)

## WHAT IS PROVABLY NOT NEEDED (hard-won negative knowledge)
- meanders, harmonic functions, renewal theory, tightness theorems
- Tauberian finite-part machinery, non-self-adjoint resolvents
- heat-kernel crossover bookkeeping
- exact rates or constants anywhere (margin absorbs 10-30x slack)
