# A direct bounded-pin ratio argument for irrational Bernoulli walks

This is a derivation, not a citation. It bypasses the diffusive bridge
expansion. Its extra hypothesis concerns **where the phase jumps**.

For the smooth, noncompact phase $e^{-it3^{-z}}$, including a mark at
each Bernoulli up-step, see [the smooth extension](irrational-bridge-smooth.md).
There is a second possible arithmetic term in that setting. It is
$O(1/n)$ at convergent record pins, not discarded for general pins.

## Statement

Let $p\in(0,1)$ be irrational of finite irrationality exponent. Let
$S_n=\sum_{i=1}^n(B_i-p)$ for iid Bernoulli$(p)$ variables $B_i$,
$\sigma^2=p(1-p)$, $g=1/(\sigma\sqrt{2\pi})$. The slope $\log 2/\log 3$
has finite type already by a lower bound for linear forms in two logarithms;
no sharp irrationality exponent is needed.

Use killing on leaving $[0,\infty)$ and write $K_n(x,y)$ for the transition
probability. From 0 this is the same as killing at $\le0$ since there
are no ties. Let $w$ be unit modulus, equal to 1 above a fixed bounded
strip, piecewise constant with finitely many breakpoints, all in
$\mathcal O=\mathbb Z+p\mathbb Z$. Values at breakpoints can be assigned
separately. Examples include the phase for counting visits to $(0,p)$,
$(0,1)$, or several intervals with orbit endpoints. Define

$$
G_n(x,y)=\mathbb E\left[\prod_{i=1}^n w(x+S_i);
  \min_{0\le i\le n}(x+S_i)\ge0,\ x+S_n=y\right].
$$

For $x,y$ in a fixed bounded live interval and $y-x\in\mathbb Z-np$,
there are profiles $a_w(x,y)=u_w(x)v_w(y)$ and a **common, unmarked**
correction $C_n(x,y)=o(1)$ such that

$$
n^{3/2}G_n(x,y)=a_w(x,y)[1+C_n(x,y)]+O_w(n^{-1}).
\tag{1}
$$

Thus for all sufficiently large compatible lengths,

$$
\boxed{\displaystyle \frac{G_n(x,y)}{K_n(x,y)}
=\frac{a_w(x,y)}{a_1(x,y)}+O_w(n^{-1}).}
\tag{2}
$$

To count only interior visits divide by $w(y)$. The probability and
count ratios are identical. In general the profile on the right is
evaluated at the **actual** pins. Convergence to a particular $L_s$
requires a separate identification or estimate of this profile along
the chosen sequence. The proof does not assert (2) for an arbitrary
time-dependent phase or arbitrary real thresholds.

**Strict killing.** For the bridge from 0 to a positive pin nothing
changes. For arbitrary positive pins one may impose killing at $\le0$
by setting the value at 0 to zero in both weights. All estimates for
(1) only use $|w|\le1$ and the jump condition. Divide the two versions
of (1), now with the strictly killed denominator: its leading profile
is $gR_-(x-)R_+(y-)\ge g$ by the left-limit argument following (7).
In the resulting ratio the transform expectations in Section 4 are
conditioned also on never hitting 0, equivalently using the strict
harmonic functions. Division by a terminal phase is only needed at
the live endpoint $y>0$.

## 1. Rotation sums with endpoint weights

Write $B(t)=1/2-\{t\}$, including $B(0)=1/2$. Fix $0<\chi<1/2$ such that
on any block of $L$ consecutive times the sum of a mean-zero periodic
bounded-variation function along either rotation by $p$ is
$O(\operatorname{Var}(f)L^{1-\chi})$, uniformly in the initial phase.
Indeed $\|jp\|\ge c j^{-A}$ for some finite $A$ (distance to the nearest
integer); Erdos--Turan with cutoff $H$ gives unnormalized discrepancy
$O(L/H+H^A)$, and one can take $H\asymp L^{1/(A+1)}$. Equivalently use
Denjoy--Koksma and the greedy expansion in convergent denominators.
Point values at jumps are allowed. Set $\alpha=1/2-\chi\in(0,1/2)$.

On positive integers define two weights, taken as zero on all other
integers:

$$
\omega_n(j)=j^{-3/2}\left[1_{\{j<n\}}(1-j/n)^{-1/2}-1\right],\qquad
\ell_n(j)=j^{-3/2}\left[1_{\{j\le n/2\}}(1-j/n)^{-3/2}-1\right].
$$

The power in each bracket is used only when the indicator is 1. For
$\ell_n$ one can instead use $j<n/2$. For either weight $W_n$:

* $\sum_j W_n(j)=O(1/n)$, $\sup_j|W_n(j)|=O(1/n)$ and
  $\sum_j|W_n(j)|=O(n^{-1/2})$.
* For any bounded sequence $b(j)$ with the block-sum bound just specified,
  $\sum_j b(j) W_n(j)=O(n^{-1+\alpha})$.
* For $n/2\le m\le n$ and any integer $r$,

$$
\left|\sum_j b(j)[W_m(j-r)-W_n(j)]\right|
\le C (1+|r|+n-m)^\alpha/n .
\tag{3}
$$

For the first assertion replace $j/n$ by $t$ and compare the Riemann
sum with its integral. The integral of each scaled weight is zero:

$$
\begin{aligned}
\int_0^1 t^{-3/2}[(1-t)^{-1/2}-1]dt &=\int_1^\infty t^{-3/2}dt,\\
\int_0^{1/2}t^{-3/2}[(1-t)^{-3/2}-1]dt &=\int_{1/2}^\infty t^{-3/2}dt .
\end{aligned}
$$

The second uses the primitive $2(2t-1)/\sqrt{t(1-t)}$ for
$[t(1-t)]^{-3/2}$. The scaled Riemann-sum error is $O(n^{-1/2})$:
isolate one mesh interval at each singularity and integrate the derivative
on the rest. Multiplication by $n^{-1/2}$ gives the stated error.

For the other assertions split at the endpoints $0,n$ (or $0,n/2$).
On dyadic intervals of distance and length comparable to $L\le n$
from the nearest endpoint, the supremum plus variation is at most
$C/(n\sqrt L)$, directly by differentiation. Isolated endpoint sites
cost $O(1/n)$. Beyond distance $n$ the bound is $CL^{-3/2}$.
Summation by parts with the block estimate gives the second assertion.
For (3) put $d=1+|r|+n-m$. If $d\ge n/10$ use the second assertion.
In distance $O(d)$ of an old or new endpoint sum the same estimates up
to $L=O(d)$, costing $O(d^\alpha/n)$. Elsewhere, subtract the weights
before summing. The supremum plus variation of the difference is at
most $Cd/(nL^{3/2})$ for $d\ll L\le n$, by differentiating in the shift
and length parameters and once in the argument. For $L>n$ it is
$Cd L^{-5/2}$, since the far tail is simply $-j^{-3/2}$. Summation
over these dyadic blocks proves (3).

## 2. The common correction for the untwisted kernel

Let $R_-,R_+$ be the closed-interval descending and ascending height
renewal functions, including the atom at zero. Write $I_s=\min_{0\le i\le s}S_i$,
$E_s=\{I_s\ge-x,\ S_s-I_s\le y\}$ and $W_s=\Pr(E_s)$. The first-minimum
factorization and differentiated bivariate Spitzer identity give

$$
\sum_{s\ge0} W_s=R_-(x)R_+(y),\qquad
nK_n(x,y)=\sum_{s<n}\mathbb E[1_{E_s}\Pr(S'_{n-s}=y-x-S_s\mid S_s)] ,
$$

where $S'$ is independent. Also $W_s=O((1+s)^{-3/2})$ uniformly on bounded
pins. For proofs see (5)--(6) in `two-point-bridges.md`. Equivalently, the
last bound follows from survival on the first and reversed last thirds
and a free atom bound on the middle third. For bounded compatible $r$,
Stirling gives $\Pr(S_m=r)=g m^{-1/2}(1+O(1/m))$. The residual in the
last display lies in $[-x,y]$ on $E_s$. Thus

$$
\frac{n^{3/2}K_n(x,y)}g=R_-(x)R_+(y)
 +\sum_{s\ge1}s^{3/2}\omega_n(s)W_s+O(1/n).
\tag{4}
$$

The free-atom errors sum to $O(\sqrt n\sum_{s<n} W_s(n-s)^{-3/2})=O(1/n)$.
The absolute weight bound gives a first relative error $O(n^{-1/2})$.

On $S_s=r$, the event $E_s$ is survival from
$c(r)=\min(x,y-r)$ with endpoint $c(r)+r$. Hence, with $t=-sp$ modulo 1,

$$
\begin{aligned}
W_s&=gR_-(x)R_+(y)s^{-3/2}A_{xy}(t)+O(s^{-2}),\\
A_{xy}(t)&=\sum_{r\in(t+\mathbb Z)\cap[-x,y]}
\frac{R_-(c(r))R_+(c(r)+r)}{R_-(x)R_+(y)} .
\end{aligned}
$$

This periodic function has bounded variation uniformly for bounded pins.
Substitution in (4) gives relative error $O(n^{-1+\alpha})$: the
mean contributes $O(1/n)$, the centered part uses Section 1, and the
$O(s^{-2})$ error costs $O((1+\log n)/n)$. Repeating the substitution
once now improves the error in $W_s$ to $O(s^{-5/2+\alpha})$. It costs
only $O(1/n)$ in (4), since $\alpha<1/2$.

Here is the useful feature of $A_{xy}$. Its centered part is exactly

$$
\frac1{R_+(y)}\int_{[0,y]} B(t+x-u)\,dR_+(u)
+\frac1{R_-(x)}\int_{[0,x]} B(y-t-v)\,dR_-(v).
\tag{5}
$$

Indeed split the definition at $r=y-x$. The first part averages the
number of points $r\in t+\mathbb Z$ in $[u-x,y-x]$ and the second in
$(y-x,y-v]$. Expanding the floor functions cancels the common inner
endpoint; the lengths give the mean. This also handles ties.

By time reversal, $dR_+$ is the sum over $j\ge0$ of the killed endpoint
laws from 0, with heights $u\equiv-jp$ modulo 1. Similarly $v\equiv jp$
in $dR_-$. In a bounded interval these masses have finite $j^\alpha$
moment, since the total at time $j$ is $O((1+j)^{-3/2})$. Consequently
(3) permits replacing both sawtooths in (5) by their unshifted versions
in the weighted sum at cost $O(1/n)$. We have proved (1) for $w=1$ with

$$
a_1(x,y)=gR_-(x)R_+(y),\qquad
C_n(x,y)=g\sum_{s\ge1}\omega_n(s)[B(x-sp)+B(y+sp)].
\tag{6}
$$

In particular $C_n=O(n^{-1+\alpha})$. If $u\equiv x-ip$ and
$v\equiv y+jp$ modulo 1, for $0\le i+j\le n/2$,

$$
C_{n-i-j}(u,v)=C_n(x,y)+O((1+i+j)^\alpha/n).
\tag{7}
$$

This is (3) applied twice. For strictly positive pins and killing at
$\le0$, take the limit of the weak kernel at $x-\epsilon,y-\epsilon$.
The profiles then use left limits; changing the convention in the two
sawtooths affects at most two sites of the sum, hence only $O(1/n)$.

## 3. The cancellation for orbit jumps

Use the class of compactly supported pure-jump functions $f$ with jumps
and any exceptional point values confined to $t=l+jp$ for integers $l,j$,
and with

$$
\sum_t (1+|j|)^\alpha (|\Delta f(t)|+|f(t)-f(t+)|)<\infty.
$$

Pure-jump means the right-continuous version is the sum of its jumps
times $1_{[t,\infty)}$, with no continuous variation. The class is closed
under products, and under sums converging absolutely in this weighted
variation norm. Include endpoint jumps when extending by zero.

For $P_f(t)=\sum_{l\in\mathbb Z} f(t+l)$ one has, uniformly in $\xi$,

$$
\sum_{i\ge1}\ell_n(i)P_f(\xi\pm ip)=O_f(1/n).
\tag{8}
$$

Indeed $\sum_t\Delta f(t)=0$. Periodize
$1_{[t,\infty)}-1_{[0,\infty)}$ to get
$-t+B(\cdot-t)-B(\cdot)$. The constant uses the integral cancellation
of Section 1; the difference of sawtooths uses (3) with shift $\pm j$.
Each point exception is sampled at most once, at cost $O(1/n)$ times
its amplitude. This is where orbit breakpoints, not merely bounded
variation, are used.

## 4. A defective renewal equation on the boundary strip

Choose an integer $R$ above the pins and the marked strip. Work on
$A=[0,R]$. Let $F_i(x,v)$ be the kernel of the first positive return to
$A$ at time $i$, before killing. Put $H_i(x,v)=F_i(x,v)w(v)$.
Restrict $G_n$ to endpoints in $A$, with $G_0=I$. Then

$$
G_n=\sum_{i=1}^n H_iG_{n-i},\qquad
\Gamma=\sum_{n\ge0}G_n=(I-H)^{-1},\qquad H=\sum_{i\ge1}H_i .
$$

Products sum over intermediate heights. At a given time there are
at most $R+1$ compatible heights in $A$ for a fixed initial or final
height. All time sums converge absolutely in both row and column norm
by $|G_n|\le K_n$ and $F_i\le K_i$.

For $i\ge2$ a return must have an up-step to above $R$, a middle walk
strictly above $R$, then a down-step. Thus, putting $a=1-p$,

$$
F_i(x,v)=p(1-p)1_{\{x+a>R,\ v+p>R\}}\,
 K^{>}_{i-2}(x+a-R,v+p-R).
$$

Here the strict kernel at time zero is the identity on positive heights.
By (6)--(7) and the integer choice of $R$,

$$
i^{3/2} H_i(x,v)=h(x,v)[1+C_i(x,v)]+O(1/i),\quad h(x,v)=f(x)b(v),
$$

where $f(x)=p1_{\{x+a>R\}}R_-((x+a-R)-)$ and
$b(v)=g(1-p)1_{\{v+p>R\}}R_+((v+p-R)-)w(v)$ on $A$ (zero elsewhere).
Both functions are in the class in Section 3 by the time-moment bound
following (5). Define

$$
u_w=\Gamma f,\qquad v_w=b\Gamma,\qquad a_w(x,y)=u_w(x)v_w(y).
$$

In particular $a_w=H a_w+h\Gamma$. Here $H a_w$ means apply $H$ in
the first argument and $h\Gamma$ means apply $\Gamma$ from the right
in the second. There is no sum of an unconditioned continuum of heights.

These profiles have a probabilistic interpretation. For the Doob transform
by $R_-$, the probability starting from $x$ that the present visit is
the last visit to $A$ is $f(x)/R_-(x)$. Indeed the first step must go to
$x+a>R$. Above $R$, $R_-(v)$ differs by a bounded amount from the shifted
strict harmonic function $R_-((v-R)-)$, by bounded overshoots. The error
in its expectation on paths staying above $R$ for $m$ steps tends to
zero since the untransformed walk exits almost surely. The shifted strict
function is harmonic by taking left limits of the weak harmonic equation.
This gives the claimed probability by the Doob density formula. The
transformed walk visits $A$ only finitely often by summability of its
bounded-pin probabilities. Summing over the last visit gives

$$
u_w(x)=R_-(x)\mathbb E_x^\uparrow\prod_{i\ge1}w(Z_i),\qquad
v_w(y)=gR_+(y)w(y)\check{\mathbb E}_y^\uparrow\prod_{i\ge1}w(\check Z_i),
$$

where the second transform uses the reversed increments and $R_+$.
In particular the unweighted product agrees with (6) pointwise.

Both $u_w,v_w$ are in the class in Section 3. To check this, expand
$(G_i f)(x)$ over paths, including $1_A(x)$. The path can contribute
only when $I_i\ge-R$ and $|S_i|\le R$. The weighted variation of its
contribution before taking expectation is bounded by a constant times

$$
1_{\{I_i\ge-R,\ |S_i|\le R\}}(1+i)^\alpha
\left(1+\sum_{j=1}^i1_{\{|S_j|\le R\}}\right).
$$

Each translated jump changes its orbit index by at most $i$. The
survival cutoff adds one jump and the unit phases have absolute value 1,
so the variation of their product is bounded by the sum of their
variations. To bound the expectation start the walk at $R$, require
survival, and at times $j,i$ require the heights to be in $[0,2R]$.
The Markov property and bounded-pin estimate bound this probability by
$C(1+j)^{-3/2}(1+i-j)^{-3/2}$. After summing in $j$ the expected
variation is $O((1+i)^{-3/2+\alpha})$, summable. The reverse argument
proves the column assertion, with the phase at the other end of each
step.

## 5. Controlling the renewal remainder

For a positive comparison function use
$d(x)=\sum_{j\ge0}\sum_{v\in A}K_j(x,v)$, the expected number of visits
including time 0. It is between 1 and a finite constant uniformly on $A$.
For $F=\sum F_i$, $Fd=d-1\le\eta d$ with some $\eta<1$.
Let $e_n$ be the supremum over compatible pins of
$|n^{3/2}G_n(x,y)-a_w(x,y)(1+C_n(x,y))|/d(x)$. Initially $e_n=O(1)$.

Split the renewal equation into $i\le n/2$ and $j=n-i<n/2$. It gives

$$
\begin{aligned}
e_n&\le C/n+(\mathcal T e)_n+
  C\sum_{j\ge1}\min(j/n,1)j^{-3/2}e_j,\\
(\mathcal T e)_n&=\sup_{x\in A}
 \sum_{i\le n/2}\sum_{v\in A}
 F_i(x,v)\frac{d(v)}{d(x)}(1-i/n)^{-3/2}e_{n-i}.
\end{aligned}
\tag{9}
$$

Here are details of the error accounting:

* On the first half expand $G_{n-i}$ by its defining approximation;
  the error is $\mathcal T e$. On the other half expand $H_{n-j}$;
  its $O(1/(n-j))$ error after scaling costs $O(1/n)$ since
  $\sum_j|G_j|$ has bounded column sums.
* In both leading terms replace the long factor's $C$ by $C_n(x,y)$.
  Equation (7) costs $O(1/n)$ since the short kernels have finite
  time moment of order $\alpha$. Extending their cutoff factors
  $(1-i/n)^{-3/2}1_{\{i\le n/2\}}$ and
  $(1-j/n)^{-3/2}1_{\{j<n/2\}}$ to 1 gives exactly
  $(1+C_n)(H a_w+h\Gamma)=(1+C_n)a_w$.
* To bound the difference caused by those extensions, replace the
  short $H_i$ by $i^{-3/2}h$ and the short $G_j$, $j>0$, by
  $j^{-3/2}a_w$. The $C_i,C_j$ errors and the $O(1/i)$ term cost
  $O(1/n)$ since $\sum_{i\ge1}i^{-3/2+\alpha}<\infty$ and the cutoff
  minus 1 is $O(\min(i/n,1))$. The remaining short-$G$ error is the
  last sum in (9), including the tail beyond the cutoff. The time-zero
  term has no cutoff error.
* What remains of the two differences is (8) for the functions
  $h(x,\cdot)a_w(\cdot,y)$ and $a_w(x,\cdot)h(\cdot,y)$, evaluated
  on the compatible cosets $x-ip$ and $y+jp$. Their weighted variations
  are uniformly bounded. This is the cancellation of the would-be
  $n^{-1/2}$ convolution error.

For $r_n=n^{-1/2},(1+\log n)/n$ or $1/n$,
$(\mathcal T r)_n/r_n\le\eta+O(n^{-1/2})$: the extra time factor is
at most $(1-i/n)^{-5/2}=1+O(i/n)$, and row masses are $O(i^{-3/2})$.
Hence if the terms outside $\mathcal T$ in (9) are $O(r_n)$, induction
gives $e_n=O(r_n)$, enlarging the constant for the finite initial range.
Starting with $e_j=O(1)$, the final sum of (9) is $O(n^{-1/2})$.
Using the resulting estimate in that sum gives $O((1+\log n)/n)$,
and the next use gives $O(1/n)$. This proves (1). Since $a_1\ge g>0$
and $C_n=o(1)$ uniformly, division proves (2), including when $a_w=0$.

For a fixed piecewise constant phase with **off-orbit** breakpoints the
variation argument still gives ordinary bounded variation. Replacing (8)
by the dyadic discrepancy bound of Section 3 of `irrational-bridge-U.md`
gives $O(\mathcal D_p(n)/n)$ instead of $O(1/n)$. In (9) one can use
$(\mathcal D_p(n)+1+\log n)/n$ followed by $\mathcal D_p(n)/n$;
$\mathcal D_p(n)=O(n^\alpha)$ by the same finite-type block estimate
(or directly by the bound on successive denominators, taking $\chi$
smaller if necessary). This weaker conclusion does not require the
orbit cancellation.

## 6. Why not just use an isolated square-root singularity?

For a fixed displacement the support in time has at most one point.
For a typical moving pin $y_n=\{-np\}$, (6) gives
$n^{3/2}K_n(0,y_n)=gR_+(y_n)+o(1)$. The ordinary probability generating
function has a natural boundary on the unit circle. Indeed every nonzero
integer Fourier coefficient of $R_+$ on $(0,1)$ is nonzero: multiplied
by $2\pi i l$ it is
$\int_{(0,1)}(e^{-2\pi i l t}-1)\,dR_+(t)$, whose real part is strictly
negative because of the atom at $1-p$. By equidistribution and partial
summation the radial derivative at each $e^{2\pi i l p}$ thus diverges
as a nonzero multiple of $(1-r)^{-1/2}$ as $r\uparrow1$. These points
are dense.

For the count series with its exponential growth divided out the phase
function is $F(t)=g((1-p)/p)^tR_+(t)$. Its derivative measure on $(0,1)$
has a continuous-density part and summable positive atoms $J_j$ at
$\{-jp\}$. Integration by parts and the Riemann--Lebesgue lemma give
$2\pi i l\widehat F(l)=\sum_{j\ge1}J_j e^{2\pi i l jp}-F(1-)+F(0+)+o(1)$.
The analytic function $\sum J_j v^j-F(1-)+F(0+)$ is continuous on the
closed disk and cannot vanish on any open boundary arc, by reflection
and uniqueness. Thus there are nonzero Fourier coefficients at rotation
points in every arc, giving the same obstruction for the count series.
This example is not a claim about every subsequence or averaged observable.

## 7. When does (2) give a constant limit?

Suppose $x$ is fixed and the compatible endpoints $y_n$ lie in a bounded
interval. Write $P(y)=a_w(x,y)/[gR_-(x)R_+(y)]$, including a factor
$1/w(y)$ if the final visit is to be omitted. Two useful cases are:

* **Recurrent sampling of the endpoint phase.** Suppose on the subsequence
  of interest a limit $L_s$ is already known, and each sufficiently late
  sampled $y_n$ is itself approached from at least one side by arbitrarily
  late endpoints on that subsequence. A dense rotation sampled on a fixed
  interval is an example. Then (2) gives $G_n/K_n=L_s+O(1/n)$, with the
  appropriate endpoint convention.
* **One-sided best returns.** Suppose $x,y_*\in\mathcal O$ and $y_n$
  approaches $y_*$ from one side. If the arc length $|y_n-y_*|$ is
  $\|Q_jp\|$ for convergent denominators $Q_j\asymp n$, then the same
  rate holds with $L_s$ the one-sided limit of $P$ at $y_*$. This includes
  nearest-positive pins from $0$ at convergent times split by side.

To justify these statements, the total jump and point-exception size of
$P$ at any $l+rp$ is $O((1+|r|)^{-3/2})$. For $R_\pm$ this follows by
the time-reversal representation and the bounded-pin estimate. It carries
over to $b$ in Section 4 by fixed translations and multiplication by the
finite step phase. In the reversed path formula for $b\Gamma$, a change
at the terminal $b$ costs at most

$$
C\sum_{i\ge0}(1+i)^{-3/2}(1+|r+i|)^{-3/2}
\le C'(1+|r|)^{-3/2}.
$$

Indeed a reverse displacement at time $i$ is congruent to $ip$. A phase
or survival cutoff change at time $j$ requires $r+j$ in a fixed finite
set of indices. Its cost summed over all $i\ge j$ is at most
$C\sum_{i\ge j}(1+j)^{-3/2}(1+i-j)^{-3/2}$ by the two-segment bound in
Section 4. Endpoint jumps of the strip are fixed. Products and division
by the positive renewal function preserve this bound and pure-jump
variation.

In the first case (2) identifies a one-sided limit at each sampled $y_n$
as $L_s$. If $x\notin\mathcal O$, the profile is continuous there.
Otherwise the index of $y_n$ is the fixed index of $x$ minus $n$, and
the possible discrepancy from the one-sided limit is $O(n^{-3/2})$.
In the second case every orbit index in the one-sided interval, except
the index of $y_*$ itself, differs from that index by at least $Q_j$.
Two such indices are likewise separated by at least $Q_j$, by best
approximation. Summing the jump bounds costs $O(Q_j^{-3/2})$.
For an arbitrary moving pin and subsequence, convergence alone does not
give a rate of approach to the limiting profile.
