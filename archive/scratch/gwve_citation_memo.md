# GWVE citation memo — does the σ-chain map to a citable branching-process framework?

**Question.** The certificate needs `|Φ_{k,s} − L_s| ≤ K_s · k^{−γ}` with `γ ≳ 0.5`.
The σ-chain (Sturmian arity word `g_v ∈ {1,2}`, `σ₁ = 0`, `σ_{v+1} ∈ {0,…,σ_v+g_v−1}`)
was conjectured to be a Galton–Watson-type object so that a *citable* rate theorem —
above all Cardona–Tobón–Jaramillo–Palau, *"Rates on Yaglom's limit for Galton–Watson
processes in a varying environment"* (ALEA 21, 2024) — could deliver the rate.

**Short answer.** No ready citation delivers `γ ≥ 0.5`. The σ-chain is **not** a
GW/GWVE — it is the Łukasiewicz *available-slots* process of plane trees with a
*prescribed* (Sturmian) internal-arity sequence. The correct citable frameworks are
(i) prescribed-arity tree enumeration / Łukasiewicz-path combinatorics, (ii) the spine
viewed as an iterated random function / Markov chain in a quasi-periodic environment,
and (iii) the pgf operator cocycle over the Sturmian shift. Each gives *qualitative*
or *constant-environment* results; none gives the needed *effective* quasi-periodic
rate. Details below.

---

## 1. What the σ-chain actually is — a verified tree correspondence

`σ_v` is the number of **pending (unfilled) child-positions** when the depth-first
exploration of an ordered (plane) tree reaches its `v`-th internal node.

* Internal node `v` has `g_v` child-positions; each position is a leaf or the root of
  an internal subtree. Between internal node `v` and the next internal node `v+1`
  there are `L_v` leaf-visits, each consuming one pending slot.
* Pending-slot bookkeeping gives `σ_{v+1} = σ_v + g_v − 1 − L_v`. The number of
  successor states is `σ_v + g_v`; equivalently `σ_{v+1}` is uniform on
  `{0,…,σ_v+g_v−1}` in the *counting* (unweighted) transition — this is exactly the
  suffix-sum recursion `F_{v+1}(x) = (F_v(1) − x^{g_v}F_v(x))/(1−x)`.
* The count `C(m) = #σ-paths of length m` equals **the number of plane trees with `m`
  internal nodes in which internal node `v` (pre-order) has arity `g_v`**
  (`v = 1,…,m−1`; the last node's arity is free — the count is provably independent
  of it because `F(m,m,r) = δ_{r0}`).

**Verified numerically** (`scratch/gw_tree_test.py`, extended this session):

| check | result |
|---|---|
| `g ≡ c` constant, `c = 2,3`, `m ≤ 5` | `C(m)` = Fuss–Catalan `C^{(c)}_m = 1/((c−1)m+1)·binom(cm,m)` **exactly** |
| `g ≡ 2`, variable `m` | σ-path sequences coincide **exactly** with binary-tree "pending" sequences (Łukasiewicz encoding) |
| Sturmian word `g_v = 2 iff {α(v−1)} ≥ 2−α`, `α = log₂3` | `σ`-chain DP count == prescribed-arity tree DP count **for all `m ≤ 20`** (e.g. `m=20`: `C = 5,936,673`) |

Equivalently, `C(m)` counts **Łukasiewicz words whose nonzero increments are the
prescribed sequence `g_v − 1 ∈ {0,1}`** (leaves contribute `−1`). For `g_v ∈ {1,2}`
the internal increments are `0` or `+1`, so this is a *Motzkin-type* path with a
fixed sequence of up/level steps and free leaf (down) steps.

## 2. Why it is NOT a Galton–Watson / GWVE process

A GWVE is `Z_n = Σ_{i=1}^{Z_{n−1}} Y_{ni}` with `Y_{ni}` i.i.d. within generation
`n` — the population is a **sum of i.i.d. offspring**. Three independent
obstructions:

1. **Offspring is prescribed, not random.** The arity `g_v` is the `v`-th letter of a
   *deterministic* Sturmian word indexed by **pre-order position**, not by
   generation. It is not drawn from a per-generation offspring law, and it is not a
   property of the individual's type — it is a function of how many internal nodes
   preceded it.
2. **The transition is not an offspring sum.** `σ_{v+1} ~ Unif{0,…,σ_v+g_v−1}` is a
   *single* uniform draw on a state-dependent interval. A GW generation would give
   `σ_{v+1} = Σ_{i=1}^{σ_v} ξ_i` — for `σ_v = 2` that is a sum of two i.i.d. variables
   (triangular-type law), not uniform on `{0,…,g_v+1}`. Only the `σ_v = 1` slice
   coincidentally resembles a uniform offspring `{0,…,g_v}`.
3. **Children are leaf-or-internal, not i.i.d. reproducing units.** The leaf-count
   `L_v` between internal nodes is uniform on `{0,…,σ_v+g_v−1}` — state-dependent —
   not a binomial/offspring count.

The **only** GW link is a *counting identity at constant environment*: for `g ≡ c`,
`C(m)` = Fuss–Catalan, which is the enumeration underlying the Łukasiewicz–Dwass
correspondence between plane trees and critical-GW total progeny. That is an
*enumeration* identity (how many trees / how many excursions), not a *process*
identity — the σ-chain is the exploration walk of a **prescribed-arity** tree
ensemble, whereas a GW Łukasiewicz walk has i.i.d. increments `(ξ−1)`.

## 3. The Cardona–Tobón–Jaramillo–Palau citation — precise statement and verdict

*Reference:* Cardona-Tobón, Jaramillo & Palau, *"Rates on Yaglom's limit for
Galton–Watson processes in a varying environment"*, ALEA 21 (2024) 1–23,
arXiv:2305.11801. Companion monograph: Kersting & Vatutin, *Discrete Time Branching
Processes in Random Environment*, ISTE/Wiley 2017.

*What their framework allows.* GWVE **does** permit deterministic environments:
Kersting–Vatutin ch. 1 treats "offspring distributions [that] vary among the
generations but in a deterministic fashion … the model conditioned by its
environment." So "varying environment" per se is not the obstruction — the object
type is (§2).

*Their rate theorems (as extracted from arXiv:2305.11801v2).* With `f_n` the
offspring pgf, `μ_n = Π f'_k(1)`, `ν_n = f''_n(1)/f'_n(1)²`,
`ρ_{0,n} = Σ_{k<n} ν_{k+1}/μ_k`; critical GWVE (their Def. 1.9): `ρ_{0,n}→∞` and
`μ_n ρ_{0,n}→∞`; hypothesis `(⋆⋆)`: `f'''_n(1) ≤ c·f''_n(1)(1+f'_n(1))`.
- **Thm 1.3 (Kersting):** `Z_n/b_n | Z_n>0 ⇒ Exp`, `b_n = μ_nρ_{0,n}/2 ~ E[Z_n|Z_n>0]`.
- **Thm 1.4:** Wasserstein bound `d_W ≤ C(1/(μ_nρ_{0,n}) + r_n/ρ_{0,n})`.
- **Thm 1.5 / Cor 1.7 (bounded `s_n`):** `d_W ≤ C(log(μ_nρ_{0,n})/(μ_nρ_{0,n}) + 1/ρ_{0,n})`
  — for constant env this is `C·log n / n`.

*Why it does not apply — two independent reasons.*

1. **Object mismatch.** Our chain is not a GWVE (§2): there is no offspring
generating function `f_v`, hence no `μ_n, ν_n, ρ_{0,n}`, and hypotheses `(⋆⋆)` /
   criticality cannot even be *stated*, let alone checked.
2. **Observable mismatch.** Even for a genuine GWVE, their rate is a *Wasserstein
   bound on the normalized conditioned population* `Z_n/b_n | Z_n>0 → Exp` — a
   distributional Yaglom statement. What the certificate needs is a *second-order
   expansion of a quasi-stationary mean* (`μ_v = M(φ_v) + C(φ_v)/v + o(1/v)`), plus
   *bounded quasi-periodic Birkhoff sums* for `log C(m) = m logΛ − (3/2)log m + Q(m)`.
   A Yaglom `d_W` rate controls a different, weaker observable and does not yield
   coefficient-level control of the `−3/2` term or the `O(1/m)` remainder.

**Verdict on the citation: it does not yield `γ ≥ 0.5` — wrong object and wrong
observable.**

## 4. The frameworks that DO apply — and what each gives

### (a) Prescribed-arity tree enumeration / Łukasiewicz combinatorics

* Constant `g ≡ c`: Fuss–Catalan, via Łukasiewicz–Dwass + Stirling — **citable**,
  gives the universal `−3/2` exactly (already proved in `ergodic_sum_memo.md`).
* Periodic `g`: the arity pattern has finite period → finite transfer-matrix system
  → algebraic generating function → singularity analysis (`Flajolet–Sedgewick`,
  `Analytic Combinatorics`; Drmota) gives `m^{−3/2}` — **citable in principle**.
  Our word is Sturmian (not periodic), so this does not directly cover the case.
* Quasi-periodic (Sturmian): the pgf recursion `F_{v+1} = T_{g_v} F_v` is a product
  of positive operators along the Sturmian orbit — a *quasi-periodic continued
  fraction / operator cocycle*. There is **no classical singularity analysis**;
  the `−3/2` reduces to boundedness of quasi-periodic Birkhoff sums (open, see
  `quasistationary_memo.md` §5).

Adjacent literature (degree-sequence trees): *"Asymptotics of trees with a
prescribed degree sequence and applications"* (RSA 2014, arXiv:1110.5203) studies
plane trees uniform over a degree **multiset** and proves CRT scaling limits
(`n^{1/2}`) via Łukasiewicz bridges/cyclic shifts. Our constraint is a degree
**sequence** prescribed in pre-order — strictly stronger and order-dependent — and
the needed output is a *count* asymptotic, not a shape scaling limit. Techniques
transfer; the theorem does not.

### (b) Spine as iterated random function / Markov chain in quasi-periodic environment

The count-weighted spine is a Markov chain on `ℕ` obtained by Doob `h`-transform of
the uniform chain `U` (`σ' ~ Unif{0,…,σ+g_v−1}`, i.e. `σ' = ⌊U(σ+g_v)⌋`,
`U ~ Unif[0,1]`) by the suffix partition function. Equivalently the annealed chain
is an **iterated random function** driven by the Sturmian sequence.

Citable *qualitative* results:
* IFS theory — Diaconis–Freedman (*Iterated Random Functions*, SIAM Rev. 41, 1999);
  Diaconis–Maitra; Alsmeyer. Geometric convergence for *contracting-on-average*
  maps; subgeometric rates for non-contractive ones. Our map is **non-expansive**
  (Lipschitz `≈ 1`) → only polynomial rates, consistent with the empirical `~v^{−1.15}`.
* MCRE ergodicity — Gerencsér–Rásonyi (*On the ergodicity of certain Markov chains
  in random environments*, J. Theoret. Probab. 36, 2023): weighted-TV rates under
  drift + small-set hypotheses — but for i.i.d./ergodic-*stationary* environments,
  not a deterministic minimal subshift.
* Quasi-periodic walks on `𝕋` — Conze–Guivarc'h; Sinai–Kaloshin; arXiv:2305.14559
  (*Mixing of a generic simple symmetric random walk on the circle*): unique
  ergodicity/mixing for skew-products over irrational rotation — compact fiber
  `𝕋`, whereas our fiber `ℕ` is unbounded and the chain is critical.

**None gives the effective `v^{−γ}` rate for this critical, unbounded-fiber,
quasi-periodically-driven chain.** Empirical `μ_v ~ M(φ_v) + C(φ_v)/v` (log-log
slope `≈ −1.19`) is consistent with the critical `1/v` exploration scaling, but no
theorem currently certifies it.

### (c) Operator cocycle

`F_{v+1} = T_{g_v} F_v` is a product of positive operators over the Sturmian orbit.
* `log Λ` (the exponential rate) is a pressure/Lyapunov exponent — citable via
  Furstenberg–Kesten / Kingman's subadditive ergodic theorem, or Ruelle–Perron–
  Frobenius for Sturmian/substitution potentials.
* The `−3/2` and the bounded `Q(m)` are **second-order critical-fluctuation**
  content — outside soft ergodic theory. Analogy: quasi-periodic `SL(2,ℝ)`/Schrödinger
  cocycles (Avila's global theory) have a critical regime with subexponential
  behavior, but our operator acts on polynomials (infinite-dimensional) and no
  direct theorem applies.

### (d) Determinant / LGV route (for completeness — already blocked)

`C = det[ binom(a_j, i−j+1) ]`, `a_j = E_j − j + 1 ~ 0.585(j−1) + O(1)` with
Sturmian fluctuations (`det_rate_memo.md`). This is a **flagged Schur /
generalized-Toeplitz** determinant = `#` nonintersecting NE paths (LGV) from
Sturmian-staircase sources to diagonal sinks — a vicious-walker/watermelon partition
function. Citable for *fixed* endpoints: Guttmann–Owczarek–Viennot watermelon
asymptotics (free-fermion/Pfaffian + singularity analysis) yield `−3/2`-type edge
exponents. For quasi-periodic flags the prior memo already ruled it out:
**hypersensitive to O(1) deadline perturbations, no product formula, non-classical
symbol → same natural-boundary wall.** The column alphabet `a_j` grows linearly
*and* fluctuates quasi-periodically, so it is not a standard Toeplitz/Fisher–Hartwig
determinant.

## 5. Bottom line for `γ ≥ ~0.5`

The needed bound reduces (via `log C(m,s) = Σ_v a_v`) to three pieces:
(i) `μ_v → M(φ_v) + C(φ_v)/v` at a positive rate — empirical `~v^{−1.15}`;
(ii) bounded quasi-periodic Birkhoff sums (the `Q(m)` piece, `|Q| ≲ 1.7` numerically);
(iii) the `−3/2` coefficient (solvability `∫ C(φ)/h(φ) dφ = −3/2`).

* The **GWVE-Yaglom citation supplies none of these** — wrong object (§2–§3).
* Empirical rates suggest `γ ≈ 1` is *achievable in principle* (spine `~v^{−1.15}`,
  bounded `Q`, certificate budget `Σ|w_s|K_s ≈ 13–15 ≪ 2×10⁵`), but **no citable
  theorem currently delivers the effective quasi-periodic rate** for this critical
  chain.
* Honest recommendation (consistent with `det_rate_memo.md`): the viable routes are
  (i) the **killed-walk local-CLT / renewal** analysis of the exploration walk,
  (ii) **direct analysis of the quasi-periodic pgf cocycle** (RPF-for-Sturmian /
  Avila-type critical-cocycle theory), or (iii) **multivariate tree-enumeration /
  quasi-periodic singularity analysis** — all research-level, none a ready citation.

The σ-chain is best described as *"the Łukasiewicz available-slots process of plane
trees with a Sturmian-prescribed internal-arity sequence — a critical Markov chain /
operator cocycle over an irrational rotation,"* **not** a Galton–Watson process in
varying environment.
