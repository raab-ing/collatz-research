
## Refinement — mechanism is relaxation to a quasiperiodic bound profile

Depth-variance measurement: sqrt(var(k)) SATURATES ~2.6 (profile localized
near k~3), it does NOT spread diffusively.  So the ~1/N contraction is
RELAXATION of the cocycle state to a quasiperiodic section C(theta,k),
not free depth-diffusion.  Profile L1 distance to a fixed reference
OSCILLATES (rotation-slaved) -> the section is genuinely theta-dependent.

This is spectral criticality: the transfer operator's spectrum reaches the
top (band edge) -> polynomial relaxation ~1/N, the SAME n^{-3/2} meander
band-edge rate as rational.  Unique ergodicity of the rotation makes the
quasiperiodic selection equidistribute -> effective averaged dynamics.

## The viable rigorous route — CF-transfer of RATES (not states)

Finite-time cocycle STATES do NOT track between irrational rho and rational
p/q approximations (O(1) discrepant matrix choices per window -> O(1) state
difference).  BUT the long-time CONVERGENCE RATE is an ergodic-average
property: irrational and rational-p_n/q_n cocycles share the invariant
measure and gap statistics up to the Diophantine discrepancy, so their
rates agree up to a correction governed by equidistribution speed.

- Rational-p/q cocycle rate: ~1/n (kernel/Lemma E, proven architecture).
- Irrational rate = rational rate + Diophantine correction.
- Correction at CF-convergent record positions ~ |rho - p_n/q_n| ~ 1/q_n^2;
  CF denominators grow >= Fibonacci (and super-fast at partial quotients
  23,55 -> measured k^{-2.5} enhancement).  Sum over records CONVERGES
  automatically -> corrections summable -> increments inherit summability.

THE precise open lemma (L2'): bound the cocycle's projective contraction
rate uniformly in the rotation parameter rho near the CF convergents, with
modulus controlled by the Diophantine error.  I.e. a "stable cocycle"
property: contraction rate is locally constant in rho up to O(Diophantine).
This is the technical heart; it is ergodic perturbation theory for a
critical (band-edge) positive cocycle.

Status unchanged: genuine research, now with the correct mechanism
(critical relaxation to quasiperiodic section) and the correct transfer
principle (rates, via ergodic equidistribution + automatic Diophantine
summability).
