# Route B Rigor Audit — is "C8 discharged via Route B" defensible?

**Scope.** Audit of `RATE_LEMMA_PROOF.md` §2 (Route B, lines 384–502) and §4
(honest-status table, lines 574–603) against the actual cited sources. The
Grama–Xiao paper is available locally at `archive/data/grama-xiao-latex.txt`
(arXiv:2509.14009v1, 17 Sep 2025) and was checked line-by-line; the DTW paper
(arXiv:2401.09929) is confirmed as Grama–Xiao reference [10]
("Denisov, Tarasov, Wachtel: Expansions for random walks conditioned to stay
positive", 2024). The scanner (`cst_memory_family_scan.cpp`) and assembly
(`cst_scan_extend.py`) were read to verify the probabilistic identities.

**Verdict up front: NO — "C8 is proved via Route B" is not defensible as
stated, for two independent reasons:**

1. **Lemma B is a proof sketch, not a proof.** The rate lemma
   `|A(k)-A_inf| = O(k^{-gamma})` is *not yet established even at the
   unconditional `gamma < 1/8` floor*: the transfer from the untwisted
   killed-walk local CLT (Grama–Xiao, solid) to the twisted observable
   `Phi_{k,s} = E_L[F] -> L_s` at a rate rests on three unproven estimates
   (B1–B3). Input I is correctly cited; Lemmas A's leading term and all
   combinatorial identities are proved; but the analytic heart of Route B —
   convergence *with a rate* of the conditioned characteristic — is argued.
2. **Even granting the rate, the nonconstructive `C` cannot close the
   certificate.** The certificate needs `Tail = sum_j d_j < slack`
   (~0.032–0.049). The rate gives `Tail <= 2C·S(gamma)` — finite but
   *unquantified*. Verifying `Tail < slack` requires `C <= C_max`, i.e. an
   *effective* constant. `C < infty` is **not** sufficient — the status
   update's claim ("the crude target needs only `C < infty`, not an explicit
   constant. The certificate is therefore UNCONDITIONAL",
   `CONDITIONAL_CERTIFICATE.md:10-11`) is a logical error, contradicted by
   `C8_CLOSING_THEOREM.md:96,173,179-181,379-380` and
   `CERTIFICATE_PROOF_SKELETON.md:62` ("effective constants").

What Route B *does* legitimately deliver (modulo Lemma B): the correct
*shape* of theorem — a positive power rate on the sparse record set — which
is exactly the sufficient condition identified by the closing theorem. It
reduces C8 to "make `C` effective" (Route A). It does not discharge it.

---

## 1. Component-by-component status

### 1.1 Input I — Grama–Xiao Theorem 3.1: **CITED & CORRECTLY APPLIED** [solid]

Checked against the paper text (`grama-xiao-latex.txt`):

- **(h,a)-lattice definition** (lines 610–616): "law supported by
  `hbar Z + a`, the coarsest possible one", `a in [0,hbar)` explicitly
  allowed ("non-centered lattice", line 796). Matches the doc's claim
  (`RATE_LEMMA_PROOF.md:401-403`).
- **Our walk**: `V_t = u_t - t rho`, increments `+(1-rho)` w.p. `rho`,
  `-rho` w.p. `1-rho` (`RATE_LEMMA_PROOF.md:388-389`). Both lie in
  `-rho + Z`; coarsest lattice `hbar=1`, `a=1-rho in [0,1)`. Coarsest
  verified: the two increments differ by exactly `1 = hbar`; for any
  `m >= 2`, `m·hbar·Z + a` has spacing `>= 2` and cannot contain both
  (distance 1 apart), so `P(X in m hbar Z + a) < 1` as required.
- **Zero mean**: `rho(1-rho) + (1-rho)(-rho) = 0`. **sigma^2 = rho(1-rho)
  > 0. Bounded** ⇒ `E|X|^{2+delta} < infty` for *every* delta ⇒ the rate
  exponent `delta/(8(3+delta))` can be pushed toward `1/8`.
- **Coset/reachability condition** `y - x in hbar Z + n a` (Thm 3.1,
  line 623): our endpoint `x_L = w0 - L rho = (w0 - L) + L(1-rho)` with
  `w0 - L in Z` ⇒ `x_L in Z + L(1-rho)` — exactly the required coset.
  Verified.
- **Boundary conventions match exactly**: the paper defines
  `tau_x = inf{k>=1 : x+S_k notin [0,infty)}` — killed when the walk goes
  *strictly negative* (lines 401–403); survival region `[0,infty)`.
  Ours requires `H_t > 0` i.e. `V_t > 0`, killed at `V_t <= 0`.
  **These coincide for our walk**: `V_t = u - t rho` with `u in Z` and
  `t rho` irrational (`rho = log_3 2`) ⇒ `V_t != 0` for all `t >= 1`, so
  `{V_t > 0}` and `{V_t >= 0}` are the same event. `x=0` start is allowed
  (`V(0) = -E S_{tau_0} > 0`, line 440). The endpoint event
  `{tau_0 > L-1, S_L = x_L}` equals our `{tau_0 > L, V_L = x_L}` because
  `x_L > 0` supplies the `L`-th positivity — checked.
- **Rate arithmetic verified**: error `<= c (n^{-delta/8}+V_n(x))(n^{-delta/8}+checkV_n(y)) n^{-3/2} n^{-delta/(8(3+delta))} log n`
  (eq. 3.1, lines 625–629). For bounded `x,y`: `V_n(x) = V(x)L(x/(sigma
  sqrt n)) = O(1)` (`L(0) = 2/sqrt(2pi)`, line ~517; `V` bounded on
  compacts), so the error is `O(n^{-3/2} n^{-delta/(8(3+delta))} log n)`.
  The leading term is `~ const·n^{-3/2}` with `const > 0` on our compact
  endpoint set (`p(0,0) = sqrt(pi/2) > 0` by the `psi/H` normalization;
  `checkV > 0` on `R_+`). Relative error `O(n^{-gamma})` for **every
  `gamma < 1/8`** — the doc's claim (`RATE_LEMMA_PROOF.md:412-415`) is
  arithmetically correct; `1/8` itself is not attained due to `log n`.
- **Uniformity**: Thm 3.1 is uniform in `n >= 2` and all reachable
  `x,y` — covers bounded `x=0`, `y=x_L` varying over the compact
  `x_L in [rho(s+1-delta)-2]`, `s=3..15`, `delta in [0,1)`.

**Caveats (minor):**
- The constant `c` is existential — nonconstructive (see §3 below).
- The survival/persistence rate `P(tau_x > n) ~ V_n(x)/(sigma sqrt n)` is
  cited loosely ("their persistence result ... at the same rate",
  `RATE_LEMMA_PROOF.md:415`): it is Theorem 2.1 of companion paper [25]
  with remainder `R_{n,delta}(x)` whose order for bounded `x` is not
  pinned down in the doc. Only used inside Lemma B2's survival *ratio*;
  plausibly fine but should be stated precisely if Lemma B is written up.
- arXiv:2509.14009v1 is a September-2025 preprint; the proof is in its
  §6.4. Recent, but the statement is explicit and verifiable.

**Status: CITED — hypotheses verified, application correct. This is the
one fully solid analytic input in Route B.**

### 1.2 Exact combinatorial identities: **PROVED**

- `C(L,w0) = P_rho(tau_0>L, V_L=x_L) / [rho^{w0}(1-rho)^{L-w0}]` — proved:
  every positive path to `w0` has exactly `w0` up-steps (weight = up-count,
  start `w=0`), hence identical `rho`-probability; verified in the scanner
  (it normalizes `cnt` by the surviving total `Z_L` each step;
  `cst_memory_family_scan.cpp` ~lines 50–56, and `char = re/prob` cancels
  the normalization — `Phi = D/C` exact).
- `x_L = rho(s+1-delta) - 2`, `delta = k - d·alpha in (0,1)` — bounded per
  `s`. For scanned records (`k >= 485`, `d >= ~306`) `delta < ~1/d < 0.003`
  (convergent error `eps ~ 1/d`), so `x_L in [0.51, ~8.1]`
  (`rho(s+1)-2`, s=3..15) — a compact
  subset of `(0,infty)`, safely inside Input I's uniformity and `G_0 > 0`.
  *Footnote:* the doc's stated range `[rho s - 2, rho(s+1)-2]`
  (`CST_RATE_PROOF.md:200-203`) for `s=3` nominally dips below 0; in
  practice `delta` is tiny so `x_L > 0` always on scanned records, and an
  `x_L <= 0` endpoint would give `C=0`/undefined `Phi` anyway. Harmless
  but worth one line of clarification.
- Entropy factor: `rho^{w0}(1-rho)^{L-w0} = e^{-L H_e(rho)} c(x_L)`,
  `mu = e^{H_e(rho)} = rho^{-rho}(1-rho)^{-(1-rho)} = 1.931813...` —
  algebra verified (`H_e(rho) ≈ 0.6585`, `e^0.6585 ≈ 1.9318`).
- `Phi_{k,s} = D/C = E_L[F]`, `F = prod a(H_t)` pure phase `|F|=1` —
  exact (`E_rho[F 1_E]/P(E) = (p_path·D)/(p_path·C)`).

### 1.3 Lemma A — pinned asymptotics `C = mu^L L^{-3/2}[G_0 + G_1/L + ...]`

- **Leading term (`G_0` only): PROVED via Input I** for the unconditional
  claim: `C(L,w0) = mu^L L^{-3/2} G_0(x_L) (1 + O(L^{-gamma}))`,
  `gamma < 1/8`, `G_0 > 0` on the compact — this is exactly
  `RATE_LEMMA_PROOF.md:461-462`'s parenthetical, and it is correct.
- **The `G_1/L` refinement requires Input II** (DTW expansion, `r=2`) —
  i.e. Lemma C. Not needed for the floor.

### 1.4 Lemma B — observable convergence `|E_L[F] - E_inf[F]| = O(L^{-gamma})`: **ARGUED — the critical gap**

This is what transfers the *untwisted* killed-walk LLT to the *twisted*
observable. **It is needed for BOTH the unconditional `gamma<1/8` claim and
the `gamma=1/2` claim** — there is no Route B argument for `Phi -> L_s`
without it. Full text: `archive/CST_RATE_PROOF.md:208-302` (the RATE doc
compresses it to `RATE_LEMMA_PROOF.md:464-493`). The honest-status table
calls it "PROOF — standard killed-walk/bridge estimates"
(`RATE_LEMMA_PROOF.md:590`, `CST_RATE_PROOF.md:371`); I grade it
**ARGUED (proof sketch)**:

- **B1 — bulk negligibility** (`F` is a boundary local time): the claim
  `E[bulk contribution to B_L] = O(1/L)` rests on the asserted heuristic
  "dips to `H_t = O(1)` occur with power-law probability `~ c/L`"
  (`CST_RATE_PROOF.md:231-236`). No estimate is proved — neither the
  `~c/L` dip probability nor the resulting `O(1/L)` expectation. The
  conclusion (bulk negligible) is almost certainly *true* — bridge heights
  are `~ sqrt(t(L-t)/L)`, `2^{-H_t}` summable — but the *rate* is exactly
  what the theorem needs, and even the order is unestablished (plausibly
  `O(L^{-1/2})`–`O(L^{-1})`; either would still suffice for `gamma<1/8`,
  but that must be shown, not assumed).
- **B2 — edge marginals converge at input rate**: the mechanism is right —
  factor `W_L(h,w0) = P(tau>L-T|h)·K_{L-T}(h->x_L)` (survival × conditional
  endpoint kernel), apply Input I/II to each factor; time-reversal gives
  the dual walk, which I verified *does* satisfy the `(h,a)` hypotheses
  (dual increments `{rho, rho-1}` on coset `rho+Z`, `hbar=1`, `a=rho`,
  zero-mean, bounded). But the convergence statement
  "`W_L(h,w0)/W_L(0,w0)` converges to the meander-start factor at the input
  rate" and the `bar V_1 = E[V_1(V_1)]` base-point remark
  (`CST_RATE_PROOF.md:256-260`) are asserted, not written out — uniformity
  over the finite edge paths and the survival-ratio rate (see §1.1
  caveat) are unproved details.
- **B3 — decorrelation**: "increments separated by a positive fraction of
  `L` are asymptotically independent with covariance `O(1/L)`" is justified
  by the *Brownian-bridge analogy* `Cov = s(L-t)/L = O(1/L)`
  (`CST_RATE_PROOF.md:273-279`) — a heuristic, not an estimate. The
  rigorous mechanism is gestured at ("the bulk connection kernel's
  `L^{-3/2}` factor and `U_1` profile factorize to leading order",
  `RATE_LEMMA_PROOF.md:486-488`) — i.e. apply Input I to the midpoint
  killed propagator `B_L(y1,y2)` and read off the factorization with
  relative error `O(L^{-gamma})`. That is a real argument (~pages) that
  has not been written; as stated it is an assertion.

Each step has the right idea and plausible order, and a specialist could
likely fill them in — this is a *bounded technical gap*, not a conceptual
one. But as written, **the rate lemma is not a theorem**: even the
unconditional `gamma < 1/8` floor depends on Lemma B, and Lemma B is
sketched.

### 1.5 Input II / Lemma C — DTW `(h,a)`-extension: **ARGUED — does NOT block the floor**

- DTW (arXiv:2401.09929, confirmed as Grama–Xiao ref [10]) gives
  higher-order expansions for conditioned walks; their lattice results are
  integer-valued (`a=0`).
- Lemma C's four-point argument (`RATE_LEMMA_PROOF.md:425-444`,
  `CST_RATE_PROOF.md:106-154`): (1) VW renewal recurrence already
  `(h,a)`-general — plausible (VW Thms 5–6 do use `a in [0,h)`);
  (2) GF/singularity analysis lattice-free — correct; (3) free-walk local
  probability — the crux: periodic Bernoulli factors become "bounded
  functions of the integer lattice coordinate `k`" modulating only
  constants — asserted, the place a subtle `n`-dependence could hide;
  (4) harmonic functions spatial — fine.
- The doc is honest that this is "argued not reproved"
  (`RATE_LEMMA_PROOF.md:446-447`) and — correctly — that it is "used only
  to sharpen the rate, never needed for existence" (`:447`).
  **Needed only for `gamma = 1/2` (and Lemma A's `G_1/L` term); the
  unconditional `gamma < 1/8` floor does not use it.** Does not block the
  floor claim — but note the floor claim is *also* blocked by Lemma B.

### 1.6 Assembly §2.6 — **FOLLOWS** (once Lemma B holds)

`A(k) = sum_{s=3}^{15} w_s Phi_{k,s}`, `A_inf = sum_s w_s L_s`, fixed
finite weights ⇒ `|A(k)-A_inf| <= (sum_s |w_s| C_s) k^{-gamma}` with
`L = k-1-s ~ k`. Sound. (Consistency footnote: assembly uses `s=3..15`
while `CERTIFICATE_PROOF_SKELETON.md:16` writes "s=3..25" — presumably
higher `s` have negligible/absent weights; the certificate's own
`assembly()` uses the same `s=3..15` set, so internally consistent, but
worth confirming the true `A(k)` has no `s>15` terms.)

### 1.7 The constant `C`: **NONCONSTRUCTIVE — and this independently breaks "C8 discharged"**

- `C` inherits existential character from Grama–Xiao's `c` and Lemma B's
  `C_s`; the doc says so repeatedly (`RATE_LEMMA_PROOF.md:19,552-554,618`;
  `CST_RATE_PROOF.md:349-351,384-386`).
- The certificate needs a *number*: `Tail(J) = sum_{j>=J} d_j < slack`
  (`CONDITIONAL_CERTIFICATE.md` theorem, lines 22–31; tail arithmetic
  §3, lines 70–85 gives `tail <= 2.6e-4` under the *anchored* exponent
  floor). The rate gives `d_j <= 2C k_j^{-gamma}` ⇒
  `Tail <= 2C·S(gamma)` — a finite but *unquantified* bound. There is no
  way to compare `2C·S(gamma)` to `slack` without `C <= C_max = M/(2S)`
  — and the margin table itself encodes this requirement
  (`C8_CLOSING_THEOREM.md:74-86`: "admissible `C < M/(2S)`").
- At `gamma < 1/8`, `C_max ~ 4-8e-3` (`RATE_LEMMA_PROOF.md:518-519,533-534`)
  — a *tiny* constant. The existential theorem supplies no bound at all;
  "margin ~9-12x" is explicitly flagged as "empirical comfort, not
  certified" (`RATE_LEMMA_PROOF.md:542-546`).
- **The documents contradict themselves**: `C8_CLOSING_THEOREM.md:96`
  "suffices for C8 *provided the constant is effective*"; `:173` "for an
  explicit `gamma > 0` and explicit `C`"; `:179-181` "nonconstructive `C`
  ... an *effective* `C` is the remaining gap"; `:379-380` "The certificate
  still needs an *effective* `C`; existence-of-`C` margins above are
  empirical comfort, not certified bounds." `CERTIFICATE_PROOF_SKELETON.md:62`
  route 3: "needs only exponent > 1 **with effective constants**".
  Versus `CONDITIONAL_CERTIFICATE.md:10-11`: "the crude target needs only
  `C < infty`, not an explicit constant. The certificate is therefore
  UNCONDITIONAL." — **the status update is wrong**: `C < infty` yields
  `Tail <= 2C·S(gamma) < infty`-type control, not `Tail < slack`. An
  existential constant cannot verify a numerical inequality.
- No a-posteriori rescue exists: `|R(k)|` is unmeasurable (`A_inf`
  unknown), monotonicity of `d_j` is itself the open conjecture, and
  telescoping bounds need a base `|R(k_0)|` that is likewise unknown.

### 1.8 Literal exponent-floor conjecture: **NOT secretly needed** — but see the flip side

- Route B targets `|A(k)-A_inf| = O(k^{-gamma})` — exactly the closing
  theorem's sufficient condition; it does not use local exponents `>= 2.0`
  anywhere. The doc correctly disclaims the literal formulation
  (`RATE_LEMMA_PROOF.md:567-570`: "only meaningful on the uniform-spacing
  arithmetic run ... the rate ... is the actual sufficient condition";
  `CONDITIONAL_CERTIFICATE.md` caveat (b): exponent-floor "is simply no
  longer required"). ✓
- *Flip side*: the exponent-floor formulation, had it held, would deliver
  an **anchored, effective** tail bound (`d_j <= d_{J-1}(k_{J-1}/k_j)^{q*}`
  from the last *certified* increment — the §3 arithmetic, `tail <= 2.6e-4`).
  The existential rate `O(k^{-gamma})` anchors nothing — this is precisely
  why "effective constants" appear in every honest statement of
  sufficiency (`CONJECTURES.md` C1/C8 "SUFFICIENT ... with effective
  constants" / "explicit constants").

---

## 2. Bottom-line verdict

**"C8 is proved via Route B" is NOT defensible as stated.** Two independent
gaps, either sufficient to block the claim:

1. **The rate lemma is argued, not proved.** Input I (Grama–Xiao Thm 3.1)
   is a correctly-applied published theorem — hypotheses verified against
   the paper text (§1.1). The combinatorial reductions (bridge identity,
   entropy factor, `Phi = E_L[F]`) are proved (§1.2). Lemma A's leading
   term follows (§1.3). Lemma C is honestly flagged as an argued routine
   extension and is *not* needed for the floor (§1.5). **But Lemma B —
   the convergence of `E_L[F]` to `E_inf[F]` at a positive rate — is a
   three-step sketch (B1–B3) containing unproven estimates** (§1.4). Until
   it is written up, even `|A(k)-A_inf| = O(k^{-gamma})` at `gamma<1/8` is
   conjectural, not proved.
2. **The constant is nonconstructive, and that alone defeats "certificate
   unconditional."** Even a fully-proved rate yields `Tail <= 2C·S(gamma)`
   with `C` an unspecified finite number — insufficient for `Tail < slack`.
   The closing theorem's own text requires an *effective* `C`
   (`C8_CLOSING_THEOREM.md:96,173,179,379`); the status update's "`C < infty`
   suffices" is a logical error (§1.7).

**What Route B legitimately establishes (once Lemma B is written):** the
correct *shape* of result — a positive power rate on the exponentially
sparse CF record set, with margin ~9-12x at `gamma<1/8` *if* `C` were
effective. It is the right theorem to aim at, and the honest-status table's
own bottom line is closer to correct than the certificate's status update:
"C8 is *reduced to* a rate lemma" (`RATE_LEMMA_PROOF.md:601-602`) —
reduction, not discharge.

**What must be tightened, in order:**

1. **Write Lemma B rigorously** — three concrete estimates on top of
   Input I: (a) a bound on the killed bridge's bulk visits to `O(1)`
   height (B1); (b) edge-marginal convergence `W_L(h,w0)/W_L(0,w0) ->
   V(h)/bar V` at the input rate, including the `bar V_1` base point and
   the dual-walk time reversal (B2); (c) decorrelation via the midpoint
   kernel `B_L(y1,y2)` factorization at relative error `O(L^{-gamma})`
   (B3). All are "bounded technical work" but none is currently proved.
2. **For "C8 discharged" in the certificate's sense: an effective `C` is
   unavoidable** — `C <= C_max` must be *exhibited*. That is Route A's
   program (Lemma BC + uniform killed-walk local CLT, R1–R3,
   `RATE_LEMMA_PROOF.md:127-278`), which the docs already identify as the
   path. Route B cannot substitute: Grama–Xiao's `c` is existential and
   the doc makes no attempt to bound it.
3. **Fix the status language**: `CONDITIONAL_CERTIFICATE.md:5-19` should
   read "rate lemma argued (Lemma B sketched); certificate remains
   conditional on an effective constant (Route A)" — not "UNCONDITIONAL".

**On the literal exponent-floor question:** Route B correctly uses only
the rate `|A-A_inf| = O(k^{-gamma})`; it does not secretly need local
exponents `>= 2.0`. The problem is not the *shape* of the theorem but (a)
its proof is incomplete at Lemma B and (b) its constant cannot be compared
to `C_max`.
