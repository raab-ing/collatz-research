# Smooth marks on an irrational Bernoulli bridge

This is a derivation extending `irrational-bridge-ratio.md`, not a
published theorem. We use its **unmarked** estimates only. The new
argument differentiates in the strength of the phase; it does not
truncate the mark at a growing height, and needs no twisted diffusive LLT.

## 1. Which clock is marked?

Write $Z_i=x+S_i$, $S_i=\sum_{j=1}^i(B_j-p)$, $p=\log_3 2$,
$f(z)=3^{-z}$, $\lambda=\log 3$, $\theta=2\pi/27$. If

$$
T_v=E_v-\sigma_v=\text{time of the }v\text{-th one in the Bernoulli word},
\tag{S1}
$$

then $\sum_{j<T_v}B_j=v-1$ and **exactly**

$$
V_v=(v-1)-p(T_v-1)=S_{T_v-1},\qquad
c_v2^{-\sigma_v}=f(S_{T_v-1}).
$$

The $E_v$ rounding has disappeared. No approximation by a rotation is
involved. This is a mark on the **departure height of an up-step**,
not on every Bernoulli step. In fact, if $r_i=f(Z_i)$, then

$$
r_i=2(1-2B_i/3)r_{i-1},\qquad
\sum_{i=1}^n B_i r_{i-1}
=\tfrac34\left(\sum_{i=0}^{n-1}r_i+r_0-r_n\right).
\tag{S2}
$$

For a product over all ones, with $x=0$, set $t=3\theta/4=\pi/18$.
The exact ratio is

$$
\Phi_n=e^{-it(f(x)-f(y))}\frac{G_{t,n}(x,y)}{K_n(x,y)},\qquad
G_{t,n}(x,y)=\mathbb E_x\left[e^{-it\sum_{j=0}^{n-1}f(Z_j)};
                \text{survival},\ Z_n=y\right],\quad K_n=G_{0,n}.
\tag{S3}
$$

For $x\ne0$ and a mark on $S$ rather than $Z$, multiply $t$ by $3^x$.
For an all-step departure mark on $Z$ just use $t=\theta$ and drop
the outside phase. Moving from departures to arrivals multiplies by
$e^{-it(f(y)-f(x))}$. A prescribed prefix or suffix is removed first,
retaining its known weight and adjusting the two pins and the length.
If it is the only part omitted from the product, apply (S2) on the
remaining segment. The same argument applies with a fixed height offset,
after rescaling $t$.

For example, if instead $E_v-\sigma_v-1=T_{v-1}$ for $v\ge2$, one
marks the **arrival** of the preceding one. On each up-step the arrival
cost is $2/3$ of the departure cost. Thus use $2/3$ times the parameter
in (S3) for the corresponding group of ones, treating the initial mark
and any excluded final one separately. An excluded one at an unknown
time is not a deterministic endpoint factor.

The clock identity (S1), or an equivalent coding identity, must be
checked against the path representation. Neither $E_v\sim v/p$ nor
boundedness of $c_v$ implies (S1). Also check that the constraint on
the word really is survival on the fixed half-line, not a different
path restriction coming from the rounded boundary.

## 2. Statement for the fixed smooth potential

Use the nonnegative kernel initially. From 0 strict positivity at times
$1,\ldots,n$ is the same for irrational $p$. Positive strict pins are
handled by left limits. Use $g=1/\sqrt{2\pi p(1-p)}$ and the closed
renewal functions $R_-,R_+$ of the ratio note. Define

$$
\begin{aligned}
u_t(x)&=R_-(x)\mathbb E_x^\uparrow
       e^{-it\sum_{j\ge0}f(Z_j)},\\
v_t(y)&=gR_+(y)\check{\mathbb E}_y^\uparrow
       e^{-it\sum_{j\ge1}f(\check Z_j)},\\
a_t(x,y)&=u_t(x)v_t(y),\qquad
P_t(x,y)=a_t(x,y)/[gR_-(x)R_+(y)] .
\end{aligned}
$$

The second walk has reversed increments. The asymmetric starting
indices encode the departure convention. Put $B(r)=1/2-\{r\}$ and

$$
\begin{aligned}
\ell_n(i)&=i^{-3/2}
\left[\mathbf 1_{\{i\le n/2\}}(1-i/n)^{-3/2}-1\right],\quad i\ge1,\\
\Theta_n(x,y)&=\sum_{i\ge1}\ell_n(i)[B(x-ip)+B(y+ip)],\\
\Lambda_t&=-i\lambda t\int_0^\infty f(z)u_t(z)v_t(z)\,dz.
\end{aligned}
$$

Evaluate the power only on the indicated half. For compatible bounded
pins and bounded real $t$, the expansion obtained below is

$$
\begin{aligned}
n^{3/2}G_{t,n}(x,y)
 &=a_t(x,y)[1+C_n(x,y)+\Lambda_t\Theta_n(x,y)]+O(n^{-1}),\\
\frac{G_{t,n}(x,y)}{K_n(x,y)}
 &=P_t(x,y)[1+\Lambda_t\Theta_n(x,y)]+O(n^{-1}).
\end{aligned}
\tag{S4}
$$

Here $C_n$ is exactly (6) of the ratio note. All errors in (S4) are
**additive**, even at zeros of $a_t$. A sufficient arithmetic input is

$$
\sum_{h\ge1} h^{-2}\|hp\|^{-1/2}<\infty,
\tag{S5}
$$

where $\|\cdot\|$ is distance to the nearest integer. An irrationality
exponent strictly below 5 suffices, in particular the bound $\le3$
stated in [Chudnovsky, Theorem 11.1, preprint](https://arxiv.org/abs/2610.28079).
This is a weaker input than a strict bound below 3. We separate this
input: the more general formula (S8) below uses **only finite type**.
No boundedness of the partial sums in (2) of `irrational-bridge-U.md`
is assumed.

For the **actual pins**, the exact additional test in (S4) is
$P_t(x,y)\Lambda_t\Theta_n(x,y)=O(n^{-1})$. It is not enough to
say that $C_n$ cancels: the smooth part has changed the total jump
of the function being periodized. Section 6 gives the record estimate.

## 3. Differentiating the bridge without cutting off its height

Let $\alpha\in(0,1/2)$ be as in Section 1 of the ratio note. The
estimates there give $C_n=O(n^{-1+\alpha})$ uniformly in the phases,
and (7) controls its change when a short segment is removed. Section 2
there gives the following polynomially weighted form for sufficiently
large fixed $D$, $W(x)=(1+x)^D$:

$$
\begin{aligned}
|G_{t,n}(x,y)|&\le K_n(x,y)\le C W(x)W(y)(1+n)^{-3/2},\\
|n^{3/2}K_n(x,y)-a_0(x,y)(1+C_n(x,y))|
 &\le C W(x)W(y)/n,\qquad n\ge1.
\end{aligned}
\tag{S6}
$$

To see why the second bound extends to all heights, track the constants
in (4)--(7) there on $[0,R]$. The bounds on $W_s$ in that proof and on
the killed atoms in `two-point-bridges.md` are polynomial in $1+R$.
For free atoms with $|r|\le R$ the relative error from $g/\sqrt m$
is bounded by $C(1+R)^2/m$: use Stirling for $|r|\le c_p\sqrt m$,
the free atom upper bound otherwise. The variation and number of terms
of the periodization in (5) are polynomial since $1\le R_\pm(z)\le C(1+z)$.
The two substitutions in that proof only multiply polynomial
bounds, and the time moment of order $\alpha$ on a bounded height
interval has the same property. Take $R=\max(x,y)$ and increase $D$.
All local bounds refer only to compatible pins.

At each fixed intermediate time the height set is a unit coset; thus
$\sup_\xi\sum_{z\in(\xi+\mathbb Z)\cap[0,\infty)} f(z)W(z)^2<\infty$.
This controls every spatial sum below. It also proves finiteness of the
expected total mark in each Doob law, by (S6) and the Doob density.
The exact derivative identities are

$$
\begin{aligned}
\partial_t G_{t,n}&=-i\sum_{i+j=n,\ i\ge0,\ j\ge1}G_{t,i} f G_{t,j},\\
\partial_t u_t&=-i\sum_{i\ge0}G_{t,i} f u_t,\qquad
\partial_t v_t=-i\sum_{j\ge1}v_t f G_{t,j}.
\end{aligned}
\tag{S7}
$$

Here $f$ is diagonal, $G_{t,0}=I$. These follow by marking one summand
of the exponent and splitting there; the infinite products use the
Markov property of the Doob chains. Row and column actions in the last
line use the coset fixed by the starting or ending pin, respectively.

Define $F_t(z)=f(z)u_t(z)v_t(z)$ for $z\ge0$, extended by zero below 0,
$P[F](r)=\sum_{l\in\mathbb Z}F(r+l)$, and

$$
\begin{aligned}
\mathcal H_t(z)&=-i\int_0^t F_b(z)\,db,\\
D_{t,n}(x,y)&=\sum_{i\ge1}\ell_n(i)
 \left(P[\mathcal H_t](x-ip)+P[\mathcal H_t](y+ip)\right).
\end{aligned}
$$

It suffices for now that $P[F_t]$ have uniformly bounded variation
(proved in Section 4). Then the rotation estimates (3) of the ratio
note give $D_{t,n},\partial_t D_{t,n}=O(n^{-1+\alpha})$, as well as
the analogue of (7) for $D_{t,n}$. For the mean use $\sum\ell_n=O(1/n)$.
We claim

$$
n^{3/2}G_{t,n}(x,y)
=a_t(x,y)[1+C_n(x,y)+D_{t,n}(x,y)]+O(W(x)W(y)/n).
\tag{S8}
$$

**Proof of (S8).** Write $M_{t,n}=1+C_n+D_{t,n}$ and $e_n(t)$ for the
supremum of the absolute residual divided by $W(x)W(y)$. In the first
line of (S7) split at $i\le n/2$ versus $j<n/2$. Approximate only the
long factor by its profile times $M$. The resulting error in the scaled
derivative, in the same norm, is at most

$$
C\sum_{0\le l\le n/2}(1+l)^{-3/2} e_{n-l}(t)
$$

by (S6). At a split after $i$ steps the coset is $x-ip$ modulo 1;
at a split $j$ steps from the end it is $y+jp$. Replacing the long
factor's $M$ by $M_{t,n}(x,y)$ costs $O(1/n)$ by the shift estimate
and $\sum_l(1+l)^{-3/2+\alpha}<\infty$.

Extending the two short-factor sums with multiplier 1 to infinite time
gives exactly $(\partial_t a_t)M_{t,n}$ by (S7). The difference from
this extension uses the cutoff multiplier
$\mathbf 1_{\{l\le n/2\}}(1-l/n)^{-3/2}-1$ or its strict version,
bounded by $C\min(l/n,1)$. The term $l=0$ vanishes. Replacing the
remaining short factors by $l^{-3/2}a_t$ now gives precisely

$$
-i a_t(x,y)M_{t,n}(x,y)
\sum_{l\ge1}\ell_n(l)\left(P[F_t](x-lp)+P[F_t](y+lp)\right).
$$

Indeed the two profiles meet in the **same product** $u_t(z)v_t(z)$
at the split in both directions. Using the same cutoff at a tie costs
$O(n^{-3/2})$. Dropping $M_{t,n}-1$ in this display costs
$O(n^{-2+2\alpha})=O(1/n)$, leaving $a_t\partial_t D_{t,n}$. This
matches the other derivative of the proposed main term. The error from
the short replacement is bounded by

$$
C/n+C\sum_{l\ge1}\min(l/n,1)l^{-3/2}e_l(t).
$$

Here $M_{t,l}-1=O(l^{-1+\alpha})$ costs $O(1/n)$.
Integrate the derivative error from 0 to $t$, using (S6) at 0.
Initially $e_l=O(1)$. The last sum is then $O(n^{-1/2})$. With this
as input, Gronwall gives $e_n=O(n^{-1/2})$: divide by $n^{-1/2}$ and
take the maximum over $n\le N$, since the long-factor sum has a
bounded scaled norm independent of $N$. Reinsert this result in the
last sum, giving $O((1+\log n)/n)$, and repeat Gronwall with this
scale. One more iteration gives $O(1/n)$ since
$\sum_l l^{-3/2}(1+\log l)<\infty$. Each of the three scales changes
by a bounded factor on $[n/2,n]$. The same argument works on either
side of zero, proving (S8).

## 4. Spatial regularity of the two profiles

The following facts about $u_t,v_t$ are useful. On any unit interval
they are BV with no singular continuous derivative. Their absolutely
continuous derivatives are $-\lambda t\partial_t u_t$ and
$-\lambda t\partial_t v_t$, themselves BV locally. All these bounds
grow at most polynomially in the left endpoint and are uniform on
compact parameter sets. The jumps of $u_t$ are at heights congruent
to $jp$, $j\ge0$, those of $v_t$ at heights congruent to $-jp$,
$j\ge0$. The total size for a given index $j$ on a unit interval is
at most a polynomial in its height times $(1+j)^{-3/2}$. These facts
also hold for the first parameter derivatives. Below is a justification
to account for the dense jumps and the infinite support.

Telescope the phases in the two Doob expectations:

$$
\begin{aligned}
u_t&=R_-+\sum_{i\ge0} G_{t,i}(e^{-itf}-1)R_-,\\
v_t&=gR_++g\sum_{i\ge1} R_+(1-e^{itf})G_{t,i}.
\end{aligned}
$$

The second formula uses the departure mark already present at the
start of $G_{t,i}$. For a fixed path and variable starting height $z$
in the first formula, the live set is a half-line cut at $-I_i$,
and the terminal renewal function has its argument translated by
$S_i$. For the second formula run the path backwards from $z$. In
both cases, away from the jumps in the sense of absolutely continuous
derivatives, translating $z$ by $h$ changes $t$ into $t e^{-\lambda h}$
in the smooth factors. The renewal functions are pure jump.

Here are summable majorants for passing to these derivatives. Work on
$[b,b+1]$, $b$ a nonnegative integer, and dominate each active path
by the same walk from $b+1$ with survival. Heights along the latter
path differ by at most 1 from the actual heights. Write $Z'_j$ for
these dominating heights. A terminal multiplier $e^{\pm itf}-1$ and
its first few parameter derivatives cost at most $C f(Z'_i)$.
Differentiating the smooth path factor a fixed number $r$ of times
costs at most $C_r(1+\sum_{j=0}^i f(Z'_j))^r$. By expanding that
power, ordering the marked times, and applying (S6) on each segment,

$$
\mathbb E_{b+1}\left[\mathbf 1_{\{\text{survive to }i\}}
 (1+Z'_i)^d f(Z'_i)
 (1+\sum_{j=0}^i f(Z'_j))^r\right]
\le C_{r,d}W(b+1)(1+i)^{-3/2}.
$$

This holds also for the reversed walk: each internal height sum has
an exponential weight times a polynomial, and the convolution of any
fixed number of copies of $(1+j)^{-3/2}$ is bounded by a constant
times that sequence. A specified additional visit to $[0,1]$ at time
$j$ replaces the time factor by $(1+j)^{-3/2}(1+i-j)^{-3/2}$, by
splitting the marked times on the two sides.

For a survival cutoff jump created at time $j$, that visit is necessary
in the dominating path. Summing over $i\ge j$ gives the stated bound.
A terminal renewal jump of index $l$ costs a polynomial in $1+Z'_i$
times $(1+l)^{-3/2}$ by reversal and (S6). Translation gives index
$i+l$ with the same sign, so convolving in $i$ gives the same bound.
This controls the variation of the jumps, while the displayed moment
bound controls the integrals of smooth derivatives, also after one
parameter differentiation. Thus these series converge in local BV
norm, and their derivative measures consist only of the stated density
and a summable atomic part. Point conventions are right-continuous
for weak killing. In particular, $F_t$ has exponentially decreasing
variation on unit intervals and the BV assertions used in Section 3
follow. The same holds for $\mathcal H_t$.

## 5. Why the extra sawtooth appears

The periodization of $\mathcal H_t$ has jumps $\Delta_b$ located at
$b\equiv rp$ modulo 1 with
$\sum_b(1+|r|)^\alpha|\Delta_b|<\infty$. A jump at zero from extending
by zero is included. Its decomposition is

$$
P[\mathcal H_t](s)=\text{mean}+\sum_b\Delta_b B(s-b)+H_t(s).
$$

Here $H_t$ is continuous, mean zero, with BV derivative: subtracting
the sawtooths removes every atom and leaves a BV density by Section 4.
Unlike a pure step function, $\sum_b\Delta_b$ need not be zero. In fact
the absolutely continuous derivative of $\mathcal H_t$ is
$i\lambda t F_t$ by differentiating the parameter integral. Since the
total derivative on the circle has mass zero,
$\sum_b\Delta_b=-i\lambda t\int F_t=\Lambda_t$. Its derivative at
$t=0$ is nonzero, so universal vanishing would be false.

In (S8) the mean costs $O(1/n)$. The shift bound (3) of the ratio
note replaces $B(s-b)$ by $B(s)$ at cost $O((1+|r|)^\alpha/n)$
after weighting, leaving $\Lambda_t\Theta_n$. To control $H_t$,
its Fourier coefficients are $O((1+|h|)^{-2})$, and

$$
\left|\sum_{j\ge1}\ell_n(j)e^{2\pi\mathrm i hpj}\right|
\le C n^{-1}\|hp\|^{-1/2},\qquad h\ne0 .
$$

On each dyadic block of length $L$ the weight
has supremum plus variation $O(1/(n\sqrt L))$, including the cutoff.
Sum by parts using the geometric sum bound $C\min(L,1/\|hp\|)$ and
sum the scales. This proves (S4) under (S5); dividing by the unmarked
kernel costs $O(n^{-2+2\alpha})$ in cross terms.

For completeness, let $q\le 2H<Q$ be consecutive convergent denominators.
Partition $H\le h<2H$ into blocks of length $q$, possibly ending with
a shorter block. In each, all but the closest point to zero contribute
$O(q)$ to the sum of $\|hp\|^{-1/2}$ by separation at least $1/(2q)$.
By best approximation the closest point contributes at most $\sqrt{2Q}$.
Thus the dyadic contribution to (S5) is at most
$C H^{-1}(1+\sqrt Q/q)$ since $q\le 2H$. If the exponent is below
5, $Q\ll q^{4-\epsilon}$ for some $\epsilon>0$, and this is summable
on dyadic scales. The same conclusion holds for strict pins by taking
left limits; changing a sawtooth at a tie costs $O(1/n)$.

## 6. Evaluating the correction at record pins

Take $x=x_*$ fixed, $x_*,y_*\in\mathbb Z+p\mathbb Z$, and
$y=y_*+\epsilon\delta$ with $\epsilon=\pm1$ and $\delta\downarrow0$.
For compatible pins this means $\epsilon\delta=d-Np$ with integer
$d$ and $N=n+O(1)$, where the offset is fixed by $x_*,y_*$.
Assume a **one-sided record**:

$$
\delta=\{-\epsilon Np\}
=\min_{1\le j\le N}\{-\epsilon jp\}.
\tag{S9}
$$

This includes both signs of convergent errors. Shifting away the fixed
orbit indices in $\Theta_n$ costs $O(1/n)$ by (3) of the ratio note.
For every $j\ge1$, $B(-jp)+B(jp)=0$. Adding $\epsilon\delta$ to
the second argument changes the sum to $-\epsilon\delta$ plus
$\epsilon$ times the indicator of $0<\{-\epsilon jp\}\le\delta$,
up to a possible tie at $j=N$. The constant and tie cost $O(1/n)$.
Every hit has $j\ge N>n/2$, so its weight is exactly $-j^{-3/2}$.
Consequently

$$
\Theta_n(x,y)=-\epsilon\sum_{j:\ 0<\{-\epsilon jp\}\le\delta} j^{-3/2}
+O(1/n)=O(1/n+\delta/\sqrt N).
\tag{S10}
$$

For the bound, $\gcd(d,N)=1$ by the record property. For a hit at
$j$, put $u=\{-\epsilon jp\}$. Then $h=\delta j-Nu$ is a nonnegative
integer, and $j$ belongs to $(h/\delta,h/\delta+N]$ in the unique
residue class $\epsilon d j\equiv h\bmod N$. Thus there is at most
one hit per $h$. Use $j\ge N$ and sum
$\max(N,h/\delta)^{-3/2}$, giving $O(N^{-3/2}+\delta/\sqrt N)$.
In fact each $h\ge0$ gives such a hit by taking that residue in the
indicated interval, so when $N\delta\ge1$ the positive tail sum is
also at least $c\delta/\sqrt N$.

It follows that the **same** $C_n$ suffices in (S4) at these pins
if $\delta=O(N^{-1/2})$. In particular no further arithmetic test
is needed at ordinary convergent records, where $\delta<1/N$.
For a general one-sided record, (S9) alone does not give $N\delta=O(1)$.
More sharply, since $\Lambda_{\pi/18}\ne0$ by Section 8, the upper
and lower bounds in (S10) make the moving-profile $O(1/n)$ criterion
at this parameter equivalent to $|P_t(x,y)|\delta=O(N^{-1/2})$.

**From a moving profile to a fixed limit.** By Section 4 and division
by $R_+\ge1$, the terminal factor of $P_t$ has a bounded absolutely
continuous derivative locally, plus jumps of index $-j$ of size
$O((1+j)^{-3/2})$. Between $y_*$ and $y$ the possible jump indices,
after a fixed integer shift, have exactly the hitting restriction in
(S10); finitely many nonpositive shifted indices give no interior jump
for small $\delta$. Thus their total, including a possible jump at $y$,
is $O(N^{-3/2}+\delta/\sqrt N)$. Include the outside phase of (S3) in
the profile by writing

$$
L_s=e^{-it(f(x_*)-f(y_*))}
\frac{u_t(x_*)}{R_-(x_*)}\frac{v_t(y_*^\epsilon)}{gR_+(y_*^\epsilon)} .
$$

Here $y_*^\epsilon$ is the one-sided limit, and $s$ denotes the fixed
endpoint data. With this identification,

$$
|\Phi_n-L_s|\le C_s(n^{-1}+\delta).
\tag{S11}
$$

If $n=k+O_s(1)$ and $\delta=O_s(1/k)$ this is the requested $K_s/k$.
For example, if there are $d$ ones and $T_d=k-s$ is prescribed, remove
the final up-step: the remaining length is $n=k-s-1$ and the endpoint
is $y=(s+1)p-1+(d-kp)$. Include the removed mark $e^{-i\theta f(y)}$
if counted; check feasibility $y>0$. This is an example, not an
assumption about the definition of clearance.

More precisely let $B_t^{\rm end}(y)=e^{it f(y)}v_t(y)/(gR_+(y))$.
Its absolutely continuous derivative is $-\lambda t\partial_t B_t^{\rm end}$
by Section 4. The same reasoning on the parameter
derivative and the jump bound give

$$
\Phi_n=L_s-\epsilon\delta\,\lambda t
 e^{-it f(x_*)}\frac{u_t(x_*)}{R_-(x_*)}
 \partial_t B_t^{\rm end}(y_*^\epsilon)
+O_s(n^{-1}+\delta^2).
\tag{S12}
$$

Here use $\delta/\sqrt n\le(\delta^2+1/n)/2$. Include any removed
endpoint factors before differentiating the terminal profile. If the
linear coefficient is nonzero and $k\delta$ is unbounded, a uniform
$K_s/k$ to **that fixed limit** fails along that sequence even though
the moving-profile estimate can hold. No nonvanishing assumption at the
specified $\theta$ was used in proving (S11).

## 7. If the amplitude is genuinely a second clock

If $v$ is Bernoulli time and (S1) is false, a bounded quasiperiodic
amplitude does not by itself give this proof. Here is a replacement
test for a genuinely inhomogeneous mark. Use a two-sided sequence of
real departure costs $f_a(z)$ with $|f_a(z)|\le C e^{-c z}$, indexing
the departure times by $a\in\mathbb Z$. Arrival costs can be shifted
to departures with two deterministic endpoint factors. Define $u_t(a,z)$
with future costs $f_{a+j}$ and $v_t(a,z)$ with past costs $f_{a-j}$.
Put

$$
F_t(a,z)=f_a(z)u_t(a,z)v_t(a,z),\qquad
F_t^*(a,\xi)=\sum_{z\in(\xi+\mathbb Z)\cap[0,\infty)} F_t(a,z).
$$

Assume that along each line $(a+i,\xi-ip)$, after subtracting a
constant on that line, the sums of $F_t^*$ over **every block** of
length $L$ are $O(L^{1/2+\alpha})$ uniformly, for some $\alpha<1/2$,
uniformly for the interpolating parameters between 0 and $t$. Enlarge
$\alpha$ if needed to accommodate the unmarked estimate. Then (S8)
holds with the appropriate time indices and with

$$
D_{t,n}=-i\int_0^t\sum_{j\ge1}\ell_n(j)
\left[F_b^*(a+j,x-jp)+F_b^*(a+n-j,y+jp)\right]\,db .
\tag{S13}
$$

Indeed (S7) holds with times attached, and both cosets in (S13) are
on the same line by compatibility. The block hypothesis supplies
exactly the shift estimate for $D$ used in Section 3. No smoothness
in the extra clock is required once this estimate holds. Within these
hypotheses the necessary and sufficient remaining moving-profile test
is $P_t D_{t,n}=O(1/n)$, with the forward and backward profiles at the
actual endpoint times. This is not an assertion that an arbitrary
Sturmian amplitude passes the test.

An alternative is to compare to a fixed model directly. If the cost
error at time $j$ is bounded by $\eta_j e^{-cZ_j}$, the change in the
bridge expectation is at most

$$
C|t|\sum_{j=0}^{n-1}\eta_j
 [(1+j)^{-3/2}+(1+n-j)^{-3/2}]
$$

for bounded compatible pins and large $n$. This follows by telescoping
unit phases and applying (S6) at both sides of the visit, then dividing
by the unmarked lower bound. Thus an $O(1/n)$ perturbation in this
weighted norm is harmless. Mere convergence of the rounding slope
does not supply such a bound.

## 8. A useful identity: the extra coefficient is not zero

For the smooth departure cost there is a second formula for $\Lambda_t$:

$$
\boxed{\Lambda_t=u_t(0)v_t(0)-g.}
\tag{S14}
$$

Indeed the jump of $u_t$ at $z>0$, $z\equiv jp$ with $j\ge1$, is
$G_{t,j}(z,0)u_t(0)$. Iterate the one-step harmonic equation for $u_t$
for $j$ steps. No earlier survival cutoff is at equality at this height.
The terminal arguments are integers; only 0 has a jump, including
extension by zero. Similarly the jump of $v_t$ at $z>0$, $z\equiv-jp$,
is $v_t(0)G_{t,j}(0,z)$ by the adjoint equation. The two sets of
positive heights are disjoint. The jump of $F_t$ at zero is
$f(0)u_t(0)v_t(0)$. Summing these jumps and using (S7) gives total
jump $\mathrm i\,\partial_t[u_t(0)v_t(0)]$. Integrating in the
parameter as in $\mathcal H_t$ proves (S14).

At $t=\pi/18$, $|u_t(0)|<1$: under the forward Doob law both prefixes
1101 and 1110 have positive probability, end at the same height and
have the same conditional future law. Their departure sums differ by
$8/9-8/27=16/27$, so their phases differ. A unit random variable having
expectation of modulus 1 would have to be constant. Since $|v_t(0)|\le g$,
$\Re\Lambda_t<0$. This also holds for every $0<t\le\pi/18$. The
argument is for the profiles, not a positive-time bridge from 0 to 0,
which would be incompatible.

## 9. Diffusive pins: the arithmetic term need not be common

This calculation is separate from the proof for records. Use $x=0$,
$\sigma^2=p(1-p)$, $\zeta=y/(\sigma\sqrt n)$ in a compact subinterval
of $(0,\infty)$, and the departure convention (S3). Write

$$
b_t(z)=e^{-\mathrm i t f(z)}-1,\qquad
M_t(z)=v_t(z)b_t(z)R_-(z),\qquad c_t=\int_0^\infty M_t(z)\,dz.
$$

This $c_t$ is a parameter-dependent scalar, not the amplitude $c_v$
of the original question. With $\mathcal A_n$ as in (1) of the
diffusive note, the result under (S5) is

$$
\boxed{
\frac{G_{t,n}(0,y)}{K_n(0,y)}
=u_t(0)\left[
1+\frac{\sqrt{2\pi}c_t}{\sqrt n}(1/\zeta-\zeta)
+\frac{\Lambda_t}{g}\mathcal A_n(\zeta)
\right]+O(n^{-1}).
}
\tag{S15}
$$

Thus the normalized arithmetic coefficient in the twisted kernel
is $1+\Lambda_t/g=u_t(0)v_t(0)/g$, not 1. This identifies coefficients in an expansion
with the explicit arithmetic sum retained; if that sum itself is
$O(1/n)$ it is of course indistinguishable at this precision. For
up-step marks multiply (S15) by the outside phase in (S3).

**Last marked departure.** Telescoping gives the exact identity

$$
G_{t,n}(0,y)=K_n(0,y)+
\sum_{i=0}^{n-1}\sum_z G_{t,i}(0,z)b_t(z)K_{n-i}(z,y).
$$

Use the double transform and inversion of Sections 1--2 and 10 of
`irrational-bridge-U.md`. For this computation use the closed height
interval, valid also when starting from 0. Let $A_k^-$ be the killed
endpoint law of the reversed walk from 0 and define

$$
L_z(s,v)=\sum_{k\ge0} e^{-sk}
\int_{[0,z]} e^{v(z-u)}A_k^-(du),\qquad
d_i(z)=G_{t,i}(0,z)b_t(z).
$$

The multiplier on the **killed** transform from zero is
$1+\sum_{i,z} e^{-si}d_i(z)L_z(s,v)$, with a separate subtraction
of the transform of $\sum_z G_{t,n}(0,z)b_t(z)\mathbf 1_{\{z=y\}}$
because the last segment has positive length. That subtraction is
exponentially small at the pins in question. The multiplier is bounded
and analytic in $v$ on a fixed strip about the imaginary axis by (S6)
and exponential decay. The spatial contour displacement in (7) of
the diffusive note therefore applies unchanged: after time inversion
the coset is still the same, including on the horizontal edges.

Set $W_s(k)=k^{-3/2}(1-e^{-sk})$ and let $\nu(s)$ be the spatial root
of that note. Put $I_z=\int_0^z R_-(u)\,du$ and
$P_z(r)=\sum_{u\in(r+\mathbb Z)\cap[0,z]}R_-(u)$. As in its Section 10,

$$
L_z(s,\nu)=R_-(z)-g\sum_{k\ge1} W_s(k)(P_z(kp)-I_z)
+O(|s|\,\operatorname{poly}(1+z)e^{\lambda z/2}).
$$

Indeed (S6) and the unmarked expansion give
$A_k^-([0,z])=g k^{-3/2}P_z(kp)+O(\operatorname{poly}(1+z)k^{-5/2+\alpha})$.
The first spatial Taylor term $\nu I_z$ cancels the mean part of the
time sum up to $O(|s|)$ times a polynomial. The error is summable
against the $d_i$. Since $\sum_k |W_s(k)|=O(\sqrt{|s|})$, one may
replace $e^{-si}$ by 1 in the centered part with integrated cost
$O(|s|)$. In the part with $R_-(z)$ the value at $s=0$ including
the initial 1 is $u_t(0)$, by Section 4. In its difference from
that value use (S8) to replace $G_{t,i}(0,z)$, $i>0$, by
$i^{-3/2}u_t(0)v_t(z)$; the error has summable first moment.
The multiplier at the pole is therefore

$$
\begin{aligned}
u_t(0)&-u_t(0)\sum_{k\ge1}W_s(k)P[M_t](-kp)\\
 &-g\sum_{i,z}d_i(z)\sum_{k\ge1}W_s(k)(P_z(kp)-I_z)+O(|s|).
\end{aligned}
$$

**Inversion.** Each sum after the constant is $O(\sqrt{|s|})$. Its
product with any first correction in the unmarked pole calculation
costs relative $O(1/n)$ after inversion, by the exponential integral
bound in Section 2 of the diffusive note. In the linear terms the
effect of $W_s(k)$ relative to the leading inverse transform is exactly
$W(k)=k^{-3/2}G_\zeta(k/n)$ as defined in that note: multiplication
by $e^{-sk}$ shifts the hitting density by $k$.

For the last double sum use the closed interval counting identity

$$
P_z(r)-I_z=\int_{[0,z]}\big[B(r-u)+B(z-r)\big]\,dR_-(u).
$$

Here $u\equiv lp$ for some $l\ge0$ and $z\equiv-ip$.
In the $W$-weighted sum the two sawtooths can be shifted to $B(kp)$
and $B(-kp)$ with error $O((1+i+l)^\alpha/n)$, exactly the shift
estimate of Section 10 of the diffusive note. They now cancel. The
error is summable by (S6), the time moment of order $\alpha$ for the
renewal masses on bounded intervals with polynomial constants, and
the exponential in $d_i$.

For $P[M_t]$ apply the decomposition of Section 5, with mean $c_t$
and total jump $J_t$. The smooth mean-zero part again costs $O(1/n)$:
$W$ satisfies the same dyadic supremum and variation bound as $\ell_n$.
The shifted sawtooths give $-J_t\mathcal A_n/g+O(1/n)$ since
$B(-kp)=-B(kp)$. Finally

$$
\sum_{k\ge1}W(k)=
\frac{\sqrt{2\pi}}{\sqrt n}(\zeta-1/\zeta)+O(1/n).
$$

This is the integral in Section 6 of the diffusive note; the Riemann
error follows by isolating the first cell and integrating the absolute
derivative on the rest, since the scaled integrand is $O(t^{-1/2})$
near zero with derivative $O(t^{-3/2})$.

The continuous derivative of $M_t$ in the sense of the BV density is
$-\lambda t\partial_t M_t$, so $J_t=\lambda t c'_t$. By (S7),

$$
c'_t=-\mathrm i\int_0^\infty v_t(z) f(z)
\left[e^{-\mathrm i t f(z)}R_-(z)+
 \sum_{j\ge1}(G_{t,j}b_tR_-)(z)\right]dz
=-\mathrm i\int_0^\infty F_t(z)\,dz.
$$

The change from a column to a row integral is translation by each
path's displacement; absolute convergence follows from (S6). The
last equality uses the telescoping formula for $u_t$. Thus
$J_t=\Lambda_t$, proving (S15). In particular $\Re c_t<0$ for
$0<t\le\pi/18$ by (S14) and $c_0=0$. The smooth order-$n^{-1/2}$
term in (S15) is a separate issue from the arithmetic term.

### A finite check that $u_{\pi/18}(0)\ne0$

For completeness one can rule out a zero leading amplitude in (S15)
without assuming any asymptotic error constant. Set $N=256$,
$\beta=\lambda/2$, $t=\pi/18$, $T_+$ the first strictly positive epoch,
$H_+=S_{T_+}$, and $\tau$ the first nonpositive epoch. Use

$$
\begin{aligned}
J_N&=\mathbb E[e^{-\mathrm i t\sum_{0\le j<N} f(S_j)}S_N;\tau>N],\\
A_N&=\sum_{j=0}^{N-1}\mathbb E[e^{-\beta S_j};\tau>j],\\
B_N&=\mathbb E[1-e^{-\beta H_+};T_+\le N].
\end{aligned}
$$

Write $\mu_-$ for the mean descending height. Then

$$
|\mu_-u_t(0)-J_N|
\le p\Pr(\tau>N)+0.95t(1/B_N-A_N).
$$

Indeed $0\le\mu_- R_-(z)-z\le p$ by the bounded overshoot. Use the
Doob density at time $N$ for the truncated phase and telescope the
missing phases under the Doob law. For their sum use
$(z+p)f(z)\le0.95 e^{-\beta z}$ by maximization. By reversal, the
infinite version of $A_N$ is the ladder renewal transform
$1/(1-\mathbb E e^{-\beta H_+})\le1/B_N$.

Here are loose bounds and reproducibility details of the finite
calculation:

$$
\Pr(\tau>N)<0.042,\qquad A_N>5.67,\qquad B_N>0.142,\qquad
\Im J_N<-0.293 .
$$

Start three arrays at unit mass at 0: positive survival, survival
up to the first positive crossing, and twisted positive survival.
At time $j$ and index $l$ the cost is $r=2^j/3^l$. Accumulate the
first array against $\sqrt r$ for $A_N$ and rotate the third array by
$e^{-\mathrm i tr}$ before each transition. Propagate each array by
binomial convolution with $(1-p,p)$. At the new time $j+1$ retain
$l>(j+1)p$ in the first and third arrays; in the second array accumulate
those same sites against $1-\sqrt{2^{j+1}/3^l}$ for $B_N$ and retain
only the other sites. At time $N$ sum the third array against $l-Np$.

With scale $10^{24}$, round down $p,t$ to numerators
$630929753571457437099527$ and $174532925199432957692369$ (from
the logarithm and Machin series as in Section 8 of the diffusive
note). Both endpoints of the rounding interval for $p$ give identical
integer cutoffs through $N$. Round square roots down by integer square
root, and form the phase by the degree-16 Taylor sum with successive
absolute terms multiplied by the rounded $tr$ and divided by the term
index. Round each term, complex product component and convolution
component down to this scale. The outputs, in the order above, are
approximately $0.041767,5.670866,0.142105,-0.293605$.
The phase error is below $10^{-21}$ (Taylor remainder below
$4\cdot10^{-28}$ since $tr\le0.175$, and each term propagates prior
rounding with factor at most $0.175$). The exact evolution contracts
the sum of absolute masses. Even allowing $10^{-18}$ absolute
one-step error in that norm for each array, including rounding on
at most 257 sites, gives total error below $10^{-10}$ in each
reported statistic after all sums and terminal multiplication.
Thus the bound on $|\mu_-u_t(0)-J_N|$ is below $0.255$, proving
nonvanishing. In particular (S15) has a genuine $n^{-1/2}$ term for
fixed limiting $\zeta\ne1$, since $\mathcal A_n=o(n^{-1/2})$.
