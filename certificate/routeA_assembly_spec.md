# Route A assembly spec — effective C8

## Goal
Prove, for every record `(k,d)` (k a CF upper-record length) and every
`s in {3,...,15}`, an effective two-sided bound

    |Phi_{k,s} - L_s|  <=  K_s / k          (k >= k_min)

with EXPLICIT constants `K_s`, where `L_s = E_inf[F]` is the meander limit
(computed: `archive/scratch/twist_Ls_Ks.json`).  Then

    |A(k) - A_inf|  <=  sum_s |w_s| K_s / k  =  C / k ,   gamma = 1.

## Certificate requirement (CORRECTED — single-point tail)
Goal: prove `|A(k)-A_inf| <= C k^{-gamma}` for all records k>=k_0, where
`A_inf = sum_s w_s L_s`.  Then the certificate tail is the SINGLE point

    |A_inf - A(k_last)|  <=  C * k_last^{-gamma}   (k_last = 301994)

need  < slack = 0.049.  (NOT the S(gamma) record-sum — that was a looser model.
For geometric records the sum ~ k_last^{-gamma}*O(1), same gamma threshold.)

ACTUAL measured gap:  |A(301994) - A_inf| = 2.484e-5   (margin 1973x under slack)
A(301994)=(-0.01619694,0.11731728);  A_inf=sum w_s L_s=(-0.01618482,0.11729560).

## k-uniformity is VACUOUS (sig_rate_memo.md §4) — big simplification
Phi_{k,s} is sigma-INDEPENDENT: C_{k,d}(L,w0)=C_irr(L,w0), D_{k,d}=D_irr for
L<=k (rational=irrational boundary, Lemma BC).  As records vary only the
endpoint (L,w0) moves, x_L->x_s* at O(1/k).  NO triangular array, NO
uniform-in-k spectral constants needed — the feared R1c crux DISSOLVES.  The
rate is a SINGLE-SEQUENCE pinned LLT for the rho-walk at x_L->x_s* in the
compact [0.5,8.1].  Diophantine/CF input is MOOT for correctness.

Sigma-chain (cleanest formulation): C=e_0^T prod A_v 1, D=e_0^T prod B_v 1 —
finite-type critical Lukasiewicz/Markov chain, explicit binomial constants,
NO natural boundary.  gamma=1 <=> O(1/m) relative expansion of these
partition functions <=> (I-T)B=(3/2)A solvable with B/A bounded.  Twist =
vertex weights a_v(sigma)=exp(-i theta 3^{-V_v(sigma)}), boundary local time.

## quasi-periodic subtlety — RESOLVED (see quasiperiodic_factor_note.md)
q_n has a persistent O(1) quasi-periodic factor g(frac(n rho)) ~0.2% that does
NOT decay — a clean power series for q_n alone is FALSE.  BUT at RECORDS
frac(L rho)->a_s=frac(1-(1+s)rho) (VERIFIED exact, e.g. s=3->0.476281), so the
factor freezes to a per-s constant P_s, IDENTICAL for q and q~ (same walk) ->
cancels in Phi=q~/q.  Rate proof should state Lemma R2 ALONG RECORDS (or with
the common factor extracted).  This makes sub-lemma (d) tractable.

## gamma feasibility — CORRECTED (use ext2 track k_last=301994, NOT cert 24727)
The tail S(gamma)=sum_{records>k_last} k^-gamma is DOMINATED by the smallest
tail records.  cert track k_last=24727 leaves 75235,125743,301994 in the tail
-> big S -> small C_max.  ext2 track k_last=301994 computes those exactly ->
tail starts ~1.5e6 -> S tiny -> C_max huge.  ALWAYS certify on the DEEPEST
track (ext2).  reproduce_certificate.py currently scans only to 24727 — must
be pointed at ext2 (or re-run scanner to 301994, already done once).

Rigorous tail = C * k_last^{-gamma}  (direct pointwise bound, tightest).
C_max(gamma) = slack / k_last^{-gamma} = slack * k_last^{gamma}, slack=0.032
(conservative; 0.049 also used).  k_last=301994:

    gamma   C_max(.032)   C~13 margin    note
    1.00    9.7e3         ~745x          ideal
    0.70    1.08e3        ~83x           comfortable
    0.60    182           ~14x           good
    0.55    74            ~5.7x          ok
    0.50    30            ~2.3x          TIGHT but passes (C<30)
    0.45    ~15           ~1.1x          marginal
    <=0.40  <8            FAILS
So gamma>=0.5 needed (slack .032), gamma>=0.55 comfortable.  gamma=1 ideal.
GENERIC pinned-LLT Edgeworth remainder is O(L^-1/2) -> gamma=0.5 ALREADY
suffices on ext2!  gamma=1 needs the skewness-cancellation refinement.

## Assembly weights (exact, verified sum|w|=0.4218)
    w_s = (s-1) * rho^2 (1-rho)^{s-2} * ratios[s] * psi_exact(s)
    dominant: s=3 (0.2488), s=4 (0.1236); s=13,14,15 ~ 0.

## Empirical K_s (fitted Phi = L_s + K_s/L, twist_Ls_Ks.json)
    s=3:30.3  s=4:30.7  s=5:31.8  s=6:33.4  s=7:35.5  s=8:38.0
    s=9:40.7  s=10:43.6 s=11:46.6 s=12:49.8 s=13:53.0 s=14:56.3 s=15:59.7
    |Phi-L_s|*L bounded ~[29,31] for s=3, stable/decreasing at deep records.

## Ingredients (subagents) — STATUS (updated)
1. survival V_desc effective bound   -> archive/scratch/survival_effective_proof.md   DELIVERED
   two-sided 0.49..4.55 * V_desc n^-1/2 (x in (0,20], n>=1e5) + q_n=c n^-1/2(1+O(n^-1/3))
2. pinned-count bridge LLT C(L,w0)   -> archive/scratch/pinned_llt_proof.md           DELIVERED
   EXACT identity C=mu^L u_c^-x_c q_L(0,x_c); Gaussian factor g_n identified
3. twist D(k,h_s) / E_L[F] convergence -> archive/scratch/twist_bound_memo.md        DONE
4. RATE skeleton                    -> certificate/rt_rate_proof.md + rt_sublemmas.md  DONE
   gamma=1 reduced to sub-lemmas SL-A..E; convolution assembly PROVED algebra;
   only SL-C remains (see below).
5. Feynman-Kac / WH                  -> archive/scratch/fk_rate_memo.md + wh_pllt_memo.md  DONE
   lambda=0 (pure sqrt edge, NO L^-1/2 term); ladder WH factors VERIFIED 1e-16;
   reduced to same SL.
6. Determinant / sigma-chain         -> archive/scratch/det_rate_memo.md + det_pllt_memo.md + cfe_pinned_periodic_memo.md  DONE
   C=det[binom(E_j-j+1,i-j+1)] EXACT (354 cases); frozen-env theorem VERIFIED
   (deadlines=alpha-mechanical word, all 37 records); reduces to (P-DET).
7. SL-C second-order diffusive LLT  -> archive/scratch/slc_proof_memo.md              DONE (reduction)
   beta_U~K(1/zeta-zeta), K=0.349=E[H^2]/(2E[H]sig) VERIFIED; reduces to
   quasi-lattice DW extension.

## The ONE remaining analytic input — now an ERGODIC/QUASI-STATIONARY lemma
UPDATE (ergodic-sum breakthrough, agents 385d6084 + 4a9bc359 + bf846e03):
the whole asymptotic collapses to a 1-D quasi-periodic ergodic sum.  Exact
identities (all PROVED/verified):
  log C(m,s) = sum_{v<m} log(g_v + mu_v)          [multiplicative identity, 1e-12]
  F_{v+1}(x) = (F_v(1) - x^{g_v}F_v(x))/(1-x)    [pgf recursion, 1e-16]
  G_{v+1}(x) = (1 - x^{g_v}G_v(x))/((1-x)(g_v+mu_v))  [Mobius cocycle, 1e-16]
Asymptotic:  log C = m log LAM - (3/2) log m + Q(m),  LAM=mu^alpha=2.8395137.
  -3/2 is UNIVERSAL (solvability identity; Fuss-Catalan exact for const g).
  Q(m) bounded |Q|<=~1.7 measured to m<=4e5 (zero drift).
  mu_v -> quasi-stationary M(phi_v)+C(phi_v)/v, phi_v={alpha(v-1)}.

REMAINING LEMMA (softest form yet): prove Q(m) is BOUNDED and has positive
Hölder/Lipschitz regularity in the orbit phases.  Then at records (where
{alpha m}->0.830075 and frac(L rho)->a_s freeze at O(1/m) Diophantine,
VERIFIED dev*m bounded) Q(m)->Q_rec at rate m^{-gamma}, giving
|Phi_{k,s}-L_s| <= K_s k^{-gamma}.  gamma=1 ideal (Q Lipschitz); gamma>=0.5
suffices on ext2 and needs only 0.5-Hölder Q — VERY weak regularity.

Equivalent residual forms (same content):
  (a) quasi-stationary expansion mu_v=M(phi)+C(phi)/v exists, M,C BV;
  (b) Birkhoff discrepancy of A(phi)=log(g(phi)+M(phi)) bounded (BV -> classical
      three-distance/Ostrowski); quasi-periodic part of 1/v sums bounded (Lemma B,
      PROVED by bf846e03);
  (c) Mobius cocycle G_v -> invariant section G_phi at positive rate
      (64059c8c active);
  (d) int C(phi)/h(phi) dphi = -3/2 (exact exponent; NOT needed for gamma>=0.5);
  (e) earlier forms SL-C / (P-LLT) / (P-DET) / (I-T)B=(3/2)A — all equivalent.

STATUS: reduced to boundedness+regularity of a quasi-periodic ergodic sum /
quasi-stationary orbit — classical discrepancy + Yaglom-limit territory, MUCH
softer than the original second-order killed-LLT wall.  Bounded technical work.
Candidate citations: Kersting-Vatutin (varying-env GW), three-distance/Ostrowski
discrepancy, strong Szego/Fisher-Hartwig on det[binom] Toeplitz form.

## Empirical certainty (gamma=1, ~6 independent confirmations)
U=C/binom*L=U_s+a_s/L exact; pinned profile M_n stable O(1/n); det fits rms~1e-5;
FK integer-power rms~5e-10; |ET-e0|.L~28; |Phi-L_s|.k flat <2% over 5 decades;
scan data EXACT to 15 digits (posw_quad). C_emp=sum|w_s|K_s=13.02 vs C_max(1)~9.7e3.

## Fallback if gamma=1 stalls
Need gamma>=~0.5 (C_max(0.5)=30-46 vs C_emp~13, tight; gamma>=0.6 comfortable C_max~182).
gamma=1/3 (survival Tauberian delta) FAILS. k_J extension to ~1e6 (scanner O(maxLen^2),
~hours) shrinks S(gamma) ~3x, modest help only for gamma~0.5.

## Cross-checks already done
- U(L)=C/binom*L = U_s + a_s/L  EXACT fit (gamma=1)         measure_U_records.py
- A(k)=A_inf + C/k, C~7.6, |A_inf|=0.118407                 assembly-track-ext2
- A_inf from sum w_s L_s = (-0.01618,+0.11730) matches fit to 4 decimals
- C_empirical = sum|w_s|K_s = 13.02
