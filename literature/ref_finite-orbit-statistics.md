# Quantitative statistics on one positive shortcut orbit

This continues the [entropy height bound](first-descent.md#entropy-loss-in-a-narrow-height-interval-on-one-orbit) and the [fixed-modulus residue law](first-descent.md#joint-mantissa-and-residue-law-at-the-entropy-exponent), using a growing observation clock rather than a density statement over starts.

## A growing modulus at the entropy height floor

Let $T$ on positive integers send even $x$ to $x/2$ and odd $x$ to $(3x+1)/2$. Take one actual distinct-state segment $x_t=T^t(x_0)$ long enough to include times $0,\ldots,N+L-1$, where $M_N=\max_{t<N}x_t$ and $L=\lceil\log_2(M_N+1)\rceil$. Let $\theta=\log_3 2$, $h=H_2(\theta)$ (binary entropy), and $Q_L$ be the empirical distribution of the length-$L$ departure words from times $0,\dots,N-1$. Write $P_L$ for the independent Bernoulli$(\theta)$ law on these words, and $D_L=D(Q_L\|P_L)$ with natural logs. For every integer $m\ge2$ prime to six, put
$$
 \mathcal R_{N,m}=\frac1N\sum_{t=0}^{N-1}\delta_{x_t\bmod m}.
$$
There is an absolute constant $C$ such that
$$
 \|\mathcal R_{N,m}-U_m\|_{\rm TV}\le
 C\left(\frac LN+\sqrt{\frac{\log(2m)\,[D_L+\log(2m)]}{L}}\right),
$$
where $U_m$ is uniform modulo $m$. The constant does not depend on the chosen start or the modulus. Also
$$
 D_L=hL\log 2-\log N+O(L^2/N).
$$
In particular, along any such sequence with $M_N\le C_0 N^{1/h}(\log(2N))^A$ for fixed $A,C_0$, the residue law is asymptotically uniform for every varying modulus $m_N$ prime to six with $\log m_N=o(\sqrt{\log N})$.

**Deterministic entropy budget.** Distinct starts below $2^L$ give distinct $L$-words by the finite parity bijection, so $Q_L$ has entropy $\log N$. For each $0\le r<L$, the sum of centered parity bits at times $r,\ldots,N+r-1$ equals the corresponding difference of log heights divided by $\log3$, minus the logarithmic odd corrections divided by $\log3$. The log heights there are $O(L)$, using the growth bound $T(x)+1\le(3/2)(x+1)$ if one endpoint is beyond time $N-1$. The [distinct-segment reciprocal bound](first-descent.md#short-bridges-between-rising-low-landings-synchronize-their-clocks) makes the whole correction $O(1)$. Summing over $r$ shows the $Q_L$ mean number of ones differs from $\theta L$ by $O(L^2/N)$. The displayed entropy formula follows because the negative log probability of a Bernoulli word is affine in its odd count.

**The auxiliary affine walk has a logarithmic contraction clock.** Let $P=(1-\theta)U_A+\theta U_O$ be its operator on functions with the uniform measure, where $A(r)=r/2$ and $O(r)=(3r+1)/2$ are permutations modulo $m$ and $U_A f=f\circ A$, $U_O f=f\circ O$. The paired Fourier contraction used here is known for this walk: compare [rStation 260 v1](https://rstation.ai/problems/collatz/papers/260/v1) and [paper 262, Proposition 4](https://rstation.ai/problems/collatz/papers/262). For clarity the following argument also gives the exact scale needed in the transfer.

Group independent bits into pairs and condition on the pair weights $K_j\in\{0,1,2\}$. A pair has slope $3^{K_j}/4$; when $K_j=1$ its two equally likely offsets differ by $1/4$. For a nonzero Fourier frequency $k$, the factor from that choice has absolute value $|\cos(\pi u_j/m)|$, with centered residue $u_j=(k/4)\prod_{\ell>j}(3^{K_\ell}/4)\pmod m$. These residues are never zero. If two adjacent residues are both smaller than $m/20$ in absolute value, $4u_{j-1}=3^{K_j}u_j$ holds over the integers, since the difference is a multiple of $m$ of absolute value less than $m$. A consecutive string of more than $2+\log_4 m$ small residues would therefore force a nonzero residue divisible by a power of four exceeding $m$. Every block of $O(\log(2m))$ pairs has a large residue. Reading backwards, the index of the first large residue depends only on weights strictly to its right. Its own weight equals one with probability $2\theta(1-\theta)$, which then saves a fixed factor in the Fourier product. Iterating conditional expectations over blocks bounds the expectation of the product's squared magnitude by $\exp(-c\lfloor t/h_m\rfloor)$ for $t$ pairs and $h_m=O(\log(2m))$. Conditional on the weights, the slopes permute the Fourier characters, multiplying each by its product factor. Parseval and Jensen now give an even stride $s=O(\log(2m))$ for which $\|P^s\|_{2\to2}\le1/2$ on the zero-mean space.

**Transfer with unknown entering residues.** Let $f$ be real, $|f|\le1$ and $U_m(f)=0$. For the random walk sampled every $s$ steps, put $B=P^s$ and let $D_u$ multiply by $e^{uf/2}$. In constants plus their orthogonal complement, the constant block of $D_u B D_u$ is $1+O(u^2)$ (the linear term is the mean of $f$); its two off-diagonal block norms are $O(|u|)$, and the other block has norm at most $1/2+O(|u|)$. The two-by-two matrix of these bounds has norm at most $1+C u^2$ for small fixed $|u|$. Multiplication of the operators between the two endpoint vectors $D_u1$ bounds the stationary $n$-sample moment generating function by $\exp(C n u^2)$. Any starting law costs at most a factor $m$ relative to uniform. Splitting an $L$-step sum by time modulo $s$ and applying Hölder's inequality to those sums gives
$$
 \mathbb E_P \exp\left(t\sum_{j<L}f(r_j)\right)
 \le m\exp(C L s t^2)\qquad(|t|s\le c_0)
$$
for each initial residue. Taking both signs and all $m$ initial residues increases the bound to $2m^2\exp(C L s t^2)$ for the exponential moment of the **maximum absolute sum** $F$.

On the physical orbit, each block sum is bounded by $F$ of its parity word, whatever its actual entering residue. Averaging the $L$ offsets changes the original $N$-time mean by at most $O(L/N)$. The entropy inequality $t\,\mathbb E_{Q_L}F\le D_L+\log\mathbb E_{P_L}e^{tF}$ now gives the stated estimate by optimization in $t$ (when the permitted range would be exceeded the stated bound is trivial). Taking the supremum over bounded $f$ gives total variation. This transfer never assumes the entering residue is independent of the future word.

As a separate implication, block relative entropy and Pinsker give empirical parity-word total variation at length $d\le L$ at most $L/N+\sqrt{D_L/(2\lfloor L/d\rfloor)}$: split into disjoint $d$-blocks, average the marginal entropies by convexity, and compare the shifted empirical histograms. The high-height case $D_L$ of order $L$ is not controlled by either transfer. Nor does modular equilibration under a small entropy deficit force any particular orbit to descend.

## Joint residues with a growing binary window and ternary precision

Keep the distinct positive shortcut segment, $L$, and empirical entropy deficit $D_L$ from the growing-modulus bound. Let $m$ be prime to six (allow $m=1$), and let $1\le d\le L$ be an integer. At time $t$ write $r_t=x_t\bmod m$ and $W_t^{(d)}=(w_t,\ldots,w_{t+d-1})$. Then the empirical joint distribution on $0\le t<N$ obeys
$$
 \left\|\operatorname{Law}_N(r_t,W_t^{(d)})-U_m\otimes P_d\right\|_{\rm TV}
 \le C\left(\frac LN+
 \sqrt{\frac{(\log(2m)+d)(D_L+\log(2m))}{L-d+1}}\right)=:\varepsilon_{N,m,d}.
$$
The same bound with $r_{t+b}$ in place of $r_t$, for any $0\le b\le d$, holds because each fixed word of $b$ branch maps permutes the uniform residue. This statement is about moving dimensions; it is not a proof that a fixed positive orbit reaches every large residue class.

**A bounded test of unknown state and future bits.** Let $g(r,w)$ be bounded in absolute value by one, with expectation zero under $U_m\otimes P_d$ (a general test can be centered and rescaled). Under independent Bernoulli bits, write $\bar g(r)=\mathbb E_{P_d}g(r,w)$ and split the observation at time $j$ into
$$
 \bar g(r_j) + Z_j,\qquad
 Z_j=g(r_j,w_j,\ldots,w_{j+d-1})-\bar g(r_j).
$$
For each residue class of times modulo $d$, the chosen bit windows are disjoint. Conditional on the past before a window, its entering state is known and $Z_j$ has mean zero, with absolute value at most two. Conditional Hoeffding, iterated along that class, gives a moment bound $\exp(C n u^2)$ for a sum of $n$ observations in the class. Hölder across the $d$ classes therefore bounds $\mathbb E\exp(t\sum Z_j)$ by $\exp(C J d t^2)$ for $J$ observation times. The first term is a centered residue test, with the affine-walk moment bound from the previous section and stride $O(\log(2m))$. Cauchy–Schwarz for the exponential moments of the two pieces gives
$$
 \mathbb E\exp\left(t\sum_{j<J}g(r_j,w_j,\ldots,w_{j+d-1})\right)
 \le m\exp(C J(\log(2m)+d)t^2)
$$
for $|t|(\log(2m)+d)$ below an absolute constant, uniformly in the entering residue. Take $J=L-d+1$ and both signs, maximize over $m$ possible initial residues, and transfer through $D(Q_L\|P_L)$ using the entropy moment inequality. Averaging over the $J$ time offsets of the actual segment changes the $N$-time mean by $O(L/N)$. Optimizing the moment parameter and taking the supremum over $g$ proves the claim.

**Recovering both exceptional prime powers.** Let $a,b,c\ge0$ be integers, $b+a=d\ge1$, and consider times $t+b$. The future $a$ bits determine $x_{t+b}\bmod2^a$ by the standard parity correspondence. Call the law of this binary residue under $P_a$ by $\beta_a$. If the past $b$ bits have at least $c$ odd steps, the affine slope is zero modulo $3^c$ (denominators are powers of two), so their terminal residue modulo $3^c$ is independent of the incoming state. For an infinite independent Bernoulli past, this residue eventually stabilizes as the past window grows: almost surely the window eventually contains at least $c$ odd steps, and every earlier extension then has the same terminal residue. Let $\gamma_c$ denote this law. Neither $\gamma_c$ nor $\beta_a$ is in general uniform. For example $\beta_1(1)=\theta$. Modulo three an odd step sends every input to 2 and any subsequent even step swaps 1 and 2, so $\gamma_1(0)=0$, $\gamma_1(1)=(1-\theta)/(2-\theta)$ and $\gamma_1(2)=1/(2-\theta)$.

The probability of a deficient past window in the Bernoulli comparison is $\Pr\{\operatorname{Bin}(b,\theta)<c\}$. Attach any fixed ternary value on deficiency, and apply the joint law to the map from $(r_t,W_t^{(d)})$ to the intermediate residue and the two prime powers. In the comparison measure the intermediate $m$-residue is uniform conditionally on the whole word, and the binary future and ternary past are independent. The deficiency error under the actual empirical law is at most the Bernoulli deficiency probability plus $\varepsilon_{N,m,d}$. Under the comparison law it costs at most that probability again to replace the finite-past ternary value with $\gamma_c$. Finally shift $t+b$ back to the original averaging sites at cost $O(b/N)$. Hence the empirical triple is within
$$
 2\varepsilon_{N,m,d}+2\Pr\{\operatorname{Bin}(b,\theta)<c\}+O(b/N)
$$
of $U_m\otimes\beta_a\otimes\gamma_c$ in total variation. Chinese remaindering also gives this assertion on the single modulus $m2^a3^c$. For example, with fixed $m$ and $D_L=O(\log\log N)$, one may take $a+c=o(\log N/\log\log N)$ and choose $b\ge (1+\eta)c/\theta+\omega(1)$ for fixed $\eta>0$, still with $d=o(\log N/\log\log N)$. When $m$ also grows, the displayed error gives the tradeoff rather than an independent uniform claim for every scale.

These laws describe what a near-entropy-height orbit would have to sample, including correlations between an incoming ternary address and the next parity decisions. They do not ensure the near-entropy height bound, or exhibit a residue event that forces descent of an individual orbit.

## Relative frequencies for rare residue and parity events

Keep the positive shortcut map, distinct segment, $N$, $L$, and word entropy deficit $D_L$ of the growing-modulus result. Let $m$ be prime to six (including $m=1$), $d\ge0$, and let $E$ be any subset of $(\mathbb Z/m\mathbb Z)\times\{0,1\}^d$. Its comparison mass is $a=(U_m\otimes P_d)(E)$, with the empty word allowed. Let $\widehat a$ be its actual frequency among $0\le t<N$, testing $x_t\bmod m$ and the next $d$ parity bits. There is a stride $s=O(\log(2m))$, depending only on $m$ and the bias, such that with $k=\lfloor L/(s+d)\rfloor\ge1$,
$$
 |\widehat a-a|\ \le\
 C\left[\frac LN+
 \sqrt{\frac{a\,(D_L+\log(2m))}{k}}+
 \frac{D_L+\log(2m)}{k}\right].
$$
In particular this gives **relative** frequency when the comparison mass is too small for the earlier total-variation estimate to locate even one hit. The probability law used here is auxiliary; neither the orbit nor its entering residue is assumed random.

**An observation can alter the transition.** Let $P$ be the Bernoulli affine operator modulo $m$ and choose $s$ so $Q=P^s$ has norm at most $1/2$ on mean-zero functions; for $m=1$ take $s=1$. Under the $d$ independent bits $w$, write $\Phi_w(r)$ for the final residue from $r$. For real $u$ put
$$
 R_u f(r)=\mathbb E_w\big[e^{u1_E(r,w)}f(\Phi_w(r))\big].
$$
Then $R_u=R_0+(e^u-1)R_E$, where $R_0=P^d$ and $R_E$ uses just the indicator weight. On the uniform $L^2$ space, $R_E$ has norm at most one by Jensen: a uniform entrance remains uniform at the exit without the indicator. Moreover $\|R_E1\|_2$ and $\|R_E^*1\|_2$ are both at most $\sqrt a$. They are the conditional probabilities of $E$ given entrance and exit, respectively, and their means are both $a$.

On constants plus their orthogonal complement, the operator $Q R_u$ therefore has constant block $1+a(e^u-1)$, off-diagonal block norms $O(|u|\sqrt a)$, and mean-zero block norm at most $1/2+O(|u|)$. For small fixed $|u|$ the two-by-two matrix of these bounds has norm at most $1+a(e^u-1)+Cau^2$: the diagonal blocks have a gap bounded below, and the shift of the larger eigenvalue is bounded by the square of the off-diagonal entry divided by that gap. Hence $\|Q R_u\|\le\exp(au+C'au^2)$. This proof uses the actual dependence of the event on the same bits that update the residue.

**Transfer rare counts.** In the iid comparison, for an initial residue $r$ let $Z_r$ count the events observed after the $s$ waiting steps in each of $k$ consecutive blocks of length $s+d$. The operator bound gives $\mathbb E e^{u(Z_r-ka)}\le\sqrt m\,e^{C k a u^2}$ for either sign of $u$; the factor $\sqrt m$ is the $L^2$ norm of the point-mass density. The exponential moment of $\max_r|Z_r-ka|$ is at most $2m^{3/2} e^{Cka u^2}$. Apply the entropy moment inequality to this maximum and the actual $L$-word law. For each selected clock offset, shifting the $N$-time empirical count changes its mean by at most $O(L/N)$, so the maximum bounds $k|\widehat a-a|$ up to $O(kL/N)$. Optimizing $u$ up to its small fixed cutoff proves the displayed bound. The empty word and a singleton residue require no separate mixing hypothesis.

**Two consequences and their limit.** Under $M_N\le C_0N^{1/h}(\log(2N))^A$ the result gives $\widehat a/a\to1$ whenever $(D_L+\log(2m))/(a k)\to0$ and $L/N=o(a)$. For a singleton residue with $d=0$, this holds uniformly for every residue and all coprime moduli $m\le \log N/(\log\log N)^{2+\epsilon}$, for any fixed $\epsilon>0$. For any *fixed* event of positive comparison mass there is also a height penalty for complete avoidance: a family of avoiding distinct segments with maximum first-prefix height $M_N\le X$ satisfies $N\ll_E X^{h-\eta_E}$ for some $\eta_E>0$. In fact avoidance and the relative bound force $D_L\ge c_E L-O_E(1)$ once $L/N$ is small; inserting the entropy identity gives the claimed power saving (if $N<X^{h/2}$ it is already trivial). These statements give visits, not a descent below a fixed original start. In particular a subsequent halving pattern can begin at a large excursion, and nothing proved here forces the near-entropy height premise.

## Staying above a floor suppresses occupation just above it

**Proved.** Let $x_{t+1}=T(x_t)$ for the positive shortcut map ($T(x)=x/2$ for even $x$, $(3x+1)/2$ for odd $x$). Use $N,M_N,L,D_L$ as above, and assume $x_0,\ldots,x_{N+L-1}$ are distinct. For every real $B\ge1$ and $d\ge0$, suppose all these states are at least $B$. Set $a=N^{-1}\#\{0\le t<N:x_t\le Be^d\}$. There are absolute constants $C_0,C_1$ such that, if $b=\lceil C_0(d+1)^2\rceil\le L/2$, then
\[
a\le C_1\left[\frac{b(D_L+\ln(2L))}{L}
+\frac{b\ln(2(N+L))}{N}+\frac{L}{N}\right].
\]
In particular, when $D_L=O(\ln L)$ and $L\asymp\ln N$, the proportion within log distance $o(\sqrt{L/\ln L})$ of an avoided lower floor tends to zero. If $B=x_0$, a positive proportion at these heights would therefore contradict absence of descent. This is a bound on occupation, not a guarantee that a fixed positive fraction gets near $x_0$.

**Proof.** Sample an anchor $i$ uniformly from $[0,N)$ with its actual $L$ parity bits. Attach the label $\lfloor\ln x_i\rfloor$, which takes $O(L)$ values. The relative entropy of (label, bits) against the empirical label marginal times $P_L=\mathrm{Bernoulli}(\theta)^{\otimes L}$, $\theta=\log_3 2$, is at most $D_L+O(\ln(2L))$ (the extra term is mutual information, bounded by label entropy). Split the word into $k=\lfloor L/b\rfloor$ full successive blocks, discarding the incomplete tail. In a sampled full block, include the label, block index $j$, and the actual preceding prefix as context. Let $Q$ sample that context and the actual block, and let $R$ sample the same context but append fresh $P_b$ bits. The chain rule, then averaging over the uniformly chosen block index $0\le j<k$, gives
\[
D(Q\Vert R)\le (D_L+O(\ln(2L)))/k .
\]

Start a real copy at $e^{\lfloor\ln x_i\rfloor}$ and apply the affine branches of the observed prefix to get $y$. Both affine branches have positive slope and nonnegative constant, so the true entering value $x=x_{i+jb}$ satisfies $y\le x<ey$. For the sampled new block with $K$ ones put $z=\ln y+K\ln3-b\ln2$, and let $E=\{z<\ln B-2\}$. Under $R$, whenever $y\le Be^d$, the event $K\ln3-b\ln2<-d-2$ implies $E$. This centered binomial inequality has probability bounded below by an absolute $c>0$ for $b=\lceil C_0(d+1)^2\rceil$: choose $C_0$ so the threshold is at most one standard deviation in magnitude and $b$ is above the fixed cutoff for the binomial central limit theorem. Every actual start $x\le Be^d$ qualifies. Each sampled block entrance differs from the anchor by a fixed shift at most $L$ for each $j$, so $R(E)\ge c(a-O(L/N))$.

Under $Q$, the exact log endpoint is $z+\ln(x/y)+\sum_{\ell=0}^{b-1} w_{i+jb+\ell}\ln(1+1/(3x_{i+jb+\ell}))$. Since the actual endpoint is at least $B$ and $\ln(x/y)<1$, event $E$ requires the sum to exceed 1. The sum of the corrections over the whole segment is at most $(1/3)\sum_{h=1}^{N+L}1/h$, since the positive states are distinct. For each fixed block index a correction appears in at most $b$ choices of anchor. Consequently $Q(E)\ll b\ln(2(N+L))/N$. The entropy variational inequality with test $-(\ln2)1_E$ gives $D(Q\Vert R)\ge -(\ln2)Q(E)-\ln(1-R(E)/2)\ge R(E)/2-(\ln2)Q(E)$. Combining the upper and lower bounds proves the claim.

**First unproved implication.** A contradiction requires some scale with actual near-floor mass exceeding this entropy bound, or a different certificate covering segments that leave the entire floor band sparsely. An escaping orbit need not return anywhere near a fixed floor, and the proved upper bound on occupancy cannot supply the missing lower bound. A candidate next step is a moving floor at a tail minimum, where late visits can be compared with the relative position of that minimum rather than with the original start.

## Actual height intervals retain the coprime residue law

This section adapts the height-label and colored-boundary argument from the December 8, 01:25 UTC companion review for Collatz dot 5. The comparison walk uses Cassian Mahler's auxiliary fixed-weight Fourier estimate.

**Proved.** Use the positive shortcut map and the distinct-segment hypotheses defining $N,L,D_L$ above. Let $I$ be any interval of real log heights, $a=N^{-1}\#\{t<N:\ln x_t\in I\}$, and let $m\ge2$ be prime to six. For any integer $1\le b\le L/2$, put
\[
 \tau=\frac{b}{L}(D_L+\ln(2m)+\ln(2L)),\quad
 \xi=(b+1)\exp[-c b/\ln(2m)],\quad
 \rho=\frac{L+b\ln(2(N+L))}{N},
\]
with absolute $c>0$. Along any family of these segments, if
$b^{-1/2}+m(\tau+\xi+\rho)=o(a)$, then uniformly over $r\bmod m$ and all such intervals, the fraction of first-$N$ dates in $I$ and residue $r$ equals $(1+o(1))a/m$. No regularity of the interval endpoints or independence of the entering height and residue is assumed.

**Proof.** Fix $\delta=\ln(3)/100$. For the empirical $L$-word beginning at a uniformly sampled anchor, add the initial residue and the label $\lfloor\ln x_i/\delta\rfloor$. Their joint entropy is at most $\ln m+O(\ln(2L))$. Split the word into full consecutive $b$-blocks. As in the floor bound, the chain rule gives $D(Q\Vert R)\ll\tau$ for a uniformly selected block with actual context (label, residue, block index, prior bits), with $Q$ retaining the observed block and $R$ taking independent Bernoulli$(\theta)$ bits. The context determines the entering residue exactly and an entering real approximation $y$ with $0\le\ln(x/y)<\delta$, by positivity of the affine branches. For block odd count $K$, the proxy log height is $z=\ln y+K\ln3-b\ln2$. On actual blocks the exact endpoint differs from this by at most $2\delta$ except on a fraction $O(b\ln(2(N+L))/N)$: use the harmonic upper bound on the total additive log correction and count how many times each correction can enter the chosen blocks. Endpoint frequencies differ from first-$N$ frequencies by $O(L/N)$.

At fixed context and fixed $K$ the auxiliary modular endpoint is the affine numerator divided by $2^b$ plus a deterministic residue shift. Mahler's Theorem 2(1) in [rStation 260 v1](https://rstation.ai/problems/collatz/papers/260) bounds each nonzero Fourier coefficient of the numerator weighted by $1_{\{|w|=K\}}$ by $\exp(-c b/\ln(2m))$ up to an absolute factor, since fixed weight is pair-factored. This bound is for the *unnormalized* weighted law and uses independent bits of fixed bias $\theta$, not a lower bound on the probability of the weight. Invert on $\mathbb Z/m\mathbb Z$ and sum over the at most $b+1$ weights giving $z\in J$, then average contexts. For every interval or union of intervals $J$ this gives $|R(z\in J,r)-R(z\in J)/m|\ll\xi$. For the union of the two strips within $2\delta$ of the finite endpoints of $I$, the uncolored auxiliary mass is $O(b^{-1/2})$, since at most one of the spacing-$\ln3$ heights fits each strip at fixed context and the binomial atom bound is uniform.

Binary relative entropy gives $|Q(E)-R(E)|\ll\sqrt{R(E)\tau}+\tau$ for any event $E$ (apply data processing and the binary Bernstein bound). First compare the uncolored interval and its boundary strips, showing $R(z\in I)=a+o(a)$. Then $R(z\in I,r)=a/m+o(a/m)$ and the binary bound transfers the joint frequency to $Q$. Transfer the strips intersected with the tested residue separately: their $R$ mass is $O(b^{-1/2}/m+\xi)=o(a/m)$, hence their $Q$ mass is $o(a/m)$, too. The exceptional corrections and endpoint shifts cost $O(\rho)=o(a/m)$. This proves the claim for arbitrary quantile endpoints.

For $L\asymp\ln N$ and $D_L=O(\ln L)$, take $b$ of order a sufficiently large constant times $\ln(2m)\ln(2L)$. This gives every residue in each fixed positive-mass log-height quantile interval when $m\ln(2m)(\ln(2L))^2=o(L)$. It does not guarantee any visit in a prescribed band just above a tail minimum.

## Windows close to a tail minimum cannot stay narrow

**Proved.** On the same distinct positive shortcut segment, let $A_{\ell,d}$ be the fraction of the first $N$ times $t$ for which
$\max_{0\le j\le\ell}\ln x_{t+j}-\min_{0\le j\le\ell}\ln x_{t+j}\le d$.
For every $d\ge0$ and $1\le\ell\le L$,
\[
 A_{\ell,d}\ll
 \frac{(d+1)^2 D_L}{L}+
 \exp\!\left(-\frac{c\ell}{(d+1)^2}\right)
 +\frac{L+\ell\ln(2(N+L))}{N}.
\]
Unlike a bound for one fixed height band, this allows a new band at every time and costs no starting-height label.

**Proof.** Let $S_j=K_j\ln3-j\ln2$ be the centered coefficient walk of an $\ell$-word. The exact physical log increment is $S_j$ plus its cumulative nonnegative odd correction. If the total correction is at most $1$, physical confinement of width $d$ implies $\max S_j-\min S_j\le d+1$. The fraction with larger correction is $O(\ell\ln(2(N+L))/N)$ by the distinct-segment harmonic bound. Under $P_\ell$, let $p$ be the probability of the coefficient range event. Divide the walk into runs of $s=\lceil C(d+1)^2\rceil$ steps; on that event each full run has endpoint displacement at most $d+1$ in absolute value. Choose the absolute $C$ large enough that the binomial central limit theorem bounds each such probability by a fixed number below one, uniformly in $d$. Full runs use disjoint independent bits. Therefore $p\le C'\exp(-c'\ell/(d+1)^2)$.

In the $L$-word split into $k=\lfloor L/\ell\rfloor$ full $\ell$-blocks. The mean marginal word law of a uniformly selected block has relative entropy at most $D_L/k$, by the chain rule and convexity. Its confinement probability $q$ differs from the first-$N$ coefficient confinement probability by $O(L/N)$, since the source dates for each block shift by at most $L$. Use the entropy variational inequality with $\lambda$ times the indicator of coefficient confinement, where $\lambda=c'\ell/(2(d+1)^2)$. Then $\lambda q\le D_L/k+\ln(1+p(e^\lambda-1))\le D_L/k+C'e^{-\lambda}$; for $\lambda<1$ use $q\le1$ instead. Since $k\ell\ge L/2$, the stated result follows.

For a hypothetical infinite nonrepeating orbit, a **tail minimum** is a time whose state is strictly less than every later state. Every suffix attains its minimum at a unique time because these are distinct positive integers; its minimum is at a tail-minimum time. At any such time, the window range is exactly the maximum log rise above its entering state. Hence the bound also limits the fraction of dates which are tail minima *and* stay within rise $d$ for $\ell$ steps. At near-entropy height it excludes confinement of width $o(\sqrt{L/\ln L})$ for all but a vanishing fraction of length-$L$ windows. The first missing implication is a lower bound on the number of mildly rising windows based at actual tail minima (or a contradiction for the remaining wide windows). Taking a minimum of every suffix only selects distinct record dates and does not supply such a lower bound. A moving floor alone therefore does not close the first-descent argument.
