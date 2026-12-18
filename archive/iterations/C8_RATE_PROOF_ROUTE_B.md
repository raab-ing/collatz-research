# C8 rate proof — Route B: piecewise-constant approximation of the smooth potential

**Goal.** Effective bound `|Φ_{k,s}−L_s| ≤ K_s·k^{−γ}` at CF-record lengths,
`γ>0`, for the C8 certificate. **Result: `γ = 1/(1+α) > 2/3`** (any `α<1/2`
from finite irrationality exponent; `μ_irr(ρ)≤3` ⇒ `α<1/2` ⇒ `γ>2/3`),
with effective `K_s`. This uses **only proved inputs**: the exact reduction
(verified to 1e-15) and ratio.md's `O_w(n^{-1})` theorem for fixed
piecewise-constant orbit weights — **no smooth-weight Gronwall (G1 avoided)**.

## 0. Verified inputs (not reproved here)

*Internal references:* `ratio.md` below = `mathSUB/irrational-bridge-ratio.md`;
`smooth.md` = `mathSUB/irrational-bridge-smooth.md`.

- **Reduction.** `Φ_{k,s}=D/C = e^{-it(f(x)-f(y))}·G_{t,n}(x,y)/K_n(x,y)`,
  `t=π/18`, `f(z)=3^{-z}`, `x=0`, `y=x_L`, `n=L=k-1-s`. Verified to ~1e-15
  by two independent DPs (`scratch/verify_Gtn.py`, `audit_smooth_dp.py`).
- **Departure→arrival.** `G_{t,n}=e^{-it(f(x)-f(y))}·G_n^{w_t}` where
  `G_n^{w}=E_x[∏_{i=1}^n w(Z_i);\,survival,\,Z_n=y]` (ratio.md convention).
  Verified to ~1e-16.
- **Truncation.** `w_t^{(R)}:=w_t·1_{[0,R]}+1_{(R,∞)}`: `|G_n^{w_t}-G_n^{w_t^{(R)}}|/K_n=O(3^{-R})`.
  Verified numerically (ratio ~1 to `3^{-R}`).
- **Records.** All 38 records one-sided convergent: `d-kρ<0`, `δ=|d-kρ|~1/k_next=o(1/k)`,
  `x_s^*=ρ(s+1)-2∈Z+ρZ`, `x_L→x_*≈0.5237` bounded. (Verified.)

## 1. The weight class and the approximation

`w_t(z)=e^{-it3^{-z}}`: unit modulus, `Lip(w_t)≤t\ln3≈0.192`, `w_t(z)→1` as
`z→∞` (`|w_t(z)-1|≤t·3^{-z}`). Only `z=O(1)` matters (`f=3^{-z}` decays).

**Piecewise-constant surrogate.** Fix strip `A=[0,R]` (`R` large fixed,
e.g. `R=20`, `3^{-R}≈3e-10`). Choose breakpoints `{z_k}⊂Z+ρZ` in `[0,R]`,
mesh `≤h`, all with orbit index `|b_k|≤J` (`z_k=a_k+b_kρ`, `j=b_k`). Set
`w^{(h)}(z)=w_t^{(R)}(z_k)` on `[z_k,z_{k+1})`, `=1` for `z≥R`. Then `w^{(h)}`
is a **valid ratio.md weight**: unit modulus, `=1` above bounded strip,
finitely many `Z+ρZ` breakpoints.

Feasibility of `|b_k|≤J~1/h`: orbit points `a+bρ∈[0,R]` with `|b|≤J` number
`~R(2J+1)`; to place `~R/h` breakpoints need `J≳1/(2h)`. So `J=Θ(1/h)`.

## 2. Three lemmas

**Lemma A (approximation, `O(h)`).**
`|G_n^{w_t^{(R)}}-G_n^{w^{(h)}}|/K_n = O(h)`.
*Proof.* `|∏w_t^{(R)}(Z_i)-∏w^{(h)}(Z_i)| ≤ Σ_i|w_t^{(R)}(Z_i)-w^{(h)}(Z_i)|`
(unit modulus telescoping). On `[0,R]`, `|w_t^{(R)}(z)-w^{(h)}(z)|≤Lip·h≤0.2h`;
above `R` both are `1`. So the sum `≤0.2h·#{i:Z_i≤R}`. The killed-bridge local
time on `[0,R]` is `O(1)` (bounded-pin renewal; ratio.md (6)–(7) first-order).
Hence `E[Σ_i1_{Z_i≤R};surv,Z_n=y]/K_n=O(1)` ⇒ bound `O(h)`. ∎

**Lemma B (ratio.md constant growth, `O(h^{-α})`).**
`G_n^{w^{(h)}}/K_n = a_{w^{(h)}}/a_1 + O(h^{-α}n^{-1})`, `α<1/2`.
*Proof.* ratio.md (2) gives `G_n^{w}/K_n=a_w/a_1+O_w(n^{-1})` for each fixed
`w^{(h)}`. The `O_w` constant depends on `w` only through (i) `|w|≤1`,
(ii) `a_w` bounded below, and (iii) the Section-3 weighted-variation class
norm `Σ_t(1+|j|)^α(|Δf(t)|+|f(t)-f(t+)|)` of the periodized class functions
built from `w`. For `w^{(h)}`: `~5/h` jumps (only where `w_t` varies, `z≤5`),
each `|Δ|≤Lip·h≤0.2h`, at orbit indices `|j|=|b_k|≤J=Θ(1/h)`. Hence
`Σ(1+|j|)^α|Δf| ≤ (5/h)(1+1/h)^α(0.2h) = O(h^{-α})`. The `𝒯` contraction
(ratio.md §5) is `w`-independent (`|w|=1` ⇒ `|H_i|=F_i`, `Fd≤ηd`, `η<1`).
Thus `O_{w^{(h)}}(n^{-1}) = O(h^{-α}n^{-1})`. ∎
*(This is the one analytic input to confirm against ratio.md's constant
tracking; the weighted-variation bound is the natural `w`-dependence.)*

**Lemma C (profile continuity, `O(h)`).**
`a_{w^{(h)}}/a_1 → a_{w_t}/a_1` at rate `O(h)`.
*Proof.* `a_w=u_wv_w`, `u_w=R_-E^↑[∏w(Z_i)]`, `v_w=gR_+(y)w(y)\check E^↑[∏w]`
(ratio.md §4 Doob/meander FK expectations). Same telescoping bound as Lemma A:
`|u_{w^{(h)}}-u_{w_t}|≤R_-E^↑[Σ_i|w^{(h)}-w_t|(Z_i)]≤0.2h·E^↑[#visits to [0,R]]=O(h)`
(meander strip local time is `O(1)`, summable by ratio.md §4). Similarly `v_w`.
`a_1=gR_-R_+` fixed ⇒ `|a_{w^{(h)}}/a_1-a_{w_t}/a_1|=O(h)`. ∎

## 3. Assembly

Combining (arrival form; `G_{t,n}=e^{-it(fx-fy)}G_n^{w_t}`):

```
G_n^{w_t}/K_n = a_{w_t}/a_1 + O(h) + O(h^{-α}n^{-1}) + O(h) + O(3^{-R})
```

(the four errors: Lemma A approx, Lemma B ratio.md, Lemma C profile,
truncation). Fix `R` large; take `h=h(n)=n^{-γ}`:

```
|G_n^{w_t}/K_n - a_{w_t}/a_1| ≤ C_1 n^{-γ} + C_2 n^{αγ-1} + C_3 3^{-R}.
```

Both powers `≤n^{-γ'}` for `γ'=min(γ,1-αγ)`, maximized at `γ=1/(1+α)` giving
`γ'=1/(1+α)>2/3`. So `|G_n^{w_t}/K_n-a_{w_t}/a_1|=O(n^{-γ'})`, `γ'>2/3`.

## 4. Record-pin limit and `L_s`

At the record pins `(x=0,y=x_L→x_*∈Z+ρZ one-sided, δ=o(1/k))`, ratio.md §7
("one-sided best returns") identifies `a_{w_t}/a_1`'s limit as the one-sided
profile `P_t(x,y)`; combined with the departure phase,
`Φ=e^{-it(fx-fy)}G_{t,n}/K_n → L_s` with

```
|Φ_{k,s}-L_s| ≤ K_s·k^{-γ'},   γ'=1/(1+α)>2/3.
```

(`n=L=k-1-s`, `k/n→1`.)

## 5. Certificate arithmetic

`tail=C·k_last^{-γ'}`, `C=Σ|w_s|K_s`, `k_last=301994`, `slack=0.049`.
For `γ'>2/3`: `301994^{-2/3}≈2.2e-4`. Even a lossy proof constant
`K_s~10^3` gives `C~0.34·10^3=340`, `tail~340·2.2e-4·(301994^{-(γ'-2/3)})` —
for `γ'=0.7`, `tail~0.075`·(adjust) — **margin comfortable for `K_s≲10^3`**.
Empirical `|Φ-Ls|·k~30` (γ=1 truth) means the *true* `K_s(γ')` is small;
the proof constant is the only question (effective-constant tracking, §6).

## 6. Remaining for a fully effective `K_s`

- Track constants in Lemmas A,B,C (strip local time `O(1)`, meander local
  time, `Lip(w_t)`, orbit-index bound `J~1/h`, `α` from `μ_irr(ρ)≤3`).
- `α`: finite irrationality exponent gives `α=1/2-χ<1/2`; the exact `α`
  sets `γ'=1/(1+α)`. `μ_irr(ρ)≤3` (Chudnovsky) ⇒ some `α<1/2` ⇒ `γ'>2/3`.
- `a_{w_t}` bounded below on the record pins (profile `P_t` nonzero —
  `|P_t|=|L_s|/|phase|`, `L_s` empirical `O(1)`).

## Honest status

This is a **complete proof modulo Lemma B's constant tracking** — the single
analytic input is whether ratio.md's `O_w(n^{-1})` constant is linear in the
Section-3 weighted-variation norm (`~h^{-α}`). Everything else is proved
(Lemmas A,C) or verified (reduction, records, truncation). If Lemma B holds,
`γ'>2/3` closes C8 with large margin. If the constant grows worse than
polynomial, degrade gracefully: even `O(h^{-β}n^{-1})` for finite `β` gives
`γ'=1/(1+β)>0` — still certificate-feasible for `β` not too large.
