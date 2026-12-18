# R1c — UNIFORMITY MEMO: the triangular array σ_k → ρ

(Subagent 73f1c3b6 analysis; memo written by parent. Read-only investigation.)

## 0. The question
The certificate needs `|A(k)−A_inf| ≤ C·k^{−γ}` UNIFORMLY over records `(k,d)`.
The walk law changes with k via `σ_k = d/k → ρ = 1/α`. This memo states the
required uniformity precisely and selects the proof route.

## 1. What exactly must be uniform

### 1.1 The objects
At record (k,d): T-walk `T_n = k w_n − n d`, steps {−d, +(k−d)}, P(up)=σ_k,
zero-mean, span gcd(d,k)=1, killed at T≤0. Scaled: `V_n = w_n − nσ_k` on the
rotating coset `Z − nσ_k`, steps {−σ_k, 1−σ_k}.

### 1.2 σ_k is O(1/k)-close to ρ — but NOT a small pathwise perturbation
Since `k = ⌈dα⌉` (upper record), `dα − k ∈ (−1,0]`, hence

    σ_k − ρ = (dα − k)/(kα) ∈ (−1/(αk), 0],   |σ_k − ρ| ≤ 1.58/k.   (1)

The linear boundary `tσ_k` deviates from `tρ` by `t·|σ_k−ρ| ≤ t/(αk)` — O(1)
in scaled height at t ~ k (up to ~1.58). The σ_k-walk converges in LAW to the
ρ-walk but finite-k boundaries differ by O(1) at late times — a true
triangular array, not a perturbative regime. Endpoint clearances DO converge
fast: `x_s^{σ_k} = σ_k(s+1) − 2 = x_s^ρ + O(1/k)`.

(NB: for genuine CF *convergents* the best-approximation property improves this
to |σ_k−ρ| = O(1/k²); the O(1/k) bound is the safe uniform one over the
semiconvergents that also occur among records. Either rate fits the margin —
see §4.)

### 1.3 The required statements (minimal sufficient set)
(U1) Survival asymptotic with uniform relative error: there exist explicit
     δ>0, n_0, C', and explicit functions c(σ)>0, V_σ(x) such that for all
     σ ∈ [ρ−δ_0, ρ], x ∈ [0, X_edge] (X_edge ~ 5 suffices — the twist F lives
     on O(1) heights), n ≥ n_0:

         P_x^σ(τ > n) = c(σ)·V_σ(x)·n^{−1/2}·(1 + R),   |R| ≤ C' n^{−δ}.   (*)

(U2) Uniformity of the constants: c(σ) → c(ρ) and V_σ(x) → V_ρ(x) as σ→ρ,
     with an explicit modulus of continuity (Lipschitz suffices; see §3).

(U3) Assembled: |Φ_{k,s} − L_s| ≤ K_s/k with K_s independent of k and s in
     {3..15}; then |A(k)−A_inf| ≤ (Σ_s|w_s|·K_s)/k.

### 1.4 Why (*) and not just two-sided Θ-bounds
The 1/k mechanism is the survival RATIO (RATE_LEMMA_PROOF §1.4c):
    P_x(τ>L−t)/P_{x0}(τ>L) ~ [V(x)/V(x0)]·(1 + t/(2L) + O(L^{−2})).
c(σ) CANCELS in the ratio — but only if a single asymptotic constant exists
with relative error →0. Two-sided bounds `c_low V n^{−1/2} ≤ P ≤ c_high V
n^{−1/2}` alone bound the ratio in a constant band — they do NOT give
|Φ−L| → 0. One needs (*) with relative error o(1), and polynomial error
|R| ≤ C'n^{−δ} for the γ=δ rate claim. Additionally, the x<1 lattice-scale
oscillation (survival_findings §3) means the FULL survival function must be
controlled — a smooth-V-only estimate fails at edge heights.

## 2. Route comparison

### 2.1 Strong approximation (KMT) — necessary tool, insufficient alone
Komlós–Major–Tusnády (1975 I; 1976 II): for iid zero-mean increments with
finite mgf, couple S_n to σW(n) with

    P(max_{j≤n} |S_j − W(σ²j)| > C(log n + x)) ≤ K e^{−λx},

O(log n) a.s. — optimal; the two-valued law satisfies the mgf condition
trivially (bounded). Constants C,K,λ depend on F through exponential moments;
uniform over σ ∈ [ρ±δ] since sup_σ E e^{η|X_σ|} < ∞.

DOES the killed/survival functional transfer? Partially:
    P_x(τ_S>n) = P(min_{j≤n} S_j > −x)
and min is 1-Lipschitz in sup-norm, so P_x^σ(τ>n) is bracketed between BM
survivals at heights x ± O(log n). Since BM survival ~ x/(σ√(2πn)), the
bracket is USELESS for x=O(1) (shift exceeds the height) and useful only for
x ≫ log n. This is intrinsic: path coupling cannot see O(1) heights. The
standard fix (Grama–Xiao, Denisov–Wachtel proofs) supplements coupling with
ballot/harmonic corrections in the boundary layer — i.e. one re-derives the
fluctuation factorization anyway. CONCLUSION: KMT is the engine for the
bulk/ballistic regime; it does not deliver (*) at edge heights by itself.

### 2.2 Direct fluctuation theory — RECOMMENDED (exact, explicit, uniform)
For EVERY σ the T-walk is a fixed integer-lattice zero-mean two-valued walk;
Spitzer–Baxter is EXACT (VERIFIED numerically this session —
scratch/survival_findings.md "Spitzer survival GF"):

    Σ_n q_n^σ z^n = exp( Σ_k z^k p_k^σ / k ),   p_k^σ = P(Bin(k,σ) > kσ).

Uniformity follows from three explicit ingredients:

  (a) Uniform Berry–Esseen: |p_k^σ − 1/2| ≤ C_BE·β_3(σ)/(σ_σ³ √k) with
      absolute C_BE (Shevtsova 0.4748 / classical 0.56); β_3(σ), σ_σ² =
      σ(1−σ) are continuous and bounded away from degeneracy on [ρ±δ].
      ⇒ |p_k^σ − 1/2| ≤ C/√k uniformly.
  (b) GF structure: q-GF = (1−z)^{−1/2} H_σ(z), log H_σ(1) = Σ_k (p_k^σ−1/2)/k
      converges uniformly in σ (terms bounded by Ck^{−3/2} — dominated).
      Effective singularity analysis (transfer theorem with constants) gives
      q_n^σ = e^{h_0(σ)} π^{−1/2} n^{−1/2}(1 + O(n^{−δ})) with σ-uniform
      O-constant. The a_k = p_k^σ −1/2 have an Edgeworth/lattice-expansion
      a_k = −(δ_k−1/2)/(σ_σ√(2πk)) + O(k^{−3/2}...), δ_k = ⌊kσ⌋+1−kσ ∈(0,1]
      — oscillatory but uniformly bounded.
  (c) Height-started version: P_x^σ(τ>n) via the same GF with the
      σ-dependent ladder-renewal factorization — V_σ(x) replaces the free
      normalization; same uniform error.

  (d) Continuity in σ of V and c: the strict ascending ladder height
      H⁺_σ < 1−σ ≤ 1 — UNIFORMLY BOUNDED support. Its Laplace transform
      ψ_σ(λ) = 1 − exp(−A_σ(λ)), A_σ(λ) = Σ_k (1/k) E[e^{−λ S_k^σ}; S_k^σ>0]
      has every summand smooth in σ, dominated uniformly (bounded steps give
      exponential decay for λ ≥ λ_0 > 0; near λ=0 the uniform BE bound
      controls E[S_k^σ>0] terms). Hence A_σ(λ)→A_ρ(λ) uniformly on compact
      λ-sets, F_σ ⇒ F_ρ weakly with all moments converging, and
      V_σ(x) = Σ_{k≥0} F_σ^{*k}([0,x]) → V_ρ(x) uniformly on compact x-sets
      (renewal mass on [0,x] ≤ x/E[H⁺_σ] + 1, E[H⁺_σ] bounded below).
      STRONGER: everything is differentiable in the scalar σ with explicit
      binomial-series derivatives ⇒ V_σ(x) is Lipschitz in σ with computable
      constant; likewise h_0(σ), c(σ). So (U2) holds with an EFFECTIVE
      modulus |V_σ(x) − V_ρ(x)| ≤ L_V(x)·|σ−ρ| = O(1/k) by (1).

### 2.3 Reformulation in w-coordinates (fixed walk, moving boundary)
The w-walk is a FIXED lazy Bernoulli walk (increments {0,1}, span 1) for
every record — only the linear killing boundary tσ_k moves. Uniformity over
a convergent family of boundaries for a fixed law is strictly weaker than
uniformity over laws; any proof of (U1) may as well be phrased this way to
shorten the triangular-array bookkeeping.

### 2.4 Triangular-array citations (use with care)
- arXiv:2609.02257 "Aperiodic random walks: uniform estimates, local limits
  and invariance principles" — proves uniform survival two-sided bounds
  (c/√n ≤ u_{N,n} ≤ C/√n), uniform convergence √n u_{N,n} → κ_N, killed
  LLTs and conditioned-bridge IPs for triangular arrays with uniform
  exponential tails. HYPOTHESIS GAP: its uniform strong-aperiodicity (A4)
  fails for the T-walk (periodic with period k: |φ(2π/k)| = 1). Cite for
  methods/medium grid, not verbatim.
- arXiv:2005.00240 "First-passage times for random walks in the triangular
  array setting" — uniform persistence lower bounds for arrays; safely
  citable.
- Grama–Xiao meander Berry–Esseen (Thm 2.7): rate ρ ≤ δ/(20+8δ) ~ n^{−1/12}
  — cited literature gives a much slower PATH rate than O(1/√k). The
  endpoint (de Moivre–Laplace) is O(1/√k) but survival is a path functional;
  no cited theorem gives O(1/√k). Fast rate comes only from 2.2.

## 3. Recommended route: 2.2 phrased as 2.3 (hybrid-lite)
Prove, for the fixed Bernoulli w-walk above the moving boundary tσ:

    P_x^σ(τ>n) = c(σ) V_σ(x) n^{−1/2} (1 + O(n^{−δ})),  δ=1/2 or 1,

via the σ-family of exact Spitzer GFs, with ALL σ-dependence controlled by
explicit Lipschitz bounds (U2). Then continuity plus |σ_k−ρ| ≤ 1.58/k gives
P_x^{σ_k}(τ>n) = c(ρ) V_ρ(x) n^{−1/2}(1 + O(1/k) + O(n^{−δ})) — uniformity
is automatic and the σ_k-correction is itself O(1/k), consistent with the
measured γ=1 mechanism.

Key theorems to cite:
- Spitzer/Baxter factorization (Feller XII.7; or the Lean
  wiener_hopf_ballot_weight_identity for the local version).
- Berry–Esseen with absolute constant (Shevtsova, or any effective DL).
- Renewal theorem for ladder heights (Feller XI.1/XI.9; Bertoin–Doney).
- Doney, "Local behaviour of first passage probabilities" (arXiv:1006.5316):
  P(T_x>n) ~ U(x) n^{−ρ} L(n) — the exact form of (*), ρ=1/2 here.
- Vatutin–Wachtel 2009 / Bryn-Jones–Doney 2006 (conditioned-walk LLT,
  harmonic function V).
- KMT I/II (1975/76) — only if the bulk-coupling supplement is kept.
- Triangular-array persistence: arXiv:2005.00240 (safe); arXiv:2609.02257
  (methods; A4 caveat).

## 4. Difficulty and constants — honest assessment
- No open problem: bounded write-up. The genuinely technical content is
  (a) the effective transfer bound for H_σ (must track constants through
  singularity analysis — routine but tedious, ~dozens of inequalities);
  (b) the x<1 lattice regime, handled automatically by the exact-GF route
  (the σ_k-walk's V is on integers — no smoothing needed).
- Explicit constants: feasible. Every quantity is a convergent series of
  binomial coefficients with σ-uniform tails. The cheapest effective version
  uses Lipschitz-in-σ bounds so only σ=ρ objects need exact evaluation.
- Margin: at γ=1, C_max ~ 2e5 vs C_emp ~7 (~3e4× headroom); at γ=1/2,
  C_max ~30 (4e3×); even γ=1/4 gives ~250×. The proof needs only
  correctness — constants may be ~10^4 off.
- Risk: the only real risk is tracking the O(1) oscillatory term
  δ_k(σ) = {−kσ} in p_k^σ through the GF — it is bounded and its
  contribution to Σ a_k/k converges uniformly (|a_k| ≤ C/√k ⇒ tail
  Σ_{k>n}|a_k|/k ≤ 2C/√n), so it costs at most a δ=1/2 remainder.
- Estimated effort: a focused technical chapter, not a research problem.

## 5. Numerical checks — see r1c_uniformity_check.py
[run pending; expected signatures:
 (i) |a_k^σ|√k bounded by ~0.3 uniformly in σ ∈ {records} ∪ {ρ±1e-3};
 (ii) q_n^σ(x)√n at x=1,2,n=12000 varies by <2% across records
      σ_149…σ_24727 and ρ;
 (iii) E[H⁺_σ] and V_σ(x) Lipschitz in σ: |V_σ(x)−V_ρ(x)| ≤ ~4x·|σ−ρ|;
 (iv) |σ_k−ρ| ≤ 1.58/k verified on the record table.]
