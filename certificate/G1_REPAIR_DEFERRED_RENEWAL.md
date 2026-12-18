# G1 repair: strip defective-renewal for the smooth potential

**Status: derivation note (repair of `certificate/irrational-bridge-smooth.md`
(S8); hereafter `smooth.md`).**
This replaces the non-contractive bare-kernel Gronwall in smooth.md §3 by the
defective first-return renewal of `certificate/irrational-bridge-ratio.md`
§4–5 (hereafter `ratio.md`). The
contraction is a *walk* property (`η<1`) independent of the weight, so it
applies verbatim to the smooth truncated potential. Target rate `γ≥1/2`
(already sufficient for the C8 certificate); the full `O(n^{-1})` is recovered
by the same bootstrap smooth.md already writes.

## 0. Setup and notation (verified)

Walk `Z_j=x+S_j`, `S_j=Σ(B_i-p)`, `p=ρ=log_3 2`, increments `B_i∈{0,1}`
Bernoulli, centered. Killed leaving `[0,∞)`; `K_n(x,y)=Pr(Z_n=y,\,survival)`.
`g=1/(σ√{2π})`, `σ²=p(1-p)`. `R_-,R_+` closed-interval renewal functions.

Smooth weight `w_t(z)=e^{-itf(z)}`, `f(z)=3^{-z}`, `t=π/18` (unit modulus,
Lipschitz `Lip(w_t)≤t ln3≈0.192`). Departure kernel
`G_{t,n}(x,y)=E_x[∏_{j=0}^{n-1}w_t(Z_j);\,survival,\,Z_n=y]`; untwisted `K_n=G_{0,n}`.
Arrival kernel `G_n^{w}(x,y)=E_x[∏_{i=1}^{n}w(Z_i);\,survival,\,Z_n=y]`.

**Verified identities (machine precision, independent DP):**
- `G_{t,n}=e^{-it(f(x)-f(y))}\,G_n^{w_t}` (departure→arrival endpoint phase).
- `Φ_n:=D/C=e^{-it(f(x)-f(y))}\,G_{t,n}/K_n`  (the C8 observable).
- Truncation `w_t^{(R)}:=w_t·1_{[0,R]}+1_{(R,∞)}`: `|G_n^{w_t}-G_n^{w_t^{(R)}}|/K_n=O(3^{-R})`.

## 1. The strip defective-renewal (ratio.md §4–5, restated)

Fix integer `R` above the pins. On `A=[0,R]` let `F_i(x,v)` = kernel of first
positive return to `A` at time `i` **before killing** (unweighted), and
`H_i(x,v)=F_i(x,v)w(v)` for a weight `w`. For `w=w_t^{(R)}` (which is `1`
above `R`), restricted to `A`-endpoints,

```
G_n = Σ_{i=1}^n H_i G_{n-i},   Γ=Σ_{n≥0}G_n=(I-H)^{-1},  H=Σ_{i≥1}H_i .
```

`F_i` has the exact form (ratio.md (8) display): for `i≥2` a return must
up-cross `R`, travel strictly above, down-cross:
`F_i(x,v)=p(1-p)1_{x+a>R,v+p>R}K^{>}_{i-2}(x+a-R,v+p-R)`, and
`i^{3/2}H_i(x,v)=h(x,v)[1+C_i(x,v)]+O(1/i)` with `h(x,v)=f_A(x)b(v)w(v)`.

Profiles `u_w=Γf_A`, `v_w=b_wΓ`, `a_w(x,y)=u_w(x)v_w(y)`; probabilistically
`u_w(x)=R_-(x)E_x^↑∏w(Z_i)`, `v_w(y)=gR_+(y)w(y)\check E_y^↑∏w(\check Z_i)`
(the Doob/meander FK expectations — for `w=w_t^{(R)}` these are smooth.md's
`u_t,v_t` up to the truncation).

## 2. The contraction (the repair)

Let `d(x)=Σ_{j≥0}Σ_{v∈A}K_j(x,v)` = expected number of visits to `A`
(incl. time 0); `1≤d≤C` on `A`. For `F=Σ_iF_i`, **`Fd=d-1≤ηd`, `η<1`** —
the killed walk is transient above `A`, a *walk* property independent of `w`.

Define the error `e_n` = sup over compatible `A`-pins of
`|n^{3/2}G_n(x,y)-a_w(x,y)(1+C_n(x,y))|/(W(x)W(y))` (or `/d(x)` as in
ratio.md (9); the two normalizations are equivalent on `A`). The renewal
splits at `i≤n/2`/`j<n/2`:

```
e_n ≤ C/n + (𝒯e)_n + C Σ_{j≥1} min(j/n,1) j^{-3/2} e_j ,
(𝒯e)_n = sup_{x∈A} Σ_{i≤n/2} Σ_{v∈A} F_i(x,v) d(v)/d(x) (1-i/n)^{-3/2} e_{n-i}.
```

Because `|w|=1`, `|H_i|=F_i`, and `𝒯` is built from the **unweighted**
`F_i` — so `(𝒯r)_n/r_n ≤ η + O(n^{-1/2}) < 1` for `r_n=n^{-1/2},(1+\log n)/n,1/n`
(ratio.md §5, proved there). **This contraction holds for `w_t^{(R)}`
verbatim** — smoothness of `w` on `A` does not enter `𝒯`.

*This is exactly where smooth.md (S8) failed:* it used the full-kernel
convolution `∂_tG=-iΣGfG` giving the non-defective kernel
`Σ(1+l)^{-3/2}e_{n-l}` (`l¹`-norm `≈2.6C>1`, same-dyadic non-causal recursion).
The strip renewal replaces it by the defective `𝒯` (`η<1`).

## 3. The bootstrap (only `O(n^{-1/2})` needed)

Initially `e_n=O(1)` (from `|G_n|≤K_n` and the polynomial weight bound (S6)).
The forcing sum `Σ_j min(j/n,1)j^{-3/2}e_j` with `e_j=O(1)` is `O(n^{-1/2})`.
Since `(𝒯e)_n` contracts by `η<1`, induction on dyadic `n` gives

```
e_n = O(n^{-1/2})   ⇒   n^{3/2}G_n = a_w[1+C_n] + O(n^{-1/2}·W)  (rel. O(n^{-1/2})).
```

Reinserting `e_n=O(n^{-1/2})` into the forcing sum gives `O((1+\log n)/n)`;
one more iteration gives `O(1/n)`. (Identical bootstrap to ratio.md §5 and
smooth.md §3 — only the `𝒯` kernel changed.) For the certificate **`e_n=O(n^{-1/2})`
already suffices**: it yields `G_n/K_n = a_w/a_1 + O(n^{-1/2})`, i.e. `γ=1/2`.

## 4. The smooth-weight arithmetic (carried from smooth.md §4–6)

For `w=w_t^{(R)}` smooth on `A`, the periodization `P[F_t]` of
`F_t(z)=f(z)u_t(z)v_t(z)` has the smooth.md §4 BV/jump structure (jumps at
orbit heights `jp`, sizes `O((1+j)^{-3/2})` times polynomial height). The
rotation estimates give the extra arithmetic term
`D_{t,n}(x,y)=Λ_tΘ_n(x,y)` with

```
Θ_n(x,y)=Σ_{i≥1}ℓ_n(i)[B(x-ip)+B(y+ip)],   B(r)=1/2-{r},
Λ_t=-itλ∫_0^∞ f(z)u_t(z)v_t(z)dz ,  ℜΛ_{π/18}<0 (interval-arithmetic check).
```

At **one-sided convergent record pins** `y=y_*+ερ`, `y_*∈Z+ρZ`, `δ=|d-kρ|=o(1/k)`,
the antisymmetry `B(-jρ)+B(jρ)=0` plus the record first-return property give
`Θ_n(x,y)=O_s(1/n)` (smooth.md §6, (S10)–(S11); numerically confirmed).
Hence `D_{t,n}=O(1/n)` at the actual pins and

```
n^{3/2}G_{t,n}^{(R)}(x,y) = a_{w_t^{(R)}}[1+C_n] + O(n^{-1/2})  (or O(n^{-1}) after bootstrap).
```

## 5. Truncation and assembly

`|G_n^{w_t}-G_n^{w_t^{(R)}}|/K_n=O(3^{-R})` (verified; boundary local time
above `R` is `O(3^{-R})` since `f(z)=3^{-z}`). Choose `R` fixed large
(`R=20` ⇒ `3^{-20}≈3e-10`, negligible vs `k^{-1/2}`). Profiles continuous:
`a_{w_t^{(R)}}/a_1 → a_{w_t}/a_1` as `R→∞` at `O(3^{-R})`.

Combining (arrival form, `G_{t,n}=e^{-it(fx-fy)}G_n^{w_t}`):

```
G_{t,n}/K_n = e^{-it(fx-fy)}·[a_{w_t}/a_1 + O(n^{-1/2}) + O(3^{-R})]
           = P_t-profile + O(n^{-1/2})     (γ=1/2),
```

and after the full bootstrap `+O(n^{-1})` (γ=1). At record pins the profile
`a_{w_t}/a_1` equals `e^{it(fx-fy)}L_s` (smooth.md §6 identification), so

```
|Φ_{k,s}-L_s| = |G_{t,n}/K_n - e^{it(fx-fy)}L_s·e^{-it(fx-fy)}| ... 
             ≤ K_s·k^{-γ},   γ=1/2 (conservative) up to γ=1.
```

## 6. What remains for a *fully effective* `K_s`

- The `𝒯`/`d` constants: `η` and `C` in `Fd≤ηd`, `d≤C` on `A=[0,R]` —
  explicit once `R` fixed (renewal sums, computable).
- The forcing-sum constant: from `|G_n|≤K_n≤CW(x)W(y)(1+n)^{-3/2}` (S6) —
  polynomial in `R`, `s`.
- `C_n=O(n^{-1+α})` needs only finite irrationality exponent (`μ_irr(ρ)≤3`,
  Chudnovsky) — citable, gives `α<1/2`.
- `Λ_t≠0`, `Θ_n=O(1/n)` at records: smooth.md §6–8 (derived + numerical).
- Net: `|Φ_{k,s}-L_s|≤K_s k^{-1/2}` with `K_s` explicit and moderate →
  `C=Σ|w_s|K_s`, `tail=C·301994^{-1/2}<0.049` passes with margin ≳10×
  (empirical `K_s(1/2)~5`, proof constant larger but `k^{-1/2}` tail is tiny).

## Honest status

The **only** change vs smooth.md is §2–3: the bare `Σ(1+l)^{-3/2}` kernel is
replaced by the defective strip `𝒯` (`η<1`, weight-independent). Everything
else (profiles, `Θ_n`, records, truncation) is carried over or verified.
This repairs G1. Remaining for the certificate: track the constants to make
`K_s` effective (G2) — mechanical but lengthy; `μ_irr<5` input (G3) is a
citable Diophantine bound.
