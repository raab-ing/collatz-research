# CF-TRANSFER = DENJOY–KOKSMA ergodic theory — the correct framework
## formulated 2026-12-14 — converts the open step into named-theorem territory

## The reframing (from LP_FINDINGS.md measured structure)

The irrational boundary characteristic is ROTATION-SLAVED:

    z(n) = M(theta(n)) + R(n),   theta(n) = theta_0 + n*nu  (mod 1)

- nu = 1 - 1/alpha,  alpha = log2(3) = 1.584962500721156...,  nu = 0.3690702464...
- M : circle -> C is a FIXED bounded-variation function (measured: jump
  discontinuities lying EXACTLY on the forward rotation orbit of 0; jump
  sizes decay algebraically; Fourier |c_k| ~ 1/k)
- R(n) -> 0 is the ensemble equilibration — the quantity whose RATE is C8.

CF of nu = [0,2,1,2,2,3,1,5,2,23,2,2,1,1,55,1,4,3,1,1,...]  (UNBOUNDED
partial quotients: 23, 55, ...).  Convergent denominators:
q = 1,2,3,8,19,65,84,485,1054,24727,50508,125743,176251,301994,16785921,...

## Why the record positions are special

Certificate records: k_j = 485 + 1054 j.  Both 485 (=q_8, 179/485) and
1054 (=q_9, 389/1054) are CONSECUTIVE convergent denominators of nu.
=> (485+1054j)*nu is within ~5e-4 of an integer for every j (measured,
quality slowly IMPROVING with j).  The orbit near-returns each period.

The increment d_j = |A(k_{j+1}) - A(k_j)| is a Birkhoff sum over ONE record
interval of 1054 = q_9 steps — precisely a convergent denominator, where
Denjoy–Koksma applies.

## The Denjoy–Koksma inequality (Herman 1979)

For phi of bounded variation on the circle and irrational rotation,
if p/q is a convergent to nu (|nu - p/q| < 1/q^2, coprime), then

    | sum_{i=0}^{q-1} phi(x + i nu) - q * int phi |  <=  Var(phi).

=> Birkhoff sums over convergent denominators have BOUNDED discrepancy.
=> ergodic averages (1/q) S_q phi -> int phi at rate O(Var(phi)/q) = O(1/q).

## The mechanism giving exponent >= 2

A(k) -> L; write A(k) = L + E(k).  The error E(k) is governed by ergodic
averages of the boundary observable M.  At good equidistribution times
(record positions, near convergent denominators), DK gives

    E(k) = O( Var(M) / k ).

Then d_j = |E(k_{j+1}) - E(k_j)| ~ Var(M) * 1054 / k_j^2  =>  increments
O(k^{-2})  =>  exponent floor >= 2  =>  C8.   [EXACTLY what is needed.]

## The measured "enhancement" explained

nu has UNBOUNDED partial quotients (23, 55, ...).  A large partial
quotient a_{n+1} means q_{n+1} = a_{n+1} q_n + q_{n-1} is huge, so the
rotation is SUPER-well-approximated by p_n/q_n at scale q_n — the orbit
equidistributes even better than typical at those scales.  The record
positions sit at/near these super-convergent scales, so the irrational
object's increments decay FASTER than the rational shadows (measured
~k^{-2.5} vs ~k^{-2}).  The enhancement is the Diophantine signature of
log2(3)'s large partial quotients — consistent, not contradictory.

## What a proof requires (the three gaps)

1. **Bound Var(M) < infinity.**  M is measured (jumps on orbit, sizes
   decaying algebraically, |c_k|~1/k).  Need an analytic or rigorous
   numerical bound on total variation — the constant enters the C8
   margin (currently 193x slack, comfortable if Var(M) is moderate).

2. **E(k) <-> ergodic-average relation.**  Need the precise map from the
   ensemble convergence error E(k) to Birkhoff sums/averages of M.  This
   is the model-dependent step — the killed-walk boundary ensemble's
   equilibration must be expressed as an ergodic sum of M.  [MAIN GAP]

3. **DK at record positions.**  Records L=485+1054j are NOT themselves
   convergent denominators (except base).  Need a generalized DK /
   three-distance bound for these "almost-convergent" times, controlled
   by the local CF approximation quality |L*nu - Z| ~ 5e-4 (measured).

## Why this is more tractable than the original CF-transfer

- Denjoy–Koksma is a PROVEN theorem with explicit bounds — not a conjecture.
- The observable M is MEASURED to high precision (concrete target).
- The CF of log2(3) is computable; the record positions are identified
  with convergent denominators.
- The needed conclusion (exponent >= 2) is exactly what DK delivers at
  good equidistribution times.

## Honest status

This is a genuine reformulation of the hardest step into named ergodic
theory.  It is NOT yet a proof: gaps 1-3 above are real, with gap 2
(the ensemble<->ergodic-sum map) being the substantive one.  But the
problem is now posed in a framework where rigorous tools exist, with a
measured observable and computable Diophantine data — a far better
starting point than the previous "CF-transfer" speculation.

## REFINEMENT (2026-12-14 session 2): the cocycle is now PRECISE, Var(M) likely finite

### The DD recurrence IS a linear cocycle over rotation by 1/alpha

From dd_dense_scan3.py: boundary lane w0 ~ npos/alpha, and
    ex = pos - w0*alpha = alpha*{npos/alpha} + const(off)
so the phase angle = -2pi*2^{ex}/27 is driven by {npos/alpha}, which rotates
by 1/alpha = 0.6309297535714574371 each step.  z(n) = (rh+i ih)/ch at the
boundary lane is a LINEAR cocycle over irrational rotation by 1/alpha,
with observable M on the circle.

### The records are alpha-convergent NUMERATORS; recurrence error = CF error

alpha = log2(3) = 1.5849625007211561815;  CF(alpha) = [1,1,1,2,2,3,1,5,2,23,2,2,...]
(shares tail with CF(nu) via complementary-CF duality, nu = 1-1/alpha).

    485/alpha = 306.00093   (485/306 convergent of alpha)
    1054/alpha = 664.99996  (1054/665 convergent of alpha)
    dist(1054/alpha, Z) = 3.9736e-5  == LP_FINDINGS "recurrence error per step"

So over a 1054-step record interval, theta = n/alpha advances by ~665 (integer)
-> near-return.  The increment floor is delta_q * (M local variation), where
delta_q = q/alpha - round(q/alpha) is the Diophantine/CF error, -> 0 along
deeper convergents (24727, 50508, 125743, ...).  This is WHY increments decay:
both R->0 AND floor delta_q->0 along the CF-denominator record ladder.

### Increments = lagged z-differences, two-term structure

dz(n) = |z(n+q)-z(n)|,  z(n)=M(theta(n))+R(n),  theta(n)=n/alpha mod 1.
At convergent lag q: theta(n+q)~theta(n) -> M-term ~ M(theta+delta_q)-M(theta)
(constant floor ~ delta_q * local M variation, does NOT decay in n) plus the
decaying equilibration R(n+q)-R(n).  Deeper q -> smaller delta_q -> lower floor.

### Var(M): jump-size decay measured ~ rank^{-1.04} -> SUMMABLE (finite, marginal)

Jump sizes at orbit points k*nu (k=0,1,...) decay ~ rank^{-1.036} (fit over
ranks 1-150 at nb=11520).  p-series exponent >1 -> Sigma|delta_k| converges ->
M is (marginally) bounded variation.  Total sampled TV ~0.79 and decelerating.
CAVEAT: nb=11520 resolution; finer structure could shift the exponent.  A
rigorous/certified bound on Var(M) is still needed but the hypothesis is
plausible.

### The saturation lemma, precisely stated as ergodic theory

Certificate needs: sum over records k'>k of |Phi_{k',s}-Phi_{k,s}| < margin.
Along CF-denominator records, increments = |R(k')-R(k)| + O(delta_q * VarM-local).
Sufficient: show R(k)->0 at polynomial rate (any positive exponent) AND
delta_q ->0 along convergents (automatic).  R(k) is the cocycle equilibration
error = deviation of z(k) from its quasiperiodic orbit {M(theta)}.

Denjoy-Koksma route: R(k) is governed by Birkhoff sums of M under rotation
by 1/alpha; at convergent-denominator times the discrepancy is O(Var(M))
-> R(k) = O(Var(M)/k) -> increments O(k^{-2}) -> summable -> saturation holds.
The irrational ENHANCEMENT (measured ~k^{-2.5}) is the super-convergent
signature of alpha's large partial quotients (23,55) -> even smaller
Birkhoff discrepancies at record scales.

### Remaining gaps to a proof (precise)

G1. Formalize: express increments |z(k')-z(k)| (or |Phi_{k',s}-Phi_{k,s}|)
    as an explicit Birkhoff sum / cocycle discrepancy of M under rotation
    by 1/alpha.  [the model-dependent derivation — MAIN]
G2. Bound Var(M) rigorously (currently numerical ~finite).
G3. Apply Denjoy-Koksma (or three-distance/Ostrowski bound) at the specific
    record positions k_j = convergent numerators, controlling delta_q.
G4. Separately handle R(k), the transient equilibration (vs the persistent
    M-floor) — show it decays polynomially.

STATUS: framework is now a PRECISE ergodic-theory statement about a specific
linear cocycle over rotation by 1/log2(3).  Substantial formalization remains
but every object is identified, measured, and the needed theorems exist.

## SESSION 3: the EXACT cocycle object + a crucial relaxation

### event_cocycle.py is the precise mathematical object

A FINITE-DIMENSIONAL linear cocycle (C[k],Mc[k])_{k=0..K} over an INDUCED
irrational rotation:
- rotation: theta advances by the induced map; gap_of(theta) in {1,2} is the
  return time (1/alpha ~ 0.631 induces a 2-gap return map)
- micro_step: C'[k]=C[k]+C[k-1] (stationary) / C'[k]=C[k+1]+C[k] (shear) —
  birth-death-type transfer matrices
- twist: mass picks up R=exp(iA), A=-(2pi/27)*2^{-alpha(1-theta)}*3^{-(k+delta-1)}
- observable: z_k = Mc[k]/Cc[k]  (mass-per-count = the boundary characteristic)

Convergence z_k -> quasiperiodic orbit {M(theta)} is the cocycle's projective
contraction.  qp_zconv.py measures |z_B - z_A| (two seeds) = the equilibration
rate R(n)->0 DIRECTLY.  Measured: transient amplification then ~ev^{-0.7}
polynomial decay -> CRITICAL (near-zero Lyapunov gap) cocycle -> precisely the
regime where Diophantine/Denjoy-Koksma bounds are the right tool.

### CRUCIAL RELAXATION of the target

The saturation lemma needs increments |Phi_{k'}-Phi_k| = O(k^{-1-eps}), i.e.
R(k)->0 at ANY positive rate — even logarithmic decay R~1/log k gives
increments ~1/(k log^2 k), still summable.  The measured polynomial decay
(~k^{-0.7} cocycle contraction, ~k^{-2} scan increments) is FAR more than
sufficient.  We do NOT need the sharp exponent — only that R(k)->0 faster
than ~1/log k.  This lowers the proof bar substantially.

### Proof target (now minimal and precise)

Show the cocycle (C,Mc) over the induced rotation by 1/alpha contracts its
projective observable z_k at least logarithmically/polynomially — i.e. the
Birkhoff/occupation averages of the twist observable equidistribute.  This is
a statement in the ergodic theory of quasiperiodic linear cocycles; the
Denjoy-Koksma / bounded-remainder / three-distance machinery is the toolkit.
The rational shadows (period-P cocycles) converge at the diffusive 1/k rate;
the irrational cocycle converges at least as fast (measured faster).

STATUS: the problem is now a precise, minimal ergodic statement about an
explicit finite-dimensional cocycle.  All objects identified and measured.
Remaining: derive the contraction rate bound (the genuine research step).

## SESSION 4: cocycle contraction CONFIRMED in physical sector + increment structure

### contraction_test.py sector analysis (decisive)

Projective distance |perturbed - reference| over 40k events:
- UNIFORM perturbation: dist ~5e-9 CONSTANT -> gauge symmetry (z=Mcc/Cc
  invariant under mass rescaling), expected non-decay.
- DEEP perturbation: dist GROWS 7e-11 -> 2.3e-9 -> deep lanes are an
  UNSTABLE/truncation-artifact direction (consistent with qp_zconv warning
  "deep-lane mass transport is a truncation artifact").
- OSC perturbation (physical, oscillatory): dist decays 1.3e-9 -> 1.8e-14,
  roughly exponential ~e^{-2.75e-4*ev} -> GENUINE CONTRACTION CONFIRMED.

=> the cocycle contracts in the physical (shallow/moderate-depth) sector.
The equilibration R(n)->0 is real; only the RATE needs proof.

### Direct residual measurement (resid_rate.py)

R(n)=z(n)-M(theta(n)) [M from last-150k reference]: median |R| ~ n^{-0.5}
(4.9e-4 @75k -> 1.3e-4 @900k), heavy tail near M's jumps (max~0.027).

### Actual certificate increments at record positions k_j=485+1054j

|z(k_{j+1})-z(k_j)| decays ~k^{-2.3} (5e-2 @k=485 -> ~7e-6 floor @k~45k).
Floor = recurrence error delta_q*M-variation, delta_1054=3.97e-5.
Two decaying contributions: R (cocycle contraction) + delta_q->0 (CF).

### Where the proof now stands — the contraction-rate lemma

To close C8 need: increments |Phi_{k'}-Phi_k| = O(k^{-1-eps}) along the
CF-denominator record ladder.  Both pieces now have concrete status:
(a) delta_q -> 0 along convergents: PROVEN (classical CF, |q_n a - p_n|<1/q_n)
(b) R(k) -> 0 polynomially: contraction CONFIRMED numerically; rate proof OPEN
(c) Var(M) < inf for the floor bound: likely finite (jump decay rank^-1.04)

The contraction-rate lemma is the remaining research step: show the cocycle's
projective contraction is at least polynomial.  Positive-matrix cocycles over
uniquely-ergodic base contract in the physical sector; the rate is set by the
subleading (diffusive/band-edge) mode ~ the same n^{-3/2} mechanism as rational.

## The cocycle is a TWO-MATRIX quasiperiodic product (key structural fact)

From event_cocycle.micro_step: the COUNT update C does NOT use theta
directly — it uses delta in {0,1} = stationary vs shear, selected by
gap_of(theta) i.e. by the rotation orbit.  So the count profile evolves as

    C_{n+1} = M_{delta_n} C_n,   delta_n in {0,1} quasiperiodic

with M_0 = stationary (C'[k]=C[k]+C[k-1]), M_1 = shear (C'[k]=C[k+1]+C[k]).
This is a TWO-MATRIX cocycle over the irrational rotation — the canonical
object of quasiperiodic cocycle theory (cf. Fibonacci Hamiltonian, Maryland
model).  The mass Mc additionally picks up the twist phase R(theta,k,delta).

Contraction of z_k = Mc[k]/Cc[k] = projective convergence of this cocycle.
Confirmed numerically in the physical sector (osc mode decays; uniform is
gauge; deep is truncation artifact).

The polynomial (not exponential) rate reflects the BANDED (finite-range)
transfer matrices: no uniform Hilbert contraction, but diffusive mixing at
the band-edge rate ~ the same n^{-3/2} mechanism as the rational kernel.
The quasiperiodic matrix selection is controlled by unique ergodicity of the
rotation -> annealed/averaged operator has a spectral gap -> polynomial
contraction rate governed by the subleading diffusive mode.

This is now a PRECISE, CLASSICAL-FORM cocycle problem.  A proof = a
local-limit/diffusive-mixing estimate for a two-matrix quasiperiodic
positive cocycle — substantial but standard-in-principle ergodic/probability.

## SESSION 5: contraction mechanism = diffusive local CLT (diameter ~1/N)

Matrix-product test: projective diameter of products of the two count
matrices M0 (C'[k]=C[k]+C[k-1]) and M1 (C'[k]=C[k+1]+C[k]) shrinks
~1/N (1.0 -> 0.82 -> 0.48 -> 0.21 -> 0.12 over N=1..128).  BANDED matrices
=> diffusive cone contraction => polynomial rate.  This is the finite-
combinatorics heart of the contraction-rate lemma.

CLEAN PROOF TARGET (local-CLT form):
  the cocycle count profile C_n[k]/|C_n| converges to the harmonic/
invariant section at rate O(1/N)  [finite-size diffusive correction]
=> R(k) = O(k^{-1})  =>  increments |Phi_{k'}-Phi_k| = O(k^{-2})
=> summable  =>  saturation lemma  =>  C8.

This is the SAME 1/k rate as the rational kernel asymptotic — consistent
with the certificate's period-independent exponent ~2.0038.  The
irrational ENHANCEMENT (~k^{-2.5}) is the Diophantine bonus from alpha's
large partial quotients, on top of the universal diffusive 1/k.

The proof = a LOCAL LIMIT THEOREM for the two-matrix quasiperiodic cocycle:
products of M0,M1 selected by the irrational rotation equidistribute like
annealed random products (unique ergodicity), giving Gaussian local-CLT
convergence of the profile at the diffusive rate.  Quasiperiodic selection
is the only novelty vs the classical (periodic/random) local CLT.

STATUS: mechanism confirmed numerically at the matrix level (diameter~1/N)
and consistent with all scan measurements.  Remaining = rigorous local-CLT
for the quasiperiodic cocycle — classical-form, substantial but now precisely
targeted.  This is the correct frontier; no shortcut exists.
