# J-fraction / skip-free birth–death route (Route 4) — survival memo

**Status: analysis only; no proof docs touched.** Companion to
`scratch/A_lite_survival_memo.md` §4 route (4). Constants recalled:
rho = log_3 2 = 0.6309297535714575, sigma^2 = rho(1-rho) = 0.23303,
P_x(tau>n) ~ V_desc(x)*c*n^{-1/2}, c = e^{h_0}/sqrt(pi) = 0.66742.
(Subagent 8f25590b analysis; memo written by parent.)

## 0. Setup — the shifted chain is exactly a birth–death chain in a mechanical environment

Survival event: `w_t > t*rho - x` for all `t<=n` with `w_t ~ Bin(t,rho)`,
`w_0=0`, lazy increments `eps_t in {0,1}`, `P(eps=1)=rho`. Mechanical boundary
`b_t = floor(t*rho - x)`, `delta_t = b_{t+1}-b_t in {0,1}` — the
Sturmian/mechanical word of slope rho (bounded discrepancy).

`y_t = w_t - b_t` on N, killed at -1, increments (delta_{t+1}, eps):

| delta | eps=1 (p=rho) | eps=0 (p=1-rho) |
|---|---|---|
| 0 | dy=+1 | dy=0 |
| 1 | dy=0 | dy=-1 (kill iff y=0) |

So `y` is a skip-free-downward AND skip-free-upward (plain birth–death)
chain, null-drift on average, in a deterministic bounded-discrepancy
environment.

- **(L1) Killing localized:** death only at delta-steps from level 0.
  Censoring gives the **local-time identity**
  `P_x(tau>n) = E^Q[rho^{N_n}]`, `N_n = #{t<=n : delta_t=1, y_{t-1}=0}` under
  the survival kernel Q.

- **(L2) Staircase monotonicity (the bypass lever):** for a fixed eps-path,
  survival iff `E_t := sum eps_s >= B_t - L` pointwise. If `B'_t >= B_t` for
  all t then `surv(B') subset surv(B)`. Swapping adjacent `delta=(0,1)->(1,0)`
  raises `B` at one index => strict sandwiching is free. Bounded discrepancy
  `|sum delta_s - rho t| <= 1` means quasi-periodicity is an O(1) height
  perturbation — absorbed into `x -> x +- O(1)`, no analytic continuation.

## 1. Classical EXACT results for skip-free-downward walks

**Dwass–Takacs / Kemperman ballot identity** (Takacs 1962; Chaumont–Malecki
ECP 23 (2018) no.55 eq (1.1)): for downward skip-free sequences with
*exchangeable* increments, `S_0=0`, `T_k = inf{n: S_n=-k}`:

    P(T_k = n) = (k/n) * P(S_n = -k).

Hence for an iid skip-free-downward lattice walk started at height L:

    P_L(tau>n) = sum_{m>n} (L/m) * P(S_m = -L).

Already an effective two-sided bound machine: `P(S_m=-L)` is an explicit
multinomial sum; local-CLT/Berry–Esseen with explicit constants gives
`P_L(tau>n) = L*sqrt(2/(pi sigma_tilde^2))*n^{-1/2}(1+O(n^{-1}))` with explicit
O-constant, and `V(L)=L` exactly (unit descending ladder heights).

**Caveat:** our `xi_t = eps_t - delta_t` are independent but NOT exchangeable
(delta deterministic), so the identity fails verbatim for the quenched chain.
It applies to the **annealed model** (delta_t iid Bern(rho)): increments
`+1 w.p. rho(1-rho), 0 w.p. 1-2rho(1-rho), -1 w.p. rho(1-rho)` — symmetric
lazy walk, variance `sigma_tilde^2 = 2 rho(1-rho) = 0.46606` (twice sigma^2).
Annealed constant `P_L(tau>n) ~ L*1.1698*n^{-1/2}` — calibration target only,
no ordering claimed vs quenched `c=0.6674`.

**"Freeze delta at mean" is vacuous** (delta in {0,1} can't freeze to rho);
the marginal-matched iid mixture is the annealed model, NOT a controlled
perturbation (wrong variance by 2x). Workable comparisons are the pathwise
staircase sandwiches of §2.

**Karlin–McGregor / Stieltjes J-fraction (homogeneous):** killed birth–death
resolvent `= 1/(1-c0 z - a0 b1 z^2/(1-c1 z - ...))` (Flajolet–Guillemin;
Henrici ch.12). All classical convergence/error results need *fixed*
coefficients.

## 2. The sandwich — bypassing the natural boundary

By (L2), choose integer staircases `B^- <= b <= B^+` and get

    P_surv(B^+) <= P_x(tau>n) <= P_surv(B^-),   B^±_t = b_t ± D.

Constant shift D absorbed into start height: `P_surv(b_t ± D) = P_{x∓D}`.

**(i) Periodic skeletons.** For a convergent/intermediate fraction p/q of rho
(`|rho - p/q| <= ~2/q^2`), the period-q mechanical staircase has
`sup_{t<=q^2}|B'_t - b_t| <= 2`. For `n <= q^2`:

    P_{x+2}^{(p/q)}(tau>n) <= P_x(tau>n) <= P_{x-2}^{(p/q)}(tau>n).

A period-q environment is a **periodic Jacobi operator**: killed transition
matrix q-periodic tridiagonal, survival GF algebraic (degree-2 over Q(z)),
singularities = band edges of discriminant `Delta(lambda)=tr M(lambda)` of
the 2x2 monodromy. For mechanical words the monodromy is a product over a
balanced pattern -> **trace map** computes `Delta` recursively (Suto 1987,
Damanik–Lenz–Killip). Band-edge lambda=1 (null drift, top of spectrum):
Puiseux constants polynomial-arithmetic in q — interval-certifiable.
Remaining gap: **uniform-in-q edge constants** (edge curvature of period-q
approximants should converge; proving the rate is the one real gap).

**(ii) Extreme words.** Among delta-words with total `sum_{t<=n} delta_t = m`,
all-1s-at-end gives `B_t = max(0, m-n+t)` (upper bound), all-1s-first gives
`B_t = min(t,m)` (lower bound). Each reduces to a one-parameter boundary
problem solvable by certified DP; constants worse than (i) but trivial
environment — useful cross-check.

**vs the natural-boundary obstruction (A-memo §4):** the sandwich converts
quasi-periodicity into O(1) height shifts. Analytic continuation never
invoked; only finite (periodic skeleton) or one Tauberian step needed. A
genuine bypass of the |z|=1 natural-boundary wall — the price is moved to
uniform constants of the skeleton.

## 3. Inhomogeneous J-fraction = Riccati iteration, effective contraction

For time-varying coefficients the survival GF is a backward recursion on
killing/resolvent ratios — a **matrix/Mobius continued fraction**. Effective
control via projective contraction, not analytic continuation:

**Birkhoff–Hopf:** positive matrix A contracts Hilbert projective metric with
`tau(A) = tanh(Delta(A)/4) = (sqrt(R)-1)/(sqrt(R)+1)`,
`R(A) = max A_{ik}A_{jl}/(A_{il}A_{jk})` — explicit in entries. Products have
`tau(prod A_r) <= prod tau(A_r)` (Birkhoff 1957; arXiv:2002.02447,2512.10872;
Seneta). Truncate height at `H ~ sqrt(n log n)` (certified Chernoff tail) ->
finite positive blocks with `Delta(A_t)` bounded explicitly in rho.
Contraction gives survival-RATIO estimates uniform in environment — exactly
what §1.4c needs (`P_x(tau>L-t)/P_{x0}(tau>L)`), with absolute scale pinned
once by the x=0 Spitzer/Tauberian constant `c=0.66742`.

Honest gaps: (a) `tau(A_t)<1` needs strict positivity — use two-step blocks
`A_t A_{t+1}`; (b) truncation tail must beat `n^{-1/2}` — standard;
(c) contraction controls ratios/shapes; absolute constant needs the x=0
anchor. Most promising *effective* object: quasi-periodicity is irrelevant to
contraction hypotheses (worst-case over delta in {0,1}) — **it drops out
entirely.**

## 4. Periodic skeleton — concrete spectral facts

Period-q environment, `Q_L(z) = sum_n z^n P_L(tau>n) = ((I-zT)^{-1} 1)_L`,
`T` killed q-periodic Jacobi operator:

- `(I-zT)^{-1}` algebraic in z: rational functions of z and `sqrt{D(z)}`,
  `D` = discriminant polynomial of monodromy, degree <= q; singularities are
  roots of `D` (band edges) + possible surface-state pole.
- Null drift => top band edge at lambda=1, DOS `~ C sqrt{1-lambda}` =>
  `P_L(tau>n) ~ C' L n^{-1/2}` (generically; flat-edge cases differ — must
  check, but measured `n^{-1/2}` for quenched chain bounds skeleton exponent
  by sandwiching).
- Constants `C'` polynomial in q x q matrix entries — interval arithmetic
  mechanical but laborious for `q ~ sqrt(n)`; better prove `C'(q)->C'(infty)`
  at rate `O(1/q)`, take `q ~ n^{1/2}`.

Literature anchor: periodic Jacobi/discriminant = discrete Hill equation;
Sturmian limit = Fibonacci-type quasi-periodic Jacobi operator (Cantor
spectrum — a *warning*, but bounded-discrepancy sandwich keeps all bounds
anchored to periodic approximants; Cantor structure never resolved).

## 5. Local-time identity and miscellany

`P_x(tau>n) = E^Q[rho^{N_n}]` (§0 L1) — exact by weight rearrangement.
Jensen gives weak lower bound `>= rho^{E N_n} = e^{-c sqrt n}` (wrong order,
but valid). Upper bounds need concentration of `N_n`; most useful combined
with renewal theory of returns to 0 under Q.

Under Q the chain is skip-free downward with reflecting-ish state 0 —
recurrence => `N_n -> infty` a.s., `E N_n ~ c sqrt n`, and
`E[rho^{N_n}] ~ n^{-1/2}` is a true distributional statement (return epochs
of null BD chain have tail `~k^{-1/2}`, geometric sum over excursions =>
survival = P(fewer than ~sqrt n excursions) — the renewal mechanism,
consistent with `P ~ n^{-1/2}`).

## 6. Numerical probes (spec — parent to run)

`scratch/jfrac_probe.py`:
1. Swap monotonicity (L2): exact enumeration n<=16; verify each adjacent
   swap 01->10 raising B decreases P weakly. Sanity: Sturmian vs clumped.
2. Periodic sandwich bracketing: DP y-chain under (a) true Sturmian
   `b_t=floor(t rho - x)`, (b) period-q staircases slope p/q with B± shifts
   +-2, x in {0.5,1,2}, n<=30000, q~sqrt(n): check
   `P_{x+2}^{per} <= P_x <= P_{x-2}^{per}` and gap ratio vs V_desc shift.
3. Annealed Dwass check: symmetric lazy walk (+1,-1 w.p. rho(1-rho) each),
   verify `P_L(tau>n) = sum_{m>n}(L/m)P(S_m=-L)` vs DP.
4. Local-time identity: killed-DP `E^Q[rho^{N_n}]` vs `P_x(tau>n)`.
5. Riccati contraction: sample 2-step blocks `M_t M_{t+1}` truncated H=40,
   compute `tau` and empirical contraction of survival-ratio iterates.

Data: `scratch/surv_x_fine/*.txt`, `scratch/pk_data.npz`,
`scratch/V_desc_grid.npz`, `scratch/ladder_*.npz`.

## 7. Verdict

(a) **Bypass the natural boundary?** Partially yes — in a way the GF route
cannot: staircase monotonicity (L2) is *pathwise* and removes
quasi-periodicity from hypotheses; CF/Riccati contraction (Birkhoff–Hopf)
gives explicit constants insensitive to coefficient sequences. Dwass ballot
gives exact effective bounds wherever exchangeability holds (annealed
skeleton); periodic skeletons reduce everything else to algebra.

(b) **Concrete GF/recursion:** backward Mobius/Riccati iteration for killed
BD chain; spectral reduction to qxq monodromy + trace map for periodic
skeletons; local-time identity `E^Q[rho^{N_n}]`; Dwass identity
`sum_{m>n}(L/m)P(S_m=-L)` for exchangeable skeletons.

(c) **Effective constants achievable?** Yes in principle via **sandwich (§2)
+ periodic skeleton edge analysis (§4)** or **ratio contraction (§3) + x=0
anchor**. Effort ~10-20 pages, multi-day, moderate risk — harder than route
(1) quantitative Tauberian (should be primary), but the sandwich yields
genuine **two-sided** bounds (Tauberian alone gives asymptotics) and kills
the small-x lattice oscillation automatically (all bounds in y-space).

(d) **Recommended hybrid:** route (1) Tauberian for x=0/anchor constant;
(L2) sandwich + ratio contraction for uniform two-sided x-bound; periodic
skeleton as certified fallback. The `~30000x` slack means crude constants
acceptable — correctness only.
