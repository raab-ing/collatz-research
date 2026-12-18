# Parity words after a paired rising block

Continues [first descent](first-descent.md#an-effective-count-of-maximal-runs-after-a-long-rise). Write $T(n)=n/2$ on even positive integers and $T(n)=(3n+1)/2$ on odd positive integers.

Fix an odd positive cofactor $u$. Choose $b\ge2$ such that some integer $e\ge2$ has $v_2(3^eu-1)=b$. Put
$x_-=2^{e-1}u-1,\qquad x_+=2^eu-1,\qquad z_e=(3^eu-1)/2^b.$
Then $T^{e+b}(x_+)=z_e=T^{e+b-1}(x_-)$. In fact, by induction along the odd steps, $(2^a u-1)+1$ becomes $2^{a-j}3^ju$ after $j\le a$ shortcut steps. For $a=e$ this gives $3^eu-1$ followed by $b$ halvings. For $a=e-1$, $3^{e-1}u\equiv3\bmod4$, so the crest takes one halving to the odd $W=(3^{e-1}u-1)/2$. The next shortcut gives $(3^e u-1)/4$, followed by $b-2$ halvings. If $b=2$, that next shortcut is already at $z_e$. This is Hercher's half-start merger, now read with a fixed cofactor and variable exponent.

## Exact exponent classes

For fixed $(u,b)$ as above, the eligible exponents are exactly one class modulo $d=2^{b-1}$. They have the same parity, forced by $3^e u\equiv1\bmod4$. If $e\ne f$ have that parity, then
$$v_2(3^eu-3^fu)=2+v_2(e-f).$$
Indeed $v_2(9^h-1)=3+v_2(h)$ for $h>0$: the odd part contributes no extra factor after dividing by $9-1$, and each doubling contributes precisely one because $9^h+1\equiv2\bmod8$. Given one eligible $e$, the equation $3^f u\equiv1+2^b\bmod2^{b+1}$ is therefore equivalent to $f\equiv e\bmod d$. On this class, let $e=e_0+dj$ with $2\le e_0\le d+1$ and $j\ge0$. For distinct $j,k$,
$$v_2(z_{e_0+dj}-z_{e_0+dk})=1+v_2(j-k).$$
Thus $j\bmod 2^{L-1}$ is in bijection with odd residues $z_e\bmod2^L$, for every $L\ge1$. The parity-prefix bijection follows by induction: two starts with the same parity step have their difference multiplied by $1/2$ or $3/2$, so their common prefix has length precisely the binary order of their initial difference. The $2^{L-1}$ odd residues therefore give all length-$L$ words starting with an odd departure.

**Obstruction.** For every such word, exactly one exponent class modulo $2^{b+L-2}$ realizes it after the shared landing, already with $u$ and the post-crest halving count $b$ of the larger mate fixed. By the Chinese remainder theorem the same conclusion holds after additionally specifying any exponent class modulo a fixed odd integer. On the *smaller* mate the first halving run is always exactly one. Along the exponent class, take $e$ arbitrarily large: both $W$ and $z_e/2^L$ eventually exceed $x_+$, while both crests rise and neither descent through normalization falls below $\min(W,z_e)$. After normalization each step loses at most a factor of two. Thus neither trajectory need descend through the entire supplied word, including the word with the most halvings. In particular, a universal restriction on which finite words can follow this normalization cannot settle descent in the one-halving branch.

For a quantitative extremal case, for each $H\ge1$ choose the class with $z_e\equiv2^H-1\bmod2^{H+1}$. The next odd run has **exactly** $H$ steps, and one can choose $2\le e\le 2^{b+H-1}+1$. As $H$ tends to infinity these exponents cannot remain bounded, because each fixed positive $z_e$ has finite $v_2(z_e+1)$. For fixed $(u,b)$ this gives runs with $H\ge\log_2 e-O_b(1)$; the previous effective valuation estimate, applied at suffix position $b$ of the larger mate with initial rise length $e$, gives $H=O_{u,b}(\log(e+2))$. Thus the logarithmic size cannot be improved to $o(\log e)$ uniformly, even with fixed cofactor and a fixed normalization depth.

For sufficiently large eligible $e$, the specific remaining implication for the smaller start is: there exists a finite $s=s(u,e)$ with $T^s(z_e)<2^{e-1}u-1$. Neither finite-word coverage nor the extremal run length gives that implication. A next step is to constrain the parity-count deficit at times of order $e$ for this fixed exponential landing, beyond the logarithmic number of bits that can be sampled in one exponent interval of size comparable to $e$.

## A linear time obstruction to lower-exponent landings

Keep the positive shortcut map $T$ above and fix an odd positive integer $u$. For each $j\ge1$ write $b_j=v_2(3^ju-1)$ and $z_j=(3^ju-1)/2^{b_j}$, allowing the halving depth to vary. Put $\gamma=\log_2 3$ and $\lambda=\gamma-1$. There is an effective constant $K_u$ such that for **every** $1\le f<e$ and $s\ge1$ with $T^s(z_e)=z_f$, if $p$ is the number of odd departures among these $s$ steps, then
$$
p\ \ge\ \frac{\gamma}{\lambda}f-K_u\log(e+2),\qquad
s\ \ge\ \gamma e+\frac{\gamma}{\lambda}f-K_u\log(e+2).
$$
These are necessary conditions for a direct hit on $z_f$. No hypothesis is placed on first descent, distinct states, or the number of maximal runs.

**Affine comparison.** Starting with $A_0=0$, an even step leaves the affine numerator's correction unchanged; an odd step at position $t$ sends it to $3A_t+2^t$. Thus $2^s z_f=3^p z_e+A$, where for the increasing zero-indexed odd positions $t_i$,
$$
A=\sum_{i=0}^{p-1}3^{p-1-i}2^{t_i},
\qquad 3^p-2^p\le A\le2^{s-p}(3^p-2^p).
$$
The bounds follow from $i\le t_i\le s-p+i$ and the geometric sum. Here $p\ge1$ because $z_e$ is odd. Put $k=s+b_e-b_f$ and $q=e-f+p$. Substitution gives
$$
2^k3^fu-3^{e+p}u=D,\qquad D=2^k-3^p+2^{b_e}A .
$$
If $b_e\ge2$, or if $p\ge2$, the lower bound for $A$ gives $2^{b_e}A>3^p$. In the remaining case $b_e=p=1$, $A=1$ since the first input is odd, and the same equality rearranges to $2^k(3^fu-1)=3^{e+1}u-1$, so $k>0$ and $D=2^k-1>0$. In all cases $2^k>3^q$ (hence $k,q>0$). The upper bound for $A$ gives
$$
0<1-\frac{3^q}{2^k}=\frac{D}{2^k3^fu}
 \le\frac{1+2^{b_f}(3/2)^p}{3^fu}.
$$

**Logarithmic losses.** The two distinct positive integer powers give a nonzero form $k\ln2-q\ln3$. [Matveev, Corollary 2.3](https://doi.org/10.1070/IM2000v064n06ABEH000314), for the fixed rational bases 2 and 3, bounds this below by $c(2+\max(k,q))^{-C}$ with effective absolute $c,C>0$. Applying $1-e^{-x}\ge(1-e^{-1})\min(x,1)$ for $x>0$ gives the same type of bound for the relative gap in the display. The shortcut even step halves and the odd step grows by at most two, so $z_f\le2^{2p-s}z_e$. Also $(3^eu-1)/(3^fu-1)\le (3/2)3^{e-f}$, since $3^fu\ge3$. Hence $k\le2p+\gamma(e-f)+1$, and $q\le e+p$. Comparing the two gap bounds gives
$$
\lambda p\ \ge\ \gamma f-b_f-O_u(\log(e+p+2)).
$$
For fixed $u$, the [two-adic logarithm bound used for the first displaced odd](first-descent.md#effective-bounds-on-the-first-displaced-odd-positions), applied to $3^j u-1$, gives $b_j=O_u(\log(j+2))$. If $p\le3e$, this proves the claimed odd count. If $p>3e$, the odd-count bound follows directly from $f<e$ and $\gamma/\lambda<3$ (as $\gamma>3/2$). In both cases $s> \gamma(e-f+p)-b_e+b_f$ gives the claimed shortcut time, since $\gamma(\gamma/\lambda-1)=\gamma/\lambda$.

In particular, for any fixed $\delta>0$, a hit with $f\ge\delta e$ needs linearly many odd departures. Even allowing $f$ arbitrarily small, no direct hit on a lower-exponent landing can supply a descent within $(\gamma-\epsilon)e$ steps after $z_e$ for any fixed $\epsilon>0$ and all sufficiently large $e$ at fixed $u$. This does not bar an earlier visit to some *other* small value, or a meeting with the orbit of a smaller start at a state different from its first odd landing. The surviving implication is to find a descent or a smaller-source meeting for each fixed unresolved start without requiring that exact landing. The next comparison should use both actual parity words of a prospective meeting rather than identify the meeting state with $z_f$.

## High later meetings force both clocks to match

Use the same positive shortcut map $T$. Allow two positive odd cofactors $u,v$ and positive integer exponents $e,f$. Define
$$
b=v_2(3^eu-1),\quad d=v_2(3^fv-1),\quad
x=(3^eu-1)/2^b,\quad y=(3^fv-1)/2^d.
$$
For arbitrary $s,t\ge0$, suppose $T^s(x)=T^t(y)$ and all states on these two finite prefixes, including their entrances and meeting, are at least $H\ge1$. Let $p,r$ be the numbers of odd departures in the respective prefixes. Define
$$
Q=e+p-f-r,\quad K=s+b-t-d,\quad B=2+\max(|Q|,|K|),\qquad
L=1+\ln\max(a,c)
$$
where $a/c=u/v$ in lowest terms. There is an effective absolute constant $C$ such that either
$$
K=0,\qquad 3^{e+p}u=3^{f+r}v,
$$
or $H\le C(1+p+r)B^{CL}$. The discrepancy bound uses the *differences* of the two clocks, not the larger elapsed time inside the power of $B$.

**Proof.** Multiply the actual step factors: an even departure contributes $1/2$, and an odd departure from $w$ contributes $(3/2)(1+1/(3w))$. Thus the first trajectory has
$$
\ln T^s(x)=\ln u+(e+p)\ln3-(s+b)\ln2+E_x,\quad
E_x=\ln(1-1/(3^eu))+\sum_{\substack{0\le i<s\\T^i(x)\ {\rm odd}}}\ln(1+1/(3T^i(x))).
$$
Since $3^eu-1=2^b x\ge2H$, the magnitude of the negative logarithm is at most $1/(2H)$; the nonnegative sum is at most $p/(3H)$. The second trajectory has the analogous bounds with $r$. Equality of the endpoints therefore gives
$$
\left|\ln(a/c)+Q\ln3-K\ln2\right|\le\frac{1+(p+r)/3}{H}.
$$
If the form is nonzero, [Matveev, Corollary 2.3](https://doi.org/10.1070/IM2000v064n06ABEH000314), with rational bases $2,3,a/c$ and logarithmic height $\ln\max(a,c)$ of the last base, gives a lower bound $C_0^{-1}B^{-C_0L}$ for an effective absolute $C_0$. Omit unit bases and zero coefficients; multiplicative dependence among remaining bases does not affect the bound for a nonzero form. This proves the claimed bound on $H$. If the form vanishes, the valuation at $2$ gives $K=0$ because both cofactors are odd, and the remaining equality is exactly the displayed match of odd counts adjusted by the initial exponents and the ternary orders of the cofactors.

**Before either descent.** In a family with $e\ge f\ge2$, the two original odd starts $2^eu-1,2^fv-1$ are both at least $2^f-1$. If neither original orbit has strictly descended by the meeting, take $H=2^f-1$. For any fixed $A>0$, if $s,t\le e^A$ and $\ln\max(u,v)=o(f/\ln(e+2))$ with $\ln(e+2)=o(f)$, then the second alternative is impossible for all sufficiently large $f$. Indeed $b,d=O(e+\ln\max(u,v))$ by the real sizes of $3^eu-1,3^fv-1$, so $\ln B=O_A(\ln(e+2))$ and $\ln(C(1+p+r)B^{CL})=o(f)$. In particular, differing prime-to-three parts of $u$ and $v$ exclude any such pre-descent meeting. When $u=v$, the lower-exponent path must make exactly $e-f$ more odd departures than the higher-exponent path, and $s+b=t+d$. This applies at a later shared point, not only at a first odd landing. The floor cannot be dropped: with $(e,u)=(4,1)$ and $(f,v)=(1,5)$, the normalized starts are $5,7$, and $7$ reaches $5$ via $11,17,26,13,20,10$ despite the different cores.

Grade matching alone does not give a meeting. In the matched case, writing $A_s,A_t$ for the two affine offsets of the [direct-hit comparison](#a-linear-time-obstruction-to-lower-exponent-landings), the equality still to enforce is exactly
$$
2^b A_s-3^p=2^d A_t-3^r.
$$
The next unresolved step is to produce this equality from genuine positive histories for each unresolved fixed start, or to give a smaller-source meeting outside this same-core, high-floor regime. A necessary grade and floor condition proves neither existence nor general descent.


## Candidate density-one pre-descent merger, with verification boundary

A background derivation proposes the following strengthening of the high-meeting criterion. Fix odd \(u>0\), let \(C_j=3^ju-1\), and take any interval of \(N\ge8\) consecutive exponents \(f\). Put \(h=\lfloor\log_2N\rfloor\). For each fixed \(k\ge1\), all but \(O(N\min(1,k/\sqrt h))\) exponents \(f\) are claimed to satisfy
\[
 T^r(C_f)=T^r(C_{f+k})
\]
for some common clock \(r\le h\), with the lower-exponent arm having \(k\) more odd departures. If
\[
 f>(h+k+2)/\log_2(3/2),
\]
every state through clock \(h\) is above both original starts: each is at least \(C_f/2^h\), and this exceeds \(2^{f+k}u-1\). The resulting equality is then a genuine smaller-source merger before either crest has descended.

The proposed estimate transports the affine relation
\[
 C_{f+k}=3^k C_f+(3^k-1)
\]
through a binary level walk whose normalized fixed point is \(-1\). A square-root non-absorption tail \(O(k/\sqrt h)\) is obtained by stopping the grade walk at \(0\) or \(L\asymp\sqrt h\); expected holding time is \(O(kL)\), using \(v_2(3^i-1)\). At grade zero, fusion depends only on \(C_f\bmod2^h\). Since \(3^f\bmod2^h\) has period \(2^{h-2}\) for \(h\ge3\), this converts the Haar bad fraction into an exponent count up to a constant factor. The endpoint sign recurrence from the high-meeting criterion supplies a pointwise necessary halving count.

This is recorded as a **candidate derived lemma**, not a proved Collatz result. The remaining checks are: verify that the cited Petojević–Tamura v1 Lemmas 11.5, 11.8 and Proposition 12.13 apply to this affine relation and conditioning; justify the grade-walk holding-time estimate uniformly in \(k\); and handle partial periods and crest halving depths without silently changing the clock. Even if verified, the exceptional exponents need not be finite, so this only reduces the first-descent problem to exceptional exponents and exact offset equality. The pinned source is [Petojević–Tamura, arXiv:2611.39424v1, §12](https://arxiv.org/html/2611.39424v1), reviewed 2026-12-08.
