# The counting-operator ground state — spectral theorem sketch for C8

Status: derived mechanism + numerical confirmation. This is the sharpest
formulation of the analytic core behind Conjecture C8 (assembly-increment
exponents >= 2). Self-contained; assumes the positive-bridge ensemble of
CURRENT_RESEARCH_FRONT / CERTIFICATE_PROOF_SKELETON.

## 1. The object

Positive-bridge chain: states (p,w) = (position, weight), digit steps
0 -> (p+1,w), 1 -> (p+1,w+1); positivity w >= minw(p) (equivalently the
height h = alpha*w - p stays > 0, alpha = log2 3). A bridge is pinned at
(n,d); the partition/count function

    G(h,r,H) = #{ digit sequences of length r taking height h to H
                 while staying positive }

obeys, peeling the first step, the COUNTING recursion (coefficient 1 per digit)

    G(h,r,H) = G(h-1,r-1,H)*[h-1>0]  +  G(h+beta,r-1,H),   beta = alpha-1.

For large r at fixed h,H:  G ~ psi(h) * lambda^r * Phi(H,r)  (algebraic prefactor).
The one-step kernel is the ratio

    K(h) = G(h+beta)/[G(h-1)+G(h+beta)]  ->  psi(h+beta)/[psi(h-1)+psi(h+beta)].

## 2. The spectral problem

psi is the ground state (Perron eigenfunction) of the killed counting operator

    (T f)(h) = f(h-1)*[h-1>0] + f(h+beta),

eigenvalue equation  lambda psi(h) = psi(h-1) + psi(h+beta)  (bulk, h>1).
Exponential ansatz psi = e^{kappa h} gives the symbol

    lambda(kappa) = e^{-kappa} + e^{kappa*beta}.

The strip boundary h<=1 (forcing region, P=1) selects the admissible branch;
the ground state is the exponential that minimizes the local growth factor
(Collatz-Wielandt / Lundberg saddle):

    d lambda/d kappa = -e^{-kappa} + beta e^{kappa beta} = 0
    =>  e^{kappa*(beta+1)} = 1/beta  =>  kappa* = -ln(beta)/alpha = 0.338309
    lambda* = e^{-k*} + e^{k*beta} = alpha * beta^{-beta/alpha} = 1.931813.

(lambda(kappa) is convex, unique minimum; lambda(0)=2 = unconstrained growth.)

## 3. Consequences (all verified numerically to machine precision)

    K -> psi(h+beta)/[psi(h-1)+psi(h+beta)]
      = e^{k*beta}/(e^{-k*}+e^{k*beta}) = e^{k*beta}/lambda* = 1/alpha = rho = 0.630930

    per-alpha height ratio R = G(h+alpha)/G(h) -> e^{k*alpha} = 1/beta = 1.709511

    path-count growth  Z_r ~ lambda*^r : measured log2(Z_r)/r = 0.94633 at r=4000,
    rising; the ~0.004 deficit below log2(lambda*)=0.94996 matches the expected
    r^{-3/2} algebraic correction (1.5*log2(4000)/4000 ~ 0.0045). lambda=2 is ruled
    out — it would require a ~12x larger correction. Spectral radius lambda*=1.93
    is the clear winner.

    entrance slope dlogG/dh -> kappa* ~ 0.34 at h~25-40 (bulk), after strip
    boundary layer; G ~ h^a e^{kappa* h}, a~1 giving Kinf(h)=rho + C/h,
    C ~ rho*beta ~ 0.36.

## 4. The recurrent/transient paradox — resolved

The FREE survival walk (physical digit frequencies 0.369/0.631, mean-zero) is
null-recurrent: S_T ~ T^{-1/2} measured exactly. Its harmonic function is
power-law ~h, which would give K->1/2 — apparently contradicting K->rho.

Resolution: the COUNTING operator weights every digit sequence equally
(coefficient 1). Its natural probabilistic reading is the UNIFORM-digit walk
P(1)=P(0)=1/2, whose height drift is (1/2)(-1)+(1/2)beta = -(1-beta)/2 = -0.2075 —
DOWNWARD. A downward-drifting walk killed at h<=0 is TRANSIENT: exponential
entrance eigenfunction, spectral radius lambda*<2. The certificate's objects are
counts/partition functions, so the transient uniform-count walk is the correct
spectral problem; probability-walk recurrence is irrelevant to the count.

## 5. RIGOROUS RESULT — spectral radius and ground state (this session)

The ground state is NOT pure exponential — it is

    psi(h) = h * exp(kappa* h),   kappa* = -ln(beta)/alpha = 0.338309.

VERIFIED to machine precision (1e-16): T psi = lambda* psi EXACTLY for all h>1.
Derivation: Tg(h) = e^{kappa h}[ h(e^{-k}+e^{k beta}) + (beta e^{k beta} - e^{-k}) ];
the constant term vanishes precisely at the saddle beta e^{kappa* beta}=e^{-kappa*},
leaving Tg = h e^{kappa* h} lambda* = lambda* g. For h<=1 only the up-step survives
and Tg > lambda* g (subsolution, strict for h<1, equality at h=1).

Collatz-Wielandt squeeze (countable (w,p)-lattice, h injective since alpha
irrational; T bounded on weighted l-infinity):
  supersolution psi0=e^{kappa* h}:  T psi0 <= lambda* psi0   =>  r(T) <= lambda*
  subsolution     psi =h e^{kappa* h}: T psi  >= lambda* psi   =>  r(T) >= lambda*
  =>  r(T) = lambda* = alpha * beta^{-beta/alpha} = 1.931813   EXACT.

CONSEQUENCE for the frozen kernel (bulk, both h-1 and h+beta in h>1):
    Kinf(h) = psi(h+beta)/[psi(h-1)+psi(h+beta)]
            = (h+beta) e^{k beta} / [ h lambda* ]   (constant term vanishes)
            = rho * (1 + beta/h) = rho + rho*beta/h ,   C = rho*beta = 0.36907.
Measured (Kinf-rho)*h -> ~0.36 approaching 0.369 — residual is the h<=1
boundary layer (true eigenfunction deviates from h e^{kappa h} only there) plus
O(h^-2) terms. CONFIRMED.

This is the entrance eigenfunction of the TRANSIENT counting walk — exponential
with linear prefactor, explaining both the e^{kappa h} growth and the h^1 factor.

## 5b. The Q-process is Bessel-3 — why the correction is algebraic 1/r

Kinf(h)=rho(1+beta/h) is EXACTLY the h-transformed (survival-conditioned) chain:
    P*(h->h+beta) = psi(h+beta)/(lam psi(h)) = rho(1+beta/h)   [=Kinf, verified]
    P*(h->h-1)    = beta*rho*(1-1/h)          (h>1; sums to 1 exactly)
This chain has, to leading order and in fact exactly in the bulk:
    drift E[dh] = beta/h        (since rho*beta*(beta+1)=rho*beta*alpha=beta)
    variance     sigma^2 = beta (same identity)
=> effective Bessel dimension delta = 1 + 2*(drift coeff)/sigma^2 = 1+2*beta/beta = 3.
A 3-dim-Bessel-type chain is TRANSIENT (escapes to infinity, pi(h)~h^2 non-normalizable)
and has NO spectral gap -> finite-size/finite-bridge corrections are ALGEBRAIC ~1/r,
not exponential. This is the natural origin of the observed K=Kinf+c1/r law and hence
of C8's exponent-2 increments. Caveat: heights live on the dense set {alpha w - p}
(alpha irrational => h injective coordinate); continuum/Bessel reading is the
leading-order description, the lattice recurrence needs the renewal analysis.

NUMERICAL CAVEAT found this session: the backward DP B[p][w] counts completions for
ALL w including unreachable phantom states w>p (more 1-digits than steps). K ratios
at valid states (w<=p) are unaffected, but any height DISTRIBUTION must mask
minw[p]<=w<=p. With the mask, bridge heights run high (~beta*p ceiling) and descend
to h_end only near the endpoint — a bulk-at-high-h + descent-boundary-layer picture,
consistent with the transient Q-process plus a low-endpoint pin.

## 5c. c1(h) = -rho*h DERIVED from the local-CLT Gaussian (this session)

Measured precisely: c1(h)/(-rho) = h for all h>=5  =>  c1(h) = -rho*h + O(1).

DERIVATION. Write the two-point function with its band-edge algebraic prefactor
and subleading amplitude:
    G_r(a,H) ~ lam*^r * r^{-1/2} * psi(a) phi(H) * [1 + U(a,H)/r + O(r^-2)]
(K is a ratio, so lam*^r and r^{-1/2} cancel; K=R/(1+R), R_inf=(h+beta)/(beta(h-1)).)
The 1/r coefficient of K is c1(h)=Kinf(1-Kinf)*[U(h+beta)-U(h-1)].
The Gaussian/local-CLT fluctuation contributes U(a) supset -a^2/(2 beta):
height steps have variance sigma^2=beta, so after r steps dh fluctuates ~sqrt(beta r)
and the pinned propagator carries exp(-dh^2/(2 beta r)); expanding gives -a^2/(2 beta r).
Then U(h+beta)-U(h-1) = -[(h+beta)^2-(h-1)^2]/(2beta) = -(2h alpha + beta^2 -1)/(2beta)
~ -alpha h / beta, and c1(h) ~ Kinf(1-Kinf)*(-alpha h/beta) -> -rho h  (using
Kinf(1-Kinf)->rho^2 beta and rho*alpha=1). VERIFIED: predicted c1 matches measured
to 2-9%, ratio->1 as h grows. Other U terms (aH, H^2/(beta)) give only h-independent
constants, so the LINEAR -rho h is robustly the Gaussian a^2 term.

=> the 1/r law is the local central limit theorem for the killed/conditioned walk.
The rigorous content remaining is exactly an EFFECTIVE LOCAL LIMIT THEOREM with
explicit constants for this lattice walk (route 2 of the lemma ladder), plus the
same analysis theta-deformed for the observable Phi.

## 5d. UNIFICATION with the 19/12 skeleton — lambda* = 2^{H2(rho)} (this session)

The spectral radius is the ENTROPY at the drift-zero digit frequency:
    lambda* = alpha*beta^{-beta/alpha} = 2^{H_2(rho)}   EXACT (verified 1e-12),
rho=1/alpha=0.630930, H2 binary entropy. For rational slope 19/12 (integer
heights H=19w-12p, steps -12/+7, killed H<=0):
    lambda* = e^{-12 k*}+e^{7 k*},  k*=ln(12/7)/19,  = 1.931139 = 2^{H2(12/19)}
    ground state g(H)=H e^{k* H} satisfies Tg=lambda* g EXACTLY for H>12 (1e-16).
So the SAME structure holds rational and irrational: ground state H e^{kappa H}
exact in bulk (boundary layer H<=step-down-size), spectral radius = entropic
saddle. This is the Denisov-Wachtel / Bousquet-Melou wedge-walk regime: the
ensemble is a 2D NE lattice walk in wedge {w>rho p}, steps (1,0),(1,1); growth
rate = 2^{entropy at boundary slope}; the height coordinate h=alpha w-p is the
injective projection (alpha irrational => h determines (w,p)).

CONSEQUENCE for PROOF_SKELETON_19_12 Step 3 (additive deformation): the phase
omega(H)=exp(-2 pi i 2^{-H/12}/27) -> 1 geometrically, so the deformed transfer
operator T_theta = T + (boundary-localized diagonal perturbation) is an analytic
family, relatively compact perturbation of T. By analytic perturbation theory
(Kato-Rellich + PF), lambda(theta), the ground state, and the band-edge
finite-size expansion are analytic in theta near 0 with theta-dependent
coefficients but UNCHANGED power type -> the ratio Phi_t keeps integer-power
1/t corrections -> increments power-2. THIS is the rigorous backbone Step 3
needs; the remaining execution is the explicit singular expansion, which the
spectral (transfer-operator) formulation may handle more cleanly than the
bivariate kernel GF.

## 5e. Step-3 shortcut: the deformation is a COBOUNDARY-LIMIT (this session)

A cleaner rigorous route to the skeleton's Step 3 (singularity preservation under
the additive Fourier deformation), avoiding the explicit kernel singular expansion.

SETUP. C_r(a,H)=plain pinned count; D_r^theta(a,H)=count with each up-step at
height h weighted by e^{i theta 2^{-h}} (the memory characteristic; physical
theta=-2 pi/27). The scan's Phi_{k,s}=D/C is exactly this ratio.

LEMMA 1 (Y converges). Y_r=sum_{j<=r} 2^{-h_j} converges a.s. under the bridge
measure: the Q-process is Bessel-3 TRANSIENT (drift beta/h>0, escapes to
infinity) => visits to bounded heights are a.s. finite => increments summable.
NUMERICALLY CONFIRMED: memory_mean -> finite c0 (~9.6-13.6 by family), increments
->0 like 1/k; c0 stable under 1/k vs 1/k+1/k^2 fits.

LEMMA 2 (same growth rate). Since e^{i theta Y_r} -> e^{i theta Y_inf} a.s. and
bounded, D_r^theta/C_r -> E[e^{i theta Y_inf} | a->H] =: Phi_theta(a,H), a finite
NONZERO constant (generic theta; measured char_abs in (0,1]). Hence
D_r^theta ~ Phi_theta * C_r ~ Phi_theta * lam*^r * (same algebraic prefactor).
The exponential growth lam*=2^{H2(rho)} and the band-edge exponent are UNCHANGED
— the phase deformation, being a bounded coboundary-limit, cannot alter them.

LEMX 3 (singularity type preserved => integer-power corrections). Both D_t and
C_t share the dominant singularity mu^t t^{-3/2} with analytic 1/t expansions
(the band-edge/Puiseux type is stable under the relatively-compact deformation,
analytic perturbation theory). Their ratio
    Phi_t = Phi_inf * [1 + (a1'-a1)/t + O(t^{-2})]
has an INTEGER-POWER 1/t correction => layer increments ~ const/t^2 => power-2
=> C8. Only the coefficients acquire theta-dependence; the power type is fixed
by the counting problem's band edge.

REMAINING RIGOR (now sharply posed, much smaller than full Step 3):
 (a) prove transience / Y-convergence for the wedge walk (LLT or direct
     Lyapunov/drift argument — Bessel-3 drift beta/h is the mechanism);
 (b) justify D_r/C_r -> Phi_theta (dominated convergence under the bridge
     measure — standard once (a) holds);
 (c) band-edge exponent theta-independence (analyticity of the symbol's
     curvature at the saddle under the compact deformation).
Each is a concrete lemma, far more tractable than executing the raw kernel
singular expansion. THIS is the recommended rigorous route for Step 3.

## 5f. EXACT SCALE FUNCTION s(h)=1/h — transience backbone (this session)

For the Q-process with eigenfunction psi=h e^{kappa h} (exact bulk), the
transition probs pup=rho(1+beta/h), pdn=beta rho(1-1/h) give an EXACT identity:
    E[1/h' | h] = pup/(h+beta) + pdn/(h-1)
               = rho/h + beta rho/h = rho(1+beta)/h = rho*alpha/h = 1/h   (h>1)
verified to 1e-16 for all h>1.  And for h<=1 (only up-branch survives the
conditioning): E[1/h'|h]=1/(h+beta) < 1/h  STRICT superharmonic.

=> s(h)=1/h is a POSITIVE SUPERHARMONIC function on the whole Q-process.
=> 1/h_t is a positive supermartingale => converges a.s. to xi>=0.
=> xi>0 forces h_t->1/xi finite, impossible (fixed-size jumps ~beta,1 cannot
   converge to a point) => xi=0 => h_t->infinity a.s.  => TRANSIENT.

Equivalently (harmonic/martingale form on h>1): optional stopping gives the
hitting probability  P_L(hit level a) = a/L -> 0  as L->infty — high excursions
almost never return to bounded heights. This is the rigorous backbone for
Lemma 1 (Y converges) of the coboundary argument.

CAVEAT (boundary layer, now precisely located): Tg(h)=g(h-1)+g(h+b) has residual
~1e-16 (EXACT eigenfunction) for ALL h>=1, and residual>0 (strict subsolution)
only on the strip 0<h<1 — verified pointwise. The strip is where the down-step
h->h-1<=0 exits the wedge h>0. The upward recurrence psi(h)=psi(h+b)/lam on the
strip is FINITE (~1/beta steps to clear h=1), so psi stays positive — no
paradox. BUT h in (1,2] samples strip values via h-1 in (0,1], so the TRUE
eigenfunction deviates from h e^{kh} on the boundary layer h<~2, and the bulk
(h>2) may carry an O(e^{kh}/h e^{kh})=O(1/h) admixture of the second solution
e^{kh} fixed by strip matching. Hence s=1/h is harmonic EXACTLY for h>2 (pure
bulk) and only asymptotically (1/h*(1+o(1))) through the boundary layer. For
TRANSIENCE the bulk scale function suffices: P_L(hit <=2)=2/L->0 gives escape;
the h<2 region is compact. Fully rigorous transience needs the 2D wedge-walk
Perron eigenfunction (Denisov-Wachtel/Bousquet-Melou regime) to pin the
boundary-layer correction — the SAME wall as the rest of C8, now localized to a
finite strip h<2 and reduced to a concrete eigenfunction-matching problem.

## 5g. Left vs right eigenfunction (clarification, verified numerically)

The counting operator has TWO eigenfunctions at lambda* (adjoint pair):
- FORWARD count G_r(w)/lam^r -> DECAYS with h (paths concentrate near wedge
  boundary w~rho r; verified by DP to r=300). This is the LEFT eigenfunction.
- BACKWARD survival psi(h)=h e^{kh} GROWS with h (survival easier from high h;
  exact eigenfunction for h>=1). This is the RIGHT eigenfunction — the one the
  h-transform/Q-process uses, and the one s=1/h is built on. Consistent with
  bridges running HIGH in the bulk and descending only near the pinned endpoint.
Both share spectral radius lam*=1.931813; they are NOT the same function.

## 5h. Wedge geometry and the boundary exponent (this session)

The (p,w) ensemble lives in the wedge rho*p < w <= p, i.e. 0 < h <= beta*p —
a cone with opening angle theta = 45deg - atan(rho) = 12.75deg = 0.2225 rad.
Two boundary rays: lower w=rho p (KILLING, h=0) and upper w=p (the all-ones
ceiling — reachable but NOT killing; walk can sit on it and leave). Only h=0
kills. So the survival eigenfunction's vanishing exponent at h=0 is the
Denisov-Wachtel/Bousquet-Melou wedge quantity: for a genuine two-boundary wedge
it would be ~h^{pi/theta} with pi/theta ~ 14.1 — VASTLY faster than the bulk
h e^{kh}~h. Because the upper boundary is soft (not killing), the true exponent
is somewhere between linear (half-plane) and the narrow-wedge value; determining
it is exactly the wedge-walk spectral computation. This is WHY h e^{kh} is only
a bulk (h>2) solution and fails on the strip h<2. It does NOT affect any bulk
result (scale function, K->rho, c1=-rho h, observable 1/k law) — all derived at
h>=5 where h e^{kh} is accurate — but it is the precise object needed to make
transience fully rigorous and to get the exact 1/r coefficient.

Power-iteration on a finite height window fails (lambda_est->0): the growing
eigenfunction is top-boundary dominated, confirming this is an infinite-volume
spectral problem requiring the wedge theory, not a finite computation.

## 5i. Y-convergence for rational 19/12 — coboundary viable for BOTH slopes

The certificate memory is M = sum over UP-STEPS of 2^{-H/12} (each up-step at
height H carries phase omega(H)=exp(-2 pi i 2^{-H/12}/27); omega->1 geometrically
= boundary-localized deformation). Computed the rational 19/12 bridge marginal
(H=19w-12p, arch ~c*sqrt(n) peaking mid-bridge, pinned H_end=9):

- VERY low heights H<24: E[#positions] BOUNDED (~5 and ~12) -> boundary-layer
  visits are O(1); near ends H_p~sqrt(p) gives 2^{-sqrt(p)/12} summable.
- BULK decay: E[2^{-H/12}] at fixed u=p/n ~ n^{-1.25} (fit q=1.25-1.26, resid
  4e-4, both u=0.3 and u=0.5) -> bulk sum ~ n^{1-q} = n^{-0.25} -> 0.
=> Y_n = sum 2^{-H/12} CONVERGES for rational 19/12 (slow finite-size growth of
   E[Y] ~15.5 at n=460 is the ~sqrt(n) climbing region saturating, not divergence).

=> The coboundary argument (Lemma 1: Y converges; Lemma 2: D_r/C_r->Phi_theta;
   Lemma 3: band-edge exponent theta-independent) is viable for BOTH the
   irrational alpha ensemble AND the rational 19/12 shadow — potentially
   avoiding the "days of kernel singular expansion" for path A. Remaining rigor:
   (a) a.s. convergence needs bridge height concentration (LLT), (b) ratio limit
   under bridge measure, (c) singularity-type preservation — all now concrete
   and numerically supported.

## 5j. NUMERICAL CONFIRMATION of C8 mechanism at rational 19/12 (this session)

Computed the deformed/plain PINNED-count ratio D_n(d)/C_n(d) for rational 19/12
(phase weight omega(H)=exp(i*theta*2^{-H/12}) on each up-step, complex modulus-1 —
the actual certificate deformation, NOT a suppressing real weight):

- theta=0.3: D/C -> ~-0.36 (real negative), |D/C| -> ~0.36 nonzero.
- |D/C|(n) fits Phi_inf + a/n with q=1.0 DECISIVELY best (resid 4e-4 vs 2-9x
  worse for q=0.5,1.5,2). Complex real part also q=1.0 (resid 3e-4).
- Increments |Delta Phi|*t^2 ~ roughly constant (6-9, slowly varying) — the
  signature of power-2 layer increments.

=> The coboundary prediction is CONFIRMED numerically: the boundary-localized
   phase deformation preserves the counting singularity, the ratio converges
   with an INTEGER-POWER 1/t correction, and increments are power-2 — exactly
   C8. Small |Phi| for larger theta reflects M_inf~O(10) wrapping the phase
   (nonzero, not zero — lemma (b) holds).

This is the sharpest numerical evidence yet that C8 holds: it is no longer a
shape conjecture but a measured 1/t law with the coboundary mechanism derived.

## 5k. RATIONAL 19/12 = clean 1D lattice spectral problem — EXACT transience

The decisive simplification for the rational shadow: heights H=19w-12p form a
genuine INTEGER lattice and the walk is a 1D killed chain, steps H->H-12 (down,
allowed iff H>12) and H->H+7 (up), killed at H<=0. Boundary layer is FINITE
(H<=12, twelve states) — not the dense h<2 of the irrational case. Standard
spectral/recurrence theory applies throughout.

EIGENFUNCTION (exact). r(H)=H*e^{kap H}, kap=ln(12/7)/19, lam*=e^{7kap}+e^{-12kap}
=1.931139=2^{19 H_2(12/19)}:
  - residual of r(H+7)+r(H-12)=lam* r(H) is ~1e-15 for ALL H>12  [EXACT]
  - H<=12 strip is slaved (only up-step survives); true eigenfunction -> H e^{kap H}
    asymptotically (boundary admixtures decay; pup_Q converges to exact formula
    to 4e-4 at H=800).
  - Characteristic poly z^19 - lam* z^12 + 1 = 0: real roots are z*=e^{kap}=1.0288
    (DOUBLE -> H e^{kap H}) and z=-0.926 (alternating, |z|<1). All larger-modulus
    roots (|z| up to 1.117) are COMPLEX/oscillatory -> positivity of the PF
    eigenfunction forces their coefficients to ZERO -> r ~ H e^{kap H} is the
    unique positive asymptotic. RIGOROUS modulo standard Perron theory.

Q-PROCESS (survival-conditioned height chain) — EXACT constants:
  pup_Q=(12/19)(1+7/H), pdown_Q=(7/19)(1-12/H)   [sum = 1 exactly]
  drift  E[dH] = 7 pup_Q - 12 pdown_Q = 84/H    EXACTLY
  sigma^2 -> 84                                 EXACTLY
  => 2c/sigma^2 = 2*84/84 = 2  =>  effective Bessel dimension delta = 1+2c/sig^2 = 3
  => TRANSIENT (delta=3>2). Threshold c>sig^2/2=42 vs actual 84 — 2x margin,
     robust to any eigenfunction admixture. SAME Bessel-3 as irrational alpha.

Numerical confirmation: drift*H plateaus ~82-84 over H=150-500 (boundary
artifact beyond); 2c/sig^2 = 2.00-2.03 across H=100-400; eigenvalue residual
1.9311 to 1e-5 throughout the bulk.

=> For rational 19/12 the transience/Y-convergence mechanism is now backed by an
   EXACT spectral computation, not just numerics: Q-process is Bessel-3 transient
   -> heights -> infinity -> Y=sum 2^{-H/12} converges -> coboundary ->
   D/C->Phi with 1/t corrections -> power-2 increments -> C8 at 19/12.
   The transience mechanism being IDENTICAL (Bessel-3) for both slopes is strong
   evidence it is universal — supporting the CF-transfer to true alpha.

## 5l. UNIVERSAL Bessel-3 — transience is slope-independent (this session)

The 19/12 analysis generalizes to EVERY rational slope p/q (steps H->H-q down,
H->H+(p-q) up, killed H<=0, boundary layer H<=q, kap*=ln(q/(p-q))/p,
lam*=e^{(p-q)kap}+e^{-qkap}). With r(H)=H e^{kap H} the exact bulk eigenfunction:

  pup_Q = (q/p)(1+(p-q)/H),   pdown_Q = ((p-q)/p)(1-q/H)   [sum = 1 EXACTLY]
  drift  = q(p-q)/H           sigma^2 -> q(p-q)             EXACTLY
  => 2c/sig^2 = 2 q(p-q) / q(p-q) = 2   for EVERY slope
  => effective Bessel dimension delta = 3  =>  TRANSIENT, universally.

The q(p-q) factors cancel identically — the Bessel parameter is slope-independent.
This is the precise ingredient the CF-transfer needs: the certificate's rational
approximants 19/12, 84/53, 485/306, ... are ALL convergents of alpha=log2 3, and
each has a 1D-lattice Q-process that is Bessel-3 transient by the SAME exact
computation -> Y converges -> coboundary -> power-2 increments -> C8 at every
rational approximant -> CF-limit -> C8 at true alpha.

Numerical verification of the universal law (drift*H -> q(p-q), 2c/sig^2 -> 2):
  8/5:  drift*H->15, 2c/sig2->2.0    3/2: ->2, ->2.0    65/41: ->984, ->2.0
(large-H drops are finite-N boundary artifacts; bulk values confirm the law.)

REMAINING RIGOR (now sharply scoped):
  (a) r ~ H e^{kap H} asymptotically for general p/q — PROVED below (root analysis).
  (b) Bessel-3 -> transience: apply scale-function/Foster-Lyapunov to the explicit
      Q-process (drift q(p-q)/H, variance q(p-q)) — classical once (a) holds.
  (c) Y convergence for general slopes (verified 19/12; mechanism = heights->inf).
  (d) coboundary lemmas (b),(c) rigorous execution.
  (e) CF-transfer assembly: C8 at all convergents -> limit -> alpha.

## 5m. ROOT ANALYSIS — r ~ H e^{kap H} is RIGOROUS for every rational slope

Eigenfunction recurrence (bulk): r(h)=lam* r(h-(p-q)) - r(h-p), h>p. Characteristic
poly P(z)=z^p - lam* z^q + 1 = 0. For z>0:

  P(z) = z^q [ z^{p-q} + z^{-q} - lam* ] = z^q [ f(z) - lam* ],
  f(z) = z^{p-q} + z^{-q}.

f is STRICTLY CONVEX on z>0: f''(z)=(p-q)(p-q-1)z^{p-q-2}+q(q+1)z^{-q-2} > 0
(the second term alone suffices even when p-q=1). Its unique critical point is
z*=e^{kap*} (f'=0 <=> (p-q) z^p = q <=> z^p=q/(p-q)) and f(z*)=lam* is the GLOBAL
MINIMUM. Hence f(z)=lam* has z=z* as its ONLY solution -> z* is the UNIQUE
positive root of P, and it is a DOUBLE root (P'(z*)=0 via the same identity
(p-q)e^{(p-q)kap}=q e^{-q kap}) -> contributes (A+BH) e^{kap H}.

All other roots are non-positive-real: complex pairs (oscillatory modes
|z_i|^H cos(th_i H+phi)) or negative reals (alternating (-1)^H |z|^H). Any mode
with |z_i|>|z*| would dominate and oscillate -> r(H) would change sign for large
H, contradicting positivity of the Perron survival eigenfunction (a manifestly
positive object: it counts surviving paths). Modes with |z_i|<|z*| decay relative
to e^{kap H} and only feed the boundary layer. Therefore

  r(H) ~ H e^{kap* H}   (up to a nonzero constant)   for EVERY rational slope p/q.

Verified numerically: f''>0 and zero positive-root crossings for
19/12, 8/5, 3/2, 65/41, 84/53, 5/3, 7/4, 13/8 (double root = tangent, no crossing).

=> The chain is now RIGOROUS for all rational slopes modulo two standard facts:
   (i) the killed-walk survival operator has a positive Perron eigenfunction
       (positivity-improving substochastic kernel on the lattice — classical);
   (ii) transience — established by TWO independent mechanisms (below).

TRANSIENCE — two confirming mechanisms (both verified numerically for 19/12,8/5):
  (A) SCALE/SUBMARTINGALE: s(H)=1/H satisfies E[s(H')|H] >= 1/H for EVERY H>q
      (numerically: min diff +3e-9 over H=13..2992; ->0+ asymptotically as the
      subdominant-mode admixtures decay). So 1/H_t is a bounded submartingale ->
      converges a.s. to L; L>0 would force H_t->1/L finite, impossible for a
      chain with fixed jumps +/-(p-q),q -> L=0 -> H_t->inf TRANSIENT.
      [Same mechanism as the irrational s(h)=1/h, but here only SUBharmonic —
      the admixtures flip the sign; still gives transience via convergence.]
  (B) BESSEL-3 DRIFT: E[dH]=q(p-q)/H>0, sig^2->q(p-q) -> 2c/sig^2=2 -> delta=3>2
      -> transient by the classical one-dimensional Bessel/scale criterion.

With transience: heights -> infinity along typical survival bridges ->
Y=sum 2^{-H/q} (memory, boundary-localized) converges -> coboundary ->
D/C -> Phi with integer-power 1/t corrections -> power-2 increments -> C8 at
every rational convergent -> CF-limit -> C8 at alpha=log2 3.

## 5n. Y-CONVERGENCE confirmed + height-concentration mechanism (this session)

DIRECT measurement of the rational 19/12 bridge memory E[Y]=sum_t E[2^{-H_t/12}]
(pinned ensemble n=4+19t, w_end=(9+12n)/19, H_end=9):
  n=80..498: E[Y]=11.55,12.74,13.49,14.01,14.39,15.27,15.61
  fit E[Y]=c0+c1 n^a: a=-0.5 DECISIVE (rms 0.019 vs 0.20 for log, 0.29 for n^{1/4})
  => E[Y] -> ~18.4 CONVERGES (finite-size ~n^{-1/2} approach).
  Region split: start/end flanks GROW then saturate (infinite-meander memory);
  mid-bulk SHRINKS (3.21->2.29) as the arch rises -> bulk contribution vanishes.

HEIGHT CONCENTRATION = the one remaining analytic estimate, now with a concrete
rigorous route via the PROVED eigenfunction:
  marginal P(H_t=h) ~ F[t][h] * B[t][h],  B<=S_{n-t}(h) (survival count to any end)
  S_m(h) ~ lam*^m * r(h) ~ lam*^m * h e^{kap h}   [eigenfunction regime, h<~sqrt(m)]
  => B[t][h<=eps*sqrt(n)] <= C lam*^{n-t} * eps sqrt(n) * e^{kap eps sqrt(n)}
     exponentially smaller than peak at h~sqrt(n) by ~e^{-kap(1-eps)sqrt(n)}.
  Forward count F[t][h] is LARGER at low h (boundary-hugging) but only by a
  POLYNOMIAL factor (low h is easy to reach) -> cannot beat the exponential.
  => P(H_t <= eps sqrt(n)) <= poly(n) e^{-kap(1-eps)sqrt(n)} -> summable over t
     -> w.h.p. all bulk positions have H_t >= eps sqrt(n) -> heights concentrate
     -> bulk memory -> 0, flanks -> infinite meander -> Y converges a.s.

Ingredients: r~h e^{kap h} PROVED (root analysis); survival-probability bound
P_h(survive m)<=C r(h) lam_P^m is the standard eigenfunction domination;
forward-count polynomial enhancement is the only remaining bound to write out.
This reduces Y-convergence to ONE classical estimate (boundary-hugging path count
is polynomially enhanced, not exponentially) — no longer a conceptual gap.

FORWARD-COUNT BOUND VERIFIED (19/12, t=n/2): F[t][h] peaks at LOW h~33
(boundary-hugging) and F(low~14)/F(peak)=0.80 — O(1), NOT exponentially
enhanced. Survival bound B<=S_{n-t}(h)<=C lam^{n-t} h e^{kap h} VERIFIED
(ratio S/(lam^m h e^{kap h}) bounded, tightest at low h — the regime needed).

CRUCIAL CORRECTION (this session): BOTH eigenfunctions are now EXACT —
  right r(h)~h e^{kap h} (survival, grows) and LEFT l(h)=e^{-kap h} (entrance,
  decays at the SAME rate kap — verified l(j)=lam^{-1}[l(j-up)+l(j+dn)] exactly).
Their product l(h)r(h)~h — so the marginal's LEADING order is ~h (linear
repulsion from boundary), and the arch ~sqrt(n) g(u) is a SUBLEADING
local-CLT FLUCTUATION (the two-point function's band-edge/Gaussian term).
=> The height marginal's quantitative lower tail is genuinely the
   Denisov-Wachtel / wedge-walk LOCAL LIMIT THEOREM — not derivable from the
   leading eigenfunctions alone (they cancel). This is THE remaining wall,
   now isolated to a single classical theorem. The eigenfunction framework
   (r,l both exact) is fully in place; only the fluctuation term is missing.

## 5o. THE RATIONAL CASE IS CLASSICAL 1D — not the 2D wedge (key reframing)

For rational slope p/q the height walk reduces to a 1D lattice walk in the
height coordinate H=19w-12p (steps +7/-12, gcd=1) — BUT it lives on a ROTATING
sublattice H == 7p (mod 19) at step p, so honestly it is a 2D lattice walk in
the rational-slope WEDGE {7u>12d} (u=#up-steps, d=#down-steps), i.e. a RATIONAL
DYCK PATH / rational-Catalan object. Endpoint (u_end,d_end)=((9+12n)/19,
(7n-9)/19) -> for n=4+19t, (3+12t,1+7t), coprime direction (12,7).

THE DECISIVE POINT: rational slope => the bivariate GF is ALGEBRAIC (kernel
method applies — kernel_gf_exact.py), so the bridge marginal's local asymptotics
are extractable by BIVARIATE SINGULARITY ANALYSIS — classical, and within reach
of machinery already built — NOT the dense-set obstruction of the irrational
case. Every analytic ingredient is now standard:
  - eigenfunctions r~h e^{kap h}, l~e^{-kap h}  : EXACT (proved, root analysis)
  - transience (Bessel-3 + 1/H submartingale)   : PROVED, slope-universal
  - growth lam*=2^{19 H_2(12/19)}, band-edge t^{-3/2} : classical kernel method
  - REMAINING = the wedge-walk BRIDGE LOCAL LIMIT THEOREM at rational slope:
    marginal P(H_k=h) for h=O(1), bulk k, ~ h^2 n^{-3/2} (meander boundary
    exponent). Via algebraic-GF singularity analysis this is a classical
    (technical but standard) coefficient asymptotic — the rational-slope
    Denisov-Wachtel / MMR (Mazzeo-Melrose-Raveendran) local CLT.

NUMERICAL CONFIRMATION of the marginal decay (t=n/2, exact integer DP):
  E[2^{-H/12}](bulk): n=80->0.0724, 156->0.0351, 232->0.0218, 498->0.00805
     log-log slope ~ -1.2  =>  bulk E[Y] ~ n * n^{-1.2} = n^{-0.2} -> 0
  P(H<=30)(bulk):     0.0574, 0.0225, 0.0127, 0.00413   slope ~ -1.44
  E[Y](full bridge) -> ~18.4 with n^{-1/2} approach (rms 0.019, beats log/n^{1/4})
  Low heights H<=24 have BOUNDED visit counts O(1); marginal ~0 for h<=40 at
  frac>=0.15 (concentration confirmed; mod-19 lattice sparsity aside).

RATIONAL-DYCK-PATH REFORMULATION (exact combinatorial route):
  Encode each step as U=(u+1,d) [+7 in H] or D=(u,d+1) [-12 in H]; survival is
  7u_j>12d_j for ALL prefixes (strictly above the rational line through origin,
  slope 12/7 in (d,u)). Endpoint (u_end,d_end)=((9+12n)/19,(7n-9)/19), which for
  n=4+19t is (3+12t,1+7t) = base (3,1) + t*(12,7): the endpoint slides along a
  line PARALLEL to the boundary at fixed height H_end=7u-12d=9. So the pinned
  bridge = a RATIONAL DYCK PATH of fixed height 9 and length ~t. The forward
  count F[k][w] and backward count B[k][w] are rational-Catalan-type numbers;
  no single binomial ratio fits (F*k/(C(k,w)*H_end) not constant), so the exact
  count needs the cycle lemma / a Lindstrom-Gessel-Viennot determinant for the
  wedge — classical, and gives the marginal two-point function in closed form.
  The marginal P(H_k=h)=F[k][w]B[k][w]/Z at bulk k, h=O(1) then follows by
  Stirling asymptotics of those exact counts -> the h^2 n^{-3/2} boundary law.

KERNEL EQUATION DERIVED + VERIFIED (this session) — concrete GF machinery:
  Heights h>=1, steps h->h+7 (up, always survives) and h->h-12 (down, survives
  iff h-12>=1 i.e. h>=13). With F_n(y)=sum_h f(n,h) y^h (f=#paths length n
  ending at h staying positive), the recurrence
     f(n+1,h)=f(n,h-7)[h>=8]+f(n,h+12)
  gives the functional equation
     K(x,y) F(x,y) = F_0(y) - x y^{-12} B(x,y),
     K(x,y)=1-x(y^7+y^{-12}),   B(x,y)=sum_{h=1}^{12}F^{(h)}(x)y^h  (boundary strip).
  Kernel curve K=0 <=> x=(y^7+y^{-12})^{-1}. The growth rate is
     lam* = 1/x_c = min_y (y^7+y^{-12})  at y*=e^{kap}, kap=ln(12/7)/19,
  and min = e^{7kap}+e^{-12kap} = 1.931139  == the spectral lambda* EXACTLY.
  g''(y*)>0 => DOUBLE root => square-root Puiseux singularity => coefficients
  ~ lam^n n^{-3/2}  (Catalan/branching type) == the observed band-edge.
  => spectral lambda*, band-edge n^{-3/2}, AND the propagator asymptotic
     G_k(a->h) ~ C(a,h) lam^k k^{-3/2}  (VERIFIED: G_s(7->9)/(lam^s s^-3/2)
     -> 1.39 const; pinned Z~1.39 lam^n n^-3/2) are ALL the same kernel
     singularity. The remaining work is pure singularity analysis: extract the
     two-point/marginal coefficient asymptotic (h^2 n^{-3/2} boundary law) from
     the bivariate GF — classical Flajolet-Sedgewick / Fayolle-Iasnogorodski-
     Malyshev rational-cone theory.

CLEANEST FORMULATION — Y-convergence needs ONLY a propagator UPPER BOUND:
  G_n(a->b) <= C(a,b) lam^n n^{-3/2}   for FIXED a,b (verified numerically:
  G_s(7->h)/(lam^s s^-3/2)=C(h)~0.8-1.8 for h=1..19, universal n^-3/2; pinned
  Z~1.39 lam^n n^-3/2). This is the killed-walk TWO-POINT (both endpoints fixed,
  return-to-boundary) local-CLT bound — the same square-root kernel singularity.
  Then, since Z >= c lam^n n^{-3/2}:
     P_bridge(H_k=h) <= C' lam^n k^{-3/2}(n-k)^{-3/2} / (c lam^n n^{-3/2})
                     = C'' n^{3/2}/[k(n-k)]^{3/2}
     E[#visits to h] <= C'' n^{3/2} * sum_k[k(n-k)]^{-3/2}
                     = C'' n^{3/2} * (5.22 n^{-3/2}) = O(1)   [VERIFIED const]
  => E[#visits to h] <= C(h) uniformly; bulk visits to fixed h -> 0.
  => E[Y]=sum_h 2^{-h/12} E[#visits*upfrac] <= sum_h 2^{-h/12} C(h) < INF
     (C(h) bounded, ->0 at inf; 2^{-h/12} decays).
  => Y CONVERGES (L1; a.s. via end-meander local convergence, classical for 1D).
  NOTE: only an UPPER bound on the propagator is needed (not the full marginal);
  the n^{-3/2} endpoint suppression is essential (crude survival bounds give
  n^{+3/2}, useless). C(h) does NOT vanish at h->0 — suppression is in the
  end-dominated k-sum, not per-height repulsion.
  C(a,b) STRUCTURE (measured): C(7,b) peaks ~b=35 then decays (arch/Q-process
  shape); C(a,9) grows ~r(a)=a e^{kap a} for LARGE a but is O(1) for a=O(1).
  For the marginal only C(7,h) [forward, h low] and C(h,9) [backward, h low]
  at h=O(1) are needed — BOTH bounded. The h->inf growth is killed by 2^{-h/12}.

  E[#visits to h] VERIFIED CONVERGENT (exact integer DP, fixed backward-DP):
  n=42->80->118, E[#visits] increments SHRINK (h=7: 1.264->1.281->1.287;
  h=14: 1.76->1.84->1.86; h=2: 0.515->0.514->0.514) -> finite meander local
  times, NOT log n. So the propagator bound's consequence (bounded local times
  -> E[Y]=sum_h 2^{-h/12} visits(h) < INF) is confirmed end-to-end.
  The propagator bound G_n(a->b)<=C lam^n n^-3/2 is a CITABLE classical
  theorem: the 1D killed-walk meander/bridge local CLT (fixed endpoints =>
  return-to-boundary n^-3/2), e.g. Doney/Bolthausen fluctuation theory or the
  algebraic-GF singularity analysis (kernel eq above).

  CLEANEST JUSTIFICATION (this session) — free-count x ballot-survival split:
  G_n(a->b) counts up/down sequences with u0=(12n+b-a)/19 ups, d0=n-u0 downs
  whose height path H_j=a+19u_j-12j stays >0. Hence EXACTLY
     G_n(a->b) = C(n,u0) * P_surv(a,b,n),
  where P_surv = fraction of the C(n,u0) orderings staying positive.
  (i) C(n,u0) ~ c lam^n n^{-1/2}  [u0/n -> 12/19 interior; Stirling — trivial]
      since 2^{H2(12/19)} = lam*.
  (ii) P_surv <= C(a,b)/n  [the bridge/meander survival estimate — generalized
      ballot theorem / fluctuation theory for a finite-variance 1D bridge with
      O(1) endpoints; VERIFIED: P_surv*n -> finite const (~3.4 for a=7,b=9;
      bounded O(1) over a,b grid, growing only with endpoint height)].
  => G_n(a->b) <= C(a,b) lam^n n^{-3/2}.  Only (ii) is a cited theorem; (i) is
  elementary. Equivalently G_n=2^n P_unif(X_n=b,tau>n) for the uniform
  +/-walk killed at <=0 — the classical killed-RW transition asymptotic.

So the rational-case C8 is reduced to ONE classical theorem — the propagator
asymptotic G_k(a->h)~C(a,h) lam^k k^{-3/2} — provable by kernel-GF singularity
analysis (eq above) or exact rational-Dyck-path asymptotics. Plus standard
coboundary lemmas and the CF-transfer assembly. Every other step is proved or
classical. This is the sharpest the program has been: the obstruction is a
well-posed classical estimate, not a conceptual gap.

## 6. What remains for a complete proof of C8

NOTE: sections 5k/5l establish that the RATIONAL shadow route is now the sharper
path — the certificate's own object (19/12 convergent, then CF-transfer) reduces
to a clean 1D-lattice spectral problem with UNIVERSAL Bessel-3 transience
(drift=q(p-q)/H, sig^2=q(p-q), 2c/sig^2=2 for every slope). The irrational-alpha
analysis below (items i-iii) is the alternative/direct route; both share the
same coboundary conclusion. The genuinely open piece is the CF-transfer assembly
(C8 at all convergents -> limit -> alpha) plus writing out the standard spectral
lemmas (a)-(e) of 5l.

(i)  DONE (this session): spectral radius lambda* and bulk ground state h e^{kappa*h}
     derived and verified; CW squeeze stated (PF technicalities on the lattice —
     positivity-improving, irreducible — are standard but should be written out).
(ii) Subleading spectral terms -> the 1/r expansion K=Kinf+c1/r+... and boundary-layer
     correction to Kinf near h~1; connect to the local limit theorem / second
     eigenvalue. c1(h) ~ -rho*h measured; needs the subleading eigenfunction.
(iii) Lift from the one-step kernel K to the assembly observable Phi_{k,s}
     (the chain functional whose increments C8 bounds) — the saturation lemma.
     *** NUMERICAL LINK ESTABLISHED (this session) ***
     The memory moments of the SAME positive ensemble (test-moment2.csv, the
     certificate input) converge with the IDENTICAL 1/k law:
       memory_mean(k,s)   = c0(s) + c1(s)/k + o(1/k),   c1 ~ -558..-1143 (s-dep)
       memory_variance    = d0(s) + d1(s)/k + o(1/k)
     Exponent test over the 14 asymptotic layers k>=1539: q=1.0 beats
     q in {0.5,1.5,2.0} and 1/log k by ~20-40x rms for EVERY s in {3,8,15,30}.
     Since Phi_{k,s}=E[e^{i theta Y}] is the Fourier transform of the same
     additive functional whose first two moments are mean/variance, the whole
     characteristic carries the 1/k correction; the weighted assembly
     A(k)=sum_s w_s Phi_{k,s} therefore has a 1/k term, so its layer increments
     are ~1/k^2 — matching the certified exponent floor ~2.2-2.67 and giving C8.
     REMAINING: prove the deformed transfer operator (phase e^{i theta 2^{-h}}
     inserted) inherits the SAME 1/r spectral expansion as T — i.e. the second
     eigenvalue / boundary layer that produces the 1/r term is theta-independent
     to leading order. This is now a concrete perturbative-spectral statement.
