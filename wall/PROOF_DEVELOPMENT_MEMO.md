# Proof-development memo: the high-run realizer floor and inverse renewal

Date: 2026-12-16
Workspace: `mathSUB3`
Source tree: `math` (read-only)

## 0. Executive assessment

There is still no proof of Collatz here, and no honest way to present one yet.  The analytic resonance/LLT program is not the immediate logical bottleneck: even a perfect proof of its assembly asymptotics would still leave the pointwise realizer-floor problem and the divergence problem untouched.

The most promising proof-development direction remains the **high-run realizer floor**, but it can now be formulated more sharply as an **inverse-renewal hidden-number problem**.  The key synthesis of this memo is a quantitative inverse-freezing reduction:

> In any hypothetical first-crossing failure, every split whose terminal suffix contains enough odd bits — only \(O(\log k)\) many — is forced into exact regeneration: the trajectory enters the least realizer of that terminal parity suffix.

Thus a counterexample cannot merely have generic late behavior.  After a long overcritical prefix it must hit a rigid inverse-renewal target whose own first coefficient crossing is only logarithmically long.  The remaining obstruction is to prove that variable inverse-renewal chains cannot hit such targets while preserving the required margin.  This is the precise point where the folder's carry-automaton, endpoint-residue, collision-channel, and one-defect valuation machinery should be concentrated.

Even if this first-crossing half is completed, Collatz is not finished: the divergence half — nonexistence of coefficient-positive infinite inverse branches with bounded realizers — remains a separate theorem.

## 1. Exact first-crossing reduction

Let \(W\) be a coefficient-first-crossing parity word of length \(k\), weight \(d\), correction \(q_W\), coefficient

\[
\rho=\frac{3^d}{2^k}\in[1/2,1),
\qquad
D=2^k-3^d>0,
\qquad
M_W=\frac{q_W}{3^d}.
\]

For every realizer \(x\),

\[
2^kT^k(x)=3^dx+q_W,
\qquad
T^k(x)-x=\frac{q_W-Dx}{2^k}.
\]

Consequently non-descent at the first crossing is exactly

\[
x\le \frac{q_W}{D}
   =\frac{M_W}{\rho^{-1}-1}.
\]

Because every realizer of \(W\) is \(r_W+a2^k\), where \(r_W\) is the least positive/eligible realizer, the whole class descends iff

\[
\boxed{\quad r_W>\frac{q_W}{D}
      =\frac{M_W}{\rho^{-1}-1}.\quad}
\tag{1}
\]

This is the exact realizer-floor inequality.  Statistical cancellation does not imply it.

If \(W\) has \(s\) maximal odd runs, the run decomposition of \(M_W\) gives the elementary but important bounds

\[
M_W<s,\qquad M_W\le d/3.
\tag{2}
\]

Put

\[
\Lambda=-\log\rho=k\log2-d\log3>0.
\]

Since \(\rho^{-1}-1=e^\Lambda-1>\Lambda\), failure at the least realizer \(r=r_W\) implies

\[
r\Lambda<s.
\tag{3}
\]

Using Rhin's effective linear-forms bound in the form \(\Lambda\ge k^{-13.3}\) gives the polynomial roof

\[
\boxed{\quad r<s\,k^{13.3}<k^{14.3}.\quad}
\tag{4}
\]

The last inequality uses \(s\le d<k\).  Thus only polynomially large least realizers can fail.  The entire difficulty is that inverse cancellation can make the least realizer of a long parity word polynomially rather than exponentially large.

## 2. External constraints now available

The external De Jesús manuscript (terras-first-crossing, CC BY 4.0 — consulted as a local copy, since removed; not redistributed) was inspected.  Its companion verifier was run locally:

```text
python scripts/verify_81_runs.py
31 checks, 31 passed, 0 failed
```

This certifies the numerical bootstrap arithmetic used in the manuscript.  It does not independently reprove the literature inputs (Rozier–Terracol, Rhin, and the reciprocal-sum estimate), but the internal derivation is coherent enough to use as a proof-development constraint, with those dependencies explicitly tracked.

The resulting constraints on a counterexample are:

1. Every first-crossing word with at most \(81\) maximal odd runs descends.  Hence a counterexample needs at least \(82\) odd runs.
2. The Farey/linear-forms argument gives
   \[
   k\ge10\,439\,860\,591,
   \qquad
   d\ge6\,586\,818\,670.
   \]
3. Every counterexample is the least eligible seed of its parity class.
4. An initial square \(UU\) in a failing word satisfies
   \[
   |U|<35\log_2 k.
   \]
5. For a counterexample of least crossing length, the reciprocal-sum input gives
   \[
   \rho>0.9441733669\ldots .
   \]
   This is a shallowness restriction; it does **not** by itself supply the realizer floor.
6. Rozier–Terracol supplies the large finite verification range used in those arguments.  The exact statement and proof remain an external dependency to audit before final use.

The chain decomposition of admissible/first-crossing words is also relevant.  Van Tol's formalized work, already archived under `math\literature\cst-2026`, cuts admissible words at record lows into admissible blocks and proves a deficit budget depending only on block orders.  This structure has not yet been fully combined with the inverse-renewal realizer problem and is a promising underused constraint.

## 3. Quantitative inverse-freezing reduction

This section is the main exact synthesis.  It uses only the affine algebra, the memory envelope, and the polynomial roof (4).

### 3.1 Universal renewal alternative

Let a failing first-crossing word split as

\[
W=PB,
\]

where \(P\) has length \(\ell\), weight \(w\), correction \(q_P\), normalized memory \(M_P=q_P/3^w\), and coefficient

\[
C=\frac{3^w}{2^\ell}>1.
\]

Let \(B\) have length \(m\) and weight \(e=d-w\), and let \(x_B\) be the least positive realizer of the parity word \(B\) modulo \(2^m\).  If \(x\) is the least realizer of \(W\), write \(v\) for its state after \(P\).  Then

\[
v=C(x+M_P).
\]

Because the continuation parity word is \(B\),

\[
v\equiv x_B\pmod{2^m},
\qquad
v=x_B+t2^m
\]

for an integer \(t\).  Since \(1\le x_B\le2^m\) and \(v>0\), necessarily \(t\ge0\).  Therefore:

\[
\boxed{\quad\text{either }t=0\text{ (exact regeneration), or}\quad
x\ge\frac{2^m+1}{C}-M_P.\quad}
\tag{5}
\]

Now

\[
\frac{2^m}{C}
 =\frac{2^{k-\ell}}{3^w/2^\ell}
 =\frac{2^k}{3^w}
 =\frac{3^{d-w}}{\rho}
 =\frac{3^e}{\rho}
 >3^e,
\]

while \(M_P<w/2<k/2\).  Hence the non-exact alternative implies

\[
x>3^e-\frac k2.
\tag{6}
\]

### 3.2 Logarithmic terminal-weight threshold

For a failing least realizer \(x=r\), the run roof (4) says \(r<s k^{13.3}\).  Therefore a sufficient condition forcing exact regeneration is

\[
s k^{13.3}\le 3^e-\frac k2.
\]

Define

\[
\boxed{\quad
E(k,s)=
\left\lceil\log_3\!\left(s k^{13.3}+\frac k2\right)\right\rceil .
\quad}
\tag{7}
\]

Then:

\[
\boxed{\quad
\text{If the terminal suffix }B\text{ has weight }e\ge E(k,s),
\text{ exact regeneration }v=x_B\text{ is forced.}
\quad}
\tag{8}
\]

Uniformly, since \(s<k\), one may use

\[
E_0(k)=
\left\lceil\log_3\!\left(k^{14.3}+\frac k2\right)\right\rceil
=\frac{14.3}{\log 3}\log k+o(1).
\tag{9}
\]

Thus only the terminal \(O(\log k)\) odd bits can remain modularly ambiguous.  Every longer terminal-weight suffix must be entered exactly at its least realizer.

This is a rigorous quantification of the inverse-freezing phenomenon described in `archive/CST_ATTACK.md`; it is stronger than the qualitative statement that “only a sparse terminal suffix remains ambiguous.”

The finite algebra behind the split alternative has been regression-tested in `inverse_freezing_reduction.py`: all 56 first-crossing words of length at most 12 and all 517 prefix/suffix splits satisfied the congruence, affine identity, nonnegative wrap digit, and exact/non-exact alternative with zero failures (`wall/scanners/data/inverse-freezing-validation.json`).  This is only finite algebra validation, not evidence about the asymptotic theorem.

For asymptotic use, choose the cut at a position where the remaining suffix begins at an odd input and has exactly the desired terminal weight.  Such positions exist by scanning the odd inputs from the end; the prefix is nonempty whenever \(d>e\).

### 3.3 The terminal target descends quickly

Choose the split so that exactly \(e\ge E(k,s)\) odd bits remain.  Exact regeneration forces the orbit to enter \(x_B\).  The terminal suffix \(B\) need not itself be coefficient-positive, but its coefficient at the global end is \(
ho/C<1\), since the uplift coefficient is \(C>1\); hence it has a first standalone coefficient-crossing prefix of some length \(h\) and weight \(e_h\le e\).

A first-crossing word of weight \(e_h\) has length

\[
h=\left\lceil e_h\log_2 3\right\rceil.
\]

Therefore

\[
\boxed{\quad h=O(\log k).\quad}
\tag{10}
\]

So the exact inverse-renewal target \(x_B\) is not an arbitrary long-lived object: its own coefficient contraction occurs within logarithmically many accelerated steps.

Now choose a counterexample of least crossing length \(k\).  Since \(h<k\), the seed \(x_B\) cannot be a counterexample at its first crossing; it descends there.  Write its crossing coefficient and normalized memory as \(f<1\) and \(\mu\), and its descended endpoint as

\[
z=f(x_B+\mu)<x_B.
\]

The original orbit enters \(x_B\) exactly.  If \(z<x\), the original seed also descends, contradiction.  Hence every surviving counterexample must satisfy the **inverse margin-compression inequality**

\[
\boxed{\quad z\ge x.\quad}
\tag{11}
\]

This is the precise sense in which exact renewal compresses away the descent margin of the terminal target.

Numerically, the cutoff is very small at the currently forced scales: for \(k=10\,439\,860\,591\), even the crude uniform run bound \(s<k\) gives \(E\le300\), hence \(h<500\).  Thus the terminal target's own crossing lies far inside the length range \(93\le j\le301\,993\) for which Rozier–Terracol report a complete absence of paradoxical sequences.  This does not solve the renewal problem—descent can still have margin as small as one and can be compressed away—but it independently confirms that the terminal target is in the short-crossing regime rather than the long-counterexample regime.

## 4. The synchronized/premature dichotomy

Let the uplift before the terminal suffix have coefficient \(C\), memory \(M_P\), and normalized additive cost

\[
K_P=CM_P=\frac{q_P}{2^\ell}.
\]

Exact regeneration gives

\[
x_B=C(x+M_P)=Cx+K_P,
\qquad
x=\frac{x_B-K_P}{C}.
\tag{12}
\]

At the terminal target's first crossing, \(z=f(x_B+\mu)\).  Thus \(z\ge x\) is equivalent to

\[
f(x_B+\mu)\ge\frac{x_B-K_P}{C},
\]

or

\[
\boxed{\quad
(1-Cf)x_B\le Cf\mu+K_P.
\quad}
\tag{13}
\]

There are two fundamentally different cases.

### 4.1 Synchronized case: the hidden descent occurs at the global crossing

If the terminal target's first standalone crossing coincides with the global crossing, then

\[
Cf=\rho<1.
\]

Since every first-crossing coefficient satisfies \(f\ge1/2\),

\[
C=\frac{\rho}{f}<2.
\]

Also \(K_P=CM_P<w\), because \(M_P<w/2\).  The numerator in (13) is therefore \(O(k)\).  Meanwhile

\[
1-Cf=1-\rho\gg k^{-13.3}
\]

up to an absolute constant factor.  Hence in the synchronized case

\[
\boxed{\quad x_B=O(k^{14.3}).\quad}
\tag{14}
\]

On the other hand exact regeneration imposes the ternary congruence

\[
x_B\equiv q_P2^{-\ell}\pmod{3^w}.
\tag{15}
\]

For the terminal-weight cutoff, \(w=d-O(\log k)\), so \(3^w\) is exponential in \(k\), whereas (14) is polynomial.  For large \(k\) the congruence therefore becomes an equality with the least endpoint residue:

\[
\boxed{\quad x_B=Y_P,\qquad
Y_P:=q_P2^{-\ell}\bmod 3^w.\quad}
\tag{16}
\]

Therefore the synchronized case is killed by any theorem of the following form:

> **Endpoint-residue floor target.**  For overcritical coefficient-positive uplifts \(P\) arising in this situation, the least positive endpoint residue \(Y_P\) is super-polynomial in the total crossing length \(k\), or at least exceeds the explicit polynomial bound in (14).

This is a concrete hidden-number theorem, much narrower than “prove mixing.”

### 4.2 Premature case: the hidden descent occurs before the global crossing

If the terminal target's standalone first crossing happens before the global crossing, then coefficient positivity of the full word gives

\[
Cf\ge1.
\]

Now (13) gives no polynomial upper bound on \(x_B\): the uplift coefficient \(C\) can be large enough to hide the terminal contraction inside a still-positive global coefficient budget.  This is the true renewal-hiding regime.

This premature case is the hard core of the first-crossing problem.  It is exactly where the following must combine:

- coefficient budget/chain-decomposition constraints;
- high-run structure;
- endpoint-residue floors;
- collision-multiplicity bounds;
- carry-automaton sign restrictions;
- one-defect dyadic-valuation coincidences.

No bulk Fourier cancellation theorem addresses this case directly.

## 5. Strongest currently justified sufficient inequalities

The following are the sharpest usable inequalities isolated so far.

### 5.1 Exact per-word certificate

For any individual first-crossing word,

\[
r_W>\frac{M_W}{\rho^{-1}-1}
\]

settles the entire residue class.  This is exact and monotone, but the right side is usually enormous when the crossing is shallow.

### 5.2 Run-count sufficient inequality

Since \(M_W<s\), a sufficient descent inequality is

\[
\boxed{\quad r_W(\rho^{-1}-1)\ge s.\quad}
\tag{17}
\]

Conversely, failure implies \(r_W(\rho^{-1}-1)<s\).  This is the inequality behind the splitting/restart theorem.  It is powerful for few runs because long runs force large seeds, but it deteriorates exactly in the high-run regime that remains.

### 5.3 Polynomial roof

Failure implies

\[
\boxed{\quad r_W<s k^{13.3}<k^{14.3}.\quad}
\tag{18}
\]

This is universal, but only polynomial.  Consequently any proof that least realizers of the relevant inverse-renewal structures grow faster than every polynomial would settle the synchronized realizer-floor obstruction.

### 5.4 Forced exact regeneration

If a terminal suffix has weight

\[
e\ge
\left\lceil\log_3\!\left(s k^{13.3}+\frac k2\right)\right\rceil,
\]

then the orbit enters its least realizer exactly.  This is currently the strongest structural constraint extracted from the polynomial roof.

### 5.5 Endpoint-residue exclusion

In the synchronized case, it suffices to prove that

\[
Y_P=\min\{y\ge1:y\equiv q_P2^{-\ell}\pmod{3^w}\}
\]

exceeds the polynomial inverse-renewal target bound.  The exhaustive small-scale spectra in the folder show order-statistic fluctuations, not monotone repulsion, so this cannot be proved by naive monotonicity.

### 5.6 Repetition restrictions

A failing word cannot begin with a long exact square:

\[
|U|<35\log_2 k.
\]

Pure repeated-\(110\) renewal is completely understood: the exact inverse center is \(-5\), every depth-\(r\) positive seed has the form \(x_0=9^r u-5\), and high-depth pure repetition is intrinsically large-seed behavior.  The obstruction is variable composite renewal, not fixed-block repetition.

## 6. The minimal unresolved theorem

The first-crossing half can now be reduced to the following theorem cluster.

### T1. Endpoint-residue floor

For coefficient-positive overcritical strips \(P\) of length \(\ell\), weight \(w\), correction \(q_P\), prove a sufficiently strong lower bound on

\[
Y_P=q_P2^{-\ell}\bmod 3^w
\]

when interpreted as its least positive residue.  The required bound is polynomial in the parent crossing length in the synchronized case, but stronger control is needed for variable premature chains.

This is not presently a theorem.  The folder's exact scans show:

- scale \((19,12)\): minimum residue \(244\), multiplicity one;
- scale \((38,24)\): minimum residue \(692\), multiplicity one;
- larger-scale first realizers fluctuate around mean inverse spacing rather than growing monotonically.

Thus the correct statement is an order-statistic/hidden-number theorem, not a simple floor.

### T2. Collision-channel classification

Endpoint-residue injectivity is false.  At scale \((38,24)\) there are exactly \(267\) collision pairs, all in a rigid channel

\[
q_{\rm high}-q_{\rm low}=4\cdot3^{24},
\]

with ordered positional defects.  The necessary theorem is a classification of such collision channels and a multiplicity bound strong enough to control low endpoint residues.

### T3. One-defect dyadic-valuation coincidence problem

The simplest faithful microcosm is already open.  For valuation words \(1^Uq1^V\), write \(m+1=2^{U+1}A\).  Realization gives

\[
3^{U+1}A\equiv1-2^{q-1}\pmod{2^{q+V}}.
\]

Equivalently,

\[
L=3^{U+1}A+2^{q-1}-1
\]

must have anomalously large dyadic valuation.  The open uniform floor requires exponent \(>1/2\).  The folder correctly isolates two subproblems:

1. classify zero-lift coincidences \(v_2(y_0+1)\) in the positive Bézout pair
   \[
   3^{U+1}A-2^{q-1}y=1;
   \]
2. control positive-lift modular windows \(A=A_0+t2^{q-1}\).

This is the cleanest possible entry point for \(2\)-adic/\(3\)-adic linear-forms methods.  If even this cannot be solved, the full variable-uplift problem is certainly premature.

### T4. Premature inverse-renewal margin obstruction

The full theorem needed is:

> No variable inverse-renewal chain can hit the least realizer of a terminal low-weight suffix while keeping that target's first descended state above the compressed inverse seed.

Equivalently, the simultaneous congruence and margin system

\[
x_B\equiv q_P2^{-\ell}\pmod{3^w},\qquad
x=\frac{x_B-K_P}{C},\qquad
z=f(x_B+\mu)\ge x
\]

must have no solutions in the coefficient-compatible premature regime.  This is the exact hidden-number/core problem.

### T5. Inverse-limit divergence theorem

Independently of all first-crossing work, one must prove

\[
r_L\to\infty
\]

along every coefficient-positive infinite inverse branch.  Otherwise divergence is not excluded.  The inverse-renewal methods above are likely transferable, but this is a separate theorem, not a corollary.

## 7. Recommended proof-attack order

### Priority 1: attack the one-defect valuation problem

This is the smallest problem that still contains the essential divisibility-versus-size conflict.  Useful methods to test:

- \(2\)-adic linear forms in logarithms;
- primitive-root/order constraints modulo \(3^a\) and \(2^b\);
- exact Bézout lattice reduction;
- classification of zero-lift saturation families;
- positive-lift modular-window counting.

A solution would not prove Collatz, but it would be the first uniform realizer-floor theorem in the right microcosm and would likely supply the correct machinery for collision channels.

### Priority 2: make the inverse-freezing reduction executable

Implement a verifier that, for small/moderate first-crossing words:

1. computes \(E(k,s)\) exactly;
2. identifies the first forced-exact terminal split;
3. computes the endpoint congruence and margin-compression data;
4. classifies the example as synchronized or premature.

This will not prove the asymptotic theorem, but it will turn the reduction into exact regression-tested machinery and clarify which finite objects represent the premature regime.

### Priority 3: combine chain decomposition with renewal cuts

Van Tol's chain decomposition is already formalized in Lean and gives exact record-low/block-budget structure.  It should be transported into the renewal analysis.  The key question is:

> Which chain blocks can serve as terminal descent shadows, and how does the block deficit budget constrain the coefficient \(C\) of the preceding uplift?

This is underexplored in the current folder.  It may constrain the premature case more strongly than arbitrary splits do.

### Priority 4: endpoint spectra as a theorem target, not merely data

Existing scans are consistent with random order statistics.  That is useful negative evidence: monotone repulsion is false.  The correct target is a distributional or multiplicity theorem.  The positional decoder and fixed-target arithmetic-progression audit are the right tools.

### Priority 5: defer further pinned-LLT refinement

The resonance/LLT certificate may be valuable for inverse-limit distribution questions, but it cannot prove the extremal realizer floor by itself.  Further work on Lemma M should be secondary until T1/T3/T4 have been seriously attacked.

## 8. Bottom line

The proof program has narrowed, not closed.  The strongest exact development available now is:

\[
\boxed{
\text{A counterexample must inverse-freeze onto a terminal target whose own crossing is logarithmically short.}
}
\]

The remaining first-crossing obstruction is a concrete mixed \(2\)-adic/\(3\)-adic hidden-number problem involving endpoint residues, collision channels, and inverse-renewal margin compression.  That is the correct next battlefield.  It is harder than polishing the analytic certificate, but unlike the analytic certificate it attacks the actual pointwise obstruction.

No claim in this memo should be represented as a proof of Collatz.  The immediate objective is to prove or refute the one-defect uniform floor and then use the resulting machinery on the endpoint-residue/renewal system.
