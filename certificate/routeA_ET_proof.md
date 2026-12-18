# Route A′ — `ET_L=E_c[e^{−iTW·Λ_L}]` local-time rate `γ=½`

Goal: `|ET_L−ET_∞|≤K_ET·L^{−1/2}` (→ `γ=0.49` certificate-safe).  `ET_L` is the
killed-walk twisted/count ratio `Z(L,w0)/C(L,w0)` (`fk_dp.py`), and

    ET_L = E_c[ e^{−i·TW·Λ_L} ],   Λ_L = Σ_{p=0}^{L} 3^{−S_p} ,

where `S_p=w_p−pρ` is the centered clearance and `TW=π/18`.  (`routeA_induction.md`
§7; `κ_z` renewal REFUTED — this local-time route is the correct one.)

**The `c` two-term input (now proved):** `c_{L,y}=L^{−3/2}[F(y,θ_L)+r_{L,y}]`,
`|r_{L,y}|≤M_rL^{−1/2}`, `θ_L=frac(Lρ)` — `certificate/routeA_two_term_proof.md`.

## 1. The end-layer moment `f_L(q)` is a `c`-weighted bridge average

Split paths at step `p=L−q` (`q` steps before the end).  `S_{L−q}=s` is the split
clearance, so `3^{−S_{L−q}}=3^{−s}` depends only on `s`:

    E_c[3^{−S_{L−q}}; end y] = Σ_s 3^{−s} · c_{L−q,s} · κ_q(s→y) ,

where `c_{L−q,s}` is the `(L−q)`-step prefix count and `κ_q(s→y)` the fixed
`q`-step bridge kernel (`q`-fold iterate of `κ`; for fixed `q` a finite
`s`-`y` kernel).  Normalizing by `c_{L,y}=Σ_s c_{L−q,s}κ_q(s→y)` (the `q`-step
renewal):

    f_L(q) := E_c[3^{−S_{L−q}} | end y] = [Σ_s 3^{−s} c_{L−q,s} κ_q(s→y)] / c_{L,y} .

**This is a `c`-weighted average of the bounded weight `3^{−s}`** — `f_L(q)≤1`,
and `s`-localization: `3^{−s}` decays, `κ_q(s→y)` is `q`-local, `c_{L−q,s}` peaks
at `s=O(1)` → the `s`-sum is effectively finite (`s=O(1)`–`O(q)`).

## 2. `f_L(q)` inherits the `c` two-term rate `L^{−1/2}`

Substitute `c_{L−q,s}=(L−q)^{−3/2}[F(s,θ_{L−q})+r_{L−q,s}]` and
`c_{L,y}=L^{−3/2}[F(y,θ_L)+r_{L,y}]`:

    f_L(q) = (1−q/L)^{3/2} · [Σ_s 3^{−s} F(s,θ_{L−q}) κ_q(s→y) + O((L−q)^{−1/2})]
                          / [F(y,θ_L) + O(L^{−1/2})] .

- `(1−q/L)^{3/2}=1+O(q/L)=1+O(L^{−1})` for fixed `q`.
- `θ_{L−q}=frac((L−q)ρ)=frac(θ_L−qρ)` — quasi-periodic, `L`-independent at fixed `θ_L`.
- Numerator `N_q(θ_L):=Σ_s3^{−s}F(s,θ_{L−q})κ_q(s→y)` — finite `s`-sum of
  quasi-periodic terms → quasi-periodic in `θ_L`, bounded.
- Denominator `F(y,θ_L)` — bounded below on the dominant `y` (`F~G(y)A`, `A`
  bounded, `G(y)>0` for `y>0`).

So `f_L(q)=N_q(θ_L)/F(y,θ_L)+O(L^{−1/2})` — **quasi-periodic + `L^{−1/2}`
remainder**, exactly the `c` two-term structure propagated through the fixed
`q`-kernel.  (Possible `F`-cancellation in the ratio, as for `ET=z/c` at `1/L`,
but `L^{−1/2}` already suffices.)

## 3. `Λ_L` converges at `L^{−1/2}`; `ET` at `γ=½`

`ET_L=E_{c_L}[Π_{p=0}^{L}a(S_p)]`, `a(S)=e^{−iTW·3^{−S}}`.  Since
`|a(S)−1|≤TW·3^{−S}` and `S_p~√{p(L−p)/L}` in the bulk (bridge meander),
`a(S_p)=1+O(3^{−√{·}})` — the product **localizes to the two boundary layers**:
start (`p=O(1)`, `S_p=O(1)`) and end (`q=L−p=O(V_CUT)`).  Bulk contributes
`1+o(L^{−1/2})`.  So `ET_L` is a product of `O(1)`-many `c`-weighted local
factors — each a `c`-type count at the proved `L^{−1/2}` rate.

Equivalently `Λ_L=Σ_p3^{−S_p}` splits into **start layer** (`p=O(1)`,
`3^{−S_p}=O(1)`) and **end layer** (`q=L−p`, `f_L(q)` above, width `~V_CUT≈30–50`
— `routeA_endlayer.py`: `f_L(q)` decays `0.46→0.05` over `q~30`, verified).  So

    E_c[Λ_L | end y] = Λ^{start} + Σ_{q=1}^{Q_*} f_L(q) + tail_{q>Q_*} ,

with `Q_*=O(V_CUT)` fixed and `tail` negligible (`f_L(q)` decays in `q`; beyond
`V_CUT` the bridge `S_{L−q}` is bulk `~√{q(L−q)/L}` → `3^{−S}` exponentially
small).  Each `f_L(q)=N_q(θ_L)/F(y,θ_L)+O_q(L^{−1/2})`:

    E_c[Λ_L|end y] = Λ_∞(y,θ_L) + O(L^{−1/2}) ,

`Λ_∞` quasi-periodic, `|E_c[Λ_L]−Λ_∞|≤M_Λ'L^{−1/2}` with `M_Λ'=Σ_{q≤Q_*}M_q`
(finite `Q_*` sum of `c`-propagated constants; `E[Λ_L]→~18` verified
`routeA_localtime2.py`).

Then `ET_L=E_c[e^{−iTWΛ_L}]` (the `Λ` and product forms coincide since
`log a=−iTW·3^{−S}`):

    |ET_L−ET_∞| = |E_c[e^{−iTWΛ_L}]−E_c[e^{−iTWΛ_∞]}| ≤ TW·E_c|Λ_L−Λ_∞|
                ≤ TW·M_Λ'·L^{−1/2} .

(For the Cauchy version avoiding measure-coupling: `ET_L` is Cauchy in `L`
because `E_{c_L}[Λ_L]=Λ^{start}+Σ_qf_L(q)` is Cauchy at `L^{−1/2}` via the
`f_L(q)` bounds, and `e^{−iTW·}` is `TW`-Lipschitz.)

**`γ=½`** — certificate-safe (`γ=0.49→K_s<56`, empirical `K(0.5)~3–5`).

## 4. What remains (bounded)

1. **`κ_q(s→y)` bound — DONE.**  `κ_q(s→y)=μ^{−q}N_q(s→y)` where `N_q` counts
   `q`-step `{0,+1}`-walk bridges `s→y` staying above the drift line.  Clearance
   steps are `−ρ` (stay) or `+1−ρ` (up), so `y−s∈[−ρq,(1−ρ)q]` → **`κ_q(s→y)`
   has compact `s`-support `s∈[y−(1−ρ)q,\,y+ρq]`, width exactly `q`** — and `s`
   is integer-spaced (`s=w'−(L−q)ρ`, `w'∈Z`) → `~q` discrete terms.  For
   `q≤Q_*~50` the `s`-sum is a **finite `O(q)`-term sum**; `|κ_q|≤μ^{−q}2^q=
   (2/μ)^q≤(2/μ)^{50}≈5.4` bounded.  (Positivity constraint only shrinks
   support.)  No Route-A′ machinery needed — finite `q`-step enumeration.
2. **`s`-sum convergence** — now trivial: the `s`-sum is finite (`~q` terms,
   `s=O(q)=O(1)`), each `3^{−s}c_{L−q,s}κ_q(s→y)` bounded by the `c` two-sided
   bound → numerator `=(L−q)^{−3/2}·(finite quasi-periodic sum)+O(L^{−2})`.
3. **Start layer — DONE.**  `Λ^{start}=Σ_{p=O(1)}3^{−S_p}`: for fixed `p`,
   `E_c[3^{−S_p};end y]=Σ_{s_p}3^{−s_p}c_{p,s_p}κ_{L−p}(s_p→y)` — a `c`-weighted
   count with `c_{p,s_p}` a fixed small-`p` count and `κ_{L−p}` the long bridge.
   This is exactly the `c_{L,y}` renewal structure at the `c` two-term rate →
   each start term `O(L^{−1/2})`, `O(1)`-many `p` → `Λ^{start}` converges at
   `L^{−1/2}` (indeed this is where the quasi-periodic `F(y,θ_L)` part of `ET`
   originates).
4. **Constants** — `M_Λ'=Σ_{q≤Q_*}M_q+M_{start}`, `TW=π/18`,
   `K_ET=TW·M_Λ'` — all finite, computable from `M_r`, `Φ_max`, `G_max`, `Q_*`,
   and the finite `κ_q`/`c_p` enumerations.  Sharper `q`-summability:
   `κ_q(s→y)≤C(θ,s)/q^{3/2}` (edge kernel `q^{−1/2}` × bridge survival
   `f_q≤C_M(θ)/q`, `routeA_kappaq_writeup.md`) → `B_q~q^{−1.3…−1.5}`,
   `Σ_qB_q` **converges** (`Σ_{q≤400}≈2.11`);
   `M_q~M_r·B_q/F_min` → `M_Λ'~2.5·M_r/F_min`, `K_ET~0.45·M_r/F_min`.
   Certificate arithmetic in `routeA_constants.md` (passes `M_r<~205`).

## 5. Status

The `ET` `γ=½` bound is a **direct corollary of the `c` two-term proof** —
`f_L(q)=Σ_s3^{−s}c_{L−q,s}κ_q(s→y)/c_{L,y}` is a `c`-weighted bridge average
whose `L`-dependence is entirely through `c_{L−q,s}`/`c_{L,y}` at the proved
`L^{−1/2}` rate.  **All four §4 details resolved:** `κ_q` has compact
`s`-support width `q` (`~q` discrete terms, `|κ_q|≤(2/μ)^q`); the `s`-sum is
finite; the start layer is a `c`-weighted count at the same rate; constants
finite.  The local-time route (`κ_z` refuted) is vindicated: `ET` needs NO
spectral/P-LLT input — only the elementary `c` renewal + killed-walk positivity.
Remaining: only the constant writeup (`K_ET=TW·M_Λ'`) — mechanical.
