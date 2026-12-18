# RATIONAL-SLOPE KERNEL DERIVATION — the proof-of-concept executed
## measured 2026-12-14 — step 1 of CORRECTION_EXPANSION_ATTACK §6

The rationalized scan object at convergent P/Q (here 19/12) is a 1-D lattice
walk that the kernel method handles EXACTLY. This document records the
derivation and its numerical verification.

## 1. The exact object

Height walk on h in Z, h>0 (positivity = Pw - Q pos > 0), steps
    digit 0 (w->w):   h -> h - Q        (= -12 at 19/12)
    digit 1 (w->w+1): h -> h + (P-Q)    (= +7  at 19/12)
Length n = pos.  Reachable heights satisfy h == 7 n (mod 19) — the period-P
coset structure (both steps shift the residue by the same amount).

Characteristic at (n, w0):  Phi = D(n,h)/C(n,h),
  C = # positive words ending at height h   (plain count)
  D = same paths weighted by prod over digit-1 steps of
      exp(-2 pi i * 2^{-h_src/Q} / 27)     (the memory Fourier phase)
Equivalently  Phi = E[ exp(-2 pi i M / 27) ],  M = sum_{up-steps} 2^{-h/Q}.

## 2. Kernel method -> exact growth rate (VERIFIED)

Recurrence  a_{n+1,k} = a_{n,k+Q} + [k>P-Q] a_{n,k-(P-Q)}  gives GF
F(t,x) = sum a_{n,h} t^n x^h satisfying
    F [1 - t (x^{-Q} + x^{P-Q})] = A_0 - t x^{-Q} B(t,x)
Kernel  K(t,x) = 1 - t(x^{-Q}+x^{P-Q}) = 0  <=>  t = x^{Q}/(1+x^{P}).
The x^P is the period-P signature.  Maximizing t(x) over x>0:
    x_c^P = Q/(P-Q)   [here (12/7)^{1/19}],   t_c = x_c^Q/(1+x_c^P).
Growth rate  mu = 1/t_c.

At 19/12:  mu = (19/7)(7/12)^{12/19} = 1.9311390062938603  EXACT.
Verified vs exact-integer DP: free fit ln mu = 0.658016 vs 0.658110
(agreement ~1e-4, finite-n drift).  CONFIRMED.

## 3. Algebraic exponent = -3/2 (pinned), two-term expansion (VERIFIED)

Record points have FIXED height: at (k,d) records, 19d-12k = -1 for all
checked records, so evaluation height
    h_s = P w0 - Q pos = 19(d-2) - 12(k-1-s) = 12 s - 27   (indep of k).
Thus Phi_{k,s} is a BRIDGE TO FIXED HEIGHT h_s as length pos -> infty.

Pinned count a_n[h] fit (exact-int DP, n to ~1050):
    a_n[h] ~ mu^n n^{-3/2} ( C0(h) + C1(h)/n + ... )
residual rms ~1e-5 over n in [300,1050] — the two-term form is essentially
exact.  C0, C1/C0 extracted per height (h=9,21,33,45,57).

## 4. Characteristic correction REPRODUCED to 5 decimals (phase resolved)

Complex DP for deformed count d[n][h], Phi(n,h)=d/c at h=9 (s=3), fit
Phi = L + c1/n + c2/n^2 over populated n (n == 4 mod 19), n in [1200,3600]:

    computed (raw DP):   L = -0.33812 - 0.31493i ,  |L| = 0.4615
    certificate s=3:     L = -0.401684 - 0.228465i , |L| = 0.4619

The two differ by EXACTLY one frequency quantum:  computed_L * e^{-2 pi i/27}
= -0.40168 - 0.22847i  == certificate L to 5 decimals.  I.e. the certificate's
memory M_cert = M_dp + 1 (one extra unit — a pinning/boundary increment).
Applying the same rotation to c1:

    computed c1 * e^{-2pi i/27} = -18.886 - 26.079i
    certificate      c1         = -18.891 - 26.085i     (match ~0.005)

Fit residual rms ~ 1e-9 over the tail — the expansion
Phi = L + c1/n + c2/n^2 + ... is essentially EXACT at rational slope.
Every coefficient of the certificate's raw s=3 characteristic is now
reproduced by an independent h-walk DP up to a known one-quantum convention.

## 5. EXACT KERNEL EQUATION — derived and validated to 50 digits

Grand GF  F(t,x) = sum_{n>=1} sum_{h>=1} a_{n,h} t^n x^h  (a_{n,h} = # positive
words of length n ending at height h; a_1 concentrated at h=7).

Functional equation from the recurrence  a_{n+1,k}=a_{n,k+12}+[k>=8]a_{n,k-7}:

    F(t,x) * [1 - t(x^{-12}+x^7)] = t x^7 - t x^{-12} B(t,x)
    =>  F(t,x) = t ( x^{19} - B(t,x) ) / ( x^{12} - t(1+x^{19}) )

where B(t,x)=sum_{j=1}^{12} b_j(t) x^j is the boundary GF (paths ending at
heights 1..12).  The kernel denominator vanishes at t=x^{12}/(1+x^{19}).

BOUNDARY CONDITIONS (kernel method): at each of the 12 "small" roots
x_i(t) of  x^{12}=t(1+x^{19})  (|x_i|<1), analyticity of F forces

    B(t, x_i(t)) = x_i(t)^{19}        (i=1..12)

a 12x12 Vandermonde system for b_1..b_12.  SOLVED NUMERICALLY (mpmath,
polyroots + lu_solve) and VALIDATED:

  M(t)=F(t,1)=sum_n T(n) t^n  matches exact-integer DP to 50 digits at
  t=0.2,0.3,0.4.  Pinned GF  F_9(t)=[x^9]F  matches DP to ~45 digits at
  t=0.3,0.4,0.45.  THE KERNEL EQUATION IS EXACT.

mu is algebraic of degree 19:  mu^19 = 19^19/(7^7 * 12^12)  (verified).
Dominant singularity t_c=1/mu=0.5178291136685945; at t_c two small roots
coalesce at x_c=(12/7)^{1/19} -> square-root branch -> n^{-3/2} (the
Vandermonde goes singular exactly there, confirming the mechanism).

## 6. What remains for the analytic c1

c1(h) = L(h) * ( D1(h)/D0(h) - C1(h)/C0(h) )   [ratio of subleading coeffs]
Plain-count C0,C1 now extracted numerically; analytic values need the
Puiseux expansion of F_h(t)=[x^h]F about the coalescing-root singularity
(boundary solve degenerates -> needs confluent/Puiseux treatment of the
12x12 system — the specialist step).

The DEFORMED count D is the harder piece: the phase weight e^{i theta(h)}
is height-dependent (breaks translation invariance) BUT -> 1 exponentially
in h (2^{-h/Q}), a boundary-localized compact perturbation.  As a tilted
transfer operator T_theta it has the SAME spectral radius mu and (via the
diffusive gap, Lemma 3) same n^{-3/2}; c1 is the spectral perturbation
coefficient.  For rational slope this is a finite-checkable truncated-
operator computation; for the proof it is the band-edge expansion.

## 7. DEFORMED WALK — exact characterization + exponential expansion

From cst_rational_scan_pq.cpp (lines 40-84), the deformed ensemble at rational
slope P/Q is a killed height walk h in Z_{>0} (coset h == 7n mod 19 at 19/12):

  0-digit (down-step):  h -> h-12,  weight 1
  1-digit (up-step):    h -> h+7,   weight w(h_src)=exp(-2 pi i * 2^{-h_src/Q}/27)
                        h_src = P*w - Q*pos  = height BEFORE the step
  killed at h<=0;  initial state h=0 forces first up-step with w(0)=e^{-2pi i/27}
                        <- this is the "one extra memory quantum" = phase convention.

The characteristic is Phi = D/C, ratio of deformed to plain pinned counts.

KEY STRUCTURAL FACT (new): the phase weight expands as a sum of exponentials.
  w(j) = exp(-2pi i * 2^{-j/Q}/27) = sum_{m>=0} c_m * 2^{-j m/Q},  c_m=(-2pi i/27)^m/m!
       = sum_m c_m r^{jm},   r = 2^{-1/Q}.
Hence the height-weighted GF  D_w(t,x)=sum_j w(j) D_j(t) x^j  satisfies
  D_w(t,x) = sum_{m>=0} c_m * D(t, x * 2^{-m/Q})
a convergent (factorial c_m, geometric 2^{-m/Q}) SCALE-FUNCTIONAL equation.
The deformed count GF D(t,x) therefore obeys a closed functional equation
coupling D(t,x) to D(t,x*2^{-m/Q}) — a q-difference equation in x.  Since
2^{-m/Q}->0 the "tail" arguments collapse to x=0 (boundary data), this is a
finite-type deformation of the plain kernel problem and is the concrete route
to analytic c1, c2.

## 8. c1 FULLY DECOMPOSED + VERIFIED (plain count now analytic)

Plain pinned count a_n[h] ~ mu^n n^{-3/2} (C0(h)+C1(h)/n):
  C0 = -19A/(2 sqrt(pi mu))  [A = Puiseux coeff of (tc-t)^{1/2} in F_h]
  For h=9:  C0=1.40339, and the transfer through G(u)=F_9/t^4 (u=t^19) with
  series reversion s=1-(1-z)^19 gives K0=-0.835425290588, K1=-0.414058935693,
  beta0=-K0/(2sqrt pi)=0.235669, beta1=-3K0/(16sqrt pi)+3K1/(4sqrt pi)=-0.08683
  =>  C1/C0 = -1.0002  (DP fit: -1.0004).  CLEAN: a_n ~ mu^n n^{-3/2} C0 (1-1/n).

Deformed pinned count D_n[h] ~ mu^n n^{-3/2} (D0(h)+D1(h)/n):  (complex DP)
  h=9:  D0=-0.474559-0.441983i ,  D1=-17.0216-41.3112i ,  D1/D0=62.62+28.73i

Characteristic  Phi=D/C = L + c1/n + ...  with
  L   = D0/C0            (= -0.33812-0.31493i ; *e^{-2pi i/27} -> cert value)
  c1  = L * ( D1/D0 - C1/C0 )
     = (-0.40168-0.22847i)(62.62+28.73i - (-1)) = -18.99-26.07i
  vs certificate -18.891-26.085i.   MATCH ~0.1.  MECHANISM VERIFIED END-TO-END.

So c1 = L*(D1/D0 - C1/C0): it is the DIFFERENCE of subleading ratios.  The
plain part C1/C0=-1 is now analytic; the deformed part D1/D0=62.62+28.73i is
the remaining target — it is the band-edge spectral coefficient of the tilted
(Feynman-Kac) operator T_theta, equivalently the memory characteristic's
finite-length correction.

## 9. SAME-KERNEL REDUCTION (finite boundary system) — the proof mechanism

Derivation (verified): with B(t,x)=sum_{j=1}^{12} A_j(t) x^j the GF of heights
1..12 (which cannot be down-step sources, since j-12<=0 is killed):

  plain:     F(t,x) [1-t(x^{-12}+x^7)] = t x^7 - t x^{-12} B_F(t,x)
             = t(x^{19}-B_F)/(x^{12}-t(1+x^{19}))     [matches §5 exactly]

Truncate phase w_H(j)=w(j) j<H, =1 j>=H.  Deformed up-step weight w(k-7)
acts only on source heights <H, i.e. target k<H+7 — FINITE.  Then

  deformed:  D(t,x) [1-t(x^{-12}+x^7)] = t x^7 - t x^{-12} B_D
                     + t x^7 * sum_{j<H} (w(j)-1) D_j(t) x^j

=> IDENTICAL kernel denominator K=1-t(x^{-12}+x^7): SAME t_c, SAME
square-root branch, SAME n^{-3/2}.  Numerator differs by (a) deformed
boundary B_D=sum_{j=1}^{12}D_j x^j and (b) the finite correction
sum_{j<H}(w(j)-1)D_j x^j — both built ONLY from low-height pinned GFs.

Kernel-root conditions at the 12 small roots x_i give a SELF-CONSISTENT
FINITE linear system for {D_j(t): j<H}:  analyticity of D at x_i forces
  B_D(t,x_i) = x_i^{19} [1 + sum_{j<H}(w(j)-1) D_j(t) x_i^j].
Solving this boundary system near t_c yields the Puiseux coefficients
D0(h),D1(h) — a FINITE perturbation of the plain kernel (the resolvent/
band-edge problem), NOT a new transcendental object.  THIS is the rigorous
route to the two-term expansion  D_n[h]~mu^n n^{-3/2}(D0+D1/n+O(1/n^2)),
which is exactly the exponent-floor-2 statement C8 needs at rational slope.

## 10. EIGENFUNCTION FORM (equivalent, sometimes cleaner)

Plugging a_n[h]~mu^n n^{-3/2} C0(h) into the count recurrence gives, at
leading order, the band-edge eigen-recurrence

  C0(k+12) + C0(k-7) = mu * C0(k),   C0(k)=0 for k<=0.   (*)

Verified numerically: ratio lhs/(mu*C0(k)) = 0.99905..0.99912 uniformly —
the ~0.1% offset is exactly the O(1/n) subleading correction (C1/n at
n~1500).  So C0(h) is (proportional to) the positive band-edge eigenfunction
of the killed-walk transfer operator; D0(h) satisfies the deformed version
D0(k+12)+w(k-7)D0(k-7)=mu D0(k), differing from (*) only for k-7<H — again a
FINITE-range perturbation.  (*) is order-19; its solution space on [1,M] is
12-dimensional (exact null space), and the physical eigenfunction is the
unique positive combination.  NOTE: solving (*) is NOT a shortcut — the
count recurrence IS power iteration, so C0(h)=lim a_n[h] n^{3/2}/mu^n
(the DP value) already IS the eigenfunction; the BVP just repackages it.
The analytic content (D0,D1 to arbitrary precision, or the existence proof)
still requires the spectral perturbation argument of sec.9.

## 10. Status

- mu:        EXACT algebraic (deg 19), kernel-derived, DP-verified.
- kernel eq: EXACT, validated to 50 digits (plain count GF).
- exponent:  -3/2 pinned; square-root branch at coalescing roots confirmed.
- C0,C1:     ANALYTIC via Puiseux+series reversion (C1/C0=-1).  DONE.
- c1:        DECOMPOSED c1=L*(D1/D0-C1/C0), verified vs certificate (~0.1).
- deformed:  SAME KERNEL + finite boundary system identified -> expansion
             existence is a finite perturbation (provable).  D0,D1 values
             known numerically; analytic extraction = solve boundary system.
- CF-transfer to irrational alpha: OPEN (the genuinely uncertain step).
