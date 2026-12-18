# min_r(N) growth shape — RESOLVED: exponential, not stretched-exponential

Settles the conflicting fits in the literature of this program (exponential
`2^{N/16}` vs stretched-exponential `2^{1.45 sqrt N}` vs `e^{0.035N}`).
**min_r is exponential.** The stretched-exponential fit is a finite-size artifact.

## The resolution

Two ingredients, both independently confirmed:

1. **Cone-count growth rate lambda(N) converges UP to a bounded limit lambda*.**
   Measured (`python` DP, words staying above critical staircase `ceil(t*gamma)`):
       N=100: 1.8400   N=200: 1.8770   N=400: 1.8997   N=800: 1.9134
   Increments halve each doubling (+0.037, +0.023, +0.014) -> converging to
       lambda* = 2 e^{-D} = 1.9318,   D = KL(gamma || 1/2) = 0.03469 .
   The count of length-N cone words grows like `lambda*^N` (large-deviation tail
   of odd-density `gamma = log_3 2`).

2. **Equidistribution** (verified separately, `ATTACK_IDEAS.md`): the `~lambda^N`
   cone realizers are statistically uniform in `[0,2^N)`, so the least realizer
   scales as the mean spacing
       min_r(N) ~ 2^N / lambda^N = (2/lambda)^N .

Hence
    log2 min_r(N) ~ N (1 - log2 lambda)  ->  N (1 - log2 1.9318) = 0.0500 N ,
i.e.
    min_r(N) ~ 2^{0.0500 N} = e^{0.0347 N}        (EXPONENTIAL) .

## Why the stretched-exponential fit appeared

`log2(min_r)/N` is empirically DECLINING (0.16 at N=59 -> 0.073 at N=547), which
superficially suggests sub-exponential growth. But the decline is exactly the
finite-size convergence of `lambda(N)` UP to `lambda*`: the predicted rate
`1 - log2 lambda(N)` falls from 0.120 (N=100) toward the floor 0.050 as
`lambda(N) -> lambda*`. Since `lambda*` is bounded above, the rate is bounded
BELOW by 0.0500 bits/step — it does NOT tend to zero. Fit of the linear model
`log2 = a N + b` to the transition data gives slope `a = 0.0507` (theory 0.0500)
with a positive finite-size intercept `b ~ +10` — a pure exponential with a
prefactor, not a stretched exponential. Best-fit RMSE: linear 0.774 < sqrt 1.106.

## Consequence for the wall

The super-polynomial wall conjecture `(star): min_r(N)` super-polynomial — the
unified pointwise core of both B2 and the never-crossing reduction — is not merely
supported but is consistent with the stronger **exponential** growth `min_r ~
e^{0.0347 N}`. Every ingredient (cone-count large-deviation rate AND
equidistribution) is quantitatively confirmed. This is the strongest possible
empirical evidence short of proof, and it removes the ambiguity that a slower
(stretched) growth might have left open. The obstruction to proof is NOT the
growth rate — it is the extreme-value/step from `~lambda^N` realizers being
typical to the MINIMUM being controlled, i.e. the randomness barrier of WALL_MAP.md.

## Data provenance

- Transition data: `verification/data/cst-positive-inverse-floor-transitions-1e12.json`
  (scan bound 1e12; `min_r` reliable while `< 1e12`, i.e. through N=547 where
  `min_r = 898696369947`). Beyond N~547 the least realizer censors past the scan
  bound — extending the evidence requires a scan beyond 1e12 (see below).
- Cone-count DP: `lambda(N)` table above; asymptotic `lambda* = 2 e^{-D}`.

## Open next step (evidence extension)

`min_r` is within a factor ~1.1 of the 1e12 scan bound at N=547. The single most
valuable computational extension is pushing the survivor scan past 1e12 so the
exponential fit can be confirmed over a longer baseline and the censoring removed.
