# Meander death mechanism + crazy-idea tests — 2026-12-19

Computations in `chim_verify/`: `faccomp.py`, `excreg.c`, `compd.c`, `hazard.c`,
`floorvisits.c`. Motivated by the crazy-ideas inventory (user request); tests
for ideas #1 (regeneration decomposition) and #7 (factor complexity rigidity).

## RESULT A — death is exactly localized at floor-grazing events (structural)

The meander `E_t = W_t − ⌊tγ⌋` moves by increments `w_t − e_t ∈ {−1,0,+1}`
(`e_t` = mechanical/Sturmian increment, deterministic). Since steps are ±1 at
most, death (`E=0`) requires passing through `E=1` and dying exactly when

    E_t = 1,  e_t = 1 (floor rising),  w_t = 0 (no odd step supplied)

simultaneously. `hazard.c` confirms: `P(die | E≥2) = 0` EXACTLY (all heights,
all t), and death happens only at floor contact. **Survival of N steps is
equivalent to winning every dangerous floor-grazing event** — a sequence of
binary events, not a global shape constraint.

## RESULT B — kill probability per dangerous visit = 1/2 (ensemble)

`floorvisits.c` over 10^6 odd seeds: kill fraction at dangerous visits is
`0.5000` at every time block t=20..220 — the parity bit at a floor-grazing
moment is a fair coin in the uniform-on-cone ensemble. Each dangerous event
independently halves survival. (The earlier per-step hazard 0.24–0.31 at E=1
was diluted by non-dangerous visits where `e_t=0` and death is impossible.)

## RESULT C — the stretched-exponential law `min_r ~ 2^{c√N}` is EXPLAINED

`compd.c`: survival fraction of odd seeds < 2^17 decays with per-step rate
drifting down 0.13→0.08 (t=10→120), and `log₂(frac)/t` declining — NOT
exponential. The mechanism:
- dangerous-visit *rate* decays ~ `a/√t` (measured 0.038/step near t=30,
  0.016 near t=70) — because the meander inflates: typical height ~√t, and
  returns to the floor become rarer as √t grows;
- hence accumulated dangerous events `D_t ~ 2a√t`, and survival
  `~ 2^{−D_t} = 2^{−c√t}` — STRETCHED EXPONENTIAL with a mechanistic constant;
- inverting: `min_r(N) ~ 2^{c√N}` because a seed must win `~c√N` fair coin
  flips to survive N steps.

**The √ in the growth law is the meander inflation exponent.** This is the
first mechanistic (not curve-fit) explanation of why `min_r` is stretched
exponential rather than exponential or polynomial.

## RESULT D — regeneration decomposition: the correct compounding units

Naive compounding (constant per-step rate) is dead — but compounding IS real
with the correct units: **floor-grazing events are the regeneration points**.
In the uniform ensemble they are fair independent-ish binary events (strong
Markov property of the meander). Survival factorizes over ~c√N events, NOT N
steps. Consequences:

1. The anti-concentration needed for (★) concerns only **~√N binary events**,
   not the full length-N word — the pointwise requirement is exponentially
   weaker in quantity (though unchanged in kind).
2. The small-ball probability `P(r_w ≤ 2^{c√N}) ~ 1` requires winning `c√N`
   fair bits — counting `2^{c'√N}` seeds against `2^{c√N}` cost gives the
   empirical law consistently.
3. The remaining wall, restated minimally: **prove that no small seed wins
   ALL of its floor-grazing bits**. Each is a single parity bit of a specific
   orbit iterate `T^{τ_i}(m)` at a sparse deterministic time `τ_i`.

## RESULT E — factor-complexity test KILLS idea #7 (substitutive rigidity)

`faccomp.py`: champion parity words (seeds 27, 703, 270271, 898696369947 —
the `min_r(547)` record, τ=549) have factor complexity `P(n)` essentially
saturating the maximum possible:
- seed 898696369947 (len 549): P(6)=64/64 FULL, P(8)=193/256=75%, P(10)=353
  — comparable to random bits (P(8)=226/256 for len-600 random) and NOTHING
  like Sturmian (P(n)=n+1).
- Verdict: champions are **maximally complex, not structured**. No
  substitutive/morphic/S-adic rigidity applies — Weaver/López–Stoll
  determinant machinery cannot reach them. Idea #7 dead as stated.
  (The compressibility `K(w) ≤ log r_w + O(1)` exists only through the
  simulate-the-seed channel — trivially circular, no factor-local structure.)

## Negative control — fixed-level excursion split degenerates

`excreg.c`: splitting at `E=1` returns gives mostly length-1 degenerate
excursions (early meander grazes the floor constantly), c-distribution
concentrated (chi2/df ~ 79000). The naive fixed-level renewal split is the
wrong skeletonization for an inflating meander; the correct decomposition is
the dangerous-event sequence of Result A/B/D.

## Where this leaves the crazy ideas

| idea | verdict |
|---|---|
| #1 regeneration decomposition | **FUELED** — correct units found (floor events, ~c√N fair bits); mechanism of stretched law explained |
| #2 Senge–Straus/Stewart digits | untested — still open |
| #7 substitutive rigidity | **DEAD** — champions maximally complex |
| #8 hazard separation of scales | partially confirmed: death IS localized and fair in ensemble; pointwise remains |

The sharpest current reformulation of the wall: **the orbit bits at
floor-grazing times** — a sparse (~c√N in N steps), exactly-localized,
ensemble-fair binary sequence — must contain a zero at a rising-floor moment.
No small seed may dodge all of them. That is a statement about a √N-bit
derived stream, not the full orbit — the weakest form of the anti-concentration
yet isolated.

## RESULT F — champion floor-event anatomy: start-clustered, end-clustered (NEW)

`fgstream.c` on record seeds — the floor-grazing events of champions are
clustered at the START (forced early meander, t≤6) and at the END (the fatal
descent), with ONE giant floor-avoidance gap in between:

| seed | τ | floor events | big gap | dangerous survived |
|---|---|---|---|---|
| 27 | 58 | t=2,3,4,5,6 … 57,59† | 51 | 3 |
| 703 | 80 | t=2,3 … 81† | 78 | 1 |
| 270271 | 163 | t=2,3,17 … 162,163,164† | 145 | 2 |
| 898696369947 | 549 | t=4,5,6 … 545,548,549,550† | **539** | 4 |

(† = fatal). Champions do NOT survive by winning many coin flips — they
inflate early and **avoid the casino entirely**, dying within 1–5 steps of
the first serious late floor return. Consistent with ATTACK_IDEAS' L549
champion profile (count-deviation balloons to +18 ≈ 0.77√τ mid-orbit, falls
to +0.62 at the end): one large excursion ending near-critical.

Meanwhile `deathshape.c`: typical deaths at τ~30–200 bounce along the floor
(40% have 11+ contacts) — TWO POPULATIONS: mediocre survivors pay ~2^{−#contacts},
champions pay almost nothing in coin-flip terms — their cost is the single
long floor-AVOIDANCE requirement.

## RESULT G — the wall reformulated as first-passage (sharpest yet)

Champion survival ⟺ the inflated meander avoids fatal floor contact. The
relevant object is the **height process** `E_t = W_t − ⌊tγ⌋` of a single
deterministic arithmetic-driven walk, and the question is a FIRST-PASSAGE/
hitting-time problem: prove that for every small seed, `E_t` returns to its
fatal floor-grazing within `~0.45 log²m` steps. First-passage problems for
deterministic digit-driven walks are classical discrepancy-theory territory
(Weyl sums, sequence discrepancy) — unlike the equidistribution wall, this
reframing does not require the realizer/orbit to equidistribute ANYWHERE;
it requires control of ONE hitting time per seed.

Mechanistically: inflation is generic (once high, death requires a large
downward excursion ~ hitting time ∝ height² ~ c²t — self-stabilizing), which
is exactly why survival is stretched exponential and why champions exist at
all. The wall is now: **control the first-return time of a discrepancy-driven
height process whose increments are the seed's own orbit digits** — the
pointwise arithmetic input is unavoidable, but it is concentrated on a single
hitting event rather than a distribution over residues.

## RESULT H — bulk realizers are iid-uniform; the extreme tail is 100% dynamical

`gremtest.c` (N=20, all 27328 cone words): normalized realizers `x = r_w/2^N`
are perfectly uniform (16/16 bins flat) and pairwise correlations are ~0 at
EVERY prefix-overlap depth (corr ±0.02 typical, no hierarchical profile).
GREM/hierarchical-extreme-value models DO apply to the bulk — but the bulk
is irrelevant. The iid prediction `min x ~ 2^{−βN}` ⟹ `min_r ~ 2^{(1−β)N} =
2^{0.05N}` already FAILS at N=547: iid expects a realizer ~2^{27.5} ≈ 10^8,
but the true minimum is 9·10^11 — the extreme lower tail is DEPLETED relative
to every ensemble model, because small realizers are precisely the small
seeds' own orbit words — a measure-zero dynamical subset no ensemble sees.
**Extreme-value theory of the cone ensemble cannot reach min_r — closed.**

## RESULT I — mod-class anatomy of survivors: weak/no signal

`modclass.c` (5·10^5 seeds, τ≥100): mod-3 distribution 0.37/0.37/0.26 vs
uniform baseline, mod-9 class-3 enriched 0.164, mod-5 class-4 depleted — all
within ~1–1.5σ at n=189. No smoking gun; record seeds include primes
(270271: τ=163). Multiplicative structure of seeds is not the mechanism.

## RESULT J — the Baker shape at floor-grazing events (formulation only)

At a floor-grazing time `t` (`E_t=1` ⟺ `W_t = ⌊tγ⌋+1` exactly), survival needs
the iterate odd: `T^t(m) = (3^{W_t}m + Q_t)/2^t` odd. Rearranged:

    3^{W_t}·m − 2^t·T^t(m) = −Q_t,   i.e.   Λ = W_t ln3 + ln m − t ln2 − ln T^t(m)
                                        ≈ −Q_t/(3^{W_t}m)  (small when Q_t ≪ 3^{W_t}m)

a four-term linear form in logarithms of integers `{3, m, 2, T^t(m)}` —
exactly Baker/Yu/Stewart territory, and the shape Hexagon's effective Padé
bound (`|(K+L)ln2 − Kln3| > exp(−4.235(0.46+ln K))`, aimed at Collatz m-cycle
equations) attacks. The obstruction to applying it: `Q_t` is a word-dependent
sum of ~0.63t terms, not a bounded constant — the form is exact-by-
construction, not an approximation event. What would be needed: a structural
reduction of `Q_t` at floor-grazing times (height-1 forces `W_t` exact —
does the correction term simplify?) or a multi-term Baker/S-unit theorem for
this family. This is the most concrete arithmetic inroad identified — worth
one careful derivation before judgment.

## RESULT K — the tether: orbit values at floor contacts are O(m) (NEW STRUCTURE)

`floorvals.c` on champions + `floorratio.c` ensemble scan (2·10^6 seeds,
2.0M floor events to t=150): **at every floor-grazing time, the orbit value
is confined to a bounded multiple of the seed**:

- champions: ratio T^t(m)/m ∈ [1.15, 2.70] at ALL floor contacts — even after
  539 steps of inflation up to ~10^8×m mid-flight (minr547 record)
- ensemble: ratio ∈ [1, ~4.5], NO growth trend in t; quantized peaks at
  2.25–2.5, 3.25–3.5, 4.25–4.5 (lattice effect of ρ = 3^{1−{tγ}} plus the
  correction B_t/2^t, which is geometrically dominated by recent odds and
  hence O(1), NOT polynomially growing)

**Why this matters — the return-map reduction.** Define the grand-excursion
return map: orbit leaves floor value u_i ∈ [m, 4.5m+o], inflates, returns to
u_{i+1} in the same window. The entire long-survival problem is the dynamics
of this return map on a window of size O(m). IF strict confinement held for
all time, infinite survival on a finite window would force eventual
periodicity of floor values — hence of the orbit tail — hence a cycle —
handled by cycle theory (81-run/shell machinery). The counterexample would
therefore need floor values that never repeat while confined — impossible on
a finite set. THE GAP: confinement is empirical/O(1)-with-slack, not a proved
strict bound; the correction B_t/2^t can in principle leak upward through
height-fluctuation terms ~2^{o(√t)}. But the reduction isolates exactly what
must be proved: **an a priori bound B_t/2^t < 2.5m at floor times for all t**
(or even a density-one version) collapses the divergent-orbit case into the
cycle case. This is the first reduction in the program whose missing piece is
a single clean inequality rather than an equidistribution-type input.

Also: champions' ratios (max 2.7) are TIGHTER than the ensemble (max 4.5) —
long survivors are exactly those whose floor returns stay low — consistent
with the picture that the return window is the arena of survival.
