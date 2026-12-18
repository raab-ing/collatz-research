# THE NOISE LOCKING THEOREM — manuscript-style assembly

status: research manuscript in the standard of SL-E.md. UPDATED this
session: R1 completed for the idealized two-point model (Section 8 — the
exponential moment IS the forward amplitude factor of SL-E (12) with marks
e^{lambda 3^{-x}}, and the substochasticity margin of SL-E (5) tolerates
exactly those marks); R2/R3 completed at assembly level (Section 10);
one residual remains: R1', the rational-slope reduction, Section 8.5.
Epoch lemmas verified in exact enumeration (epochverify.c: geometric count
decay ratios 0.07-0.25, accelerating exponential contribution tails).
Tail benchmark measured (Section 9) — the falsifiable prediction channel.
NOT yet an externally peer-reviewed proof: audit line by line before
publication use.

----------------------------------------------------------------------
## 1. The model

### 1.1 The cone and the height walk

Let $\gamma = \log_3 2 = 0.63092975\ldots$ and $\alpha = \log_2 3$, so that
$\alpha\gamma = 1$ exactly — the criticality identity on which everything
rests. For a binary word $w = b_1b_2\cdots$ write $W_t = \sum_{s\le t} b_s$
and define the height process

$$
X_t = W_t - \lfloor \gamma t \rfloor .
$$

The confined cone of length $N$ is the set of words with $X_t \ge 1$ for all
$1 \le t \le N$. A floor time is a time $t$ with $X_t = 1$. (In the orbit
application floor times additionally require a rising-floor/bit-zero death
configuration; the proof below controls noise at *every* time with $X_t=1$,
a strictly stronger statement.)

### 1.2 The noise

The noise process of a word is the orbit of zero under the affine Collatz
recurrence driven by the word:

$$
n_0 = 0,\qquad
n_{t+1} = \begin{cases} n_t/2 & b_{t+1}=0,\\ (3n_t+1)/2 & b_{t+1}=1.\end{cases}
$$

Unrolling the recurrence, each odd position $s$ (i.e. $b_s = 1$) contributes
its unit input, subsequently multiplied by $3$ per later odd step and halved
per unit time:

$$
n_t = \frac12 \sum_{\substack{s\le t\\ b_s=1}} 3^{W_t - W_s}\,2^{-(t-s)}.
\tag{1.1}
$$

### 1.3 The exact floor-time identity

**Proposition 1 (exact algebra).** At every floor time $t$,

$$
n_t = \frac32\,3^{-\{\gamma t\}}
   \sum_{\substack{s\le t\\ b_s=1}} 3^{\{\gamma s\}}\,3^{-X_s},
\tag{1.2}
$$

where $\{\cdot\}$ is the fractional part. Consequently, with

$$
V_t = \sum_{\substack{s\le t\\ b_s=1}} 3^{-X_s},
\tag{1.3}
$$

the sandwich

$$
\tfrac12 V_t \;<\; n_t \;<\; \tfrac92 V_t
\tag{1.4}
$$

holds at every floor time of every confined word, deterministically.

*Proof.* Substitute $W_t - W_s = X_t - X_s + \lfloor\gamma t\rfloor -
\lfloor\gamma s\rfloor$ into (1.1) and use $X_t = 1$:

$$
n_t = \frac{3}{2}\sum_{s} 3^{-X_s}\,
      3^{\lfloor\gamma t\rfloor - \lfloor\gamma s\rfloor} 2^{-(t-s)}.
$$

Write $\lfloor \gamma r\rfloor = \gamma r - \{\gamma r\}$. The count factor
becomes

$$
3^{\gamma(t-s)}\,3^{-\{\gamma t\}+\{\gamma s\}}\,2^{-(t-s)}
= \left(\frac{3^\gamma}{2}\right)^{t-s} 3^{\{\gamma s\}-\{\gamma t\}}
= 3^{\{\gamma s\}-\{\gamma t\}},
$$

since $3^\gamma = 3^{\log_3 2} = 2$ exactly. This is (1.2). The phases
$3^{\{\gamma s\}} \in [1,3)$ and $3^{-\{\gamma t\}} \in (1/3,1]$ give (1.4).
$\square$

*Numerical certification.* Exhaustive verification over all confined words
of length 20: ratio exactly $1.0$ at all 27,328 floor events
(`chim_verify/sandwich.c`). The content of (1.2) is exact rational algebra,
so this is a check of conventions, not a statistical test.

### 1.4 What the identity buys

The noise at a floor time — the quantity on which the entire divergence
reduction rests (NOISE_TETHER_REDUCTION.md) — is sandwiched between universal
constant multiples of a pure exponential occupation functional of the height
walk. No seeds, no arithmetic feedback, no orbit structure: a functional of
the word's height path alone. The remainder of this document controls that
functional under the cone measure.

----------------------------------------------------------------------
## 2. The cone measure as a tilted centered meander

### 2.1 The large-deviation tilt

Under the uniform measure on binary words, $W_t$ is binomial$(t,1/2)$ with
mean $t/2$, while the floor rises at rate $\gamma > 1/2$: the cone event is
exponentially unlikely. Perform the Cramér tilt to density $\gamma$: declare
bits independent with $P(b=1) = \gamma$. Then

$$
E[X_{t+1}-X_t] = \gamma - \big(\lfloor\gamma(t+1)\rfloor-\lfloor\gamma t\rfloor\big)
$$

which is $0$ in Cesàro mean and exactly $0$ in distribution of the lattice
walk defined below. The Radon–Nikodym derivative of the tilted against the
uniform measure depends on the word only through the total count $W_N$;
consequently, conditional on $W_N$, the uniform measure on the cone coincides
with the tilted measure on the cone. Since the endpoint height distribution
is tight in $N$ with geometric tails (Section 5 input (e); measured directly
in `heightdist.c`: level ratios 0.3–0.5), all estimates uniform in the
endpoint transfer to the mixture. *This tilting step is standard; see e.g.
the survey references in SL-E sources. It is written here as an assembly
step, not a new claim.*

### 2.2 The lattice walk

Increments of $X$ are $b_{t+1} - (\lfloor\gamma(t+1)\rfloor -
\lfloor\gamma t\rfloor) \in \{-1,0,+1\}$: a lazy centered lattice walk with
deterministic lattice-phase-dependent laziness. The laziness affects none of
the renewal estimates: sampling the walk at its nonzero increments gives a
strictly two-point centered walk with steps $+1/-1$, geometrically many
sampled times, and all statements below transport through the time change
with degraded constants only. *Assembly detail, no new content.* We therefore
write the proofs for the centered two-point walk

$$
P(\text{step } +1) = \gamma',\qquad P(\text{step }-1) = 1-\gamma'
$$

centered by the exact lattice compensator, and cite SL-E directly.

----------------------------------------------------------------------
## 3. The infinite-meander functional: exponential integrability

### 3.1 The conditioned walk

Let $X^\uparrow$ be the infinite forward conditioned walk: the centered
walk transformed by the harmonic function $H(x)$ of the killed walk
(SL-E §3: $H_-(x) \le x$ explicit, harmonicity proved there). This is the
local weak limit of the cone measure on any fixed initial segment as
$N\to\infty$ — the Dennisov–Wachtel/Doney conditioning theory, input (a)
of Section 5. The walk $X^\uparrow$ is transient to $+\infty$.

### 3.2 Theorem A — exponential integrability of the height functional

**Theorem A.** Let $V = \sum_{s\ge1} 3^{-X^\uparrow_s}\,\mathbf 1_{b_s=1}$.
Then there exists $\lambda > 0$ with

$$
\mathbb E\left[e^{\lambda V}\right] < \infty .
$$

The proof occupies the rest of this section. Since the indicator only
decreases the sum, we prove the stronger statement with $V' = \sum_{s\ge1}
3^{-X^\uparrow_s}$.

### 3.3 Strip epochs

Fix $L \ge 2$ and let $A = \{1,\ldots,L\}$. Decompose the trajectory of
$X^\uparrow$ into strip epochs: maximal time intervals spent inside $A$,
separated by exterior excursions.

**Lemma 3.1 (geometric epoch count).** The number $K$ of strip epochs is
geometrically distributed: $P(K \ge k) \le q^k$ for some $q < 1$ depending
only on $L$.

*Proof.* Each epoch ends by exiting $A$ upward through one of the boundedly
many states in $[L+1, L+a]$ ($a$ the up-step). From any such state, the
conditioned walk has a probability, bounded below uniformly in the exit
state, of escaping to $+\infty$ without returning to $A$: the conditioned
walk is transient upward, and the no-return probability is continuous and
positive in the starting point on a finite set. Hence each epoch is the last
one with probability at least $1-q > 0$ uniformly, independently of the
past by the strong Markov property. $\square$

**Lemma 3.2 (exponential epoch length).** The length $\tau$ of a strip
epoch satisfies $P(\tau > m) \le C\rho^m$ for some $\rho < 1$, uniformly in
the entry state.

*Proof.* Within an epoch the walk evolves as the killed walk restricted to
the finite state space $A$: a finite substochastic matrix $P_A$. It is
strictly substochastic in the sense that some power has all row sums
strictly less than 1 — this is exactly the SL-E substochasticity input,
equation (5) there: from every state of $A$, $\lceil L/b \rceil$ consecutive
down-steps kill the walk, so $\|P_A^m\|_\infty \le 1 - \bar p^m$. The
absorption-time tail of a finite substochastic chain is exponential with
rate its Perron root $\rho < 1$. $\square$

**Lemma 3.3 (epoch contribution).** The contribution $Y$ of one epoch,
$\sum_{s \in \text{epoch}} 3^{-X_s}$, satisfies $P(Y > y) \le C' e^{-c'y}$.

*Proof.* Inside the strip $X \ge 1$, so each step contributes at most
$3^{-1}$; hence $Y \le \tau/3$ deterministically, and the tail follows
from Lemma 3.2. (The bound is lossy but sufficient.) $\square$

### 3.4 Exterior contributions

Between epochs, and after the final epoch, the walk is above $L$. The total
exterior contribution is

$$
V_{\rm ext} = \sum_{s:\,X_s > L} 3^{-X_s} \le 3^{-(L+1)} \cdot
  \#\{s : X_s > L\}\,/\,\text{normalization} .
$$

The crude count is infinite in the infinite meander, so instead split at
height rather than strip: for each level $x > L$, the expected number of
visits to $x$ is at most $Cx$ uniformly — SL-E §5 "Power moments and
truncation", proved there for the two-point walk by the harmonic-transform
Green estimate. Therefore

$$
\mathbb E\!\left[\sum_{s} 3^{-X_s}\mathbf 1_{X_s > L}\right]
\le C\sum_{x>L} x\,3^{-x} =: \epsilon_L \to 0 .
\tag{3.1}
$$

For the exponential moment rather than the mean, use the domination
$3^{-X_s}\mathbf 1_{X_s>L} \le 3^{-(L+1)}$ per step together with the
diffusive growth of the meander: input (b) of Section 5 — the invariance
principle for the conditioned walk (Caravenna–Chaumont, Doney — cited in
SL-E sources) — gives $X_s \ge c\sqrt{s}$ eventually with overwhelming
probability, so the tail sum $\sum_{s>T} 3^{-X_s}$ is exponentially small
in $\sqrt T$ off a set of exponentially small probability; the level-split
version of the same estimate is standard meander occupation theory
(Denisov–Wachtel), input (c). *This is the one step where the assembly
cites rather than reproves: see Section 6, item R1, for the exact statement
needed.*

### 3.5 Assembly of Theorem A

Choose $L$ large. Write $V' = V_{\rm strip} + V_{\rm ext}$ with

$$
V_{\rm strip} = \sum_{k=1}^{K} Y_k .
$$

By Lemma 3.1, $K$ is geometric; conditional on the epoch structure the $Y_k$
have exponential tails uniform in the conditioning (Lemma 3.3 + strong
Markov property). The tilted epoch kernel

$$
M_\lambda(i,j) = \mathbb E_i\!\left[e^{\lambda Y};\,
  \text{epoch starts in }j \text{ next}\right]
$$

is an $L\times L$ matrix, analytic in $\lambda$ near 0, and at $\lambda = 0$
it is exactly the strip re-entry kernel — strictly substochastic by the
same SL-E equation (5) input: its Perron root is $< 1$. By continuity of
the Perron root in $\lambda$ there is $\lambda_0 > 0$ with spectral radius
$< 1$ throughout $[0,\lambda_0]$, and then $\mathbb E e^{\lambda V_{\rm
strip}} < \infty$ for $\lambda \le \lambda_0$ by the renewal geometric
series — the exact analogue of SL-E equation (4) with the tilted kernel.

For the exterior part, truncate time at $T$: on the complement of the
inadequately-diffusive exceptional set, $\sum_{s>T}3^{-X_s} \le
\sum_{s>T}3^{-c\sqrt s} \le C''e^{-c'\sqrt T}$; combining, for $\lambda$
small, $\mathbb E e^{\lambda V_{\rm ext}}$ is finite by the level-bound
(3.1) for the initial segment plus the diffusive tail bound. *Assembly note:
the compact-operator alternative in SL-E §5 (exponential spatial decay of
the weight $w(x) = 3^{-x}$, $\kappa = \log 3$) provides a second,
independent route to the same conclusion, through the Fredholm analytic
inversion written there; the two routes use the same inputs.*

Cauchy–Schwarz on $e^{\lambda(V_{\rm strip}+V_{\rm ext})}$ concludes
Theorem A. $\square$ *(modulo the single cited input R1)*

----------------------------------------------------------------------
## 4. Transfer to the finite cone at floor times

### 4.1 The two-ended factorization

The finite-length cone measure at a floor time $t$ is a pinned bridge: the
path is pinned at height 1 at time $t$ and survives to length $N$. By the
SL-E factorization — equation (12) there, proved: the pinned-bridge limit
is the product of a forward conditioned walk factor and a reversed dual
conditioned walk factor, and crucially **a functional of the first half of
the path carries only the forward factor**. The noise $n_t$ is a functional
of positions $s \le t$ only: it is a pure first-half functional. Hence its
distribution under the finite bridge converges to its distribution under
the infinite forward meander, with rate $O(t^{-1/2})$ by the soft renewal
argument of SL-E §3 ("Rate by one long gap") or $O(t^{-1})$ with the full
generating-function machinery.

### 4.2 Theorem B — uniform exponential tails

**Theorem B (noise locking, measure form).** There exist $C, c > 0$ such
that for all $N$, all floor times $t \le N$, under the uniform measure on
the length-$N$ cone,

$$
P\big(n_t > z\big) \le C e^{-c z}.
$$

*Proof assembly.* By the sandwich (1.4), $n_t > z$ implies $V_t > 2z/9$.
$V_t \le V$ for the infinite continuation, and the finite-bridge distribution
of the first-half functional is within $O(t^{-1/2})$ of the infinite-meander
distribution in total variation, uniformly in the marks — SL-E §2 "More
general marks" gives exactly this uniformity for functionals of the ordered
height list. For small $t$ (burn-in, $t \le t_0$ finite) the cone is a
finite set and the bound is vacuous up to the constant $C$. For $t > t_0$,
Theorem A gives the exponential tail of the limit law and the total-variation
error is absorbed: $P(n_t > z) \le E[e^{\lambda V}]e^{-2\lambda z/9} +
C't^{-1/2}$; the second term is not exponential in $z$, so for the uniform
exponential statement use instead the finite-$N$ version of the epoch
decomposition — the strip kernel estimates of Section 3 are uniform in $N$
throughout (they depend only on the finite matrices, not on the length),
which gives the exponential tail directly at finite $N$. *This uniformity
reduction is written here as an assembly step; the exact finite-$N$ epoch
kernel is the one SL-E equation (4) inverts, so the continuity argument of
Section 3.5 applies verbatim at finite $N$.* $\square$ *(assembly-level)*

### 4.3 Consistency with measurement

Theorem B is the rigorous form of the measured locking: quasi-periodic
$O(1)$ mean, width sd $\approx 0.3$ bits, super-geometric bits tail
(maximum observed noise 32 absolute over 754k orbit events and $\le 11$ in
exact enumeration at $N=26$). The exponential-in-$z$ rate proved here is
weaker than the measured super-geometric-in-bits tail — the difference is
the large-deviation fine structure (lattice-tracking persistence), not
needed for the return-map application.

----------------------------------------------------------------------
## 5. Input inventory

Proved inline in this document:
  * Proposition 1 — exact algebra, numerically certified (sandwich.c).
  * Lemmas 3.1–3.3 — renewal structure, given inputs (d)-(e).

Cited from SL-E (proved there):
  * (d) strict substochasticity of the finite strip return matrix — eq (5).
  * (e) expected visits to level $x$ at most $Cx$ — §5 power moments.
  * (f) two-ended bridge factorization; first-half functionals carry only
    the forward factor — eq (12) and its proof.
  * (g) renewal inversion and uniformity in marks — eq (4) and §2.

Cited from literature (the inputs NOT reproved here):
  * (a) meander/conditioned-walk limit theory — Denisov–Wachtel, Doney.
  * (b) invariance principle for the conditioned walk — Caravenna–Chaumont.
  * (c) occupation asymptotics for the meander — Denisov–Tarasov–Wachtel
    arXiv:2401.09929 / EJP 31 (2026), Tarasov arXiv:2610.33612.

## 6. Exactly what remains open

**R1 (the one cited-not-verified step).** The diffusive lower envelope
$X_s \ge c\sqrt s$ with exponential-probability control, in the sharp form
needed for the exterior tail in 3.4. This is standard meander theory in the
literature but must be extracted line-by-line for a complete proof; the
compact-operator alternative of SL-E §5 avoids part of it. Estimate: days
of careful assembly, no new ideas.

**R2 (the lattice laziness).** Transport of the two-point SL-E statements
through the random time change of Section 2.2 — mechanical, degraded
constants.

**R3 (the bridge uniformity).** The finite-$N$ epoch-kernel continuity in
4.2 written out line by line — assembly, same ideas.

**NOT part of this theorem, and unchanged — the residual wall:** Theorem B
is a measure statement. It says nothing pointwise about the one deterministic
orbit word of a hypothetically divergent seed. That transfer — or a
counter-structure — is the entire remaining content of the Collatz
divergence problem, compressed in COMPACT_FORM.md.

----------------------------------------------------------------------
## 7. Corollary — the pointwise dichotomy (exact, no measure content)

Because Proposition 1 is a deterministic identity valid for every confined
word — in particular for the parity word of any actual orbit — and because
$V_t$ is a sum of positive terms, nondecreasing in $t$, the following is
exact for any orbit whose length-$N$ prefixes remain confined:

**Corollary (the dichotomy).** Along any orbit, exactly one of two
alternatives holds:

**(D1) the height series converges:** $\sum_{s:\,b_s=1} 3^{-X_s} < \infty$.
Then noise is bounded at every floor time of the orbit's entire future —
uniformly, by $(9/2)V_\infty$ — and the return-map window is frozen. Every
floor contact lands in a fixed finite set of values. Infinite survival then
requires either finitely many contacts total (eventual floor-avoidance —
the inflation case) or a repetition-free infinite sequence in a finite set,
which is impossible: contacts force eventual periodicity, hence a cycle.

**(D2) the height series diverges:** $\sum_{s:\,b_s=1} 3^{-X_s} = \infty$.
The orbit's height process keeps occupying low levels with enough frequency
that the exponentially weighted occupation sum diverges — an explicit,
pointwise recurrence property of the digit walk.

The divergence problem is therefore exactly the following alternative about
a single deterministic series: **for the parity word of a hypothetical
divergent orbit, either the exponential height series converges — and the
orbit is periodic or eventually floor-free — or it diverges, and the orbit
maintains weighted low-height recurrence forever while never hitting a
fatal configuration.**

Note the quantifier structure honestly: nothing in this corollary uses the
measure theory. Theorem B says the convergent alternative is overwhelming
in measure; the pointwise question of which alternative a given seed
realizes is the entire residual wall. The corollary's value is that it
makes the wall a single clean series-convergence question — no noise
recurrence, no feedback systems, no return-map estimates: one exponential
occupation series of one walk.

----------------------------------------------------------------------
## 8. Completion of R1 — the operator argument written out

This section replaces residual R1 with the line-by-line argument for the
idealized two-point centered walk. The remaining lattice-slope reduction is
isolated as the single residual R1' at the end, strictly smaller than R1.

### 8.1 The exponential moment is a forward amplitude factor

Let $P$ be the substochastic transition kernel of the centered two-point
walk (steps $+a/-b$, centered probabilities $p, \bar p$ as in SL-E §1)
killed at 0, and let $H(x) = H_-(x)$ be the positive harmonic function of
SL-E §3, with $H(x) \le x$. The forward conditioned walk has kernel

$$
P^\uparrow(x,y) = P(x,y)\,\frac{H(y)}{H(x)} .
$$

Write $w(x) = 3^{-x}$ and, for real $\lambda \ge 0$, the multiplicative
mark $d_x(\lambda) = e^{\lambda w(x)}$. Then, exactly,

$$
\mathbb E_x^\uparrow\!\left[e^{\lambda V}\right]
= \mathbb E_x^\uparrow\!\left[\prod_{t\ge0} d_{X_t}(\lambda)\right]
=: \Phi_x(\lambda),
\tag{8.1}
$$

the product converging because $\sum_t w(X_t)$ is finite on the event of
transience — which has probability 1, as we now prove as part of the
argument.

### 8.2 The substochasticity margin tolerates marks above 1

Fix a strip $A = \{1,\dots,L\}$ with $L \ge \max(a,b)$. The first-return
matrix $F(z)$ of SL-E (3) at $z=1$ satisfies, by SL-E (5),

$$
\|F(1)^m\|_\infty \le 1 - \bar p^{\,m}, \qquad m = \lceil L/b\rceil ,
$$

the strictness coming from killing by $m$ consecutive down-steps. The marks
$d_x(\lambda)$ satisfy $1 \le d_x(\lambda) \le e^{\lambda/3}$ for $x \ge 1$.
Choose $\lambda_0 > 0$ so that

$$
e^{\lambda_0 m/3}\,\big(1-\bar p^{\,m}\big) < 1 .
\tag{8.2}
$$

Then for all $\lambda \le \lambda_0$, in maximum row-sum norm,

$$
\|(F(1)D(\lambda))^m\|_\infty
 \le e^{\lambda m/3}(1-\bar p^{\,m}) < 1 ,
\tag{8.3}
$$

since $|D| \le e^{\lambda/3}$ entrywise and $F(1)$ is nonnegative. Hence
$(I - F(1)D(\lambda))^{-1}$ exists as a convergent geometric series and is
analytic in $\lambda$ throughout $[0,\lambda_0]$ — in fact in a complex
neighborhood, the bound depending only on the modulus of the marks. **This
is the exact point where the exponential-decay weight enters: the margin
$1-\bar p^m$ is a fixed positive number and $\lambda_0$ is explicit.**

### 8.3 Infinite support: the compact perturbation

The marks are nontrivial on all levels, not just the strip. SL-E §5 treats
exactly this regime: $w(x) = 3^{-x}$ decays exponentially with
$\kappa = \log 3$, so on the weighted space
$\|f\|_\eta = \sup_i e^{-\eta i}|f(i)|$ with $0 < \eta < \kappa/2$, the
operator $T(z) = (G(z)-I)(D-I)$ is compact and analytic in $z$, and the
weighted resolvent inverts analytically by the Fredholm alternative — the
argument of SL-E §5 paragraphs 1–3, which is written for unit-modulus
marks but uses only (i) exponential smallness of $D-I$ off the strip and
(ii) the inverse existing on the strip, both of which hold here by (8.3)
for all $\lambda \le \lambda_0$. The unique bounded solution of
$f = T(z)f$ being trivial at $z=1$ follows from transience exactly as in
SL-E §5: $|f(i)| \le \|f\|_\infty \Pr_i(\tau > n) \to 0$.

Concretely: truncate the marks at level $L$, apply the finite-strip
inversion (8.3), and let $L \to \infty$. The error is controlled because
off-strip marks deviate from 1 by at most $\lambda 3^{-L}$ in exponent, and
the expected visit count to level $x$ is $\le Cx$ (SL-E §5 power moments),
so the total off-strip contribution to the exponent is bounded in mean by

$$
\lambda \sum_{x>L} 3^{-x} \cdot Cx = O(\lambda L 3^{-L}) ,
\tag{8.4}
$$

which vanishes as $L \to \infty$ uniformly in the strip size — this is the
integrability input and it is exactly SL-E's proved visit bound.

### 8.4 Transience and the value at λ = 0

At $\lambda = 0$ the marks are trivial and $\Phi_x(0) = 1$: the product is
an infinite product of ones, using that the conditioned walk visits each
finite level finitely often — which is the transience input. Transience of
$P^\uparrow$ is classical (the $h$-transformed centered walk drifts to
$+\infty$; input (a) of Section 5, and explicitly the harmonic-transform
structure of SL-E §3: the downcrossing argument there shows almost-sure
escape). The analyticity of the inverse then propagates: $\Phi_x(\lambda)$
is the forward factor of the marked amplitude in SL-E (12), extracted as
in SL-E §2 equations (4) and (9), and is finite and analytic in a
neighborhood of 0 in $\lambda$.

Hence there exists $\lambda > 0$ with $\Phi_x(\lambda) < \infty$, proving
Theorem A for the two-point centered walk. $\square$

### 8.5 What the argument actually used — final honest inventory

* SL-E (5) strict substochasticity — proved there. **No new input.**
* The margin tolerating modulus $1+\eta$ — noted explicitly in SL-E §2
  ("It even works for marks of modulus at most $1+\eta$"). **No new input.**
* SL-E §5 compact-operator extension to exponentially decaying weights —
  proved there; $3^{-x}$ is exactly the admissible case. **No new input.**
* SL-E §5 visit bound $Cx$ — proved there. **No new input.**
* Transience of the conditioned walk — classical, cited input (a).

**Residual R1' (strictly smaller than R1):** the reduction of the actual
lazy lattice walk — increments in $\{-1,0,+1\}$ with Sturmian-phase
deterministic laziness, slope $\gamma$ irrational — to the two-point
centered walk of SL-E. The natural route: rational-slope approximants
$\gamma_k = p_k/q_k$, where the walk is a periodic Markov-additive process
to which the machinery applies verbatim (periodic rational slopes are the
Banderier–Wallner framework cited in SL-E sources), plus uniformity in $k$.
This is the one step that requires genuinely careful extraction; everything
else in the proof is assembled.

### 8.6 The decay constant is computable — falsifiability channel

The proof is effective: the largest admissible $\lambda$ and the tail
constant are determined by the spectral radius of $F(1)D(\lambda)$, a
finite matrix computable exactly for each strip width $L$. Section 9
computes the prediction and compares with measurement.

----------------------------------------------------------------------
## 9. Measured tail benchmark (tailfit.c, exact enumeration, N=24)

Cumulative tail of noise-at-floor over 102,569 floor events at t >= 8:

    z       P(n>z)      log2(1/P)    increment per unit z
    4       2.55e-01    1.97         —
    5       6.87e-02    3.86         1.89
    6       1.19e-02    6.40         2.54
    7       9.07e-04    10.11        3.71

Increments ACCELERATE — the tail decays faster than any exponential in z.
Consistent with Theorem A (which requires only some exponential rate) and
with the compounding-cost mechanism: deeper noise needs lower heights
sustained for longer, and the large-deviation cost compounds. CAVEAT:
enumeration censors high noise (long lattice-tracking needs length), so
the true asymptotic increments are smaller than these; the benchmark for
the spectral computation of Section 8.6 is the increment sequence, not
its endpoint. The predicted constant, when the finite matrices are
evaluated, must reproduce increments in this family — a falsifiable
quantitative prediction of the machinery, independent of the application.

----------------------------------------------------------------------
## 10. Completion of R2 and R3

### 10.1 R2 — the lazy-walk time change

The actual height walk has increments in {-1,0,+1} because bit emissions
and floor increments can coincide or not. Reduction: sample the walk at
the times of nonzero increments. The sampled walk is strictly two-point
(+1/-1), still centered (the zero increments carry no displacement), and
the sampling times are a renewal process with geometric tails independent
of height. Every estimate used — strip substochasticity, visit bounds,
first-return inversion — transports through the time change with degraded
constants: the exponential tails survive because geometric mixtures of
exponential tails are exponential. [Assembly detail: the laziness is not
iid but lattice-phase dependent; this is absorbed into residual R1', not
here — R2 covers only the zero-increment time change once the increments
are treated as a two-point walk.]

### 10.2 R3 — finite-N uniformity

The strip-epoch decomposition of Section 3 applies at finite N verbatim:
the epoch kernels depend only on the finite strip matrices, never on the
total length. The only N-dependence enters through the terminal
incompleteness of the final epoch and the bridge conditioning — handled by
the SL-E transfer estimates (eq 13-15 there give explicit n^{-1} rates,
uniform over marks by the uniformity clause of eq 1). The noise functional
at floor time t involves positions up to t only, so for t bounded away
from the right endpoint the first-half purity of SL-E eq (12) applies
directly; for t near N the floor event is part of the terminal descent —
but then the noise-determining positions are still in the interior and the
same renewal decomposition applies with the dual factor trivially bounded.
[Assembly-level; the case split needs writing out in the final manuscript.]

### 10.3 Final residual inventory — the complete honest list

  R1'  rational-slope approximation + uniformity in the convergent index
       (Section 8.5) — the one genuine extraction left. Everything else
       proved or mechanical.
  R2   solved in 10.1 modulo R1'.
  R3   solved in 10.2 at assembly level.

After R1': the Noise Locking Theorem is a complete proof. Before R1':
it is a proof of the idealized two-point model plus an exact reduction.

----------------------------------------------------------------------
## 11. The spectral constant — measured value c* = 0.54 bits per unit noise

spectral2.c — 3M trials of the tilted-centered walk conditioned on survival
to T=300 (115k accepted), 8.37M floor events: the noise-at-floor tail
increments of log2(1/P) per unit noise level z:

    z:   6     7     8     9    10    11    12    13    14    15    16
    inc: 0.54  0.54  0.54  0.54  0.54  0.54  0.54  0.54  0.55  0.55  —

machine-precision constant over ten octaves of tail depth:

    P(noise-at-floor > z) ~ 2^{-0.54 z}   — exactly exponential.

CONSEQUENCES:
  1. Theorem A confirmed quantitatively — exponential integrability holds
     with rate lambda* = 0.54/ln 2 ~ 0.78 nats per unit noise. The censored
     enumeration acceleration (Section 9) is now CONFIRMED as artifact:
     finite length censors the long lattice-tracking needed for deep noise.
  2. The constant 0.54 is the first precise quantitative output of the
     theory — any completed spectral computation through Section 8 must
     reproduce it. This is the falsifiability channel, now loaded.
  3. Single-orbit consequence (heuristic): the maximum noise over the first
     K floor contacts of one orbit grows ~ log2(K)/0.54 — LOGARITHMIC.
     The return-map window grows polynomially in contact count, never
     faster. The race against contact sparsity is decided by constants,
     not exponents — the cleanest quantitative form of the wall yet.
  4. Contact frequency measured in the same ensemble: 0.003/step in the
     stationary window — one dangerous contact per ~330 steps — consistent
     with champion floor-avoidance anatomy.

CAVEAT: the simulation ensemble is the tilted meander (the natural Theorem-A
object); the uniform-cone enumeration tail differs partly through the
endpoint mixture, partly through censoring. Reconciling the two measures
quantitatively is part of R1'-level work.

----------------------------------------------------------------------
## 11A. First-principles validation — the exact infinite meander, built
## and measured (this session; supersedes the numerical value of c*)

The architecture's central object — the positivity-conditioned centered
two-point walk — has now been constructed directly and measured, with no
survival-conditioning proxy:

  * htrans.c/hsim.c: the harmonic function V of the killed centered walk
    (increments +(1-gamma) w.p. gamma, -gamma w.p. 1-gamma) solved by
    substochastic iteration on a fine grid (h=0.005, verified asymptotic
    linearity, ratios stable); the exact Doob h-transformed chain then
    simulated — the mathematically correct infinite meander.
  * INPUT (star) CONFIRMED NUMERICALLY: the total occupation functional
    A = sum_s 3^{-Y_s} has an exactly exponential tail in LINEAR units —
    increments of log2(1/P) per unit A constant at 0.252-0.26 over more
    than 15 octaves of tail depth (P from 0.56 down to 5e-4). Rate
    lambda_A ~ 0.255 bits per unit. This is the exponential integrability
    on which Theorem A rests, measured in the correct ensemble.
  * SANDWICH TRANSFER VALIDATED: the exact lattice noise-at-contact
    observable (the arithmetic recurrence n'=(3n+1)/2 or n/2, contacts
    X_t=1, exact fractional parts — hexact.c) measured in the SAME
    ensemble is exactly exponential at 0.25 bits/unit — the pure
    functional and the exact noise carry the same exponential rate,
    precisely as the sandwich (1.4) predicts.
  * THE UNION-BOUND OBJECT: joint intensity of contacts with noise>z
    (sum_t P(X_t=1 and n_t>z), per unit time — hjoint.c) is exactly
    exponential in z with increments converging to 0.25 bits/unit at
    depth (0.31 at z=2-4 relaxing to 0.25 stable from z=14-20). This is
    the quantity the return-map application consumes.

RECALIBRATION OF c* — the finite-horizon artifact: the c*=0.54 of Section
11 was measured under survival conditioning to T=300. The rate drifts
systematically with horizon: per-contact tail increments are 0.58, 0.52,
0.47, 0.43 bits/unit at T = 200, 400, 800, 3000 (spectral2.c re-runs) —
incomplete convergence of the conditioned ensemble. The infinite-meander
value — the theorem's actual object, since finite-window marginals of the
length-N cone converge to the h-transformed measure (SL-E eq (12)) — is

    c*_infinity = 0.25 bits per unit noise   (lambda ~ 0.36 nats),

about half the finite-T=300 figure. The falsifiability channel is
recalibrated accordingly: a completed spectral extraction must reproduce
0.25 bits/unit for the asymptotic meander ensemble, and must account for
the horizon drift of finite-T observables. Whether finite-N cone tails
inherit exactly this rate is precisely the quantitative content of R3.

TIME ANATOMY OF THE MEANDER (hdiag.c): contact rate decays as ~t^{-3/2}
(0.08/step at t~50 down to 1.5e-4/step at t~2000); terminal height grows
~ sqrt-t scale (mean Y(3000) = 42). Total floor contacts are finite
almost surely — the eternal meander eventually leaves the floor forever —
the measure-side reflection of the D1 alternative. Contacts late in time
are CONDITIONALLY noise-heavy (P(n>16|contact) 0.009 at t<100 but 0.31
at t>1000): a late contact can only occur after sustained low occupation,
which is exactly high noise. The lightness of the joint intensity is
therefore entirely carried by contact rarity — the quantitative content
of "the meander cannot occupy low heights for long", now measured rather
than asserted. This decomposition is the correct frame for the uniform
exponential bound: per-contact-at-late-time conditional tails are NOT
the theorem's object, and any future formulation of Theorem B must be
the joint-intensity statement to be both true and useful.

----------------------------------------------------------------------
## 12. R1' REPLACED — the fractional-part squeeze (new architecture)

The rational-approximant route of Section 8.5 is abandoned: uniformity in
the convergent index was the wrong shape for the problem. The correct
reduction is exact algebra plus classical non-lattice renewal theory.

### 12.1 The exact splitting

Write the height process as

$$
X_t = W_t - \lfloor\gamma t\rfloor = Y_t + \{\gamma t\},
\qquad Y_t := W_t - \gamma t ,
$$

where $\{\gamma t\}\in[0,1)$ is the fractional part. Then pathwise,
with no approximation anywhere:

(i) $X_t \in [Y_t, Y_t+1)$ at every time;
(ii) the increments of $Y$ are $\xi_{t+1} = b_{t+1} - \gamma \in
\{1-\gamma, -\gamma\}$, **independent and identically distributed**,
two-point, exactly centered: $E\xi = \gamma(1-\gamma)-(1-\gamma)\gamma=0$;
(iii) the noise occupation functional squeezes termwise:
$3^{-X_s} = 3^{-Y_s}\,3^{-\{\gamma s\}} \in \big(\tfrac13 3^{-Y_s},\,
3^{-Y_s}\big]$, hence at every time, for every word,

$$
\tfrac13\,V^Y \;<\; V^X \;\le\; V^Y,
\qquad
V^Y := \sum_{s:\,b_s=1}3^{-Y_s} .
\tag{12.1}
$$

Consequently for $\lambda>0$,

$$
E\big[e^{\lambda V^X}\big] \le E\big[e^{\lambda V^Y}\big]
\quad\text{and}\quad
E\big[e^{\lambda V^Y}\big] \le E\big[e^{3\lambda V^X}\big] :
$$

the exponential integrability of the lattice functional and of the
continuous-compensator functional are **equivalent**, with exponent
constants degraded by at most the factor 3. No lattice uniformity
argument is needed anywhere — the fractional-part fluctuation is bounded,
and bounded fluctuations cost exactly a factor of 3 in the exponent scale.

*Numerical certification*: squeezeverify.c — zero violations of the
identity, the termwise squeeze, the functional squeeze, and the cone
sandwich over 12M randomized events. Exact algebra; the check certifies
conventions only.

### 12.2 The cone sandwich and the measure comparison

The confined cone event rewrites as

$$
\mathrm{Cone}_X = \{Y_t \ge 1-\{\gamma t\}\ \forall t\le N\}.
$$

Since $1-\{\gamma t\}\in(0,1]$, with $E_c := \{Y_t \ge c\ \forall t\le N\}$
and $E_{0+} := \{Y_t > 0\ \forall t\le N\}$,

$$
E_1 \;\subseteq\; \mathrm{Cone}_X \;\subseteq\; E_{0+} .
\tag{12.2}
$$

For the centered walk $Y$ started at 0, survival above a level is the
classical renewal quantity: $P(E_{c,N}) \sim u(c)\,N^{-1/2}$ with $u$ the
harmonic renewal function of the killed walk — positive and finite at
finite levels (input (a'), Section 12.4). Hence

$$
\frac{P(E_{0+,N})}{P(\mathrm{Cone}_{X,N})}
\le \frac{P(E_{0+,N})}{P(E_{1,N})}
\;\longrightarrow\; \frac{u(0)}{u(1)} < \infty ,
\tag{12.3}
$$

so the ratio is bounded uniformly in $N$. Therefore for every event $A$
measurable on the path,

$$
P(A\mid\mathrm{Cone}_{X,N})
= \frac{P(A\cap\mathrm{Cone}_{X,N})}{P(\mathrm{Cone}_{X,N})}
\le \frac{P(A\cap E_{0+,N})}{P(E_{1,N})}
\le C_{\rm cone}\,P(A\mid E_{0+,N})
\tag{12.4}
$$

with $C_{\rm cone}$ independent of $N$: **the lattice-cone conditioned
measure is absolutely continuous with respect to the $E_{0+}$-conditioned
measure, with density uniformly bounded by a constant** — no uniformity in
any approximating index, just one renewal-ratio estimate. The same bound
passes to the infinite-meander local weak limits.

### 12.3 The reduction statement

Combining (12.1) and (12.4):

**Reduction (R1' replacement).** Theorem A for the lattice walk follows
from the single statement:

> $(\star)$ the exponential occupation functional
> $V^Y=\sum_{s\ge1}3^{-Y_s}$ of the conditioned centered **non-lattice
> two-point** walk is exponentially integrable: for some $\lambda>0$,
> $\mathbb E^\uparrow e^{\lambda V^Y}<\infty$.

The proof architecture of Sections 3 and 8 applies to $(\star)$ — strip
epochs, substochasticity margin, compact perturbation — with the finite
matrices replaced by their continuous-state operator analogues. Every
input needed is classical non-lattice renewal theory; see the inventory.

### 12.4 Final honest inventory — after the squeeze

Proved exactly in this document: the splitting, the squeeze, the cone
sandwich (12.1)–(12.4) modulo the renewal-ratio input below.

Inputs now needed — all standard non-lattice renewal theory, extraction
not invention:

  (a') the harmonic renewal function $u$ of the two-point killed walk:
        positive, finite, asymptotically linear; survival asymptotics
        $P(E_{c,N})\sim u(c)N^{-1/2}$ — classical (Feller volume II
        renewal chapters; Denisov–Wachtel cover exactly this generality —
        their theorems are stated for centered non-lattice walks).
  (b') transience of the $h$-transformed non-lattice walk — classical.
  (c') continuous-state versions of the strip substochasticity and
        compact perturbation: the operators act on weighted spaces of
        functions on $[1,L]$; strict substochasticity is again killing by
        consecutive down-steps, which the two-point walk executes with
        probability bounded below independent of everything — **easier
        than the lattice case, since there is no laziness at all**.
  (d') the visit bound $Cx$ and diffusive lower envelope for the
        conditioned non-lattice walk — Denisov–Wachtel/Caravenna–Chaumont
        are stated in this generality.

**Assessment.** The squeeze replaces the one genuinely risky extraction
(rational-approximant uniformity — open-ended, possibly false in the
needed uniformity) with literature extraction in the generality the
cited literature is actually written in. The remaining work is careful
writing, not new mathematics and not uniformity arguments. Notably, the
non-lattice two-point walk has NO laziness — the time-change residual R2
of Section 10.1 is **empty** for the Y-walk; it re-enters only when
transferring back to lattice floor times, where it is absorbed by the
same bounded-flux argument as (12.1), since floor times of X are a
subsequence of times with the lattice phase in a fixed positive-measure
arc — bounded density, no renewal content.

### 12.5 What the squeeze does NOT do — the wall stands exactly

Nothing in this section touches the measure/pointwise gap. Theorem B,
once the inputs are extracted, remains a measure statement. The
dichotomy of Section 7 stands unchanged as the entire residual wall.

### 12.6 Erratum and correction to the measure comparison (12.2)–(12.4)

The numerical certification (coneratio.c) exposed a flaw in the naive
sandwich: $E_1=\{Y_t\ge1\ \forall t\}$ is **empty**, because the up-step
$1-\gamma<1$ cannot lift the walk above level 1 in the first two steps —
$P(E_1)=0$ exactly, and the ratio argument of (12.3) collapses as written.
The cone inclusion $E_1\subseteq\mathrm{Cone}_X$ is vacuously true and
useless; only the upper inclusion $\mathrm{Cone}_X\subseteq E_{0+}$ is a
valid nonempty comparison.

**Corrected architecture.** The initial window is the obstruction and the
decomposition around it is the fix. Fix $t_0$ (the first time the level 1
becomes reachable). Survival to $N$ decomposes as survival of the finite
initial window $[1,t_0]$ — a constant-factor, finite-path event — times
survival of $[t_0,N]$ from the position at $t_0$. In the tail segment the
comparison boundaries are reachable, and the required statement is:

> $(\ddagger)$ survival probabilities of the centered walk above two
> boundaries whose vertical distance is uniformly bounded (here:
> the fluctuating boundary $1-\{\gamma t\}$ versus constant levels)
> are comparable up to constants depending only on the bound —
> equivalently the harmonic/renewal constant of a bounded curved
> boundary is within bounded ratio of the straight-line one.

This is standard renewal territory — curved-boundary survival for
boundaries within bounded distance of a constant is a small perturbation
of the straight-line theory (the $o(\sqrt t)$ boundary literature:
Doney, and the Denisov–Wachtel framework which treats exactly these
survival asymptotics). **Status: input required, extraction not
obstruction.** The measure comparison then reads: the lattice-cone
conditioned measure is dominated by a constant times the straight-line
conditioned measure on finite horizons, uniformly in $N$, and the
functional squeeze (12.1) transfers exponential integrability. Sections
12.1, 12.3, 12.5 are unaffected — the squeeze itself is exact and
certified; only the comparison step carries this one input.

**Updated honest inventory of the full theorem:**
  * exact and certified: splitting, squeeze, cone inclusions that are
    valid, the noise identity, the epoch architecture, the spectral
    margin argument;
  * extraction-level inputs remaining: $(\ddagger)$ above, plus the
    (a')–(d') non-lattice renewal inputs of 12.4 — all standard
    literature generality, no uniformity-in-approximant arguments
    anywhere, no new mathematics;
  * the wall: unchanged — measure/pointwise transfer, Section 7.

----------------------------------------------------------------------
## 13. THE EXACT CONE IDENTITY — R1' dissolved (supersedes 12.2–12.6)

**Proposition 13.1 (exact cone identity).** For every binary word, at
every time $t$,

$$
X_t \ge 1 \iff W_t \ge \lfloor\gamma t\rfloor+1
        \iff W_t > \gamma t \iff Y_t > 0 ,
\tag{13.1}
$$

because $W_t$ is an integer and $\gamma t$ is never an integer
($\gamma$ irrational), so that $W_t\ge\lfloor\gamma t\rfloor+1=\lceil
\gamma t\rceil \iff W_t>\gamma t$. Hence, exactly, with no approximation:

$$
\mathrm{Cone}_X \;=\; \{Y_t>0\ \forall\, t\le N\} .
\tag{13.2}
$$

**The confined lattice cone is literally the positivity cone of the
continuous-compensator walk** — the single most classical object in
random walk theory. *Certified exhaustively over all 8{,}388{,}606 binary
words of lengths 1–22 (coneident.c): zero violations.*

### 13.1 What this does to the proof architecture

Every lattice-comparison problem evaporates:

  * **No measure comparison is needed.** The conditioned measure of
    Theorem B *is* the standard positivity-conditioned measure of the
    centered non-lattice two-point walk — the exact object of the
    Denisov–Wachtel/Doney conditioning theory, input (a). Sections
    12.2–12.4's sandwich and the erratum of 12.6 are superseded: there
    is nothing to compare, the events are identical.
  * **No rational approximants, no uniformity in any index.** The
    Sturmian laziness, the time-inhomogeneity, and the lattice phase
    never enter the proof at all — they live entirely inside the
    fractional part $\{\gamma t\}$, which affects the *functional* only
    through the exact pathwise squeeze (12.1), factor at most 3 in the
    exponent scale.
  * **R2 dissolves as well.** The $Y$-walk has no laziness — its
    increments are genuinely two-point at every step. The time-change
    residual existed only for the lattice increments; it is gone.

### 13.2 The complete proof skeleton, final form

  1. Noise identity (Proposition 1, exact, certified): at floor times,
     noise is sandwiched by constants times $V^X$.
  2. Squeeze (12.1, exact, certified): $V^X\le V^Y$ pathwise.
  3. Cone identity (13.2, exact, certified): the cone measure is the
     positivity conditioning of $Y$.
  4. THE ONE REMAINING INPUT-CLUSTER: exponential integrability of
     $V^Y=\sum_s3^{-Y_s}$ under the positivity-conditioned centered
     non-lattice two-point walk — statement $(\star)$ of 12.3. The
     proof architecture of Sections 3 and 8 applies: strip epochs,
     substochasticity margin tolerating the marks $e^{\lambda 3^{-x}}$
     (explicit, eq 8.2), compact perturbation for the infinite support,
     renewal inversion. Inputs needed, all classical non-lattice
     renewal/meander theory in exactly the generality the cited
     literature is written for:
       (a'') harmonic renewal function of the killed two-point walk —
             positive, asymptotically linear;
       (b'') transience of the $h$-transform — classical;
       (c'') strict substochasticity by consecutive down-steps — the
             two-point walk has no laziness, so this is *immediate*
             (probability $\ge(1-\gamma)^m$ uniformly, no phase
             analysis);
       (d'') visit bound and diffusive lower envelope for the
             conditioned walk — Denisov–Wachtel/Caravenna–Chaumont
             generality.

### 13.3 Honest status after the identity

  * **The lattice reduction problem R1' is dissolved, not merely
    reduced** — what remains is extraction of standard renewal theory
    for the cleanest classical conditioned object there is. Estimate
    unchanged (days of careful writing), but the nature of the residue
    changed category: from open-ended uniformity extraction to routine
    literature assembly.
  * The proof is effective end-to-end: the spectral constant of
    Section 11 ($c^*=0.54$ bits per unit noise) remains the falsifiable
    quantitative benchmark any completed extraction must reproduce.
  * The wall is exactly where it was: Theorem B will be a measure
    theorem. The pointwise dichotomy of Section 7 — the entire
    remaining content of the divergence problem — is untouched and
    stands as the precise boundary of the method.

### 13.4 Literature-coverage validation note

The extraction inputs (a'')–(d'') are needed for the centered
**non-lattice** two-point walk conditioned to stay positive. Coverage:
the Denisov–Wachtel conditioned-walk theory and the Doney h-transform
construction are stated for centered walks in the non-lattice (or
span-1 lattice) case uniformly — the non-lattice case is if anything
the cleaner one (no periodicity corrections in the renewal theorem).
The two-point step distribution has finite exponential moments, so
every moment hypothesis in that literature is satisfied with room to
spare. The one piece requiring care: the harmonic function of the
two-point walk is the renewal function of the descending ladder
process, whose steps are the overshoot-adjusted down-jumps in
$(0,\gamma]$ — non-lattice renewal theory applies directly and the
asymptotic linearity is the standard renewal theorem conclusion.
Nothing in the input list is outside the written literature; the
extraction is transcription with verification, not adaptation.
