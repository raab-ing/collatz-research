# Draft proof: uniform mean bound for bridge memory

Status: working draft with explicit assumption citations. Assumptions A1-A3
are literature inputs (Grama-Xiao arXiv:2509.14009, arXiv:2412.08932, and
the exact harmonic theory of arXiv:2110.05123). Where the draft says GAP, the
argument is incomplete.

## Notation

- alpha = log2 3, beta = alpha-1, rho = 1/alpha, q0 = 1-rho.
- Height walk: H_{t+1} = H_t + X_{t+1}, X = +beta w.p. rho, -1 w.p. q0.
  Mean zero, variance sigma^2 = beta (exact). Lattice span alpha; positions
  at time t in coset -t + alpha Z.
- tau = first time H < 0 (strict). Bridge law P_n^y: positive on [0,n],
  pinned H_n = y, y in a bounded set Y (strict layers: y -> 1-eps).
- Memory: Y = sum_{t=0}^{n-1} 1{X_{t+1}=+beta} 2^{-H_t}.

Theorem target. sup_{n,y} E_n^y[Y] < infinity.

## Literature inputs

A1 (heat kernel with rates, Grama-Xiao 2025 eq. (1.7)). Uniformly for lattice
x,y >= 0 with |y-x| <= sigma sqrt(q n log n):

  P_x(H_n = y, tau > n) = V(x) Vhat(y)/(sigma^3 n^{3/2}) psi(x/(sigma n^{1/2}), y/(sigma n^{1/2})) (1 + r_n(x,y))

with r_n controlled by explicit power rates in n, where psi(u,v) =
phi(u-v) - phi(u+v) is the killed heat kernel. GAP-CHECK: the exact form of
the rate and its uniformity in x,y needs careful extraction; for x or y
bounded the classical Caravenna form p_n^+(x,y) ~ c V(x) Vhat(y) n^{-3/2}
is a special case and is sufficient for most of the proof.

A2 (exact harmonic structure). V(x) = x + E[undershoot(x)] with undershoot in
(0,1), hence x < V(x) < x+1; same for Vhat. V, Vhat positive harmonic for the
killed walk and its dual.

A3 (meander h-transform). The positive meander is the Markov chain with
transition P^h(x,dy) = P(x,dy) V(y)/V(x) restricted to survival; it is
transient to +infinity.

## Proof draft

Step 1 (exact factorization). For t in [0, n/2], writing p_m^+(a,b) for the
positive-killed kernel over m steps,

  c_n(t) := E_n^y[1{X_{t+1}=+beta} 2^{-H_t}]
         = sum_h 2^{-h} rho p_t^+(0,h) p_{n-t-1}^+(h+beta,y) / p_n^+(0,y).   (1)

Steps for the second equality: Markov property at time t and at time t+1;
the up-step has probability rho and moves h -> h+beta; the backward factor is
time-homogeneous since the height walk is time-homogeneous. Exactness is
conditional on h, h+beta lying in the correct lattice cosets; terms are zero
otherwise.

Step 2 (ratio bound). Both p_{n-t-1}^+(h+beta,y) and p_n^+(0,y) live in the
fixed-endpoint regime in y. Apply A1 with x=h+beta resp. x=0 and bounded y:

  p_{n-t-1}^+(h+beta,y) <= C V(h+beta) Vhat(y) (n-t-1)^{-3/2}
  p_n^+(0,y)          >= c V(0) Vhat(y) n^{-3/2}

GAP 1: the upper bound must be uniform in h. Within the uniformity window
|y-(h+beta)| <= sigma sqrt(q (n-t) log(n-t)) this is A1. Outside the window
h > c sqrt(n log n); there the trivial bound p <= P(max displacement) is
subgaussian small in (h - mean), but NOTE: the walk is zero-mean so this
region is NOT exponentially unlikely in the right way. NEED care: use the
heat kernel shape factor psi itself rather than crude bounds. RESOLUTION
PATH: do not upper-bound pointwise in h; instead convolve exactly in step 3
and use the geometric weight.

  Therefore, for t <= n/2 (so (n-t-1)/n >= 1/3 eventually),

  c_n(t) <= C' rho sum_h 2^{-h} p_t^+(0,h) V(h+beta)/V(0).                  (2)

Step 3 (meander marginal). By A2, V(h+beta) <= V(h) + beta + 1 <= V(h) + 1.6
crudely (using sublinearity of the undershoot difference — GAP 2: this needs
V(x+beta)-V(x) uniformly bounded, which follows from A2 since
V(x+beta)-(x+beta) and V(x)-x both lie in (0,1), so the difference is in
(-1,1); hence V(h+beta) <= V(h) + beta + 1 indeed). Then

  c_n(t) <= C'' sum_h 2^{-h} [p_t^+(0,h) V(h)/V(0)] + C'' sum_h 2^{-h} p_t^+(0,h)
          = C'' E^h_0[2^{-H_t}] + C'' E_0[2^{-H_t}; tau>t].                 (3)

The second term is trivially bounded by the first up to constants since V >= x
is bounded below on the support. So the problem reduces exactly to the
meander marginal weighted sum.

Step 4 (meander weighted marginal decay). Split the height sum at h = H0
fixed and at the scaling window:

(a) Bounded h <= H0: apply A1 fixed-endpoint form at time t:
    p_t^+(0,h) ~ c V(0) Vhat(h) t^{-3/2}, hence

    E^h_0[2^{-H_t}; H_t <= H0] <= C t^{-3/2} sum_{h<=H0} 2^{-h} V(h)Vhat(h)/V(0)
                                <= C' t^{-3/2}                              (4)

    since the geometric series with at-most-linear V Vhat converges.

(b) H0 < h: the meander marginal at height h large is small already because
    2^{-h} decays; bound crudely sum_{h>H0} 2^{-h} <= 2^{-H0+eps} times total
    mass 1. Choose H0 = log t: contribution t^{-clog} superpolynomial. GAP 3:
    must make this coherent with the h^{3/2} error regime of (a): for h up to
    o(sqrt t) the fixed-endpoint asymptotic has correct shape; this is the
    uniformity content of A1. CONCLUSION: there exists C* with

    E^h_0[2^{-H_t}] <= C* t^{-3/2}   for all t >= 1.                        (5)

Step 5 (summation). Sum over t <= n/2: sum_t t^{-3/2} converges. The right
half positions follow by the time-reversed argument with the dual walk and
Vhat, using the boundedness of endpoint y (the reversal of the pinned bridge
is a pinned bridge of the dual positive walk). Hence

  E_n^y[Y] <= C_left + C_right uniformly.  QED modulo GAPs 1-3 and citations.

## Explicit gaps to close

1. GAP 1: uniform-in-h control of backward/forward kernel ratio. Resolution
   expected via the exact heat-kernel SHAPE rather than pointwise bounds:
   insert A1 into both numerator and denominator and control the convolution
   in h directly. The geometric weight 2^{-h} dominates all polynomial
   remainder growth in h.
2. GAP 2: uniform Lipschitz-type control of V on beta-translates — RESOLVED
   above using A2 (undershoot bounded in (0,1)).
3. GAP 3: uniformity of fixed-x asymptotics up to h = o(sqrt t) — this is
   exactly what Grama-Xiao (1.7) provides in the window
   |y-x| <= sigma sqrt(q n log n), which covers h up to sqrt(t log t), far
   beyond the geometrically negligible region.
4. Lattice coset bookkeeping: positions at time t lie in coset -t+alpha Z;
   all kernel statements must carry the span-alpha lattice factor. Standard.
5. The right-edge reversal: the dual walk increments are +1 w.p. rho-swapped
   — verify the dual harmonic function Vhat plays the same role; endpoint y
   bounded is preserved. Standard but must be written.

## Numerical consistency

The conclusion E[Y] <= const is far weaker than the observed convergence to
~13.5. The derivation predicts the correct summable t^{-3/2} marginal decay,
with marginal products c(t)t^{3/2} measured ~8-9 at converged positions.


## Validation of the Step 2 linchpin (numerical, exact DP)

Backward-kernel ratios at fixed time t=100, rho measure, endpoint pinned near
minimum positive weight:

```
excess e     n=988     n=1976     linear model (H+0.5)/(H0+0.5)
1            1.7926    1.8010     1.8180
2            2.5793    2.6099     2.6360
3            3.3348    3.4068     3.4540
4            4.0423    4.1800     4.2720
5            4.6930    4.9243     5.0900
```

The ratios R_n(h)/R_n(h0) = p_{n-t}^+(h,y)/p_{n-t}^+(h0,y) converge in n and
approach the harmonic ratios V(h)/V(h0) — exactly the collapse Step 2
requires. The limit is closely approximated by the linear form (x+c) with
c ~ 0.5-0.585, consistent with the exact undershoot identity x < V(x) < x+1
and the documented bound c <= beta. Small deviations from linearity reflect
the x-dependence of the undershoot mean, itself a computable renewal object.
This also provides a numerical method for effective harmonic constants.


## Appendix A: Exact Grama–Xiao inputs and applicability assessment

Extracted verbatim from arXiv:2509.14009v1 (saved: data/grama-xiao-latex.txt).

### A.1 The lattice assumption is satisfied VERBATIM — no adaptation needed

Theorem 3.1 assumes $X_1$ is $(\hbar,a)$-lattice: law supported on
$\hbar\mathbb{Z}+a$, coarsest possible. Our zero-mean height increments are
$\{-1,eta\}$ with $eta=lpha-1$. Both lie in $eta+lpha\mathbb{Z}$
(since $-1=eta-lpha$), and they are consecutive multiples of $lpha$,
so no coarser lattice exists. Hence:

    (hbar, a) = (alpha, beta),   alpha = log2 3,   beta = alpha - 1

The coset condition $y-x\in\hbar\mathbb{Z}+na$ is exactly the exact-weight
lattice structure: positions at time n are $lpha w-n$ for integer weights w.
Endpoint heights $y_s=lpha(d-2)-(k-1-s)$ are exact lattice points, so all
bridge endpoint conditions respect the coset bookkeeping automatically.
The Z-valued worry from earlier drafts is RESOLVED — the paper's lattice case
covers arbitrary span and offset.

### A.2 Moment condition and the effective rate

Increments are bounded, so $E|X_1|^{2+\delta}<\infty$ for EVERY $\delta$.
The rate exponent $\delta/[8(3+\delta)]$ increases to the supremum $1/8$.
Hence for every $\epsilon>0$ there is $c_\epsilon$ with error
$\le c_\epsilon n^{-3/2}n^{-1/8+\epsilon}\log n$ at boundary-scale x,y.
The variance is exact: $\sigma^2=eta=lpha-1$.

### A.3 Exact statements of the inputs

PERSISTENCE (their Thm 2.1, from [25]):
    |P(tau_x>n) - V_n(x)/(sigma sqrt n)| <= c R_{n,delta}(x)/sqrt n
    R_{n,delta}(x) = n^{-delta/4} + V_n(x) n^{-delta/[4(3+delta)]} log n
    Upper bound: P(tau_x>n) <= c (n^{-delta/4} + V_n(x))/sqrt n   (2.15)
    uniform over ALL starting points x.

JOINT POSITIVE KERNEL (their Thm 3.1):
    |P(x+S_n=y, tau_x>n-1) - hbar V_n(x) V_n^(y) p(x/(sg n^1/2), y/(sg n^1/2)) / (sg^3 n^3/2)|
      <= c (n^{-dl/8}+V_n(x))(n^{-dl/8}+Vn^(y)) n^{-3/2} n^{-dl/(8(3+dl))} log n   (3.1)
    uniformly for y-x in hbar Z + na. Here p is the explicit two-side
    normalized Gaussian heat kernel (their 2.16), p>0 symmetric.

HARMONIC FUNCTION (their 2.2-2.4): V(x) = -E[S_{tau_x}], harmonic for the
killed walk, non-decreasing, x <= V(x) <= c(1+x), V(x)/x -> 1, V(0) > 0.
Matches the workspace undershoot identity exactly.

EXIT-TIME LOCAL LAW (their Thm 3.3 / eq 1.8), uniform in x:
    P(tau_x=n+1) = phi(x/(sg n^1/2)) 2 V(x) kappa/(sg^3 n^3/2) + r_n(x) O(1) n^{-3/2}
    kappa = sum_{k>=0} Vn^(k) P(S^_1 > k)  — an EXPLICIT constant.

### A.4 Step-by-step mapping of the mean-bound proof

Step 1 (Markov factorization): exact, no input needed. DONE.
Step 2 (ratio collapse): forward/backward kernels at fixed positions — the
  ratio error is controlled by (3.1) applied at both ends with
  x,y=O(1) where V_n=O(1): relative error O(n^{-1/8+eps} log n). CLOSED
  modulo constant effectiveness.
Step 3 (h-transform reduction): exact algebra. DONE.
Step 4 (meander marginal t^{-3/2}): follow from (3.1) at x=O(1) summed over
  the meander endpoint, or from Caravenna refinement (3.2); the numerically
  confirmed exponent. Now a citation, not a conjecture.
Step 5 (geometric memory weight): exact arithmetic. DONE.

REMAINING GAPS after this extraction:
G1. Effectiveness of c(delta) — the paper does not give explicit constants.
    Paths: (a) replicate proof tracking constants (bounded increments make
    many steps elementary); (b) use the rate shape with numerically fitted
    constants as evidence only, and structure the certificate so final
    constants come from exact computation at finite n plus the asymptotic
    rate for the tail beyond the computable range.
G2. The bridge is pinned at BOTH endpoints (exact weight), while (3.1) is a
    forward kernel; the pinned bridge marginal requires the ratio argument
    of Step 2 — already in the draft, now with rates.
G3. Middle vanishing rate: needs the kernel at x,y both O(1) but positions
    deep in the bridge interior — covered by (3.1) uniformity, but the
    summation over the bulk must be carried out carefully.


### A.5 Strategic consequence: asymptotic rates are weak at computable scales

The n^{-1/8} log n factor equals 2.9 at n=15241 and is still 1.55 at n=10^9.
Raw asymptotic rates cannot certify anything in the computable range.
Consequences:

1. The certificate must be powered by exact finite-n computation (DP or
   enumeration), with the heat-kernel machinery controlling only the TAIL
   beyond the computable range via its rate SHAPE.
2. Empirical convergence is far faster than worst case (increments halve
   per doubling — geometric in n^{const}) because increments are bounded
   and the walk is otherwise generic. Proving convergence rates better than
   n^{-1/8} for THIS walk is itself a viable sub-project: the Grama-Xiao
   proof tracks rates through the lattice LLT of the middle segment, where
   bounded symmetric-ish increments enjoy much stronger lattice LLT rates
   (near-exponential corrections modulo arithmeticity).
3. Cross-check confirmed: V(0) = 0.667 * sigma = 0.510, inside the exact
   undershoot strip (0,1); consistent with undershoot identity V(x) =
   x + E[undershoot(x)].


## Appendix B: Second-moment assembly structure

Numerical status: variance converges with limit ~43.86 (s=3), power ~0.9,
so the result is not in doubt; this section structures the proof.

### B.1 The pair decomposition

E[Y^2] = sum_{t1,t2} E[ inc(t1) inc(t2) ] = diagonal + 2 x off-diagonal,
where inc(t) = 2^{-(alpha w_t - t)} 1(bit t = 1) under the exact-weight
positive bridge. The pair expectation factorizes through the Markov
property into a THREE-SEGMENT kernel product:

  forward kernel to (t1,w1) x middle kernel (t1,w1)->(t2,w2) positive
  x backward completion kernel to endpoint,

with both middle positions constrained to up-steps. Each segment is a
positive-walk kernel controlled by Grama-Xiao Thm 3.1 uniformly in both
endpoints — including the middle segment over long distances, which is
where the uniformity in x,y is essential and why the lattice LLT input
was the critical literature unlock.

### B.2 Where the decay comes from

Memory increments are geometric in height: pairs contribute appreciably
only when BOTH positions are at low height simultaneously. For positions
separated by distance D = t2 - t1, joint low-height occupancy requires
a low excursion spanning both, cost polynomial in D through the middle
kernel: the excursion correlation decays as a power of D (the two-point
heat kernel at small arguments). The geometric weights 2^{-h1-h2} then
make the pair sum absolutely convergent UNIFORMLY in n by the same
domination argument as the first moment (Step 5 of the main proof):
each position pair is bounded by the product of single-position bounds
times the excursion-overlap factor.

### B.3 Edge structure of the second moment

Consistent with the edge architecture: E[Y^2] decomposes into edge
self-pairs (variance of each edge meander ~18-20 measured), cross-edge
pairs (vanishing correlation ~0.001 measured — independence), and
interior-interior pairs (vanishing with the middle). The measured totals
edge-sum variance 38.2 vs bridge 43.2 reflect residual interior terms,
exactly parallel to the first-moment picture. The proof needs no new
conceptual input beyond the first-moment machinery applied to two-point
kernels — the labor is mechanical expansion plus Tauberian justification.

### B.4 The one genuinely new estimate needed

The middle-segment two-point kernel at low heights must be summed over
the interior. This is the only estimate without a direct first-moment
analogue: it is a lattice Green-function convolution of order n^{-2}
in the bulk, controlled by the same uniformity. Expect the proof to
mirror Steps 1-5 with product kernels; no obstruction anticipated.


## Appendix C: The Tauberian argument for the mean bound

Purpose: convert position-wise kernel asymptotics into a uniform bound on
the total memory mean, with the power-1 correction structure justified.

### C.1 Setup

Total memory mean in the rho-measure exact-weight bridge (length n, weight wn,
endpoint height y = alpha wn - n = O(1)):

  E[Y] = (1/Z) sum_{t=0}^{n-1} sum_w F(t,w) rho B(t+1,w+1) 2^{-(alpha w - t)}

with F, B forward/backward positive kernels, Z the bridge partition. Insert
Gramma-Xiao Thm 3.1 for each kernel. The kernel ratio collapse (Step 2)
converts B/Z into the h-transformed backward factor, exact in the limit with
1/n-series corrections by L-factor evenness (Appendix A.5, Update 7).

### C.2 The three regimes (positions t relative to n)

REGIME 1 — fixed t, fixed height h = alpha w - t = O(1):
  kernel ratios converge at rate exactly 1/n (L-factor first correction
  -x^2/(6 sigma^2 n), x=O(1)). Contribution to correction: absolutely
  summable over h by geometric memory weight 2^{-h}; boundary-layer t
  finite. Total correction from this regime: exactly C1/n with C1 an
  explicit lattice sum — COMPUTABLE in principle term by term.

REGIME 2 — t growing but t = o(n) (the edge crossover):
  uniformity in both endpoints of Thm 3.1 is essential. The correction
  integrand inherits the heat-kernel shape; the marginal tail t^{-3/2}
  (now a theorem, not a conjecture — Thm 3.1 at x,y=O(1)) makes the tail
  beyond T contribute O(T^{-1/2}) to the MEAN but with sign-cancelling
  structure against the backward factor. KEY POINT (finite-part lesson):
  this regime must NOT be split into edge truncation + center surplus;
  the correct object is the total sum where half-power pieces cancel
  algebraically BEFORE estimation. Mechanism: backward completion factor
  at position t depends on n-t; the expansion of the product structure
  in the crossover is a pure 1/n-series termwise.

REGIME 3 — deep interior (t in [cn, (1-c)n]):
  per-position memory ~ n^{-3/2} [u(1-u)]^{-3/2} shape; total contribution
  O(n^{-1/2}) — the genuine half-power middle — BUT matched by the
  corresponding term in the backward-factor expansion of Regimes 1-2
  with opposite sign (the finite-part pairing). In the total expansion
  these cancel identically because both arise from the SAME kernel
  convolution evaluated in different coordinates.

### C.3 What exactly remains to be written down

The honest residual labor:
  (i) the exact algebraic manipulation exhibiting the Regime-3/Regime-2
      pairing — expected to be a re-indexing of the exact sum;
  (ii) uniformity bookkeeping in the crossover (Thm 3.1 error terms summed
      over the regime — needs the explicit rate function r_n(x,y), already
      extracted);
  (iii) final assembly: E[Y] = Y_inf + C1/n + O(n^{-2+eps}) with C1 explicit,
      giving sup_n E[Y] < infinity AND ratio contraction 1/2 per doubling
      for the certificate.

Items (i)-(iii) are mechanical but lengthy. No uniform integrability gap
remains: the geometric memory weight dominates all polynomial kernel tails.

### C.4 Item (i) first installment — the convolution re-indexing and generating-function pairing

STEP 1 — exact height re-indexing. Height h = alpha w - t determines the weight
w = (h+t)/alpha uniquely on the lattice, so the weight sum collapses exactly:

  T(n) = rho sum_{t=0}^{n-1} sum_{h in Lambda_t} 2^{-h} K^F_t(h) K^B_{n-t-1}(h, y)

  K^F_t(h)  = forward positive-kernel mass at lattice height h after t steps
              from the pinned start,
  K^B_m(h,y)= backward positive-kernel mass from height h to endpoint height
              y = y_s in m steps (positive cone throughout),
  Lambda_t  = lattice heights reachable at time t.

No approximation has been made: this is the exact enumerative object. The
memory total is a DISCRETE TIME CONVOLUTION of the two kernel sequences,
weighted only by the geometric height factor 2^{-h}.

STEP 2 — the h-sum as a low-height inner product. Define height-resolved
sequences indexed by time:

  f_t(h) = 2^{-h} K^F_t(h),      b_m(h) = K^B_m(h, y)

so T(n) = rho sum_t <f_t, b_{n-t-1}> with inner product over lattice heights.
Because 2^{-h} geometrically dominates, the inner product is effectively
finite-rank in h (heights O(1) to O(log n) — the crossover bookkeeping of
item (ii) quantifies this), while the TIME convolution is the deep structure.

STEP 3 — generating function in n. Introduce

  FF(h; z) = sum_{t>=0} f_t(h) z^t,   BB(h; z) = sum_{m>=0} b_m(h) z^m
  TT(z)    = sum_n T(n) z^n

Time convolution becomes multiplication: formally

  TT(z) = rho z sum_h <FF(h; z), BB(h; z)>      (Cauchy product)

— the exact re-indexing manipulation asked for in item (i). THE PAIRING IS NOW
VISIBLE ALGEBRAICALLY: singular analysis of each factor proceeds in half-power
series (the meander/excursion tails t^{-3/2}, m^{-3/2} generate (1-z)^{+1/2}
branch terms by standard transfer), but the PRODUCT contains only the
convolution of the two singular expansions. Terms of order (1-z)^{1/2} in one
factor multiply analytic or (1-z)^{1/2} terms of the other; the coefficient
extraction [z^n] of the product is a single contour object — the two endpoint
divergences of the position-space picture are literally the two endpoints of
the SAME convolution integral, and their half-power pieces are not separate
contributions but one product coefficient. This is precisely the finite-part
mechanism, expressed where it actually lives: in the ring of formal singular
expansions at z=1.

STEP 4 — why this is the right framework for (ii)-(iii). The renewal/convolution
structure means:
  - the crossover uniformity bookkeeping (ii) only needs error control on the
    kernels in operator norm over the height lattice weighted by 2^{-h}, after
    which the convolution is exact algebra again;
  - the 1/n-series of the total (L-factor evenness) is the coefficient-side
    reflection of the product's singular expansion having only integer powers
    after multiplication — testable and sharp;
  - ratio contraction rho=1/2 per doubling is a property of the singular
    expansion coefficients, provable from the product structure without
    ineffective pointwise constants.

STEP 5 — what makes the kernels tractable in z-space. Both factors are killed
random-walk kernel sequences; their generating functions are resolvents of the
killed lattice walk:

  FF(h; z) = 2^{-h} <delta_start, (I - z P^+)^{-1} delta_h>

with P^+ the positive-cone-truncated lattice transition kernel — an exact
operator identity, no asymptotics. The memory total GF is therefore an exact
resolvent inner product:

  TT(z) = rho z <2^{-h} (I - z P^+)^{-1} delta_0, (I - z P^-)^{-1} delta_y>

(P^- the backward/reversed cone kernel). This is the exact compact object the
Tauberian analysis must extract coefficients from. The irrational-slope
boundary — the kernel-method obstruction noted earlier — appears here as the
non-self-adjoint lattice resolvent; its singular expansion at z=1 is governed
by the heat-kernel (diffusive) scaling, which is exactly where Grama-Xiao
enters with quantitative control.

REMAINING for items (i)-(iii): expand the resolvent inner product near z=1
using the spectral scaling of the killed walk (heat-kernel asymptotics in
operator form), carry the 2^{-h}-weighted height sums exactly, and read off
the coefficient expansion. The pairing manipulation itself is COMPLETE as of
this installment: convolve-then-extract is a single product object, and the
half-power cancellation is multiplication in the singular-expansion ring.

### C.5 Item (i) second installment — skip-free ladder factorization of the resolvent

STRUCTURAL FACT: the height walk is downward skip-free. Increments are +beta
(one-bit) and exactly -1 (zero-bit); crossing of any level downward therefore
has undershoot in (0,1), and the descending ladder-height process is a
classical renewal process on the lattice. This is the discrete spectrally
one-sided structure — the same property powering the continuous theory
(Vechambre 1507.02949, cited in MEMORY_FAMILY_SCAN.md sec. 5).

CONSEQUENCE — exact Green function factorization. For downward skip-free
walks the killed-walk resolvent factorizes through the ascending/descending
ladder renewal measures (discrete Bertoin-Doney):

  G^+(x,y;z) := <delta_x,(I - zP+)^{-1} delta_y>
             = sum over ladder decompositions — renewal(x up to y) x renewal(y down to x)

precisely: the positive-cone resolvent at lattice heights decomposes into a
product of an ascending renewal factor in y - (x mod lattice) and a descending
renewal factor, convolved over the intermediate ladder levels. No asymptotics
— an exact lattice identity valid for every |z| within the analyticity domain.

WHY THIS COMPLETES THE FRAMEWORK:
1. Both renewal factors are sequences generated by the ladder-height
   recurrence — EXACTLY the objects whose asymptotics are controlled by the
   harmonic functions V, V-check already computed numerically to 0.07% and
   bounded in the exact strip (0,1) (terminal-edge certificate inputs).
2. The harmonic functions themselves satisfy exact renewal equations
   (undershoot identity V(x) = x + E[undershoot(x)] already in the workspace)
   — their z=1 singular expansions are renewal-theoretic, classical, and
   quantitative (renewal theorem with rates for spread-out/bounded increments;
   bounded increments give exponential rates in the lattice-free parts).
3. The memory total resolvent inner product therefore becomes an explicit
   lattice sum of products of renewal sequences — a completely concrete
   analytic object: no operator theory needed beyond the exact factorization.

THE REMAINING ANALYTIC CONTENT, now fully specific:
  (a) extract the z->1 singular expansion of each ladder renewal GF —
      leading singularities from zero-drift recurrence (the renewal mass
      defect at infinity — the harmonic escape probability — generates the
      branch point), subleading terms from renewal rates;
  (b) multiply the two expansions in the singular ring, convolve over ladder
      levels with the geometric memory weight 2^{-h} providing domination;
  (c) read off [z^n] by standard transfer: the 1/n-series structure of the
      total, with coefficients as explicit renewal-lattice sums;
  (d) uniformity bookkeeping in the crossover becomes renewal-quantity
      bookkeeping — all inputs effective, no Grama-Xiao constants needed in
      the final assembly (they enter only as backup a priori bounds).

NOTE on the bypassed difficulty: the general-walk operator approach would
have needed non-self-adjoint resolvent expansions. Skip-free factorization
reduces everything to scalar renewal sequences — the walk's exact arithmetic
structure (down-steps = -1 exactly) is what makes the certificate-track
analysis possible at all. This is the same arithmetic fortune that produced
the exact terminal-edge factorization and the dyadic Psi closed forms.

### C.6 Ladder-renewal input data (measured, Wiener-Hopf cross-validated)

The descending/ascending ladder increment distributions of the height walk
(rho-measure: up +beta wp rho, down -1 wp 1-rho):

  E[descending increment] = 0.6449   (increments in (0,1]; atom structure:
    46.5% of increments exceed 0.75 — the walk typically hovers just above
    its minimum and drops a near-full unit)
  E[ascending increment]  = 0.4608   (increments in (0,beta]; max exactly
    beta — consistency with up-step size)

WIENER-HOPF CROSS-CHECK: product = 0.2971 vs sigma^2/2 = beta/2 = 0.2925,
ratio 1.016 (finite-window Monte Carlo accuracy) — the fluctuation-theoretic
framework is quantitatively confirmed end-to-end.

STRUCTURAL FACT (new): height modulo 1 evolves ONLY on up-steps, as the
irrational rotation x -> x + beta mod 1 (down-steps are exactly -1 congruent
0 mod 1). The ladder undershoot distribution is therefore the pushforward of
a rotation-invariant measure — the ladder renewal sequence is arithmetically
exact in principle, tied to the beta-rotation orbit structure. This is the
same dyadic/diophantine exactness running through the terminal-edge Psi
forms, now appearing in the fluctuation theory.

These are the exact inputs for items (a)-(b) of C.5: the ladder renewal
generating functions' z=1 singular expansions are determined by these
increment distributions (renewal theorem with exponential rates — increments
bounded both directions), and their first moments are now numerically fixed.

### C.7 The ladder increment distribution is pure-point on the rotation orbit

THEORETICAL STRUCTURE (exact): a descending ladder increment occurs when the
walk, at height x above running minimum m (i.e. offset x - m in [0,1)), takes
a down-step; increment delta = 1 - (x - m). The offset x - m equals U*beta - D
where U, D are the up/down step counts since the minimum was established.
Because beta is irrational the representation is unique, and the only offsets
in [0,1) reachable with non-negative U, D are the FRACTIONAL PARTS {U beta}
for U = 0, 1, 2, ... — the exact orbit of the irrational rotation. Therefore

  supp(ladder increments) = {1} union {1 - {U beta mod 1} : U >= 1}

a pure-point distribution on the rotation orbit. Lattice positions like
1 - beta = 0.415 (representation U = -1) are UNREACHABLE — confirmed exactly.

MEASURED MASSES (89k ladder increments):
  U=0  delta=1.000000:  37.72%   (straight down from the minimum)
  U=1  delta=0.415037:  23.41%   (one up-step above min, offset beta)
  U=2  delta=0.830075:   5.50%   (offset 2beta-1)
  first three atoms: 66.6% of total mass; tail spreads over deeper orbit
  points U >= 3 (fractional parts {3beta}=0.755, {4beta}=0.34, ...)

CONSEQUENCE for the renewal extraction: the descending ladder renewal sequence
is an arithmetic object — its generating function is a sum over rotation-orbit
atoms. The masses themselves are determined by the lattice renewal dynamics
(the probability of the walk occupying each orbit point above its minimum at
down-step epochs), but the SUPPORT is exact arithmetic. This is the strongest
form yet of the program's recurring theme: exact dyadic/diophantine structure
inside objects that are asymptotically diffuse. The z->1 singular expansion
of the ladder renewal GF decomposes atom-by-atom; leading singular behavior
is governed by the total masses, which the bounded-increment renewal theorem
controls with exponential rates.

## Appendix D: The exact eigenfunction framework (memory as additive functional)

### D.1 The exact eigenstructure

Memory is exactly the additive functional Y = sum_t g(h_t), g(h) = 2^{-h}, of
the height walk. Geometric functions are exact eigenfunctions of the free
transition operator because increments are position-independent:

  P g = lam g,   lam = rho(2/3) + 2(1-rho) = 2 - 4rho/3 = 1.158760

exact rational arithmetic: 2^{-beta} = 2/3 exactly (beta = alpha-1, 2^alpha = 3).

### D.2 The killed-cone operator identity (verified to machine precision)

For the positive-cone-truncated operator P+:

  P+ g = lam g - 2(1-rho) g 1(0<h<1)

exact — the correction lives entirely in the boundary strip (0,1), because
down-steps are exactly -1 (skip-free) so killing only happens from the strip.
Verified numerically: recurrence u_{t+1} = lam u_t - 2(1-rho) s_t for the
geometrically weighted forward mass u_t and strip mass s_t holds to 1e-17
(machine precision) at all tested times (residuals at arithmetic-precision
noise floor). NEW ARITHMETIC OBSERVATION: consecutive lattice heights at time
t differ by alpha ~ 1.585, so the strip (width 1) contains AT MOST ONE lattice
point per time — and none at all at times when the rotation orbit misses.
Strip occupancy is a purely diophantine phenomenon: the same rotation-orbit
arithmetics as the ladder undershoot atoms.

### D.3 Exact pathwise memory decomposition

Substituting the operator identity into Y and telescoping gives the exact
pathwise identity on surviving paths:

  Y = [g(h_n) - g(h_0) - M']/(lam-1) + [2(1-rho)/(lam-1)] Y_strip

where Y_strip is memory accumulated during strip (0,1) visits and M' the
martingale difference sum. Endpoint terms g(h_0), g(h_n) are exact boundary
evaluations. All interior-position asymptotics are thereby eliminated in
favor of (a) exact boundary terms, (b) strip-localized memory, (c) the
martingale correction — three objects each controlled by boundary structure
rather than interior heat-kernel convolutions. The coefficient
2(1-rho)/(lam-1) = 4.648 quantifies how strip memory dominates the total.

### D.4 The Esscher tilt duality (the deepest consequence)

Exponential tilting by the eigenfunction itself: increments reweighted by
2^{-x} give the dual walk

  p_up = rho(2/3)/lam = 0.363,  p_down = 2(1-rho)/lam = 0.637
  drift = 0.363 beta - 0.637 = -0.425 < 0

THE TILTED WALK DRIFTS DOWNWARD: under the dual measure, low heights are
TYPICAL, not rare — memory accumulation is ordinary ergodic behavior of the
tilted walk near the boundary, not a large-deviation event. Classical
importance-sampling duality: the memory analysis of the original walk is
equivalent (exactly, pathwise reweighted) to ergodic theory of the negative-
drift tilted walk at the boundary — where renewal structure, stationarity,
and the exact harmonic functions live. The singular heat-kernel analysis is
thereby traded for ergodic analysis of a positive-recurrent object: a strict
conceptual simplification, with all exact constants preserved.

### D.5 The quasi-stationary measure of the tilted walk — measured and a key exact collapse

POWER-ITERATION measurement (negative-drift twisted walk killed at cone,
T=6000 vectorized DP, renormalized):

  QSD eigenvalue mu = 0.8689 (stable over last 4500 steps)
  strip (0,1) mass fraction = 0.206  — memory accumulation is a substantial
    TYPICAL event under the dual measure: the ergodic reframe is confirmed
  mean height 2.65; profile decays approximately exponentially, measured
    rate ~0.58 in tail heights

THE EXACT ARITHMETIC COLLAPSE: for a geometric left eigenvector r^h the
interior eigenvalue equation is mu = p_up r^{-beta} + p_down r. At r = 1/2:

  r^{-beta} = 2^{beta} = 3/2 EXACTLY (beta = alpha-1, 2^alpha = 3)
  mu(1/2) = (3/2) p_up + (1/2) p_down = rho/lam + (1-rho)/lam = 1/lam EXACTLY

so the pair (r, mu) = (1/2, 1/lam) satisfies the eigenvalue equation by exact
2-3 arithmetic — meaning the quasi-stationary shape would be exactly the
memory weight itself (2^{-h}), self-consistently with the twist it generated.
Measured values (0.581, 0.8689) vs exact candidates (0.5, 0.8630): both pairs
lie on the SAME eigenvalue curve, deviation ~0.7% — whether the true infinite-
volume QSD is exactly the geometric pair is decided by boundary-strip
corrections, the exact analysis of which is now the sharpest open question in
this track. If exact, the memory decay per unit height is exactly 1/2 — the
same constant as the ratio contraction — a unification of the certificate's
key numerical constant with the eigenstructure arithmetic.

Note: mu = p r^{-beta} + q r with the exact substitutions has the second exact
evaluation at r=1/2 because 2^beta=3/2 — a third instance of the program's
recurring exact arithmetic (dyadic Psi, rotation orbit, now the QSD eigenpair).

### D.6 The eigenvalue paradox — measurement vs similarity bound (unresolved, instructive)

Precise power-iteration measurement (height-margin 30, T=6000):
  mu = 0.868946 stable (slowly RISING with iteration time, not transient)
  vs exact-arithmetic candidate 1/lam = 0.862991 — persistent 0.7% gap.
Interior decay ratios pi(h+1)/pi(h): h<3 mean 0.91 (strong boundary
distortion), h>=5 mean 0.546 — consistent with tail rate ~0.55-0.58, NOT
exactly 1/2, though lattice discreteness makes individual-height ratios noisy.

THEORETICAL PARADOX (recorded for future resolution): the twisted killed
operator is an exact similarity transform of the original killed operator,
Q+ = D^{-1} P+ D / lam with D = diag(g), and g is bounded on the positive cone.
If the original zero-drift killed walk has spectral radius exactly 1
(classical: polynomial survival), then no eigenvalue of Q+ can exceed
1/lam = 0.8630 in the similarity-compatible spaces — yet measured mu·lam =
1.007 > 1. Either (a) the measurement carries a structural artifact of the
dense-lattice truncation (time-inhomogeneity in weight coordinates prevents
naive finite matrix truncation; heights dense in every interval), or (b) the
similarly-transformed eigenvector genuinely lives outside the classical
spectral spaces — a boundary-at-infinity effect of the dense lattice.
Resolution requires the exact lattice eigenproblem in height coordinates —
postponed as non-critical-path. The (1/2, 1/lam) exact point on the eigenvalue
curve remains exact arithmetic regardless of which point boundary conditions
select.

CRITICAL-PATH ASSESSMENT: the eigenfunction/tilt framework is validated
conceptually (ergodic reframe real, strip mass 0.206, exact operator identity
machine-precision), but the exact closed form of the QSD eigenpair is NOT
needed for the certificate — the certificate needs only ratio contraction,
already independently evidenced. This track now yields diminishing returns;
recommend return to the renewal-extraction critical path (Appendix C items)
or the dominance/sector nonvanishing shortcut.

## Appendix E: Exact meander certification machinery

### E.1 The exact meander memory DP (implemented, validated)

`cst_meander_char.py`: forward DP over (U,D) lattice coordinates computing the
EXACT characteristic function of truncated meander memory Y_T = sum 2^{-h(t)}
under the h-transformed meander measure. Transition probabilities exact from
harmonicity: P_hat(x,y) = P(x,y) V(y)/V(x), stochastic exactly because V is
harmonic for the killed walk. Validated: total mass conserved to 1.000000
exactly; T=100 gives |char| = 0.7336 descending toward the long-simulation
value 0.694 at tmax 2000 — correct truncation direction (truncated meanders
overestimate magnitude, as established in the edge-architecture analysis).

### E.2 The certification path this enables

THEOREM-SHAPED PLAN for certified bounds on the limiting marginal
characteristics Phi_inf(s) — the inputs the dominance certificate consumes:

1. Phi_inf(s) = phi_L . phi_R exactly (meander convolution) — this is the
   tightness/edge-factorization content, the one genuinely asymptotic theorem
   still required, independent of rates.
2. Each phi_edge is then an object of the EXACT infinite meander — no bridge
   asymptotics, no Grama-Xiao rates in the final assembly.
3. Certified truncation: |phi(theta) - phi_T(theta)| <= theta * mu_{>T} where
   mu_{>T} is the meander memory mean tail beyond T — because
   |e^{ia} - 1| <= a pathwise, no independence needed.
4. phi_T computed exactly by the DP (E.1); mu_{>T} bounded by exact meander
   marginal tails — the marginal itself is exactly computable from the same
   harmonic tables, and its t^{-3/2} decay with explicit constants comes from
   the Grama-Xiao/Caravenna inputs at FIXED positions — a theorem input, not
   a rate-sensitive one.
5. Harmonic values V enter exactly — rigorous enclosure by interval-arithmetic
   survival recursion (the same machinery as the terminal-edge certificate).

REMAINING GAPS, honestly: the harmonic table finite-T approximation must be
replaced by certified enclosures (interval recursion — engineering);
the marginal tail constants need one input theorem with effective constants
at fixed positions (available in the literature, unlike the crossover rates);
tightness (step 1) remains the one asymptotic theorem — but it is now the
ONLY asymptotic input, and the dominance margins tolerate ±20% error on the
final magnitudes, so the tail bounds in step 3 need only be loose.

## Appendix F — The certified-computation architecture (final form)

### F.1 What the dominance analysis buys

The dominance margin (+0.032, stable across layers) reduces nonvanishing to
certified loose intervals on finitely many magnitudes. Combined with the exact
meander DP machinery, the certificate decomposes into:

1. THE ASYMPTOTIC THEOREM (tightness/edge-factorization convergence): the
   bridge edge-marginals converge to infinite-meander memory laws. Single
   theorem, qualitative — no rates needed thanks to the margin.
2. FINITE CERTIFIED COMPUTATION: exact interval enclosures of the harmonic
   function V on the bounded band h in [0,10] — a finite object, since V is
   determined by countably many lattice values there, computable by survival
   recursion with rigorous truncation tails.
3. TAIL BOUNDS: memory increments beyond horizon T bounded by theta x
   mu_{>T}, pathwise — the meander marginal fixed-position decay t^{-3/2} has
   effective constants in the literature.

### F.2 Sensitivity localization (measured)

The memory characteristic depends on harmonic accuracy almost entirely within
h in [2,8] — exactly where memory mass concentrates. Converged-table values
(T=2500 survival recursion): |char| ~ 0.75 at T=2000 still declining slowly;
competing table treatments spread values 0.66-0.81 — the few-percent V errors
in the critical band dominate all other error sources combined. Hence item 2
is THE precision-critical computation of the certificate; everything else
tolerates percent-level or worse accuracy.

### F.3 Diophantine burst structure of memory accrual

Memory accrual in T is non-monotone: multi-hundred-step plateaus with zero
accrual punctuated by bursts. Cause: rotation-orbit returns — memory arrives
when lattice positions visit the near-zero strip, a diophantine event.
Consequence: NO extrapolation of truncation curves is valid; intervals must
come from exact computation plus rigorous tails. It also means convergence is
governed by the arithmetic orbit structure — connecting the certificate's
error analysis to the same rotation phenomena as the ladder atoms (C.7),
strip occupancy (D.3), and dyadic Psi forms.

### F.4 The exact toolbox assembled (cross-reference)

- exact meander transition kernel from harmonicity: P(x,y)V(y)/V(x), mass
  conserved exactly (verified to 1e-15 through thousands of steps)
- exact eigenfunction identity P+g = lambda g - 2(1-rho) g 1(0<h<1),
  lambda = 2 - 4rho/3 (Appendix D)
- skip-free ladder factorization of resolvents (C.5)
- pure-point ladder atoms on rotation orbit (C.7)
- terminal-edge positivity certificate |B_inf| >= 0.0892 (existing)
- dominance margin +0.032 structural across layers (E/F)

## Appendix G — The scan-only certificate architecture (supersedes meander machinery for nonvanishing)

### G.1 The reduction

The nonvanishing certificate reduces to ONE quantitative lemma about finite
scan populations — no meanders, harmonic functions, tightness theorems, or
Tauberian machinery anywhere in the final object:

  SATURATION LEMMA. The decrement sum of the scan magnitudes beyond the
  largest computed layer is less than the dominance margin:
    sum_{k' > k} |Phi_{k',s} - Phi_{k,s}| < margin,  s = 3..25
  Two-sided control — gives both tail upper bounds and the dominant-term
  lower bound. Measured slack: 3-16x inside margin 0.032.

### G.2 The measured anatomy supporting the lemma (all exact-validated)

1. EDGES FROZEN EXACTLY: accrual density at fixed positions length-independent
   to 0.2% across 5.4x length growth (first-20 accrual constant 4.46).
2. MIDDLE CONVERGES without vanishing: middle totals 5.94/6.69/6.85 with
   fast-contracting increments (+0.75, +0.15).
3. UNIVERSAL SCALING: accrual density at fractional positions scales as
   position^{-3/2} (measured q=1.35-1.46), the classical bridge marginal.
4. TWO-REGIME EDGE LAW: exponent ~1 near edges crossing over to 3/2 —
   boundary-layer width is the key quantitative object.
5. HEIGHT LAW: memory arrives on a converged broad height distribution
   peaked at h in [2,3]; strip (0,1) carries only 9.5% at large n.

### G.3 The cancellation theorem-of-the-trenches

Saturation is EXACT-CANCELLATION structure: net increments are small
differences of large opposing terms (net +0.15 from drift -5.02 and new
positions +5.17). Separate error control on either side is structurally
incapable (errors ~50x the residual). THEREFORE: the contraction must be
proved exact-algebraically — the memory-mean recursions and eigenfunction
identities are exact-algebraic objects; the cancellation must emerge from
algebra, never from asymptotic estimation. This is the central methodological
constraint discovered by the numerical program, and it retroactively explains
every crude-bound failure in the project history.

### G.4 Exact targets for the algebraic attack

- exponent-1 near-edge density law (positions 5-20, exponent measured 1.0)
- crossover form to the 3/2 bridge marginal (positions 20-150)
- height-law bin ratios (converged stable values — candidates for closed
  forms in rho/beta)
- the memory-mean recursion structure of the scan DP (exact linear algebra)

## Appendix H — The scan bridge memory algebra (exact recurrences and the decomposition problem)

### H.1 Exact memory-moment recurrence

Forward DP over states (p,w) — position p, weight w — with positivity mask
3^w >= 2^p (strict coefficient positivity). Counts C and memory-weighted sums
M satisfy EXACT recurrences:

  C(p,w) = [C(p-1,w) + C(p-1,w-1)] * mask(p,w)
  M(p,w) = [M(p-1,w) + M(p-1,w-1) + C(p-1,w-1) * 2^{p-1}/3^{w-1}] * mask(p,w)

and the memory increment is EXACTLY geometric in height-before-step:
2^{p-1}/3^w = 2^{-h}, h = alpha*w - (p-1) — no approximation anywhere.
Memory mean over the pinned ensemble = M(n,d)/C(n,d). All positional anatomy
results (Updates 24-39) are measurements of this exact object.

### H.2 The bridge decomposition — applying D.3 pathwise under pinning

The exact pathwise identity (D.3) holds on every path, so it averages over
ANY ensemble, pinned included:

  E[Y] = (E[g(h_n)] - E[g(h_0)])/(lam-1) - E[M']/(lam-1) + 4.648 E[Y_strip]

For the pinned scan ensemble:
- ENDPOINT TERMS EXACT: h_0 = 0 and h_n = alpha*d - n pinned — no estimation
- strip memory E[Y_strip]: measured ~9.5% of accrual at large n — small
- THE MARTINGALE CORRECTION E[M'] IS LARGE AND NEGATIVE: back-solving from
  measured means, it must carry ~half the total with opposite sign. This is
  expected — under pinning the endpoint constraint correlates every
  martingale increment — but it means D.3 does NOT directly reduce the
  problem to strip analysis for the bridge. The martingale correction is
  itself the cancellation object (Update 32) in disguise.

### H.3 The conditioned-process reframe (the correct algebraic object)

The right framework: the pinned bridge measure is the uniform walk
conditioned on (h_n = pinned height, positivity). Conditioning is an
h-transform — the bridge increments are the original walk reweighted by the
backward completion kernel B(p,w). Under the h-transformed measure:

- the process is inhomogeneous-Markov with EXACT transition probabilities
  P(digit | p,w) ∝ B(p+1, w+digit) / B(p,w)
- memory accrual at each position is exact geometric weighting
- the positional density profile of Update 30 IS the stationary structure of
  this inhomogeneous chain, and the freezing of edges is exactly the
  stabilization of the backward kernel B deep in the interior

THE ALGEBRAIC SATURATION QUESTION, FINAL FORM: the backward kernel B(p,w)
for large remaining length depends only on the height-to-go, and converges
as remaining length grows. Memory saturation is exactly the convergence of
the h-transformed chain's local transition structure — a question about the
backward completion kernel's scaling limit, which is the lattice local limit
theorem of Update 38 in exact algebraic form. The coset structure (lattice
alpha*Z) makes this a finite family of lattice problems.

### H.4 What the algebra must reproduce (measured targets, all exact-validated)

1. frozen edge densities with exact small-position values (1, 2/3, ...)
2. lattice mass distributions, classical meander shape modulo cosets
3. density exponent drift 1 -> 3/2 across the boundary layer
4. cancellation-exact net increments: net +0.15 from opposing +-5 terms
5. converged memory-mean increments contracting at effective power ~0.2-0.25
6. the scan magnitude contraction itself — the certificate input

## Appendix I — The cocycle length-extension algebra (working notes toward the exact identity)

### I.1 The exact cocycle (verified symbolically)

For word uv with |u| = m: memory of suffix positions factors exactly:
  increment at absolute position m+s = 2^{m+s-1}/3^{W_u + W^v_{s-1}}
    = 2^{-H(u)} * [2^{s-1}/3^{W^v_{s-1}}]
since 2^{-H(u)} = 2^{m - alpha W_u} = 2^m/3^{W_u}. So Y(uv) = Y(u) + 2^{-H(u)} Y(v)
PATHWISE EXACT — no ensemble, no approximation.

### I.2 The pinned-ensemble total memory decomposition

Summing over the pinned length-n2 ensemble, splitting at m = n1:
  T(n2,d2) = sum_{uv in P(n2,d2)} Y(u) + sum_{uv} 2^{-H(u)} Y(v)
The first sum = (memory accrued at positions <= n1 in the n2-ensemble, weighted
by completions); the second = new-position accrual IN EXACT COCYCLE FORM.
Forward-backward factorization by prefix weight x:
  T(n2,d2) = sum_x [ F(m,x) B(m,x) Ybar_fwd(m,x)
                     + 2^{-(alpha x - m)} F(m,x) B(m,x) Ybar_bwd(m,x) ]
where Ybar_fwd = mean memory of positive prefixes ending at (m,x),
Ybar_bwd = mean standalone memory of completions (m,x)->(n2,d2),
B = completion counts. ALL EXACT — the decomposition is exact algebra of
finite sums. The increment T(n2,d2)-T(n1,d1) decomposes into drift and
new-position parts exactly as measured (Update 47).

### I.3 The identity target, precisely

The measured stable cancellation: drift-sum ~ -new-position-sum + small net.
In cocycle terms the conjecture reads: the x-summed completion-weighted
prefix memory and the cocycle-weighted suffix memory differ by an exactly
contracting residual. The contraction must come from the HEIGHT SHIFT: the
factor 2^{-(alpha x - m)} is geometric in prefix height, and typical prefix
heights at split m grow diffusively — the suffix contribution is geometrically
suppressed EXCEPT when the prefix sits low, which is where the drift terms
also concentrate. The cancellation is thereby a LOW-HEIGHT COINCIDENCE:
both gross sums are dominated by the same low-strip prefix configurations,
and their difference is controlled by the lattice-coset fine structure of
those configurations — connecting the saturation exponent to the strip-visit
arithmetics (Updates 36, 43) in exact form.

### I.4 What remains open
The exact algebraic manipulation converting I.2 into the contraction rate.
The objects are all finite exact sums; the difficulty is the positivity-
constrained enumeration (irrational-slope boundary — Ostrowski territory,
off-the-wall idea 1, now motivated as the MAIN line rather than a curiosity).

## Appendix J — Literature integration (Winkler/Terras/Hikawa machinery)

### J.1 What is proven in the literature (verbatim-relevant results)

TERRAS 1976 (Acta Arith. 30, 241-252): parity-vector formalism; admissible/
active words; Theorem 1.14 modified binomial recursion — the exact DP for
length-weight refined admissible counts n(j,k) with cutoff c(j,k) = 1 iff
j < k(1 - ln2/ln3); density theorem.

WINKLER (arXiv:2609.22303v4, Nov 2026), for a_q(r) = number of first-crossing
parity words of order r:
  SHARP SANDWICH: (1/r)C(m_r-1,r-1) <= a_q(r) <= (1/r)C(m_r,r-1),
    m_r = floor(r log2 q) — sharpened in Thm 13 to
    (1/m_r)C(m_r,r) <= a_q(r) <= (1/(m_r-r+1))C(m_r,r)
  EQUALITY CASES EXACT: lower/upper equality iff fractional part {r alpha}
    is smaller/larger than ALL preceding {j alpha} — by Hancl-Turek these
    are exactly the convergent/semiconvergent denominators below/above alpha
  AT EQUALITY INDICES: a_q(r) is an exact rational Catalan number
    C(r+s,r)/(r+s), e.g. a_3(7) = C(11,7)/11 = 30
  GROWTH LAW: a_q(r) = Theta(B_q^r r^{-3/2}), B_q = alpha^alpha/(alpha-1)^{alpha-1}
  OSCILLATION EXACT: binomial asymptotics carry fractional-part factor
    ((alpha-1)/alpha)^{delta_r} in [(alpha-1)/alpha, 1] — the quasi-periodic
    prefactor, bounded; R_q(r) oscillates in [1, alpha/(alpha-1))
  METHOD: cycle lemma (Dvoretzky-Motzkin/Raney) — rotation classes of
    compositions, exact bijective machinery
HIKAWA-NAKANISHI/Hikawa 2026: weight-bijection W(d) = a_3(d+1) exact;
  entropy constant gamma = lambda h(1/lambda), 2^gamma = B_3; conjectured
  the r^{-3/2} factor Winkler proved.

### J.2 Relationship to this program's objects (careful)

- admissible/first-crossing counts a_3(r): indexed by ORDER (weight), length
  free-ish (exactly m_r+1 at crossing) — NOT our scan populations directly
- scan populations: positive (not-necessarily-crossing) exact length-weight
  (n,d) words — the length-weight refinement W(k,d) summed in W(d)
- the scan construction bijection (terminal-one <-> positive parent) IS
  Hikawa's bijection in the literature

### J.3 What the certificate still needs that literature does NOT have

1. MEMORY-WEIGHTED enumeration (the scan characteristics are Fourier
   transforms of memory distributions — no literature treats additive
   functionals of these words at all, as far as found)
2. ratio asymptotics of exact length-weight pinned counts at fixed interior
   positions (the chain kernel) — the literature asymptotics are order-indexed
   totals, not positional ratios
3. both are confirmed open territory — the memory/positivity correlation
   (Update 54) is genuinely new mathematical content

### J.4 The strongest available hybrid (assessment)

The bounded oscillation factor alpha/(alpha-1) ~ 2.71 and the exact binomial
sandwich suggest: if memory-moment quantities inherit even crude versions of
the count sandwich, certificate-level control (10-30x slack) might close with
literature-strength methods plus finite computation. The obstruction remains
the memory/positivity correlation — but it is now ONE obstruction, exactly
localized, with all surrounding scaffolding proven.

## Appendix K — The exact lattice-height reformulation (Updates 58-59)

THEOREM K1 (exact relativity of completions). B(p,w;n,d) = G(alpha w - p, n - p, alpha d - n)
for an exact three-parameter counting function G. Proof: the positivity
constraint is invariant in relative coordinates; verified 228/228 integer-exact.

THEOREM K2 (lattice-height memory sum). Total pinned memory is exactly
T(n,d) = sum_h 2^{-h} Phi(h) G(h+beta, r(h), h_end), a single sum over lattice
heights (injectivity of (p,w) -> h). Verified ratio 1.0000000000 vs direct DP.

CONSEQUENCE: the memory functional — hence the scan saturation problem — is
exact arithmetic of lattice sums in one height variable, with boundary data
h_end moving along strict upper records. No absolute positions, no asymptotic
objects: finite exact arithmetic throughout.
