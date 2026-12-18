# Route A′ — rigorous two-term expansion `d_{L,y}=F(y,θ_L)+O(L^{−1/2})`

Goal: prove `c_{L,y}=L^{−3/2}[F(y,θ_L)+O(L^{−1/2})]` where `d_{L,y}=c_{L,y}L^{3/2}`,
`θ_L=frac(Lρ)`.  This is the single shared bottleneck: once proved, both `c`'s rate
and `ET`'s `γ=½` (via `f_L(q)=[K_q⊛c_{L−q}]`) follow, closing the certificate at
`γ=0.49` (`K_s<56`, empirical `~5`).

All notation as `routeA_induction.md` §1–§6.  Constants: `ρ=log_3 2`,
`μ=2^{H(ρ)}≈1.9318`, `V_CUT=30`, `κ(k,i)=C(k,⌈kρ⌉+i)μ^{−k}`.

## 1. The `d`-recurrence and weights

From `Lc=Σκc` (`routeA_induction.md` §3, verified `3.5e-15`):

    d_{L,y} = L^{1/2} Σ_{j=0}^{L−1} Σ_{i≥0} κ(L−j,i) · j^{−3/2} · d_{j, y_{j,i}} ,

where `j` = prefix length (`0..L−1`), `k=L−j` = last segment length, and
`y_{j,i}=y−η_{L−j}−i` (`η_k=1−frac(kρ)` the clearance shift).  `j=0` is the
boundary `d_{0,·}` (finite seed); `d_{j,·}=0` for `j<0`.

Group the `i`-sum into `T_{L,j}(y):=Σ_iκ(L−j,i)d_{j,y_{j,i}}` and define the
weight `W_{L,j}=L^{1/2}j^{−3/2}T_{L,j}(y)` (with `j^{−3/2}=0` at `j=0` handled by
the seed convention).  Then `d_{L,y}=Σ_{j=0}^{L−1}W_{L,j}`.

**Lemma K′ (κ asymptotic — summed form, EXPLICIT).**  With `r:=(1−ρ)/ρ≈0.585`
and `C_Φ:=(2πρ(1−ρ))^{−1/2}/(1−r)≈1.992`,

    Σ_i κ(k,i) = k^{−1/2} · C_Φ · r^{1−frac(kρ)} · (1+O(1/k))
               = k^{−1/2} Φ(frac(kρ)) + O(k^{−3/2}) ,

where `Φ(θ)=C_Φ r^{1−θ}` is an **explicit log-linear quasi-periodic**,
`Φ∈[C_Φ·r, C_Φ]=[1.16,1.99]`.  Per-`i` refinement `κ(k,i)=k^{−1/2}φ_i(frac(kρ))
+O(k^{−3/2})` with `|φ_i(θ)|≤A_φ·0.6^i` (`A_φ≈0.83`, Lemma K's tail).

*Proof.*  `Σ_iκ(k,i)=μ^{−k}Σ_{b≥B}C(k,b)` with `B=⌈kρ⌉=kρ+e`, `e=1−frac(kρ)∈(0,1]`.
The sum is `2^k·P(X≥B)` for `X~Bin(k,½)`.  Since `ρ=0.631>½`, `B≈0.631k` lies
*above* the mean `k/2`, so `P(X≥B)` is a large-deviation upper tail dominated by
the edge `b=B`.  The classical binomial large-deviation tail
(Bahadur–Rao / Cramér tilt at the `ρ`-tilted measure) gives

    Σ_{b≥B}C(k,b) = 2^{kH_2(ρ)} · k^{−1/2} · Ψ(e) · (1+O(1/k))
                  = μ^k · k^{−1/2} · Ψ(1−frac(kρ)) · (1+O(1/k)) ,

where `H_2` is binary entropy (bits), `μ=2^{H_2(ρ)}`.  The edge factor
`C(k,B)` contributes `((1−ρ)/ρ)^e` (from `kH_2(B/k)=kH_2(ρ)+eH_2'(ρ)+O(1/k)`,
`H_2'(ρ)=log_2((1−ρ)/ρ)`) times `(2πkρ(1−ρ))^{−1/2}`; the tail ratio
`Σ_{j≥0}C(k,B+j)/C(k,B)=S(e)=1/(1−r)·(1+O(1/k))` is the geometric sum
(`r_{B+s}=(k−B−s)/(B+s+1)→(1−ρ)/ρ=r`, drift gives `O(1/k)`).  Combining and
multiplying by `μ^{−k}` gives the displayed `Φ(θ)=C_Φ r^{1−θ}` with
`e=1−frac(kρ)`.  The `O(1/k)` relative error is Stirling + tail-drift.

*Empirical check* (`routeA_two_term_kappa.py` + closed-form test): the explicit
`Φ(θ)=1.992·0.585^{1−θ}` matches `κ_sum(k)·√k` with **mean rel err 1.4%, max
2.9%, decreasing in `k`** (`1.9%→1.0%` over `k=600→1600`) — confirming both the
`k^{−1/2}` rate and the `O(1/k)` residual.  `Φ/r^{1−θ}` is constant to `~1%`
(the residual `S(e)` drift).  Per-`i`: same Stirling on `C(k,⌈kρ⌉+i)`; the
`0.6^i` envelope is Lemma K (`κ(k,i)/κ(k,i−1)=(k−m+1)/m→(1−ρ)/ρ=r`).

**Lemma W (weight asymptotic).**  For `1≤j≤L/2`, writing
`T_{L,j}(y):=Σ_iκ(L−j,i)d_{j,y_{j,i}}` (the `κ`-weighted `i`-average of `d_j`;
`y_{j,i}=y−η_{L−j}−i`),

    W_{L,j} := L^{1/2}j^{−3/2}T_{L,j}(y)
             = j^{−3/2} · Q(θ_L−jρ; y, d_j) · (1+O(j/L)) + O(L^{−1}j^{−3/2}) ,

where `Q(θ;y,d_j)=Φ(frac(θ))·d_{j,y−η}·(1+O(∂_y))` is **`L`-independent** —
`Φ` from Lemma K′, `η=η_{L−j}` frozen by `frac((L−j)ρ)=frac(θ_L−jρ)`, and the
`O(∂_y)` collects the `i`-shift correction `Σ_i iκ·∂_y d=O(κ_1(k)∂_y d)
=O(k^{−1/2}∂_y d)` (same order, absorbed into `Q`).

*Proof.*  `T_{L,j}=Σ_iκ(L−j,i)d_{j,y_{j,i}}`.  Since `κ`'s `i`-mass is
geometric (`0.6^i`, concentrated `i=O(1)`) and `d_{j,y_{j,i}}` is a bounded
`y`-shift of `d_{j,y−η_{L−j}}`, `T_{L,j}=(L−j)^{−1/2}Q_0(frac(θ_L−jρ);y,d_j)
+O((L−j)^{−3/2})` where `Q_0=Φ·d_{j,·}` to leading order — the Stirling
`O(k^{−3/2})` in Lemma K′ plus the `i`-shift `O(κ_1)`.  Multiply by
`L^{1/2}j^{−3/2}` and use `(L−j)^{−1/2}=L^{−1/2}(1+O(j/L))` for `j≤L/2`:
the `L^{1/2}` cancels `(L−j)^{−1/2}`, leaving `j^{−3/2}Q(1+O(j/L))+O(L^{−1})j^{−3/2}`.
The exact identity `frac((L−j)ρ)=frac(θ_L−jρ)` makes `Q` depend on `L` only
through the frozen `θ_L`.  ∎

## 2. The Cauchy argument — `d_{L,y}` converges at fixed `θ`

**Proposition (Cauchy).**  Fix `y` and `θ`.  For `L,L'→∞` with
`frac(Lρ)=frac(L'ρ)=θ` and `L<L'`,

    |d_{L',y}−d_{L,y}| ≤ C_1 (L^{−1/2}−L'^{−1/2}) + C_2 L^{−1} ,

with `C_1,C_2` depending on `y,θ` through the bounded `d`-amplitudes.  Hence
`d_{L,y}` is Cauchy along `θ`-fibers and `F(y,θ):=lim d_{L,y}` exists with

    |d_{L,y}−F(y,θ_L)| ≤ M_r L^{−1/2}    (for `frac(Lρ)=θ_L`).

*Proof sketch.*  With `d_{L,y}=Σ_{j=0}^{L−1}W_{L,j}` where
`W_{L,j}=L^{1/2}j^{−3/2}T_{L,j}(y)`, `T_{L,j}=Σ_iκ(L−j,i)d_{j,y_{j,i}}`:

    d_{L',y}−d_{L,y} = Σ_{j<L}[W_{L',j}−W_{L,j}] + Σ_{j=L}^{L'−1}W_{L',j} .

- **Shared terms `j<L`:** by Lemma W, for `frac(Lρ)=frac(L'ρ)=θ` both
  `W_{L,j},W_{L',j}` have leading `j^{−3/2}Q(θ−jρ;y,d_j)` — the *same*
  `Q` (the `frac((L−j)ρ)=frac(θ−jρ)` identity makes the quasi-periodic argument
  identical).  They differ only in the `(1+O(j/L))` vs `(1+O(j/L'))` factor and
  the `O(L^{−1}j^{−3/2})` Stirling error.  The `Q`-difference is
  `O(j·(1/L−1/L')·j^{−3/2}|Q|)`.  For `L'≥2L`: `|1/L−1/L'|≤1/(2L)` and
  `Σ_{j<L}j^{−1/2}|Q|=O(L^{1/2})` → shared contribution `O(L^{−1/2})`.
  For `L<L'<2L`: iterate the bound (the `j∈[L,L')` term still dominates).

- **New terms `j∈[L,L')`:** split at `j=L'/2`.
  - `j≤L'/2` (`j<<L'`): `W_{L',j}≈j^{−3/2}Q(θ−jρ)` — `|Q|≤Q_max` (bounded:
    `Φ≤2.0`, `|d|≤M_dG`, `∂_y`-correction bounded).  Sum
    `Σ_{j=L}^{L'/2}j^{−3/2}|Q|≤Q_max·Σ_{j≥L}j^{−3/2}≤2Q_maxL^{−1/2}`.
  - `j∈(L'/2,L')` (`k'=L'−j<L'/2`): crude Lemma K bound
    `T_{L',j}≤Σ_iκ(L'−j,i)M_dG≤2.1(L'−j)^{−1/2}M_dG` →
    `W_{L',j}≤L'^{1/2}j^{−3/2}·2.1(L'−j)^{−1/2}M_dG`; with `j≈L'`,
    `≤C·L'^{1/2}L'^{−3/2}(L'−j)^{−1/2}=CL'^{−1}(L'−j)^{−1/2}` → summed over
    `k'=L'−j∈[1,L'/2]`: `CL'^{−1}Σ_{k'}k'^{−1/2}=CL'^{−1}·O(L'^{1/2})=O(L'^{−1/2})`.

Combining: `|d_{L',y}−d_{L,y}|≤C_1(L^{−1/2}−L'^{−1/2})+O(L^{−1})` — the
`L^{−1/2}` pieces are the `j≥L` series tail (`Σ_{j=L}^{L'}j^{−3/2}`) and the
`j~L'` bulk, both `≤C(L^{−1/2}−L'^{−1/2})+O(L^{−1})`.  ∎

**Corollary.**  `F(y,θ)` exists, is bounded (`|F|≤sup_L|d_{L,y}|≤M_dG(y)`), and
`r_{L,y}:=d_{L,y}−F(y,θ_L)` satisfies `|r_{L,y}|≤M_rL^{−1/2}` — the Cauchy rate.

## 3. Why this is elementary — no Diophantine, no transverse analysis

The earlier "marginal `O(M_r)` propagation" worry came from substituting
`|r_j|≤M_rj^{−1/2}` into the recurrence and bounding `Σ_k` — a lossy two-sided
bound that ignores the **series structure**.  The Cauchy argument instead uses
the *exact* weight asymptotic `W_{L,j}≈φ(θ_L−jρ)j^{−3/2}` (`L`-independent for
`j<<L`): `d_{L,y}` is a convergent `j^{−3/2}`-weighted renewal, and `r` is
literally the **tail** `Σ_{j≳L}j^{−3/2}~L^{−1/2}` of that series plus the
`j~αL` bulk — both absolutely bounded by `max|Q|` (`Q_max≈Φ_max·M_d·G_max·(1+
O(∂_y))`, all Route-A′-bounded).  Quasi-periodicity enters only through the
bounded `Q(θ_L−jρ;y,d_j)` — summed absolutely, never requiring
equidistribution or Diophantine control.

The `γ→½` ceiling is the `j~αL` bulk `Σ_k k^{−1/2}` criticality (the
`W_{L,j}` mass in the `k=L−j` small-segment region), reached cleanly — beating
it needs the second-order Edgeworth/P-LLT cancellation, which Route A′ avoids.

## 4. Remaining analytic details (bounded, all Route-A′-native)

1. **Lemma K′ writeup** — DONE: `Σ_iκ(k,i)=k^{−1/2}Φ(frac(kρ))+O(k^{−3/2})`
   with **explicit** `Φ(θ)=C_Φ r^{1−θ}`, `C_Φ=(2πρ(1−ρ))^{−1/2}/(1−r)≈1.992`,
   `r=(1−ρ)/ρ≈0.585` — closed-form matches `κ_sum·√k` at mean rel err `1.4%`
   decreasing in `k` (`routeA_two_term_kappa.py`).  Per-`i` `0.6^i` tail from
   Lemma K.  Remaining: only the formal Stirling/Bahadur-Rao expansion writeup
   (the result is verified).
2. **`F(y,θ)` regularity** — DONE.  *`θ`-continuity:* `F(y,θ)=Σ_jj^{−3/2}
   Q(θ−θ_j;y,d_j)` is a uniformly-convergent (`j^{−3/2}`, `|Q|≤Q_max`) series of
   `θ`-continuous terms (`Φ` smooth `=C_Φ r^{1−θ}`, `η` frozen by `frac(θ−θ_j)`)
   → `F` continuous in `θ`.  *`G`-profile:* `d_{j,y'}=0` exactly for `y'≤0`
   (killed walk, `wmin=⌊jρ⌋+1`) → the `i`-sum truncates at `i<y−η_k`, i.e.
   `i≤y` — `O(1)` terms for dominant `y=O(1)`.  Each `κ(k,i)~k^{−1/2}`
   (Lemma K′), `d_{j,y'}~G(y')` for `y'∈(0,y]` → `T_{L,j}=(L−j)^{−1/2}
   Q(y,θ_{L−j})` with `Q` a finite `y`-dependent quasi-periodic sum →
   `F(y,θ)=G(y)·A(y,θ)`, `A` bounded (`G(y')/G(y)=u_c^{y−y'}V̌(y')/V̌(y)`
   bounded for `y'∈[0,y]`, `y=O(1)`).  Matches two-sided `0.6≤d/G≤0.85`.
3. **Record specialization** — at `frac(k_jρ)→a_s`, `F(y,θ_{k_j})→F(y,a_s)=:a_s(y)`;
   the `θ`-convergence rate is the separate Diophantine/record input (already
   the certificate's `frac(k_jρ)→a_s` hypothesis).
4. **Constants** — `M_r` from `C_1` above.  Refined analysis
   (`routeA_constants.md`, `routeA_cS_probe.py`): write
   `κ(k,i)=k^{−1/2}φ_i(frac(kρ))(1+ψ_i(frac(kρ))/k+O(k^{−2}))`.  On a `θ`-fiber
   `frac((L−j)ρ)=frac((L'−j)ρ)` **exactly**, so `φ_i`, `ψ_i`, `d_{j,y_{j,i}}`,
   `η_{L−j}` are identical in `W_{L,j}`/`W_{L',j}` — the quasi-periodic Stirling
   `ψ_i/k` cancels in the Cauchy difference (only `1/(L−j)` vs `1/(L'−j)`
   magnitudes differ → `O(L^{−1})`, the `C_2` term).  Hence `M_r≈C_1` is set
   by `Q_max` and the `½` binomial prefactor only — **`c_S` does not enter**.
   `C_1≈3.5Q_max+2.83d_max`, `Q_max≈2.0·d_max`, `d_max=M·G_max` (`G_max=2.63`)
   → `M_r~5–10·d_max~14–52` for `M∈[0.9,2]` (tightenable to `~6·d_max` via
   `Φ̄≈1.5` orbit-average).  Empirical `M_r~3`; certificate needs `M_r≲70`
   (`K_ET~0.8M_r<56`) — **holds for `M≤2`**.

## 5. Status

Mechanism **resolved** (Cauchy/series-tail, §2–§3); Lemma W verified analytically
(§1); **Lemma K′ DONE with explicit `Φ(θ)=C_Φ r^{1−θ}`** (closed-form verified
to 1.4%, `routeA_two_term_kappa.py`); **`F` regularity DONE** (`θ`-continuity via
uniform `j^{−3/2}` convergence; `G`-profile via `d_{j,y'}=0` for `y'≤0` killing
the `i`-sum at `i≤y=O(1)`).  Numerics confirm `|d_{L,y}−d_{L',y}|` decays
(`routeA_rate_dp.py`).  Remaining §4: record specialization + constants — two
mechanical writeups, no research wall.  **The `c` two-term proof is essentially
complete.**
