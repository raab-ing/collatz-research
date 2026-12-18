# LITERATURE REVIEW — the program's pieces mapped to existing mathematics

Compiled 2025-12-13, systematic web pass. Verdict up front: **every load-bearing
piece of the program now has a literature home except two — and those two are
precisely the invention targets already identified.** Details below.

## 1. Invariant graphs of quasiperiodically forced systems — EXISTS, mature

The object class of our M-curve is fully established in the literature:

- quasiperiodically forced monotone maps (Sturman–Stark, Glendinning, Keller,
  Jäger): invariant sets bounded by upper/lower semicontinuous invariant
  graphs; non-continuous graphs = strange nonchaotic attractors; rigorous
  existence proofs (Keller 1996 for pinched skew products)
- the graphs satisfy the exact invariance equation
  T_theta(phi(theta)) = phi(theta+omega) — the same form as our exact shear
  section equations (SECTION_EQUATION.md)
- Haro et al: the invariance equation as a FIXED POINT of the graph transform
  on sections, transfer operator on sections, hyperbolicity/Mather spectrum —
  the correct functional-analytic frame for our contraction question
- ATTRACTION IS GEOMETRIC in the hyperbolic/pinched cases: |phi(theta_n)-x_n|
  <= C alpha^n — the invariant section is unique and attracting

KEY STRUCTURAL MATCH: non-continuity of the invariant graph arises where the
forcing degenerates (pinches/zeros) — our measured jumps at the reflected
rotation orbit {-k nu} are exactly the discontinuity locus of a semicontinuous
invariant graph. The literature PREDICTS our jump structure qualitatively.

GAP: the literature treats finite-dimensional fibres (interval maps, circle
maps); our ensemble is infinite-dimensional BUT...

## 2. Infinite-dimensional cocycles — EXISTS

- Sacker–Sell / Latushkin et al: exponential dichotomy for linear skew-product
  semiflows in Banach spaces — stable/unstable subbundles, spectral theory
- invariant sections for cocycles of Banach-space isometries exist under
  boundedness (Navas et al — Hilbert/reflexive spaces)
- our complex cocycle lives in a weighted l1 space of mass distributions —
  within the Banach cocycle frame in principle

GAP: nobody has written down the dichotomy theory for lattice-path transfer
ensembles — the application is open but the frame exists.

## 3. Pulled fronts — EXISTS, and matches our measurements exactly

- Ebert & van Saarloos (2000): universal algebraic relaxation of pulled fronts
  v(t) = v* - 3/(2 lambda* t) + C t^{-3/2} + O(1/t^2) — the 1/t leading
  relaxation WE MEASURED in the count wave (rate exactly 1/n)
- "the interior of the front is essentially slaved to the leading edge" —
  a center-manifold statement — exactly our measured two-scale slaving
- Bramson (1983): rigorous proofs for Fisher-KPP class
- difference-differential equations explicitly covered (lattice systems!) —
  our ensemble IS a lattice difference system

This is now the rigorous home of the entire count-bulk side. The measured
Brunet-Derrida-type leading-edge sensitivity is the known signature.

## 4. Ostrowski/CF renormalization — EXISTS for ergodic sums

- Bromberg–Ulcigrai: renormalization algorithm producing CF entries of alpha
  and Ostrowski entries simultaneously; symbolic coding via Bratteli/adic
  dynamics; special Birkhoff sums decomposition — the arithmetic machinery
  for the transfer is built
- Denjoy–Koksma: |S_q - q mean| <= Var(f) at convergent denominators; constant
  type gives logarithmic ergodic-sum growth

ARITHMETIC CAVEAT (important, honest): whether log2(3) is of constant type —
or even Diophantine of finite type — is UNKNOWN. The CF coefficients computed
so far are small (convergents 19/12, 84/53, 485/306, 1054/665) but no bound
is provable with current mathematics. The renormalization analysis must be
structured to be CONDITIONAL on the arithmetic — which is fine because the
machinery is quantitative per-convergent, not asymptotic-in-type.

## 5. Lattice paths / analytic combinatorics — EXISTS, covers Steps 1-2

- Banderier–Flajolet kernel method: classical, our Step 1
- square-root singularity at small/large root coalescence: classical
  (u1 = tau - C sqrt(1-z/rho) explicitly in the literature)
- periodic support handled by standard conjugate-singularity techniques
  (Banderier–Wallner) — our period-19 structure is routine
- weighted paths with positive weights: covered — but our deformation is
  COMPLEX/unit-modulus, NOT positive — the deformation theory is where the
  classical literature stops. Confirms Step 3 as the nonstandard element.

## 6. Natural boundaries of quasiperiodic generating functions — EXISTS as object class

- Knill–Lesieutre et al: Dirichlet series/generating functions with almost
  periodic coefficients — natural boundary phenomena — the object class of
  the irrational-slope generating function is established in the literature

## THE TWO GAPS — confirmed as genuine inventions

1. **Section-to-singularity transfer principle**: nothing in the literature
   connects invariant-section regularity of a quasiperiodically forced system
   to coefficient asymptotics of the associated generating function. This is
   the deepest hole and it is genuinely unoccupied.
2. **Renormalization operator for pinned-walk transfer ensembles**: Ostrowski
   renormalization exists for ergodic SUMS, not for ensemble operators. The
   lift exists (Bratteli/adic frame) but the application is open.

## Strategic consequence for the program

The contraction question (R1-R3 of the renormalization program) should be
attacked through Haro's graph-transform frame: the invariant section is a
fixed point of Gamma sigma(theta) = T(theta-omega) sigma(theta-omega) on a
section space, and the pulled-front center-manifold structure supplies the
infinite-dimensional contraction mechanism. The two-scale decomposition we
measured is EXACTLY the predicted structure: fast geometric shear contraction
into the lanes + slow algebraic pulled-front relaxation of the bulk, with the
bulk slaved to the boundary. What must be built: the composite contraction
theorem for the joint count+mass cocycle. That is now a well-posed problem
inside existing mathematics rather than terra incognita.
