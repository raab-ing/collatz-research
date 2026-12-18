# DTW Route — killed-walk expansion -> C8 rate lemma

**Status:** reduction to Denisov–Tarasov–Wachtel (2024, arXiv:2401.09929)
identified as the correct tool. Goal: `|Phi_{k,s}-L_s| <= K_s k^{-gamma}`,
`gamma >= 0.5`, effective `K_s`, uniform over CF records `k->infty` (`r=d/k->rho`).

## 1. The exact object (fk_rate_memo §3, VERIFIED)

`Phi_{k,s} = phase_L * ET_L`,  `ET_L = <0|(D_f K)^L|x_L> / <0|K^L|x_L>`

- `K` = substochastic kernel of the killed `V`-walk (height), killed at `V<=0`.
- `D_f` = diagonal twist `a(V)`; `a(V)->1` as `V->infty` (boundary-local,
  `a(V)=exp(-i c_v 2^{-V})`, concentrated `V<=~30`).
- `x_L -> x_s*` bounded endpoint; `L = k-1-s`.
- Untwisted pinned kernel `q_L = <0|K^L|x_L> = rho^{w0}(1-rho)^{L-w0} C_L ~ L^{-3/2}`
  (survival `L^{-1/2}` × pin `L^{-1}`).
- Twisted kernel `z_L = <0|(D_fK)^L|x_L> ~ L^{-3/2}` same edge.

`ET_L -> ET_inf` at rate `1/L` empirically (gamma_fit~0.997-1.000).

## 2. The walk, normalized for uniformity

`Z_n = T_n/k`, `T_n = k w_n - n d`; increments `Y in {1-r, -r}`, `r=d/k`:
- `E[Y]=0`, `Var=r(1-r)`, `|Y|<=1` (ALL moments bounded, uniform in r).
- Lattice: increments differ by `1` -> maximal span `1` (on shifted `Z-nr` coset).
- `r in [rho-eps, rho+eps]`, `rho=log_3 2=0.6309` -> `r(1-r)` bounded below,
  `|phi_r(t)|^2 = 1-4r(1-r) sin^2(t/2)` uniform spectral gap away from 0.
- COMPACT family in normalized coords -> uniform constants plausible.

Endpoint: `y_s = x_end/k -> rho(s+1)-2`. For `s>=3`: `y_3=0.524`, increasing in s,
ALL `>=0.52` — **bounded away from absorbing boundary** (DTW easy case).

## 3. DTW Theorem 3 (arXiv:2401.09929), exact statement

Hypothesis: `E|X_1|^{r_DT W+3} < infty`, `r_DTW>=1` integer; lattice span 1.
`a_n^{(j)} := [s^n](1-s)^{j-3/2} ~ beta_j n^{1/2-j}`.

`P(S_n=x, tau_0>n) = sum_{j=1}^{floor((r+1)/2)} U_j(x) a_n^{(j+1)}
   + O( (1+x)^{r+1} / n^{(r+3)/2} * log^{floor(r/2)} n )`,  uniformly in x.
`|U_j(x)| <= C(1+|x|)^{2j-1}`.

### r_DTW = 1 (needs E|X|^4 < infty — bounded walk OK):
`P(S_n=x,tau>n) = U_1(x) a_n^{(2)} + O((1+x)^2/n^2)`
`a_n^{(2)} ~ beta_2 n^{-3/2}`  =>  `= c U_1(x) n^{-3/2} (1 + O(n^{-1/2}))`
for bounded x with `U_1(x)` bounded below.

=> `q_L = U_1(x_L) a_L^{(2)} + O(L^{-2})`  [absolute O(L^-2) on ~L^-3/2 kernel]
=> relative remainder `O(L^{-1/2})`  =>  **gamma = 0.5** for the ratio ET_L.

### r_DTW = 3 would give the 1/L term (gamma~1) but r=1 suffices for gamma=0.5.

## 4. What DTW r=1 delivers for ET_L

If BOTH kernels have `A L^{-3/2} + O(L^{-2})`:
`ET_L = (A_z + O(L^{-1/2}))/(A_q + O(L^{-1/2})) = (A_z/A_q)(1+O(L^{-1/2}))`
=> `|ET_L - ET_inf| <= C L^{-1/2}`  =>  `|Phi-L_s| <= K_s L^{-1/2}` (gamma=0.5).

Certificate: need `C = sum|w_s|K_s < 0.049 * sqrt(301994) = 26.9`.
Empirical `C(gamma=1)=13.0`; gamma=0.5 K_s same order -> plausible PASS.

## 5. REMAINING SUB-LEMMA (the actual work)

**(M1) Untwisted kernel:** `q_L = <0|K^L|x_L> = U_1(x_L) a_L^{(2)} + O(L^{-2})`
uniformly in records. = DTW Thm 3 r=1 applied to `Z_n`, PROVIDED:
  - `U_1(x_L)` bounded below (x_L -> x_s* bounded away from 0) — CHECK.
  - remainder constant EFFECTIVE + uniform in `r=d/k` — the hard part
    (DTW gives existence of O(), not explicit C; must quantify proof
    OR compute directly for two-point walk).

**(M2) Twisted kernel:** `z_L = <0|(D_fK)^L|x_L> = U_1^f(x_L) a_L^{(2)} + O(L^{-2})`.
  DTW is for UNTILTED walk. Options:
  - (a) tilted DTW / Feynman-Kac extension of Thm 3.
  - (b) perturbation: `D_f - I` supported on `V<=~30` -> finite-rank/compact
    if V integer-valued, else exponential-decay compact. Resolvent
    `(I-zD_fK)^{-1}` inherits sqrt edge; remainder carries over.
  - (c) the twist `a(V)=exp(-ic 2^{-V})` may telescope via coboundary identity
    (`Y ~ (3/4)T + c'`, T = total local time) reducing to a boundary functional.

**(M3) Phase:** `phase_L = exp(-i theta c'_L/4) -> phase_s` at `O(1/L)` or better.
`c'_L = 3 - 3*2^{-H_L}` ensemble constant -> converges fast. Likely trivial.

**(M4) Uniformity in r:** all constants uniform over `r in [rho-eps,rho+eps]`.
  - moments: |Y|<=1 trivial.
  - variance: `r(1-r)` bounded below (r~0.63).
  - lattice LLT denominator `P(Z_n=y)`: explicit binomial -> Stirlic/Edgeworth,
    uniform via `|phi_r|^2 = 1-4r(1-r)sin^2(t/2)` spectral gap.
  - `U_1(x)` depends on r — need uniform bounds on the renewal/polyharmonic fn.

**(M5) Effective constants:** DTW is nonconstructive. To get explicit `K_s`:
  - Quantify DTW proof for two-point walk (moments explicit, WH factors explicit).
  - OR exact binomial/WH computation bypassing DTW (rational boundary -> integer
    lattice walk -> possibly exact determinantal/cycle-lemma formulas).
  - OR hybrid: DTW for the FORM + direct computation of `U_1, a_n^{(j)}` constants.

## 6. Two-point specialization (possibly bypasses DTW)

`Z_n = U_n - nr`, `U_n ~ Bin(n,r)`; killed `Z<=0` iff `U_n <= nr`.
At records `r=d/k` rational -> `k U_n <= n d` INTEGER boundary -> lattice paths
above rational-slope line. `P(Z_n=y,tau>n)` = meander count above rational
boundary. Possible exact formulas: cycle lemma / rational Dyck / Krawtchouk /
Lindstrom-Gessel-Viennot determinants. If exact, asymptotic via saddle-point
with EFFECTIVE constants — bypasses DTW nonconstructiveness.

## 6b. EMPIRICAL TARGET (computed this session)

`K_s^{(0.5)} := sup_k |Phi_{k,s}-L_s| * k^{0.5}`:
- s=3: sup ~4.71 (at k=27), s=8: ~4.93, s=15: ~5.84. DECREASES for large k
  (true rate is gamma~1, so k^0.5-scaled deviation peaks at small k).
- => C = sum|w_s|K_s ~ 0.42 * ~6 ~ 2.5  =>  tail ~ 2.5*301994^{-0.5} ~ 0.0046
- Need C < 26.9 for PASS. Margin ~10x even at K_s~60. **ENORMOUS SLACK.**
- The proof only needs gamma>=0.5 with K_s not absurdly large — a lossy
  effective bound still closes the certificate.

## 7. TWISTED KERNEL = bounded functional of pinned meander (KEY reformulation)

`D(L,w0)/C(L,w0) = E_unif[ prod_p a(V_{p-1}) ] = E_unif[ exp(-i(pi/18) T_L) ]`
where `T_L = sum_p 3^{-V_{p-1}}` = boundary local time, `a(V)=exp(-i(pi/18)3^{-V})`.

- `D/C` is the characteristic function of `T_L` under UNIFORM pinned paths.
- `T_L = sum_p 2^{p-1}/3^{w_{p-1}}` (equivalent form).
- `D/C -> L_s` (up to phase) at the pinned-meander convergence rate.
- The observable `e^{-icT}` is BOUNDED -> rate = measure convergence rate =
  killed-walk fluctuation rate = O(L^{-1/2}) (what DTW/WH gives).

So `|Phi-L_s| = O(k^{-1/2})` follows from: pinned path measure converges to
limit at O(L^{-1/2}), applied to bounded functional `e^{-icT}`.

## 8. REFINED PROOF ROUTES for effective constants

Route A (DTW): Thm 3 r=1 on P(Z_n=y,tau>n) -> q_L; tilted extension for z_L.
  Constants nonconstructive -> need quantification.

Route B (ALGEBRAIC GF, agent b1313e86 investigating): C(L,w0) meander GF is
  algebraic (kernel method) -> c*zeta^{-L}*L^{-3/2}*(1+A1/L+...) with EXPLICIT
  algebraic c,zeta. D is transcendental twist -> perturbation/defect series.

Route C (WH/resolvent, fk_rate §4): pinned-kernel GF R(z)=(1-z)^{1/2}g(1-z),
  g(u)=A0+O(u^{1/2}) suffices for gamma=0.5 (Hölder-1/2, WEAKER than analytic).
  WH factors explicit binomial series for two-valued walk.

All three give the same O(L^{-1/2}) relative remainder. Route B/C give
effective constants; Route A gives cleanest theorem citation.

## 9. CONSOLIDATED PROOF STRUCTURE (post-agents)

The ENTIRE rate lemma reduces to ONE effective lemma:

**(MASTER LEMMA)** Untwisted pinned count asymptotic, uniform over CF records:
    C(L,w0) = c(r) * zeta^{-L} * L^{-3/2} * (1 + O(L^{-1/2}))
    zeta = rho^rho (1-rho)^{1-rho} = 0.51769  (EXACT, verified mu=1.9318)
    c(r), remainder EFFECTIVE and UNIFORM in d/k -> rho.

Everything else is bookkeeping:
- Twisted D(L,w0): coboundary reduction (4Y-3T=3-3*2^{-H_L} pathwise, VERIFIED
  in coboundary.py) -> edge-local Y-twist x explicit phase. Defect/truncation:
  Y=Y_{<=m}+Y_{>m}, tail-contact lemma E[Y_{>m}]=O(m^{-1/2}) (uses untwisted
  C two-sided bounds summed over boundary strip) -> D/C -> L_s at O(L^{-1/2}).
- ET_L = z_L/q_L ratio -> |ET_L - ET_inf| = O(L^{-1/2}).
- Phi = phase_L * ET_L -> |Phi - L_s| <= K_s k^{-1/2}  =>  gamma = 0.5.
- K_s effective -> rate_bounds.json -> assemble_final.py -> certified C8.
  Empirical K_s~5, need C<26.9: ~10x margin even with crude constants.

## 10. Routes to MASTER LEMMA (effective constants)
- Route C (WH/resolvent, RECOMMENDED): R(z)=(1-z)^{1/2}g(1-z), need only
  g(u)=A0+O(u^{1/2}) Holder-1/2. WH factors = small roots u_i(z) of
  u^d-z(u^k+1)=0; Newton identities, no root-solving. Explicit in r.
- Route B' (factored algebraic GF): M(z,u)=prod(u-u_i)/(u^d-z(u^k+1));
  Puiseux at zeta; c(r) via prod(1-u_i(zeta)) + saddle P''. Continuous in r.
- Route A (DTW Thm3 r=1): clean citation, nonconstructive O() -> quantify.

## 10b. MASTER LEMMA = DTW Thm 3 r=1 rescaled (VERIFIED numerically)

`C(L,w0) = P(Z_L=y_s, tau>L) * zeta^{-L}`  (path-count = killed-prob / path-prob;
path-prob = r^{w0}(1-r)^{L-w0} -> zeta^L since w0/L->rho).

`P(Z_L=y_s,tau>L) = U_1(y_s) a_L^{(2)} + O(L^{-2})`  [DTW r=1]
`a_L^{(2)} ~ beta_2 L^{-3/2}`,  beta_2 = -1/(2 sqrt(pi))
=> `C = c zeta^{-L} L^{-3/2} (1 + O(L^{-1/2}))`,  c = beta_2 U_1(y_s).

NUMERICALLY CONFIRMED: logc = logC + L log zeta + 1.5 log L -> log(1.5503),
stable to 4 decimals over L in [17345,24723]. Remainder actually O(L^{-1}).
zeta = rho^rho(1-rho)^{1-rho} = 0.5176484188105113 EXACT.

## 10c. THE GENUINE REMAINING DIFFICULTY: uniformity over CF records

The walk Z_n on (1/k)Z is PERIODIC with period = record denominator k
(Z_n mod 1 = -nd/k mod 1 cycles through k residues since gcd(d,k)=1).
n = L ~ k samples ~1 period. DTW Thm 3 assumes APERIODIC lattice walk.
=> per-record: periodic version of DTW applies (periodic LLT/conditioned
   walk theory exists). Uniformity as k->infty (period->infty, lattice (1/k)Z
   refines -> quasi-lattice/irrational-rho limit) is THE hard analytic content
   — the same quasi-lattice wall, now localized to "uniform constants over the
   specific CF-convergent sequence."

Equivalently in T=kZ coords: aperiodic integer walk BUT endpoint T_end=O(k)
makes DTW remainder O(1) useless. The tension is real: aperiodic needs T
(bad endpoint), bounded endpoint needs Z (periodic coset).

POSSIBLE ROUTES for uniformity:
- DTW periodic-walk version + constants uniform in period k (does the paper
  or companion handle periodicity? check).
- CF-convergent discrepancy: d/k are BEST approximations -> favorable
  equidistribution (Koksma) -> quasi-periodic boundary effects controlled.
- Direct WH/resolvent on the period-k walk with k-uniform bounds.
- The empirical fact that everything converges cleanly (c stable, gamma~1)
  suggests the quasi-periodic effects are BENIGN for CF records — but proof
  needs the uniform bound.

## 11. SUB-LEMMA (the actual work)

- [ ] `U_1(x)` for two-point walk: is it the renewal function V(x)? Compute
      explicitly (ladder heights of two-valued walk are explicit).
- [ ] `x_s*` values: confirm bounded away from 0 for all s=3..15.
- [ ] Does `a(V)-1` have finite support (V integer) or exponential decay?
      Determines finite-rank vs compact perturbation for M2.
- [ ] Empirical `K_s^{(0.5)} = sup_k |Phi-L_s| k^{0.5}` -> required C.

---

# SESSION UPDATE — cycle-lemma reformulation + literature (MAJOR)

## A. CRITICAL CORRECTION: DTW Theorem 3 does NOT directly apply

Re-reading Thm 3 exactly: it needs `X_1` on `Z`, `Z` the MINIMAL lattice (span 1),
and remainder `O((1+x)^{r+1}/n^{(r+3)/2})`. Our walk forces a dilemma:
- `Z`-coords (endpoint `y_s~0.5` bounded): increments `{1-rho,-rho}` live on
  `(1/k)Z`, span `1/k != 1` -> FAILS span-1 hypothesis.
- `T=kZ` coords (span 1, Z-valued): endpoint `x=h_L~k~n` -> `(1+x)^2~n^2`,
  remainder `O(1)` swamps leading `n^{-1/2}` -> USELESS.
So DTW gives the FORM but is inapplicable at our endpoint/lattice. The
quasi-lattice obstruction is REAL, not a technicality. Do NOT cite DTW as the
proof; it only motivates the `n^{-3/2}` shape.

## B. `C(L,w0)` is the BGL survival problem (identification)

`C(L,w0)` = #NE paths `(p,w_p)`, `w` steps `{0,+1}`, `w_0=0->w_L=w0`,
`w_p > p*rho` for `1<=p<=L`. Equivalently `u_p=p-w_p` (#stays) `{0,+1}` staying
`u_p < p(1-rho)`. This is EXACTLY the Bauer-Godreche-Luck (J.Phys.A 1999)
binomial-walk survival below a moving boundary of slope `v=1-rho` (irrational).
BGL: rational slopes -> periodic amplitudes; irrational -> conjectured, now
proven by "Beatty First-Passage Counts" (Zenodo 24631940, Oct 2026, Lean-audited
parts) giving `c_r ~ kappa F(delta_r) r^{-3/2}`.

## C. CYCLE-LEMMA REFORMULATION (the clean form — USE THIS)

`Z_p = w_p - p*rho`, increments `{+1-rho, -rho}`, stay `Z_p>0`, `Z_L=y_s=w0-L*rho>0`.
`binom(L,w0)` = total arrangements (explicit).

**KEY IDENTITY (verified):** `C(L,w0) * L / binom(L,w0) = E[#good cyclic rotations]`
over uniform sequences. #goodrot = #cyclic shifts keeping all partial sums `>0`
= #"cyclic minima positions" (>=2 always; the wrapped partial sums only need
`> Z_j - y`, a lower bar). This expectation -> `c_s` (bounded survival amplitude,
= product of ladder-height renewal functions per the "Alexander A" Zenodo
abstract 23047121).

So: **`C(L,w0) = c_s * binom(L,w0)/L * (1 + O(L^{-1/2}))`**
`binom(L,w0) ~ zeta^{-L}/sqrt(2 pi L rho(1-rho))`  [EXPLICIT local CLT]
=> **`C(L,w0) ~ c_s * zeta^{-L} * L^{-3/2} / sqrt(2 pi rho(1-rho))`**
with `zeta^{-1} = exp(H(rho)) = rho^{-rho}(1-rho)^{-(1-rho)} = 1.9318131064668753`
(EXACT; matches fk_dp `mu=1.9318`).

## D. FROZEN PHASE -> uniformity resolved

`C*L/binom` oscillates quasiperiodically in `{L*rho}` (range ~[1,3.7]). BUT at
records `L=k-1-s`, `w0=d-2`: `{k*rho} -> 0` (CF), so `{L*rho} -> 1-{(s+1)rho}` —
FROZEN per `s`, independent of `k`. Hence `c_s = lim C*L/binom` is a FIXED
constant per `s` -> `C ~ c_s zeta^{-L} L^{-3/2}` UNIFORMLY over records for
each `s`. Verified: s=3 amplitude 2.394->2.436->...->2.479 converging to c_3~2.48.

## E. What remains (the ONE effective lemma)

`E[#good cyclic rotations] -> c_s` at rate `O(L^{-1/2})`, uniformly over records,
with EFFECTIVE constant. This is the bridge-survival rate `P(stay above |
end at w0) ~ c_s/L` — fluctuation theory but for a BOUNDED combinatorial
expectation (cleaner than killed local prob). `binom` is explicit, so the
exponential rate `zeta^{-L}` needs NO analysis — only the bounded amplitude's
rate.

Twisted kernel `D(L,w0)`: same `binom/L` structure expected (twist modifies only
the bounded amplitude `d_s`); `Phi=D/C -> d_s/c_s = L_s` at the same rate.
Coboundary identity (coboundary.py) + defect/truncation gives the `O(L^{-1/2})`.

## F. Literature map (do NOT replicate)

- BGL 1999: rational slopes done (periodic amplitudes), irrational conjectured.
- Beatty First-Passage (Zenodo 24631940, 2026): rigorous irrational first-passage
  `c_r ~ kappa F(delta_r) r^{-3/2}`, phase functions, Lean-audited parts.
- "Alexander A" Zenodo 23047121 (2026): claims exponential identity via
  unique-height-minimum factorization -> bounded-endpoint local estimate,
  `N^{-3/2}`, Bernoulli specialization = our count. NO PDF, unverifiable author;
  treat abstract as technique hint (cycle lemma + ladder renewal), NOT citation.
- Banderier-Wallner (arXiv 1606.08412): kernel method rational slope -> algebraic
  GF; irrational companion NEVER published (dead end).
- Krattenthaler (arXiv 1503.05930): Thm 10.4.1 + Spitzer cycle lemma -> EXACT
  rational-Catalan formulas `1/(r+s) binom(r+s,r)` for coprime endpoints.
- Grama-Xiao (arXiv 2110.05123): non-lattice conditioned LLT, "explicit constants"
  for `P(tau_x=n)` — but asymptotic `~`, constants of leading term explicit not
  effective remainder.
- DTW (2401.09929) + companion (2412.09145): expansions for killed walks,
  nonconstructive `O`.

## G. Effective-constant strategy

The `O(L^{-1/2})` rate for `E[#goodrot]->c_s`: candidates
(1) renewal-theorem remainder for the cyclic-minima count;
(2) kernel-method GF for `C(L,w0)` at rational `(k,d)` -> Puiseux `L^{-3/2}`
    with algebraic `c(zeta)`; uniformity via continuity in `r=d/k` on compact
    `r`-nbhd of `rho` (frozen phase makes endpoint offset fixed per `s`);
(3) direct induction/renewal bound on `C(L,w0)` exploiting `binom` explicit.
Certificate budget: gamma=0.5 needs `C=Sum|w_s|K_s < 1.8` (tight); gamma=1
needs `<650` (true rate ~k^{-0.9} empirically -> comfortable if provable).
