# The diffusive bridge from 0 on an irrational Bernoulli lattice

This is a derivation for the specific two-point model, not a claim that a
published theorem covers it. The distinction between the oscillatory term
and the remaining big-O is important.

## Result and normalization

Take $p=\rho\in(0,1)$ irrational, $X_i=B_i-p$ with $B_i$ Bernoulli$(p)$,
$S_m=\sum_{i=1}^m X_i$, $\sigma^2=p(1-p)$, and
$\gamma=(1-2p)/\sigma$. Conditioning on the endpoint makes the choice of
Bernoulli tilt immaterial. Let $T_\pm$ be the first time $\pm S_k>0$,
$H_\pm=\pm S_{T_\pm}$, $\mu_\pm=\mathbb E H_\pm$,
$\delta_\pm=\mathbb E H_\pm^2/(2\mu_\pm)$, $K=\delta_+/\sigma$.
There are no ties at 0 at positive times. Write
$q_m(0,z)=\Pr(T_->m,S_m=z)$ and $U(m,z)=q_m(0,z)/\Pr(S_m=z)$.

Take compatible $z\in\mathbb Z-mp$ with
$\zeta=z/(\sigma\sqrt m)$ in a fixed compact subinterval of $(0,\infty)$.
Define

$$
b_k=\tfrac12-\{kp\},\qquad
G_\zeta(t)=
\begin{cases}
1-(1-t)^{-3/2}\exp[-\zeta^2 t/(2(1-t))], &0\le t<1,\\
1,&t\ge1,
\end{cases}
\qquad
\mathcal A_m(\zeta)=\frac1{\sigma\sqrt{2\pi}}
\sum_{k\ge1}\frac{b_k}{k^{3/2}}G_\zeta(k/m).
$$

The expansion is

$$
\boxed{
U(m,z)=\frac{z+\delta_+}{m\mu_+}
\left[1-\frac{K\zeta}{\sqrt m}+\mathcal A_m(\zeta)+O(m^{-1})\right].
}
\tag{1}
$$

Equivalently the coefficient relative to $z/(m\mu_+)$ is
$K(1/\zeta-\zeta)$, not $-K\zeta$. The latter is correct when the
prefactor already includes the residual-life shift. For the exact renewal
prefactor see Section 4. The remainder in the bracket is relative.

For every irrational $p$, $\mathcal A_m=o(m^{-1/2})$. To absorb it in
$O(m^{-1})$ uniformly on every such compact interval it is necessary
and sufficient that

$$
\sup_N\left|\sum_{k=1}^N \frac{1/2-\{kp\}}{\sqrt{k}}\right|<\infty.
\tag{2}
$$

Equivalently, with $Q_j$ the continued-fraction denominators of $p$,
the partial sums of $\sum_j(-1)^j\sqrt{Q_{j+1}}/Q_j$ must be bounded.
Absolute convergence suffices. Sections 6--7 prove these statements
and give a counterexample even with $Q_{j+1}=O(Q_j^2)$. For
$p=\log 2/\log 3$ see Section 3. Section 4 gives an explicit numerical
renewal bound without any Diophantine hypothesis.

## 1. The time transform of the exit law

Let $M(v)=\mathbb E e^{vX_1}$, $\psi=\log M$ near 0, and $w=\sqrt{2s}$
with the principal square root. For $\Re s>0$ near zero let $\nu,\lambda$
be the two positive-real-part branches with $\psi(\nu)=\psi(-\lambda)=s$.
Series inversion gives

$$
\nu=\sigma^{-1}(w-\gamma w^2/6+O(w^3)),\quad
\lambda=\sigma^{-1}(w+\gamma w^2/6+O(w^3)),\quad
\psi'(\nu)=\sigma w(1+\gamma w/3+O(w^2)).
$$

The strict ladder heights satisfy
$\mu_+\mu_-=\sigma^2/2$ and
$\delta_+-\delta_-=\mathbb E X_1^3/(3\sigma^2)=\sigma\gamma/3$.
Compare coefficients of $v^2,v^3$ in the Wiener--Hopf identity
$1-M(v)=(1-\mathbb E e^{vH_+})(1-\mathbb E e^{-vH_-})$.
One can first take imaginary $v$ and then use boundedness of both heights.

Put $F(s)=\mathbb E e^{-sT_-}$ and $A_j(s)=\mathbb E[H_-^j e^{-sT_-}]$.
The time-only Wiener--Hopf formula is

$$
1-F(s)=(1-e^{-s})^{1/2}
\exp\left[-\sum_{k\ge1}\frac{e^{-sk}}k
                \left(\Pr(S_k<0)-\tfrac12\right)\right].
\tag{3}
$$

See [Vatutin--Wachtel, (11)--(12)](https://arxiv.org/abs/0711.1302).
The centered binomial CDF at the moving cutoff satisfies

$$
\Pr(S_k<0)-\tfrac12=
\frac{1}{\sqrt{2\pi k}}\left(\frac{b_k}{\sigma}+\frac{\gamma}{6}\right)
+O(k^{-3/2}).
\tag{4}
$$

For clarity, expand the binomial atom by Stirling on the standardized
grid $u=(j-kp)/(\sigma\sqrt k)$ through relative order $k^{-1}$. With
probabilists' Hermite polynomials the multipliers of the standard normal
density are $1$, $\gamma H_3/(6\sqrt k)$, and
$(\kappa_4 H_4/24+\gamma^2 H_6/72)/k$, where $\kappa_4$ is the standardized
fourth cumulant. On $|u|\le k^{1/12}$ the relative remainder is bounded by
$C k^{-3/2}(1+|u|^9)$; outside use binomial and Gaussian tail bounds.
Sum to the last site $-\{kp\}/(\sigma\sqrt k)$ by Euler--Maclaurin.
The grid endpoint contribution for the first term is $b_k/(\sigma\sqrt{2\pi k})$.
There is no order $k^{-1}$ term: the Gaussian derivative and $H_3$ vanish
at 0, and the integrals of the order-$k^{-1}$ terms over the negative
half-line vanish. The integral of $H_3$ times the Gaussian there is
$1/\sqrt{2\pi}$.

Set

$$
\mathcal B(s)=\frac1{\sigma\sqrt{2\pi}}
  \sum_{k\ge1}\frac{b_k}{k^{3/2}}(1-e^{-sk}).
$$

Uniformly in the right half-plane near zero, $\mathcal B(s)=O(|w|)$
by splitting at $1/|s|$. Also
$\sum_{k\ge1}k^{-3/2}(1-e^{-sk})=2\sqrt\pi\sqrt{s}+O(|s|)$
by integral comparison (integrate the absolute derivative from 1 to
infinity for the error). The remainder in (4) contributes $O(|s|)$ to
the change in the exponent in (3). Hence

$$
1-F(s)=\frac{\mu_- w}{\sigma}
        \big[1+\gamma w/6+\mathcal B(s)+O(|s|)\big].
\tag{5}
$$

To fix the leading constant, stop the exponential martingale with
parameter $-\lambda$ at $T_-$:
$1=\mathbb E e^{-sT_-+\lambda H_-}$.
The surviving part is bounded by $e^{-n\Re s}$ and the overshoot is
bounded. Thus $1-F=\lambda A_1+\lambda^2 A_2/2+O(|w|^3)$, proving the
normalization in (5). Also $A_2(s)=A_2(0)+O(|w|)$ since
$|1-e^{-sk}|\le C(1-e^{-|s|k})$ and (5) holds on the positive real axis.
Solving for $A_1$ gives

$$
A_1(s)=\mu_-[1-\delta_- w/\sigma+\mathcal B(s)+O(|s|)].
$$

Consequently

$$
\frac{1-\mathbb E e^{-sT_- -\nu H_-}}{\psi'(\nu)}
=\frac{1}{\mu_+}\left[1-Kw+\mathcal B(s)+O(|s|)\right].
\tag{6}
$$

Indeed the numerator is
$(\lambda+\nu)A_1+(\lambda^2-\nu^2)A_2/2+O(|w|^3)$, and the second term is already
$O(|w|^3)$. The skew term in the denominator converts $\delta_-$ to
$\delta_+$. This is how the ascending residual-life constant enters a
calculation using the descending first exit.

## 2. Local inversion, not a Tauberian step

There is an exact two-variable starting point. Fourier inversion on
the time-$m$ coset and the first-exit decomposition give

$$
q_m(0,z)=\frac{1}{(2\pi i)^2}
\int_{1/m-i\pi}^{1/m+i\pi} e^{ms}
\int_{-i\pi}^{i\pi} e^{-v z}
\frac{1-\mathbb E e^{-sT_- -v H_-}}{1-e^{-s}M(v)}\,dv\,ds .
$$

For some fixed $c,\epsilon>0$ this is

$$
\frac1{2\pi i}\int_{1/m-i\epsilon}^{1/m+i\epsilon}
 e^{ms-\nu(s)z}
\frac{1-\mathbb E e^{-sT_- -\nu(s) H_-}}{\psi'(\nu(s))}\,ds
+O(e^{-cz}).
\tag{7}
$$

Here is the contour justification. On the imaginary $v$ segment,
$|M(it)|<1$ except at $t=0$. In the closed time strip $|\Im s|\le\pi$,
the only possible zero on both limiting imaginary segments is $(s,v)=(0,0)$.
Near this point there are just the roots $\nu(s)$ and $-\lambda(s)$.
For $|\Im s|\le\epsilon$ move the spatial contour right to a small fixed
depth beyond $\nu(s)$, crossing that simple pole. For the complementary
arc move it to a smaller fixed positive depth crossing no pole. Such
depths exist by compactness, first choosing the larger depth and then
$\epsilon$ sufficiently small. All displaced vertical pieces are
exponentially small in $z$; the same holds for the horizontal parts
between the two depths. On the common horizontal parts the two edges
cancel **after time inversion**: the $m$-th time coefficient is
$e^{-vz}\mathbb E[e^{vS_m};T_->m]$, periodic under $v\mapsto v+2\pi i$
because $S_m-z\in\mathbb Z$. The transform itself need not be periodic
in $v$. Its denominator is uniformly separated from zero on these edges.
The pole has derivative $-\psi'(\nu)$; moving the contour right gives
the sign in (7).

Put $u=z/\sigma$ and $h_t(u)=u(2\pi)^{-1/2}t^{-3/2}e^{-u^2/(2t)}$ for
$t>0$, zero otherwise. This is the inverse Laplace transform of
$e^{-u\sqrt{2s}}$. Substituting (6) into (7) leaves the following four
terms inside the inverse transform, apart from $1/\mu_+$:

$$
e^{-uw}\left[1-Kw+\frac{\gamma u w^2}{6}+\mathcal B(s)\right].
$$

The omitted integrand, without $e^{ms}$, is bounded by
$C e^{-c u\sqrt{|s|}} |s|(1+u\sqrt{|s|})^2$ on the small arc.
This follows by Taylor expansion of $\nu$ and shrinking $\epsilon$;
the exponential absorbs the quadratic perturbation. Its integral is
$O(m^{-2})$ when $u\asymp\sqrt m$. Extending the four main terms to
the full vertical line costs exponentially little. The series for
$\mathcal B$ is absolutely summable along that line with the exponential
factor. Inverting term by term gives

$$
q_m(0,z)=\frac1{\mu_+}
\left[h_m(u)(1+\mathcal A_m(\zeta))
+K\partial_u h_m(u)+\frac{\gamma u}{6}\partial_u^2 h_m(u)\right]+O(m^{-2}).
$$

In particular the skew contribution relative to $h_m$ is
$\gamma(\zeta^3-3\zeta)/(6\sqrt m)$, exactly the free binomial Edgeworth
term. It disappears in the quotient. The other derivative gives
$K(1/\zeta-\zeta)/\sqrt m$. Dividing by the free mass and factoring out
$1+\delta_+/z$ proves (1). The arithmetic term has size $O(m^{-1/2})$
even without cancellation.

## 3. The arithmetic bottleneck

Let $Q_j$ run through the convergent denominators of $p$, dropping the
initial duplicate 1, and define the finite increasing envelope

$$
\mathcal D_p(N)=1+\sum_{Q_j\le N}
\frac{\sqrt{\min(N,Q_{j+1})}}{Q_j}.
\tag{8}
$$

Then

$$
\mathcal A_m(\zeta)=O\left(\mathcal D_p(m)/m\right),\qquad
\mathcal D_p(m)=o(\sqrt m).
\tag{9}
$$

For (2), use summation by parts on $b_k/\sqrt{k}$ against
$G_\zeta(k/m)/(k/m)$, which is bounded and has uniformly bounded total
variation, including at 0 and 1. For (9), the Denjoy--Koksma inequality
and greedy expansion in continued fraction denominators bound any block
of $L$ terms of a mean-zero periodic function of bounded variation along
the rotation by

$$
C\,\operatorname{Var}(f)\,B(L),\qquad
B(L)=\sum_{Q_j\le L}\frac{\min(L,Q_{j+1})}{Q_j}.
$$

See e.g. [the inequalities (6)--(8) here](https://arxiv.org/html/1705.10550v1).
The same bound holds for any initial phase and either rotation direction.
On a dyadic block $L\le k<2L$, the supremum plus variation of the weight
$k^{-3/2}G_\zeta(k/m)$ is at most $C\min(L/m,1)L^{-3/2}$.
Sum by parts, multiply by $m$ and sum the dyadic bounds:

$$
\sum_{L\le m}\frac{B(L)}{\sqrt L}
+m\sum_{L>m}\frac{B(L)}{L^{3/2}}\le C\mathcal D_p(m)
\quad(L\text{ dyadic}).
$$

This follows by summing the geometric series for each $Q_j$ separately,
splitting at $Q_{j+1}$; $Q_j>m$ contributes at most
$C\sum_{Q_j>m}m Q_j^{-3/2}=O(m^{-1/2})$.
Finally use dominated convergence on $\mathcal D_p(m)/\sqrt m$ with
summable majorant $1/Q_j$.

If $\mu_{\rm irr}(p)<3$, then $Q_{j+1}\ll Q_j^{2-\eta}$ for some
$\eta>0$, so (8) is bounded. For the present slope,
[G. V. Chudnovsky, arXiv:2610.28079, Theorem 11.1](https://arxiv.org/abs/2610.28079)
states $\mu_{\rm irr}(\log 2/\log 3)\le3$. Using that preprint gives
$\mathcal D_p(m)=O_\epsilon(m^\epsilon)$ for each $\epsilon>0$,
**not** a constant. That bound on the exponent alone does not exclude
infinitely many $Q_{j+1}$ of size $Q_j^2$ times a slowly growing factor.
The first 219 terms of $\sum\sqrt{Q_{j+1}}/Q_j$, starting with
$Q_j=1,2,3,8,19,\ldots$, sum numerically to about 4.849; this is not
proof about the tail.

## 4. What the height renewal theorem supplies

Let $V_+(z)=\sum_{j\ge0}\Pr(H_{+,1}+\cdots+H_{+,j}\le z)$, including
the atom at 0. The height distribution is nonarithmetic but discrete.
The ordinary two-term renewal theorem gives

$$
V_+(z)=(z+\delta_+)/\mu_++R(z),\qquad R(z)=o(1).
$$

The shift is the limiting mean excess, not a $1/z$ term. In fact a
nonzero $d/z$ followed by $O(z^{-2})$ would produce a logarithm in
the Laplace transform, impossible since
$1/[v(1-\mathbb E e^{-vH_+})]$ is meromorphic at 0 for bounded $H_+$.
Boundedness does not imply a strong nonlattice gap. For instance
$\mathbb E e^{2\pi i Q_j H_+}=\mathbb E e^{-2\pi i Q_j pT_+}\to1$.
For general remainder theory see [Carlsson (1983)](https://doi.org/10.1214/aop/1176993664)
and [Boyer](https://arxiv.org/abs/1506.07625).

For this particular law, a useful bound is

$$
R(z)=O(\mathcal D_p(z^2)/z),\qquad z\ge1 .
\tag{10}
$$

In fact, put $a=1-p$, $B_0=\sqrt{\pi/8}/\sigma$ and

$$
\mathcal L_p(t)=\sum_j\frac{\min(1,Q_{j+1}/t)}{Q_j}.
$$

For every $z>0$ the following derived bound works for either height
convention:

$$
\boxed{
|\mu_+R(z)|\le
\min\left\{a,\ \frac{40aB_0}{z}+86\mathcal L_p(z^2/36)\right\}.
}
\tag{11}
$$

The tail of $\mathcal L_p$ starting at $Q_j$ is at most $4/Q_j$ since
$Q_{j+2}\ge2Q_j$. In particular
$\mathcal L_p(z^2/36)\le 6(\mathcal D_p(z^2)-1)/z+4/z^2$, proving (10).
One can use $\mu_+\ge pa=\sigma^2$ to divide the bound. The constants
are deliberately loose.

**Proof.** Write $r(y)=\mu_+R(y)$ and $M_*(z)=\sup_{y\ge z}|r(y)|$.
By Wald's identity $\mu_+V_+(y)-y$ is the mean overshoot of $S$ across
$y$, so $|r(y)|\le a$ and $r(y)=\mathbb E r(y-X_1)$ for $y\ge a$.
There is also an exact averaging identity for $z\ge a$:

$$
\int_0^a\Pr(H_+>t)r(z-t)\,dt=0.
$$

Indeed the same integral with $V_+$ instead of $r$ is $z$, by
partitioning $[0,z]$ into successive ladder-height renewal intervals.
The integrals of $1,t$ against the tail are $\mu_+,\mu_+\delta_+$.
It suffices to bound differences $r(z)-r(z-t)$ for $0\le t\le a$.

Take $z\ge8$, $N=\lfloor z^2/24\rfloor$, $L=z/4$, and
$f(v)=r(\max(v,L))$. Stop the harmonic evolution from any $y\in[z-a,z]$
at the first $S_i\ge z/2$. Even at that time $y-S_i\ge z/2-2a\ge L$.
For $N\le n<2N$, the exponential maximal inequality for increments in
an interval of length 1 bounds the stopping probability by
$\exp(-z^2/(2n))\le e^{-6}$ (apply Hoeffding's lemma to the stopped
exponential). Thus

$$
|r(y)-\mathbb E f(y-S_n)|\le 2e^{-6}M_*(L).
$$

Average this over $N\le n<2N$. To control the rotating fractional part
put $u_n=\{np\}$ and $P_n(j)=\Pr(\operatorname{Bin}(n,p)-\lfloor np\rfloor=j)$.
Use the centered integer mass
$P_n^*(j)=(1-u_n)P_n(j)+u_nP_n(j+1)$.
For the first difference operator $\Delta$, binomial unimodality gives
$\|\Delta P_n\|_1=2\max_jP_n(j)\le2B_0/\sqrt n$ by the free atom bound
in `two-point-bridges.md`, (4). Hence replacing $P_n$ by $P_n^*$ in
$\sum_jP_n(j)f(y-j+u_n)$ costs at most $2aB_0/\sqrt N$.

Centering removes the first difference in time: $P_{n+1}^*-P_n^*$
is a translate of $\Delta^2 P_n$ times $p(1-u_{n+1})$ if the integer
part does not change, or $(1-p)u_{n+1}$ if it increases. This follows
by expanding the two Bernoulli convolutions. Both coefficients are at
most $\sigma^2$. Splitting the binomial into two almost equal parts
and using one first difference on each gives, for $n\ge2$,

$$
\|P_{n+1}^*-P_n^*\|_1
\le\frac{4\sigma^2 B_0^2}{\sqrt{\lfloor n/2\rfloor\lceil n/2\rceil}}
\le\frac{3\pi}{2n}.
$$

The total variation of $f$ on every unit interval is at most $2+a$:
the nondecreasing part $\mu_+V_+$ increases by at most $1+a$ and
the linear part varies by at most 1. Thus $v\mapsto f(y-j+\{v\})$
has circle variation at most 6. The block bound in Section 3 holds with
constant 1: on a denominator block the rotation points are one per
translated grid cell of length $1/Q_j$, by comparison with the convergent;
sum the variations in those cells, then use the greedy decomposition.
Abel summation in $n$ for each $j$, then summation over $j$, bounds
the cost of replacing $u_n$ by a uniform integral over $[0,1]$ by

$$
\frac{6B(N)}{N}
\left(1+\sum_{n=N}^{2N-2}\|P_{n+1}^*-P_n^*\|_1\right)
\le\frac{36B(N)}{N}.
$$

After uniform integration, shifting $y$ by $-t$ transfers a strip of
length $t$ from each cell to its neighbor. Its effect is bounded by
$at\|\Delta P_n^*\|_1\le2aB_0/\sqrt N$.
Taking the two errors and the shift together gives

$$
|r(z)|\le \frac{6aB_0}{\sqrt N}+\frac{72 B(N)}{N}+4e^{-6}M_*(z/4).
$$

Since $N\ge z^2/36$ and $B(N)/N\le\mathcal L_p(N)$, take the supremum
over heights at least $z$ to obtain

$$
M_*(z)\le 36aB_0/z+72\mathcal L_p(z^2/36)+4e^{-6}M_*(z/4).
$$

Now $\mathcal L_p(t/16)\le16\mathcal L_p(t)$, so induction from $0<z<8$
proves (11): $36+16e^{-6}\cdot40<40$ and $72+64e^{-6}\cdot86<86$.
Take left limits for the strict convention.

Thus relative to $V_+(z)/m$ the bracket in (1) has the additional term
$-\mu_+R(z)/(z+\delta_+)$ up to $O(m^{-1})$. Keeping both arithmetic
terms gives a relative $O(m^{-1})$ remainder. Discarding them both is
justified with $O(\mathcal D_p(m)/m)$ by (9)--(10). Section 6 shows that
using the exact renewal prefactor does not remove the obstruction to a
uniform $O(1/m)$ bound on all compact diffusive intervals.

## 5. Computing the constants

For $\varphi(0)=1/\sqrt{2\pi}$, the following are convergent series:

$$
\begin{aligned}
\mu_+ &=
\frac{\sigma}{\sqrt2}\exp\left(\sum_{k\ge1}
 \frac{\Pr(\operatorname{Bin}(k,p)\le\lfloor kp\rfloor)-1/2}{k}\right),\\
\delta_+ &=
\frac{1-2p}{6}-\sigma\varphi(0)\zeta_{\rm Riemann}(1/2)
-\sum_{k\ge1}\left[
\sigma^2\Pr(\operatorname{Bin}(k-1,p)=\lfloor kp\rfloor)
-\frac{\sigma\varphi(0)}{\sqrt k}\right].
\end{aligned}
$$

The first follows from (3) and (5). For the second, differentiate the
ascending Wiener--Hopf log factor in the height variable at zero to get
$\sum e^{-sk}\mathbb E S_k^+/k=\mathbb E[H_+e^{-sT_+}]/(1-\mathbb E e^{-sT_+})$.
The stopped upward martingale gives the right side as
$1/\nu(s)-\delta_++O(\sqrt s)$ for real $s\downarrow0$.
The binomial identity
$\mathbb E S_k^+/k=\sigma^2\Pr(\operatorname{Bin}(k-1,p)=\lfloor kp\rfloor)$
and the constant term of $\sum e^{-sk}/\sqrt k$ give the formula.

Numerically for $\rho=\log 2/\log 3$ these give approximately
$\mu_+=0.28842998$, $\delta_+=0.16828278$, $K=0.34873429$.
Section 8 gives rigorous (slightly wider) enclosures for the last two.
An independent check is the bridge recursion $u_{0,0}=1$,
$u_{m,j}=1_{\{j>mp\}}[(j/m)u_{m-1,j-1}+(1-j/m)u_{m-1,j}]$,
where $u_{m,j}=U(m,j-mp)$ and invalid indices contribute zero.

## 6. When can the arithmetic term be dropped?

Here "clean" means (1) with $\mathcal A_m$ omitted, uniformly on **each**
compact subinterval of $(0,\infty)$ in $\zeta$. Consider either the
shifted prefactor $(z+\delta_+)/(m\mu_+)$ or the exact $V_+(z)/m$.
For either choice the clean estimate is equivalent to (2).

**First, either clean estimate forces $Q_{j+1}=O(Q_j^2)$.**
Suppose along some convergents $P_j/q$ with $q=Q_j$, $Q=Q_{j+1}$,
$D=\sqrt Q/q\to\infty$. Put $s_j=\operatorname{sign}(p-P_j/q)$.
The $q$-periodic sequence $d_k=1/2-\{kP_j/q\}$, using the left limit
at integers when $s_j=-1$, has mean $s_j/(2q)$. Because
$|p-P_j/q|<1/(qQ)$, for $1\le k<Q$,

$$
b_k=d_k-k(p-P_j/q).
$$

Set $m=Q$ and fix a large $T\ge4$. Define

$$
\lambda_T=\frac{4T^2-3}{T^2-3},\qquad
F_T(t)=t^{-3/2}\big[G_{2T}(t)-\lambda_T G_T(t)\big],\qquad
g=1/(\sigma\sqrt{2\pi}).
$$

The choice of $\lambda_T$ cancels the linear terms at zero, so
$F_T=O_T(\sqrt t)$ there, and $F_T$ is integrable with finite variation.
Substituting $v=t/(1-t)$ in the second term of $G_\zeta$ with a lower
cutoff tending to zero gives

$$
\int_0^\infty t^{-3/2}G_\zeta(t)\,dt
=\sqrt{2\pi}(\zeta-1/\zeta),\qquad
I_T:=\int_0^\infty F_T(t)\,dt\sim-2\sqrt{2\pi}\,T.
$$

Consequently

$$
\frac{m}{g}\big[\mathcal A_m(2T)-\lambda_T\mathcal A_m(T)\big]
=\frac{1}{\sqrt Q}\sum_{k\ge1}b_k F_T(k/Q)
=\frac{s_j I_T}{2}D+O(D)+O_T(1/D).
\tag{12}
$$

Crucially, the constant in $O(D)$ is independent of $T$. Indeed,
$0\le G_T,G_{2T}\le1$ and $\lambda_T\le5$. Replacing $b_k$ by $d_k$
for $k<Q$ thus costs at most $6Q\sum_{k<Q}k^{-1/2}/(qQ)\le12D$.
For $k\ge Q$ the weight is $(1-\lambda_T)Q k^{-3/2}$, and both sequences
have sums $O(L/q+q)$ on any block of length $L$, by splitting into
$q$-blocks. Abel summation on dyadic blocks bounds the tail replacement
by $O(D+1/D)$. The centered periodic part of $d_k$ has partial sums
$O(q)$, so its weighted sum costs $O_T(q/\sqrt Q)$. The mean part is
a Riemann sum with error $O_T(1/(q\sqrt Q))$, proving (12).

Rounding $T,2T$ to the nearest compatible standardized endpoints changes
the left side of (12) by $O_T(1)$ because
$\partial_\zeta\mathcal A_m=O_T(m^{-1/2})$ locally there, directly from
the weights. A clean shifted estimate would bound that side by $O_T(1)$.
With the exact renewal prefactor it would instead give
$m\mathcal A_m(\zeta)=m r(z)/(z+\delta_+)+O_T(1)$ at either actual pin.
For sufficiently large fixed $T$ one has $z^2/36\ge Q$. Since $Q\ge q^2$,
$\mathcal L_p(Q)\le 4q/Q+1/q+4/Q$ by splitting at index $j$.
Thus (11) gives $|r(z)|\le C_p/q$, bounding the left side of (12)
by $O_T(1)+O_p(D/T)$. In both cases divide by $D$ and let $j$ tend to
infinity, then take $T$ arbitrarily large. This contradicts the growth
of $|I_T|$.

**Second, assume $Q_{j+1}\le C Q_j^2$.** Then
$\mathcal L_p(t)=O(t^{-1/2})$: for $Q_{j+1}\le t$ sum
$Q_{j+1}/Q_j\le\sqrt{C Q_{j+1}}$ using geometric growth every two
indices, and the rest starts with $Q_j\ge\sqrt{t/C}$. Thus
$B(N)=O(\sqrt N)$ and (11) gives $R(z)=O(1/z)$, so the two prefactors
are interchangeable to relative order $1/m$. Write
$S_b(N)=\sum_{k\le N} b_k/\sqrt k$. Then

$$
\frac{m}{g}\mathcal A_m(\zeta)
=\frac{\zeta^2-3}{2}S_b(m)+O(1).
\tag{13}
$$

To see this, set $f(t)=G_\zeta(t)/t$, $f(0)=(\zeta^2-3)/2$. Subtract
$k^{-1/2}f(0)1_{\{k\le m\}}$ from the weight $k^{-1/2}f(k/m)$.
On dyadic blocks of scale $L\le m$ the difference has supremum plus
variation $O(\sqrt L/m)$; above $m$ the bound is $O(m/L^{3/2})$.
Multiply by the block-sum estimate $O(\sqrt L)$ and sum. Choosing
compatible $\zeta\to2$ in (13) proves necessity of (2). Conversely (2)
implies the clean shifted estimate by Section 3, hence the quadratic
denominator bound just proved and therefore also the clean estimate
with the renewal prefactor.

## 7. An equivalent test involving only convergents

For $P_j/Q_j$ and $s_j$ as above, (2) is equivalent to

$$
\sup_J\left|\sum_{j\le J}s_j\frac{\sqrt{Q_{j+1}}}{Q_j}\right|<\infty.
\tag{14}
$$

The signs alternate. Either condition implies $Q_{j+1}=O(Q_j^2)$:
for (2) use Section 6, and for (14) bound each summand. We can therefore
assume that quadratic bound, in particular $B(L)=O(\sqrt L)$.
Write $b(t)=1/2-\{t\}$, $q=Q_j$, $Q=Q_{j+1}$,
$d=|qp-P_j|=(Q+\xi q)^{-1}$ with $0<\xi<1$, and $M(q)=\lceil q^{3/2}\rceil$.
For $M(q)\le n\le M(Q)$ we claim

$$
\sum_{M(q)\le k<n}\frac{b_k}{\sqrt k}
=\frac1q\int_{M(q)}^n b(s_j d x)\,\frac{dx}{\sqrt x}
+O_p(q^{-1/4}).
\tag{15}
$$

Partition the range into blocks $[u,u+q)$, with a possible final
incomplete block. In a full block freeze the small shift in
$kp=kP_j/q+s_j d k/q$ at $s_j d u/q$. The frozen grid has sawtooth
sum $b(s_j d u)$ by the multiplication identity for fractional parts.
Unfreezing costs at most $qd$ plus one possible crossing of a jump,
which requires $\|d u\|\le qd$ (distance to an integer). The same
estimate compares $b(s_j d u)$ to the block average of $b(s_j d x)$.
After multiplication by $u^{-1/2}$ the smooth errors sum to
$O(qd/\sqrt{M(q)}+d\sqrt{M(Q)})=O(q^{-1/4})$.
For the exceptional blocks, $u$ must be within $q$ of some $l/d$.
For large $q$, $u\ge M(q)>2q$, so $l\ge1$ and $u\asymp l/d$.
There are at most three block starts per $l$, costing at most
$C\sqrt d\sum_{1\le l\le d(M(Q)+q)}l^{-1/2}=O(Q^{-1/4})$.

Replacing the weight in each block by $u^{-1/2}$ costs
$O_p(\sqrt q\,q u^{-3/2})$ by Abel summation with the block bound
(the integral costs no more). Summing this and bounding the last
incomplete block costs $O_p(\sqrt{q/M(q)})=O_p(q^{-1/4})$. This proves (15).

The primitive of the mean-zero periodic $b$ is bounded, and
$c_*=\int_0^\infty b(t)t^{-1/2}\,dt$ is positive: every unit interval
has positive integral by antisymmetry and decreasing weight. Thus the
right side of (15) is bounded uniformly even for incomplete ranges,
since $1/(q\sqrt d)=O(1)$. For the complete range $n=M(Q)$ it equals

$$
s_j c_*\frac{\sqrt Q}{q}+O_p(q^{-1/4}).
$$

Indeed extending the rescaled integral at the lower and upper ends costs
$O(\sqrt{M(q)}/q+1/(q d\sqrt{M(Q)}))=O_p(q^{-1/4})$, and replacing
$1/(q\sqrt d)$ by $\sqrt Q/q$ costs $O(Q^{-1/2})$. The errors are
summable in $j$, proving (14).

**Counterexample to a general shifted-lattice clean theorem.** Choose
the partial quotient $a_{j+1}=Q_j$ on one parity of $j$ and $a_{j+1}=1$
on the other, after any fixed initial segment. Then $Q_{j+1}\le2Q_j^2$,
and the irrationality exponent is 3. In (14) the terms on one parity
have magnitude at least 1, while those on the other are absolutely
summable. Thus the clean estimate fails even though the height renewal
remainder is $O(1/z)$. This is not a counterexample for $\log 2/\log 3$;
it shows exactly why the exponent bound and ordinary height renewal
control alone do not settle that slope.

## 8. A finite enclosure for the overshoot constant

Here only, take $p=\log 2/\log 3$, $c=\sigma/\sqrt{2\pi}$,
$j_k=\lfloor kp\rfloor$ and $w_k=\Pr(\operatorname{Bin}(k-1,p)=j_k)$.
For a convergent denominator $N\ge100$ define

$$
\begin{aligned}
b_N^*&=\sum_{Q_j<N}\left\lfloor\frac{Q_{j+1}-1}{Q_j}\right\rfloor,\\
d_N&=\frac{1-2p}{6}-\sigma^2\sum_{k=1}^N w_k+
c\left(2\sqrt N+\frac{1}{3\sqrt N}\right).
\end{aligned}
$$

Then

$$
|\delta_+-d_N|\le
\frac{c}{N^{3/2}}\left(7+\frac{b_N^*+2}{4\sigma^2}\right).
\tag{16}
$$

For the proof put $t=\{kp\}$ and $B_2(t)=t^2-t+1/6$. For $k\ge100$,

$$
\frac{\sigma^2\sqrt k}{c}w_k
=1+\frac1k\left(\frac1{12}-\frac{B_2(t)}{2\sigma^2}\right)+e_k,
\qquad |e_k|\le 10/k^2 .
$$

Indeed $w_k=(1+t/(k(1-p)))\Pr(\operatorname{Bin}(k,p)=j_k)$.
Writing $x=j_k/k$ and $D(x\Vert p)$ for Bernoulli relative entropy,
the logarithm of the left side by Stirling is

$$
-kD(x\Vert p)+\frac12\log\frac{1+t/(k(1-p))}{1-t/(kp)}
+\frac{1-1/x-1/(1-x)}{12k}+\epsilon_k,\quad
|\epsilon_k|\le\frac{1+x^{-3}+(1-x)^{-3}}{360k^3}.
$$

On $0.62\le x\le p<0.64$ the errors after the quadratic entropy term,
linear logarithms and replacement of $x$ by $p$ in the last fraction
are bounded respectively by $2/k^2,3/k^2,1/k^2$ by Taylor's theorem.
This gives a log error at most $7/k^2$; the first coefficient has
absolute value below $1/2$, so exponentiation gives the stated bound.

The periodic $B_2$ has mean zero and variation $1/2$. The sum from
$N+1$ to $M$ of $B_2(\{kp\})$ is bounded in absolute value by
$((M-N)/N+b_N^*)/2$: split off blocks of length $N$, then decompose
the remainder greedily. Thus the tail weighted by $k^{-3/2}$ has
absolute value at most $(2+b_N^*)/(2 N^{3/2})$ by Abel summation.
For the constant term use
$|\sum_{k>N}k^{-3/2}-2/\sqrt N|\le N^{-3/2}$.
Also $\sum_{k\le N}k^{-1/2}-\zeta_{\rm Riemann}(1/2)$ differs from
$2\sqrt N+1/(2\sqrt N)$ by at most $1/(16N^{3/2})$: the trapezoidal
error on $[N,\infty)$ is bounded by one eighth of the integral of the
second derivative of $x^{-1/2}$. Insert these into Section 5; the
remaining error constant is $20/3+1/12+1/16<7$. This proves (16).

**Numerical enclosure.** With $N=301994$ one has $b_N^*=46$ and

$$
907.73529853037814 < \sum_{k=1}^N w_k < 907.73529853037815,\qquad
0.16828278017588<d_N<0.16828278017589.
$$

To reproduce the interval calculation, use fixed-point scale $10^{35}$
and lower/upper numerators for $p$ of
$63092975357145743709952711434276085$ and one more, respectively.
They follow from 100 terms of $2\operatorname{arctanh}((a-1)/(a+1))$
for $\log a$ with the geometric tail bound. Both give identical floors
through $N$ and identical convergents through that denominator. Start
$w_1=1$ and round each multiplication by the following fraction outward:

$$
\frac{w_{k+1}}{w_k}=
\begin{cases}
kp/j_{k+1}, & j_{k+1}=j_k+1,\\
k(1-p)/(k-j_k), & j_{k+1}=j_k .
\end{cases}
$$

Use rational bounds on $\pi$ (40 terms with the next-term error for
each arctangent in Machin's formula suffice) and integer square-root
rounding. The right side of (16) is below $6.789902\cdot10^{-8}$, giving

$$
\boxed{0.1682827122<\delta_+<0.1682828481,\qquad
0.3487341527<K<0.3487344342.}
$$

## 9. Scope of related local limit theorems

[Denisov--Tarasov--Wachtel, Theorem 1 and Corollary 4](https://arxiv.org/html/2412.09145v2)
give the diffusive expansion for integer-valued increments of maximal
span 1. Taking $r=2$ and absorbing the $m^{-2}$ term gives the requested
relative precision there. [Tarasov on arbitrary endpoints](https://arxiv.org/abs/2610.33612)
keeps the integer assumption. Adding $p$ to the increments creates a
moving barrier $kp$; rescaling both jumps to integers is impossible here.
[The corrected-diffusion result](https://arxiv.org/abs/2602.18120) concerns
a tail, not individual endpoint masses. The [EJP article](https://doi.org/10.1214/25-EJP1467)
is the companion paper on smaller endpoints, not the normal-deviation
paper.

For the Doob chain set $h=V_-$, normalized by $h(0)=1$. Then
$(P^h)^m(0,z)=h(z)q_m(0,z)$. The strictly positive and nonnegative
conventions from 0 agree here. At compatible diffusive pins,

$$
(P^h)^m(0,z)\sim
\frac{\sqrt{2/\pi}}{\sigma\sqrt m}\zeta^2 e^{-\zeta^2/2}.
$$

This follows directly from (1) and $\mu_+\mu_-=\sigma^2/2$, or from
the affine-lattice first-order results of
[Vatutin--Wachtel, Theorem 4](https://arxiv.org/abs/0711.1302)
with the persistence asymptotic, or
[Grama--Xiao, Theorem 3.1](https://arxiv.org/html/2509.14009).
[Bryn-Jones--Doney, Theorem 2.2](https://doi.org/10.1112/S0024610706022964)
is a direct transformed-chain LLT for an aperiodic integer walk. None
of these first-order statements estimates (2). A first correction for
the transformed chain follows by multiplying (1) by the free atom and
the exact $h(z)$, not by applying a Bessel scaling limit.

## 10. Extension to bounded starting heights

For this extension suppose $p$ has finite irrationality exponent, as
holds for $\log 2/\log 3$ by the classical theory of linear forms in
logarithms. Write $V_-$ for the closed descending renewal function
including the initial atom, $h_>(x)=V_-(x-)$ for $x>0$, $h_>(0)=1$.
Set $b(t)=1/2-\{t\}$, and define $\mathcal A_{m,x}$ by replacing
$b_k$ by $b(kp-x)$ in $\mathcal A_m$. Use strict survival at times
$1,\ldots,m$ and condition on the **final height** $x+S_m=z$.
Uniformly for bounded $x\ge0$, $z-x\in\mathbb Z-mp$ and the same
compact diffusive range as in (1),

$$
\boxed{
U_x(m,z)=h_>(x)\frac{z+\delta_+}{m\mu_+}
\left[1-\frac{(K+x/\sigma)\zeta}{\sqrt m}
+\mathcal A_{m,x}(\zeta)+O(m^{-1})\right].
}
\tag{17}
$$

For each fixed $x\in\mathbb Z+p\mathbb Z$, the difference
$\mathcal A_{m,x}-\mathcal A_m$ is $O_x(m^{-1})$. For general $x$ the
phase-uniform bound (9) applies. The extra $x/\sigma$ is from the free
atom in the denominator, not a change to the overshoot constant.

**Proof.** Take $x>0$. Let $A_k^-(du)$ be the killed law of $-S_k$
from zero, including $A_0^-=\delta_0$. Splitting at the unique minimum
and reversing the first part multiplies the transform of Section 2 by

$$
F_x(s,v)=\sum_{k\ge0}e^{-sk}\int_{[0,x)} e^{v(x-u)}A_k^-(du).
$$

Here the spatial transform on the left is for $x+S_m$. The multiplier
is entire in $v$ and uniformly bounded in the strips used in (7) since
$\sum_k A_k^-=dV_-$. Thus evaluate it at $v=\nu(s)$.
Put $P_x(t)=\sum_{u\in(t+\mathbb Z)\cap[0,x)}V_-(u)$ and
$I_x=\int_0^x V_-(u)\,du=\int_{[0,x)}(x-u)\,dV_-(u)$, the mean of $P_x$.
By the unmarked bounded-pin estimate in Sections 1--2 of
`irrational-bridge-ratio.md`, applied to the reversed walk, for some
$0<\alpha<1/2$,

$$
A_k^-([0,x))=g k^{-3/2}P_x(kp)+O(k^{-5/2+\alpha}),\qquad k\ge1.
$$

The error has summable first time moment. Taylor expansion gives

$$
F_x(s,\nu)=h_>(x)+\nu I_x-
g\sum_{k\ge1}k^{-3/2}P_x(kp)(1-e^{-sk})+O(|s|).
$$

Indeed the time perturbation in the coefficient of $\nu$ is $O(\sqrt{|s|})$.
The mean $I_x$ in the sum cancels $\nu I_x$ up to $O(|s|)$ by the same
integral as in (5). Consequently multiplication in (7) and inversion
subtract from the relative correction the sum with weights
$g k^{-3/2}G_\zeta(k/m)$ and values $(P_x(kp)-I_x)/h_>(x)$.
The counting formula for the interval $[u,x)$ gives

$$
P_x(t)-I_x=\int_{[0,x)}[b(t-u)-b(t-x)]\,dV_-(u).
$$

In the first term one may replace $b(kp-u)$ by $b(kp)$ in the weighted
sum at cost $O(1/m)$. Indeed for $u\equiv jp$ modulo 1, the change is
$O((1+j)^\alpha/m)$, and the $j$-th time mass on $[0,x)$ is
$O((1+j)^{-3/2})$. To see the shift estimate, the weight
$W(t)=t^{-3/2}G_\zeta(t/m)$ has derivatives of orders $r=0,1,2$
bounded by $C/(m t^{1/2+r})$ for $t>0$. On dyadic scales up to $2j$
use Abel summation separately near the old and new origins with the
finite-type block bound $O(L^{1/2+\alpha})$ of the ratio note. On
scales $L>2j$ apply it to the difference of weights, of supremum
plus variation $O(j/(mL^{3/2}))$. The dyadic sums give the stated cost.
This argument works for either direction of a fixed shift.

The subtraction therefore changes $b(kp)$ to $b(kp-x)$ in the
arithmetic correction. The leading killed mass acquires the factor
$h_>(x)$. Finally the free mass at $z-x$ divided by the smooth
binomial Edgeworth expression at $z$ is
$1+x\zeta/(\sigma\sqrt m)+O(m^{-1})$. No free atom at the possibly
incompatible displacement $z$ is used. This gives (17).
