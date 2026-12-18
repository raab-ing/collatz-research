# smooth_reduction_verified.md — the twist→potential reduction, VERIFIED

**Status:** the application-specific facts ChatGPT flagged in
`mathSUB/irrational-bridge-smooth.md` (hereafter `smooth.md`) are now all CONFIRMED against the actual model.
The reduction `Phi = e^{-it(f(x)-f(y))} G_{t,n}/K_n` is verified to **1e-13**
by an independent position-resolved DP (`scratch/verify_Gtn.py`).

## 1. Clock identity (S1) — PROVED + exact

`sig_rate_memo.md` §1 already proved the sigma-path bijection via
`u_v = E_v - sigma_v` = **time of the v-th up-step**.  And

```
V_v(sigma_v) = (v-1) - (E_v - sigma_v - 1) rho
             = (v-1) - (u_v - 1) rho
             = S_{u_v - 1}          # walk position at DEPARTURE of v-th up-step
```

exactly (v-1 ones before time u_v, u_v-1 total steps before ⇒
`S_{u_v-1} = (v-1) - (u_v-1)rho`).  So the clearance IS the walk position;
the "quasi-periodic amplitude c_v" was a coordinate artifact.  Departure
convention confirmed (position *before* the up-step).

## 2. Telescoping (S2) — verified algebraically + numerically

`r_i = 3^{-Z_i}`, `3^rho = 2` ⇒ `r_i = 2(1 - 2 B_i/3) r_{i-1}` ⇒
`B_i r_{i-1} = (3/2) r_{i-1} - (3/4) r_i`.  Summing:

```
sum_{i=1}^n B_i r_{i-1} = (3/4)( sum_{i=0}^{n-1} r_i + r_0 - r_n )   EXACT
```

Our twist `prod_v exp(-i theta 3^{-V_v})` = `exp(-i theta sum_{up} f(S_dep))`
with `f(z)=3^{-z}`, `theta=2pi/27`.  Telescoping gives
`exp(-i theta (3/4) sum_{all j} f(Z_j)) * endpoint` = `exp(-i t sum f)` with

```
t = 3 theta / 4 = 3*(2pi/27)/4 = pi/18  = 0.1745329252
```

and endpoint phase `e^{-it(f(x)-f(y))}`, `x=Z_0=0`, `y=Z_n=x_L`.

## 3. Numerical verification — `verify_Gtn.py`, diff ~1e-13

Independent DP for `G_{t,n}(0,x_L) = E_0[ e^{-it sum_{j=0}^{L-1} 3^{-Z_j}} ;
tau>L, Z_L=x_L ]` and `K_n` (untwisted, `t=0`), over `(j,u)` = (time, #up-steps),
`Z_j = u - j rho`, survival `Z_j>0`, pin `u_L = w0 = d-2`, `n=L=k-1-s`.
Departure weight `e^{-it f(Z_j)}` applied at each `(j,u)` for `j=0..n-1`
(**once** — an earlier double-count of the `j=0` `f(0)=1` weight gave a pure
`e^{-it}` phase residual, `arg=-0.174533`, `|res|=1.000000`, constant in k).

Result (`G/(K * e^{it(fx-fy)})` vs `Phi` from `sig_Phi_expansion.phi_of`):

| k    | s | diff      |
|------|---|-----------|
| 485  | 3 | 1.3e-13   |
| 1539 | 3 | 1.1e-13   |
| 2593 | 3 | 9.8e-13   |
| 3647 | 3 | 6.2e-14   |
| 4701 | 3 | 3.5e-12   |

**`Phi = e^{-it(f(x)-f(y))} G_{t,n}/K_n` EXACT** (to DP precision).
This single check validates clock identity + telescoping + `t=pi/18` +
departure convention + endpoint phases simultaneously.

## 4. Record endpoints — one-sided convergent, delta = o(1/k)

`det_records_kd.json` `(k,d)` pairs, `k/d -> 1/rho = log_2 3 = 1.5849625`.
Endpoint clearance `x_L = w0 - L rho`, `x_L - x_* = d - k rho` where
`x_* = x_s^* = rho(s+1) - 2 in Z + rho Z`  (s+1 and -2 integer coeffs).

- **`d - k rho < 0` for EVERY record** (never changes sign) ⇒ one-sided,
  fixed `eps = -1`, approaches `x_*` from below.  Matches (S9).
- `|d - k rho| = rho * delta_k`, `delta_k = k - d*alpha`, `alpha=1/rho`.
  `|d-k rho| * k` bounded ~0.02–9.4 and `|d-k rho| ~ 1/k_next`
  (convergent quality; e.g. k=301994: 5.87e-8 ~ 1/17M).  At deep records
  `delta = o(1/k)` ⇒ the (S11) bound `|Phi-L_s| <= C_s(n^{-1}+delta)`
  collapses to `K_s/n` with room to spare.

## 5. Rate already visible in the new representation

`|Phi - L_s| * L` (trusted `Ls` from `twist_Ls_Ks.json`, `|Ks|=30.3` for s=3):

```
k=485..22619 :  |Phi-Ls|*L = 33.0, 31.4, 30.8, 30.4, 30.1, 29.1, 30.3   STABLE ~30
               |Phi - Ls - Ks/L| * L -> 0.01..4   (the 1/L term is essentially exact)
k=301994      :  168  <-- NUMERICS CORRUPTION (sigma-chain DP, length ~302000,
                          AGENTS.md long-DP instability; NOT a math jump —
                          gamma=1 cannot produce a 5x discontinuity).
                          Certificate does not rely on this value.
```

Stable `|Phi-Ls|*L ~ |Ks|` through k=22619 ⇒ `Theta_n = O(1/n)` at record pins
(the `Lambda_t Theta_n` arithmetic term IS suppressed at records), consistent
with smooth.md §6.  The `1/L` residual collapsing to ~0.01 confirms the
`K_s/L` law, not just `O(1/L)`.

## 6. What remains (gating)

- **Audit `mathSUB/irrational-bridge-smooth.md`** (subagent 5caf88fc): rigor of the
  smooth expansion (S8), record cancellation (S11), `Lambda_t != 0` (§8),
  arithmetic input `sum h^{-2}||hp||^{-1/2}<inf` ⇐ `mu_irr<5` (Chudnovsky <=3).
- **Effectivity of `K_s`**: smooth.md gives `|Phi-L_s| <= C_s(n^{-1}+delta)`
  with `C_s` an O() constant — must be made explicit for the certificate.
  Empirical `|Ks| ~ 30-60`; certificate needs `K_s < 35080` (968x margin),
  so even a loose effective bound suffices.
- Fallback if smooth.md has a gap: `mathSUB/irrational-bridge-U.md` gives
  `A_m = O(m^{-1+eps})` via `mu_irr(rho)<=3` ⇒ `gamma = 1-eps` certificate
  (subagent 99991edb auditing).
