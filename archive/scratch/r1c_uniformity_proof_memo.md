# R1c-uniformity — the sigma_k vs rho killed-bridge lemma

**Status: RESOLVED — the lemma is trivially true; the two objects are the SAME
number (difference = 0), not merely `O(k^{-beta})`.**  Proof + exact/numerical
verification below.  Scripts: `scratch/uniformity_probe.py`,
`scratch/uniformity_probe2.py`, `scratch/uniformity_surv.py`,
`scratch/uniformity_surv2.py`.

---

## 0. Headline

For every record `(k,d)` and every gap `s` (`L = k-1-s`, `w0 = d-2`),

    Phi^{sigma_k}_{k,s}  =  Phi^{rho}_{k,s}   EXACTLY,

i.e. `|Phi^{sigma_k} - Phi^{rho}| = 0`.  This holds for *both* natural
readings of `Phi`:

* the **killed-bridge survival** `P_sigma(T_1..T_{L-1}>0 | T_L=T_end)`;
* the **twist ratio** `Phi_{k,s} = D(L,w0)/C(L,w0)` that the certificate
  actually assembles (`char_real/imag` in the scan CSV).

Consequently Route B's `|Phi_{k,s} - L_s| = O(k^{-gamma})` applies **verbatim
to the certificate's `Phi_{k,s}`** — there is no uniformity gap to close.
The "linchpin" is an exact identity (Lemma BC + equiprobability of pinned
paths), not a convergence estimate.

---

## 1. The proof (three lines)

Write the bridge conditioning in the `w`-coordinate (`w_n` = # up-steps,
`w_L = w0` pinned).  For **any** product step law `P_sigma` with up-prob
`sigma`:

    P_sigma(positive, w_L=w0) = C_pos(L,w0) * sigma^{w0} (1-sigma)^{L-w0}
    P_sigma(w_L = w0)         = binom(L,w0) * sigma^{w0} (1-sigma)^{L-w0}

because *every* path with `w0` up-steps has the **same** probability
`sigma^{w0}(1-sigma)^{L-w0}` regardless of order.  The `sigma`-factor cancels:

    P_sigma( T_1..T_{L-1}>0 | T_L=T_end )  =  C_pos(L,w0)/binom(L,w0)
                                              =:  Phi_bridge            (sigma-free)

The only `sigma`-dependence that could enter is the *set* `C_pos` of positive
paths.  For the `T`-walk `T_n = k w_n - n d` positivity is `w_n > n d/k`
(rational minw `floor(n d/k)+1`); for the `rho`-walk `V_t = u_t - t rho`
positivity is `u_t > t rho` (irrational minw `floor(t/alpha)+1`).  **Lemma BC**
(`floor(t/alpha) = floor(t d/k)` for `1 <= t <= k`) makes these sets
*identical* for `L-1 < k`, hence `C_pos` — and therefore `Phi_bridge` — is the
same for `sigma_k`, for `rho`, and for any `sigma` whatsoever.

The twist ratio inherits the same freedom: `D(L,w0) = sum_{pos paths} prod_t
a(H_t)` with `H_t = w_t alpha - t` a **path-fixed** function (true `alpha`, no
walk interpretation), and `E_L^{sigma}[F] = D/C` for the same
equiprobability reason.  So `Phi = D/C` is one fixed number.

---

## 2. Numerical verification (exact + float DP)

`uniformity_probe.py` — exact integer `C(L,w0)` (`Fraction` for `C/binom`)
plus independent weighted walk-DP `P_sigma(positive | w_L=w0)`:

| record (k,d) | s | `Cirr`=`Crat`? | `Phi_bridge` | `walk@sigma_k` | `walk@rho` |
|---|---|---|---|---|---|
| (27,17)   | 3 | yes (51033)   | 1.0408228e-01 | 1.040823e-01 | 1.040823e-01 |
| (149,94)  | 3 | yes | 1.7035562e-02 | 1.703556e-02 | 1.703556e-02 |
| (233,147) | 3 | yes | 1.0807845e-02 | 1.080784e-02 | 1.080784e-02 |
| (485,306) | 3 | yes | 5.1546569e-03 | 5.154657e-03 | 5.154657e-03 |

(Lemma BC re-verified: `Cirr = Crat` at every record; the weighted DP at
`sigma_k` and at `rho` both reproduce `C/binom` — the residual ~1e-7 is DP
float noise, not a difference.)

`uniformity_probe2.py` — twist ratio `D/C` reproduces the **scan
`char_real/imag` to ~8 digits** at `(k,s) = (149,233,317,401,485) x {3,5}`,
confirming `Phi_{k,s}` is the fixed combinatorial number (no `sigma`).

Endpoint check (`x_L = w0 - L rho` vs ideal `x_s = rho(s+1)-2`):
`x_L - x_s = -rho*delta_k -> 0` at rate `O(1/k)`; at `k=301994` they agree to
4 decimals.  `x_L` is the *reachable* rho-walk endpoint (`u_L = w0`); the ideal
`x_s` is unreachable for the rho-walk (see §4).

---

## 3. Where the sigma-dependence actually lives (the real uniformity content)

The lemma is trivial **because the bridge conditioning pins the up-count**.
Every *unconditioned* object DOES depend on `sigma`; these are Route A's
internal ingredients (R1c memo route 2.2), measured here:

| object | sigma-dependence | measured rate |
|---|---|---|
| `P_sigma(positive, w_L=w0)` unconditioned pinned prob | `= C * sigma^{w0}(1-sigma)^{L-w0}` | `W = sigk/rho path-weight ratio -> 1` **faster than 1/k** (`k*logW -> 0`; endpoint `w0/L ~ sigma_k ~ rho` is near the weight maximizer) |
| survival `P_x^sigma(tau>n)`, `n ~ k` | genuine | fitted `|P^{sigma_k}-P^{rho}| ~ k^{-1.11}` and `~ |sigma_k-rho|^{0.69}` (log-log, x=1, k=149..5755) — i.e. `O(k^{-1})` empirically, `O(|ds|^{1/2})` worst-case per R2 Holder — **beta >= 1/2 > 1/8 either way** |
| generic pinned killed LLT `P_sigma(S_n=y, tau>n)` | genuine | uniform via Berry-Esseen `O(k^{-1/2})` on binomial tails `P(Bin(j,sigma)>j sigma)` (R1c §2.2) |
| one-sided `P(T_j>0) = P(Bin(j,sigma)>j sigma)` | genuine | `-> 1/2` at `1/sqrt(j)` Berry-Esseen, uniform in `sigma` |

None of these is the lemma — they are the *proof tools* Route A uses to
establish its own `O(1/k)` bridge->meander rate with effective constants.

---

## 4. The one subtlety (endpoint reachability) — resolved, not an obstruction

The rho-walk `V_t = u_t - t rho` lives on the rotating coset `Z - t rho`.
The *ideal* endpoint clearance `x_s = rho(s+1)-2` is **unreachable**: it would
require `u_L = rho k - 2`, irrational, not an integer.  So `Phi^{rho}` cannot
be defined as a bridge probability at `x_s`.  Route B instead uses the
*reachable* endpoint `x_L = w0 - L rho = x_s - rho delta_k` (`u_L = w0`),
which gives `C_irr/binom` — **identical** to the sigma_k-walk's `C_rat/binom`.
This is exactly why the certificate picks record endpoints `w0 = d-2`: they
are simultaneously reachable for *both* walks.  No obstruction.

---

## 5. Consequence for C8

* Route B proves `|Phi_{k,s} - L_s| = O(k^{-gamma})`, `gamma < 1/8`
  (Grama–Xiao) — and since `Phi_{k,s}^{sigma_k} = Phi_{k,s}^{rho}` *exactly*,
  this bound is **already a bound on the certificate's `Phi_{k,s}`**.  The
  rate lemma `|A(k)-A_inf| = O(k^{-gamma})` follows with **no uniformity
  loss**; C8 is unconditional at `gamma < 1/8` (as `CONDITIONAL_CERTIFICATE`
  status note already records).
* For Route A's *effective* constant: the needed uniformity is (i) the
  sigma-free bridge identity above (free), (ii) uniform killed-LLT /
  survival asymptotics over `sigma_k -> rho` — classical, explicit-binomial
  (R1c §2.2), and (iii) meander-limit slope continuity `|L_s^{sigma_k} -
  L_s^{rho}|`, which is R2's topic (`O(|sigma_k-rho|^{1/2}) = O(k^{-1/2})`,
  measured closer to `O(1/k)`).  All `>> 1/8`.

## 6. Bottom line

`|Phi^{sigma_k}_{k,s} - Phi^{rho}_{k,s}| = 0` identically — the requested
`O(k^{-beta})`, `beta > 1/8`, holds with infinite room.  The lemma to prove
is not a convergence estimate but the **exact sigma-independence of the
pinned bridge**, which is Lemma BC + the equiprobability of fixed-endpoint
paths.  If a formulation ever *does* produce a nonzero `Phi^{sigma_k} -
Phi^{rho}`, it must be comparing a sigma-dependent unconditioned object
(survival / pinned LLT / meander), for which the measured rates are
`O(k^{-1})`–`O(k^{-1/2})` — still comfortably `> 1/8`.
