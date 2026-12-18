# Cocycle / Algebraic Route — Findings Memo

**Status:** exact-DP computations complete on records `k<=485` (`L=k-1-s<=481`).
**Bottom line:** found and *proved+verified* a family of exact coboundary identities
(the rigorous content of the "exact-identity" conjecture C2), including a clean
reformulation of `Phi` as the characteristic of a **total height local time** `T`.
However, **no finite exact identity bounds the increments** — the cocycle enlarges
the family and the `O(1/k)` contraction is genuinely asymptotic. This is a rigorous
negative result for the *effective-bound* goal, plus a positive structural theorem.

---

## 1. Setup / objects (recap)

- `(L,w0)`, `L=k-1-s`, `w0=d-2`. Pinned positive paths `w_0=0 -> w_L=w0`, steps in
  `{0,+1}`, positivity `w_p >= minw[p]` (`3^{w_p} >= 2^p`, strict). Records `(k,d)`
  give `x_s^* -> x*` (Lemma BC rational boundary).
- Height `H_p = alpha*w_p - p`, `alpha = log2(3) = 1.5849625`. `2^alpha = 3`.
- Memory (certificate): `Y(path) = sum_{up at p} 2^{p-1}/3^{w_{p-1}}
  = sum_{up} 2^{-H_{p-1}}`. `M(L,w0)=E[Y]`, `Phi = D/C = E[e^{-i theta Y}]`,
  `theta = 2pi/27`.
- Exact DP (`exact_dp.py`): counts `C`, memory mean `M`, profile `prof[p]`, all in
  exact `Fraction`/bigint arithmetic (scaled by `3^S`, `S=w0+1`). Validated:
  `M(481,304)=12.509622` matches the known scan memory mean `12.5096`.

## 2. PROVED + machine-verified exact identities

### ID-1 — Coboundary / up-stay duality  `Y - 3Z = 3(1 - 2^{-H_L})`   [pathwise]

`Z = sum_{stay steps} 2^{-H_{p-1}}`. On every pinned path:
```
Y - 3Z = 3 - 3*2^{-H_L},   H_L = alpha*w0 - L  (ensemble constant)
=>  E[Y] = 3 E[Z] + 3 - 3*2^{-H_L}
```
*Derivation:* `2^{-H_p} - 2^{-H_{p-1}}` equals `-(1/3) 2^{-H_{p-1}}` on an up-step
(`2^{1-alpha} = 2/3`) and `+2^{-H_{p-1}}` on a stay-step (height drops by 1).
Summing telescopes to `2^{-H_L} - 2^{-H_0} = 2^{-H_L} - 1`, giving `-Y/3 + Z = 2^{-H_L}-1`.
*Verified:* exact Fraction DP (`coboundary.py`), diff = 0 on `(4,3),(23,15),(42,27),(10,7)`
and all records to `L=481`. Hand-checked on `(4,3)` paths UUSU/UUUS.

### ID-2 — Total local time  `4Y = 3T + 3 - 3*2^{-H_L}`   [pathwise]

`T = sum_{q=0}^{L-1} 2^{-H_q} = sum_{q=0}^{L-1} 2^q / 3^{w_q}` — the **total `3^{-V}`
local time** over *all* positions (not just up-steps). Since `Y+Z=T` (every step is
up or stay), ID-1 gives `Y = (3T + c')/4`, `c' = 3 - 3*2^{-H_L}` constant.
*Verified:* `4*E[Y]-3*E[T] = 3-3*2^{-H_L}` exactly (diff 0) on all cases (`coboundary.py`).

### ID-3 — Characteristic coboundary  `Phi = e^{-i theta c'/4} * E[e^{-i pi T /18}]`

`e^{-i theta Y} = e^{-i theta(3T+c')/4}`; `3theta/4 = pi/18`. So the up-step twist
`prod_{up} e^{-i theta 2^{-H}}` equals a **position-local** twist
`prod_{q=0}^{L-1} e^{-i (pi/18) 2^{-H_q}}` times the constant phase `e^{-i theta c'/4}`.
*Verified:* two independent float DPs agree to `~1e-16` (`char_coboundary.py`).
=> `Phi_{k,s}` is, up to a known phase, the characteristic of the total local time `T`
at angle `pi/18` — a multiplicative functional `prod_q a(H_q)`,
`a(H) = e^{-i (pi/18) 2^{-H}}`, over *every* position of the height walk.

### ID-4 — General coboundary family  `((2/3)^j - 1) Y_j + (2^j - 1) Z_j = 2^{-j H_L} - 1`

For `g(H) = 2^{-jH}`: `dg_up = ((2/3)^j - 1) g(H)`, `dg_stay = (2^j - 1) g(H)`, so
`sum_p [dg_up(H_{p-1}) 1{up} + dg_stay(H_{p-1}) 1{stay}] = g(H_L) - g(H_0)`.
`Y_j = sum_{up} 2^{-jH_{p-1}}`, `Z_j = sum_{stay} 2^{-jH_{p-1}}`.
*Verified:* j=1,2 to `~1e-16` (`coboundary_general.py`). `g=2^{-H}` (j=1) is canonical:
it is essentially the unique exponential with *rational* up/stay ratios `(2/3, 2)`,
because `2^alpha = 3`. Other `j` give second/higher "memory" moments.

### ID-5 — Cocycle / Markov factorization (earlier, re-confirmed)

`E[Y] = sum_x P(m,x) [ M(m,x) + 2^{-H_x} M_suf ]` holds to `0.0e+00` (`cocycle_verify.py`).
The suffix `M_suf` is a *local* memory mean on `(m,x)->(L,w0)` — an enlarged family
(see §4).

### ID-6 — Reversal symmetry (earlier)

`C(L,w0)` equals a "ceiling meander" count (complement dual DP) for all feasible
`(L,w0)` tested to `L=42` — zero mismatches where `C>0` (`reversal.py`).

## 3. OBSERVED (computed, not proved as theorems)

- `E[T]` drift/newpos decomposition shows the **same** cancellation as `E[Y]`:
  e.g. `397->481`: `T` net `+0.244`, drift `-5.141`, newpos `+5.385`, net/gross `2.3%`
  (vs `Y` `2.6%`). Gross terms are *larger* — `T` includes all positions. No rate gain.
- `E[T]` increments `~ (4/3) E[Y]` increments across every record pair (measured ratio
  `1.326-1.333` vs exact `4/3`, small deviation from the `2^{-H_L}` coboundary term).
  => increments of `E[Y]` and `E[T]` are proportional — same decay rate.
- Position marginal `m_q = E[2^{-H_q}] = (1/C) sum_w F[q][w] B[q][w] 2^q/3^w`:
  `m_0 = 1` (deterministic), `m_1 = 2/3`, `m_2 = 4/9`; edge-localized — at `L=481`,
  first-50 + last-50 positions carry `~70%` of `E[T]`; rises to `m_{L-1} ~ 0.46` at the
  right edge, mid-plateau `~0.009`. (`t_profile.py`, `t_decompose.py`)
- `Phi(4,3) = zeta_{243}^{-21} cos(4 pi/243)` — a cyclotomic-field element. Generally
  `D = sum_paths zeta_{3^{w0+3}}^{N_path}` is a generic element of `Q(zeta_{3^{w0+3}})`;
  no low-degree rational/algebraic relations among `Phi` values expected.

## 4. OBSTRUCTION — why this route gives no *effective* bound

- The coboundaries (ID-1..4) relate `Y`, `Z`, `T`, and higher `Y_j` — all are sums of
  `2^{-H}` over step/position subsets, i.e. **same-type objects**. They yield exact
  linear relations but **no finite closed form** for `Phi` and **no bound** on
  `|Phi_{k,s} - Phi_{k',s}|` or on the saturation sum.
- The cocycle split `Y(uv) = Y(u) + 2^{-H(u)} Y(v)` is exact, but the suffix `Y(v)`
  lives in an **enlarged family**: local weight `w0 - x`, boundary shifted by `-V_x`,
  endpoint height `H_L - H_x`. Iterating generates infinitely many boundary
  parameters — **no finite subfamily closes**. Hence no finite exact identity exists;
  the contraction of increments is genuinely asymptotic.
- `E[T] = sum_q 2^q E[3^{-w_q}]` — the `3^{-w}`-tilted marginal is the Esscher
  transform; this connects to the Route-B tilted-walk analysis, not a new algebraic
  handle. The drift/newpos cancellation (`|net| << |drift|,|newpos|`) is the local-CLT
  content, not an algebraic telescoping.

## 5. ASSESSMENT & RECOMMENDATION

- **Positive:** ID-1/ID-2/ID-3 are a real structural theorem — the up-memory `Y`,
  stay-memory `Z`, and total local time `T` are *affinely locked by exact coboundaries*
  on the pinned ensemble, and `Phi` is exactly a position-local twist of `T` up to a
  constant phase. This is the rigorous form of conjecture C2.
- **Negative (for the effective-bound goal):** the route does not produce
  `|A(k)-A_inf| <= C/k` or a finite bound on `sum_{k'>k}|Phi_{k',s}-Phi_{k,s}|`.
  The missing input is the convergence rate of the pinned bridge's *edge local-time
  distribution* — analytic (local CLT / renewal / transfer operator).
- **Recommendation to analytic routes:** use `T = sum_q 2^{-H_q}` (total `3^{-V}`
  local time) as the primary observable. It is the cleanest object: `E[Y]` and `E[T]`
  increments are proportional (ID-2), and `Phi = phase * E[e^{-i pi T/18}]` (ID-3) is
  a standard multiplicative functional `prod_q a(H_q)` of the killed height walk —
  the natural input for a transfer-operator / resolvent (Feynman–Kac) treatment.
  Caveat: `T` is *edge-dominated but not edge-localized* — at `L=481` the two edge
  zones carry `~70%` of `E[T]` but the bulk still contributes `~30%` (via rare
  low-height excursions `m_q ~ 0.009` spread over `~L/2` middle positions). So the
  convergence of `T`'s characteristic is governed by *both* the frozen edges and the
  bulk height left-tail — the local-CLT content, not finite edge combinatorics alone.

## Files

- `scratch/cocycle_route/exact_dp.py` — exact DP: `C`, `M=E[Y]`, `prof[p]`,
  `minw_list`, `upper_records_dmax`, `forward`, `backward`, `profile`.
- `scratch/cocycle_route/coboundary.py` — ID-1/ID-2 verification (`4Y-3T` check).
- `scratch/cocycle_route/char_coboundary.py` — ID-3 verification (`Phi` vs `E[e^{-i pi T/18}]`).
- `scratch/cocycle_route/coboundary_general.py` — ID-4 general `g=2^{-jH}` family.
- `scratch/cocycle_route/t_profile.py`, `t_decompose.py` — `m_q` marginals, `E[T]`
  decomposition.
- `scratch/cocycle_route/{decompose,reversal,cocycle_verify,grid_scan,prof_study}.py`
  — earlier decomposition / reversal / cocycle / scans.
