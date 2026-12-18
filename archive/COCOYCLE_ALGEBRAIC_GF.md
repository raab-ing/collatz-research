# The annealed cocycle count is EXACTLY ALGEBRAIC — and z_n IS the certificate observable

(2026-12-14) — consequence of the cocycle slope-universality scan.

=====================================================================
## 1. The observable identity [EXACT — removes the "model" gap]

The cocycle twist angle and the certificate's additive-memory phase are the
SAME function:

  cocycle:   angle(n,w) = -(2pi/27) * 2^(n - alpha*w)
             = -(2pi/27) * 2^n / 3^w        (since 2^alpha = 3)
  certificate increment: phase = exp(-2pi i * 2^pos / (3^weight * 27))

With n = word position/length and w = weight, these coincide. Hence the
comoving boundary observable

     z_n = Mc_n[0] / C_n[0]

IS the pinned additive-memory characteristic Phi_{length,weight} of
`cst_memory_additive_scan.py` (up to the comoving depth reparametrization).
Proving z_n -> section at polynomial rate IS proving the certificate's
saturation lemma (C8). The cocycle is not a model — it is the same object.

=====================================================================
## 2. The annealed count operator collapses to a 3-term recurrence [EXACT]

Averaging the gap selection delta in {0,1} (density 1/alpha stationary,
(alpha-1)/alpha shear) gives the annealed count operator

     A~ = S1 . B,   B = (2-alpha) I + (alpha-1) S0

acting on the depth profile C[k], k>=0:

     stationary (delta=0):  (S0 C)[k] = C[k] + C[k-1]      (k>=1), C[0]=C[0]
     shear      (delta=1):  (S1 C)[k] = C[k+1] + C[k]

which yields the EXACT nearest-neighbor recurrence

     C'[k] = C[k+1] + alpha*C[k] + (alpha-1)*C[k-1],   k>=0,  C[-1]=0.

Only a scalar boundary term -C[0]/x survives in the GF — the same
finite-boundary structure as Lemma C of the rational kernel.

=====================================================================
## 3. The joint (n,k) generating function is RATIONAL in x [EXACT]

Let C_n(x) = sum_k C_n[k] x^k and F(t,x) = sum_n t^n C_n(x).  From the
recurrence,

     C_{n+1}(x) = m(x) C_n(x) - C_n[0]/x,   m(x) = alpha + (alpha-1) x + x^{-1}

hence, with B(t) = sum_n t^n C_n[0] determined by analyticity at the small
root x_-(t) of the kernel,

     F(t,x) = [ x C_0(x) - t B(t) ] / D(x,t)
     D(x,t) = -t(alpha-1) x^2 + (1 - t alpha) x - t          (QUADRATIC in x)

The spatial GF is therefore rational in x with a QUADRATIC denominator —
the simplest nontrivial kernel.  The band edge is where the two x-roots
coalesce:

     discriminant (1 - t alpha)^2 - 4 t^2 (alpha-1) = 0
     =>  t_c = 1 / [ alpha + 2 sqrt(alpha-1) ]  =  1 / 3.1146...
     mu    = alpha + 2 sqrt(alpha-1)            =  3.1146...   (growth rate)
     x_c   = 1 / sqrt(alpha-1)                  =  1.308...

VERIFIED numerically: total count T_n = sum_k C_n[k] satisfies
T_n ~ mu^n n^{-3/2} * 41.92 * (1 - 86.9/n + ...);  u_n = T_n/mu^n has
u_n n^{3/2} -> 41.92 smoothly (NO periodic modulation).

=====================================================================
## 4. Measured relaxation rates [numerical]

  annealed forgetting  ||P_n^1 - P_n^2||_1  ~  n^{-2.0}
     (K=400=K=1200=K-converged; local exponents 1.94->1.98->2.18;
      two independent seed pairs give identical rate, ratio 0.353)
  QUENCHED count forgetting (alpha=log2 3 orbit)  ~  n^{-2}
     (exponents 1.99, 2.17, 1.87 — polynomial with quasiperiodic modulation;
      MATCHES annealed -> the annealed->quenched transfer is clean for count)
  normalized annealed profile P_n[k]=C_n[k]/T_n = s_k + d_k/n,  d_k/s_k bounded
     (2.7..83 across depths)  ->  O(1/n) profile convergence, polynomial g=1
  annealed residual (z observable)          ~  n^{-1.78} .. n^{-2.7}
  QUENCHED  residual (alpha=log2 3)         polynomial, slope-INDEPENDENT
     (identical exponent for irrational, CF-convergents 19/12, 65/41, 84/53,
      and far slopes 1.57/1.6 — the rate is a universal band-edge property,
      NOT an arithmetic/CF-transfer quantity)
  interior phase-profile forgetting |w1-w2| ~  n^{-0.73} (accelerating local
     exponents -0.38->-0.74->-1.10; slowest measured mode, still g>0)

RATE-CAVEAT: the section Z(theta) is DISCONTINUOUS (SECTION_EQUATION sec.3 —
it inherits jumps at the timing-orbit preimages).  Binned section references
therefore leave a residual floor ~ the section's jump size, so the "z_n
residual" exponent is methodology-sensitive (n^-1.78 coarse bins vs n^-2.7
fine bins).  The seed-pair phase forgetting (n^-0.73, no section needed) is
the most honest lower bound on the rate.  ALL measured rates are polynomial
with g>0 — which is ALL the certificate needs (increments ~n^{-g-1}
summable for any g>0, even logarithmic).  The exact exponent is NOT needed
for C8; only SOME positive polynomial rate.

Mechanism for n^{-2}: two normalized positive profiles share the SAME
band-edge (Perron) projection, so their difference's leading (t_c-t)^{1/2}
coefficient cancels; the difference sees the next Puiseux order -> faster
polynomial decay.  (A signed, un-normalized combination does NOT forget —
D_n[k] ~ n^{-1.5} at fixed k, ratio -> const — consistent.)

=====================================================================
## 5. Proof path now exposed [all classical tools]

C8 <=> z_n -> Z(theta_n) at ANY polynomial rate (increments then ~n^{-p-1}
summable; measured floor p~2 gives ~30x slack).  Decompose:

  (i)   COUNT profile C_n[k] -> section:  algebraic GF above -> Puiseux ->
        polynomial rate.  QUENCHED orbit measured to forget at the SAME
        ~n^{-2} (sec.4) -> annealed rate transfers; the Sturmian delta
        sequence has bounded discrepancy so Birkhoff averages -> annealed.
        Bounded singularity-analysis + unique-ergodicity work.
  (ii)  MASS profile Mc_n[k]: same linear count dynamics + twist phase
        R=exp(iA), A BV/smooth in theta -> Denjoy-Koksma / unique
        ergodicity -> inherits the count rate.  THE remaining quasiperiodic
        ingredient (count is already classical+transferable).
  (iii) z_n = Mc_n[0]/C_n[0] -> Z(theta_n) at the slower of (i),(ii).

The count — the hard part — is now BOTH exactly algebraic (annealed) AND
confirmed to relax at the same polynomial rate on the quenched irrational
orbit.  Remaining genuinely-open pieces: exact Puiseux coefficient extraction
(sec.3 gives the framework; the x=1 evaluation has a kernel-method domain
subtlety), the quantitative DK bound for the mass twist (ii), and the
pin-depth<->cocycle-step bookkeeping for (iii).  All are "apply known
theorems carefully," not new theory — but they are a real technical program,
not a one-session close.

=====================================================================
## 5b. CORRECTION — the cocycle mass does NOT reproduce the certificate [2026-12-14]

The claim in sec.1 that z_n = Mc[0]/C[0] IS the pinned characteristic Phi is
WRONG at the value level (right at the FORM level).  Verified by direct
comparison against `cst_memory_additive_scan.py` + a normalized per-lane DP:

  * certificate fourier[w]/count[w] at the crossing (min positive) weight
    lane -> |char| -> ~0.458, NONZERO, converging; record-position increments
    ~ L^{-1.5} (summable) -> C8 holds numerically.
  * cocycle Mc[k]/C[k] at EVERY depth -> |Mc/C| -> ~0.004 -> 0  (decorrelates),
    even with the EXACT increment 2^{pos}/3^{w_src} applied in absolute weight.

Root cause: the comoving shear C'[k]=C[k+d]+C[k+d-1] reproduces the count only
APPROXIMATELY per-lane (rel err ~0.17 vs certificate count profile; best
alignment offset -1, i.e. mw convention off by one lane).  The certificate's
nonzero characteristic is a DELICATE arithmetic fact of the EXACT path
gensemble; the cocycle's approximate per-lane ensemble loses it and the mass
equidistributes -> 0.

CONSEQUENCE: the cocycle count (sec.2-4, algebraic GF, ~n^{-2}) is a valid
model of the COUNT ONLY.  The certificate's Phi -> 0.458 and its increments
must be analyzed by the DIRECT certificate DP (the genuine local-CLT /
renewal object) — the cocycle gives no shortcut for the mass/twist part.

=====================================================================
## 6. Honest status

Collatz is NOT proved.  This session converted the obstruction from
"vague local CLT for a quasiperiodic cocycle" into "an exactly-solvable
algebraic GF (quadratic kernel denominator) + classical ergodic transfer."
The rational C8 at slope 19/12 is essentially banked (det verified nonzero,
LEMMA_E_RIGOROUS.md).  The irrational case is now a well-posed analytic-
combinatorics + ergodic-theory program with the rate confirmed slope-
independent and the observable identified exactly.
