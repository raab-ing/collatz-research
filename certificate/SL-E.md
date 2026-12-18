# SL-E: a killed two-point bridge with boundary marks

The finite-strip result is proved below, not attributed to a general
penalization theorem. Section 2 proves the expansion, Section 3 gives a
separate, weaker rate without a second-order killed local limit theorem,
and Section 4 gives an effective bound. Section 5 distinguishes a finite
strip from an infinite, summably weighted set of levels.

## 1. Statement and conventions

Let $S_0=0$, $\tau=\inf\{t\ge1:S_t\le0\}$ and let the increments be
$+a,-b$ with $a,b$ positive integers. Divide $a,b,y$ by $\gcd(a,b)$
first, relabelling the weights; if the gcd does not divide $y$ the bridge
does not exist. In the reduced coordinates put

$$
h=a+b,\qquad p=b/h,\qquad \bar p=1-p=a/h,\qquad \sigma^2=ab.
$$

Fix $y\ge1$ and take $n\to\infty$ along $na\equiv y\pmod h$. These are
the only possible lengths, and all sufficiently large such lengths work.
For a fixed $L\ge\max(a,b,y)$ let $|d_j|\le1$ on $A=\{1,\ldots,L\}$ and
$d_j=1$ elsewhere. Write $D=\operatorname{diag}(d_j:j\in A)$ and

$$
q_n^D(y)=\mathbb E_0\left[\prod_{t=1}^n d_{S_t};\ \tau>n,\ S_n=y\right],
\qquad q_n=q_n^I,\qquad g_n=q_n^D/q_n.
$$

For the question about characteristic functions, $d_j=e^{-i\theta w(j)}$
with real $w,\theta$. This counts the terminal visit. A function of a
fixed label of the current height can be absorbed into $w$. A mark
depending on the absolute time or on the length of a gap between visits
is a different hypothesis.

**Lemma (finite strip).** Uniformly over the closed unit polydisc of marks,

$$
q_n^D(y)=n^{-3/2}\left(A_D(y)+B_D(y)n^{-1}+O(n^{-2})\right),
\qquad A_I(y)>0. \tag{1}
$$

In fact the expansion continues in integer powers of $1/n$ to every
fixed order. Consequently

$$
g_n=g+\frac{B_D-g B_I}{A_I n}+O(n^{-2}),\qquad g=\frac{A_D}{A_I}.
\tag{2}
$$

There is no absolute $n^{-2}$ term. The relative coefficient in the
question is therefore $\widetilde\lambda=\lambda=0$ **if $A_D\ne0$**.
This holds near $\theta=0$ but need not hold everywhere; use (1) even at
zeros. The last-step recursion gives the weighted terminal profile
$A_D(y)=d_y[p A_D(y-a)+\bar p A_D(y+b)]$, with zero values off the
positive half-line. No invariance of the relative $1/n$ term is claimed.

**Nonzero drift.** If the actual up probability is $p_0\in(0,1)$,
multiply both kernels in (1) by

$$
\left(\frac{p_0}{p}\right)^{(bn+y)/h}
\left(\frac{1-p_0}{\bar p}\right)^{(an-y)/h}.
$$

The two step counts are forced by the endpoint. Thus the bridge law and
(2) are unchanged, but a pure power law for the unnormalized kernels
requires centering. The infinite conditioned walks below use the centered
probabilities.

## 2. Proof by first returns and square roots

### The finite return matrix

Let $P$ be the transition matrix on positive heights with steps into
nonpositive heights omitted, and put
$G_{ij}(z)=\sum_{m\ge0}z^m P^m(i,j)$. Starting in $A$, let
$T=\inf\{m\ge1:S_m\in A\}$. Define

$$
F_{ij}(z)=\mathbb E_i[z^T;\ T<\tau,\ S_T=j],\qquad i,j\in A.
$$

An excursion with interior outside $A$ starts with $+a$ and ends with
$-b$. Subtract $L$ from the interior heights to get

$$
F_{ij}(z)=zP(i,j)+z^2 p\bar p\,
  G_{i+a-L,\,j+b-L}(z), \tag{3}
$$

where $G_{xy}=0$ if either index is nonpositive. Renewal at each visit
to $A$, including consecutive visits, gives

$$
Q_D(z):=\sum_{n\ge1}q_n^D(y)z^n
   =pz\,d_a[(I-F(z)D)^{-1}]_{a,y}. \tag{4}
$$

Let $m=\lceil L/b\rceil$. From every point of $A$, $m$ consecutive
down-steps kill the walk before it completes $m$ returns. Hence, in
maximum absolute row-sum norm,

$$
\|F(1)^m\|_\infty\le1-\bar p^m,\qquad
|(F(z)D)^k|\le F(1)^k\quad (|z|\le1) \tag{5}
$$

entrywise in the second inequality. The inverse exists throughout the
closed disk, with norm at most $m/\bar p^m$. This is the complex-weight
argument. No positive tilted probability measure or continuation of a
pointwise real-parameter asymptotic is needed. It even works for marks
of modulus at most $1+\eta$ if $(1+\eta)^m(1-\bar p^m)<1$.

### The unmarked half-line kernel

Let $\psi(u)=pu^a+\bar p u^{-b}$. Denote by $U^\pm_j(z)$ the length
generating function of paths of the walk with steps distributed as
$\pm(S_1-S_0)$, starting at 0, strictly positive at every positive time,
and ending at $j$. Include the empty path, so $U^\pm_0=1$. Write
$U^\pm(z,u)=\sum_{j\ge0}U^\pm_j(z)u^j$ and let $E(z)$ be the generating
function of weakly nonnegative paths from 0 to 0, including the empty one.

Split an unrestricted path at its first minimum, reverse the part before
the minimum, and split the remaining weakly nonnegative part at its last
visit to that minimum. This gives

$$
\frac{1}{1-z\psi(u)}=U^-(z,u^{-1}) E(z) U^+(z,u).
$$

For a path from $i$ to $j$ killed off the positive integers the minimum
must be some $\ell\ge1$, so the very same decomposition gives

$$
G_{ij}(z)=E(z)\sum_{\ell=1}^{\min(i,j)}
       U^-_{i-\ell}(z)U^+_{j-\ell}(z). \tag{6}
$$

For $0<|z|<1$, $K(z,u)=u^b-z(pu^h+\bar p)$ has $b$ roots $s_j$
inside the unit circle and $a$ roots outside, by Rouche's theorem. Write
$v_j$ for the reciprocals of the outside roots. Factoring $u^b/K$ gives

$$
U^-(z,u)=\prod_{j=1}^b(1-s_j u)^{-1},\quad
U^+(z,u)=\prod_{j=1}^a(1-v_j u)^{-1},\quad
E(z)=\frac{(-1)^{a+1}}{zp}\prod_{j=1}^a v_j. \tag{7}
$$

To see uniqueness, take logarithms near $z=0$ and separate strictly
negative, zero and strictly positive Laurent powers of $u$. The small
roots and reciprocal large roots all tend to zero there.

For $z\ne0$ a multiple root satisfies $zu^a=1$ and $u^b=z$, hence
$u^h=z^h=1$. For each such $z=\zeta$ there is exactly one double root,
since $(a,b)=1$, and there $K_{uu}=-ab u^{b-2}\ne0$, $K_z=-1$.
At $z=1$ one inside and one outside root meet at 1; rotation gives the
other collisions. Thus the roots there are analytic in
$s=\sqrt{1-z/\zeta}$ and all other roots are locally analytic in $z$.
For fixed indices (6)-(7) have no negative powers of $s$. In particular
the limits at $z=1$ are finite. Equations (3)-(5) give the same
regularity for $Q_D$. Compactness gives a common slightly larger disk
with outward radial cuts at the $h$ roots of unity, uniformly in the
marks. Section 4 gives explicit radii.

### Coefficient extraction

Write $c_j(D)=[s^j]Q_D(1-s^2)$ on the branch reached from $0<z<1$.
If $ar\equiv y\pmod h$, then $Q_D(\zeta z)=\zeta^r Q_D(z)$ for
$\zeta^h=1$. On the allowed lengths the $h$ contributions add, not
average. Even powers of $s$ are analytic across the cut. Applying
singularity analysis to the odd powers gives (1) with

$$
A_D=-\frac{h}{2\sqrt{\pi}}c_1(D),\qquad
B_D=\frac38 A_D+\frac{3h}{4\sqrt{\pi}}c_3(D). \tag{8}
$$

Indeed $[z^n](1-z)^\alpha=\Gamma(n-\alpha)/
(\Gamma(-\alpha)\Gamma(n+1))$ for the half-integers used here.
The remainder after any fixed number of odd powers is bounded by the
same cut integral as in Section 4. A cyclic shift just after the last
minimum of any increment string of total $y>0$ is strictly positive.
The law is invariant under cyclic shifts, so $q_n(y)\ge\Pr(S_n=y)/n$;
Stirling on the allowed lengths gives $A_I>0$.

For computation, put $U_D=(I-F(1)D)^{-1}$ and
$F_1=[s]F(1-s^2)$. Then

$$
c_1(D)=p d_a[U_D F_1 D U_D]_{a,y},\qquad
g=c_1(D)/c_1(I). \tag{9}
$$

This is a square-root statement, not a cancellation requiring symmetry
of the increments. A critical reward can invalidate (5): for the simple
symmetric walk with $y=1$ and $d_1=u$, (4) is
$zu/(2-u+u\sqrt{1-z^2})$. At $u=2$ the power changes to $n^{-1/2}$.

**More general marks.** The same additive expansion holds for any fixed
bounded function of the ordered list of heights visited in $A$, ignoring
the lengths of the gaps. Replace the geometric series in (4) by the sum
over those lists with the chosen multiplier. By (5) the sum of absolute
values is locally uniformly bounded even in the square-root coordinates:
$\||F(z)|^m\|_\infty<1$ persists in a small neighborhood. This also
gives an $O(1/n)$ rate in total variation for the ordered list, by
uniformity over multipliers of norm at most one. The product formula
below is for multiplicative marks.

## 3. A softer rate and the identity of the limit

This section uses only (3), the path decompositions in (6), Stirling for
the **unrestricted** walk and elementary convolution bounds. In
particular (7)-(9) are not needed.

### A weak local estimate from the free binomial law

Put $b_j(z)=\sum_{n\ge1}\Pr(S_n=j)z^n/n$. Taking formal logarithms in
the unrestricted factorization gives the Spitzer identities

$$
E=e^{b_0},\qquad U^\pm_j(z)=[u^j]\exp\left(\sum_{r\ge1} b_{\pm r}(z)u^r\right).
\tag{10}
$$

Each $b_j$ has coefficients in one residue class modulo $h$. There, for
fixed $j$, they are $c n^{-3/2}+O(n^{-5/2})$ by Stirling, with
$c=h/\sqrt{2\pi ab}$. For two series $f,k$, each supported on one
residue class and having coefficients $\alpha_f n^{-3/2}+O(n^{-2})$
and $\alpha_k n^{-3/2}+O(n^{-2})$ on those classes, the product has
leading coefficient $\alpha_f k(1)+f(1)\alpha_k$ on the sum class,
with $O(n^{-2})$ error. Split at $n/2$: on the smaller index $j$ the
replacement of $(n-j)^{-3/2}$ by $n^{-3/2}$ costs $O(jn^{-5/2})$,
the truncated first absolute moment is $O(\sqrt n)$, and the omitted
absolute tail is $O(n^{-1/2})$. These estimates bound the product's
error constant by a universal constant times the product of the two
norms $|f_0|+|\alpha_f|+\sup_{n\ge1\ {\rm in\ class}}
n^2|f_n-\alpha_f n^{-3/2}|$ and its counterpart for $k$. Thus the
factorial in $e^{b_0}$ permits termwise use of the rule. The other
coefficient extractions in (10) are finite polynomials.

Define $H_\pm(x)=\sum_{0\le r<x}U^\pm_r(1)$ for $x>0$, zero otherwise.
The leading coefficients of $E$ and $U^\pm_j$ are respectively
$cE(1)$ and $cH_\pm(j)$. In (6) the contributions divided by $cE(1)$
are the successive differences of
$H_-(i-\ell+1)H_+(j-\ell+1)$ as $\ell$ increases. Thus, for fixed
$i,j\ge1$ and $na\equiv j-i\pmod h$,

$$
P^n(i,j)=cE(1)H_-(i)H_+(j)n^{-3/2}+O(n^{-2}). \tag{11}
$$

### Both ends survive in the limit

Applying the one-step recursions to (11) shows that $H_-$ and $H_+$
are harmonic for $P$ and $P^{\mathsf T}$, respectively. Let $X,Y$ be
independent walks from $a,y$ with transition matrices

$$
P(i,j)H_-(j)/H_-(i),\qquad P(j,i)H_+(j)/H_+(i),
$$

respectively. These are the conditioned-to-stay-positive walks, the
second using the dual increments. With the convention of Section 1,

$$
\boxed{\displaystyle g=
  \mathbb E_a^\uparrow\prod_{t\ge0} d_{X_t}\ \cdot\
  \widehat{\mathbb E}_y^\uparrow\prod_{t\ge0} d_{Y_t}.} \tag{12}
$$

In fact, after the forced first step, set $N=n-1$. Fix the first $k$
and reversed last $\ell$ transitions. If their inner endpoints are
$i,j$, the ratio multiplying the two unconditioned path weights is
$P^{N-k-\ell}(i,j)/P^N(a,y)$. Its limit by (11) is exactly
$H_-(i)H_+(j)/(H_-(a)H_+(y))$. For fixed $M$ the conditional probability
of a visit to $A$ at a time between $M$ and $N-M$ is at most

$$
\sum_{t=M}^{N-M}\sum_{x\in A}
\frac{P^t(a,x)P^{N-t}(x,y)}{P^N(a,y)}
\le C M^{-1/2}
$$

by (11). The corresponding infinite walks have summable probabilities
of visiting $A$, by the same estimate with the harmonic ratios.
First take $N\to\infty$, then $M\to\infty$. This proves (12); there is
no conjugation of the second phase. A functional restricted to the
first half instead has only the first factor.

### Rate by one long gap

Write $U_j=[z^j](I-F(z)D)^{-1}$, so $|U_j(i,\ell)|\le P^j(i,\ell)$
and $\sum U_j=U_D$. By (3) and (11), on each entry's allowed class
$[z^m]F=C_F m^{-3/2}+O(m^{-2})$, with

$$
C_F(i,j)=p\bar p\, cE(1)H_-(i+a-L)H_+(j+b-L).
$$

On a path from $a$ to $y$ of length $N$ there is at most one gap
between successive visits to $A$ longer than $N/2$. If there is none,
there is a visit in $[N/4,3N/4]$, of total unnormalized weight in
absolute value $O(N^{-2})$ by the preceding bound. The long-gap part
of $U_N$ is exactly

$$
\sum_{j+k<N/2} U_j\,([z^{N-j-k}]F)\,D\,U_k .
$$

The intervening residue is automatic for each nonzero pair of outer
entries. Replace the middle matrix there by $C_F N^{-3/2}$. The error
is $O(N^{-2})$: the local error is bounded by $O(N^{-2})$ times the
two finite outer masses, and the shift costs $O((j+k)N^{-5/2})$
against truncated first moments $O(\sqrt N)$. Extending the sum over
all $j,k$ costs $O(N^{-2})$ by the absolute tail bound. Therefore

$$
q_n^D(y)=p d_a[U_D C_F D U_D]_{a,y}N^{-3/2}+O(N^{-2}).
$$

Division by the unweighted version proves $|g_n-g|=O(n^{-1/2})$
without any second-order pinned estimate. For the first-half functional,
leave the right contact and the entire right segment unmarked in this
argument. Absolute-value estimates alone here do not prove (1).

### Two checks on the hypotheses

* For the symmetric nearest-neighbor walk, $y=1$, $d_1=u$ and no other
  marks, the infinite walk from 1 has a geometric number of visits to 1
  including its start, with return probability $1/2$. Thus (12) is
  $(u/(2-u))^2$, not $u/(2-u)$. At $u=-1$ the limits are $1/9$ and
  $-1/3$. The difference is not a rate issue.
* The leading complex amplitude can vanish. Take $+4,-1$ with
  $p=1/5$, and only $d_2,d_3$ possibly different from 1. The forward
  harmonic function is proportional to $x$ (downward skip-free).
  From 4, the first up-step is from some $j=1,\ldots,4$ with conditioned
  probability $p\bar p^{4-j}(4+j)/4$. From $4+j$ the conditioned
  probability of ever returning to 4 is $4/(4+j)$, by the harmonic
  transform and almost sure downcrossing for the centered walk. Until
  that return there are no further marks. With $D_j=\prod_{i=j}^4 d_i$,
  renewal gives the first factor in (12) as
  $p\sum_j j\bar p^{4-j}D_j/[4(1-p\sum_j \bar p^{4-j}D_j)]$.
  The denominator cannot vanish. The numerator, apart from $p$, is
  $4+(12/5)d_3+(224/125)d_3d_2$. These three lengths form a strict
  triangle, so two unit phases can make this zero.

## 4. Turning the ratio estimate into a certificate

This gives a bound for $g_n$. A different statistic $R(k)$ needs its own
formula and the propagation of this error through that formula.

### Bound the difference, not two relative asymptotics

Let $W(z)=Q_D(z)-g Q_I(z)$. By (9) the linear coefficient of
$\Phi(s)=W(1-s^2)$ is **exactly** zero. Hence near 1,

$$
W(z)=A(z)+(1-z)^{3/2}B(z)
$$

with $A,B$ analytic. Choose $R>1$ for which the disk up to radius $R$
has only the radial cuts $[1,R]\zeta$, $\zeta^h=1$, on the chosen
sheet. Require the local representation through the end of each cut.
Certify $|W|\le M$ on the outer circle (including the two limits at
each cut) and $|B|\le J_B$ along $[1,R]$. If $|\Phi|\le M_s$ on
$|s|=\rho$ with analyticity inside and $R-1<\rho^2$, one can take
$J_B=M_s/\rho^3$ by applying the maximum principle to
$(\Phi(s)-\Phi(-s))/(2s^3)$. This avoids interval division near zero.

Deforming the coefficient contour to the outer circle and both sides
of each cut cancels the even part and yields

$$
\begin{aligned}
|[z^n]W|&\le M R^{-n}
+\frac{hJ_B}{\pi}\int_1^R (t-1)^{3/2}t^{-n-1}\,dt\\
&\le n^{-5/2}\left[
 M\left(\frac{5}{2e\log R}\right)^{5/2}
 +\frac{hJ_B\Gamma(5/2)}{\pi}R^{5/2}\right]=:K_* n^{-5/2}.
\end{aligned} \tag{13}
$$

Use $\log t\ge(t-1)/R$ and maximize $x^{5/2}R^{-x}$ for $x>0$.
For admissible $n\ge n_0=\max(2,\lfloor y/a\rfloor+1,\lceil y^2/(ab)\rceil)$,
the cyclic-shift bound and elementary Stirling inequalities give

$$
q_n(y)\ge c_* n^{-3/2},\qquad c_*=\sqrt{2/\pi}\,e^{-7/6}.
$$

Indeed $j=(bn+y)/h$ is in $[1,n-1]$; for $t=j/n$, the binomial mass
is at least $e^{-1/6-nD_{\rm KL}(t\Vert p)}/\sqrt{2\pi nt(1-t)}$.
Here $nD_{\rm KL}(t\Vert p)\le n(t-p)^2/(p\bar p)=y^2/(abn)\le1$.
Consequently a certificate is

$$
\boxed{|g_n-g|\le (K_*/c_*)\,n^{-1}\quad(n\ge n_0,\ na\equiv y\bmod h).}
\tag{14}
$$

For sharp numerical bounds, enclose the roots and inverses in (3)-(7)
by interval continuation or root isolation, verifying the sheet and the
absence of poles on the full region, not just sampled points. Use
symbolic cancellation in (9); a rounded value of $g$ does not cancel
the square-root term. One can also subtract the cubic singular term
explicitly and bound a fifth-order remainder.

### A conservative choice with no numerical root certification

The following bounds are deliberately loose; they exhibit effectivity
and polynomial dependence on the strip width, not a practical cutoff
for every problem. Set

$$
J=\frac{L(L+1)}{2p},\quad K_0=1+h^2 4^h,\quad
\epsilon=\frac{1}{h(72K_0J)^2},\quad R=1+\epsilon/2,\quad
M=8J,\quad J_B=8J\epsilon^{-3/2}. \tag{15}
$$

First $U^\pm_i(1)\le1$: reversing increments of a strictly positive
path ending at $i$ makes its last time a strict record of height $i$,
an event that can occur at most once over all times. Also $E(1)\le1/p$
by (7). Thus $G_{ij}(1)\le\min(i,j)/p$ by (6), and the inverse in (4)
is bounded in norm by $J$ on $|z|\le1$ since it is dominated entrywise
by $(I-F(1))^{-1}=G(1)|_{A\times A}$.

Here is a bound on continuing the roots. Any small root or reciprocal
large root $t$ solves
$t^\beta=z[(\beta/h)t^h+\alpha/h]$ with $(\alpha,\beta)$ equal
to $(a,b)$ or $(b,a)$. With $w=1-zt^\alpha$,

$$
\frac{d\log t}{dz}=\frac{1}{z\beta w},\qquad
z^h=(1-w)^\beta(1+(\beta/\alpha)w)^\alpha.
$$

The linear term on the right vanishes. Its absolute coefficients are
majorized by those of $\exp(2\beta w)$, so if $2\beta|w|\le1$ then
$|1-z^h|\le4\beta^2|w|^2$. Otherwise $1/(\beta|w|)<2$. Hence

$$
\left|\frac{d\log t}{dz}\right|
\le \frac{2}{|z|}\max(1,|1-z^h|^{-1/2}).
$$

On an outward radius from $|z_0|=1$ of length at most $\epsilon$,
$|1-z^h|\ge h|z-z_0|$. On segments from $z_0=1$ of length at most
$\epsilon$, on either local sheet, $|1-z^h|\ge h|z-1|/2$ by the
binomial expansion since $h\epsilon\le1/2$. There are no other root
collisions on this local disk. Integrating gives a log change of at
most $8\sqrt{\epsilon/h}$ for each root, including limiting values
at the cuts. The log change of $z$ is at most $2\epsilon$.

By (3), (6), (7), $F/z$ is polynomial in the small roots and reciprocal
large roots, of total degree at most $2h$. Its absolute coefficient
sum per row is at most $K_0$: in (3) the exterior indices are at
most $a,b$; there are at most $h$ possible return sites for an exterior
excursion and $h$ terms of (6) per site. Each of the two complete
homogeneous polynomials from (7) has at most $2^h$ monomials by
stars and bars, and the factor multiplying them after cancellation
is $\pm\bar p\prod v_j$. All root variables have modulus at most 1
at $z_0$. Consequently

$$
\|F(z)-F(z_0)\|_\infty\le
K_0(\exp(18\sqrt{h\epsilon})-1)\le 1/(2J).
$$

The inverse perturbation bound gives norm at most $2J$ both throughout
the outer slit annulus and on $|s|\le\sqrt{\epsilon}$ near 1. These
regions are reached by the radial and local continuations just used.
By (4) and $|g|\le1$, both $|W|$ and $|\Phi|$ there are bounded by
$8J$. This proves (15) and closes the bound without unspecified
constants. At fixed $a,b,y$, (13)-(15) give $K_*=O(L^{12})$.

## 5. If the support is not literally finite

**Exponential spatial decay.** The expansion (1) still holds for fixed
real $\theta$ if $|w(j)|\le C e^{-\kappa j}$, $\kappa>0$. Here is an
operator argument, not an assertion of uniformity in unbounded $\theta$.
Let $D$ now act diagonally on all positive levels, and let
$\|f\|_\eta=\sup_{i\ge1}e^{-\eta i}|f(i)|$, $0<\eta<\kappa/2$.
For any $0<\delta<\eta$, (6)-(7) give
$|G_{ij}(z)|\le C_\delta e^{\delta(i+j)}$ in sufficiently small
neighborhoods of the unit circle, using the square-root coordinates at
the branch points. Indeed the root variables are bounded by
$e^{\delta/2}$ there and the numbers of monomials grow only polynomially
in the indices. Inside the disk use $|G_{ij}(z)|\le\min(i,j)/p$.

Thus $T(z)=(G(z)-I)(D-I)$ is a compact analytic operator on this space:
truncation in the column index converges in norm, locally uniformly,
by the exponential bounds. For $|z|\le1$, a solution $f=T(z)f$ is
bounded, by the $\min(i,j)/p$ bound. Multiplying by $I-zP$ yields
$f=zPDf$. Iteration gives $|f(i)|\le\|f\|_\infty\Pr_i(\tau>n)\to0$.
By the Fredholm alternative and local analytic inversion,
$(I-T(z))^{-1}G_{\cdot,y}(z)$ has the same square-root regularity.
For $|z|<1$ this is exactly the weighted Green column, by the resolvent
identity (or uniqueness among bounded solutions). Multiply its $a$
entry by $pzd_a$ to get $Q_D$. The transfer argument applies unchanged.

**Power moments and truncation.** For either infinite conditioned walk
and for the finite bridge, the expected number of visits to $x$ is at
most $C x$, uniformly over the allowed lengths (fixed $a,b,y$). For
the infinite walks use (6), $H_\pm(x)\le x$ and the harmonic transform.
For the bridge, split the visit sum at $N/2$ and use

$$
P^m(i,j)\le C (1+i)(1+j)(1+m)^{-3/2}
$$

on the longer part, summing the shorter part with $G(1)$. The displayed
bound follows by splitting into thirds: the middle free transition is
$O(m^{-1/2})$ and the forward and dual survival probabilities are
$O((1+x)/\sqrt m)$. For the latter estimate, stop at exit from
$(0,\lceil\sqrt m\rceil)$; the first and second moment martingales
and bounded overshoots bound the upper exit probability by
$C(1+x)/\sqrt m$ and the expected exit time by $C(1+x)\sqrt m$.
The exit time is integrable since a sufficiently long run of down-steps
forces exit. For starts above the interval the probability bound is trivial.

In particular (12) holds if $\sum x|w(x)|<\infty$, by truncation. If
$\sum x^{1+\eta}|w(x)|<\infty$ for some $\eta>0$, (14)-(15) and
$|e^{it}-e^{is}|\le|t-s|$ give the nonoptimal but polynomial bound

$$
|g_n-g|\le C L^{12}/n+C|\theta|\sum_{x>L}x|w(x)|
=O(n^{-\eta/(12+\eta)})
$$

on taking $L$ of order $n^{1/(12+\eta)}$.

**Summability alone does not give a polynomial rate.** Even the stronger
condition $\sum x|w(x)|<\infty$ is insufficient. For the symmetric walk
with $y=1$ let $\theta=1$ and choose sparse levels $x_j$ with
$w(x_j)=\delta/(j^2 x_j)$, zero elsewhere. For the two independent
infinite walks in (12), let $T$ be their total weight and $W_j$ the
part from levels $x_i$, $i\ge j$. Their one-walk Green function from
$x$ to $z$ is $2\min(x,z)z/x\le2z$, with equality from 1 (use the
gambler's ruin formula and the harmonic transform). Hence
$\mathbb E T=4\delta\sum_i i^{-2}$ and
$\mathbb E W_j=4\delta\sum_{i\ge j}i^{-2}$. Ordering each pair of
visit times and using the Markov property gives
$\mathbb E(T W_j)\le2\mathbb E T\,\mathbb E W_j$; cross-walk terms
factor by independence. Choose $\delta$ so $\mathbb E T\le1/4$.
Integrating $\cos t\ge1-t$ for $t\ge0$ from $T-W_j$ to $T$ gives

$$
\left|\mathbb E e^{-iT}-\mathbb E e^{-i(T-W_j)}\right|
\ge \tfrac12\mathbb E W_j\ge 2\delta/j.
$$

Inductively take an odd $n_j\ge2^{j^2}$ so large that the bridge with
only the previous marks is within $\delta/j$ of its limit, then choose
$x_j>n_j$ increasing. The bridge at $n_j$ cannot visit any new mark, so
$|g_{n_j}-g|\ge\delta/j$. This counterexample is not a finite strip.

## Sources and scope

* [Denisov, Tarasov and Wachtel, Theorem 3 (preprint numbering)](https://arxiv.org/abs/2401.09929),
  [published version](https://doi.org/10.1214/25-EJP1467):
  unweighted killed local expansions. The lattice theorem assumes
  maximal span one; the two-point increment law here has span $h$.
* [Banderier and Flajolet](https://doi.org/10.1016/S0304-3975(02)00007-5),
  [Banderier and Wallner](https://arxiv.org/abs/1606.08412), and
  [Banderier, Lackner and Wallner, Theorem 8](https://doi.org/10.4230/LIPIcs.AofA.2020.2):
  kernel roots, periodic rational slopes and bivariate Spitzer identities.
  [Flajolet and Sedgewick, Chapter VI, especially Theorems VI.1 and VI.5](https://ac.cs.princeton.edu/home/AC.pdf):
  coefficient transfer with multiple singularities.
* [Caravenna, Giacomin and Zambotti, Theorem 1.2](https://doi.org/10.1214/105051607000000159)
  and [Sohier, Proposition 5.1](https://arxiv.org/abs/1406.3604):
  constrained partition functions and defective Markov renewal. The
  latter is a real strip reward for a continuous-space walk, giving a
  leading equivalent rather than (1).
* [Beaton and Janse van Rensburg, equations (4), (8)-(10)](https://arxiv.org/abs/1711.00945):
  complex contact fugacity and the branch-point expansion for pinned
  Dyck paths. [Iliev and Janse van Rensburg](https://doi.org/10.1088/1742-5468/2011/11/P11013):
  generating functions with multiple weighted levels for nearest-neighbor paths.
* [Giacomin and Greenblatt, Proposition 3.1](https://arxiv.org/abs/2107.11804):
  complex scalar pinning asymptotic for $\Re h_{\rm pin}<0$. For a
  single defective return law of mass $r<1$, normalizing the law moves
  a unit phase to $e^{h_{\rm pin}}=r e^{-i\theta}$, after removing the
  period and subject to their interarrival hypotheses.
* [Bertoin and Doney](https://doi.org/10.1214/aop/1176988497) and
  [Caravenna and Chaumont](https://doi.org/10.1214/EJP.v18-2362):
  conditioning and positive bridges; a macroscopic invariance principle
  alone does not control fixed-level local times. [Debs](https://doi.org/10.1007/978-3-642-01763-6_12)
  illustrates the positive-functional formulation of random-walk penalization.
* [Dong, Melczer and Mezzarobba](https://doi.org/10.1090/mcom/3888):
  algorithmic rigorous error bounds for regular P-recursive sequences,
  useful when an appropriate exact differential equation or recurrence
  is available. The explicit bound (13)-(15) instead uses the return matrix.
