# Round-5 external review — the convolution assembly and meander mixing (2026-12-21)

Self-contained briefing. NARROW round: the combinatorial foundation below is
now completely verified (exact rational arithmetic, dozens of cases). The
questions concern only the asymptotic analysis layer. Do not re-derive the
foundation — it is given. Do not propose irrationality-measure inputs,
probabilistic heuristics, or uniform-over-all-lengths statements — all ruled
out in prior rounds.

---

## 1. The verified foundation (given — exact arithmetic)

Mean-zero integer walk, increments {+2 w.p. 1/3, −1 w.p. 2/3}, killed weakly
below 0. All of the following verified exactly:

**(a) Wiener–Hopf decomposition of the pinned killed kernel** (15/15 exact):

    K_n(x,y) = sum_{i+j=n} sum_{a=0}^{x} U-_i(a) U+_j(y-x+a)

with U∓ space-time renewal measures of strict-descending / weak-ascending
ladder epochs (renewal convolution powers of first-epoch distributions).

**(b) Marked identity, corrected two-term form** (37/37 exact):

    nK_n(x,y) = T1 + T2,
    T1 = sum_{l+m+j=n, m>=1} sum_{a1+a2<=x} U-_l(a1) B-_m(a2) U+_j(y-x+a1+a2)
    T2 = sum_{l+m+j=n, m>=1} sum_{a<=x, b1+b2=y-x+a} U-_l(a) B+_m(b2) U+_j(b1)

B∓ strict-negative / WEAK-positive parts of the free kernel. The depth
constraint a1+a2 <= x is essential. (The single-term version circulating in
round 4 is wrong as written — overcounts by exact integer multiples.)

**(c) Spitzer measure identities exact** (15/15, 29/29): nU_n = sum_j U_j*B_{n-j}
with strict-negative B for descending, weak-positive for ascending.

**(d) Descending ladder is trivial**: skip-free downward, depths exactly 1,
successive epochs iid, and the exact Dwass hitting distribution holds:
P(first hit -1 at n) = (1/n) P(S_n = -1) — verified ratio 1.0000 everywhere.

**(e) Numerically verified asymptotics**: rank-1 factorization of the leading
coefficient (5 decimals), V-(x) exactly linear x+1, and — critically —
K_n n^{3/2} = a0 + a1/n + a2/n^2 + ... with rms 1e-9 integer-power fits vs
50-100x worse half-power fits, on each accessible lattice class.

## 2. The certificate object and the exact need

The certificate consumes the RATIO of twisted/untwisted pinned kernels,
endpoints at O(1) clearance, needs effective |ratio - limit| <= K/n. The
underlying kernel expansion must therefore be effective at second order
(1/n term) with explicit constants. Tail arithmetic requires increments
exponent strictly above 1 — hence 1/n is the exact requirement, no more,
no less.

Tarasov arXiv:2610.33612 Thm 1 gives existence of the expansion to arbitrary
order (all-moments increments) with remainder faster than 1/n — but constants
are not extracted, and the proof passes through Petrov expansions + the
generating-function machinery of Denisov-Tarasov-Wachtel. We are evaluating
the direct renewal route instead because the ladder structure degenerates
favorably (above).

## 3. THE QUESTIONS

### Q1 (primary): the convolution assembly — where exactly is the half-power cancellation?

Naive assembly of the marked identity fails to give integer powers: the
renewal TIME distributions have tails ~ n^{-3/2}, so renewal time moments
diverge, and expanding the free kernel b_{n-i-j} in (i+j)/n produces
half-integer-order correction integrals. Yet the true expansion is integer-
power (verified). Tarasov's mechanism is algebraic: in the resolvent expansion
sum u_i(x,y)(1-s)^{i/2}, even-i terms are polynomials (finite support),
odd-i terms produce exactly the n^{-j-1/2} series.

  (a) Is the finite-support vanishing a general feature of the Wiener-Hopf
      resolvent expansion — i.e., does the parity structure survive in the
      TIME domain as exact cancellations in the correction integrals of the
      marked identity? We want to see the cancellation in the convolution
      directly, because effective constants must come through it.
  (b) Is there a cleaner classical path for skip-free-descending walks
      specifically — e.g. exact expansion of the renewal resolvent via the
      Dwass exact distribution + Lagrange inversion, with effective remainder,
      bypassing Petrov entirely for the descending side?
  (c) The ascending side: ladder heights skip levels (jumps +2), the overshoot
      chain should be finite-state matrix-geometric — is the exact
      renewal-function expansion for such chains available in closed
      effective form (latent roots / Perron analysis), and does the TIME
      expansion of the ascending renewal measure also have exact form?

### Q2: the boundary layer mixing rate (certificate-relevant reformulation)

The certificate consumes the ratio Z/C — the expectation of a position-local,
summable twist over the uniform pinned meander. Amplitudes cancel. The real
object is the convergence rate of this expectation to its infinite-horizon
(renewal-weighted / Doob h-transform) limit, measured in the boundary layer.

  Is there literature giving EFFECTIVE convergence rates (in total variation
  or for bounded-local observables) for pinned meander ensembles converging
  to the h-transformed limit — ideally for lattice walks at criticality with
  endpoints at bounded clearance? Caravenna-Chaumont type invariance results
  give convergence but we need RATES with explicit constants, uniformly over
  fixed increment laws. Alternatively: is the rate reducible to the kernel
  expansion itself (i.e. is Q2 strictly easier than Q1 or equivalent)?

### Q3: the boundary lattice oscillation — sharpest form of the arithmetic input

The actual certificate boundary is the irrational staircase floor(t gamma)+1
(gamma = log 2/log 3), a bounded wobble around the flat critical boundary,
sampled along fractional-part-record lengths where the sawtooth configuration
converges. The pinned count response concentrates entirely at lattice-hit
times (measured). Tarasov Remark 5 admits the shifted-lattice case "involves
an oscillation" untreated.

  Is there ANY existing effective treatment of killed-walk asymptotics with
  a bounded time-inhomogeneous boundary oscillation — e.g. perturbation of
  the killing boundary by a bounded convergent sequence — or is the correct
  attack simply: exact lattice-hit bookkeeping + the flat expansion, with the
  wobble absorbed into the 1/n term? A sketch of the correct proof shape
  would be valuable; this is the one place with no literature candidate.

### Q4 (small): effective Petrov constants

Has anyone ever extracted explicit constants for Petrov's local Edgeworth
expansion (lattice case) — even crude ones — for simple bounded increment
laws? If not, what is the minimal honest path: direct characteristic-function
analysis with explicit tails for the specific law?

## 4. What a valuable answer looks like

Specific mechanisms for the cancellation (Q1a is the crux); literature with
hypothesis checks; honest negative knowledge. The foundation is verified —
do not spend words re-deriving it. Do not propose Diophantine conditions —
the arithmetic is handled by record-locking separately.
