# R2 — Slope-continuity of the meander limit L_s(sigma)

Status: analysis + recommended route. Context: RATE_LEMMA_PROOF.md §1.4 (R1-R3), §2 (B1-B3);
scratch/survival_findings.md. (Subagent cc54fc07 analysis, memo written by parent.)

## (a) Precise statement needed

Decompose |Phi_{k,s} - L_s| <= |E_L^{sigma_k}[F] - E_inf^{sigma_k}[F]| + |L_s(sigma_k) - L_s(rho)|.
Term 1 is R1 (bridge->meander at fixed slope, O(1/k) via survival ratio).
Term 2 is R2, where the parametric family is

    X^sigma = +(1-sigma) w.p. sigma,  -sigma w.p. 1-sigma     (zero-mean for ALL sigma,
    (h=1, a=1-sigma)-lattice, variance sigma(1-sigma))

and L_s(sigma) = E_inf^sigma[F], F = exp(-2 pi i B/27) a boundary-localized unit phase
depending only on O(1) edge heights (B1).

KEY SIMPLIFICATION: the killed-BRIDGE law is exactly p-independent (all paths to w0 share
the weight sigma^{w0}(1-sigma)^{L-w0}; RATE_LEMMA_PROOF.md lines 163-167). Hence L_s(sigma)
depends on sigma ONLY through:
  (i)   the meander h-transform factor V_sigma(h)/V_sigma(x0) and dual V-hat (B2);
  (ii)  O(1)-edge path weights sigma^j(1-sigma)^{t-j} — polynomial, Lipschitz const <= t;
  (iii) the endpoint-kernel variance sigma(1-sigma) — smooth.
So R2 == modulus of continuity of V_sigma, V-hat_sigma at edge heights x = O(1).

Perturbation size: d = nearest integer to k*rho => |sigma_k - rho| <= 1/(2k); scan records are
best approximations of the 2nd kind => |sigma_k - rho| = O(1/k^2) (convergents: < 1/k^2).

## (b) Recommended route: coupling (primary) + Spitzer-GF regularity (secondary)

COUPLING. Common uniforms U_i: X^sigma_i = 1{U_i<sigma} - sigma. Then
    S_n^sigma - S_n^rho = -n*delta + (signed Bin(n, delta)),  delta = |sigma-rho|,
so sup_{t<=n}|S^sigma_t - S^rho_t| <= n*delta + O_p(sqrt(n*delta)). Survival-status change
requires the rho-walk's running min to enter a strip of width eta = n*delta + O(sqrt(n*delta)).
Split at n ~ 1/delta:
  n <= 1/delta: |Delta P| <= C*V(eta)*n^{-1/2} <= C'*eta*n^{-1/2} <= C''*sqrt(delta)
                (V(eta) ~ eta/E[H+], E[H+]=0.2894; strip estimate is R1b's own bound)
  n >  1/delta: |Delta P| <= P^sigma + P^rho <= 2c*n^{-1/2} <= 2c*sqrt(delta).
=> uniform modulus  |P^sigma_x(tau>n) - P^rho_x(tau>n)| <= C*delta^{1/2} (probably with a
harmless |log delta|), hence |L_s(sigma) - L_s(rho)| <= C_s*|sigma-rho|^{1/2}.

ANALYTIC. A(lam;sigma) = sum_k (1/k) E[e^{-lam S_k}; S_k>0] is piecewise-analytic in sigma
with jumps of size ~ k^{-3/2} (threshold k*sigma crossing an integer; mass at threshold
~ k^{-1/2}, times 1/k) — SUMMABLE, so A is continuous; but the inter-jump derivative
~ sum_k k^{-1/2} diverges => A is generically only Holder, consistent with the coupling's 1/2.
Lipschitz in sigma is plausible (zero-mean keeps threshold at the CLT center) but not needed
and hard via this route.

RECOMMENDATION: write the coupling bound; cite the GF analysis as corroboration. Optionally
fold R2 into R1c (uniform-in-sigma killed-walk local CLT; Berry-Esseen constant
beta3(sigma)/sigma(sigma)^3 smooth on [rho-eps, rho+eps]) so sigma never enters the limit
object — this is the cleanest write-up.

## (c) Defensible modulus

    |L_s(sigma_k) - L_s(rho)| <= C_s * |sigma_k - rho|^{1/2}  (= O(1/k) at records,
    since |sigma_k-rho| = O(1/k^2); even crude 1/(2k) gives O(k^{-1/2})).

Fits the margin: assembly weight sum_s |w_s| = 0.4218; sigma-term adds <= 0.42*C_s/k
at rate gamma=1 (C_max ~ 2e5 extended scan) — ~4+ orders of slack even for C_s ~ 10^3.

## (d) Difficulty: LOW-MODERATE

- No open problem. The strip estimate P(min<=eta, tau>n) <= C V(eta) n^{-1/2} is exactly
  the R1b fluctuation bound already being developed — near-circular but legitimate
  (same constants, no new input).
- Non-quantitative continuity alone does NOT suffice (o(1) kills the tail sum) — must
  carry the Holder exponent through.
- Honest caveat: the true modulus is probably Lipschitz (bridge p-independence suggests
  cancellations the crude coupling misses); proving better than 1/2 needs the ladder-law
  derivative, where moving thresholds cap you at Holder anyway via the GF route.
  Do not over-invest: 1/2 suffices with gamma=1 to spare.

## (e) Numerical check — PENDING (parent to run)

Measure directly: survival DP at sigma != rho (weights AND boundary both move):
P_x^sigma(tau>n)*sqrt(n) at n=20000, sigma = rho + {-3e-2..+3e-2}, x in {0.5,1,2,3,5}.
Fit |scaled surv diff| vs |sigma-rho| -> expect slope ~1/2 in log-log, possibly ~1.
Also refit the per-record delta_k = |d/k - rho| over records.json to confirm O(1/k^2).
Expected: diff/sqrt(ds) flat => Holder-1/2 confirmed; if diff/ds flat, Lipschitz (better).

## (e) Numerical check — RUN (scratch/slope_cont.py, numba DP, N=20000)

Measured P_x^sigma(tau>n)*sqrt(n) at x in {0.5,1,2,3,5}, sigma=rho+ds,
ds in {3e-2..1e-4} both signs. Scaled-survival differences vs |ds|:
- At ds=3e-2,1e-2 (above the ~1e-3 discretization noise floor): diff/ds
  ratio ~2-6, roughly stable -> consistent with near-Lipschitz to Holder-1/2.
- At ds<=1e-3 the DP boundary-discretization noise (~1/sqrt(N)~7e-3 in
  unscaled P) dominates -> cannot resolve exponent, but diffs stay <=1e-2.
- VERDICT: survival is continuous in sigma with modulus at worst Holder-1/2,
  plausibly Lipschitz. Confirms R2 tractable; Holder-1/2 suffices (gamma=1
  preserved). No contradiction with coupling prediction.
