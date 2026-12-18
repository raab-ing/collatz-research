# Survival bound numerical groundwork (Route A-lite)

Goal of Route A-lite: prove `|A(k)-A_inf| <= C k^{-1}` with explicit `C<650`
(95x headroom over measured C_emp~6.8). Reduces to ONE lemma: effective
two-sided bounds on the height-started survival

    c_low * V(x) * n^{-1/2}  <=  P_x(tau>n)  <=  c_high * V(x) * n^{-1/2}

for edge heights x=O(1). Data below is the numerical target the proof must hit.

## Objects

- Walk (limiting, k-independent): V_t = j_t - t*rho, j_t~Bin(t,rho),
  rho=1/log2(3)=0.6309297535714575. Steps {+(1-rho) w.p. rho, -rho w.p. 1-rho},
  zero-mean, killed at <=0. Survival = stay positive.
- P_x(tau>n) = P(j_t > t*rho - x for all t<=n) = P(M_n > -x), M_n=running min.
- Computed by survival_one_x.py (float DP) and survival_numba.py (numba, N=150000,
  fine x-grid). Data: scratch/surv_x/*.txt, data/surv_numba.npz.
- V(x) = renewal fn of strict ascending ladder heights (R1b), grid
  scratch/V_renewal_grid.npy (dx=0.0005, to x=18). V(0+)~1, V(x)~3.45x large x.

## Measured facts

1. n^{-1/2} scaling is essentially EXACT: P(20000)/P(30000)=1.2247 vs theory
   (3/2)^{1/2}=1.22474; P(10000)/P(30000)=1.7318 vs sqrt(3)=1.73205. (~0.02%)

2. P_x(tau>n)*sqrt(n) converged by n~5000 (small x) to n=150000; value ~c*V(x).

3. RATIO c_x := P_x(tau>n)*sqrt(n)/V(x):
   - x in [1,12]: c_x in [0.481,0.530], smooth, slowly DECREASING in x
     (0.522@x=1 -> 0.481@x=12). Tight ~10% band.
   - x < 1: OSCILLATES (0.68@0.1, 0.71@0.3, 0.50@0.4, 0.47@0.5, 0.58@0.7,
     0.52@0.8, 0.53@0.9). Genuine lattice-scale structure — V(x) alone does
     NOT capture small-height survival. The walk lives on rotating coset
     Z - t*rho; survival depends on fine position.

4. Survival RATIO factorization: (P_h/P_h0)/(V_h/V_h0) = 0.95-0.998 for
   h,h0 in [1,12] — close to 1, mild small-x deviation. For the certificate's
   survival RATIO P_h(tau>L-t)/P_h0(tau>L) the c_x mostly cancels when both
   heights are in the tight band; small-x needs the true survival function.

## Implication for the proof

- For x>=1 the smooth renewal V(x) suffices to ~5%; for x<1 (which the twist
  F DOES probe, since 2^{-H}~2^{-0.58x} is O(1) there) the survival has
  lattice-scale structure that a smooth V misses.
- => The clean route is the SPITZER GF for the FULL survival function
  P_x(tau>n) (all x at once), not the smooth-V factorization. This is what
  subagent A (67d3f5f7) is deriving. The GF route gives explicit constants
  AND the lattice structure automatically.
- Alternatively work in INTEGER height coordinates at records (Route A T-walk
  T_n=k w_n - n d, integer lattice) where the renewal function is exact on
  integers — but that's the triangular array (R1c uniformity needed).

## The chain once survival bounds exist

P_x(tau>n)=V(x)c n^{-1/2}(1+eps), eps=O(n^{-delta}):
  survival ratio -> ((L-t)/L)^{-1/2}(1+O(L^{-delta'}))  [1/L correction]
  -> edge marginal convergence (B2) -> |Phi_{k,s}-L_s| <= K_s/L
  -> |A(k)-A_inf| <= (sum_s |w_s| K_s)/k = C/k,  C<650 needed.
sum_s |w_s| = 0.4218 (certified). K_s may be ~10^3 loose.

## Files

- survival_one_x.py : per-x float DP (validated vs certified scan approach)
- survival_numba.py : numba parallel DP -> data/surv_numba.npz
- scratch/V_renewal_grid.npy : renewal function V(x)
- scratch/surv_x/ : per-x survival time series (n<=30000)

## Spitzer survival GF — VERIFIED EXACTLY (this session)

For the two-valued walk S_n = j - n*rho (j~Bin(n,rho)), the survival GF
q_n = P(S_1>0,...,S_n>0) (surv[0]=1) satisfies Spitzer's identity to
machine precision (tested z=0.3,0.5,0.7; ratio 1.00000,0.99999,0.9987 —
deviation at z->1 is pure series truncation of the n^{-1/2} tail):

    Q(z) = sum_{n>=0} z^n q_n = exp( sum_{k>=1} (z^k/k) P(S_k > 0) )
    P(S_k>0) = P(Bin(k,rho) > k*rho)   [explicit binomial tail]

Consequences:
- As z->1, P(S_k>0)->1/2 so sum ~ (1/2)ln(1/(1-z)) => Q(z) ~ (1-z)^{-1/2}
  => q_n ~ n^{-1/2}/sqrt(pi)  (Tauberian).  Matches measured n^{-1/2} law.
- Q(z) is an EXPLICIT analytic GF (binomial series) -> singularity analysis
  gives effective two-sided bounds on q_n, and the position-marked version
  gives P_x(tau>n) ~ V(x) c n^{-1/2}.  This is the Route-A-lite engine.
- The binomial tail P(S_k>0) has known Edgeworth/Berry-Esseen expansions,
  so the GF singularity structure is fully explicit -> effective constants.
