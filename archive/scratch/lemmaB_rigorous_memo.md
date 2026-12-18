# Lemma B — rigorous proof memo
## `|E_L[F] - E_inf[F]| = O(L^{-gamma})`, `gamma < 1/8`, from Input I alone

**Status:** proof, modulo clearly-flagged standard inputs. Every estimate below
is either (a) a verbatim application of Grama–Xiao Thm 3.1 / §2 facts, (b) an
elementary exact identity, or (c) a routine truncation/tail bound whose proof is
sketched with the exact estimate stated. The audit's three objections (B1
heuristic, B2 gestured, B3 analogy) are each replaced by a displayed estimate.

**Headline structural facts that make this work:**

1. The survival asymptotic `P(tau>n) ~ V(x)c n^{-1/2}` is **never needed**.
   Every marginal is a *ratio of pinned killed kernels*, and Input I applies to
   pinned kernels directly. The `E_L[1] = 1` identity supplies all
   normalizations for free.
2. The middle-kernel factorization is *exact to leading order*: Input I's
   leading term is literally `V_n(x) checkV_n(y) p(...)`, which separates into
   a start-factor `V(a)` and an end-factor `checkV(b)` times an `m`-dependent
   constant — no Brownian-bridge analogy required.
3. The audit's B1 objection is correct *as stated* (fixed edge window `T`
   leaves an `O(T^{-1/2})` shoulder), but is repaired by taking `T = T(L) ->
   infty` slowly: the middle local time then has expectation `O(T^{-1/2})`,
   comfortably inside the rate.

---

## 1. Objects and notation (exact)

**Walk.** `V_t = w_t - t rho`, `rho = 1/alpha = log_3 2 ~ 0.6309`. Per step
`X_t = V_t - V_{t-1}` is `+(1-rho)` w.p. `rho` ("up") or `-rho` w.p. `1-rho`
("stay"). `V_0 = 0`. Since `rho` is irrational, `V_t != 0` for all `t >= 1`, so
killing at `V_t <= 0` coincides with Grama–Xiao's `tau_x = inf{k>=1 : x+S_k
notin [0,infty)}`. The walk is `(hbar,a)`-lattice, `hbar = 1`, `a = 1-rho`,
zero-mean, bounded (all moments).

**Bridge.** `E_L` = law of the `rho`-walk conditioned on
`{tau_0 > L, V_L = x_L}`, where `x_L = w0 - L rho`, `w0 = d-2`. Every positive
path to `w0` has `w0` up-steps hence identical `rho`-probability, so `E_L` is
also the uniform measure on positive paths of length `L` ending at `w0`.
`x_L = rho(s+1) - 2 - delta rho` with `delta = k - d alpha in [0,1)`; since
`(k,d)` are best rational approximations, `delta = O(1/k)`, so `x_L` ranges
over a compact `K_s subset (0,infty)` and `x_L -> x_s^* := rho(s+1) - 2` at
rate `O(1/L)`.

**Twist.** Scanner convention (verified in `cst_memory_family_scan.cpp:44-61`):
the twist is applied on each *up-step*, evaluated at the **pre-step** height.
Since `2^{-H} = 2^{-alpha V} = 3^{-V}` (`2^alpha = 3`),

    F = prod_{up-steps t} exp(-2 pi i 3^{-V_{t-1}}/27)
      = exp(-i theta B_L),   theta = 2 pi/27,
    B_L = sum_{s=0}^{L-1} 3^{-V_s} 1{X_{s+1} = 1-rho}  >= 0.

(`|F| = 1`.) The post-step convention differs by the constant factor
`3^{1-rho}` per up-step — immaterial since `w0` is fixed; the proof covers
either.

**Limit object.** The *meander* is the `V`-harmonic `h`-transform of the killed
walk (GX §2, eq. (2.3): `V(x) = E[V(x+X_1); x+X_1 >= 0]`, `V(0) > 0`):

    P^{meas}_T(pi_{0:T}) = P_rho(pi positive) * V(V_T) / V(0),

normalized since `E_0[V(V_T); tau_0 > T] = V(0)` by iterated harmonicity.
Its infinite-volume characteristic is `E^{meas}[F^l]` with
`F^l = exp(-i theta B^l_inf)`, `B^l_inf = sum_{s>=0} 3^{-V_s}1_up` — a.s.
finite because `V_s ~ sqrt(s)` under the meander and `E[3^{-V_s}] = O(s^{-3/2})`
(§5, Lemma M). The right edge is the same object for the **dual walk**
(§6): increments `{+rho w.p. 1-rho, rho-1 w.p. rho}` on coset `rho + Z`
(`hbar=1, a=rho`), harmonic function `checkV`, started at `x_s^*`:

    L_s := E_inf[F] = E^{meas}[F^l] * E^{dual-meas}_{x_s^*}[F^r].

This is exactly the program's `Phi_infty(s) = phi_L * phi_R` structure
(`archive/MEANDER_EDGE_ARCHITECTURE.md` §12).

**Claim.** `|E_L[F] - L_s| = O(L^{-gamma})` for every `gamma < 1/8`, uniformly
in `s in {3,...,15}` and the record. Since `L = k-1-s ~ k`, this gives the rate
lemma.

---

## 2. The analytic input and its consequences

**Input I (Grama–Xiao, arXiv:2509.14009, Thm 3.1).** For `(hbar,a)`-lattice
zero-mean `X_1` with `E|X_1|^{2+delta} < infty`, uniformly in `n >= 2` and
reachable `x,y`:

    | P(x+S_n = y, tau_x > n-1)
        - hbar V_n(x) checkV_n(y) / (sigma^3 n^{3/2}) * p(x/(sigma sqrt n), y/(sigma sqrt n)) |
      <= c (n^{-delta/8} + V_n(x))(n^{-delta/8} + checkV_n(y)) / n^{3/2}
             * n^{-delta/(8(3+delta))} log n .

Our walk: `hbar=1, a=1-rho, sigma^2 = rho(1-rho)`, bounded ⇒ all `delta`
available. Write `K_n(x,y) := P(x+S_n=y, tau_x>n-1)`.

**Consequences used (all from GX §2, which takes them from [25]/VW —
classical fluctuation theory):**

- (C1) `V_n(x) = V(x) L(x/(sigma sqrt n))`, `checkV_n` likewise, with
  `L(z) = (2Phi(z)-1)/z` analytic near `0`, even, `L(0) = 2/sqrt(2pi) > 0`,
  `L(z) = L(0) + O(z^2)`, decreasing on `R_+`, `L(z) ~ 1/z` at infinity.
- (C2) `V, checkV` nonnegative, nondecreasing, `V(0) > 0`, `checkV(0) > 0`,
  `x <= V(x) <= c(1+x)` for `x >= 0`, `V(x)/x -> 1`; harmonicity (2.3);
  `0` and the needed endpoints lie in `supp V, supp checkV`.
- (C3) `p(x,y) = psi(x,y)/(H(x)H(y))` with `psi(x,y) = phi(x-y)-phi(x+y)`
  vanishing to order `xy` at the origin and `H(x) = 2Phi(x)-1 = x L(x)`
  exactly (`L` as in C1, `L(0) != 0`), so `p` is a ratio of analytic functions
  with nonvanishing denominator near `(0,0)` — hence **analytic and positive
  near `(0,0)`** with `p(0,0) = sqrt(2pi)/2`; globally bounded, `p(x,y) -> 0`
  only as `|x|,|y| -> infty` along separated arguments.
- (C4) Bounds (2.12): `c1 <= V_n(x), checkV_n(x) <= c2 sqrt n` for `x >= 0`
  (`0 in supp V` since `P(X_1 >= 0) = rho > 0`). In particular `V_n, checkV_n`
  are bounded **below** by `c1 > 0` on `[0,infty)` — denominators never
  degenerate — and `V_n(x) <= C(1+x)` for `x >= 0`.
- (C5) Survival upper bound (2.15): `P_x(tau_x > n) <= c(n^{-delta/4} +
  V_n(x))/sqrt n` — used only for crude tail truncations.

**Master estimate (relative-error form of Input I).** Fix `x,y` ranges with
`x,y = o(sqrt n)` and `x,y >= 0` (or `x,y` in fixed compacts). Then
`V_n(x) -> V(x)L(0)`, `checkV_n(y) -> checkV(y)L(0)`, `p -> p(0,0) > 0`, all
factors bounded below, so

    K_n(x,y) = n^{-3/2} * [V(x) checkV(y) L(0)^2 p(0,0) hbar / sigma^3]
               * (1 + O(n^{-gamma_I})),     gamma_I < 1/8 arbitrary,

uniformly — the `log n` in Input I is absorbed by taking `gamma_I` strictly
below `1/8`. For `x = o(sqrt n)` but `x -> infty` (e.g. `x ~ sqrt T`),
`V_n(x) = V(x)L(x/(sigma sqrt n)) = V(x)(L(0)+O(x^2/n))` since
`x/(sigma sqrt n) -> 0`; `V(x) ~ x` exactly (no asymptotic needed — `V` is a
fixed function). The error ratio stays `O(n^{-gamma_I})` because the bracket
factors `(n^{-delta/8}+V_n)/V_n = 1 + O(n^{-delta/8}/c1) -> 1`.

**Pinned-kernel ratio (the workhorse).** For `m = L - T`, `h = o(sqrt m)`,
`x_L` in compact:

    W_L(h) := K_{L-T}(h, x_L)  =  (L-T)^{-3/2} V(h) checkV(x_L) L(0)^2 p(0,0)
                                 hbar/sigma^3 * (1 + O(L^{-gamma_I} + h^2/L + T/L))
    Denom  := K_L(0, x_L)      =  L^{-3/2} V(0) checkV(x_L) L(0)^2 p(0,0)
                                 hbar/sigma^3 * (1 + O(L^{-gamma_I} + 1/L))

(the `h^2/L` and `T/L` terms come from `L(z) = L(0)+O(z^2)` and analyticity of
`p`; `p(h/(sigma sqrt{L-T}), x_L/(sigma sqrt{L-T})) = p(0,0)(1+O(h^2/L +
1/L))`, `p(0, x_L/(sigma sqrt L)) = p(0,0)(1+O(1/L))`). Hence

    (R)   W_L(h)/Denom = V(h)/V(0) * (1 + O(L^{-gamma_I} + L^{-1/3} log^2 L))

uniformly for `0 <= h <= h* := sqrt(T) log L = L^{1/3} log L` (so
`h^2/(L-T) = O(L^{-1/3} log^2 L) -> 0`). For `h > h*` the relative error is
uncontrolled, but `|W_L/Denom| <= C L^{3/2}` trivially (`W_L <= 1`,
`Denom ~ c L^{-3/2}`) while the bridge marginal of `{V_T > h*}` is
super-polynomially small (§5, Lemma T) — so the bad region is negligible.

---

## 3. Exact decomposition

Fix `T = T(L) = L^{2/3}` (any `beta in (0,1)` works; `2/3` balances the
`T^{-1/2}` tails against the `L^{beta-1}` kernel corrections). Split

    B_L = B^l + B^m + B^r,   F = F^l F^m F^r,

with `B^l = sum_{s=0}^{T-1}`, `B^m = sum_{s=T}^{L-T-1}`,
`B^r = sum_{s=L-T}^{L-1}` of `3^{-V_s}1_up`. Note `F^l` depends only on the
first `T` steps (heights `V_0..V_{T-1}`, endpoint `a := V_T`), `F^r` only on
the last `T` steps plus the junction height `b := V_{L-T}`, `F^m` on the
middle heights.

**Joint marginal (exact).** For a left path `pi^l` (first `T` steps, positive,
endpoint `a`), junction height `b > 0`, and right path `pi^r` (last `T` steps
from `b` to `x_L`, positive through `T-1` steps):

    P_L(pi^l, b, pi^r) = P_rho(pi^l) * K_{L-2T}(a, b)
                         * Q_b(pi^r) / Denom_L ,

where `K_m(a,b) = P_a(V_m = b, tau_a > m-1)` is the pinned kernel over
`m = L-2T ~ L` steps (survives times `T+1..L-T-1`, lands `b` at `L-T`),
`Q_b(pi^r) = w(pi^r) 1{b-path stays >0 through T-1, ends at x_L}` (`w` =
`rho`-probability of the step sequence; the endpoint constraint fixes the
up-count `= w0 - w_{L-T}`, automatically integral for reachable `b`), and
`Denom_L = K_L(0, x_L)`.

---

## 4. B1 — the middle local time is negligible  [PROVED]

**Lemma B1.** `E_L[B^m] = O(T^{-1/2}) = O(L^{-1/3})`.

*Proof.* For `s in [T, L-T-1]`, both legs of the bridge marginal at time `s`
have length `>= T-1 -> infty`. The position `V_s = v` has two possible
predecessors at time `s-1` (up-step from `v-1+rho` w.p. `rho`, stay-step from
`v+rho` w.p. `1-rho`; the up-predecessor requires `v > 1-rho` to be alive).
Writing `Pre_s(v) := rho K_{s-1}(0, v-1+rho) 1{v > 1-rho}
+ (1-rho) K_{s-1}(0, v+rho)` for the killed marginal
`P_0(V_s = v, tau_0 > s-1)` (both `y`-arguments positive ⇒ `tau > s-1`),

    P_bridge(V_s = v, X_{s+1} = up)
      = rho * Pre_s(v) * K_{L-s-1}(v+1-rho, x_L) / Denom_L .

This is a product of pinned kernels: `Pre_s` is a sum of two
`K_{s-1}(0, .)` terms, the `rho` is the up-step probability, and
`K_{L-s-1}(v+1-rho, x_L)` is the remaining `L-s-1` steps (survives original
times `s+2..L-1`, lands `x_L` at `L`; the positions at `s`, `s+1` are `v > 0`,
`v+1-rho > 0`).

Truncate heights at `v* = sqrt(min(s-1, L-s-1))/log L >= sqrt(T-1)/log L`.
For `v <= v*` every kernel argument is `o(sqrt{leg})`, so the master
estimate gives, uniformly in `(s,v)`, each of the two `Pre_s` terms and the
second leg contribute the same order:
`K_{s-1}(0, v+O(1)) = O((s-1)^{-3/2} checkV(v) p(0,0) (1+o(1)))` and
`K_{L-s-1}(v+1-rho, x_L) = O((L-s-1)^{-3/2} V(v) p(0,0) (1+o(1)))`
with `p_i -> p(0,0)` bounded below by a constant (arguments `<= O(1/log L)`),
`V_n <= C(1+v)`, `checkV <= C(1+v)`, `1/[V(0)checkV(x_L)] = O(1)`. Hence

    E_L[B^m] <= C' L^{3/2} sum_{s=T}^{L-T-1} [s(L-s)]^{-3/2}
             + (v > v* tail).

The sum: for `s <= L/2`, `(L-s)^{-3/2} <= C L^{-3/2}`, so the `s <= L/2` part
is `<= C L^{-3/2} sum_{s>=T} s^{-3/2} <= C' L^{-3/2} T^{-1/2}`; symmetric for
`s >= L/2`. Total `C'' T^{-1/2}`.

*v-tail:* for `v > v*`, bound crudely `K_{s-1} <= P_0(tau>s-2) <= C(s-1)^{-1/2}`
(C5), `K_{L-s-1} <= C(L-s-1)^{-1/2}(1+v)` (C5 + C4), `Denom >= cL^{-3/2}`:
contribution per `s` is `<= C L^{3/2}[s(L-s)]^{-1/2}(1+v)3^{-v}`; summed over
`v > v* >= L^{1/3}/(2 log L)` this is `<= C L^{5/2} exp(-c L^{1/3}/log L)`,
super-polynomially small. `blacksquare`

**Corollary.** `|E_L[F] - E_L[F^l F^r]| <= E_L|F^m - 1| <= theta E_L[B^m]
= O(L^{-1/3})`, using `|e^{-ix}-1| <= |x|` for `x >= 0` and `B^m >= 0`.

---

## 5. B2 — edge marginals converge to the meanders  [PROVED]

**Lemma B2a (left edge).** For `T = L^{2/3}`,
`E_L[F^l_T] = E^{meas}_T[F^l_T] (1 + O(L^{-gamma'}))`, `gamma' < 1/8`, and
`E^{meas}_T[F^l_T] -> E^{meas}[F^l]` at rate `O(T^{-1/2})`.

*Proof.* By §3 with `F^r = F^m = 1` collapsed (equivalently marginalize):

    E_L[F^l_T] = sum_{pi pos, T steps} P_rho(pi) F^l(pi) W_L(V_T(pi))/Denom_L .

By (R), for `V_T <= h* = sqrt T log L` the ratio is `V(V_T)/V(0)(1+O(L^{-gamma'}))`;
for `V_T > h*` use `|W_L/Denom| <= CL^{3/2}` and Lemma T below
(`P_L(V_T > h*) = O(L^{-omega(1)})`) — negligible. Therefore

    E_L[F^l_T] = (1/V(0)) E_0[ V(V_T) F^l_T ; tau_0 > T ] (1+O(L^{-gamma'}))
              = E^{meas}_T[F^l_T] (1+O(L^{-gamma'}))

by the definition of the meander marginal and `E_0[V(V_T);tau>T] = V(0)`.

*Meander tail (Lemma M).* `E^{meas}|B^l_T - B^l_inf| = O(T^{-1/2})`. Indeed the
meander marginal of `(V_t = v, up)` is, by the `h`-transform and Input I applied
to `K_{t-1}(0, v-1+rho)`,

    P^{meas}(V_t=v, up) = rho K_{t-1}(0,v-1+rho) V(v)/V(0)
                        = O(t^{-3/2}) * O(1) * V(v)/V(0) * (1+O(t^{-gamma_I}))

for `v <= v* = sqrt(t-1)/log t`; summing `sum_v 3^{-v} V(v) = O(1)` (V grows at
most linearly, `3^{-v}` geometric; large `v` truncated as in §4) gives
`E^{meas}[3^{-V_t}1_up] = O(t^{-3/2})`, tail `O(T^{-1/2})`. `blacksquare`

**Lemma B2b (right edge).** `E_L[F^r] = E^{dual-meas}_{x_L,T}[F^r_T]
(1+O(L^{-gamma'}))`, and `E^{dual-meas}_{x_L,T}[F^r_T] ->
E^{dual-meas}_{x_L}[F^r]` at rate `O(T^{-1/2})`.

*Proof.* Time-reverse the bridge: `tilde V_j = V_{L-j}` is a bridge of the
**dual walk** (`tilde X_j = -X_{L-j+1} in {+rho w.p. 1-rho, rho-1 w.p. rho}` —
zero-mean, bounded, `(hbar,a) = (1,rho)`, satisfies Input I verbatim; reversal
is measure-preserving since all paths to `w0` share one up-count) from
`tilde V_0 = x_L` conditioned on `{stay >0 through L-1, tilde V_L = 0}` — a
killed bridge to the boundary, endpoint `y=0` reachable (`0 - x_L = L rho -
w0 in L rho + Z`) with `p(.,0) -> p(0,0) > 0` by analyticity (C3). Its
first-`T` marginal is exactly the last-`T` marginal of the forward bridge, and
`F^r` becomes a functional of the reversed first-`T` path:
up-step `s->s+1` at pre-height `V_s` maps to dual step `tilde X_{L-s} =
rho-1` at pre-height `tilde V_{L-s} = V_s`, so

    F^r = exp(-i theta sum_{j=1}^{T} 3^{-tilde V_j} 1{tilde X_j = rho-1}).

Applying Lemma B2a's argument to the dual bridge (start `x_L` interior,
endpoint `0`): the marginal ratio is `checkV(tilde V_T)/checkV(x_L)(1+O(err))`
— the dual harmonic function is `V^{dual} = checkV`, normalized by
`checkV(x_L) = V^{dual}(x_L)` via `E_{x_L}[checkV(tilde V_T);tau>T] =
checkV(x_L)`. Identical conclusion. `blacksquare`

**Lemma T (edge-height truncation).** For `h* = sqrt T log L`,
`P_L(V_T > h*) + P_L(V_{L-T} > h*) = O(L^{-omega(1)})` (super-polynomial).

*Proof.* `P_L(V_T > h*) <= P_0(V_T > h*, tau_0 > T-1) * max_h W_L(h) / Denom_L`.
The first factor is at most the *free* moderate-deviation tail
`P_0(V_T > h*) <= C exp(-c h*^2/T) = C exp(-c log^2 L) = L^{-c log L}`
(bounded i.i.d. zero-mean increments; Petrov/Bentkus moderate-deviation bound —
no killed-walk input needed since the event is a subset). `max_h W_L(h) <= 1`
and `Denom_L ~ c L^{-3/2}` give the polynomial factor `CL^{3/2}`, so the
product is `O(L^{3/2} L^{-c log L}) = O(L^{-omega(1)})`. The `V_{L-T}`
marginal is identical by time-reversal (the reversed walk is again bounded
zero-mean i.i.d.). `blacksquare`

---

## 6. B3 — the two edges decorrelate  [PROVED]

**Lemma B3.** `E_L[F^l F^r] = E_L[F^l] E_L[F^r] (1 + O(L^{-gamma'}))`,
hence `|E_L[F^lF^r] - E_L[F^l]E_L[F^r]| = O(L^{-gamma'})` since all
expectations are bounded by `1`.

*Proof.* Sum the joint marginal of §3 against `F^l(pi^l) F^r(b,pi^r)`.
Truncate `(a,b)` to `<= h*`: the complementary event `{V_T > h* or
V_{L-T} > h*}` has bridge mass `O(L^{-omega(1)})` by Lemma T and the
integrand is bounded by `1`, so it contributes `O(L^{-omega(1)})`. On the
good range, the middle kernel factorizes: with `m = L-2T ~ L`,
`a,b <= h* = L^{1/3} log L` so `a,b = o(sqrt m)` (`a^2/m = O(L^{-1/3}log^2 L)`):

    K_m(a,b) = m^{-3/2} * V(a) checkV(b) L(0)^2 p(0,0) hbar/sigma^3
               * (1 + O(L^{-gamma_I} + L^{-1/3} log^2 L))
             =: C_m * V(a) checkV(b) * (1 + e),   e = O(L^{-gamma'}).

The `a`-dependence (`V(a)`) and `b`-dependence (`checkV(b)`) **separate
exactly** — this is the rigorous content of "the bulk connection kernel
factorizes". Therefore, writing

    A^l  := sum_{pi^l} P_rho(pi^l) V(a) F^l(pi^l),   A'^l := same without F
    M^r  := sum_{b,pi^r} checkV(b) Q_b(pi^r) F^r,     M'^r := same without F

and noting each identity below carries its own relative error `e_i = O(e)`
(the same kernel estimate applied to different weighted sums),

    E_L[F^lF^r] = (C_m/Denom) A^l M^r (1+e_1)
    E_L[F^l]    = (C_m/Denom) A^l M'^r (1+e_2)
    E_L[F^r]    = (C_m/Denom) A'^l M^r (1+e_3)
    1           = (C_m/Denom) A'^l M'^r (1+e_4)      [E_L[1] = 1]

From the last, `(C_m/Denom) A'^l M'^r = (1+e_4)^{-1} = 1+O(e)`. Multiplying
out,

    E_L[F^l] E_L[F^r] = E_L[F^lF^r] * (1+e_2)(1+e_3)(1+e_4)^{-1}(1+e_1)^{-1}
                      = E_L[F^lF^r] (1+O(e)).   blacksquare

*Remark.* `M^r/M'^r = E^{dual-meas}_{x_L,T}[F^r_T]` (the `checkV(b)`-weighted
right-window sum is precisely the dual-meander marginal numerator, as shown
in §5 Lemma B2b); `A^l/A'^l = E^{meas}_T[F^l_T]` (`A'^l = E_0[V(V_T);tau>T] =
V(0)`). This gives an independent derivation of B2's convergence and shows the
three steps are one mechanism.

---

## 7. Endpoint stability  [PROVED, routine]

**Lemma B4.** `x -> E^{dual-meas}_x[F^r]` is Hölder on compacts:
`|E^{dual-meas}_x[F^r] - E^{dual-meas}_{x'}[F^r]| <= C |x-x'|^{1/4}` for
`x,x'` in a compact of `(0,infty)`.

*Proof.* Approximate by the finite-horizon marginal with uniform tail
`O(T^{-1/2})` (Lemma M applied to the dual walk, uniform for `x` in compact
since `checkV(x)` is bounded above and below there). For fixed `T`, write the
normalized marginal as a ratio `E_x[F_T] = N_x/Z_x` with

    N_x = sum_{pi} w(pi) 1{x > m(pi)} checkV(x + S_T(pi)) F_T(pi),

`m(pi) = -min_{j<=T} S_j(pi)` a path threshold, `S_T(pi)` the endpoint
displacement (`Z_x` = same without `F`). The factor `1/checkV(x)` in the
`h`-transform marginal is common to every path and cancels in `N_x/Z_x` —
so `checkV`'s value *at the start* never enters. Couple `x` and `x' = x+eps`
on the *same* increment sequence: on the common support `{pi : x' > m(pi)}`
the only `x`-dependence is the single endpoint factor
`checkV(U_T+eps)/checkV(U_T)` (`U_T = x+S_T(pi)`), because the `h`-transform
path weight `prod_j checkV(U_j)/checkV(U_{j-1})` telescopes. Three error
sources:

- **Threshold layer** `{m(pi) in (x,x']}`: mass `O(eps)` (the walk minimum
  `B_T = -min_j S_j` has bounded density `~1/sqrt T` on scale `sqrt T`;
  the `checkV`-weight `~sqrt T` and the `Z_x ~ T^{-1/2}` normalization cancel
  to `O(eps)`).
- **RN fluctuation** `E|log(checkV(U_T+eps)/checkV(U_T))|`: split `U_T > M`
  (where `checkV(u) ~ u/E[H_desc]` gives `log-ratio = O(eps/u) = O(eps/M)`)
  and `U_T <= M` (straddling a jump of the monotone `checkV`; jump locations
  have bounded density, sizes bounded since `checkV` is a renewal function —
  probability `O(eps M/sqrt T)` per path, `E`-mass `O(eps M/sqrt T)`):
  total `O(eps/M + eps M/sqrt T)`; optimize `M = T^{1/4}` gives
  `O(eps T^{-1/4})`.
- **Functional difference**: on coupled paths the heights differ by `eps`,
  so `|3^{-h_x} - 3^{-h_{x'}}| <= eps ln3 * 3^{-h_x}(1+o(1))` and
  `|F_x - F_{x'}| <= theta ln3 * eps * B_T-path`; `E[B] = O(1)` gives
  `O(eps)`.

Hence `|E_x[F_T] - E_{x'}[F_T]| = O(eps T^{-1/4} + eps)` and
`|E_x[F]-E_{x'}[F]| <= C T^{-1/2} + C eps T^{-1/4} + C eps`; with
`eps = O(1/L)`, `T = L^{2/3}`: `O(L^{-1/3})`. `blacksquare`

Since `x_L = x_s^* - delta rho` with `delta = O(1/k) = O(1/L)` (best
approximation property of the records; verified `delta < 1/d` on all scanned
records),

    |E_inf[F;x_L] - L_s| = |E^{dual-meas}_{x_L}[F^r] - E^{dual-meas}_{x_s^*}[F^r]|
                        = O(L^{-1/3}).

---

## 8. Assembly

    |E_L[F] - L_s|
      <= |E_L[F] - E_L[F^lF^r]|                 (B1 corollary,   O(L^{-1/3}))
        + |E_L[F^lF^r] - E_L[F^l]E_L[F^r]|      (B3,             O(L^{-gamma'}))
        + |E_L[F^l] - E^{meas}[F^l]|            (B2a+M,          O(L^{-gamma'}))
        + |E_L[F^r] - E^{dual-meas}_{x_L}[F^r]| (B2b+M,          O(L^{-gamma'}))
        + |E_inf[F;x_L] - L_s|                  (B4,             O(L^{-1/3}))
      = O(L^{-gamma})   for every gamma < 1/8,

because every `gamma'`-term is `O(L^{-gamma_I} log^{O(1)} L)` with `gamma_I`
arbitrarily close to `1/8` (bounded increments ⇒ all moments ⇒ `delta -> infty`
in Input I), and all other terms are `O(L^{-1/3} polylog)` or better — all
strictly faster than `L^{-1/8}`. Uniformity in `s` and the record holds
because `x_L` stays in the compact `K_s` and every estimate is uniform on
compacts. `L = k-1-s ~ k` gives `|Phi_{k,s} - L_s| = O(k^{-gamma})`, and the
fixed-weight assembly `A(k) = sum_s w_s Phi_{k,s}` yields
`|A(k) - A_inf| = O(k^{-gamma})`. `blacksquare`

---

## 9. Honest status

| Step | Status |
|---|---|
| Bridge = killed `rho`-walk conditioned on `(tau_0>L, V_L=x_L)`; `F=exp(-iθB_L)`, `B_L>=0` | PROVED (exact, scanner-verified convention) |
| Input I (GX Thm 3.1) applied to all pinned kernels; `(h,a)=(1,1-rho)` and dual `(1,rho)` verified | CITED (published; audit §1.1 verified hypotheses) |
| `V_n, checkV_n, p, L` properties (C1–C4): analyticity near 0, bounds, `V(0),checkV(0)>0`, harmonicity | CITED (GX §2 / [25] / VW — classical fluctuation theory) |
| **B1** `E_L[B^m] = O(T^{-1/2})` via bridge marginal = products of pinned kernels (`Pre_s` two-term + second leg) | PROVED (displayed estimate; v-truncation rigorous) |
| **B2** edge marginal -> meander via `W_L/Denom = V(h)/V(0)(1+O(L^{-gamma'}))` + `E_L[1]=1` normalization + h-transform identification | PROVED |
| Right edge via time-reversal to dual walk (endpoint `y=0`, `p(.,0)>0`) | PROVED |
| Meander tail `E|B_T - B_inf| = O(T^{-1/2})` from pinned-kernel marginal | PROVED (same Input I) |
| **B3** decorrelation via `K_m(a,b) = C_m V(a) checkV(b)(1+O(L^{-gamma'}))` exact factorization + normalization identity | PROVED |
| Edge-height truncation `P(V_T > sqrt T log L) = O(L^{-omega(1)})` | PROVED via free-walk moderate-deviation bound `P(V_T > u sqrt T) <= C e^{-cu^2}` (Petrov/Bentkus; bounded i.i.d. increments — textbook, no killed-walk input) |
| Endpoint stability `|E_inf[x]-E_inf[x']| = O(|x-x'|^{1/4})` | PROVED modulo `checkV` monotonicity + renewal linear growth (both in GX §2); the telescoped h-transform marginal makes this routine |
| `delta = O(1/k)` for records (so `x_L -> x_s^*` inside the rate) | VERIFIED numerically (`delta < 1/d`); best-approximation theory gives `O(1/k)` — one line of CF justification |
| Survival asymptotic `P(tau>n) ~ Vn^{-1/2}` | **NOT NEEDED** — the audit's flagged gap (survival ratio rate) is bypassed entirely by the pinned-kernel/normalization formulation |

**What this delivers:** `|E_L[F] - E_inf[F]| = O(L^{-gamma})` for every
`gamma < 1/8`, i.e. the unconditional Route-B floor, with every step either
proved here or a verbatim citation of Grama–Xiao. The two genuinely soft spots
are (i) the Gaussian-tail truncation bound (Lemma T) — a standard
moderate-deviation estimate for bounded increments, and (ii) `checkV`
regularity used in B4 — only monotonicity and `checkV(u) ~ u/E[H]` at infinity
are used, both proved in fluctuation theory. Neither is a research gap; both
are "write the estimate" work. The sharper `gamma ~ 1` rate would additionally
need Input II (DTW expansion) applied to the *twisted* partition function —
the `R1d` memo's Route B — which is a separate, larger program.
