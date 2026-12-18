# Effective two-sided survival bound — proof draft

**Goal.** Prove, with explicit constants, the bound required by
`RATE_LEMMA_PROOF.md` §5 (line ~373): for the killed centered walk

```
S_t = j_t − t·ρ,   j_t ~ Bin(t,ρ),   ρ = log_3 2 = 0.6309297536…,
P_x(τ>n) = P( min_{1≤t≤n} S_t > −x ) = P( B_n < x ),
B_n := −min_{1≤t≤n} S_t   (signed depth: B_n < 0 iff the walk never went ≤ 0).
```

uniformly for `x ∈ [0, X_edge]` and `n ≥ n0`:

```
c_low · V_desc(x) · n^{-1/2}   ≤   P_x(τ>n)   ≤   c_high · V_desc(x) · n^{-1/2} .   (★)
```

`V_desc` is the **descending** ladder-height renewal function
(`scratch/V_desc_grid.npz`, `U(0)=1`, `U(1)=3.133`, `U(10)=25.402`,
`U(20)=50.172`, asymptotic slope `1/μ_H = 2.4765`, intercept `≈0.64`,
`μ_H = E[H_desc] = 0.4038`).  The certificate only needs crude constants
(`~10³` slack); we deliver `c_low/c_high ≈ 1/12`.

**Status labels used below:** `PROVED` = complete argument in this doc or a
cited standard result; `VERIFIED` = checked numerically on the stated range;
`ARGUED` = proof sketched, constants trackable but not fully written out;
`GAP` = open point, quantified.

---

## 0. Ladder structure (the object behind `B_n`)

Descending ladder epochs `0 = T_0 < T_1 < T_2 < …` are the strict record-low
times of `S`: `T_i = min{ t > T_{i-1} : S_t < S_{T_{i-1}} }`.  Inter-arrival
times `τ_i = T_i − T_{i-1}` and overshoot depths `H_i = S_{T_{i-1}} − S_{T_i} > 0`
form an **iid sequence of pairs** `(τ_i, H_i)` (strong Markov property at the
epoch times; each pair has the law of `(T_1, H_1)` computed by
`scratch/lad_joint_probe.py`).  Write

```
T_k = Σ_{i≤k} τ_i ,   D_k = Σ_{i≤k} H_i ,   N(n) = max{k : T_k ≤ n} ,
B_n = D_{N(n)}  for N(n) ≥ 1 ;   B_n < 0  when N(n) = 0  (walk never went ≤ 0).
```

(For `N(n)=k≥1` the running minimum is attained at the last epoch `T_k`,
`S_{T_k} = −D_k`; for `N(n)=0` the walk stayed `> 0` on `[1,n]` so
`B_n = −min_{1..n} S_t < 0`.  Since `S_t = 0` has probability `0` for `t ≥ 1`
(`tρ` irrational), strict/non-strict conventions are immaterial.)

**Dependence caveat (VERIFIED, `lad_joint_probe.py`):** within a pair,
`corr(τ_i,H_i) ≈ −0.083` — they are *not* independent.  This does **not**
affect anything below: `T_k` uses only the `τ`-marginal (iid), `D_k`/`M(x)`
use only the `H`-marginal (iid), and the one conditional step
(`τ_{k+1} ⊥ (τ_1,…,τ_k,H_1,…,H_k)`) holds because the *pairs* are iid.
Numerical joint law: `scratch/lad_joint.npz` (t≤20000, mass 0.99528;
`P(τ>20000)=0.00472 ≈ q_{20000}=0.6674·20000^{-1/2}` — consistency check ✓).

`τ` has **infinite mean**: `P(τ>t) = q_t ~ c·t^{-1/2}` (Part A below), so
`N(n) ~ n^{1/2}` and `B_n ~ n^{1/2}` — survival `P(B_n<x)` is `~n^{-1/2}`.

`M(x) := min{ k ≥ 1 : D_k ≥ x }` (renewal count in the height direction).
Since `H_i` are iid positive bounded (`H_i ≤ ρ`), `M(x)` is a standard
renewal count and

```
E[M(x)] = Σ_{k≥0} P(D_k < x) = Σ_{k≥0} F_H^{*k}(x) =: U(x) = V_desc(x)   (PROVED;
         U computed deterministically in scratch/build_V.py, no MC noise).
```

---

## Part A — the `x = 0` anchor: two-sided bounds on `q_n = P_0(τ>n)`

This is `routeA_tauberian_memo.md` §1–§4, restated with the constants we
verified this session (`scratch/partA_constants.py`,
`scratch/routeA_probe300k.npz`).

### A.1 Exact GF decomposition (PROVED)

Spitzer: `Q(z) = Σ q_n z^n = (1−z)^{-1/2} exp(H(z))`,
`H(z)=Σ_{k≥1} a_k z^k/k`, `a_k = p_k − ½`, `p_k = P(Bin(k,ρ) > kρ)`,
`h_0 = H(1) ≈ 0.16802` (0.167933 at K=3e5).  With `φ(z)=exp(H(z)−h_0)`,
`b_m = [z^m](1−z)^{-1/2} ~ π^{-1/2}m^{-1/2}`:

```
q_n = e^{h_0} ( b_n + ψ_n ),    ψ_n = Σ_{j=0}^n b_{n-j} g_j ,
```

`g_j` = coefficients of `φ−1`; `e_j` = coefficients of `E=exp(H)` satisfy
`n e_n = Σ_{k=1}^n a_k e_{n-k}`, `e_0=1`, `g_j = e^{-h_0} e_j` (j≥1),
`g_0 = e^{-h_0}−1`.  Zero-sum `Σ_{j≥0} g_j = φ(1)−1 = 0` exactly.

### A.2 Induction lemma (PROVED, `routeA` §2)

**Lemma.** If `|a_k| ≤ A·k^{-1/2}` then `|e_j| ≤ M·j^{-(1+δ)}` for all `δ<½`,
all `j ≥ N_0(A,δ,M)`, `N_0 = (A√2 ζ(1+δ) + A/M)^{1/(1/2−δ)}`.

Strong induction; split `Σ a_k e_{n-k}` at `k=n/2`; the `M`'s cancel.  At
`δ=1/3`, `M=1.0`: `N_0 ≤ 3e5` whenever `A ≲ 1.35`.  Base cases `j<N_0`:
`max_j |e_j| j^{4/3} = 0.2688` (at `j=8`, decreasing), so `|e_j| ≤ 0.3 j^{-4/3}`
on all `j ≤ 3e5` — **VERIFIED, zero violations** (`partA_constants.py`).

### A.3 `|a_k| ≤ A k^{-1/2}` — the Berry–Esseen input (ARGUED/cited)

`a_k = P(Bin(k,ρ)>kρ) − ½`.  Berry–Esseen for `Bin(k,ρ)` (or the Edgeworth
expansion `a_k = k^{-1/2}[({kρ}−½)·0.826 + γ_1] + O(k^{-1})`) gives
`|a_k| ≤ A k^{-1/2}` with explicit `A`:

| source | A |
|---|---|
| empirical `max_k |a_k|√k`, `k ≤ 3e5` | **0.4494** (at k=176251) |
| BE constant 0.5121 (best known, e.g. Shevtsova) | 0.567 |
| BE constant 0.52 | 0.576 |
| BE constant 0.56 | 0.620 |
| BE constant 0.78 (classical) | 0.864 |

All `A ≤ 1.35` ⇒ induction closes at `δ=1/3`, `N_0 ≤ 3e5` **PROVED**.

### A.4 Convolution → rate (PROVED, `routeA` §3)

`|ψ_n| ≤ C_ψ n^{-1/2-δ}` via zero-sum + `|g_j| ≤ C_g j^{-1-δ}`,
`C_g = M e^{-h_0} ≈ 0.25–0.85`.  Hence

```
q_n = e^{h_0} π^{-1/2} n^{-1/2} (1 + O(n^{-1/3})),   c := e^{h_0}/√π = 0.66736.
```

### A.5 Explicit two-sided anchor (VERIFIED + PROVED-rate)

`q_n √n` computed to `K=3e5`: min `0.667389`, max `0.667473` over `n≥10^4`;
`0.667438–0.667447` over `n≥10^5`; limit `≈0.66744` (h0 truncation shifts
`c` by `8e-5`).

Two ways to state the anchor:

* **VERIFIED (computed range):** `0.667 n^{-1/2} ≤ q_n ≤ 0.668 n^{-1/2}` for
  all `10^4 ≤ n ≤ 3·10^5` — checkable directly from `routeA_probe300k.npz`.
* **PROVED rate (all large `n`):** `q_n = c·n^{-1/2}(1+O(n^{-1/3}))` with
  `c=0.66736` and a *trackable* constant `C_ψ'` (`O(1–30)` per routeA §3).
  This yields `c_low(n0)=c(1−C_ψ'n0^{-1/3})`, `c_high(n0)=c(1+C_ψ'n0^{-1/3})`.
  Note the bound is only *useful* once `C_ψ'n0^{-1/3} < 1`; for the
  pessimistic `C_ψ'=30`: `n0=10^6 → 0.47/0.87`; `n0=10^7 → 0.57/0.76`;
  for `C_ψ'=10`: `n0=10^6 → 0.60/0.73`.
  (`GAP`, minor: `C_ψ'` not yet computed explicitly; finite bookkeeping of
  §A.4 plus the `A=0.567` Berry–Esseen constant closes it.  The certificate
  can also just use the VERIFIED range `n≤3e5` with tight constants, or take
  `n0=10^7` for full rigor — either is far inside the `10³` slack.)

---

## Part B — the `x > 0` renewal factor `V_desc(x)`

### B.1 Exact renewal–reward identity (PROVED)

`{B_n < x} = ⊔_{k≥0} { N(n) = k , D_k < x }` (disjoint; on `{N(n)=k}`,
`B_n = D_k`).  `{N(n)=k} = {T_k ≤ n, τ_{k+1} > n − T_k}` and
`τ_{k+1} ⊥ σ(τ_1,…,τ_k,H_1,…,H_k) ∋ (T_k,D_k)`, so
`E[1{τ_{k+1}>n−T_k} | past] = q_{n−T_k}` (fresh-walk survival from level 0 —
strong Markov).  Therefore, **exactly**,

```
u_n(x) := P_x(τ>n) = Σ_{k≥0} E[ 1{D_k < x} · 1{T_k ≤ n} · q_{n−T_k} ] .   (1)
```

(`k=0` term is `q_n` — the `x=0` anchor reappears as the no-epoch case.
Convention check: for `k=0` (`N(n)=0`) the depth is `B_n<0<x` automatically,
and `1{D_0<x}=1{0<x}=1` for `x>0` captures exactly this; Part B is stated
for `x>0`, while `x=0` is Part A with `u_n(0)=q_n`, `V_desc(0)=1`.)

### B.2 Lower bound (PROVED)

`q` is nonincreasing, `T_k ≤ n ⇒ q_{n−T_k} ≥ q_n`, so (1) gives

```
u_n(x) ≥ q_n · E[ #{k≥0 : D_k<x, T_k≤n} ] = q_n · E[ min(M(x), N(n)+1) ] .   (2)
```

(`#` count: `D_k<x ⟺ k<M(x)` for `k≥1`; `T_k≤n ⟺ k≤N(n)`; `k=0` always
counts for `x>0`.)  With `E[M]=U=V_desc` and
`min(M,N+1) = M − (M−N−1)_+`:

```
u_n(x) ≥ q_n ( U(x) − Δ_n(x) ),   Δ_n(x) := E[(M(x)−N(n)−1)_+] .
```

Bound the deficit: `(M−N−1)_+ > 0 ⟺ N(n) ≤ M−2 ⟺ T_{M−1} > n ⊂ {T_M > n}`,
and `{T_M > n} = {B_n < x}` is exactly the survival event (prob `u_n(x)`).
Splitting `M ≤ B` / `M > B`:

```
Δ_n(x) ≤ E[ M·1{survival} ] ≤ B·u_n(x) + ε_tail(x,B),
ε_tail(x,B) := E[ M·1{M>B} ] = Σ_{j≥B} P(D_j<x) + B·P(D_B<x) .   (3)
```

`ε_tail` is a renewal large-deviation tail (`H` bounded ⇒ exponential).
**VERIFIED** by FFT convolution of the `H`-histogram
(`lad_joint.npz marg_h`): for `B = B(x) := ⌈2.48x + 4√x + 4⌉`,
`ε_tail ≤ ~1.3e-5` for all `x ≤ 20` (typical `1e-7`; worst `x=20`: the
`B·P(D_B<x)` term `≈72·1.8e-7`).

Substituting and solving for `u_n`:

```
u_n(x) (1 + B q_n) ≥ q_n ( U(x) − ε_tail )
⇒  u_n(x) ≥ q_n · (U(x) − ε_tail) / (1 + B·q_n) .                    (4)
```

### B.3 Upper bound (PROVED modulo Lemma S)

`u_n(x) = P(T_{M(x)} > n)` since `{B_n<x} = {N(n) < M(x)} = {T_{M(x)}>n}`.
For any deterministic `B'`:

```
{T_{M(x)}>n} ⊂ {T_{B'}>n} ∪ {M(x) > B'}        (M≤B' ⇒ T_M ≤ T_{B'})
⇒  u_n(x) ≤ P(T_{B'}>n) + P(M(x)>B') .                          (5)
```

`P(M(x)>B') = P(D_{B'}<x) ≤ ε_M(x,B')` — same renewal LD, **VERIFIED**
`≤ 3e-7` for our `B'` (table below).

**Lemma S (subexponential convolution; ARGUED + VERIFIED).**
`T_{B'} = Σ_{i≤B'} τ_i` with `τ` iid, `P(τ>t) = q_t = c·t^{-1/2}(1+O(t^{-1/3}))`
(Part A, explicit).  Then

```
P(T_{B'}>n) ≤ C_sub · B' · q_n ,    C_sub = 1.05,  for B' ≤ 150, n ≥ n0 .  (6)
```

This is the classical "one big jump" asymptotic `P(T_{B'}>n) ~ B'·P(τ>n)` for
regularly varying tails (Embrechts–Klüppelberg–Mikosch; the index `1/2 < 1`
infinite-mean case is included).  The effective version splits
`{some τ_i > n} ∪ {all τ_i ≤ n, Στ_i > n}`: the first gives `≤ B'·q_n`
exactly; the second is `o(B'·q_n)` because the truncated sum has mean
`~2cB'√n ≪ n` and its moderate-deviation tail is dominated by configurations
with two `~n/2` jumps (`~B'²·n^{-3/2} ≪ B'·n^{-1/2}`).  Cruder deterministic
truncations only yield the lossy `B'^{3/2}·q_n` bound, so the sharp `B'`
constant genuinely uses the subexponential remainder analysis.  **VERIFIED numerically**
(`scratch/ladder_tail_check.py`, exact DP for `T_{B'}` at `n=60000`):

```
B'=5:  P(T>n)/(B'q_n) = 1.0000     B'=50: 0.9954     B'=100: 0.9813
B'=10: 0.9998                       B'=25: 0.9989
```

i.e. ratio `< 1.00` throughout `B' ≤ 100`, so `C_sub = 1.05` is safe.
`GAP` (minor): a fully explicit effective `C_sub` with remainder
`O(B'·n^{-1/3} + B'²·n^{-1/2})` is standard but not written out here; at our
`B' ≤ 72, n ≥ 10^5` the remainder is `< 2%` empirically.

Combining (5)+(6):

```
u_n(x) ≤ 1.05 · B' · q_n + ε_M(x,B') .                              (7)
```

### B.4 Constant table (VERIFIED on grid)

Choose `B(x) = ⌈2.48x + 4√x + 4⌉` (≈ `E[M(x)] + 4√x + 4` since `E[M]=U≈2.477x+0.64`).

| x | B(x) | V(x) | 1.05·B/V | ε_M | ε_tail |
|---|------|------|----------|-----|--------|
| 0.1 | 6 | 1.084 | 5.81 | ~1e-15 | ~1e-15 |
| 0.5 | 9 | 1.737 | 5.44 | ~1e-11 | ~1e-11 |
| 1.0 | 11 | 3.133 | 3.69 | ~6e-9 | ~6e-9 |
| 2.0 | 15 | 5.593 | 2.82 | ~3e-8 | ~3e-8 |
| 5.0 | 26 | 13.02 | 2.10 | ~5e-8 | ~5e-8 |
| 10.0 | 42 | 25.40 | 1.74 | ~1e-7 | ~1e-7 |
| 15.0 | 57 | 37.79 | 1.58 | ~2e-7 | ~2e-7 |
| 20.0 | 72 | 50.17 | 1.51 | ~2e-7 | ~1.3e-5 |

Worst upper ratio `max_x 1.05·B(x)/V(x) = 6.20` at `x ≈ 0.18` (small `x` is
loose because `B ≥ 6` while `V → 1`; harmless — see §C).

### B.5 Monte-Carlo confirmation of the whole framework (VERIFIED)

`scratch/ladder_mc_verify.py`: simulates iid `(τ_i,H_i)` pairs from the DP
joint law (+ `t^{-1/2}` tail beyond `t=20000`), `n=60000`, `3e4` samples.

```
x     u_MC    u_exact  q_n·U    E[min(M,N+1)]/U   P(T_B>n)/(q_n U)
0.5  0.00513 0.00473   0.00473   0.995              5.66
1.0  0.00867 0.00854   0.00854   0.995              4.43
2.0  0.01520 0.01525   0.01524   0.991              3.46
3.0  0.02130 0.02199   0.02199   0.987              3.07
5.0  0.03503 0.03547   0.03548   0.979              2.60
8.0  0.05310 0.05568   0.05572   0.972              2.25
12.0 0.07860 0.08258   0.08272   0.959              1.98
```

`u_MC ≈ u_exact` confirms identity `u_n = P(T_{M(x)}>n)`; `E[min]/U ≈ 0.96–1.0`
confirms the lower-bound deficit is small; `P(T_B>n)/(q_nU)` gives the
realized upper ratio (loose at small `x` as predicted).

Direct check of (4) vs exact DP (`surv_ratio_check.npz`): `u/lb ≥ 1.07` for
all `x ≤ 18` at `n=60000` (margin grows at smaller `n`) — lower bound holds.

---

## C. Assembly — explicit constants for (★)

From (4): `u_n ≥ q_n(U−ε_t)/(1+Bq_n) ≥ c_low(n0)·n^{-1/2}·U·(1−ε_t/U)/(1+B·c_high(n0)·n^{-1/2})`.

From (7): `u_n ≤ 1.05·B·c_high(n0)·n^{-1/2} + ε_M ≤ [1.05·(B/V)·c_high + ε_M·√n0/V]·V·n^{-1/2}`.

Using the **PROVED-rate** anchor constants (`C_ψ'=30` pessimistic;
`c_low(n0)=0.667(1−30·n0^{-1/3})`, `c_high(n0)=0.667(1+30·n0^{-1/3})`):

```
c_low'(n0)  = c_low(n0) · min_x [ (1−ε_t/U) / (1 + B(x)·c_high(n0)/√n0) ]
c_high'(n0) = c_high(n0) · max_x [ 1.05·B(x)/V(x) ]  +  ε_M·√n0 / V(0+)
            ≈ c_high(n0) · 6.20  +  ~0
```

Numbers (`B·c_high/√n0` worst at `x=20, B=72`):

| n0 | c_low | c_high | lower factor `1/(1+B c_high/√n0)` | c_low' | c_high' |
|----|-------|--------|-----------------------------------|--------|---------|
| 1e6 (C_ψ'=30) | 0.47 | 0.87 | 0.94 | ~0.44 | ~5.4 |
| 1e7 (C_ψ'=30) | 0.57 | 0.76 | 0.98 | ~0.56 | ~4.7 |
| 1e6 (C_ψ'=10) | 0.60 | 0.73 | 0.95 | ~0.57 | ~4.5 |
| VERIFIED `n≤3e5` | 0.667 | 0.668 | 0.87 (at n=1e5) | ~0.58 | ~4.1 |

**Result (for `x ∈ (0,20]`, `n ≥ n0`):**

```
LOWER:  u_n(x) ≥ ~0.44 · V_desc(x) · n^{-1/2}   (n0=1e6, C_ψ'=30, modulo Lemma S §E.1)
UPPER:  u_n(x) ≤ ~5.4 · V_desc(x) · n^{-1/2}
```

i.e. a ~12× spread — four orders of magnitude inside the certificate's
`~10³` slack.  (On the VERIFIED range `n≤3e5` the constants are tighter:
`~0.58 / ~4.1`.)  And `x=0` is Part A: `c_low·n^{-1/2} ≤ q_n ≤ c_high·n^{-1/2}` —
consistent since `V_desc(0)=1` and `u_n(0)=q_n` exactly.

**Small-`x` note.** For `x < ~0.3` the upper bound is loose (`B≥6` vs
`V≈1`): the true ratio `u_n/(V·q_n)→1` but our bound gives `~6`.  This costs
nothing for the certificate (`10³` slack).  Optional tightening: for
`x ≤ x_0` use `u_n(x) ≤ u_n(x_0)` plus `V(x) ≥ 1`, or `B(x)=2`–`3` with
`ε_M = P(D_B<x) = O(x^{B})`-type bounds — both routine, not needed.

**Extension to `x > 20`:** the per-`x` ratio `1.05·B(x)/V(x) → 1.05` and
`ε_tail → 0` (LD stronger for larger `x`), so larger `x` only *helps*; the
uniform `c_high'` stays `~6.2·c_high` (set by `x ≈ 0.18`, inside any
`X_edge ≥ 0.2`).  The real obstruction for large `x` is convergence:
`u_n ≈ q_n·U` needs `n ≫ x²` (`surv_ratio_probe.py`: deficit `~x²/n`).  For
the certificate's `X_edge = O(1)`–`20` and `n ≥ 10^6` we are comfortably
inside (`x²/n ≤ 4·10^{-4}`).

---

## D. Status summary

| step | status |
|---|---|
| Spitzer GF `Q=(1−z)^{-1/2}e^{h_0}φ`, `h_0=0.16793` | PROVED (routeA §1) |
| Induction `|e_j|≤Mj^{-1-δ}`, `δ=1/3`, `N_0≤3e5` for `A≤1.35` | PROVED |
| `|a_k|≤Ak^{-1/2}`, `A=0.567` (BE) / `0.4494` (empirical) | ARGUED (cite BE) / VERIFIED |
| Base `|e_j|≤0.3j^{-4/3}`, `j≤3e5`, `M=1` covers `N_0` | VERIFIED (0 violations) |
| `q_n = c·n^{-1/2}(1+O(n^{-1/3}))`, `c=0.6674` | PROVED rate; constants VERIFIED |
| Two-sided `q_n` anchor | VERIFIED `0.6674±1e-4` on `[1e4,3e5]`; PROVED rate `c(1±C_ψ'n^{-1/3})` all large `n` (C_ψ' bookkeeping GAP-minor) |
| Ladder pairs `(τ_i,H_i)` iid, `τ⊥̸H` within pair (corr −0.083) | PROVED (strong Markov) / VERIFIED |
| Exact identity (1) `u_n=Σ E[1{D_k<x,T_k≤n}q_{n−T_k}]` | PROVED |
| `E[M(x)]=U(x)=V_desc(x)` | PROVED |
| Lower bound (4) `u_n≥q_n(U−ε_t)/(1+Bq_n)` | PROVED |
| `ε_tail ≤ ~1.3e-5`, `ε_M ≤ ~3e-7` for `B(x)`, `x≤20` | VERIFIED (FFT convolution) |
| Upper reduction (5) `u_n≤P(T_{B'}>n)+P(M>B')` | PROVED |
| Lemma S `P(T_{B'}>n)≤1.05·B'·q_n` | ARGUED (EKM subexponential) + VERIFIED (ratio<1.00, `n=60000`, `B'≤100`) |
| MC confirmation `u_n=P(T_{M(x)}>n)`, both bounds | VERIFIED (`ladder_mc_verify.py`) |
| **Final (★)** `~0.44·V·n^{-1/2} ≤ u_n ≤ ~5.4·V·n^{-1/2}`, `x∈(0,20]`, `n≥1e6` | assembled; ~12× spread ≪ 10³ slack |

## E. Remaining gaps (all minor, quantified)

1. **Lemma S effective constant.** `C_sub=1.05` verified to `<2%` at
   `n=60000, B'≤100`; the general effective subexponential remainder is
   standard but unwritten.  Even `C_sub=2` changes `c_high'` to `~9` —
   immaterial.
2. **`C_ψ'` bookkeeping** for the `q_n` anchor: empirical `q_n√n` is flat to
   `1e-4`; the proved `O(n^{-1/3})` constant is `O(1–30)`.  At `n0=10^6` even
   `C_ψ'=30` gives `c_low/c_high = 0.47/0.87` — still fine; a finite
   computation of the §A.4 constants (or just citing `n0=10^7`) closes it.
3. **`x` slightly `>20` or `n` slightly `<1e5`:** constants degrade
   gracefully (`B·c_high/√n0` grows); state `n0` explicitly per `X_edge`.
4. **Deficit refinement (optional).** `Δ_n ≤ B·u_n` could be tightened toward
   `~U·u_n` using `M | survival ≈ U(x)` (needs the `τ–H` dependence at second
   order); would raise `c_low'` from `~0.44` toward `~0.6`.  Not needed.
