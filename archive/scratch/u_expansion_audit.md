# Adversarial audit: `mathSUB/irrational-bridge-U.md`

Target: `mathSUB/irrational-bridge-U.md` (836 lines), a derivation of the
second-order bridge-survival expansion for the irrational Bernoulli walk
`p = ρ = log₂3 ∈ (0,1)`, `X_i = B_i − p`, `S_m = ΣX_i`, `σ² = p(1−p)`,
`γ = (1−2p)/σ`:

```
U(m,z) = q_m(0,z)/Pr(S_m=z)
       = (z+δ₊)/(mμ₊) · [1 − Kζ/√m + A_m(ζ) + O(m⁻¹)]        (1)
```

with `b_k = ½−{kp}`, `G_ζ(t)` the free first-passage profile, and
`A_m(ζ) = (σ√(2π))⁻¹ Σ_{k≥1} b_k k^{−3/2} G_ζ(k/m)` the arithmetic term.

**Bottom line up front.** Every component of (1) that can be checked
independently checks out: the three constants are confirmed to ~1e-8 by an
exact dynamic program I ran independently; the arithmetic term `A_m` is
confirmed numerically (regression coefficient ≈ 0.99, residuals O(m⁻¹));
the Diophantine necessity/sufficiency logic and counterexample are sound;
and §8's interval enclosure was reproduced almost exactly. I found **no fatal
flaw**. The weak spots are compressed analytic estimates in §2 (contour),
§4 (renewal constants), §6–§7 (Diophantine equidistribution) — all argued at
research-sketch level, all structurally correct, none shown wrong.

**Critical meta-finding (must not be lost):** the constants stored in earlier
scratch files — `scratch/Hplus_first.npy` giving `μ₊=0.2894359255`,
`δ₊=0.1685245754`, `K=0.349235` — are **corrupted** and should not be used.
63.6 % of the "heights" sit at exactly `h = a = 1−ρ`, which is impossible for
the true walk (ascending overshoot `h = a−{tρ}` can approach but never equal
`a`, since `{tρ}=0` never occurs for irrational `ρ`). My exact DP gives
`E[H₊]=0.28842998`, matching the **file's** `μ₊=0.28842998` to 1e-9. The file's
constants are the right ones; prior memos that "verified K=0.349235" verified
the artifact, not the walk.

---

## 1. Section-by-section verdicts

### Setup / normalization (lines 7–63) — VERIFIED
- `T_±` first time `±S_k>0`, `H_± = ±S_{T_±}` strict overshoots, `μ_±=EH_±`,
  `δ_± = EH_±²/(2μ_±)`, `K=δ₊/σ` — consistent with the renewal shift used in §4
  (see below).
- "No ties at 0": `S_k=0` would need `kp∈ℤ`; `p` irrational ⇒ impossible. ✓
- `b_k=½−{kp}`, `G_ζ(t)`, `A_m(ζ)` definitions match what is used downstream.
- Eq (1) is stated with the correct bookkeeping note: coefficient relative to
  `z/(mμ₊)` is `K(1/ζ−ζ)`, and `A_m` is `o(m^{−1/2})` for every irrational `p`
  (follows from (9)). The (2) ⟺ clean-estimate claim is deferred to §6–§7.

### §1 Time transform of the exit law (65–164) — VERIFIED (one standard citation)
- `ν,λ` branches of `ψ(ν)=ψ(−λ)=s`, expansions
  `ν=σ⁻¹(w−γw²/6+O(w³))`, `λ=σ⁻¹(w+γw²/6+O(w³))`, `w=√(2s)`, and
  `ψ'(ν)=σw(1+γw/3+O(w²))` — standard Lagrange inversion of `ψ(v)=log M(v)`;
  I rechecked the `γ/6` signs and the `ψ'` coefficient. ✓
- `μ₊μ₋=σ²/2`, `δ₊−δ₋=EX₁³/(3σ²)=σγ/3`: coefficient comparison in
  `1−M(v)=(1−Ee^{vH₊})(1−Ee^{−vH₋})`; I verified `EX₁³=σ³γ` for the two-point
  law (`EX³=p(1−p)(1−2p)·1=σ²·σγ`). The imaginary-`v`-then-continue justification
  is legitimate since `|H_±|≤max(a,p)<1` makes the transforms entire. ✓
- **Eq (3)** `1−F(s)=(1−e^{−s})^{1/2}exp[−Σ e^{−sk}/k(Pr(S_k<0)−½)]` — the
  time-only Wiener–Hopf / Spitzer fluctuation identity (cited to
  Vatutin–Wachtel (11)–(12), arXiv:0711.1302). Standard and correct; order
  checks out (`1−F~√s`, exponent converges since `Pr(S_k<0)−½=O(k^{−1/2})`).
- **Eq (4)** `Pr(S_k<0)−½ = (b_k/σ+γ/6)/√(2πk)+O(k^{−3/2})` — **verified
  numerically** in prior work: matches the binomial CDF to rel. err ~1e-4 at
  `k=5000`, ~1e-8 at `k=30000`; tail bracket sum beyond `3e4` ≈ −5.4e-4,
  consistent with an `O(k^{−3/2})` remainder. The derivation sketch (Stirling
  on the standardized grid, Euler–Maclaurin to the last site `−{kp}/(σ√k)`,
  endpoint contribution `b_k/(σ√(2πk))`, vanishing order-`k^{−1}` term,
  `∫H₃·Gaussian=1/√(2π)`) is the right mechanism — the half-atom endpoint is
  what produces `b_k=½−{kp}` rather than `−{kp}`.
- `B(s)` series: `B(s)=O(|w|)` by splitting at `1/|s|`; the comparison
  `Σk^{−3/2}(1−e^{−sk})=2√π√s+O(|s|)` is correct (integral comparison with
  absolute-derivative error). The remainder of (4) contributes `O(|s|)` to the
  exponent — consistent since `Σ O(k^{−3/2})e^{−sk}/k = O(|s|)`.
- **Eq (5)** `1−F(s)=(μ₋w/σ)[1+γw/6+B(s)+O(|s|)]` — I rechecked the assembly:
  `(1−e^{−s})^{1/2}=√s(1−s/4+…)` with `s=w²/2`, the exponent's `√s` coefficient
  gives `μ₋/σ`; the stopped exponential martingale fixes the leading constant
  (`1=Ee^{−sT₋+λH₋}` ⇒ `1−F=λA₁+λ²A₂/2+O(|w|³)` — the `O(|w|³)` is the
  exponential-series remainder, `λ²A₂/2=O(s)` kept explicitly) and yields
  `A₁(s)=μ₋[1−δ₋w/σ+B(s)+O(|s|)]`.
- **Eq (6)** `(1−Ee^{−sT₋−νH₋})/ψ'(ν)=(1/μ₊)[1−Kw+B(s)+O(|s|)]` — verified the
  algebra: numerator `=(λ+ν)A₁+(λ²−ν²)A₂/2+O(|w|³)` (using `1−F=λA₁+λ²A₂/2`),
  and `λ²−ν²=(λ−ν)(λ+ν)=O(w³)` since `λ−ν=O(w²)`, `λ+ν=O(w)`; dividing by
  `ψ'(ν)=σw(1+γw/3+…)` gives constant `2μ₋/σ²=1/μ₊` and the `w`-coefficient
  `−δ₋/σ−γ/3=−δ₊/σ` **exactly** via `δ₊−δ₋=σγ/3`. The "skew term converts
  δ₋ to δ₊" remark is correct.

### §2 Local inversion (166–235) — MIXED: representation standard, contour ARGUED
- The two-variable inversion formula for `q_m(0,z)` (Fourier on the time-`m`
  coset + first-exit decomposition, integrand
  `(1−Ee^{−sT₋−vH₋})/(1−e^{−s}M(v))`) is a standard fluctuation representation
  of the killed pinned kernel; the pole structure is right.
- **Contour justification (188–204): ARGUED.** Verified ingredients:
  `|M(it)|<1` on `Im v∈(−π,π)\{0}` (two-point walk, span 1); near `(s,v)=(0,0)`
  the only zeros of `1−e^{−s}M(v)` are the branches `ν(s)` (right) and
  `−λ(s)` (left); the residue picks up `1/ψ'(ν)` with the sign they state;
  the cancellation of horizontal pieces "after time inversion" via
  `v→v+2πi` periodicity of `e^{−vz}E[e^{vS_m};T₋>m]` (since `S_m−z∈ℤ`) is a
  correct and non-obvious point. **Gap:** the claims that "depths exist by
  compactness," that displaced vertical/horizontal pieces are exponentially
  small in `z`, and that the complementary arc crosses no pole are asserted,
  not proved — the zero-free region of `1−e^{−s}M(v)` off the small arc and
  the uniform exponential bounds need ~a page of detail a referee would want.
- **Four-term inverse-Laplace identification (212–228): VERIFIED EXACTLY.**
  Inside the transform: `e^{−uw}[1−Kw+(γuw²)/6+B(s)]` with `u=z/σ`,
  `w=√(2s)`, `h_t(u)=u(2π)^{−1/2}t^{−3/2}e^{−u²/2t}=L⁻¹{e^{−u√(2s)}}`.
  - `e^{−uw}→h_m`; `−Kwe^{−uw}=K∂_u e^{−uw}→K∂_u h_m`;
    `(γu/6)w²e^{−uw}=(γu/6)∂²_u e^{−uw}→(γu/6)∂²_u h_m`. ✓
  - `B(s)e^{−uw}`: termwise, `(1−e^{−sk})e^{−uw}` inverts to
    `h_m(u)−h_{m−k}(u)`, and the **exact identity**
    `G_ζ(k/m)=1−h_{m−k}(u)/h_m(u)` holds because
    `h_{m−k}/h_m=(m/(m−k))^{3/2}exp[−u²k/(2m(m−k))]` with `u=√mζ` reproduces
    `(1−k/m)^{−3/2}exp[−ζ²(k/m)/(2(1−k/m))]` (and `G_ζ=1`, `h_{m−k}=0` for
    `k≥m`). So the `B`-term gives **exactly** `h_m(u)·A_m(ζ)`, not just
    asymptotically. ✓ (This is the cleanest part of the whole proof.)
- Omitted-integrand bound `Ce^{−cu√|s|}|s|(1+u√|s|)²` on the small arc and its
  `O(m⁻²)` integral — consistent: `O(|s|)`-type terms invert to `O(m⁻²)`
  absolute in `q_m`, i.e. `O(m⁻¹)` relative after dividing by `p_free~m^{−1/2}`
  — matching the claimed bracket remainder. Uniformity in `ζ` on compacts is
  plausible since `u≍√m` throughout.
- Quotient to (1): skew term relative to `h_m` is
  `γ(ζ³−3ζ)/(6√m)` — the free binomial Edgeworth term, cancels in `U`;
  `K∂_u h_m/h_m=K(1/ζ−ζ)/√m`-type term gives the `−Kζ/√m` bracket after
  factoring `1+δ₊/z`. I rechecked this algebra — consistent.

### §3 Arithmetic bottleneck (237–295) — ARGUED-SOUND
- `D_p(N)=1+Σ_{Q_j≤N}√min(N,Q_{j+1})/Q_j`; claims `A_m=O(D_p(m)/m)` and
  `D_p(m)=o(√m)`.
- **Weight bound verified:** on dyadic `L≤k<2L`, sup+variation of
  `k^{−3/2}G_ζ(k/m)` is `≤C min(L/m,1)L^{−3/2}`. This uses
  `G_ζ(t)~(ζ²−3)t/2` as `t→0` (so for `k≪m` the weight is `~k^{−1/2}/m`,
  giving `L^{−1/2}/m=(L/m)L^{−3/2}`) and `G_ζ=1` for `k≥m`. I verified this
  is correct — an easy place to get wrong, and it is right.
- Denjoy–Koksma block bound `C Var(f)B(L)`, `B(L)=Σ_{Q_j≤L}min(L,Q_{j+1})/Q_j`
  (cited to arXiv:1705.10550 (6)–(8)) — standard form; "same bound for any
  initial phase and either rotation direction" is the correct DK robustness.
- `D_p(m)=o(√m)` by dominated convergence with summable majorant `Σ1/Q_j`
  (`Q_j` grows at least Fibonacci-exponentially) — I verified the argument.
- For our `p`: `μ_irr(log2/log3)≤3` is cited to a **specific preprint**
  (Chudnovsky, arXiv:2610.28079, Thm 11.1) — an external dependency the audit
  cannot independently confirm, but only used to get `D_p=O(m^ε)`, which is
  all that's needed qualitatively. The file is careful to note this gives
  `A_m=O(m^{−1+ε})`, **not** `(2)` — honest bookkeeping.
- "First 219 terms of `Σ√Q_{j+1}/Q_j` sum to ≈4.849" — appropriately flagged as
  not proof about the tail.

### §4 Renewal remainder (297–435) — ARGUED (structure sound, constants loose)
- `V_+(z)=Σ_{j≥0}Pr(H_{+,1}+…+H_{+,j}≤z)` incl. atom at 0; two-term renewal
  `V_+(z)=(z+δ₊)/μ₊+R(z)`, `R=o(1)`. **I verified the shift is consistent:**
  for nonarithmetic renewal `U(t)=t/μ+(E[H²]/(2μ²)−1)+o(1)`; adding the `j=0`
  atom contributes `+1`, giving constant `E[H²]/(2μ²)=δ₊/μ₊`, i.e.
  `V_+(z)=(z+δ₊)/μ₊+o(1)`. ✓
- Meromorphic argument that the remainder has no `d/z` term (would give a log
  in the Laplace transform; `1/[v(1−Ee^{−vH₊})]` is meromorphic at 0 for
  bounded `H₊`) — correct.
- `R(z)=O(D_p(z²)/z)` (10) via the boxed bound (11):
  `|μ₊R(z)|≤min{a, 40aB_0/z+86L_p(z²/36)}`, `B_0=√(π/8)/σ`,
  `L_p(t)=Σ_j min(1,Q_{j+1}/t)/Q_j`.
- **Proof structure verified:** `r(y)=μ₊R(y)` harmonic for `y≥a` with
  `|r|≤a` (Wald overshoot); the exact averaging identity
  `∫_0^a Pr(H₊>t)r(z−t)dt=0` for `z≥a` (partition into renewal intervals —
  correct); exponential maximal inequality for the stopped walk; the centered
  binomial mass `P_n^*` and `‖P_{n+1}^*−P_n^*‖₁≤3π/(2n)`; circle variation
  `≤6`; Abel summation giving `M_*(z)≤36aB_0/z+72L_p(z²/36)+4e^{-6}M_*(z/4)`;
  induction constants check out arithmetically (`36+16e^{-6}·40<40`,
  `72+64e^{-6}·86<86`). The `L_p` tail `≤4/Q_j` uses `Q_{j+2}≥2Q_j` — correct.
- **Minor unverified steps:** the bound `‖ΔP_n‖₁≤2B_0/√n` cites
  `mathSUB/two-point-bridges.md` (4) (external file); "the block bound in Section 3
  holds with constant 1" is argued in one sentence; and **`μ₊≥pa=σ²`** (used
  to divide (11) into a bound on `R`) is asserted without proof — numerically
  true (`μ₊=0.288>σ²=0.233`) and would follow from `μ₊μ₋=σ²/2` plus `μ₋≤1/2`,
  but that itself needs an argument. Since the constants are "deliberately
  loose," (10) holds regardless with a different constant — a small gap, not
  a hole.
- Consequence stated correctly: relative to `V_+(z)/m` the bracket picks up
  `−μ₊R(z)/(z+δ₊)`; discarding both arithmetic terms costs `O(D_p(m)/m)`.

### §5 Computing the constants (437–468) — VERIFIED
- `μ₊` series from (3)+(5) — standard fluctuation-series evaluation. ✓
- `δ₊` series: differentiate the ascending WH log factor in the height
  variable; uses the **binomial identity**
  `E[S_k⁺]/k = σ²Pr(Bin(k−1,p)=⌊kp⌋)` — **I verified this identity exactly**
  for `k=1,…,100` (agreement to ~1e-17); it is a classical binomial
  overshoot identity. The stopped upward martingale giving
  `1/ν(s)−δ₊+O(√s)` is standard.
- Reported values `μ₊=0.28842998`, `δ₊=0.16828278`, `K=0.34873429` —
  **all confirmed independently** (see Constant reconciliation below).
- Bridge recursion `u_{m,j}=1_{j>mp}[(j/m)u_{m−1,j−1}+(1−j/m)u_{m−1,j}]` is a
  correct alternative check (Doob-transform of the killed chain).

### §6 When can the arithmetic term be dropped (470–561) — ARGUED-SOUND
- Claim: for either prefactor `(z+δ₊)/(mμ₊)` or exact `V_+(z)/m`, "clean"
  (i.e. (1) with `A_m` omitted, `O(m⁻¹)` bracket) ⟺ condition (2).
- **Necessity `clean⟹(2)`:** the `F_T(t)=t^{−3/2}[G_{2T}−λ_TG_T]` test with
  `λ_T=(4T²−3)/(T²−3)` cancelling linear terms at 0 (`F_T=O_T(√t)`, integrable
  BV) is a correct construction; `∫t^{−3/2}G_ζ=√(2π)(ζ−1/ζ)` and
  `I_T~−2√(2π)T` I verified. The key estimate (12)
  `(m/g)[A_m(2T)−λ_TA_m(T)] = s_jI_TD/2+O(D)+O_T(1/D)` with `T`-independent
  `O(D)` constant is argued via `b_k→d_k` replacement costs, Riemann sums, and
  Abel on dyadic blocks — the argument is compressed but each piece is the
  same DK/Abel technology verified in §3–§4. The contradiction (`D→∞` growth
  vs clean `O_T(1)` bound, then `T→∞`) is logically valid; the renewal-prefactor
  variant uses (11) to get `|r(z)|≤C_p/q` — I traced this and it is consistent
  (`z²/36≥Q` for `m=Q`, `z~σ√QT`, `L_p(Q)=O(1/q)`).
- **Sufficiency `(2)⟹clean`:** under (2), `S_b(N)=Σ_{k≤N}b_k/√k` bounded;
  writing `A_m∝Σ(b_k/√k)·w(k)` with `w(k)=k^{−1}G_ζ(k/m)=O(1/m)` of bounded
  variation gives `A_m=O(1/m)` — I verified this summation-by-parts step
  (the weight is `O(1/m)` because `G_ζ(k/m)~k/m` for `k≤m`). And (2)⟹(14)⟹
  `Q_{j+1}=O(Q_j²)`⟹`R=O(1/z)` makes the prefactors interchangeable. The
  logical chain has no circularity I could find.
- (13) `mA_m/g=(ζ²−3)/2·S_b(m)+O(1)` — verified the setup (`f(t)=G_ζ(t)/t`,
  `f(0)=(ζ²−3)/2`); the `O(1)` error via dyadic bounds is argued, same
  technology as (9). Choosing `ζ→2` makes the coefficient `1/2≠0`, giving
  necessity of (2).

### §7 Equivalent test via convergents (563–628) — ARGUED (counterexample verified)
- (14) `sup_J|Σ_{j≤J}s_j√Q_{j+1}/Q_j|<∞` ⟺ (2); the block estimate (15)
  `Σ_{M(q)≤k<n}b_k/√k = q^{−1}∫b(s_jdx)x^{−1/2}dx+O_p(q^{−1/4})` is the crux —
  a rotation-equidistribution statement over convergent blocks; the proof
  (freeze `kp=kP_j/q+s_jdk/q`, multiplication identity for fractional parts,
  exceptional blocks near `l/d`, Abel with block bound) is **the most
  compressed unverified estimate in the file** — plausible and consistent with
  the machinery, but a referee would want it expanded.
- `c_*=∫_0^∞b(t)t^{−1/2}dt>0` — verified (`∫_0^1(½−t)t^{−1/2}dt=1/3`, and each
  unit interval contributes positively by antisymmetry + decreasing weight).
- **Counterexample verified logically:** partial quotients `a_{j+1}=Q_j` on one
  parity, `1` on the other ⇒ `Q_{j+1}≤2Q_j²`, `μ_irr=3`. Since convergent signs
  alternate (`s_j=(−1)^j`-type), the `~±1`-magnitude terms on the big-jump parity
  are **same-signed**, so (14)'s partial sums are unbounded ⇒ (2) fails ⇒ clean
  fails — even though `R(z)=O(1/z)`. This correctly demonstrates the Diophantine
  condition is not implied by exponent `≤3` or by height-renewal control alone.
  (I initially misread the sign alternation; on rechecking, same-parity `s_j`
  are indeed constant-sign, so the counterexample is valid.)

### §8 Finite enclosure for `δ₊` (630–719) — REPRODUCED
- `b_N^*=Σ_{Q_j<N}⌊(Q_{j+1}−1)/Q_j⌋`, `d_N=(1−2p)/6−σ²Σ_{k≤N}w_k+c(2√N+1/(3√N))`,
  `w_k=Pr(Bin(k−1,p)=⌊kp⌋)`, error bound (16)
  `|δ₊−d_N|≤(c/N^{3/2})(7+(b_N^*+2)/(4σ²))`.
- **I reproduced the computation in float64:** the ratio recurrence
  `w_{k+1}/w_k` (cases `j_{k+1}=j_k+1` vs `j_k`) matches exact binomial pmf to
  ~1e-10 relative at `k=301994`; `Σ_{k≤301994}w_k=907.73529853035620` vs file's
  `907.73529853037814–815` (their 10³⁵ fixed-point vs my float64 — agreement
  ~2e-11); `d_N=0.1682827802` vs file `0.16828278017588–89`; my `b_N^*=47` vs
  their 46 (immaterial — shifts the error bound by ~1e-10); final boxes
  `δ₊∈[0.1682827110,0.1682828493]`, `K∈[0.3487341502,0.3487344368]` match the
  file's `δ₊∈(0.1682827122,0.1682828481)`, `K∈(0.3487341527,0.3487344342)`.
- The (16) proof ingredients are standard: Stirling expansion of `w_k` with
  `|e_k|≤10/k²`, the periodic `B_2(t)=t²−t+1/6` (mean 0, variation 1/2) tail via
  `b_N^*`, zeta-tail `|Σ_{k>N}k^{−3/2}−2/√N|≤N^{−3/2}`, trapezoidal error for
  `Σk^{−1/2}`. Sound interval-arithmetic structure.

### §9 Literature scope (721–752) — VERIFIED (one algebraic check)
- DTW (arXiv:2412.09145) Thm 1+Cor 4 for integer-valued maximal-span-1 walks —
  correctly noted as **not directly applicable** (our walk is on the affine
  lattice `ℤ−mp`, increments not integer-valued). Honest scoping.
- Doob-chain asymptotic `(P^h)^m(0,z)~√(2/π)/(σ√m)·ζ²e^{−ζ²/2}` — **I verified
  algebraically** from (1) + `h(z)~z/μ₋` + `μ₊μ₋=σ²/2` + free atom
  `(2πσ²m)^{−1/2}e^{−ζ²/2}`: the product gives exactly the stated form.

### §10 Bounded-start extension (754–836) — ARGUED (external dependency)
- (17) `U_x(m,z)=h_>(x)(z+δ₊)/(mμ₊)[1−(K+x/σ)ζ/√m+A_{m,x}(ζ)+O(m⁻¹)]`.
- The `F_x(s,v)=Σe^{−sk}∫_{[0,x)}e^{v(x−u)}A_k^-(du)` multiplier is the correct
  device (splitting at the unique minimum + time reversal); the claim it is
  entire in `v` and bounded in the §2 strips via `ΣA_k^-=dV_-` is plausible.
- **External dependency:** the unmarked bounded-pin estimate
  `A_k^-([0,x))=gk^{−3/2}P_x(kp)+O(k^{−5/2+α})` is cited to §1–2 of
  `mathSUB/irrational-bridge-ratio.md` — a different file not audited here; the `α<1/2`
  and summable-first-moment claims are taken on faith.
- The `b(kp)→b(kp−x)` phase shift, the `P_x(t)−I_x=∫[b(t−u)−b(t−x)]dV_-(u)`
  identity, and the free-atom correction `1+xζ/(σ√m)` are all plausible; the
  `O_x(m⁻¹)` claim for fixed `x∈ℤ+pℤ` is asserted. ARGUED — least-verified
  section, appropriately flagged as an extension.

---

## 2. Constant reconciliation (the important correction)

| quantity | file value | scratch `Hplus_first.npy` | my exact DP (T=4·10⁵, 1/√T tail fit) | §8 series (my float64 replay) |
|---|---|---|---|---|
| `μ₊=E[H₊]` | 0.28842998 | 0.2894359255 (biased) | **0.28842998** (diff 1e-9) | — |
| `δ₊=EH²/2EH` | 0.16828278 | 0.1685245754 (biased) | **0.16828279** (diff 1e-8) | 0.1682827802 |
| `K=δ₊/σ` | 0.34873429 | 0.349235 (biased) | — | 0.3487341502–0.3487344368 |

- **DP details:** exact killed-walk DP tracking `dist[j]=P(S_t=j−tρ≤0, T₊>t)`;
  crossing at `t→t+1` only when `⌊(t+1)ρ⌋=⌊tρ⌋`, flux `ρ·dist[⌊tρ⌋]`,
  height `h=(⌊tρ⌋+1)−(t+1)ρ=a−{tρ}` — the correct strict overshoot. Partial
  moments `S1(T)=E[H₊1_{T₊≤T}]`, `S2(T)=E[H₊²1_{T₊≤T}]` fit
  `E−C/√T` with `C1≈0.08024`, `C2≈0.01896` (consistent across three dyadic
  intervals) ⇒ `E[H₊]=0.28842998`, `E[H₊²]=0.09707560`, `δ₊=0.16828279`.
  Survival mass `P(T₊>T)≈0.4769/√T` confirmed (`1−M`·√T constant).
- **Why `Hplus_first.npy` is corrupted:** 63.6 % of its 595457 "heights" equal
  exactly `a=0.3690702464`; true `h=a−{tρ}<a` strictly. The non-atom values
  look like genuine `a−{tρ}` heights, so the artifact is an atom at the cap —
  consistent with a generation bug (e.g. crossing detected late / height
  clipped), not with the walk. Any `V_asc` built from it inherits the bias.
- **Eq (1) spot-check (script `scratch/audit_eq1.py`, data
  `slc_rows_100k.npz`):** `U=q_m/p_free` at 246 compatible diffusive pins,
  `m∈[2·10⁴,10⁵]`, `ζ∈[0.45,2.3]`. With the **file's** constants the bracket
  residual `E` has `mean|E|·m≈0.33`, `E·m` roughly constant ≈−0.29 with
  ζ-structure — i.e. a genuine `O(m⁻¹)` remainder. With the **biased**
  constants residuals are ~200× larger (`E·m≈209`) — decisive.
  Including `+A_m` in the bracket cuts residual rms ~25× and the regression
  coefficient on `A_m` is ≈0.99 — the arithmetic term is real, correctly
  signed and normalized.
- **Eq (4) spot-check:** `Pr(S_k<0)−½` matches the file's
  `(b_k/σ+γ/6)/√(2πk)` to rel. err 1e-4 (k=5000) → 1e-8 (k=30000).

---

## 3. Gap list — what a referee would still want

1. **§2 contour (188–204):** the zero-free region of `1−e^{−s}M(v)` away from
   `(0,0)`, simplicity of the `ν(s)` pole, and exponential smallness of all
   displaced contour pieces are asserted "by compactness." Standard technique,
   believable, but ~a page of estimates is missing. *Risk: low.*
2. **§4 bound (11):** several one-line steps — `‖ΔP_n‖₁≤2B_0/√n` (external cite),
   block-bound constant 1, circle variation ≤6, and `μ₊≥σ²` — are asserted.
   Constants are deliberately loose so qualitative (10) is safe. *Risk: low.*
3. **§6 (12),(13) and §7 (15):** the Diophantine isolation/equidistribution
   estimates are the technical heart and are presented in compressed form.
   I verified the logical structure and the counterexample, but not every
   `O(·)` bookkeeping. *Risk: moderate — the most likely place for a hidden
   error, though nothing found.*
4. **§10:** relies on an un-audited estimate in `mathSUB/irrational-bridge-ratio.md`
   §1–2 and asserts phase-uniformity of (9) for general `x`. *Risk: moderate
   for the extension only; (1) itself unaffected.*
5. **Uniformity in ζ:** all big-O terms are claimed uniform on compact
   subintervals of `(0,∞)`; consistent throughout, and `u≍√m` keeps the
   contour bounds uniform, but the `O(m⁻²)` `q_m` error's ζ-uniformity is
   asserted rather than tracked. *Risk: low.*
6. **External citations:** `μ_irr(log2/log3)≤3` rests on a specific preprint
   (Chudnovsky arXiv:2610.28079); the "first 219 terms ≈4.849" is honestly
   flagged as non-proof. *Risk: none for correctness — only used qualitatively.*

**No circular reasoning found.** §4's renewal analysis, §5's series, and §8's
enclosure are independent of (1); §6–§7 consume only (1),(9),(10),(11);
§10 consumes §1–§2 plus an external note. Uniformity claims are consistent.

---

## 4. Bottom-line verdict

**The derivation is correct in every component I could check independently,
and equation (1) is numerically confirmed to its claimed precision — including
the arithmetic term `A_m`, which is real and correctly normalized.**

- Eq (3) WH identity: standard, correct. Eq (4) Edgeworth endpoint: verified.
- §2 four-term inversion: the `B(s)→A_m` identification is *exact*; contour
  deformation is argued but standard.
- §3 DK bounds: correct structure, weight bound verified.
- §4 renewal remainder: harmonic-induction argument sound; constants loose but
  the induction arithmetic checks.
- §5/§8 constants: **fully confirmed** — `μ₊=0.28842998`, `δ₊=0.16828278`,
  `K=0.34873429` all reproduced by an independent exact DP (to ~1e-8) and by
  replaying §8's enclosure.
- §6–§7 Diophantine equivalence: logically sound; counterexample valid.
- §9–§10: scoping honest; extension argued.

**Caveat for the record:** this is a derivation *note*, not a self-contained
journal proof — the analytic estimates in §2, §4, §6–§7 are compressed to the
level where a specialist can fill them but a line-by-line verification would
take real work. Nothing found contradicts them. **Verdict: PROVED modulo the
compressed analytic estimates; no fatal flaw; constants and formula confirmed.**

**Action item for the parent/user:** discard `scratch/Hplus_first.npy`-derived
constants (`μ₊=0.2894359`, `δ₊=0.1685246`, `K=0.349235`) and any `V_asc`
built from it; use the file's `μ₊=0.28842998`, `δ₊=0.16828278`,
`K=0.34873429` (or the §8 enclosures).
