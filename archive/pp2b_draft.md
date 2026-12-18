# PP2b — working draft notes (not yet part of the proof document)
# uniform transfer of the coalescence branching — scratch analysis

Setting. Fix the companion formulation. g(H;z) generating function in z of
weighted paths, height coordinate H. Recurrence:
    z g(H+12) = g(H) - z a(H-7) g(H-7) - s(H)
a(H) -> 1 geometrically (rate q = 2^{-1/12} per unit H).

State X(H) = (g(H+11),...,g(H-7))^T in C^19. Then X(H+1) = M_H(z) X(H) + S(H)
with companion M_H(z) -> M(z) at rate q^H, uniformly for z in compact sets of
the punctured disc 0 < |z-z0| < rho.

Limiting eigenvalues lambda_i(z) = 1/w_i(z), w kernel roots. On the Hankel
contour portions needed (in-disk, angle near pi), the moduli split:
  growing:    |lam| > 1+gap   (11 of them, the 11 sub-unit-modulus w-roots)
  slow pair:  lam_1(z), lam_2(z) = 1/w_±(z) — the coalescing pair, modulus in
              (1-gap', 1) bounded away from 1 AND from the fast-decaying modes
  fast decay: |lam| < 1-gap''  (6 of them)

KEY STRUCTURAL POINT (the crux that must be handled):
the coalescing pair is INSIDE the unit disk — it is decaying but SLOWEST.
So the large-H asymptotics of any decaying solution are governed by the pair.
But the growing modes dominate naive forward products. The decaying solution
must be selected by a boundary condition at infinity — mathematically this is
a boundary value problem on the half-line, and the correct tool is not forward
PP but the construction of the decaying solution by FIXED POINT of a suitable
operator in the space of decaying sequences.

THE FIXED POINT CONSTRUCTION (the actual proof vehicle — cleaner than PP):
consider the recurrence written as a fixed-point equation. Given z with
|z| < z0 (strictly inside disc), seek g in l^2 (or weighted-l^1 with rate
between pair modulus and 1) satisfying the recurrence. Solve "forward in the
growing modes, backward in the decaying modes" — the standard exponential-
dichotomy / Lyapunov-Perron construction for nonautonomous difference equations
with asymptotically constant coefficients. The relevant classical theorem:

  ** asymptotically autonomous difference equations with exponential
     dichotomy of the limit equation persist under summable (here geometric)
     perturbations — the stable manifold theorem for difference equations;
     classical references: Coffman 1964, Benzaid-Lutz 1987, Elaydi's book;
     the parameter-uniform version follows because all constructions are
     convergent series uniformly controlled in z **

The solution decaying at infinity exists, is unique modulo scale, depends on z
analytically EXCEPT through the branching of the slow-pair eigenvectors.
Because the construction is a uniformly convergent series of analytic-in-z
terms in the punctured neighborhood, and the only nonanalytic ingredient is
the algebraic branching of the pair directions, the solution inherits the
Puiseux expansion in sqrt(z0-z). Then the boundary series — a finite linear
combination of solution values at low heights — inherits it too.

REMAINING GAPS in this sketch:
 G1. cite the exact uniform-dichotomy persistence theorem (Benzaid-Lutz or
     the parametric version) — bibliography work
 G2. the uniformity must extend to z ON the Hankel contour arbitrarily close
     to z0 — the contraction constants must be controlled as the slow-pair
     modulus approaches 1 — CRITICAL ANALYTIC POINT: at z0 exactly the pair
     modulus is 1/u* = 0.972 < 1 — STILL UNIFORMLY INSIDE — the unit-circle
     dichotomy never degenerates because u* > 1 strictly! The dichotomy gap
     measured min 0.0067 — positive uniformly — SO THE CONSTRUCTION IS
     UNIFORM UP TO AND INCLUDING z0 ITSELF. The only singularity is the
     pair's internal branching, not any loss of dichotomy!!
 G3. nonvanishing PP2c.

REALIZATION logged: because u* = 1.0288 is strictly real-positively separated
from the unit circle, the exponential dichotomy of the recurrence is UNIFORM
in a full neighborhood of z0 — no degeneracy anywhere. This is much stronger
than generic pulled-front situations and makes the entire construction
clean. The ONLY singular object is the algebraic branching of two eigenvalues
inside an otherwise uniformly controlled analytic machine.
