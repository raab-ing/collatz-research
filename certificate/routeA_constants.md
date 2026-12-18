# Route A′ — empirical constant estimates (for the mechanical writeups)

All constants below are **empirical** (computed from DP data); the proofs give
their finiteness/structure, these give their size.  Certificate needs only
`K_s(0.49)<~56`; empirical values are ~5 — an order of magnitude of slack.

## Summary table

| constant | meaning | empirical value | script |
|---|---|---|---|
| `M` (upper) | `c_{L,y}≤M L^{−3/2}G(y)` | `≈2` safe / `≈0.9` sharp | `routeA_upper_proof.md` |
| `a_min` (lower) | `d_{L,y}≥a_min G(y)` | **`m=0.65` proved** (`L≥2000`; window `[0.55,0.77]`) | `routeA_lower_proof.md`, `lower_rigorous.py` |
| `M_r` | `|d_{L,y}−F(y,θ_L)|≤M_r L^{−1/2}` | **~2–3** (p99; median ↓ with L) | `routeA_Mr_probe.py` |
| `C_Φ` | `Φ(θ)=C_Φ r^{1−θ}`, `κ`-sum asymptotic | `≈1.992` (closed form, 1.4% err) | `routeA_two_term_kappa.py` |
| `K_ET` | `|ET_L−ET_∞|≤K_ET L^{−1/2}` | **2.9–4.6** (s=3..15) | `routeA_ET_rate.py` |
| `K_ET(1)` | same at `γ=1` (empirical faster rate) | 37–73 | `routeA_ET_rate.py` |
| `K_s(0.5)` | `sup_records|Φ_{k,s}−L_s|·k^{0.5}` | **4.7–5.8** | `Ks_empirical.py` |
| `C(0.5)` | `Σ_s|w_s|K_s` | `1.99` → margin **13.5×** | `Ks_empirical.py` |
| `K_s(0.49)` | interpolated | `≈4.9` → margin **~12×** | — |

## Details

### `M_r` — two-term remainder (`routeA_Mr_probe.py`)

`d_{L,y}=c_{L,y}L^{3/2}` is Cauchy along `θ=frac(Lρ)` fibers.  For θ-matched
pairs `(L,L')`, `L'≥2L`, tight `|Δθ|<0.003,|Δy|<0.05`:

    M_r proxy = |d_L−d_{L'}| / (L^{−1/2}−L'^{−1/2})

| L-range | median | p99 | max |
|---|---|---|---|
| 800–1200 | 1.95 | 2.98 | 42.8 |
| 1200–1700 | 1.73 | 2.56 | 55.6 |
| 1700–2200 | 1.55 | 2.24 | 63.2 |
| 2200–2900 | 1.43 | 2.08 | 73.0 |

Median **decreases** with `L` ⟹ remainder decays faster than `L^{−1/2}` at
these depths (likely `L^{−1}` terms dominate; the proved `L^{−1/2}` bound is
conservative).  p99 ~2–2.6 is the uniform-constant target; max outliers are
`θ`/`y`-cell-edge artifacts.  **Take `M_r≈3` as working value.**

### `M_r` — rigorous bound structure (`routeA_cS_probe.py`)

Write `κ(k,i)=k^{−1/2}φ_i(frac(kρ))(1+ψ_i(frac(kρ))/k+O(k^{−2}))` — `ψ_i` the
quasi-periodic Stirling/Edgeworth `O(1/k)` coefficient.  **Key: `ψ_i` does NOT
drive `M_r`.**  On a `θ`-fiber `frac(Lρ)=frac(L'ρ)=θ`, for shared `j<L`:
`frac((L−j)ρ)=frac((L'−j)ρ)=frac(θ−jρ)` **exactly**, and `η_{L−j}=η_{L'−j}`,
so `φ_i`, `ψ_i`, and `d_{j,y_{j,i}}` are *identical* in `W_{L,j}` and
`W_{L',j}`.  The only `L`-dependence left is the scalar prefactor
`(1−j/L)^{−1/2}` and the `1/(L−j)` vs `1/(L'−j)` Stirling magnitudes:

    W_{L,j}−W_{L',j} = j^{−3/2}Q_0·[(1−j/L)^{−1/2}−(1−j/L')^{−1/2}]
                    + j^{−3/2}Q_1·[(1−j/L)^{−1/2}/(L−j)−(1−j/L')^{−1/2}/(L'−j)]

- First piece `≈j^{−3/2}Q_0·j/(2L)` → `Σ_{j≤L/2}~Q_max·L^{−1/2}/√2` — **the
  `c_W=½` binomial prefactor only** (not `c_S`).
- Second piece `~j^{−3/2}Q_1/L` → `Σ~Q_1max·ζ(1.5)/L=O(L^{−1})` — lands in
  `C_2L^{−1}`, **not** `C_1L^{−1/2}`.

`routeA_cS_probe.py` measured `k·e(k)` for `√kκ(k,0)/(A_0 r^{1−θ})−1`: drifts
`−0.5→−0.05` with quasi-periodic `±1.5` oscillation — **no convergent `c_S`**,
confirming `ψ_i(θ)/k` is genuinely quasi-periodic `O(1/k)`, but it is `θ`-frozen
on fibers so it cancels in the Cauchy difference regardless.

**`C_1` estimate** (`d_{L'}−d_L`, `L'→∞` on `θ`-fiber):
- shared `j≤L/2`: `~0.7·Q_max·L^{−1/2}`;
- shared near-diagonal `j∈(L/2,L)` (`k=L−j` small, exact `κ_sum(k)`): the `d_L`
  side `Σ_kL^{−1}κ_sum(k)d≤2.83·d_max·L^{−1/2}` (`Σ_{k≤L/2}κ_sum≤2.83√L`),
  `d_{L'}` side `~0.5·Q_max·L^{−1/2}`;
- new `j∈[L,L')`: `~2·Q_max·(L^{−1/2}−L'^{−1/2})`.

`C_1≈3.5·Q_max+2.83·d_max`, `Q_max≈(Σ_i|φ_i|)·d_max≈2.0·d_max`
(`Σ|φ_i|≤Φ_max≈2.0`, `Φ(θ)=C_Φr^{1−θ}`).  With `d_max=M·G_max`, `G_max=2.63`:

| `M` (upper bd) | `d_max` | `Q_max` | `M_r≈C_1` |
|---|---|---|---|
| `0.9` sharp | 2.37 | 4.7 | **~23** |
| `1.2` | 3.16 | 6.3 | **~31** |
| `2.0` safe | 5.26 | 10.5 | **~52** |
| `3.0` safe | 7.88 | 15.8 | **~77** |

**Tightening available:** the `2.83√L` near-diagonal sum used `Φ_max=2`, but
`Σ_{k≤N}κ_sum(k)=Σk^{−1/2}Φ(frac(kρ))≈Φ̄·2√N` with orbit-average `Φ̄≈1.5`
(log-linear mean) → coefficient `2.12` not `2.83`; likewise `Σ_i|φ_i|` and the
`d_{j,y'}` in `Q` sit at `y'~y−η` (typically `~0.8·G(y)`, below `d_max`).  With
these, `M_r~5–8·d_max` rather than `~10·d_max` → `M_r~17–42` for `M∈[1.2,2]`.

Empirical `M_r~3` — proof bound is `~6–14×` loose.  **The
certificate-critical chain is `M_r→M_Λ'→K_ET→K'_s`; `K'_s<56` needs `M_Λ'<~320`.**

### `B_q` / `κ_q` — end-layer bridge sums (`routeA_kappaq_probe.py`, `routeA_kappaq_writeup.md`)

`M_q~M_r·B_q/F_min`, `B_q=Σ_s3^{−s}|κ_q(s→y)|` (`s`-support `s=O(1)`–`O(10)`
from `3^{−s}`+`G(s)` decay; `κ_q(s→y)=μ^{−q}·`killed-bridge-count, computed by
exact `q`-step DP — **extended to `q=800`**, which corrected the exponent).

- `κ_q(s→y)~C(θ,s)/q^{3/2}` — **`q^{−3/2}` decay** (edge kernel `q^{−1/2}` ×
  bridge survival `~c/q` above the `O(1)`-depth wall), `C(θ,s)` quasi-periodic
  in `frac(qρ)`, growing `~3^s` in `s` (exactly compensated by `3^{−s}`).
  `κ_q(1→1)·q^{3/2}≈8–13` stable over `q=50–800`; `κ_q·q` decays `1.23→0.46`.

**Lemma (`κ_q≤C(θ,s)/q^{3/2}` — killed-bridge bound).**  `N_q(s→y)` counts
`q`-step `{0,+1}` paths `w_s→w_y` staying above `m_p=⌊(Lq+p)ρ⌋+1`.  Two-factor
decomposition (`routeA_kappaq_writeup.md`): `κ_q = E(q,b*)·f_q` with
`E=μ^{−q}C(q,b*)≤C_E q^{−1/2}` (Stirling edge, `b*=qρ+O(1)`) and `f_q` =
survival fraction of the pinned up-count bridge above the `O(1)`-depth wall
`g_t≈−1` — the **classical ballot/cycle-lemma regime `f_q≤C_M(θ)/q`**
(Dvoretzky–Motzkin/Kemperman: `O(1)` good cyclic shifts out of `q`; SRW
calibration `f·q→~8` at wall `−1`).  Product: `κ_q≤C(θ,s)q^{−3/2}`.

- **`B_q~q^{−1.3…−1.5}` effective** — `B_q·q^{3/2}≈15–18` at `q=400–800`
  (the `s`-tail softens the fixed-`s` `q^{−3/2}` rate slightly);
  **`Σ_q B_q` CONVERGES** — `Σ_{q≤400}B_q≈2.11`, far better than the
  superseded harmonic `~4.6` estimate.
- Tail `q>Q_*` negligible: `f_L(q)=E[3^{−S_{L−q}}|end]` cuts off when
  `S_{L−q}~√{q(L−q)/L}` leaves `O(1)` (`q~√L~45` at `L=2000`), `3^{−S}`
  exponentially small beyond.

**`M_Λ'~M_r·(ΣB_q)/F_min~M_r·(~2.5)/F_min`** — *improved* from the
superseded `4.6` logarithmic factor.  `K_ET=(π/18)M_Λ'~0.45·M_r/F_min`.
`F_min~G(y_*)·a_min~1` at record `y_*`.  With the tightened `M_r~5–8·d_max`
(`M_r~17–42` for `M∈[1.2,2]`), `K_ET~8–19` — **under 56 with `3–7×` margin**:

| `M` (upper) | `d_max` | `M_r~6·d_max` | `M_Λ'~2.5M_r` | `K_ET~0.45M_r` | `K'_s<56`? |
|---|---|---|---|---|---|
| `0.9` sharp | 2.37 | ~14 | ~35 | ~6 | ✓ wide |
| `1.2` | 3.16 | ~19 | ~48 | ~8 | ✓ |
| `1.5` | 3.94 | ~24 | ~59 | ~10 | ✓ |
| `2.0` safe | 5.26 | ~32 | ~79 | ~14 | ✓ |

(`M_r` here uses the tightened `~6·d_max`; the looser `~10·d_max` Cauchy bound
gives `K_ET~10–23` — still under 56 for `M≤2`.)  So **`K'_s<56` holds for
`M≤2`** — the proved `M=2` upper bound suffices with `~4×` margin;
`M=1.5` (induction sup 1.15, comfortable) gives `K'_s~10`.  **All five
writeups now exist** (`routeA_Mr_writeup.md` — `M_r≤55` effective;
`routeA_kappaq_writeup.md` — `κ_q≤C(θ,s)/q^{3/2}` reduced to the classical
`f_q≤C_M(θ)/q` survival bound; `routeA_Fmin_writeup.md` — `F_min≥0.65G`
proved; `routeA_record_writeup.md`; `routeA_basecase_writeup.md` +
`routeA_basecase.py` — both base tables reproduced: `sup=0.8255`,
`inf=0.7666`).

### `K_ET` — `ET` convergence (`routeA_ET_rate.py`)

`ET_L=E_c[e^{−itΛ_L}|end]`, `t=π/18`, fit `ET=ET_inf+K/L+J/L²` per `s`:

- `K(0.5)=max|ET_L−ET_inf|·√L` = **2.90 (s=3) → 4.62 (s=15)**, growing ~linearly
  in `s` (deeper `s` = larger endpoint clearance `x_*=(s+1)ρ−2` = wider `Λ`).
- `K(1)=max|ET_L−ET_inf|·L` = 37–73 — the empirical `1/L` rate (Route B's
  `γ=1` prediction; Route A′ proves only `γ=½`, sufficient).
- `ET_inf(s)` fitted: e.g. `s=3: −0.379−0.241j`, `s=15: −0.064−0.572j`.

`K_ET=(π/18)·M_Λ'` proved-form; empirical `K_ET~3–5` ⟹ `M_Λ'~17–29`,
consistent with `E[Λ_L]→~18` (local-time second-moment scale).

### Lower bound — `m=0.65` (`routeA_lower_proof.md`, `lower_rigorous.py`)

Mirrored `J_0`-split induction, `L_0=2000` (the `y≈8.35` `d/G` ramp forces
`L≥L_0`; `d/G` reaches `0.767` only at `L≥2000`):

- `M_ind = sup b_low/[(1−R_low)G] = 0.552` (`θ` step `0.02`, argmax
  `θ=0.68,y=3.32`; `R_low≈0.009` — `G_low=u_c^{−y}` makes the `j≥L_0` IH part
  negligible, so `M_ind≈sup b_low/G=0.547`).
- Base `inf_{L∈[2000,4000)} c·L^{3/2}/G = 0.7666` at `(2006, 8.355)`.
- **`m=0.65`** — induction margin `1.18×`, base margin `1.18×`.
- `β_i = inf_{k≥2001}√kκ(k,i) = [0.484,0.282,…,0.002]` ~`0.58^i`.

Two-sided: `0.65L^{−3/2}G ≤ c_{L,y} ≤ 2L^{−3/2}G` (`L≥2000`, `y≤8.35`);
sharp `≈[0.77,0.9]`.

### `K_s` — certificate constants (`Ks_empirical.py`, fresh run `k≤15241`)

`K_s(γ)=sup_records|Φ_{k,s}−L_s|·k^γ`, `L_s` from `twist_Ls_Ks.json`:

| γ | `K_s` range | `C=Σ|w_s|K_s` | tail `C·301994^{−γ}` | margin |
|---|---|---|---|---|
| 0.333 | 2.7–3.1 | 1.15 | 1.7e-2 | 2.9× |
| 0.500 | 4.7–5.8 | 1.99 | 3.6e-3 | **13.5×** |
| 1.000 | 35.8–61.9 | 15.3 | 5.1e-5 | 968× |

Weights: `|w_3|=0.249, |w_4|=0.124`, `Σ|w_s|=0.422` (`assemble_final.weights()`).
At `γ=0.49`: `k_last^{−0.49}=2.06e-3`, need `C<23.7`; empirical `C≈1.9`.

## Certificate closure arithmetic — decisive

`K'_s(s)≈K_ET(s)=TW·M_r·(ΣB_q)/F_min(s)`, `TW=π/18`, `ΣB_q~2.5` (convergent,
`routeA_kappaq_writeup.md`),
`F_min(s)~0.8·G(y_*(s))`, record endpoint `y_*(s)=(s+1)ρ−2`.  Weights `|w_s|`
are **heavily concentrated**: `|w_3|=0.249, |w_4|=0.124, |w_5|=0.017,
|w_6|=0.020`, `|w_s|≤0.005` for `s≥7` (`|w_15|=0.00002`) — so the `1/F`
amplification at large `s` (`F~0.3`) is weight-suppressed; the dominant
`s≤6` all have `F~1.5–2`.

`C=Σ_s|w_s|K'_s(s)` vs `C<23.7` (need tail `C·301994^{−0.49}<0.049`).
Values below use the **corrected** `ΣB_q~2.5` (was `4.6` logarithmic —
the `κ_q~q^{−3/2}` correction shrinks every `K'_s` by `~0.54×`):

| `M_r` | `C` | tail | margin |
|---|---|---|---|
| 3 (emp) | ~0.34 | 7e-4 | **~70×** |
| 15 | ~1.7 | 3.4e-3 | ~14× |
| 30 (proof, `M=2`) | ~3.3 | 6.9e-3 | **~7×** |
| 50 | ~5.6 | 1.2e-2 | ~4.2× |
| ~205 | ~23.7 | 0.049 | 1× threshold |

**Certificate passes for `M_r<~205`** — the proof estimate `M_r~14–52`
(`M∈[0.9,2]`) sits far inside; even the loosest `M=3` bound (`M_r~77`→
`C~8.5`, margin `~2.8×`) passes comfortably.  Route A′ closes `γ=0.49` with
robust margin — the dominant weights `s=3,4` have `F~1.5–2` so
`K'_s~7–9` at proof-`M_r~30`, `C~3.3` total.
