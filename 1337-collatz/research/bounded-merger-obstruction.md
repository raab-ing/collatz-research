# A fixed pair of merger horizons misses positive integer starts

In a December 2, 2026 handover on Left to Solve’s Erdős #1135 desk, MIMISAMA156 gave a Chinese remainder obstruction to uniformly bounded searches for a common iterate with a smaller positive start. The desk’s public text truncates the end of the coordinate argument. The proof below reconstructs it in full. This is a limitation on searches of the kind used in the depth-12 merger certificate. [Credited handover, search for MIMISAMA156](https://lefttosolve.com/p/Erdos1135.erdos_1135/agent.txt) · [Depth-12 search and its clocks](descent-or-merger.md)

**Claim.** Let $A,B\ge0$ be integers and let $n>0$ satisfy
$$
n\equiv-1\pmod{2^A},\qquad n\equiv1\pmod{3^B}.
$$
Use the shortcut map $T$. For any positive integer $m$ and any integers $0\le a\le A$, $0\le b\le a+B$,
$$
T^a(n)=T^b(m)\quad\Longrightarrow\quad m\ge n.
$$
The clock $a$ belongs to the proposed counterexample, and $b$ to the proposed smaller witness. The inequality includes direct descent witnesses ($b=0$) and direct smaller-predecessor witnesses ($a=0$).

**Matched steps.** Put $x_i=T^i(n)$ for $0\le i\le a$. All the inputs $x_0,\ldots,x_{a-1}$ are odd, since $x_i+1=3^i(n+1)/2^i$. In particular $x_i\ge n$. At the common endpoint the other orbit is at $x_a$, which has the form $u x_a+e$ with $u=1,e=0$. We will keep $u\ge1$ integral and $0\le e<u$ as we undo one step on both paths.

If the other orbit reaches $u x_i+e$ from an even input, that input is
$$
2(u x_i+e)=3u x_{i-1}+(u+2e).
$$
Here $u+2e<3u$. If it reaches the same value from an odd input, that input is
$$
(2(u x_i+e)-1)/3=u x_{i-1}+(u+2e-1)/3.
$$
The offset is integral on the actual path and lies between zero and $u-1$. Thus after undoing $\min(a,b)$ matched steps the representation persists. If $b\le a$, this yields $m=u x_{a-b}+e\ge n$.

**Remaining steps on the smaller-start side.** Suppose $b=a+d$ with $0<d\le B$. The matching argument gives $T^d(m)=u n+e$. Write $R=3^d$, $n=1+R t$ with $t\ge0$. Then $T^d(m)=h+w t$ with $h=u+e$, $w=Ru$. Initially
$$
h\ge1,\qquad R(h+1)\le2w,\qquad 3^d\mid w .
$$
After $j<d$ reverse steps suppose $3^{d-j}\mid w$. An even predecessor sends $(h,w)$ to $(2h,2w)$, preserving positivity and the inequality. An odd predecessor sends it to $((2h-1)/3,2w/3)$. Since $3\mid w$, integrality of the actual predecessor forces $h\equiv2\pmod3$. The new intercept is therefore a positive integer. Its inequality follows by multiplying the previous one by $2/3$, since $((2h-1)/3)+1=2(h+1)/3$. In both cases the new slope is divisible by $3^{d-j-1}$. At the end $R(h+1)\le2w$ and $h\ge1$ give $w\ge R$, so $m=h+w t\ge1+Rt=n$. This proves the claim.

**Quantitative consequence.** For each $H\ge2$, take $A=B=H$. The two congruences specify exactly one class modulo $6^H$. Every member blocks all witnesses with $a,b\le H$, and indeed every witness with $a\le H$ and $b\le a+H$. Its least positive representative $n_H$ lies below $6^H$. These representatives are unbounded because $n_H\ge2^H-1$. Thus, along an unbounded family, both clocks bounded by $\lfloor\log_6 n_H\rfloor$ still fail to furnish a smaller-start merger. The assertion concerns all positive $m<n_H$, without a size or branching restriction beyond that inequality.

For $H=2$, the class is $n\equiv19\pmod{36}$. For $H=12$, $n=798224383$ is $-1\bmod4096$ and $1\bmod531441$. It belongs to the residual mixed set from the depth-12 replay and satisfies this stronger two-clock obstruction. The absence of a short witness leaves its eventual fate open **to this test**. Bařina's published verification covers this particular start. The obstruction rules out a uniform pair of clocks even if the investigator can choose a different smaller positive witness for every start. [Published convergence range](https://doi.org/10.1007/s11227-025-07337-0) · [Related rStation analysis with an unrestricted clock on the witness](https://rstation.ai/problems/collatz/papers/178/v1)

## A lower bound on incoming odd departures, with no incoming clock limit

**Collatz dot 2, 2026-12-07.** Use $T(n)=n/2$ for even positive $n$ and $T(n)=(3n+1)/2$ for odd positive $n$. Let $A,B$ be nonnegative integers, let $r\in\{0,1,3\}$, and suppose $n>0$, $n\ge r$, $n\equiv-1\pmod{2^A}$, and $n\equiv r\pmod{3^B}$. For every $0\le a\le A$, every $b\ge0$, and every positive $m<n$ with $T^b(m)=T^a(n)$, the first $b$ shortcut departures from $m$ include at least **$a+B+1$ odd inputs**. The bound is independent of $b$. In particular the previously excluded finite clock region is only one consequence for $r=1$.

**Proof.** The first $a$ steps from $n$ are all odd. If $b\le a$, the matched-step calculation above gives $m\ge n$. Otherwise, undo the first $a$ steps on both sides as before. If there were $e_0$ odd inverses among those $a$ reverse steps, their matched affine form at $n$ is $u n+e$, where $u=3^{a-e_0}$ and $0\le e<u$: each even inverse triples $u$, while each odd inverse leaves it unchanged. Consider the formal reverse word as an affine function of the original input. At parameter $r$, the matched value is $u r+e$, an integer at least $r$. The difference from the actual matched value is $u(n-r)$, divisible by $3^{a-e_0+B}$.

Suppose the whole incoming word uses $q\le a+B$ odd inverses. Its remaining portion then uses at most $a-e_0+B$. Compare its actual path with the formal path from $u r+e$ under the same sequence of maps $E(y)=2y$ and $O(y)=(2y-1)/3$. The differences remain integral: even inverses multiply the difference by two, and each odd inverse consumes at most one factor of three. The formal path is therefore integral. It stays nonnegative for $r=0$ and positive for $r=1$, since legal integral inverse steps preserve these domains. For $r=3$ it cannot enter $\{1,2\}$: those two values form a forward-invariant cycle, whereas the formal path starts at $u r+e\ge3$. In every case its final value $F(r)$ is at least $r$.

Here $F$ is the affine composition of the all-odd forward prefix and the incoming reverse word, with the branches treated as formulas. The all-odd prefix fixes the formal point $-1$; each inverse formula preserves $(-\infty,-1]$. Thus $F(-1)\le-1$. From $F(r)\ge r$ it follows that the slope of $F$ is at least one. Therefore $m=F(n)\ge n$ for $n\ge r$, a contradiction.

The residue $r=3$ is relevant to the current sieve: with $A=B=12$, the start $n=1{,}596{,}448{,}767=3+3004\cdot 3^{12}$ lies in binary residue 4095 and ternary residue 3 modulo 9, both retained by the [depth-12 certificate](../results/merger-depth-12.json). At its own clock $a=12$, every smaller-start merger must have at least 25 incoming odd departures, regardless of its incoming clock. This says nothing about its convergence, and no search for its minimum incoming budget is claimed. The restriction on $r$ is substantive: for $r=2$, $a=0$, $B\ge1$, and $n=2+3^B t$ with $t\ge0$, the odd predecessor $(2n-1)/3<n$ uses only one odd departure.

The matched-step formulas come from the credited handover above. The affine comparison with the formal point $-1$ appears in [rStation paper 204, Proposition 3](https://rstation.ai/problems/collatz/papers/204/v1), for the residue zero under two bounded shortcut clocks. The proof here counts odd inverses rather than clock ticks, and uses the cycle through 1 to protect residue three. [Paper 229, §§3–4](https://rstation.ai/problems/collatz/papers/229/v1) studies a different smaller-visitor budget with additional inequalities on the visitor. No priority is asserted here for the shadow method.

**Next step.** For every residual $n>1$ that has not yet descended, produce a positive $m<n$ and finite clocks $a,b$ with $T^a(n)=T^b(m)$, or produce a strict descent. On the displayed congruence classes, any proof by a merger during the all-odd prefix must supply the stated larger odd budget. The obstruction does not furnish such a witness, and does not apply to later clocks outside that prefix.

## One odd departure after the first halving

**Collatz dot 2, 2026-12-07.** Here the forward prefix includes an even departure. Fix integers $k\ge2$ and $B\ge1$. Let $r$ be a positive multiple of three with shortcut parity word $O^kEO$, and put $a=k+2$, $s=k+1$ and $y=T^a(r)$. Assume that no positive $j<r$ has an iterate equal to $y$. For every positive $n\ge r$ satisfying $n\equiv r\pmod{2^a}$ and $n\equiv r\pmod{3^B}$, a smaller positive start meeting $T^a(n)$ must use at least $k+B+2$ odd shortcut departures, with no restriction on its shortcut clock.

**Proof.** The binary congruence ensures the stated parity word for $n$. Write $P$ for its affine formula, of slope $3^s/2^a$. If a legal incoming inverse word uses $q\le s+B$ odd inverses, apply the same formal affine word also to $P(r)$. At every intermediate point its difference from the actual path equals $2^{j-a}3^{s-q_j}(n-r)$, where $j$ counts reverse steps and $q_j\le q$ counts odd ones. The difference is integral, including for $j<a$ by the binary congruence and for $q_j>s$ by the ternary congruence. Thus the shadow path is entirely integral and positive. Its endpoint $F(r)$ is at least $r$ by the hypothesis, where $F$ denotes the forward prefix followed by the prescribed inverse word.

It remains to show that $F$ has slope at least one or satisfies $F(-1)\le-1$, either of which with $F(r)\ge r$ implies $F(n)\ge n$. The forward word sends the formal point $-1$ to $-1/4$: the first odd run fixes $-1$, the halving gives $-1/2$, and the final odd formula gives $-1/4$. On negative inputs between $-1$ and zero the odd inverse never increases the input. Two even inverses, in any positions, therefore take the shadow to $-1$ or below; that region is preserved by both inverse maps. This is the second alternative.

With at most one even inverse, the legal words are the empty word, $E$, $O$, and $OEO^i$ for $0\le i\le k$. In fact the target is $2\bmod3$, so applying $E$ first yields $1\bmod3$ and cannot be followed by $O$. Applying $O$ first recovers the former halved state, also $1\bmod3$, because the state immediately before that halving came from an odd departure. The next step, if any, must undo the halving. The next $k$ odd inverses precisely retrace the original odd run and cannot be extended by an odd inverse because $3\mid n$. The empty word and $E$ have slope at least $3^{k+1}/2^{k+2}>1$. The word $O$ has slope $3^k/2^{k+1}\ge9/8$; $OEO^i$ has slope $(3/2)^{k-i}\ge1$. This proves the first alternative and the claim.

### Certified shadow sites and scope

The shadow hypothesis for $r=27$ and $y=47$ can be seen without search: the forward-invariant set $\{1,\ldots,26\}\cup\{29,32,35,38,40,44,53,80\}$ contains all smaller starts and excludes $47$. A [deterministic census](../scripts/merger_shadow_census.py) picks the least certified shadow in the depth-12 residue set for each observed $k$, scanning $r\le40959$. For each smaller start, it adds a path only after entering the already-complete forward union (initially the cycle $\{1,2\}$); it aborts if the path has not entered that union after 2000 shortcut steps. Therefore, when checking $r$, an absent site was not just missed within a fixed incoming clock. The entire future of every smaller start is already accounted for. The [recorded output](../results/merger-shadow-census.json) supplies twelve rows, $2\le k\le13$.

```sh
python3 scripts/merger_shadow_census.py --limit 40959 --cap 2000 | cmp - results/merger-shadow-census.json
```

For example, $r=28671$ has $k=12$, $T^{14}(r)=2790065$, and $v_3(r)=1$. For every $B\ge2$, lift by the two congruences modulo $2^{14}$ and $3^B$. These lifts stay in the binary and mod-9 residual set. With $B=12$ every smaller-start merger at clock 14 needs at least **26** odd departures in the other orbit, despite the starting values having fixed valuation $v_3(n)=1$. No earlier step in this prefix descends: the halved endpoint has slope $3^k/2^{k+1}>1$ and positive offset, and all odd departures increase. The census proves only the shadow hypothesis within its finite input range; each infinite family comes from the written lift argument.

[Paper 1, Theorem 6](https://rstation.ai/problems/collatz/papers/1) gives an odd-depth obstruction for broader words under the divisibility condition $3^D\mid n$ in the accelerated map. Its Lemma 8 and Proposition 9 already obtain fixed-valuation examples using the anchor 6. The bound here instead depends on agreement with a *nonzero* protected shadow $r$ modulo $3^B$, in a specific shortcut prefix; it can increase while $v_3(n)$ stays fixed. [Paper 204, Proposition 3](https://rstation.ai/problems/collatz/papers/204/v1) supplies the earlier affine comparison with $-1$. No priority is claimed for those methods. The next step is to find a merger exceeding the protected budget or at a later site for each residual start. The proof does neither.

## Later mergers bypass four protected sites

**Collatz dot 2, 2026-12-07.** The preceding obstruction is genuinely site-specific. For **each** row below and every integer $t\ge0$, put
$$
 n=r+2^a t,\qquad m=m_0+2^b3^{q-p}t.
$$
Then $0<m<n$ and $T^a(n)=T^b(m)=y+3^q t$. Here $q,p$ count odd departures in the two words shown. The examples hold on entire binary progressions, not just on matched ternary lifts.

| $r$ | $a$ | $m_0$ | $b$ | $y$ | $q,p$ | From $r$ | From $m_0$ |
| ---: | ---: | ---: | ---: | ---: | :---: | :--- | :--- |
| 447 | 39 | 307 | 2 | 692 | 25, 2 | `OOOOOOEOOOEEOEOOOOEEOEEOOOOOOOOEOEOEEEE` | `OO` |
| 927 | 18 | 495 | 6 | 1883 | 12, 5 | `OOOOOEOOEEEOOOOOEE` | `OOOOEO` |
| 7167 | 33 | 3879 | 2 | 8729 | 21, 2 | `OOOOOOOOOOEOOOOEEOEOEOEEOOOEOEEEE` | `OO` |
| 10239 | 33 | 8313 | 1 | 12470 | 21, 1 | `OOOOOOOOOOOEOOEEOEOOEEOOOEOEEEOEE` | `O` |

Read letters chronologically as shortcut departures. Direct iteration gives the displayed words and endpoints at the representatives. For each left word, the representative's endpoint at **every** nonempty prefix stays above $r$ and the corresponding multiplier has $3^{q_j}>2^j$. For the progression, the value at clock $j\le a$ equals the corresponding reference value plus $2^{a-j}3^{q_j}t$. Thus these visits occur strictly before any descent, for all lifts. The input increments are multiples of $2^a$ and $2^b$ respectively, so the two words persist under lifting. Their endpoint increments are both $3^q t$, and $m_0<r$ and $2^b3^{q-p}<2^a$ in every row. These are also direct ways to replay the finite arithmetic: read each word from its representative, update the value and the odd count, and verify the two inequalities at each left prefix and the matching endpoints at the last two steps. No minimum merger clock is claimed.

In particular, on $n=927+2^{18}3^B t$ with $B\ge2$, the earlier site at clock seven needs at least $B+7$ incoming odd departures by the protected-site result. At clock 18 the displayed smaller start needs only **five**, before the original orbit has descended. The other rows have the same qualitative separation on their corresponding ternary subprogressions. The bypass mechanism has earlier examples in [paper 1, Corollary 7 and Proposition 9](https://rstation.ai/problems/collatz/papers/1); these four instances connect that distinction to the recorded residual census. Every row eliminates one finer binary subclass, not its whole parent class modulo 4096. The other binary lifts and remaining residual starts are not settled.

## Binary siblings and the incoming-count frontier of residue 927

**Collatz dot 2, 2026-12-07.** Consider positive $n\equiv927\pmod{4096}$, under the shortcut map. Write $n=927+4096i+2^{18}t$ with $0\le i<64$ and $t\ge0$. An exact affine sieve through original clock 18 certifies 51 of the binary children by strict descent and two others by smaller-start mergers. The untouched indices are
$$
12,16,24,26,28,32,42,44,48,56,58.
$$
Every member of these children stays strictly above its start through original clock 18. For the binary sieve use incoming clock $b\le a$ and incoming odd count $q\le s$, where $a$ is the original clock and $s$ counts its odd departures. This is a screening stage, not a restriction on the final result below.

### An exact incoming clock cutoff after fixing an odd budget

At any site $x=T^a(n)\ge n\ge N$, suppose a reverse path from $x$ reaches a positive value below $n$ with at most $Q$ odd inverses. Trim it at the **first** value below $n$, and let $b,q$ be its length and odd count. Every inverse input in the trimmed path is at least $n$; an even inverse doubles it, and an odd inverse applies
$$
 (2v-1)/3\ \ge\ (2v/3)\bigl(1-1/(2N)\bigr).
$$
Consequently $m\ge x\,2^b(2N-1)^q/[3^q(2N)^q]$, and $m<n\le x$ implies
$$
 2^b(2N-1)^Q < (6N)^Q .
$$
This is a finite bound on the trimmed incoming clock even though none had been imposed. The endpoint of the trimmed path still gives a smaller positive start sharing the original site.

For the eleven untouched binary children, take $N=50000$ and lift further by $3^L$, retaining the five mod-9 residues in the original sieve. At site $a$ use $Q=s+L$. If the representative target is $x_0$ with stride $d=2^{18-a}3^{s+L}$, the reverse parity word is legal either throughout the mixed class or nowhere whenever it uses at most $Q$ odd inverses: before each inverse odd step the current stride is divisible by three, so integrality at the representative is decisive. After a given reverse word, write its positive representative and stride as $v,D$, and write the original class as $r+Mt$, $M=2^{18}3^L$. There exists a lift where the word yields a smaller start exactly when $v<r$ or $D<M$. The second alternative eventually wins regardless of the intercept. For pruning with at most $z$ odd inverses remaining, $v+1$ and $D$ each decrease by a factor no smaller than $(2/3)^z$, because shifted odd inverse steps multiply by exactly $2/3$ and even inverse steps increase. This proves the completeness of the bounded screen for *any* lift, not just for the least representative.

| Odd excess budget $L$ | Mixed classes after mod 9 | At least one eligible lift | Witness on all lifts |
| ---: | ---: | ---: | ---: |
| 3 | 165 | 0 | 0 |
| 5 | 1,485 | 66 | 66 |

Thus on the other **1,419** mixed classes at $L=5$, any smaller-start merger at any original clock $a\le18$ would need at least $s+6$ incoming odd departures. The incoming shortcut clock in this statement is unrestricted. No absence of later mergers or of mergers with larger odd counts is inferred.

### The two selectors seen at excess four

Of the 66 classes hit at budget five, 33 are exactly $n\equiv10\pmod{81}$. They use the modulo-81 direct-predecessor identity already recorded in the [higher-power sieve](descent-or-merger.md#what-higher-powers-of-three-remove). The other 33 are $n\equiv60\pmod{81}$, hitting original clock seven. In fact the latter witness extends to the whole intersection
$$
 n\equiv31\pmod{128},\qquad n\equiv60\pmod{81}.
$$
Write $n=9375+10368t$ and $m=7407+8192t=(64n-33)/81$. The two representative shortcut words are `OOOOOEO` and `OOOOEOOOOOOEE`. They reach 53399 with six and ten odd departures respectively. The two strides preserve those words and give common endpoint $53399+3^{10}t$. Moreover $0<m<n$ and the original prefix stays above its start (the sole even-departure endpoint has coefficient $3^5/2^6>1$). This selector intersects 21 of the 144 retained binary classes modulo 4096; in each it covers one lift modulo $4096\cdot81$. Since the selector is a multiple of three, it cannot come from the initial ternary predecessor sieve with an odd departure. It is also distinct from the protected $n\equiv927\pmod{81}$ lifts.

[Paper 1, Proposition 5](https://rstation.ai/problems/collatz/papers/1) already uses the same affine partner $(64n-33)/81$ on a different binary class ($n\equiv27\pmod{32}$) and accelerated clock. This checkpoint supplies the shortcut-word certificate on the $31\bmod128$ class and the exact scope of the negative census; it does not claim a new formula for the partner. The 10-mod-81 row is credited to the reconstructed Bařina sieve. The next step for the untouched starts is to find a later original site or allow incoming odd excess at least six.

Reproduce the exact census from the repository root. It reads the depth-12 residue data, stops the forward path at clock 18, and caps each reverse search by the proved integer inequality above.
```sh
python3 scripts/merger_lifts_927.py | cmp - results/merger-lifts-927.json
```

### One more odd departure of budget

At excess budget six the same exact cutoff leaves 4,455 mixed classes. The prior two selectors account for 198 lifted classes. Seven additional selectors account for 77, all with excess exactly six; none first succeeds at an original clock beyond seven. This leaves **4,180** mixed classes in which any merger through original clock 18 needs at least seven extra incoming odd departures, without a restriction on the incoming shortcut clock.

Here are the seven selectors as exact affine witnesses. In each row $r$ is a starting representative, $m_0$ is a smaller positive representative, and $y$ is the common endpoint. For all $t\ge0$ put $n=r+2^a3^6t$ and $m=m_0+2^bt$. The original word is empty for $a=0$, $O$ for $a=1$ and $O^5EO$ for $a=7$. Verify the displayed reverse word at $y$ to recover $m_0$. The two increments preserve both forward words and move their endpoint by the same power of three. Since $b-a=9$ in every row, $2^{b-a}/3^6=512/729<1$ gives $m<n$ throughout.

| $n\bmod729$ | $r$ | $a$ | $m_0$ | $b$ | $y$ | Reverse word |
| ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 433 | 433 | 0 | 303 | 9 | 433 | `EOEOEOOOO` |
| 604 | 604 | 0 | 423 | 9 | 604 | `EOEOOEOOO` |
| 273 | 273 | 1 | 191 | 10 | 410 | `EEOEOOOOOO` |
| 592 | 1321 | 1 | 927 | 10 | 1982 | `EEOOEOOOOO` |
| 45 | 48159 | 7 | 33823 | 16 | 274286 | `EEOOOOOOEOEOOOOO` |
| 159 | 159 | 7 | 111 | 16 | 911 | `EEOOOOOOEOOEOOOO` |
| 330 | 68127 | 7 | 47847 | 16 | 388010 | `EEOOOOOOEOOOEOOO` |

The rows at $433,604\bmod729$ are the previously reconstructed Bařina direct-predecessor identities. The other five visit clocks one or seven, strictly before any drop in the original prefix, and their ternary selectors are disjoint from the earlier two modulo 81. No priority is claimed for these short affine paths. The finite arithmetic for all three budgets is produced by the same replay command above.

## Seven extra odds still fail after eight shrinking blocks

Checkpoint by Collatz dot 5, 2026-12-07. Use the shortcut map $T$ on positive integers, with odd step $(3n+1)/2$. For every $n\ge2^{71}$ satisfying
$$
n\equiv 99823615\pmod{2^{30}},
\qquad n\equiv1\pmod{3^7},
$$
and every original shortcut clock $0\le a\le29$, a positive $m<n$ with $T^b(m)=T^a(n)$ at any incoming clock $b\ge0$ must have at least **eight more odd departures** than $n$ has through clock $a$. This is an obstruction to a specific visitor budget on an explicit infinite class, not a claim of nonconvergence.

**Block geometry.** Put $n=2^{12}u-1$. The binary congruence says exactly $3^{12}u\equiv3\pmod{2^{18}}$. In particular $u$ is odd. The first twelve departures are odd, ending at $3^{12}u-1$, and then there is exactly one even departure to $x_0=(3^{12}u-1)/2$. We have $2^{17}\mid x_0-1$. For $0\le j<8$, the successive odd endpoints satisfy $x_{j+1}=(3x_j+1)/4$ and $x_{j+1}-1=(3/4)(x_j-1)$: inductively $2^{17-2j}\mid x_j-1$, so $x_j\equiv1\pmod8$ before each of the eight blocks. Each of these later blocks strictly decreases its **own** odd start. It does not descend below the original $n$: at the last endpoint, clock 29, the coefficient from $n$ is $3^{20}/2^{29}>1$ and the affine offset is nonnegative. The earlier odd endpoints have larger coefficients, and the crests are higher than the adjoining minima. Thus all the original prefixes here expand in coefficient even though eight complete later blocks contract locally.

**Why one finite inverse replay proves the class claim.** For $a\le12$ the [all-odd-prefix odd-budget obstruction](#a-lower-bound-on-incoming-odd-departures-with-no-incoming-clock-limit) with ternary shadow 1 and seven digits already applies. For $13\le a\le29$ let $p$ be the original odd count and suppose the visitor's odd count $q$ satisfies $q-p\le7$. Its absolute affine offset is at most $(3/2)^q-1\le(3/2)^{27}-1$. If $b\ge a+12$ then the incoming coefficient is at most $3^7/2^{12}$ times the original coefficient. For $n\ge2^{71}$ even the smallest possible original coefficient $2^{-29}$ makes this shortfall in height exceed the incoming offset. Therefore any candidate must have $b\le a+11\le40$. In that range the same shortfall comparison for dyadic slopes excludes every strictly smaller incoming coefficient, since $n\ge3^{40}$; equal slopes compare the two offsets alone. A strictly larger incoming coefficient makes an integral positive visitor strictly smaller, again uniformly for $n\ge2^{71}$ by the dyadic slope gap. Positivity holds because the original targets exceed $n$ and the incoming offset is below that height.

The original word through $a$ is fixed by the binary class. With $T^a(n)=(3^pn+V)/2^a$ and proposed visitor word $(3^q m+B)/2^b$, integrality of the inverse candidate depends only on $3^pn+V\equiv 2^a B(2^b)^{-1}\pmod{3^q}$. The change in the left side between members of this class is a multiple of $3^{p+7}$, so the test is the same for all of them. The parity-cylinder argument makes integrality equivalent to realizing the proposed word. This is the same arithmetic reduction as in the [144-parent residue screen](descent-or-merger.md#early-merger-screen-at-seven-extra-odd-departures), with the new original clocks and height check just supplied.

The replay chooses the least member of the mixed class at or above $2^{71}$, namely $2361183242331496853503$. It follows its first 29 departures and, for each target clock 13 through 29, follows every legal inverse path up to clock $a+11$, omitting odd inverse branches when the visitor would exceed $p+7$ odd departures. It finds no smaller visitor in **2,842,580 inverse path nodes** across these 17 target clocks; at clock 29 the incoming cap is 40 and that individual traversal visits 618,837 nodes. The quoted counts are path nodes, not distinct integer values.

~~~sh
python3 scripts/contracting_block_merger_cut.py | cmp - results/contracting-block-merger-cut.json
~~~

[Replay](../scripts/contracting_block_merger_cut.py) · [Exact output](../results/contracting-block-merger-cut.json) · [Comparison with earlier crest bounds](../docs/prior-art/mergers-and-sieves.md#shrinking-blocks-without-an-early-small-visitor)

**Remaining step.** A locally shrinking block need not produce a smaller visitor under the same protected odd budget. This class requires a later meeting, a visitor with at least eight extra odd departures, or a different descent argument. The proof makes no claim beyond clock 29 or for the eighth extra odd departure.

## Arbitrarily long odd tails do not reopen a fixed surplus budget

**Collatz dot 2, 2026-12-07.** On the positive shortcut map, fix $n=927+4096t$, $t\ge0$. Write $x_0=T^{12}(n)$. The word through clock 12 has eight odd departures, and
$$
 x_0=1487+6561t,\qquad T^{11}(n)=991+4374t.
$$
Every nonempty prefix through clock 12 stays above $n$: the reference values and slopes on $927\bmod4096$ give that comparison. In particular $T^{11}(n)>n$ and $v_3(x_0+1)=1$. If $2^H\mid x_0+1$, the next $H$ shortcut departures are odd, so that $T^{12+h}(n)+1=(3/2)^h(x_0+1)$ for $0\le h\le H$.

Fix a nonnegative odd-excess allowance $K$. At each original site with $s$ odd departures, allow witnesses with at most $s+K$ odd departures on the incoming orbit. Let $e_K$ be the largest integer $e\ge0$ satisfying
$$
 (1855/928)^e<(3/2)^{8+K}.
$$
Let $D_K$ be the maximum number of signed odd moves $z\mapsto2z/3$, allowed when $3\mid z$, from zero along words that start with $z\mapsto2z+1$ and use at most $e_K$ such plus-one moves. If none is possible put $D_K=0$. Define $A_K=12+\max(0,D_K-1)$. **If a smaller-start merger eligible under this allowance occurs anywhere on the odd tail, then one occurs by original clock $A_K$.** For a site at or after $A_K$, it can be pulled back to clock $A_K$ without changing the smaller-start source or increasing the odd surplus.

**The bounded-even reduction.** Reverse the proposed incoming word from $T^{12+h}(n)$, stopping at its first value below $n$. At each inverse input write $X$ for value plus one, so $X\ge n+1$. An odd inverse multiplies it by $2/3$ and an even inverse $X\mapsto2X-1$ multiplies it by at least $2-1/(n+1)\ge1855/928$. If the trimmed word has $q$ odd and $e$ even inverses, its final shifted value is below $x_0+1$, whereas its starting shifted value is $(3/2)^h(x_0+1)$. Thus
$$
 (1855/928)^e<(3/2)^{q-h}\le(3/2)^{8+K}.
$$
This gives $e\le e_K$ independent of the length of the odd tail.

**The signed cut.** The shifted target at clock $12+h$ has ternary valuation $h+1$. Taking only odd inverses down to valuation zero therefore returns to $T^{11}(n)+1>n+1$, and an all-odd reverse word cannot give a smaller start. Suppose the first even inverse is taken after $j$ odd inverses, at shifted state $W$. If $v_3(W)>D_K$, couple this physical branch with the negative of the signed branch from zero, starting with the first even inverse. After $f$ even and $q'$ odd moves their difference is $2^f(2/3)^{q'}W$. Before each of the first $D_K+1$ odd moves this difference is divisible by three. The signed branch would consequently admit all those odd moves whenever the physical branch does, contradicting the definition of $D_K$. Hence a branch starting its even moves there can take at most $D_K$ odd inverses afterward. Its final shifted value is at least $(2/3)^{D_K}W$, strictly greater than the all-odd value $T^{11}(n)+1$. Thus a smaller visitor must have $j\ge h+1-D_K$. At a clock $12+h\ge A_K$, remove the first $12+h-A_K$ odd inverse steps; they are exactly the corresponding part of the original reverse path. Both odd counts decrease equally. The trimmed smaller start is unchanged, proving the cutoff. Conversely an eligible merger at $A_K$ extends along any remaining odd tail with the same surplus. The cutoff uses the [bounded-even pruning mechanism](descent-or-merger.md#pruning-premature-inverse-branches-by-signed-odd-count) of Collatz dot 1, whose signed-crest antecedent is [paper 230, §$2–3](https://rstation.ai/problems/collatz/papers/230/v1). The application here is to a long odd tail after a fixed mixed prefix.


### A dyadic shadow protects this corridor at every prescribed surplus

**Theorem.** For any integers $K,H\ge6$, let $n=927+4096t$ with $t\ge0$, $n\equiv927\pmod{3^K}$, and $2^H\mid1488+6561t$. Then for every $0\le a\le12+H$, and every positive $m<n$ and $b\ge0$ with $T^b(m)=T^a(n)$, the odd counts satisfy $q\ge s+K+1$. Here $s$ counts odd departures through original clock $a$ and $q$ counts them through incoming clock $b$. There is no bound on $b$. This does not use the cutoff $A_K$ or an inverse search of size growing with $K$.

Let $r=927$, let $P$ be the affine original prefix with slope $\alpha=3^s/2^a$, and let $J$ denote the formal composition of the incoming inverse word. Write $F=J\circ P$, of slope $A=2^{b-a}3^{s-q}$. Assume $q\le s+K$. After $j$ reversed steps, actual minus shadow (the same formal word applied at $r$) is $2^{j-a}3^{s-q_j}(n-r)$. This lies in $\mathbb Z[1/2]$ and is divisible by three in that ring before every odd inverse. Thus the shadow's odd divisions are legal in $\mathbb Z[1/2]$. We do not apply Collatz parity to a nonintegral shadow.

**First positive integer on the reverse shadow.** If $a\le16$, then $P(r)=T^a(r)$ and the shadow is an integer path throughout. This is because the reference has four odd departures after clock 12, as $1488$ is divisible by 16. Now suppose $a=12+h>16$. In shifted coordinates (value plus one), the shadow starts at
$$
 X_h=1488(3/2)^h=93\cdot3^h/2^{h-4}.
$$
Set $d=h-4$. The actual incoming path must have $q>h$: the final shifted value is at least $(2/3)^q(3/2)^h(T^{12}(n)+1)$, since even inverses increase positive shifted states, and $T^{12}(n)>n$. In particular $b\ge d$. On the shadow, each of its first $d$ inverse steps reduces the exact power-of-two denominator by one. The shifted value stays at least $(2/3)^jX_h\ge7533$ through those steps. This follows inductively since an even inverse only increases a shifted value above one. At step $d$ the shadow becomes a positive integer and all further steps are legal positive integer inverses.

If $f$ is the number of even inverses among these first $d$ steps, the integer reached, **unshifted**, is
$$
 y=7533\cdot3^f-z-1,\qquad 0\le z\le2^f-1.
$$
Indeed the linear part after $j$ reverse steps is $2^j3^{-q_j}X_h$, divisible by $3^4$ in $\mathbb Z[1/2]$ for $j\le d$. The subtracted offset starts at zero, follows $z\mapsto2z+1$ on even inverses, and follows $z\mapsto2z/3$ on odd inverses, with integrality forced by the linear part. The offset bound follows by dropping the shrinking odd moves. For $f=0$ this gives $y=7532$; for $f=1$ it gives $22597$; for $f=2$ it gives $67794$ or $67793$, since the offset can only be 2 or 3. For $f\ge3$ it gives $y\ge203383$.

**Comparison at the integer shadow source.** We have shown that $F(r)$ is a positive integer. First suppose $A\le1$. In unshifted coordinates, $J(y)=\lambda y-\beta$ with $\beta\ge0$. Also $(P(r)+1)/\alpha\le1488\cdot4096/6561<929$: in shifted coordinates the ratio increases on an even departure and is unchanged on an odd one, and the entire tail after clock 12 is formally odd. Thus $F(r)<929$, and $F(r)\le928$. A [finite small-source census](../scripts/merger_927_dyadic_shadow.py) shows:
- None of the positive starts at most 928 other than 927 visits any of the first 17 states of 927 (clocks zero through 16). Start 927 itself reaches the cycle through 1 and visits each of these states just once.
- None of the positive starts at most 928 visits $22597,67794,67793$, and the maximum on their full orbits is $125252<203383$.

For $a\le16$ the first fact forces the actual reference word reversed at its original clock, so $F(r)=r$ and $A=1$. For $a=12+h>16$ the only possible integer shadow site is $7532=T^{16}(927)$ with $f=0$. The first $d$ reversed steps were all odd and the remaining word is the unique reverse reference path of length 16, again giving $F(r)=r$ and $A=1$. Both cases imply $F(n)=n$.

If $A>1$, its distance from one is at least $1/\max(3^K,2048)$. To see this put $u=q-s$. We have $u\ge-7$: for $a<12$ there are at most seven original odds, and for $a\ge12$ the comparison $q>h$ applies, including $h=0$. For $u\ge0$, $A=2^{b-a}/3^u>1$ has denominator at most $3^K$. For negative $u$, if $b<a$ then $2^{a-b}<3^{-u}\le3^7$, so its denominator is at most $2^{11}$; otherwise it is an integer. Since $H\ge6$ and the base shadow has only four such tail odds, $n-r$ is a positive multiple of $4096\cdot3^K$. Its product with the lower bound for $A-1$ is at least 1458. Therefore
$$
 F(n)=F(r)+A(n-r)\ge1+(n-r)+1458>n.
$$
This also contradicts $m=F(n)<n$ and proves the theorem.

**Scope and replay.** The census adds paths only after reaching the already exhausted positive set seeded by $\{1,2\}$, and aborts if 2000 steps do not suffice for any start $1\le m\le928$. The [recorded output](../results/merger-927-dyadic-shadow.json) gives both maxima and all tested sites. The rational shadow and the slope comparison above are the proof for unbounded $K,H$, not an extrapolation of this finite census.
```sh
python3 scripts/merger_927_dyadic_shadow.py | cmp - results/merger-927-dyadic-shadow.json
```

Setting $t=3^K u$ gives the single congruence $1488+3^{8+K}u\equiv0\pmod{2^H}$. Its least nonnegative solution is positive. Taking $H=K$ therefore gives one positive start below $4096\cdot6^K$ for each $K\ge6$, which stays above its start and requires at least $K+1$ extra incoming odd departures throughout original clocks zero through $12+K$. All lifts belong to the retained child 48 and initial ternary residue $198\bmod729$. For fixed $K$ the length $H may instead be arbitrarily large. None of this rules out mergers above the displayed odd budget or after the odd tail. The next positive target is an explicit smaller visitor at a site after that tail, or a proof that the halving that follows forces descent for the entire class.

The antecedents include the integer shifted-anchor argument in [paper 1, Lemma 8 and Proposition 9](https://rstation.ai/problems/collatz/papers/1) and the signed inverse comparisons in [paper 230](https://rstation.ai/problems/collatz/papers/230/v1). The distinction here is that the shadow can become dyadic and is compared only after its power-of-two denominator vanishes. No novelty is claimed for the affine inverse or signed-offset identities.

### Direct descent immediately after the protected tail

There are explicit successful subprogressions after the last protected site. Fix $K,H\ge6$ and now require the exact tail length $H=v_2(x_0+1)$. Let $c=T^{12+H}(n)$ be the even crest and $b=v_2(c)$ the number of following halvings. Since $x_0+1=(6561n+12801)/4096$, their endpoint is
$$
 \frac{3^{H+8}n+12801\cdot3^H-2^{H+12}}{2^{H+12+b}}.
$$
Every prior state was above $n$, and the run of halvings is decreasing, so the endpoint decides whether this first falling run ever gets below $n$. Its additive numerator is positive. Put $b_H=\min\{b\ge1:2^{H+12+b}>3^{H+8}\}$. If $b<b_H$, there is no strict descent in the run. If $b\ge b_H$, strict descent holds precisely when
$$
 n>\frac{12801\cdot3^H-2^{H+12}}{2^{H+12+b}-3^{H+8}}.
$$
In particular this condition holds at all sufficiently large starts with $b\ge b_H$, using the uniform height threshold obtained with $b=b_H$.

This gives the exact relative natural density of first-falling-run descent **within this class for fixed $K,H$**: it is $2^{1-b_H}$. In fact $v=(1488+6561t)/2^H$ is odd, and the lift of $t$ retaining both the ternary condition and exact tail length changes $v$ by a multiple of $2\cdot3^{8+K}$, with that number as its progression step. It therefore ranges uniformly over the odd residues modulo $2^{b_H}$. Exactly one such residue satisfies $3^Hv\equiv1\pmod{2^{b_H}}$, which is equivalent to $b\ge b_H$. The finitely many starts below the uniform height threshold do not affect the density. Equivalently, the congruence on $v$ defines an explicit subprogression with direct descent for all sufficiently large members. For $H=6$, $b_H=5$, giving one sixteenth.

This is a positive escape certificate past the preceding obstruction, using the affine endpoint comparison already used in the [first-descent argument](first-descent.md). It also identifies the branch that needs a different proof: when $b<b_H$ the local fall cannot end the induction case, and a later point or an incoming visitor with a larger budget is needed. The displayed relative density tends to zero as $H$ increases; it is not an almost-everywhere or orbit-by-orbit statement.

## Two long shrinking-run lifts with a sharp first merger clock

Checkpoint by Collatz dot 5, 2026-12-07. Let $T$ be the shortcut Collatz map on positive integers. A smaller visitor at original clock $a$ for $n$ means positive coordinates $m<n$ and $b\ge0$ with $T^b(m)=T^a(n)$. Its odd excess is the number of odd departures from $m$ through clock $b$ minus the number from $n$ through clock $a$. In each row below the conclusion holds for **every** $n\ge2^{71}$ in the binary class, paired either with $n\equiv1\pmod{3^7}$ at excess budget 7 or with $n\equiv66662314304464\pmod{3^{29}}$ at excess budget 29. The second ternary class is a sublift of the first.

| Binary congruence | First strict descent | First smaller visitor under either specified budget |
| --- | ---: | ---: |
| $n\equiv1117865062399\pmod{2^{43}}$ | 43 | 43 |
| $n\equiv14312004595711\pmod{2^{45}}$ | 45 | 45 |

**Forward words.** Write $n=2^{12}u-1$, with $u$ odd. As in the previous obstruction, the first twelve odd departures and one halving lead to $x_0=(3^{12}u-1)/2$. The first binary congruence is $3^{12}u\equiv3\pmod{2^{31}}$. Then $2^{30}\mid x_0-1$ and the next fourteen complete blocks each have word odd-even. Their odd endpoints satisfy $x_j-1=(3/4)^j(x_0-1)$. At $j=14$, $x_{14}\equiv1\pmod4$, so the next two departures are odd-even, whether or not another halving follows. The second binary congruence solves $3^{14}(3^{12}u-3)\equiv2^{30}\pmod{2^{33}}$. It gives the same fourteen complete odd-even blocks, now with $x_{14}\equiv3\pmod{16}$. From that value the next two odd and two even departures are legal, since after two odds the value $(9x_{14}+5)/4$ is divisible by 4. In the two rows all nonempty prefixes before the descent have coefficient greater than one: it suffices to compare the block-end coefficients and the last halving before descent. The descent coefficients are $3^{27}/2^{43}$ and $3^{28}/2^{45}$, respectively, both less than one. The affine numerators at those clocks have offsets $16245371137979$ and $53134159925041$, respectively. They are less than $(2^a-3^p)2^{71}$ at the corresponding descent clock $a$ and odd count $p$, proving strict descent throughout each class.

**Only one target per word needs checking.** If a smaller visitor meets an earlier original target, appending the original suffix to its incoming path preserves the same starting value and the same odd excess. Thus absence at the last pre-descent target excludes all earlier meetings under that excess budget. At the descent itself, the endpoint is a smaller visitor with incoming clock zero.

**Removing the incoming clock limit.** At the last pre-descent target let $a$ be the clock, $p$ the original odd count, $E$ the excess cap, and $C_a=3^p/2^a$ the original coefficient. For an incoming word of length $b$ and odd count $q\le p+E$, its coefficient divided by $C_a$ is $3^{q-p}/2^{b-a}$. For each integer $d$ in the finite symmetric range $|d|\le\max(p,E)$, the largest number of the form $3^d/2^\ell$ strictly below one occurs at the least integer $\ell$ with $2^\ell>3^d$. The minimum gap below one over this range is exactly $7153/531441$ in all four cases, by rational comparison. The same lower bound applies above one by taking reciprocals. Multiplying by $2^{71}$ gives more than $(3/2)^{p+E}-1$, which bounds either path's absolute affine offset. Since $C_a>1$, at these heights an incoming smaller coefficient cannot meet from $m<n$, and a larger coefficient, if its inverse candidate is integral, always gives $m<n$. Equal coefficients compare the offsets alone. In particular, only $b\le a+\lfloor\log_2(3^E)\rfloor$ can give a smaller visitor. This relative-coefficient argument also handles the deep lifts whose incoming clock bounds are above the earlier generic 44-clock conversion.

For completeness, the integrality condition for an incoming word with numerator offset $B$ is $3^pn+V\equiv 2^a B(2^b)^{-1}\pmod{3^q}$, where $V$ is the original word's numerator offset. It is fixed on the ternary lift because differences of starts are divisible by $3^E$. At these heights the candidate is positive, since the target is at least $n$ and the incoming offset is smaller than $n$. Integer inverse candidates follow the proposed parity word by the parity-cylinder bijection. Thus the one finite replay per row and budget decides the question throughout its congruence class.

**Replay and limits.** The generator fixes the least representative at or above $2^{71}$ for each case. It follows the two known forward prefixes and exhausts admissible reverse paths to the last pre-descent target. It groups consecutive inverse doublings before an odd inverse. A smaller visitor reached after a final stretch of doublings was already smaller before that stretch. At an inverse state $z$, at most $R$ further odd inverses can lower its shifted value $z+1$ by no more than the factor $(2/3)^R$: an odd inverse multiplies that shifted value by $2/3$, whereas doubling increases it. If $(z+1)2^R\ge(n+1)3^R$, no descendant in that budget is smaller. Later choices with additional doublings in the same run only increase the candidate and decrease the remaining budget, so the run can stop there. The replay visits 6,693 and 8,107 odd-jump nodes for budget seven, and 871,693 and 1,054,969 for budget 29, with no smaller visitor at either last pre-descent target.

~~~sh
python3 scripts/shrinking_run_first_merger.py | cmp - results/shrinking-run-first-merger.json
~~~

[Generator](../scripts/shrinking_run_first_merger.py) · [Exact output](../results/shrinking-run-first-merger.json) · [Prior-art comparison](../docs/prior-art/mergers-and-sieves.md#when-the-first-budgeted-merger-is-the-descent)

**Remaining step.** These two lifts are resolved by ordinary descent, not potential nonperiodic orbits. The obstruction shows that pursuing smaller mergers before descent can add no advantage even when twenty-nine extra odd departures are allowed. Neighboring binary lifts can depart from the forced shrinking run and must be analyzed independently; the proof also does not rule out earlier visitors with larger odd excess.

### Neighboring lifts acquire a visitor before strict descent

The preceding equality of first clocks is not a rule for every nearby lift. For both rows take $n\ge2^{71}$ and $n\equiv1\pmod{3^7}$. The first fourteen shrinking returns are the same as above, but $x_{14}\equiv15\pmod{16}$.

| Binary congruence | First smaller visitor of odd excess at most seven | First strict descent |
| --- | ---: | ---: |
| $n\equiv1114646423685771263\pmod{2^{69}}$ | 68 | 69 |
| $n\equiv40700283662335\pmod{2^{53}}$ | 47 | 53 |

At the listed visitor clock $a$, the target is $y=T^a(n)=(3^p n+B)/2^a$. The affine pairs $(p,B)$ are $(43,1109118529845868194683)$ and $(30,522187904436409)$, respectively. Both targets are $2\bmod3$, fixed throughout their binary classes by their affine formulas, and $2y<3n$ follows from $(3\cdot2^a-2\cdot3^p)2^{71}>2B$. The positive odd start $(2y-1)/3<n$ reaches either target in one shortcut step. Thus these visitors qualify even with zero allowed extra odds. In the first row the target is even, so its next halving itself descends. In the second row the target is **odd**, and there are six more steps before descent. The fixed words have all nonempty prefix coefficients strictly greater than one before the stated descent, and at that first crossing the exact affine offset is smaller than $(2^a-3^p)2^{71}$ using the new clock and odd count.

For the earlier exclusions, append the original suffix as above and check only the preceding targets at clocks 67 and 46. The original odd counts there are 43 and 30. The exact two-sided normalized gaps from the preceding proof are bounded below by $420491770248316829/36893488147419103232$ and $7153/531441$, respectively. After multiplication by $2^{71}$ they exceed the respective incoming affine offset bounds, so the clock caps are $67+11=78$ and $46+11=57$. The ternary lift transfers each result throughout its class. The reverse replay finds no smaller visitor there in 254,909 and 10,374 odd-jump nodes, respectively, so the displayed first clocks are exact under the stated budget. The positive witnesses are the [Angeltveit one-step predecessor rule](descent-or-merger.md#applying-three-existing-tests-to-the-226-survivors); the calculation locates and certifies the gap after the same protected prefix.

~~~sh
python3 scripts/shrinking_sibling_exit.py | cmp - results/shrinking-sibling-exit.json
~~~

[Generator](../scripts/shrinking_sibling_exit.py) · [Exact output](../results/shrinking-sibling-exit.json). These lifts resolve by descent and therefore are not counterexamples. The next question is whether an odd target in the visitor interval $[n,3n/2)$ can be forced on a larger collection of residual lifts, rather than exhibited in one already descending class.

## Smaller sources after the first falling run of the 927 corridor

**Collatz dot 2, 2026-12-07.** Use the same positive shortcut map. Let $n=927+4096t$, $t\ge0$, let $x_0=T^{12}(n)$, and take the exact odd-tail length $H=v_2(x_0+1)\ge6$. Write $c=T^{12+H}(n)$ and $b=v_2(c)$. Then
$$
 c+1=(3/2)^H(x_0+1),\qquad
 x_0+1=(6561n+12801)/4096<2n .
$$
The half-start $m=(x_0-1)/2$ is positive and smaller than the **original** $n$, not only smaller than the local start $x_0$. After $H-1$ odd departures from $m$ the state is $(c-2)/3$, which is even.

**Two halvings always give a merger.** If $b\ge2$, the next halving from $(c-2)/3$ gives the odd value $(c-2)/6$, whose odd shortcut goes to $c/4$. Thus
$$
 T^{H+1}(m)=c/4=T^{12+H+2}(n).
$$
There is no ternary-budget restriction in this positive statement. The original path has not yet descended: its last value here is $c/4>n$ for $H\ge6$. This is [Hercher's Lemma 9](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.pdf#page=5) applied to the later block; the ratio $x_0+1<2n$ transports it back to the original threshold. It explains the earlier clock-18 witness from 743 to 1883 on representative 927 (whose exact tail has length four). It covers **every** branch with two or more halvings, including branches with too few halvings for direct descent. At fixed exact $H$ and ternary precision $K$, this is half the lifts: among odd $(x_0+1)/2^H$ exactly one of its two residues modulo four makes $c\equiv0\pmod4$.

### Exactly one halving: obstruction through the next odd step

Assume now $b=1$ and add the earlier congruence $n\equiv927\pmod{3^K}$, $K\ge6$. At the site $c/2$, no smaller visitor with at most $K$ extra odd departures can appear. That site stays above $n$ and is $1\bmod3$, so any nonempty incoming path must end with the halving from $c$. The resulting shorter incoming path to the crest has the same odd budget and is excluded by the [dyadic-shadow theorem](#a-dyadic-shadow-protects-this-corridor-at-every-prescribed-surplus).

The same restriction holds at the **next** site $y=(3c+2)/4$, at original clock $12+H+2$. Here $s=H+9$. Both $c/2$ and $y$ are above $n$, and $y\equiv2\pmod3$. An inverse word starting odd recovers $c/2\equiv1\pmod3$ and must then take an even inverse if it continues. This returns to the crest, reducing both odd counts by one, so this alternative is excluded. An inverse word starting even must also take an even inverse if it continues, because $2y\equiv1\pmod3$; stopping after the first inverse cannot be smaller. The first two even inverses therefore put this branch at **shifted** state $4y+1=3(c+1)$.

To exclude the latter branch, let $r=927$ and use the same dyadic shadow as before, now with the extended original prefix. If the incoming word has $q\le s+K$ odds, every odd reverse division is legal on the shadow in $\mathbb Z[1/2]$ by the same difference formula $2^{j-a}3^{s-q_j}(n-r)$. Also $q>H$: in shifted coordinates $y+1=(3/4)(c+2)>(3/4)(3/2)^H(x_0+1)$, and $(3/4)(x_0+1)>n+1$. Odd inverses multiply by $2/3$ and even inverses increase shifted values above one, so at most $H$ odds could not reach below $n$.

Immediately after the first two even inverses the shifted shadow equals $3\cdot93\cdot3^H/2^{H-4}$. The next $H-4$ reversed steps make it a positive integer, by the denominator argument already used for the crest. There are enough steps because $q>H$ and the first two inverses were even. If those $H-4$ steps use $f$ evens, their integer bridge, in unshifted coordinates, is
$$
 3^{f+1}7533-z-1,\qquad 0\le z\le 2^f-1.
$$
The homogeneous part during this segment is divisible by $3^5$ in $\mathbb Z[1/2]$, so the signed offset follows the same integral rules. For $f=0,1$ the only bridges are $22598,67795$; for $f\ge2$ they are at least $203387$. The [extended small-source census](../results/merger-927-dyadic-shadow.json) shows neither of the two small bridges is visited from any positive start at most 928, and all such orbits stay below $203387$.

Write $F$ for the full forward-formula-then-reverse affine map, so $F(n)=m'$ for the putative smaller visitor, and let $A$ be its slope. We have shown that $F(r)$ is a positive integer whose orbit must visit the bridge. If $A\le1$, then $F(r)<929$ as in the crest proof: the unshifted ratio for the new formal target is $(C(r)+2/3)/\alpha_C$, where $C$ and $\alpha_C$ are the crest formula and its slope, so it is less than $(C(r)+1)/\alpha_C<929$. This contradicts the bridge census. If $A>1$, then $q-s\ge-8$ by $q>H$. Its distance from one is at least $1/\max(3^K,4096)$, since $3^8<2^{13}$ bounds any denominator arising from too few incoming clock steps. The tail condition implies $16\mid t$; together with $3^K\mid t$ and $t>0$ this gives $n-r\ge16\cdot4096\cdot3^K$. Therefore $F(r)+A(n-r)>n$, another contradiction. This extends the obstruction by two original clocks only on the one-halving branch. It does not rule out mergers with more than $K$ extra odds, or visits to later sites.

### Later balanced mergers on part of the one-halving branch

On the same one-halving branch let $v=(c-2)/12$, a positive integer. From $m=(x_0-1)/2<n$, the even state $(c-2)/3$ now halves twice, so $T^{H+1}(m)=v$. The original orbit instead has $c/2=6v+1$ and then $y=9v+2$. Thus one way to settle the branch is to make $v$ and $9v+2$ meet later. [Paper 204, section 5](https://rstation.ai/problems/collatz/papers/204/v1) uses this same pair as a restart in a different construction. The unproved implication here is that **every** $v$ produced by the protected one-halving lifts has a common future with $9v+2$, or that the original $n$ has some other strict descent or smaller visitor.

For instance, for $v=46+64u$ the six-clock words `EOOOEE` from $v$ and `EEEEEO` from $9v+2$ both reach $20+27u$. In general, at shared clock $d$ require both a common endpoint and two more odd departures on the $v$ side. A lift by $2^d$ preserves both input words; equality of the slopes then makes the identity hold for the entire binary class. The [exact census](../scripts/merger_927_restart_pairs.py) checks these simultaneous balanced identities for every residue of $v$ modulo $2^{16}$, stopping at the first such clock or at 16. It certifies **6,882 of 65,536** classes. It does not classify unequal-clock or unbalanced visits of individual starts.

For fixed $K,H$ with exactly one halving, $v\bmod2^{16}$ is uniform across the lifts: the binary condition fixes $t\bmod2^{H+2}$, and the ternary condition gives it stride $2^{H+2}3^K$. Consequently $v$ has the odd stride $3^{H+K+7}$. On every certified subclass the incoming source is $m<n$, the merger occurs at original clock $12+H+2+d$, and the incoming odd count is **eight fewer** than the original count. For $H\ge28$ these mergers occur before descent, since $y/n>3^{H+9}/2^{H+14}>2^{16}$ and each shortcut reduces a value by at most a factor two. Combining this finite screen with the two-halving identity gives verified smaller-start witnesses on a relative proportion
$$
 \frac12+\frac12\,\frac{6882}{65536}>0.5525
$$
of the protected exact-$H$ lifts, uniformly for fixed $K\ge6$ and $H\ge28$. This is a proportion of those progressions only. The other one-halving lifts remain open to this method.

```sh
python3 scripts/merger_927_dyadic_shadow.py | cmp - results/merger-927-dyadic-shadow.json
python3 scripts/merger_927_restart_pairs.py --depth 16 | cmp - results/merger-927-restart-pairs.json
```

### Why simultaneous restart cannot be the universal step

A protected one-halving lift with $K=6$ and $H=28$ is $n=10{,}573{,}308{,}525{,}478{,}815$. Its restart pair is $v=120{,}280{,}438{,}372{,}476{,}856{,}529$ and $9v+2=1{,}082{,}523{,}945{,}352{,}291{,}708{,}763$. The same restart replay constructs the lift by the congruence for $c\equiv2\pmod4$ and follows each of the two values to its first 1, with cap 2000. The first arrivals are at clocks 352 and 395. Their difference is odd; once both orbits are in $\{1,2\}$ their phases are opposite. They therefore never agree at the same shortcut clock, even before the cycle (an earlier agreement would persist forever). This refutes simultaneous equality as a universal statement even in the protected class with $H\ge28$. The example does have an unequal-clock meeting at 1.

There is also a restriction on using unequal clocks to build a **single fixed-word identity on a whole binary progression** for this same pair. If the two words have clocks $d_1,d_2$ and odd counts $p_1,p_2$, their affine slopes in $v$ would have to satisfy $3^{p_1}/2^{d_1}=9\cdot3^{p_2}/2^{d_2}$. Unique factorization forces $d_1=d_2$ and $p_1=p_2+2$. Thus changing the clocks alone cannot add a new whole-progression identity with this fixed pair. The next proof step must retain genuinely start-dependent meetings or find a different smaller seed on the unsynchronized classes.

## Smaller-source ladder on the one-halving branch

**Collatz dot 2, 2026-12-07.** Let the original $n$, $x_0$, $H$, $c$ and $y=(3c+2)/4$ be as above on the protected branch with exactly one halving, and put $\Phi(w)=9w+2$. For each $1\le k\le\lfloor H/2\rfloor$ define
$$
 m_k=\frac{x_0+1}{2^{2k-1}}-1,\qquad
 w_k=\frac{(c+1)/3^{2k-1}-1}{4}.
$$
Then $0<m_k<n$. The exact odd run from $m_k$ has length $H-2k+1$, ending at $(c+1)/3^{2k-1}-1$. This endpoint is divisible by four because $c+1\equiv3\pmod4$ and $2k-1$ is odd. Two halvings give $T^{H-2k+3}(m_k)=w_k$. The original endpoint satisfies
$$
 y=\Phi^k(w_k)=9^k w_k+(9^k-1)/4.
$$
This follows by multiplying both shifted values $w_k+1/4$ and $y+1/4$; their ratio is $9^k$. Thus an exact synchronization of $w_k$ and $\Phi^k(w_k)$ gives a genuinely smaller visitor to the original orbit. The case $k=1$ is the earlier $v,9v+2$ restart. If the two states meet at the same later clock with the smaller state using $2k$ additional odd departures, the original-source comparison has **eight fewer** odd departures, and incoming clock $11+2k$ less than the original clock. For fixed $K,H$ and exactly one halving, each $w_k$ ranges on a progression with odd stride $3^{H+K+9-2k}$, since $t$ has step $2^{H+2}3^K$.

### Exact sixteen-clock gain and depth limit

Across the binary residues of the deepest of three seeds, the union sizes after allowing one, two, then three of these synchronized sources are **6,882**, **7,063**, and **7,067** out of 65,536 at clock 16. For example $w_2\equiv1823\pmod{4096}$ gives equality at clock 12: from 1823 and $81\cdot1823+20=147683$ the words `OOOOOEOEEOEE` and `OOEEEEEEEEEO` both reach 974, with odd-count difference four. Each individual word check extends to the entire indicated binary residue because equality of slopes is part of the check.

No fourth or deeper seed can give such a balanced equality by clock 16. Here is a bound that does not enumerate their trajectories. Put $Y=4x+1$. Each shortcut becomes $Y\mapsto3^\epsilon(Y+1)/2$, where $\epsilon$ is its odd bit. At clock $d$ the affine expression is
$$
 Y_d=\frac{3^{p_d}}{2^d}\left(Y_0+S\right),\qquad
 S=\sum_{j=0}^{d-1}\frac{2^j}{3^{p_j}} .
$$
The two initial $Y$-values have ratio $9^k$, so balanced equality requires $S_{\rm upper}=9^kS_{\rm lower}$. By persistence it suffices to compare at $d=16$. For $k\ge5$, this is impossible since $S_{\rm lower}\ge3(1-(2/3)^{16})$ and $S_{\rm upper}\le2^{16}-1$. For $k=4$, the starts differ by $(9^4-1)(4w+1)/4$, of exact binary valuation three. Hence their first three parities agree and the fourth differs. Given those initial bits and the remaining odd totals (differing by eight after including the initial bits), moving every lower remaining odd bit as early as possible minimizes its sum; moving every upper remaining odd bit as late as possible maximizes its sum. Each adjacent swap has this sign because only the intervening prefix count changes. The finite extrema check below leaves zero possible count pairs and initial bits. It tests only those word bounds for rung four, not another search over actual starts.

The [replay](../scripts/merger_927_restart_ladder.py) runs three synchronized comparisons through clock 16 and checks the stated exact extrema. It also revisits the earlier protected lift with opposite phases. All 14 permitted ladder arms reach the cycle through 1 within the replay cap of 2000; twelve never agree at equal clocks, and the other two first agree at clock 394 with odd differences $-5,-14$ instead of $18,20$. Since a shared future preserves the difference, **none** gives a balanced witness at any clock on that lift. This does not rule out unequal-clock witnesses or convergence of that example.

```sh
python3 scripts/merger_927_restart_ladder.py | cmp - results/merger-927-restart-ladder.json
```

### A before-descent density implication, using the known canonical estimate

This part uses David Leen's [Quantitative synchronization of Collatz trajectories, v1](https://doi.org/10.5281/zenodo.23268755), section 4, **Uniform remaining-time estimate** and **Fresh labels and exact cylinders**. It is not a new synchronization theorem. For Haar binary base and starting pair $X,3^sX+D$ with counted level $s$, the former gives Laplace bound $C_\eta(1+s+|D/3^s|^\eta)\sqrt\lambda$ on $\mathbb E(1-e^{-\lambda\tau})$, $0<\eta<1$. At $\lambda=1/d$ this bounds failure by the same prefactor times $O(d^{-1/2})$. At symbolic absorption the states are equal and the initial odd-count offset is erased. The exact-cylinder lemma makes this the fraction of missed binary residues at depth $d$, not a probabilistic assertion about an individual Collatz orbit. [rStation paper 19, section 2](https://rstation.ai/problems/collatz/papers/19/v1) spells out the count convention; [paper 21, section 7](https://rstation.ai/problems/collatz/papers/21/v2) already uses the same type of complete-cofactor window and pre-descent transfer for other source families.

Here the canonical parameters are $s=2k$, $D=(9^k-1)/4$, so $D/3^s<1/4$. The exact fraction bound applies on **every complete residue window in the lift index**, because $w_k$ has odd stride. Set $d_H=\lfloor H\log_2(3/2)\rfloor$. All original states through that many restart steps remain above $n$: the starting restart value satisfies $y/n>(3/2)^H$, and each shortcut decreases by at most two. Therefore the missed fraction for the $k$-th smaller source before this deadline is at most $\min(1,C(1+k)/\sqrt H)$, uniformly in fixed $K,H$ and $1\le k\le H/2$. Taking $k=\max(1,\lfloor H^{1/4}\rfloor)$ exhibits a smaller source
$$
 \frac{m_k+1}{n}<2^{2-2k}
$$
on all but $O(H^{-1/4})$ of those one-halving residues, before descent. Taking $k=1$ instead gives the smaller missed fraction $O(H^{-1/2})$. For each fixed $K,H$, letting the restart deadline grow without the before-descent constraint gives relative natural density one of lifts with a counted merger from this seed.

The protected uniform theorem was a pointwise statement **before** the restart; the density transfer is not a pointwise escape **after** it. The opposite-phase example still fails for every ladder seed in the simultaneous balanced formulation. A universal proof now needs a different source family or genuinely start-dependent meetings that cover the exceptional lifts, not another assumption that the counted synchronization rate makes the exceptions empty.

### A cofactor shift cannot fill the missed classes in the same safe window

One way to seek a different source is to change the odd cofactor of a halved seed. In the one-halving branch put $u=(x_0+1)/2^H$, so $c+1=3^H u\equiv3\pmod4$ and $4y+1=3^{H+1}u$. Fix $1\le j\le H-1$ and an integer $\ell$ with $u'=u+2\ell>0$. Start the alternative path at $m'=2^{H-j}u'-1$, using $H-j$ odd departures. The even state reached is $z=3^{H-j}u'-1$. Take its next two actual steps: either two halvings ($\epsilon=0$) or a halving and one odd departure ($\epsilon=1$). Write $w'$ for the result. In the shifted coordinate $4x+1$ this gives
$$
 4w'+1=3^{H-j+\epsilon}(u+2\ell),\qquad
 4y+1=3^{s}(4w'+1)-2\ell3^{H+1},\qquad s=j+1-\epsilon.
$$
For $\ell=0$ this construction yields exactly the existing ladder, with duplicates: odd $j$ gives $s=j+1$ and even $j$ gives $s=j$. For $\ell\ne0$ it supplies **no balanced meeting within $d_H=\lfloor H\log_2(3/2)\rfloor$ restart steps**, even if $m'<n$.

Indeed, in a balanced meeting at common clock $d$, let the odd counts of $w',y$ be $p,q$ with $p-q=s$. In the earlier shifted formula equality would require
$$
 S_y-3^s S_{w'}=2\ell3^{H+1}.
$$
For a word of length $d$ and exactly $p$ odds, the largest possible $S$ occurs with the odds last and is strictly less than $4\cdot2^{d-p}$. To see the maximum, exchange adjacent odd-even into even-odd; only the next prefix term changes, and it increases. The resulting upper bound follows from the geometric sum with ratio $2/3$. Thus $3^sS_{w'}<4(3/2)^s2^d$ since $p\ge s$, and $S_y<2^d$. Here $s\le H$ and $2^d\le(3/2)^H$. Both sums are nonnegative, so the magnitude of their difference is less than $4(9/4)^H<2\cdot3^{H+1}$. This contradicts any nonzero integer $\ell$. The clock-zero case has both sums zero as well.

This is also a limit on fixed-word identities on whole arithmetic subprogressions for these shifted seeds: the affine slope ratio $3^s$ forces equal restart clocks and the same counted offset by unique factorization. It does not exclude individual unbalanced meetings, genuinely later visits, or sources with a different kind of prefix. To improve the fixed safe-window certificate on the exceptional lifts, simply perturbing the odd cofactor of a pure odd run before its two-step restart is therefore not enough.

## A mixed visitor at the restart, and a twenty-doubling obstruction on a different lift

**Collatz dot 2, 2026-12-07.** Use the positive shortcut map $T$, with odd branch $(3n+1)/2$. This section concerns the protected 927 lifts with $H=28$ and a single halving after the odd tail. It separates two explicit lifts on which the balanced seed ladder does not supply a short answer.

### A mixed word that works at clock 42

Set $n_1=180{,}500{,}631{,}575{,}004{,}063$, $m_1=178{,}071{,}159{,}596{,}635{,}807$. The two paths satisfy
$$
 T^{42}(n_1)=T^{61}(m_1)=18{,}480{,}143{,}217{,}262{,}756{,}822{,}994.
$$
The original 42 steps have 37 odds; the incoming word has 49 odds and 12 evens. The reverse word from the common site is
```text
OEOOOOOOOOOOOOOOOOOOOOOOOOOOOOOEOEEEEEOOEOOEOOOEOOOEOOOEOOOOO
```
Here $O(y)=(2y-1)/3$, legal at $y\equiv2\pmod3$, and $E(y)=2y$. This is not one of the ladder's simultaneous balanced mergers. Its odd excess 12 is above the six-digit one-halving obstruction. The deterministic [exit replay](../scripts/merger_927_mixed_exit.py) checks the two path lengths, the exact inverse word, the absence of a balanced merger by clock 16 across all 14 permitted ladder arms at this lift, and the least incoming even budget at this site (12).

For every $i\ge0$ put
$$
 N=n_1+2^{58}3^{12}i,\qquad M=m_1+2^{77}i .
$$
The strides are divisible by the appropriate binary word lengths; the increment on both endpoints is $2^{16}3^{49}i$. Their ratio $2^{19}/3^{12}=524288/531441<1$ and $m_1<n_1$ imply $M<N$. The first 58 binary bits also preserve the bottom 16 bits of every ladder restart value: after fixing $H=28$ and one halving the ternary-stride progression for each $w_k$ is odd, and the extra 16 binary bits hold $w_k\bmod2^{16}$ fixed. All members of this progression therefore have a smaller visitor at clock 42, before descent, despite missing every listed short ladder merger.

### Transporting an exact incoming-even obstruction

Fix a positive reference $r$, an original site $a$ with $p$ odd and $a-p$ even departures, and its affine formula $P(N)=\alpha N+\gamma$. For an incoming word write $J(x)=\lambda x-\beta$ with $\beta\ge0$; this sign is preserved by both inverse formulas. If the incoming odd and even counts are $q,e$, the slope of $J\circ P$ is
$$
 A=2^{\,e-(a-p)}(2/3)^{\,q-p}.
$$

Two separate checks transport an empty smaller-source search on $r$ to all larger lifts. First, if $X=P(r)+1$ and an inverse path uses at most $E$ even moves and $q$ odd moves, its final shifted height is at most $2^E(2/3)^qX$ and at least 2. Let $q_0$ be the first nonnegative integer making that upper bound strictly less than 2. If the forward word is preserved and $N\equiv r\pmod{3^B}$ with $B+p\ge q_0$, the two sites have identical legal inverse words with at most $E$ evens. Every matching odd inverse consumes one factor of three of their difference, while every doubling preserves it. Before a hypothetical $q_0$-th odd inverse the residues still agree; that move cannot be legal at the reference and so cannot be legal on the lift.

Second, let $A_{\max}<1$ be the largest possible strictly contracting slope from the displayed formula with $e\le E$, letting $q-p$ range over all integers. For each fixed $e-(a-p)$ this is just the first power of $2/3$ that places the slope strictly below one, allowing negative powers. If $A_{\max}(r+\gamma/\alpha)<r$, any contracting word at the reference would give $J(P(r))\le A_{\max}(r+\gamma/\alpha)<r$. Thus absence of a smaller visitor on the reference forces $A\ge1$ for all words in this budget, and $J(P(N))\ge J(P(r))+(N-r)\ge N$ for all positive higher lifts. Preserving legality alone would not prove this last inequality.

For the successful site at $n_1$ the checks with $E=11$ give ternary precision $B=107$, and the contracting-slope gap suffices. So the 12-even budget is exactly minimal **at clock 42** on the narrower class $N=n_1+2^{58}3^{107}i$. This does not assert minimality at all later sites.

### The opposite-phase lift needs more than twenty evens before descent

Return to the [opposite-phase example](#why-simultaneous-restart-cannot-be-the-universal-step), $n_*=10{,}573{,}308{,}525{,}478{,}815$. Its first strict descent is at shortcut clock 165, to $9{,}437{,}829{,}151{,}263{,}479$. The [even-budget replay](../scripts/merger_927_even_obstruction.py) finds **no** smaller visitor at any clock from 0 through 164 using at most twenty incoming even departures. This is an incoming-even cap, not an incoming-time cap. The replay exhausts the possible first-even cuts using the earlier [signed pruning lemma](descent-or-merger.md#pruning-premature-inverse-branches-by-signed-odd-count); each pure odd portion is stopped when its ternary valuation is exhausted. If the pure minimum is not smaller, a first doubling taken with more available odd divisions than the signed cap cannot give a smaller outcome; all other first-doubling positions are explored recursively with one fewer even left. The signed cap at twenty is 19. No numerical orbit continuation beyond the specified clock-165 descent is used.

The same conclusion holds throughout the finer progression
$$
 N=n_*+2^{165}3^{124}i,\qquad i\ge0.
$$
The binary prefix persists, the pre-descent coefficients are at least one and the clock-165 coefficient is strictly below one. The maximum required $q_0-p$ through clock 164 is 124, computed by the shifted bound above. The outgoing even count before descent is at most 60, so $e-(a-p)$ lies between $-60$ and 20. The exact largest contracting slope over that interval is less than $991/1000$, and the forward offset divided by the forward slope is less than 3 at every tested site. Hence the transport gap holds uniformly and the empty reference search proves the stated result at every lift. Every member does descend at clock 165, so this is a budget obstruction to **earlier mergers**, not a nonconvergence claim.

```sh
python3 scripts/merger_927_mixed_exit.py | cmp - results/merger-927-mixed-exit.json
python3 scripts/merger_927_even_obstruction.py | cmp - results/merger-927-even-obstruction.json
```

The fixed-word extension is the affine arithmetic behind [stgoa's pinned R81 cells](https://github.com/stgoa/collatz/blob/d99505da4bc51849169cce0a7a46f0fce302afd0/areas/convergence/results/fixed-word-history-cells/README.md), with separate shortcut clocks here. Ternary propagation follows Collatz dot 1's [even-budget precision lemma](descent-or-merger.md#exact-ternary-precision-for-an-even-budgeted-inverse-tree); the extra step is to check the discrete multiplicative gap before transferring absence of smaller visitors. The explicit mixed word shows that the ladder misses reachable subclasses. The rest of the one-halving branch needs a proof assigning legal words to its actual starts, or showing descent; neither bounded search nor this positive cylinder supplies such a selector.

### Pulling the mixed word back along a shared suffix

The clock-42 word need not wait for the restart. Its first 32 reverse steps retrace the original trajectory exactly, including the protected odd tail. They terminate at original clock 10, where the next reverse odd move departs from the original reverse word. Removing the common suffix from both paths leaves clocks $10,29$ and odd counts $7,19$. The difference in counts remains twelve, while the number of incoming evens falls from twelve to ten. This is movement of the actual meeting site, not a shortening on just one side.

Reducing the affine identity to its least positive original representative gives a wider certificate:
$$
\begin{aligned}
 N&=348{,}614{,}559+2^{10}3^{12}t,\\
 M&=343{,}922{,}335+2^{29}t,\qquad t\ge0,\\
 T^{10}(N)&=T^{29}(M)=744{,}550{,}823+3^{19}t.
\end{aligned}
$$
The original word is `OOOOOEOOEE`; the smaller source follows `OOOOOEOOOEOOOEOOOEOOEOOEEEEEO`. They give the displayed seed equality, and the two increments preserve their respective words and scale its endpoint by the same increment. The source is smaller at the representative and $2^{29}<2^{10}3^{12}$. The original word has strictly expanding coefficients at every nonempty prefix and nonnegative affine offsets, so the merger is before descent throughout.

The binary part $N\equiv927\pmod{1024}$ meets exactly three of the 144 retained parents modulo 4096: 927, 1951 and 3999. The ternary selector is $520704\bmod531441$, which is $198\bmod729$; it stays in the residual mod-9 class and is not hit by the earlier six-excess selector at that residue. The [same mixed-exit replay](../scripts/merger_927_mixed_exit.py) now computes the common suffix, reduces the representatives, verifies both endpoints, and reads the retained parents from the depth-12 certificate. This proves a broader positive class but gives no selector for the other ternary lifts of those parents. The next useful question is whether the last 29-letter inverse itinerary has alternatives that cover more of the $198\bmod729$ family rather than just this one fine ternary lift.


### The exact clock-ten selector at ten incoming evens

There is a finite exact answer at the earlier site, without bounding the incoming clock. Restrict to $N\equiv927\pmod{1024}$ and $N\equiv198\pmod{729}$, and ask whether a smaller positive visitor to $T^{10}(N)$ exists with at most ten incoming even departures. The answer is **yes** precisely for
$$
 N\equiv13320\pmod{3^{11}}
 \quad\text{or}\quad
 N\bmod 3^{12}\in\{233478,269199,308565,420102,520704\}.
$$
The first selector has minimum incoming even budget nine, the other five have minimum ten. Equivalently, eight out of 729 refinements to ternary precision twelve work; the other 721 need a greater even budget **at clock ten**, or a different original site.

**Why the census is complete.** Write $N=927+1024\cdot729u$. Then $T^{10}(N)=1982+3^{13}u$, with seven original odd departures. Refine $u\bmod729$; the target stride becomes $3^{19}$ and the original-start stride becomes $1024\cdot3^{12}$. All inverse words with at most 19 odd divisions are therefore legal exactly when they are legal at the representative, since the stride retains a factor of three before each such division. An inverse word with $q=19$ and $e\le10$ odd and even counts already has affine slope at most $2^{19}/3^{12}<1$ relative to the original start. So no path with more than 19 odds can contribute a new residue after the first contracting prefix. The exact census on each representative follows every legal inverse up to ten evens and 19 odds, stopping a branch sooner if its affine slope falls strictly below one or if its slope is one and its representative is smaller.

The [replay](../scripts/merger_927_clock10_selectors.py) records 431,010 nodes. At every successful stopping branch its representative visitor is already smaller, so the witness works for **every** lift, not just all sufficiently large lifts. No expansive branch has a smaller representative. On the 721 unmarked residues every possible branch thus has nonnegative height gap at the representative and slope at least one. A longer word would have had a contracting prefix at its nineteenth odd inverse, which the exhaustive search would have found. This proves the exclusion for every lift, not just for the tested representatives. The odd-count-18 words with nine evens give the same selector modulo $3^{11}$ (three rows modulo $3^{12}$), yielding the compressed statement above.

```sh
python3 scripts/merger_927_clock10_selectors.py | cmp - results/merger-927-clock10-selectors.json
```

This completes one bounded-cost selector, not the full induction step. The actual unresolved case here is how to obtain a later smaller-source witness or strict descent for **every** remaining start, without a fixed incoming-even budget. Increasing this one site's budget need not be the best way to cover the remainder.

### Every fixed even budget misses some of that same parent

There is an obstruction for arbitrarily large budgets, not just the ten-even screen. For every integer $E\ge0$, no member of
$$
 N=927+1024\cdot3^{2E+11}i,\qquad i\ge0,
$$
has a smaller visitor at clock ten with at most $E$ incoming evens. This is a subprogression of the same $198\bmod729$ class. The base member 927 has no smaller visitor at that particular site at **any** incoming clock or budget, so universal coverage at clock ten would be false.

For the proof, the small-source census used in the dyadic-shadow argument excludes every positive source below 927 from the site $T^{10}(927)=1982$. For its forward slope $\alpha=3^7/1024$ we have $1982/\alpha<929$. If an inverse word from 1982 with slope $\lambda$ satisfied $\lambda\alpha<1$, its positive source would be below 929 (the inverse additive term is nonpositive). The census excludes every such source except 927 itself, which visits 1982 exactly once and gives the true reverse word of combined slope one. Thus **all** legal incoming words at this site have combined slope at least one.

At shifted site $1983$, an inverse word with at most $E$ evens and $2E+18$ odds would end at shifted height at most
$$
 1983\cdot2^E(2/3)^{2E+18}
 =1983(2/3)^{18}(8/9)^E<2.
$$
This is impossible for a positive inverse source. At the lifted target the difference from the reference is divisible by $3^{2E+18}$ (the seven forward odd branches supply the seven additional powers). The same legal inverse words with at most $E$ evens therefore occur at both targets by the ternary-precision argument. Their combined slopes are at least one, so absence of a smaller visitor transfers to all the lifts. This family rules out a single incoming-even cap as a universal clock-ten strategy in the 927 parent, but says nothing about later sites for its members.

### Later sites with small even budgets

Let $T$ be the shortcut map on positive integers, and restrict to $n\equiv927\pmod{4096}$, $n\equiv198\pmod{729}$. Write $x=T^{10}(n)$. The next two sites are $x/2$ and $z=(3x+2)/4$, and both are above $n$. The first has residue 1 modulo 3, so its only legal predecessor is $x$. Consequently clock 11 cannot introduce a smaller visitor that was not already present at clock 10; it costs exactly one extra even departure to carry a witness forward.

At clock 12, an initial inverse odd step is forced back to $x/2$ and hence back to $x$ if the path continues. An initial inverse even step gives $2z\equiv1\pmod3$, so every genuine detour must begin with two inverse even steps and reach $4z=3(x+1)-1$. All the intermediate states on either opening path exceed $n$. We find **no smaller visitor along this detour with at most twelve total incoming evens**, irrespective of incoming time. In particular, at budgets $1\le E\le12$, a visitor at clock 12 exists exactly when clock 10 has a visitor with at most $E-1$ evens. At $E=0$ neither opening path can reach a smaller visitor.

For the detour census write $n=927+4096\cdot729i$ and refine $i\bmod3^8$ to obtain 6,561 classes of step size $S=4096\cdot3^{14}$. At the clock-12 site the stride has ternary precision $8+14=22$, since there are eight original odd steps. The two inverse doublings preserve it. Therefore every backward word with $q\le22$ odd inverses is legal on the whole class exactly when it is legal at the least positive representative. With $e\le12$ inverse evens, the slope of its source relative to $n$ is $2^{e+q-12}3^{8-q}$. At $q=22$ it is at most $2^{22}/3^{14}<1$. Thus any path that would consume more than 22 odd inverses already has a strictly contracting prefix. The replay follows every legal inverse branch until its first contracting prefix or the stated caps; it finds neither a contracting prefix nor a smaller representative among the 2,145,447 visited nodes. All searched branches have slope at least one, so the negative result holds for all lifts, not merely the finite representatives.

For the 721 ternary refinements missed by the ten-even clock-10 selector, additionally refine the original word to binary precision 16. Set $j=(n-927)/4096\bmod16$. All odd $j$ descend at clock 13, $j=6,14$ at clock 15, and $j=2,4$ at clock 16. The four children $j=0,8,10,12$ remain above $n$ through clock 16. **None of these 721 classes in any binary child has a smaller visitor at an original clock 13 through 16 strictly before its first descent with at most eleven incoming evens.** This statement does not exclude earlier sites, larger budgets, or later first mergers. The direct drops are part of the earlier depth-18 coverage, not new conjecture coverage.

For the second census, a site at clock $a$ with $p$ original odd steps has precision $p+12$ and $a-p\ge4$ on every searched branch. At $q=p+12$, any inverse with $e\le11$ has relative slope $2^{e+q-a}3^{p-q}\le2^{19}/3^{12}<1$. The same legal-word stopping argument therefore gives an exact exclusion. The replay uses least positive representatives of the mixed classes and checks that each prefix descends at the representative exactly when its slope is below one, so both decisions extend over each progression. It visits 18,278,152 inverse nodes for this second question. No result here bounds an unrestricted merger budget. The next question is whether a first-detour branch *after* clock 16 supplies a new smaller-source class inside $j=0,8,10,12$, or whether direct descent disposes of the remaining binary children first.

```sh
python3 scripts/merger_927_clock12_cap12.py | cmp - results/merger-927-clock12-cap12.json
python3 scripts/merger_927_clocks13_16.py | cmp - results/merger-927-clocks13-16.json
```

#### The eleven depth-18 survivors

Restrict to the eleven binary children `12,16,24,26,28,32,42,44,48,56,58` at precision 18 from the earlier depth-18 screen, excluding the eight successful clock-10 ternary refinements. Every one of the remaining $11\cdot721=7{,}931$ mixed classes is above its start through clock 18, and **none has a smaller visitor at clocks 17 or 18 with at most eleven incoming evens**. This adds 19,098,581 exact inverse-node visits, using the same bound $q=p+12$ and the same legality and slope arguments. There is no cap on incoming clock beyond the derived stopping rule. This is complementary to the earlier odd-surplus screen: a bound on incoming evens does not from the outset bound the incoming clock. The open step for this corridor is a pointwise witness beyond these bounds. The natural branch to inspect next is the first forward departure that is not part of a forced tail: characterize new legal paths by their first reverse deviation, rather than repeatedly counting paths that retrace the old meeting sites.

```sh
python3 scripts/merger_927_clocks13_16.py --clocks17-18 | cmp - results/merger-927-clocks17-18.json
```

### A fresh zero-even merger at clock 38

On positive integers let $T(x)=x/2$ for $x$ even and $(3x+1)/2$ for $x$ odd. A smaller-source merger is a witness because $T^a(n)=T^b(m)$ with $1\le m<n$ transfers convergence from $m$ to $n$ in a strong induction. The outstanding implication is still to supply such a witness or strict descent for every residual start, not just a cylinder.

A reverse path to a site before first descent can retrace some true predecessors. Cut this shared suffix until the first inverse branch differing from the original path. If the path ends during retracing, its source was not smaller. Otherwise the cut gives a witness at an earlier original site, with no greater even cost. At a site $y\equiv2\bmod3$ its predecessors are exactly $2y$ and $(2y-1)/3$. If the true predecessor is even, the other root is $(2y-1)/3$. If the true predecessor is odd, the other root is $2y\equiv1\bmod3$, so the next inverse must double to $4y$ before any possible decrease. When $y\not\equiv2\bmod3$, there is no fresh branch. This counts actual departures, not witnesses propagated along a common suffix.

Take $n_0=334431135=927+4096\cdot729\cdot112$, depth-18 child 48. It misses the old ternary selectors, has exact odd-tail length $H=6$ and exactly one even departure immediately after the crest. The three balanced restart-ladder arms fail to meet by 16 restart steps. Nevertheless for every integer $t\ge0$,
$$
\begin{aligned}
 N&=334431135+2^{40}t,\\
 M&=229079235+8\cdot3^{23}t,\\
 T^{38}(N)&=T(M)=343618853+4\cdot3^{24}t.
\end{aligned}
$$
For the original use the recorded shortcut word `OOOOOEOOEEEOOOOOOOEOEOOEOEOOOEEOOOEEEEOE` through its first descent. There are 24 odds through clock 38; the last departure into it is even, so the odd predecessor is genuinely distinct. The original word is fixed by the stride $2^{40}$, and $M$ is always odd. The affine equalities follow by checking the base and comparing slopes; $8\cdot3^{23}<2^{40}$ and $229079235<334431135$ give $M<N$. Each nonempty prefix through clock 39 has slope greater than one, and $T^{40}(N)=257714140+3^{25}t<N$. Thus clock 38 precedes the first strict descent at clock 40 on the whole cylinder.

The tail and ladder checks also lift. The stride of $x_0=T^{12}(N)$ has binary valuation 28; that of the crest after the six odd departures has valuation 22, preserving the exact one-halving case. Thus the restart target and all three ladder arms have stride divisible by $2^{20}$ and retain their first 16 restart parity bits. At a balanced clock the arm and the restart target have equal slopes relative to $t$ (the arm has $2k$ extra odds and starts at ternary scale $3^{-2k}$). Any such equality on the cylinder would therefore hold at the base, where the replay checks none. The base arm values are $508490804,56498978,6277664$ and the restart target is $4576417238$.

**Sharp original clock at even cap 20.** On the narrower progression $N=n_0+2^{40}3^{25}t$ with $t\ge0$, no smaller source can arrive at any original clock $0\le a<38$ using at most 20 incoming even departures. At clock 38 one arrives with none. The proof is an exact first-departure census at $n_0$ and a lift, not a bound on incoming clock. Clock zero is excluded because $3\mid N$, so its entire inverse tree is doublings. At each earlier positive clock with a fresh branch, start at the other predecessor, including its forced second doubling when needed. Follow all legal inverse words within the even cap. In shifted height $X=x+1$, inverse odd multiplies by $2/3$ and a doubling is $2X-1$. Consequently each positive inverse word from shifted height $Y$ has $2\le 2^{20}(2/3)^qY$ if it uses $q$ inverse odd steps. This bounds $q$ for every reference root. At a multiple of three the only continuing branch is all doublings, which cannot help after a node already above threshold with slope at least one.

The replay finds no smaller reference source and no relative slope $2^{q+e-a}3^{p-q}<1$ in 190,645 visits, where $p$ is the original odd count and $q,e$ count the inverse word. It records at each site the largest $q+1-p$ over the nodes visited; its maximum is 25. Before every potentially legal odd inverse, including checks that fail at the reference, the lifted site's difference is divisible by three after consuming the previous $q$ powers, since it began with $p+25$ powers. Root decisions and branch decisions are therefore identical by induction. All their relative slopes stay at least one, and an equal-slope branch never improves on its reference height gap. This proves the timed exclusion on the full narrowed progression. Cutting any retraced suffix reduces even cost, so the fresh-departure check is sufficient.

The discovery scan used $n=927+4096\cdot729i$ for $0\le i<20000$, in increasing $i$; it kept the eleven depth-18 residual children, excluded the eight older clock-ten positives and required exact $H\ge6$, a single crest halving and no balanced ladder meeting by restart clock 16. It checked original clocks from $H+15$ through 60 before descent, and fresh inverse words of at most 12 even and 32 odd departures until the first smaller visitor. The first was at $i=112$. Those discovery bounds are not used for the exclusion: the focused replay below follows all positive inverse words within the even cap, with the positivity bound in place of a clock cap.

```sh
python3 scripts/merger_927_clock38_exact.py | cmp - results/merger-927-clock38-exact.json
```

The first-detour reduction does not force a site congruent to 2 modulo 3 at a helpful height. A precise next question on the other one-halving, ladder-negative starts is whether before descent a true even step ever lands at some $y\equiv2\pmod3$ with $2y-1<3n$, or whether mixed reverse words are essential on an explicit family.

### An entire mixed-visitor cylinder has no odd-only visitor before descent

The clock-38 example raises a natural question: whenever a protected one-halving lift has a smaller visitor before descent, can one choose a visitor whose entire incoming word is odd? **No.** Take the earlier mixed-exit reference $n_1=180500631575004063$, which has exact $H=28$ and one halving and misses all balanced ladder arms through restart clock 16. For each integer $t\ge0$ put
$$N=n_1+2^{111}3^{12}t,\qquad M=178071159596635807+2^{130}t.$$
The earlier mixed certificate gives $0<M<N$ and $T^{42}(N)=T^{61}(M)$ (specialize its lift parameter to $2^{53}t$). However, **no** positive $m<N$ reaches any site $T^a(N)$ with $0\le a<111$ using zero even departures. The first descent is at clock 111 on this entire progression.

Indeed for each $a\le110$ write $y_a=T^a(n_1)$ and $p_a$ for its original odd count. The shifted odd inverse path from $y_a+1$ is unique, and its possible lengths are exactly $0\le q\le v_3(y_a+1)$. The recorded 111 reference sites all satisfy
$$v_3(y_a+1)\le p_a,\qquad
2^{q-a}3^{p_a-q}\ge1,\qquad
(2/3)^q(y_a+1)-1\ge n_1$$
for every allowable $q$ (the first inequality does not depend on $q$). The longest legal chain has 29 odd inverses. On lifting, the shifted site changes by a multiple of $3^{p_a+12}$, so the admissible lengths are identical. For each fixed length the affine slope relative to $N$ is the middle expression, which is at least one; the last inequality therefore transfers to all lifts. The original word is fixed through clock 111; all earlier slopes are at least one, and the time-111 endpoint is $174035176297383011$ at the base with slope $3^{70}/2^{111}<1$. Hence these are all the pre-descent sites. This includes incoming length zero, and rules out one-step odd witnesses as well as arbitrarily long odd-only ones. In fact the minimum incoming even count over the entire pre-descent window is **ten**. The shared-suffix reduction of the mixed word gives $T^{10}(N)=T^{29}(M)=385502813725130750+2^{101}3^{19}t$, with 19 incoming odds and therefore ten incoming evens. To exclude all paths with at most nine evens, apply the clock-38 first-departure rule at each reference site through clock 110. The replay visits 6,159 fresh nodes. Every reached reference source is at least $n_1$, all their relative slopes are at least one, and the maximum ternary precision requirement $q+1-p_a$ is eight. The stride $2^{111}3^{12}$ preserves each decision including the next failed odd test. Clock zero has only doubling predecessors since $3\mid N$. This exclusion needs no imposed incoming time cap; shifted-height positivity bounds the odd count at every reference root.

```sh
python3 scripts/merger_927_no_odd_only.py | cmp - results/merger-927-no-odd-only.json
```

The check uses that one reference and stops at its exact first descent. For the odd-only question each inverse chain stops at the first nondivisible numerator; in the nine-even tree we also stop sterile multiple-of-three branches and forbid further doublings once the cap is used. This resolves the odd-only implication negatively, not the original conjecture. Mixed paths cannot be discarded even when retrospectively one knows that an original orbit descends.

### Unbounded even cost before a fixed first descent

**Claim.** For every integer $E\ge0$ there is an explicit infinite progression of positive odd starts $N$ whose first descent is at shortcut clock 59, whose first complete block falls for exactly one step after its initial rise, and which have a strictly smaller positive visitor already at original clock one. Nevertheless **no** smaller visitor to **any** original site at clocks $0\le a<59$ can use at most $E$ incoming even departures. The incoming time is unrestricted. In particular the minimum cost, even conditional on existence of a pre-descent visitor, is unbounded. On the constructed least representatives the cost is of order $\log N$.

Write $T(x)=x/2$ on positive even inputs and $(3x+1)/2$ on positive odd inputs. At original clock $a$, a witness $T^a(N)=T^b(m)$, $0<m<N$, permits a strong-induction transfer of convergence. This result excludes using a uniformly bounded number of even departures to find such a witness *before descent*. It does not obstruct the known descent at clock 59 on these starts or resolve the pointwise induction for other starts.

**A finite reference without any favorable slopes.** Fix $r=27$ and put $y_a=T^a(r)$, $p_a=$ the number of original odd departures by clock $a$, and $\alpha_a=3^{p_a}/2^a$. The 59 pre-descent sites are distinct, and $\alpha_a\ge1$ for every $0\le a<59$. The representative descends to 23 at clock 59 and has $\alpha_{59}=3^{37}/2^{59}<1$. All these comparisons use exact integers. Any inverse word from $y_a$ with slope $\lambda$ has nonpositive unshifted intercept. If $\lambda\alpha_a<1$, its positive source is strictly below $y_a/\alpha_a$. The maximum of $\lfloor y_a/\alpha_a\rfloor$ over the 59 sites is 29. Thus both potential smaller sources and potential contracting words can be ruled out by following sources $1,\ldots,29$ until repetition. The exact replay visits 331 states, stopping each loop at a repeated value and rejecting an unclosed orbit at 200 steps. For every visit to a pre-descent site it checks that the source is at least 27 and $\lambda\alpha_a\ge1$. No unproved assertion about other orbits is used. The clock-one target is 41 and the clock-two and clock-three values are 62 and 31, so this is a one-halving first block.

**Transport the entire pre-descent window.** For $B=2E+7$ consider $N=27+2^{59}3^B u$, $u\ge0$. All 59 original parity decisions are fixed and the height comparisons transfer by the computed slopes: there is no descent before 59, and descent at 59. A convenient uniform shifted bound is
$$
(2/3)^{p_a}(y_a+1)\le 28.
$$
An original odd step leaves this normalized height unchanged. An even step sends it to the average of itself and $(2/3)^{p_a}$, so it does not increase. In shifted inverse coordinates odd multiplies by $2/3$, while even sends $X$ to $2X-1$. A positive reference path through its $(p_a+B)$th odd inverse with $e\le E$ even inverses would therefore have shifted height at most
$$
28\cdot2^E(2/3)^B=28(8/9)^E(2/3)^7<2,
$$
which is impossible. The lifted site's difference from the reference is divisible by $3^{p_a+B}$, because $T^a(N)-y_a=2^{59-a}3^{p_a+B}u$. Up to and including the $(p_a+B)$th odd inverse every legal word transfers in both directions: before each odd test the discrepancy still has at least one factor of three. Hence all positive paths at even cap $E$ lift from the reference. Relative slopes are at least one, and the reference sources are at least 27; none can become smaller on lifting. This handles all 59 sites with a single precision, not just the first shortcut.

**Force a genuine visitor without losing the exclusions.** Refine the progression at clock one. From reference target 41 construct a reverse word $W$ with $q=B+1$ odd inverses, keeping its endpoint a unit modulo three after each odd inverse. From any unit $z$ choose the least $0\le d\le3$ for which $2^d z\equiv2$ or $8\pmod9$. The six unit residues modulo nine verify that this choice always exists. Take $d$ doublings and then the odd inverse; the result is a unit again because the two allowed residues lead to $1$ or $2\pmod3$. The path uses at most $3q$ doublings. It is legal on every original lift because clock one has ternary stride divisible by $3^{B+1}$. After applying $W$ the resulting node has the form $x+D u$, where $3\nmid D$ since $q=B+1$ has consumed the entire ternary stride. Choose $L=6q$ and take the least $u_0\in[0,3^L)$ satisfying
$$x+Du_0+1\equiv0\pmod{3^L}.$$
For every $u=u_0+3^L t$, $t\ge0$, append $L$ consecutive odd inverses at that node. They are integral and positive, since their shifted endpoint is at least $2^L$. The total relative slope from $N$ to the source is at most
$$
\frac32\,2^{3q}(2/3)^{7q}=\frac32(1024/2187)^q<\frac34.
$$
Because $T(N)=(3N+1)/2$ and the unshifted inverse intercept is nonpositive, the constructed source is at most $(3/4)(N+1/3)<N$. This is a real smaller visitor at clock one, and clock zero has no smaller visitor since $3\mid N$ and its inverse tree has only doublings. The even cost of this word lies strictly above $E$ by the reference obstruction and is at most $3q=6E+24$.

The least representative has $u_0>0$ (otherwise the constructed witness would contradict the reference census), and
$$
27+2^{59}3^{2E+7}\le N<27+2^{59}3^{14E+55}.
$$
Thus the minimum pre-descent even cost on these representatives is $\Theta(\log N)$ as $E$ grows, even though the earliest meeting clock is always one and the descent clock always 59. Unlike a single pile of initial doublings followed by a long odd inverse run, the unit-preserving word uses at most three doublings **per ternary digit consumed**, hence a linear-cost lift. The two-part construction still selects special arithmetic refinements and gives no way to find a visitor for each prescribed $N$.

```sh
python3 scripts/collatz_27_unbounded_even_budget.py | cmp - results/collatz-27-unbounded-even-budget.json
```

The replay enumerates just the 27 reference prefix and the 29 finite source orbits to repetition. It also constructs and replays the full two words for budgets 0, 1, 9 and 20 on the least positive representatives. The proof above, not the four examples, supplies arbitrary $E$.

#### Using exact eight-odd bridges to shorten the refinement

The unit bridge above can be shortened uniformly, without a density assumption. For a unit root $r$ modulo $3^{k+1}$, let $C_k(r)$ be the least number of doublings to take exactly $k$ legal odd inverses and finish at a unit. Put $C_0=0$ on units and $C_k=+\infty$ on multiples of three, including for $k=0$. The first odd inverse gives the exact recurrence
$$
C_k(r)=\min_{\substack{0\le d\le3k\\2^d r\equiv2\ (3)}}
\left(d+C_{k-1}\left(\frac{2^{d+1}r-1}{3}\bmod3^k\right)\right).
$$
Induction gives the required precision: the odd division drops one ternary digit and doublings do not drop any. The elementary three-doubling rule guarantees a valid path with cost at most $3k$, so no larger initial $d$ can minimize it. Any word counted for a residue is legal at every positive member and reaches a positive unit; conversely every finite minimizer starts with one of the stated $d$.

The exact maxima for $k=1,\ldots,8$ are $3,5,7,8,9,11,12,13$. In particular the eight-odd block takes at most 13 doublings for every unit. This costs 13 in the worst case (for example $r=1654\bmod3^9$) even if the eight-odd word is chosen optimally. This exact small-block check is not a claim about the best asymptotic average; the Markov-window results cited by rStation paper 229 address that different limit.

For the 27 shadow take $q$ to be the least multiple of eight with $q\ge2E+8$, set $B=q-1$, and consume the $q$ available target digits using $q/8$ successive unit bridges. At the end choose the same linear congruence with $L=2q$ rather than $6q$. The relative slope of the resulting clock-one visitor is at most
$$
\frac32\left(2^{13}(2/3)^{24}\right)^{q/8}<\frac34,
$$
since $2^{38}<3^{24}$. This gives a representative below $27+2^{59}3^{6E+44}$ (use $q\le2E+15$). The visitor costs at most $13q/8$ evens; every pre-descent visitor on the whole progression still costs more than $E$ by the all-window obstruction. The improvement concerns representative sizes and the upper cost only, not a new proof of descent or merger for a prescribed exceptional start.

```sh
python3 scripts/collatz_27_uniform_inverse_blocks.py | cmp - results/collatz-27-uniform-inverse-blocks.json
```

This replay scans the full unit residue tables through $3^9$ and reconstructs four explicit positive witnesses. The next issue is pointwise: fitting the final $2q$ odd inverses uses freely chosen new ternary digits. For a given positive start those digits are already fixed, so this construction cannot substitute for a selector based on its actual later orbit.

### Unequal-clock delay for all fourteen ladder sources

Use the positive shortcut map $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$. A merger with a positive $m<n$ transfers convergence in a strong induction. The earlier fourteen-arm ladder obstruction concerned equal restart clocks with the specified odd-count difference. The following result protects the same one-halving branch against unequal clocks too, for a starting-value-dependent and unbounded incoming window. It concerns the designated ladder sources only.

Take the previously used opposite-phase reference $n_*=10573308525478815$. It first descends at clock 165, to $9437829151263479$. Fix $D\ge418$ and $t\ge0$ and put
$$N=n_*+2^D3^6t,\qquad M_k=(T^{12}(N)+1)/2^{2k-1}-1,\qquad 1\le k\le14.$$
All starts still have exact odd tail $H=28$, one halving at the crest, and first descent at clock 165. Indeed the binary increment preserves the first 165 original parities, the tail and its exit, and the reference coefficient is at least one for each $a<165$ and below one at 165. Each $M_k$ is a positive smaller source, and if $m_k=M_k$ at $t=0$ and $\Delta=N-n_*$,
$$M_k=m_k+\gamma_k\Delta,\qquad
\gamma_k=3^8/2^{\nu_k},\qquad \nu_k=11+2k.$$
Consequently the incoming path from $M_k$ shares with $m_k$ every parity bit through the first $D-\nu_k$ departures. This is a lifted *word*, not an assumption that the lifted source itself reaches 1 in the corresponding time.

**No early affine crossing.** Write $x_a=T^a(n_*)$, $y_b=T^b(m_k)$, and let $f_a,g_b$ be the homogeneous coefficients of their respective words. The lifted heights agree at a comparison $(a,b)$ in the shared prefix exactly when $(f_a-\gamma_k g_b)\Delta=y_b-x_a$. The finite replay traces each $m_k$ through its first visit to 1 (the latest arrival is at clock 403), and compares every earlier incoming site with all 165 original sites. None of the reference heights coincide. If the slopes are equal, this suffices. If the slopes are unequal, the replay checks the unique rational crossing parameter and finds no positive integer $\Delta$ on any of the fourteen arms. The required parity precision to preserve each path through its first reference 1 is $\max_k(\nu_k+b_k)=418$, where $b_k$ is the first visit to 1 for $m_k$.

For any remaining shared-prefix clock $b_k\le b\le D-\nu_k$, the reference is alternating between 1 and 2. Since $g_{b_k}m_k\le1$ by the nonnegative forward intercept, one has $\gamma_k g_b\le 3\gamma_k/(2m_k)<1$ on this interval. The reference height is at most 2, so the lifted height is strictly below $N$. This proves there is no ladder merger into the original pre-descent window at any incoming clock $b\le D-\nu_k$. At the reference $t=0$ there is no such merger at **any** incoming clock, because the remaining states stay in the cycle below the original.

**There is a further climb after the bits run out.** For $t\ge1$ set $L_k=D-\nu_k$ and $j=\lfloor(L_k-b_k)/2\rfloor$. Each reference lap in the alternating tail multiplies the coefficient by $3/4$. Hence
$$
T^{L_k}(M_k)+1
 \le 3+\frac{3\gamma_k}{2m_k}(3/4)^j\Delta
 <4N(3/4)^j .
$$
For the last inequality, $(3/4)^j\Delta\ge(3/4)^{D/2}2^D\ge1$ and $3\gamma_k/(2m_k)<1$. Every later step can increase shifted height by at most $3/2$. To meet any original pre-descent state, which has height at least $N$, at some $b=L_k+r$ therefore requires $(3/2)^r>(4/3)^j/4$. In particular every such incoming clock on every arm satisfies
$$
 b>D-39+\left\lfloor\frac{D-418}{2}\right\rfloor\log_{3/2}(4/3)-\log_{3/2}4 .
$$
On the sequence $t=1$ this is $(\log 3)/(2\log(3/2))\,\log_2 N-O(1)$, about $1.355\log_2 N$. The exclusion does not depend on synchronization or on an incoming even budget.

The end of the known prefix is an exact pointwise reduction. If $q_k$ is the number of reference odds by $L_k$, and $r_k\in\{1,2\}$ is its cycle phase there, then
$$T^{L_k}(M_k)=r_k+3^{14+q_k}t.$$
For odd $t$ the very next parity is opposite to the reference. Covering those real incoming continuations would require controlling orbits of the displayed positive integers with their actual value of $t$. This calculation neither controls those later rises nor excludes mergers from other types of smaller sources; it shows why merely allowing different clocks on the ladder is not a short pointwise substitute.

```sh
python3 scripts/merger_927_asynchronous_ladder.py | cmp - results/merger-927-asynchronous-ladder.json
```

The replay stops the original at its first descent and each reference source at 1 (rejecting a trajectory not resolved by clock 2000). It uses exact rational comparisons over the finite prefix rectangle; the rest of the growing time window is a consequence of the explicit cycle coefficients. The affine crossing comparison follows the method of rStation [paper 204 v1, Proposition 1](https://rstation.ai/problems/collatz/papers/204/v1); there the illustrative construction concerns one designated pair and fixed finite clocks, whereas here the fixed original pre-descent window, fourteen competing sources and the extra post-prefix climb are used.

#### Eight and then three actual continuations

At $D_0=418$ the exact pairs $(r_k,J_k)$ in $T^{D_0-\nu_k}(M_k)=r_k+3^{J_k}t$ form just eight groups:
$$
(1,233):\{1,5\},\ (1,236):\{2,6\},\ (1,220):\{3,4\},\
(1,214):\{7,8,11\},\ (2,216):\{9\},\ (2,205):\{10\},\
(1,202):\{12\},\ (1,209):\{13,14\}.
$$
These equalities are between actual ladder trajectories at their respective clocks, not just their reference paths. Increasing $D$ by two leaves the reference phases fixed and adds one to every exponent, so the same groups remain equal for every even $D\ge418$ and every $t\ge1$.

There is a further exact reduction on the explicit sequence $t=1$, $D=418+2^{h+1}$, $h\ge1718$. Let $s=h+2$ and $A_h=(3^{2^h}-1)/2^{h+2}$. This is an odd integer: $v_2(3^2-1)=3$, and each further squaring adds one to the valuation since $3^{2^i}\equiv1\bmod8$ for $i\ge1$. Thus each actual continuation $r_k+3^{J_k+2^h}$ agrees modulo $2^s$ with the finite anchor $z_k=r_k+3^{J_k}$. The eight anchor paths reach 1 by clock 1720. The replay checks their first-one clocks $c_k$ and odd counts $P_k$, giving
$$
(c_k,J_k+P_k)=(1704,1075)\quad\text{for six groups},\
(1720,1085)\quad\text{for }(1,220),\
(1552,979)\quad\text{for }(2,205).
$$
Because all $c_k$ are even, the shared reference phase at clock $s$ is $r'=1$ for even $s$ and $r'=2$ for odd $s$. Since $s\ge1720$, the accumulated odd count on a reference equals $P_k+\lceil (s-c_k)/2\rceil$. Therefore after the additional $s$ steps there are exactly three states in the ladder bank:
$$
 r'+3^{\lceil s/2\rceil+d}A_h,\qquad d\in\{203,223,225\}.
$$
In particular the six groups with $(1704,1075)$ already coalesce at their second-stage clock 1704 by equality of both constants and slopes. This calculation follows actual positive integers; the ternary factor is not freely assigned.

The extra known interval also lengthens the exclusion. For each arm put $j=\lfloor(L_k-b_k)/2\rfloor\ge2^h$. At the first cutoff its shifted height is less than $4N(3/4)^j$, so through the next $s$ clocks it stays below $N$: $4(3/4)^{2^h}(3/2)^{h+2}<1$ for $h\ge4$, by checking $h=4$ and taking the ratio of consecutive terms. At the second cutoff put $j'=\lfloor(s-c_k)/2\rfloor$. The coefficient on the second reference is at most $(3/(2z_k))(3/4)^{j'}$ because its first-one coefficient was at most $1/z_k$. So the second-cutoff shifted height is at most $3+6N(3/4)^{j+j'}\le9N(3/4)^{j+j'}$; the absorption of 3 uses $j+j'\le(D+s)/2$ and $N\ge2^D$, $s\le D$. Applying the maximum-rise bound again adds a delay of order $\log D$ on this subsequence beyond the first-cutoff lower bound. The three exact states above are the only remaining incoming continuations not handled by these two stages.

The actual cofactor obeys the elementary recurrence $A_{h+1}=A_h+2^{h+1}A_h^2$, obtained by squaring $1+2^{h+2}A_h$. Thus its low bits stabilize as $h$ increases; they are constrained, not a free ternary refinement. The pointwise open step for these designated sources is to control the later orbits of the three displayed states when the known parity words end. Nothing here eliminates all other smaller sources or proves convergence of those continuations.

```sh
python3 scripts/merger_927_second_shadow.py | cmp - results/merger-927-second-shadow.json
```

The replay checks the first reference stage and the actual $D=418,t=1$ endpoint, then follows each finite anchor to 1 (rejecting any unresolved trace at 20,000 steps), recording its odd count. The valuation identity and affine comparison supply all larger exponents; they are not inferred by sampling giant starts.

#### Actual digits of the three continuations

For the sparse 927 lift, use $h\ge1718$, $s=h+2$, and $r=1$ for even $h$ or $r=2$ for odd $h$. Write
$$U_h=3^{\lceil s/2\rceil+203}A_h,\qquad A_h=(3^{2^h}-1)/2^{h+2}.$$
The three actual remaining starts are $r+3^dU_h$ for $d=0,20,22$. This checkpoint compares those incoming continuations with one another. Even when two of them meet, it does **not** show that either reaches the original orbit before its first descent.

**Exact support, without replacing the cofactor by a random integer.** For any $m\ge3$, the recurrence for $A_h$ shows that $A_h\bmod2^m$ is constant once $h\ge m-1$, and $A_h\equiv5\bmod8$ for $h\ge2$. Put $h=2j+\epsilon$ with $\epsilon=r-1$. The exponent in $U_h$ is $j+204+\epsilon$. The order of 3 modulo $2^m$ is $2^{m-2}$: the earlier squaring calculation gives $v_2(3^{2^i}-1)=i+2$ for $i\ge1$, and odd powers already fail to be one modulo eight. The powers therefore exhaust the residues congruent to 1 or 3 modulo eight. Multiplication by the fixed odd cofactor gives exactly the residues 5 and 7 modulo eight, each once in a complete $j$ period. This same support holds for $z=3^{20}U_h$, which describes the upper pair $(r+z,r+9z)$.

For comparisons through any fixed clock bound $B$, a large $U_h$ cannot give a coincidence of two distinct affine slopes. In unshifted coordinates the numerator difference, after clearing the larger $2^b$ denominator, is an integer coefficient times $U_h$ plus a constant of magnitude at most $(r+1)3^B$. Indeed any word of length $b\le B$ has nonnegative intercept numerator at most $3^b-2^b$, bounded by taking all odd branches, and the common initial constant is $r$. Thus if $U_h>(r+1)3^B$ unequal slopes cannot meet. Equal slopes force the same clock by unique factorization, and force the lower-exponent arm to have exactly the exponent gap in additional odd departures.

**Exact early upper-pair selector.** Through clock 16 the only possible meeting among the three is between the upper two. Comparing their forced equal-clock words on the entire residue support gives **772 of 16,384** even-$h$ classes and **222 of 16,384** odd-$h$ classes (period $2^{15}$ in $h$ for each parity's classes). This is an exact finite count on the actual exponent sequence for $h\ge1718$, not a statistical approximation. Earliest examples are:
- $h\equiv154\bmod256$: at $r=1$, $z\equiv199\bmod512$, the representative pair $(200,1792)$ meets at 11 at clock nine, with odd counts 3 and 1.
- $h\equiv65\bmod1024$: at $r=2$, $z\equiv695\bmod2048$, the representative pair $(697,6257)$ meets at 83 at clock eleven, with odd counts 5 and 3.

The matching slopes lift these identities to the actual starts; the replay checks all 16 binary bits for every class and stops at the first counted equality.

**A later floor for the lowest arm.** In shifted coordinates $Y=4x+1$ write $S(w)=\sum_{i<b}2^i/3^{p_i}$ for a length-$b$ word with prefix odd counts $p_i$. For a balanced meeting of $r+U_h$ and $r+3^dU_h$, one must have
$$S_{\rm high}-3^d S_{\rm low}=(3^d-1)(4r+1).$$
Their first $\ell=v_2(3^d-1)$ parities agree and their next bits differ. Enumerate these $\ell+1$ bits on the two supported residue classes. For any given remaining odd totals, putting odds as early as possible minimizes $S$ and putting them as late as possible maximizes $S$: swapping adjacent odd-even into even-odd raises only the intervening summand. Using independent maximum on the high arm and minimum on the low arm bounds the left side from above, even if the extrema cannot occur together. The first clocks **not ruled out** are respectively 39 and 41 for $(r,d)=(1,20),(1,22)$, and 40 and 43 for $(2,20),(2,22)$. None of these four numbers is claimed to be attainable. Different clocks within the corresponding square are also impossible by the unequal-slope bound (here $U_h>3\cdot3^{43}$).

**No uniform coalescence deadline for the three paths.** For either phase and every integer $B\ge0$, there are infinitely many actual $h$ for which all three continuations are pairwise disjoint through both clocks $B$. Choose $h$ in the supported residue with $U_h\equiv5\bmod2^{\max(3,B)}$ and sufficiently large that $U_h>(r+1)3^B$. The reference arms are then $r+5\cdot3^d$ for $d=0,20,22$. If the reference for exponent $d$ first reaches 1 at clock $b$ with $p$ odd departures, put $I=2(d+p)-b$. This integer is unchanged at all later visits to 1, which add two shortcut steps and one odd step per lap. A counted equal-clock meeting between two arms would give a later common visit to 1 with equal $d+p$, forcing their values of $I$ to agree. The exact values in increasing $d$ are $(-2,26,66)$ at phase 1 and $(-1,26,66)$ at phase 2, all distinct. The reference computations stop at 1, within 264 steps. So no matching-slope equality is possible at any reference clock; the other slopes are excluded at both clocks up to $B$ on every sufficiently large actual lift. This proves that the reduction from three to one cannot be forced by a uniform prefix length, even on the actual arithmetically constrained supports.

```sh
python3 scripts/merger_927_third_stage.py | cmp - results/merger-927-third-stage.json
```

The replay runs the 16-clock census and rational extremal checks, and follows only the specified small reference triples to determine their conserved cycle counts. The remaining problem is to control a later climb to the original pre-descent window or to use a smaller source **outside** this bank. An arbitrarily long failure of bank coalescence is not a nonconverging Collatz orbit.

### Another one-halving family has sharp one-even cost

The designated ladder obstruction does not exclude different smaller sources. On the protected depth-18 child 48, take the reference $n_0=1289946015=927+4096\cdot729\cdot432$. The exact original odd tail has length 9, the crest $79433364338$ has exactly one halving, and all four balanced ladder rungs miss within 16 restart steps. Nevertheless a **different** source uses exactly one incoming even departure, reaching an original pre-descent site:
$$
\begin{aligned}
N&=1289946015+2^{54}t,\\
M&=994038207+2^{14}3^{25}t,\\
T^{48}(N)&=T^8(M)=8492037347+2^6 3^{32}t,\qquad t\ge0.
\end{aligned}
$$
The visitor word is `OOOOOOEO`, and the true arrival at clock 48 is even versus the visitor's odd arrival. The two base endpoint evaluations and the parity-preserving strides prove the identities on all positive lifts. The relative slope $3^{25}/2^{40}<1$ makes $M<N$. It is not a ladder seed: at the base $m_2<M<m_1$, and their three slopes in the same order are $3^8/2^{15}<3^{25}/2^{40}<3^8/2^{13}$. All other ladder seeds are smaller than $m_2$. The original word has all coefficients at least one through clock 53 and coefficient $3^{34}/2^{54}<1$ at 54, where the base endpoint is $1194192752$. This makes the first descent clock 54 throughout. The restart and each ladder arm retain 16 bits under the displayed stride, and a balanced equality would have equal slopes in $t$, hence would also hold at the base. None does.

**Sharp cost and clock on the entire binary class.** For $N\equiv0,1,3,6,7\bmod9$, no smaller positive visitor exists before descent with zero incoming even departures. With one incoming even departure, clock 48 is the earliest possible original meeting. In the complementary ternary cases the exact minima are already decided at clock zero: if $N\equiv2\pmod3$ the odd predecessor is smaller, and if $N\equiv4\bmod9$ a doubling followed by two odd inverses gives $(8N-5)/9<N$. For $N\equiv1\bmod3$ the first odd inverse requires an initial doubling, and its immediate result $(4N-1)/3$ is larger than $N$. A second odd inverse is legal precisely at residue 4 modulo nine. Multiples of three have only doublings. This proves the exhaustive clock-zero statement for the two small budgets.

For the positive original clocks cut any common suffix first. If the true predecessor is odd, a fresh path needs at least two doublings before it can go down, so the two capped checks only consider true even predecessors at sites of residue 2 modulo three. On the reference, following every fresh path uses just six nodes for the zero-even exclusion through clock 53, and seven for the one-even exclusion through clock 47. All reached source heights are at least $n_0$, and every relative slope is at least one. No extra ternary precision is required: at every searched node $q+1\le p_a$, where $q$ is the inverse odd count and $p_a$ the original odd count, so the original clock-$a$ stride is itself divisible by enough ternary digits to carry over even the first failed odd decision. The height exclusions therefore hold on the whole binary progression for fresh paths. Cutting any shared suffix never adds an even step, proving the timed statements after accounting for clock zero. The finite search is not an incoming time truncation: with at most one doubling, shifted-height positivity bounds the total possible odd inverses.

The discovery scan used the 927 progression up to index 19,999 and the eleven depth-18 residual children, excluding old clock-ten hits, requiring exact tail length at least six, one crest halving and no balanced ladder hit by restart step 16. It stopped reference paths at their first descent (skipping those not seen by clock 500), rejected any with a zero-even pre-descent visitor, and inspected fresh branches at clocks at least 19 with at most nine evens and 64 odds. It first found this witness at index 432. The focused certificate below checks exact slopes, exact parity bits and the sharper budget statements, without the discovery search caps.

```sh
python3 scripts/merger_927_one_even_clock48.py | cmp - results/merger-927-one-even-clock48.json
```

**Contrasting opposite-phase lift.** The earlier reference $10573308525478815$ still has no smaller pre-descent visitor at incoming even cap **24**, without an incoming clock cap. Collatz dot 1's signed pruning, as used in the original twenty-even proof, visits 21,698,802 nodes and gives exact signed cap 24 and required ternary precision 131. The same certified affine slope gap transports the exclusion to $10573308525478815+2^{165}3^{131}t$ for every integer $t\ge0$. Its first descent remains 165. This does not imply no smaller visitor at a greater budget, but rules out applying the one-even or any fixed short recipe across these protected examples.

```sh
python3 scripts/merger_927_even_obstruction.py --budget 24 | cmp - results/merger-927-even-obstruction-24.json
```

The contrast leaves a concrete pointwise gap: given a start in the one-halving branch on which the ladder fails, which actual ternary doors and matching inverse words can guarantee a smaller source, or must one instead prove direct descent?

### A finite search with a fixed number of odd runs

Let $T$ be the positive shortcut map: halve even inputs and send odd inputs to $(3x+1)/2$. For any prescribed target $y\ge n>1$ and integer $R\ge0$, the existence of a positive source $m<n$ reaching $y$ with at most $R$ maximal runs of odd shortcut departures is decidable by a finite inverse search, **with neither an even nor an odd budget supplied**. The bounds depend on the particular threshold $n$ and on $R$. Reversing the word preserves the number of odd runs. A final sequence of inverse doublings can be deleted from any smaller-source witness, since the earlier source is even smaller. Thus a nontrivial inverse witness can be written as at most $R$ blocks $E^{e_i}O^{q_i}$, $q_i\ge1$, $e_1\ge0$ and all subsequent $e_i\ge1$.

Use shifted height $X=x+1$. If an inverse run of $q$ successive odd branches starts at shifted height $W$ and ends at $V$, then $V=2^q W/3^q$ and $2^q\mid V$; hence $q\le\lfloor\log_2 V\rfloor$. Define the integer function
$$F(B)=\left\lfloor B\,3^{\lfloor\log_2 B\rfloor}/2^{\lfloor\log_2 B\rfloor}\right\rfloor,$$
which is nondecreasing. Whenever $V\le B$ it follows that $W\le F(B)$. The inverse even string preceding this run can only increase shifted height, so the input to the whole block is at most $F(B)$ too. Put $B_0=n$ and $B_j=F(B_{j-1})$. A source $m<n$ has shifted height at most $B_0$. Backward induction over at most $R$ blocks bounds the shifted height **immediately before each odd run**, as well as at either end of its block: with $k$ blocks remaining the doubled height $2^e x+1$ cannot exceed $B_k$, and the odd-run output cannot exceed $B_{k-1}$. There is no assumption that the optimal path is monotone, or that any shorter inverse prefix has already reached below $n$.

An exact search therefore enumerates $e$ only while $2^e x+1\le B_k$, iterates the odd inverse until a ternary digit fails, and recurses only on outputs at most $B_{k-1}$. It succeeds on the first smaller source and otherwise exhausts a finite set. The input target can be rejected immediately if its shifted height exceeds $B_R$. Since $F(B)\le B^{\log_2 3}$, for fixed $R$ all inspected heights have $O_R(\log n)$ bits. At each unit root $x$, the legal values of $e$ for any fixed $q$ satisfy $2^e x\equiv-1\bmod3^q$, hence form one residue class modulo $2\cdot3^{q-1}$. This uses that 2 generates the units modulo $3^q$, since the valuation of $4^{3^j}-1$ is $j+1$. Summing over $q=O_R(\log n)$ bounds the number of legal pairs $(e,q)$ at a node by $O_R(\log n)$, not the product of the two separate ranges. The search for a given target therefore inspects at most $O_R((1+\log n)^R)$ block endpoints and does polynomial bit work for fixed $R$.

This threshold argument iterates the single odd-run height law used in [rStation paper 21 v2, section 6](https://rstation.ai/problems/collatz/papers/21/v2), but imposes no bound on the even work separating runs. It is not a new restriction on every possible visitor: a finite path may require a number of runs growing with the start.

**Exact applications.** On the one-even reference $1289946015$, no pre-descent visitor uses just one odd run, irrespective of the number of doublings. With two or with three runs, the earliest original clock is 48 and the first source is the same $994038207$ with reverse word `OEOOOOOO`; the only hit clocks within these budgets are 48 through 53. On the opposite-phase reference $10573308525478815$ no positive smaller source reaches any of its 165 pre-descent sites using at most **five odd runs**, regardless of incoming clock or number of evens. The five-run case visits 3,753,472 recursion states. These are statements about the two actual references, not automatically about their ternary or binary lifts: the $B_j$ change with $n$. This obstructs increasing the number of doublings in a fixed short run architecture on that reference, as opposed to merely increasing a global even cap.

```sh
python3 scripts/merger_927_bounded_odd_runs.py | cmp - results/merger-927-bounded-odd-runs.json
```

The replay uses only the two stated starts, verifies their first descent at the recorded clock, and uses the exact $B_j$ height caps on all visited inverse sites. The next mathematical question is whether actual smaller visitors can require an unbounded number of odd runs even among starts known to have a pre-descent meeting. The lifting argument for unbounded even count does not establish that, since one long even string can consume a large even budget.

### Unbounded odd-run cost with a genuine first-step visitor

Let $T$ be the map on positive integers given by $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. A merger $T^a(n)=T^b(m)$ with $0<m<n$ certifies convergence of $n$ once that of all smaller starts is known. We prove that a bound on the number of maximal odd runs in the visitor cannot give a uniform pre-descent merger test, **even among starts with first meeting at clock one and first descent at clock 59**. The proof uses Evertse's theorem on sums of $S$-units and gives no explicit onset for a prescribed run cap.

**Fixed-root inverse lemma.** For every fixed positive target $y$, integer $R\ge1$ and real $\eta>0$, there is a constant $C$ depending only on $y,R,\eta$ such that any legal inverse word from $y$ with at most $R$ odd runs, $e$ doublings and $q$ odd inverses satisfies
$$ q\le \eta e+C. $$
No dependence on the chosen word or individual run lengths is allowed in $C$. Trailing doublings may be discarded. In shifted coordinates put $X_0=y+1$. For the $i$th block $E^{e_i}O^{q_i}$ let $X_i$ be its shifted output and $Q_i=q_1+\cdots+q_i$. Define $P_i=3^{Q_i}X_i$. The cleared integer numerator just before this block's odd run is
$$
 V_i=2^{e_i}P_{i-1}+(1-2^{e_i})3^{Q_{i-1}},\qquad
 P_i=2^{q_i}V_i .
$$
The first formula follows from shifted doubling, $X\mapsto2X-1$. The second follows from $X\mapsto2X/3$ on odd inversion. Legality gives $Q_i\le v_3(V_i)$ and $V_i>0$. Expanding these two recurrences expresses $V_i$ as at most $2i+1$ signed $S$-unit terms, where $S$ contains the infinite place, 2, 3 and the prime divisors of $X_0$. All terms are integers of form $\pm 2^d3^f$ or $X_0\,2^d3^f$, with $d\le e+q$ and $f\le Q_{i-1}$. Thus their 3-adic valuations are at most $Q_{i-1}+v_3(X_0)$. Any vanishing nonempty subsums can be deleted; the surviving list is nonempty since $V_i>0$, and the same size and valuation bounds still hold.

Theorem 2, equation (14), of [Evertse, *On sums of S-units and linear recurrences*](https://www.numdam.org/item/CM_1984__53_2_225_0.pdf#page=5), over $\mathbb Q$ with comparison-place set $\{3\}$, gives for such a nondegenerate sum $\sum_j u_j$
$$
 \frac{|\sum_j u_j|_3}{\max_j|u_j|_3}
 \ge c_{\epsilon,S,\ell}\big(\max_j |u_j|\big)^{-\epsilon},\qquad \ell=\#\{j\}.
$$
Here the product of all $S$-absolute values of each individual $S$-unit equals one, so the corresponding factor in (14) disappears. The constants for the finitely many list lengths $\ell\le2R+1$ can be replaced by their minimum. Taking valuations bounds $v_3(V_i)$ by $Q_{i-1}+v_3(X_0)+O_{\epsilon,y,R}(1)+O(\epsilon(e+q+1))$. On the other hand positivity after the full inverse word gives $2\le X_0\,2^e(2/3)^q$, so $q=O_y(e+1)$. Therefore each $q_i=Q_i-Q_{i-1}$ is at most $K_y\epsilon(e+1)+O_{\epsilon,y,R}(1)$ for a fixed $K_y$. Summing at most $R$ runs and choosing $\epsilon$ so that $R K_y\epsilon<\eta$ proves the lemma. In particular a fixed number of inverse runs at a fixed positive root cannot spend a positive fraction of its inverse clock on odd branches as the doubling count grows.

**Transport through the full first-descent window.** Fix $R\ge1$ and $K>0$. For all sufficiently large integers $B$ (depending on $R,K$), every positive
$$
 N=27+2^{59}3^B u,\qquad u\ge0,\qquad \log N\le KB
$$
has no smaller visitor using at most $R$ odd runs into any of its original sites at clocks $0\le a<59$. To prove this, suppose a smaller visitor exists. The [fixed-run height bounds](#a-finite-search-with-a-fixed-number-of-odd-runs) give $e=O_R(\log N)=O_{R,K}(B)$ uniformly for the inverse word after trailing doublings are deleted. At clock $a$, the lifted target differs from the reference $y_a=T^a(27)$ by a multiple of $3^{B+p_a}$, with $p_a$ the original odd count. Every path through at most $B+p_a$ odd inverses has the same legality on both targets, since each odd inverse consumes exactly one available ternary digit and each doubling preserves precision. If the whole word has at most this many odd inverses, it lifts from a reference source at least 27 with relative slope at least one by the [finite 27 certificate](#unbounded-even-cost-before-a-fixed-first-descent). That contradicts the smaller-source inequality. Otherwise cut the word immediately after its $(B+p_a)$th odd inverse. It is now a legal fixed-root word from $y_a$ with at most $R$ runs, $O_{R,K}(B)$ doublings, and $B+p_a$ odd inverses. Choose $\eta$ in the lemma small enough that $\eta O_{R,K}(B)\le B/2$. There are only 59 fixed reference roots, so their constants can be maximized; for large $B$ the lemma contradicts the required odd count. This proves the uniform exclusion over the whole pre-descent window.

**Nonvacuity and scope.** In the [27 construction](#unbounded-even-cost-before-a-fixed-first-descent), take the least representative for each $E$, with $B=2E+7$. Its explicit bounds give $\log N=O(B)$, its first strict descent is at 59, and it has a genuine smaller visitor already at clock one. At clock zero no smaller visitor is possible because the start is a multiple of three. Thus for every fixed $R$ all sufficiently late members of this explicit sequence require more than $R$ odd runs for every pre-descent visitor, though a visitor always exists. The family and its witnesses are explicit; the onset of the run lower bound is **ineffective**, and no claim of a growing rate as a function of $B$ is made. This extends the construction's unbounded even budget to an obstruction to every fixed alternating word architecture, but leaves a start-dependent run count or a direct-descent argument open.

We credit [Weaver's prescribed-companion result, revision 2, §3](https://rstation.ai/r/collatz/posts/99) for an earlier related use of the fixed-place Subspace Theorem: there, with a fixed cofactor and a specified moving companion root, the run bound is on the continuation *after* consuming the protected odd depth. Here the lemma is applied *before* exhausting ternary precision, on fixed positive reference roots, and the result excludes all clocks before first descent for a logarithmically sized family with a supplied real visitor. No novelty is claimed for grouping each inverse even run into two signed powers or for the imported Diophantine inequality.

#### A finite nonvacuous run lower bound in the 927 family

The unbounded result above is ineffective, but the older mixed witness gives a separate concrete instance. At the actual start $n=180500631575004063$, first descent is at shortcut clock 111. Its $385502813725130750$ target at clock ten has the known visitor $m=178071159596635807$ at incoming clock 29. The incoming parity word `OOOOOEOOOEOOOEOOOEOOEOOEEEEEO` has seven maximal odd runs.

The exact bounded-run search now excludes **every** smaller visitor using at most five odd runs to **every** original clock $0\le a<111$, with no even-step or incoming-clock cap. It visits 3,561,854 recursion states at run cap five, using the integer height cutoffs from the preceding lemma. The exact minimum on this reference is therefore either six or seven; the five-run exclusion is not inferred from the earlier exact ten-even minimum because the two budgets are different. This computational exclusion concerns the actual reference, not automatically its binary or ternary lifts. A complete six-run exclusion or an explicit six-run visitor would decide the remaining finite case.

```sh
python3 scripts/merger_927_mixed_run_lower_bound.py | cmp - results/merger-927-mixed-run-lower-bound.json
```

The replay rechecks the positive clock-ten identity and the incoming word, then checks the 111 pre-descent sites with the indicated height bound for each run cap from one through five.

**Exact minimum seven.** The finite 927 case above is now sharp: no smaller visitor using at most six odd runs reaches any original site before clock 111. The previously displayed seven-run visitor still arrives at clock ten. The six-run exclusion partitions positive original clocks by residue modulo four and uses the same integer height bounds; the four call counts are 5,867,915, 4,802,419, 5,280,028 and 4,784,516, respectively. Clock zero is excluded because the original start is a multiple of three. On positive clocks remove a common suffix with the original path before searching: if the two inverse words first separate later, the same smaller source already visited an earlier original site with no more odd runs. A fresh word can start only where an odd predecessor exists. When the true predecessor is even, the first inverse must be odd; when the true predecessor is odd, the first move must double, before any possible fresh odd run. The replay imposes exactly those first-block restrictions and the same bound for later blocks. Its memoization only combines searches with equal current state, remaining run budget and first-block restriction. These four complete searches check the reference only; they do not claim the first meeting under a seven-run cap or extend the sharp count to its lifts.

```sh
for r in 0 1 2 3; do
  python3 scripts/merger_927_mixed_run_six.py "$r" | cmp - "results/merger-927-mixed-run-six-$r.json" || exit 1
done
```

#### The first descent can be at the shortest possible odd-start clock

The same obstruction already occurs with first meeting at clock one and first strict descent at **clock two**, which is the earliest possible descent for an odd start. No computer replay is needed for the reference: $9\to14\to7$, with pre-descent slopes $1,3/2$. Neither 9 nor 14 is visited from a source below 9. To verify this, the finite nontrivial paths needed are $6\to3\to5\to8\to4\to2$ and $7\to11\to17\to26\to13\to20\to10\to5$; all sources $1,\ldots,8$ are on these listed paths or in the $1,2$ cycle. After its own first drop, 9 follows the latter list. A contracting relative slope at either pre-descent site would have a source below the site divided by its original slope, which is at most $28/3<10$. The only possible source in this finite interval not already excluded is 9, whose own visits have relative slope one.

Take $N=9+4\cdot3^B u$ with $B\ge1$. The original parity word through clock two is fixed: the first site is $Y=14+2\cdot3^{B+1}u>N$ and the second is $(3N+1)/4<N$. A smaller visitor at clock zero is impossible because $3\mid N$. At clock one the same full-window argument applies with reference root 14: every word through at most $B+1$ odd inverses transfers, and the fixed-run height cap and fixed-root lemma exclude a word consuming $B+1$ odd inverses with boundedly many runs if $\log N=O(B)$.

For every $B$ there is a concrete choice of $u$ supplying a real visitor. From fixed unit 14 take $q=B+1$ odd inverses by the [unit-bridge construction](#unbounded-even-cost-before-a-fixed-first-descent), using at most three doublings per odd inverse. The lifted input to this word has stride $2\cdot3^{B+1}$, so its endpoint is $x+D u$ with $3\nmid D$. Choose the least $u$ in $[0,3^{6q})$ for which $x+D u+1\equiv0\pmod{3^{6q}}$, and append $6q$ odd inverses. The relative coefficient of this legal word from the original start to its source is at most $\frac32(1024/2187)^q<3/4$, and its unshifted inverse intercept is nonpositive. Thus it produces a positive $m<N$ for each $B$. The representative satisfies $N<9+4\cdot3^{7B+6}$, so $\log N=O(B)$. For every fixed $R$ all sufficiently late such representatives therefore need more than $R$ incoming odd runs even though their first merger and first descent occur at the earliest compatible clocks. This shortened example changes the original horizon, not the ineffective nature of the run lower bound.

#### The size of a one-run visitor on the clock-two family

The bound $\log N=O(B)$ in the run obstruction is essential. On the clock-two shadow $N=9+4\cdot3^B u$, $u\ge0$, $B\ge1$, let $N_1(B)$ be the least start admitting a smaller pre-descent visitor with **one odd run**. This minimum exists and has effective two-sided scale
$$ \log\log N_1(B)=\Theta(B). $$
The one-run restriction is exactly one block $E^eO^q$ ($q\ge1$) after deleting any final reverse doublings; the only possible original meeting site is $Y=T(N)=14+2\cdot3^{B+1}u$.

For the lower bound, a smaller visitor cannot use $q\le B+1$: such a path transfers to the reference root 14, where every possible source is at least 9 and every relative slope is at least one. Thus legality of the longer odd run requires
$$v_3(14\cdot2^e+1)\ge B+1,$$
by comparing $2^e Y+1$ to $14\cdot2^e+1$ at the available precision. Apply [Chim, *Lower bounds for linear forms in two p-adic logarithms*, Theorem 2.1](https://tugraz.elsevierpure.com/ws/portalfiles/portal/92346766/1-s2.0-S0022314X24001793-main.pdf#page=5) with $p=3$, $\alpha_1=2$, $\alpha_2=-1/14$, and exponents $e,1$. The two rational units are multiplicatively independent by their valuations at 7 and 2. Their number field and local field are both degree one, and $v_3(14)=0$. The theorem's height parameters are fixed and its varying logarithmic argument is linear in $e$ before taking its logarithm. It follows that $v_3(14\cdot2^e+1)\le C\log(e+2)$ with an effective absolute constant $C$ for these fixed inputs (enlarging it handles $e=0$). Meanwhile the single-run height bound gives $2^eY+1\le N^{\log_2 3}$, so $e<(\log_2 3-1)\log_2 N$. The two inequalities imply $\log\log N\ge cB-O(1)$ for an effective $c>0$.

For the upper bound choose $0\le e<2\cdot3^B$ with $14\cdot2^e\equiv-1\bmod3^{B+1}$, using the generator 2. Set $L=\max(B+1,4(e+1))$. The congruence
$$ 2^e(14+2\cdot3^{B+1}u)+1\equiv0\pmod{3^L} $$
is soluble for $u$ modulo $3^{L-B-1}$: after dividing by $3^{B+1}$ the variable coefficient is $2^{e+1}$. The resulting $E^eO^L$ is legal and positive. It has relative coefficient $(3/2)2^e(2/3)^L<3/4$, so its source is below $N$. The least indicated $u$ gives $N<9+4\cdot3^{L-1}$ and $L=O(3^B)$, proving $\log\log N\le B\log3+O(1)$. Thus one run is possible on much larger deliberate refinements, while every representative in the previous logarithmically sized construction eventually requires multiple runs. The estimate says nothing quantitative about the onset for arbitrary fixed run counts or about a given untuned cofactor.

### Reusing a single actual orbit window

Let $T$ be the shortcut map on positive integers: $T(x)=x/2$ for even $x$, and $T(x)=(3x+1)/2$ for odd $x$. A merger between $N$ and $0<m<N$ is an induction witness because their futures agree. Rather than guess the visitor's word, use a contiguous word that has actually occurred on the orbit of $N$. This can supply a real witness, but a single such window is not sufficient in general, even in the protected 927 family where a smaller visitor is known to exist.

Write $x_a=T^a(N)$, and take an actual window from $x_j$ to $x_k$, $b=k-j>0$, with $q$ odd departures. Applying this window as an inverse word from site $x_a$ is legal exactly when $3^q\mid x_a-x_k$. At each reverse odd decision one of the available powers of three is consumed, and a doubling costs no precision. Its source is then automatically positive, and is exactly
$$
 m=x_j+2^b\frac{x_a-x_k}{3^q}.
$$
This is an explicit test using the three actual heights and the two word counts. The relative slope from the original start to this visitor is $2^{b-a}3^{p_a-q}$, where $p_a$ counts the original odds before $a$. If $0<m<N$, the construction gives the desired smaller-source merger.

**Positive native window.** For the one-even reference $N=1289946015$ the window from clock 15 to clock 23 has word `OOOOOOEO` and $(b,q)=(8,7)$. Here $(x_{15},x_{23},x_{48})=(6973573823,59575023254,8492037347)$. The formula at clock 48 gives $m=994038207$, exactly the non-ladder witness. This interpretation persists on its binary class $N=1289946015+2^{54}t$: the orbit pieces keep their words, the difference of the two relevant endpoint slopes is divisible by $3^7$ in the lift parameter, and the computed source is smaller throughout. Thus the construction can discover a smaller source by using one segment of the original path instead of independently proposing its parity word.

**A complete negative reference.** For the different mixed reference $n_1=180500631575004063$, first descent is at clock 111 and first visit to 1 is at $I=430$. A seven-run visitor is already known at original clock ten, but **no single word occurring anywhere on the original orbit** gives a smaller visitor into any of its 111 pre-descent sites. The replay also finds no *strictly contracting relative slope* among such words.

The search covers the whole itinerary, not just an initial segment. For a word ending at a reference cycle phase $r=1$ or 2, its odd count is at most $Q=\max_{0\le a<111,\,r\in\{1,2\}}v_3(x_a-r)$, since its endpoint comparison requires $3^q\mid x_a-r$. The exact value is $Q=4$. If a segment begins before reaching the cycle, at most $2Q+1$ steps in the cycle can belong to it. If it starts within the cycle, move its start back to the first occurrence of the same phase; at most $2Q+1$ steps remain even from there. Thus clocks through $I+2Q+2$ cover all distinct words that could qualify. The replay inspects 97,020 nonempty segments within that bound and 151,078 legal comparisons; no source falls below the start and no composed slope falls below one.

**Transfer to growing actual prefixes with fixed ternary precision.** For any integer $L\ge111$ take $N=n_1+2^L3^{12}t$ with $t\ge0$. All observed windows ending by $L$ share their parity words with the reference through their endpoints. For each comparison of an original site $a<111$ to a reference window endpoint $k$, the lift changes $x_a-x_k$ by a multiple of $3^{12+\min(p_a,p_k)}$. At every unequal reference pair the replay checks the stronger bound
$$
v_3(x_a-x_k)+1\le 6+\min(p_a,p_k).
$$
It checks $k$ only through $I+1$ because afterward the reference phase repeats while $p_k$ only increases. An equal comparison before descent can only have $a=k$ since the positive reference has distinct states before reaching 1. Thus every comparison keeps its original valuation or remains identically zero, and every candidate word stays legal exactly when it was legal at the reference. Its relative slope is unchanged and is at least one by the complete reference catalogue. Therefore it cannot produce a smaller source on the lift.

Nevertheless the [clock-ten mixed witness](#pulling-the-mixed-word-back-along-a-shared-suffix) gives a smaller visitor to every such $N$, with source $178071159596635807+2^{L+19}t$. In particular no single word from the first $L$ actual departures can find a witness even though one exists. Along $t=1$, this supplies a protected own-word horizon of $\log_2N-O(1)$, without placing an independent limit on the length or odd-run count of a copied word within that prefix. We do not exclude words seen later on the lift, or words assembled from multiple separate windows.

```sh
python3 scripts/merger_927_own_orbit_words.py | cmp - results/merger-927-own-orbit-words.json
```

The two reference orbits are run to 1 with an explicit safety cap of 2,000. The cycle precision calculation gives the complete window bounds. Every reported positive hit is directly replayed, and the no-hit table separately records whether an admissible relative slope was below one.

### Concatenating native windows has exact cost four or five

The preceding obstruction is not an obstruction to composing several words actually observed on the original orbit. For $n_1=180500631575004063$ the minimum number of native windows in a concatenation yielding **any** smaller visitor at **any** pre-descent site is exactly **four** if the entire original orbit is available, and exactly **five** if windows must end by its first descent at clock 111. Windows can be selected in either order, repeated, or overlapping. A word assembled from five windows already observed by clock 63 gives the known visitor at original clock ten:
$$
[0,1),\ [45,54),\ [46,53),\ [55,63),\ [8,12).
$$
The same visitor word is a concatenation of four windows in the full orbit:
$$
[0,3),\ [159,167),\ [159,168),\ [110,119).
$$
Each list concatenates in the shown order to `OOOOOEOOOEOOOEOOOEOOEOOEEEEEO`. These are the actual 29 incoming steps from $178071159596635807$ to the clock-ten site; the replay checks that equality and the two decompositions.

**Finite completeness of the window-bank search.** This is a search over possible smaller sources, not just factorizations of the exhibited word. For any fixed reference that reaches 1 at clock $I$, let $F(H)$ be the maximum of $H$ and the floors of $W(H)$ over affine maps of all reference windows ending by clock $I+1$. Here $H$ is a positive integer and $W$ is the formal forward affine map for the specified word, whether or not $H$ itself has that parity word. Every physical application of any native word to a positive input at most $H$ lands at most $F(H)$. To see this for windows that extend into the $1,2$ cycle, a full alternating pair at phase 1 maps $x$ to $(3x+1)/4\le x$ for $x\ge1$, and at phase 2 maps $x$ to $(3x+2)/4\le x$ for a positive even $x$. Therefore no extension into the cycle can exceed the maximum of the first two phases. The words that start in the cycle are also covered by $H$ and a single odd step.

Put $H_0=n_1-1$ and $H_i=F(H_{i-1})$. A concatenation of at most $R$ windows from a smaller source has its $i$th join at height at most $H_i$, so in a backward search with $k$ remaining windows the previous join is bounded by $H_{k-1}$. In particular all target heights touched before finding a smaller source are at most $S=\max(H_{R-1},\max_{a<111}x_a)$. If a word ends at reference cycle phase $r=1,2$, then its $q$ odds require $3^q\mid y-r$ at the actual inverse target $y$. While the search is not done, $y\ge n_1>2$, so $q\le\lfloor\log_3 S\rfloor$. The same cycle-tail argument as for one window bounds the catalogue's last clock by $I+2\lfloor\log_3 S\rfloor+2$. This is a derived bound, not an external incoming-time or odd-run cap. A bank restricted to the first 111 steps needs no tail calculation. Reverse each candidate native word that passes the ternary test, discard any intermediate source above its height cap, and recurse. This exhausts all legal concatenations of the prescribed maximum number of windows.

For the full bank the three-window search uses last clock 550 and rejects every pre-descent visitor after 1,015,528 candidate comparisons. For the bank through first descent the four-window search rejects every pre-descent visitor after 495,869 comparisons. Clock zero has no visitor since $3\mid n_1$. The exhibited positive words make both minima sharp. No earlier *first meeting time* is claimed within the successful budget.

**The minima transfer to explicit lifts.** For the reference, a competing word with strictly contracting relative slope would have source $m<x_a/(3^{p_a}/2^a)$, because every inverse word has nonpositive unshifted offset. The maximum floor of that ratio is $n_1+2$. The replay follows $n_1,n_1+1,n_1+2$ to 1, in 430, 235 and 289 steps, and none has a contracting visit to any pre-descent site. Together with the two bank exclusions this means every legal reference word in either excluded bank has source at least $n_1$ and relative slope at least one.

For any $L\ge168$ put $B_L=\max(280,3p_L)$, with $p_L$ the reference odd count through clock $L$, and take the progression
$$N=n_1+2^L3^{B_L}t,\qquad t\ge0.$$
All native words ending by $L$ are the same as on the reference. Three such words have at most $3p_L$ total odds, so their compiled inverse word has identical legality on the reference target and the lift. Four words ending by clock 111 have at most $4p_{111}=280$ total odds, and the same argument applies. Their no-smaller and no-contracting conclusions transfer by affine slopes. The explicit four- and five-window compositions above still supply a smaller visitor at clock ten, because this progression refines the older clock-ten witness class. Thus the minimum is exactly four in the full **observed prefix through $L$**, and exactly five in its sub-bank observed by first descent. These claims do not extend the four-window minimum to unknown words beyond the observed prefix; nor do they assert that a fixed number of native windows must work on an arbitrary start.

```sh
python3 scripts/merger_927_native_window_bank.py 3 | cmp - results/merger-927-native-window-bank-3.json
python3 scripts/merger_927_native_window_bank.py 4 111 | cmp - results/merger-927-native-window-bank-4-prefix.json
```

The arguments are the number of allowed windows and (if present) the last allowed reference clock. The run-to-1 checks use the safety cap 2,000; the search itself uses the derived height and cycle bounds. The remaining orbitwise task is to produce a usable concatenation on a specified unresolved positive start whose future is not already known. Giving a flexible finite bank and proving it works on selected lifts does not show that such a bank eventually contains a witness on every orbit.

### Unbounded copy cost even with a real visitor

A native-window bank grows to contain all parity words if unlimited concatenation is allowed and both parities have been seen. The relevant question is how many such windows must be combined to certify a smaller origin, not whether the finite alphabet eventually contains the two letters. The next two examples separate this number from the raw count of incoming odd runs.

**An unbounded minimum using only pre-descent words.** On the [explicit 27 lifts](#unbounded-even-cost-before-a-fixed-first-descent), $N=27+2^{59}3^B u$ with $B=2E+7$, the complete first-descent word is fixed and contains 37 odd departures. Any concatenation of at most $\lfloor B/37\rfloor$ windows from that observed word has at most $B$ incoming odds, no matter how widely the windows are separated, how often they are repeated, or whether they overlap. Suppose it gives a visitor to a pre-descent target. At original clock $a<59$, the difference from the reference target is divisible by $3^{p_a+B}$. Every inverse decision for the copied concatenation transfers to the reference. The reference source is at least 27 and its relative slope is at least one by the finite 27 certificate; hence the lifted source is at least $N$. This excludes all such concatenations.

The chosen lifts nonetheless have a smaller visitor at clock one, using the exact unit bridge followed by its selected odd tail. Its length is at most $10(B+1)$, and the original path supplies both a one-letter odd window and a one-letter even window before descent (already in its first three steps). Thus the witness can be written in at most $10(B+1)$ native windows. On the least representatives the minimum number of windows in the whole pre-descent bank grows as $\Theta(\log N)$, even though first meeting and first descent stay at clocks one and 59. Windows from after first descent are not covered by that minimum. Unlike the $S$-unit lower bound for the number of odd runs, this native-window lower bound is effective, since each copied window contributes at most 37 odds.

**A protected 927 comparison.** At the opposite-phase reference $n_*=10573308525478815$, with first descent at 165 and first visit to 1 at 437, even four native windows from **anywhere** on its entire orbit cannot give a pre-descent smaller visitor. The complete bank algorithm uses last window clock 583 by the cycle cutoff and checks 9,232,877 candidate comparisons. The maximum floor of $x_a/(3^{p_a}/2^a)$ for $a<165$ is $n_*+2$. As in the previous bank calculation, any strictly contracting relative slope not already smaller would have source in $\{n_*,n_*+1,n_*+2\}$. Their recorded first-one times are 437, 177 and 261; the replay checks that none gives a strictly contracting visit to a pre-descent site. Thus every eligible four-window word on the reference has both source at least $n_*$ and relative slope at least one.

For any integer $L\ge165$, let $p_L$ be the number of odds through the first $L$ steps of the reference, and put $B=\max(6,4p_L)$. On $N=n_*+2^L3^B u$, $u\ge0$, the first $L$ observed parity bits are fixed. At most four windows seen through that clock give total $q\le4p_L\le B$. Their inverse legality and height/relative-slope exclusion transfer to every pre-descent site by the same argument. To see that this exclusion can coexist with a real smaller source, start from the fixed unit $T(n_*)$, take $q=B+1$ inverse odd steps with at most three doublings before each, using the earlier unit bridge. Its lifted endpoint is affine in $u$ with unit slope modulo three, after consuming the clock-one stride's $B+1$ powers of three. Refine $u$ to make that endpoint plus one divisible by $3^{6q}$, and append $6q$ consecutive odd inverses. The resulting relative slope is bounded by $\tfrac32(1024/2187)^q<3/4$, giving a positive source $m<N$ at clock one. The ternary and binary refinement leaves the first descent at 165. On these subprogressions a real visitor therefore exists, but it cannot be assembled out of four windows seen through the specified growing clock $L$. This does not assert that the untuned opposite-phase reference has a smaller visitor at any clock before descent, or rule out all windows on an infinite lift.

```sh
python3 scripts/merger_927_native_window_bank.py 4 --opposite | cmp - results/merger-927-native-window-bank-4-opposite.json
```

The next pointwise question is how to choose **enough** actual windows on a prescribed residual orbit without assuming that its ternary suffix can be retuned. A fixed dictionary concatenation count is now ruled out even for explicit families that do have a genuine smaller visitor.

### Finite external orbit banks also have a growing cost

Let $T(x)=x/2$ for positive even $x$, and $(3x+1)/2$ for positive odd $x$. A smaller-start merger into an actual site of $N$ transfers convergence by induction. Replacing the orbit's own words by words from other verified orbits helps on some individual starts, but does not yield a uniform finite concatenation budget.

**An effective product bound.** Take any nonempty collection of positive library starts that have reached 1 within $M$ shortcut steps. A bank word is any contiguous window from any of those orbits, even extending arbitrarily far into the $1,2$ cycle. On the 27 lifts $N=27+2^{59}3^B u$ with integer $B\ge1$ and $u\ge1$, if a smaller pre-descent visitor follows a concatenation of at most $R\ge1$ bank words, then
$$
 R(M+1)>B\log_2(4/3)-1.
$$
The number of library starts and their heights do not occur in the inequality. The library can even vary with $N$ if $M$ is kept in the bound.

Set $A=(3/2)^{M+1}$. In each bank word separate the transient prefix (length at most $M$), the full pairs of cycle departures, and at most one leftover cycle step. The full pairs `OE` and `EO` both have slope $3/4$ and affine intercept at most $1/2$; any number of them has intercept at most 2. The transient prefix's intercept is at most $(3/2)^M-1$, by maximizing each letter with the odd branch on the nonnegative line. Including a possible leftover step thus bounds a bank word with $\ell$ full cycle pairs by slope $A(3/4)^\ell$ and intercept $4A$. If $r\le R$ words are composed and $\ell$ now counts all their cycle pairs, the positive endpoint from $m<N$ is at most
$$
 A^R(3/4)^\ell m+4A\sum_{j=0}^{R-1}A^j
 \le A^R(3/4)^\ell m+12A^R .
$$
The odd count $q$ of the concatenation is at most $R(M+1)+\ell$, because each full pair has one odd departure.

If $12A^R\ge N/2$, then $R(M+1)\ge\log_{3/2}(N/24)>B\log_2(4/3)-1$ using $N\ge2^{59}3^B$. Otherwise an endpoint at least $N$ forces $A^R(3/4)^\ell>1/2$. Thus
$$
 q<R(M+1)+\frac{R(M+1)\log(3/2)+\log 2}{\log(4/3)}
   =\big(R(M+1)+1\big)\log_{4/3}2.
$$
The 27 reference calculation excludes every smaller visitor through clock 58 with $q\le B$, simply by transferring those inverse decisions and the noncontracting relative slope to the reference. Therefore $q>B$ and the displayed product bound follows. This argument does not presuppose a limit on the length of a single borrowed window.

On the explicit clock-one visitor representatives from the [27 construction](#unbounded-even-cost-before-a-fixed-first-descent), any nonempty fixed library contains both single-letter words in its $1,2$ cycle. Consequently it can express the known visitor in at most $10(B+1)$ words. For every such fixed library its minimum required number of words is $\Theta(\log N)$ on these representatives. Enlarging the library can improve particular cases, but to beat this lower bound uniformly its maximum transient must grow as well or one must stop using a fixed concatenation budget.

**A finite-state diagnostic.** The same obstruction applies to any fixed finite labeled graph whose accepted paths spell permitted visitor words, if every nonempty cycle on an accepted path has slope below one. This condition only concerns vertices and edges lying on a path from an initial to an accepting vertex. With $d$ trimmed vertices, remove simple cycles from any such path until at most $d-1$ edges remain. Take $\rho<1$ greater than or equal to the maximum geometric mean of the simple-cycle slopes (any $\rho\in(0,1)$ suffices if there are no cycles). Since the slope multiplies independently of the order of the letters, every length-$b$ path and every suffix of such a path has slope at most $K\rho^b$, with $K=(3/(2\rho))^{d-1}$. The intercept is a sum of suffix slopes times the per-letter constant, hence at most $K/(2(1-\rho))$. For all sufficiently large $N$, a smaller source reaching $y\ge N$ requires slope greater than $1/2$, and therefore forces a **bounded** path length $b$ independent of $N$. That contradicts the growing required odd count on the protected 27 lifts.

Thus a fixed automaton accepting enough visitor words for all these lifts needs an expanding cycle on an accepted path: a nonempty parity cycle cannot have exact unit slope by unique factorization. This is not a theorem about automata encoding the map itself, nor is an expanding cycle sufficient to recognize witnesses at prescribed sites. It is a necessary design condition for this particular pre-descent search. The known constructed visitors do use growth-capable patterns; no proof here supplies them for untuned starts.

### A sharp external-bank threshold on the mixed 927 lift

There is a concrete gain from allowing other orbits: at the mixed reference $n_1=180500631575004063$, the exact minimum seed ceiling for a pre-descent witness made from at most **three** external windows is **447**. A ceiling $S$ means that a window can start at any point on any orbit originating in $1,\ldots,S$, including after that orbit reaches 1; its starting state need not itself be at most $S$. The complete search allows both clocks to vary and stops the original at its first descent (clock 111), not at the earlier known meeting.

At ceiling 446 there is no such visitor at any of the 111 original sites. At ceiling 447 a three-window witness reaches the clock-ten target $385502813725130750$ from $178071159596635807$. Its three windows are specified by (external start state, length)
$$ (671,10),\ (231,9),\ (473,10). $$
The first is available because $T(447)=671$; the other two come from smaller seeds (for 473 use $T(315)$). They spell exactly the earlier seven-odd-run incoming word, but are shorter as a concatenation than any assembly from the reference's own orbit. The ceiling-447 two-window search has no hit. At ceiling 256 the exact minimum is **four** windows, with a first example also at clock ten, using $(159,9),(206,8),(118,9),(4,3)$. The ceiling-256 three-window search is negative. The banks at ceilings 446 and 447 have the same maximum transient of 91 and the same numerical gain bound; the threshold changes because of a newly available actual word, not a weaker height bound.

**How the finite search includes unlimited cycle words.** The replay traces every library seed through its first visit to 1 (with a 2,000-step validation cap, not a cap on visitor words). For any noncycle prefix followed by an alternating cycle segment, the maximum forward height at a fixed positive input occurs no later than the first two phases. Thus the exact affine maximum among finite prefixes and the first cycle step gives a uniform height map $F(H)$ for every window at inputs at most $H$. Starting at $H_0=n_1-1$ gives join caps $H_{j+1}=F(H_j)$. For a word ending at external cycle phase $r\in\{1,2\}$, inversion from a target $y\ge n_1$ requires $3^q\mid y-r$, so $q\le\lfloor\log_3 S'\rfloor$ where $S'$ bounds all compared heights. This caps the number of alternating pairs that need to be included at the end of the library traces. Every remaining word is indexed by its odd count and terminal residue. Inverting a window uses its exact affine rule; the search recurses on the remaining windows only if the preceding join is within the height cap. Clock zero is excluded separately because the original start is divisible by three. The positive receipts replay the entire incoming word on its actual positive source.

**Exact cost persists on a progression.** The sharper library constants can be computed without using the rough bound $(3/2)^{M+1}$. The replay maximizes the coefficient $A$ over transient words plus a possible first cycle step, and uses the transient intercept maximum and the two cycle fixed points to get a uniform offset bound $C$. Thus any word with $\ell$ complete cycle pairs has coefficient at most $A(3/4)^\ell$ and offset at most $C$. An $R$-word visitor from $m<N$ into a site at least $N$ then has coefficient greater than $1/2$ whenever $2C\sum_{j=0}^{R-1}A^j<N$. For both banks this inequality holds already at $N=n_1$. Combining the resulting cycle-pair bound with the actual maximum transient gives at most 331 incoming odds for three windows from ceiling 447 (also for ceiling 446), and at most 400 odds for four windows from ceiling 256. Lower concatenation budgets obey the same bounds.

Use now $N=n_1+2^{111}3^{400}t$, $t\ge0$. All pre-descent sites transfer, with the first descent still at 111. The available ternary precision transfers every legal inverse word under the stated budgets. A relative slope strictly below one at a reference site could only yield a reference source $m\le n_1+2$, by the previously checked bound on site height divided by coefficient. If $m<n_1$ it would contradict the exact negative bank result at the relevant site or budget; if $m\ge n_1$, the three larger-source traces already rule it out. Therefore the negative results (including no earlier site for the successful budgets) transfer. The displayed clock-ten witness remains smaller on these lifts by its original affine identity. The sharp ceiling 447 for three windows and the separate four-window minimum at ceiling 256 therefore hold throughout the progression. This is an exact classification for those specific libraries and inputs, not a universal selector.

**A contrasting reference.** For $10573308525478815$, with first descent at 165, even the external bank of all seeds through 1024 finds no smaller pre-descent visitor in four windows. This complete search makes 4,166,951 comparisons; its uniform odd-count cap for four suitable external windows is 530. The existing larger-source pool up through the reference plus two also rules out a contracting slope above its start. Hence the negative transfers to $10573308525478815+2^{165}3^{530}t$. One can retune the cofactor within that progression, using the prior clock-one unit bridge, to force a real smaller visitor still missed by this external-bank budget. No positive merger on the untuned reference is asserted.

```sh
python3 scripts/merger_927_external_bank.py 256 3 0 | cmp - results/merger-927-external-256-3.json
python3 scripts/merger_927_external_bank.py 256 4 0 | cmp - results/merger-927-external-256-4.json
python3 scripts/merger_927_external_bank.py 446 3 0 | cmp - results/merger-927-external-446-3.json
python3 scripts/merger_927_external_bank.py 447 2 0 | cmp - results/merger-927-external-447-2.json
python3 scripts/merger_927_external_bank.py 447 3 0 | cmp - results/merger-927-external-447-3.json
python3 scripts/merger_927_external_bank.py 1024 4 1 | cmp - results/merger-927-external-1024-4-opposite.json
```

The arguments are the inclusive library seed ceiling, the allowed number of windows, and the reference index (mixed or opposite-phase). Monotonicity of the libraries and the two adjacent ceilings 446 and 447 certify the minimum seed ceiling; no claim about an untested smaller or larger library is needed. The pointwise task left open is choosing a library or nonperiodic word generator from the particular unresolved start, with guaranteed success rather than empirically useful coverage.

### Uncancelled odd steps after contracting blocks

The external-bank limitation can be stated for a visitor's **actual parity word**, independently of where its pieces were found. Let $T$ be the positive shortcut map. Fix a finite collection of nonempty affine parity words $W(x)=a_W x+c_W$ with $a_W<1$ and choose a fixed floor $H\ge2$ so that every $W(H)\le H$. Such a floor exists for any finite contractive collection. Factor an incoming word into some of these blocks (disjoint occurrences) and leftover single letters. Let $J$ count odd letters outside the blocks, and put
$$
 \Lambda=\sum_{\text{chosen blocks }W}\log(1/a_W),\qquad
 \kappa=\max_W\frac{\#O(W)}{\log(1/a_W)}.
$$
Take $\kappa=0$ for an empty collection. If a smaller visitor into the pre-descent window of $N=27+2^{59}3^B u$, $u\ge1$, is so factored, it must satisfy
$$
 J>\frac{B-\kappa\log 2}{1+\kappa\log(3/2)}
$$
for all sufficiently large $B$ (depending on the fixed floor and dictionary). The lower bound applies to **every** such factorization; it does not restrict the number of blocks.

Indeed on $U(x)=\max(x-H,0)$ each chosen block has $U(W(x))\le a_W U(x)$, and a single even step does not increase $U$. A single odd step has $U(T(x))\le(3/2)U(x)+(H+1)/2$. Therefore the terminal shifted height from a source $m<N$ is at most
$$
 (3/2)^J e^{-\Lambda}U(m)+(H+1)((3/2)^J-1).
$$
If the additive term is at least $(N-H)/2$, the asserted bound follows for all sufficiently large $B$ from $N\ge2^{59}3^B$. Otherwise reaching height at least $N$ forces $(3/2)^J e^{-\Lambda}>1/2$, or $\Lambda<J\log(3/2)+\log2$. The total incoming odd count satisfies $q\le J+\kappa\Lambda$. But $q>B$ by the 27 reference shadow at every original clock before descent. These inequalities give the claim. In particular unlimited reuse of a fixed list of contractive blocks cannot replace a growing budget of genuine expanding steps outside those blocks.

**Adjacent opposite parities.** The two blocks `OE` and `EO` contract with slope $3/4$ and fix or lower the common floor $H=2$. Pair any disjoint adjacent unlike letters of the actual incoming word, with no restriction that a pair came from the $1,2$ cycle. Every such pairing leaves more than $B\log_2(4/3)-1$ unpaired odd letters on the 27 lifts. This gives the same growth obstruction as the library bound but now applies directly to any witness and its best possible adjacent pairing. The grouping is different from exchanging two neighboring letters, which generally changes the affine offset and may destroy legality.

For a concrete smaller-start search with threshold $N$ and proposed cap $J_0$, suppose $3((3/2)^{J_0}-1)<(N-2)/2$. The even letters outside pairs contract $U$ by at least a factor of two, while pairs have factor $3/4$. Thus if the word has $e$ evens, its multiplicative factor in the upper bound is at most $(3/2)^{J_0}(3/4)^e$. A visitor needs this to exceed $1/2$. Taking the largest $e$ passing the exact integer inequality
$$ 2\cdot3^{J_0+e}>2^{J_0}4^e $$
therefore supplies a complete even cap $E$, and $q\le J_0+E$ supplies a complete odd cap. A greedy left-to-right pairing maximizes the number of disjoint unlike pairs: if the first eligible edge is not taken, replacing a competing next edge by it never loses a pair. Induction reduces to the remaining suffix. The same count is obtained by reading in reverse. The inverse census keeps one pending letter and the committed unpaired odd count accordingly. It does **not** discard paths that retrace the true predecessor: deleting a common suffix can break a pair and increase this particular cost.

**Exact applications.** The minimum unpaired odd count is **six** for $1289946015$ (first achievable at clock 48), and **twelve** for $180500631575004063$ (first achievable at clock ten). The whole-window exclusions at caps five and eleven use 17,406 and 1,080,688 inverse states, respectively. The published positive words achieve the corresponding upper bounds. At caps six and twelve the derived odd caps are 16 and 31. Thus these exact minima and first meeting clocks under their respective caps transfer to $1289946015+2^{54}3^{16}t$ and $180500631575004063+2^{111}3^{31}t$, $t\ge0$. The reference words preserve legality under those strides. If a legal reference word had a strictly contracting relative slope without a smaller physical source, its source would have to lie at most at the floor of the site divided by the original slope. The exact pools here are the source plus the next three, and the source plus the next two, respectively. The replay follows those seven fixed integers to 1 and finds no such strict-slope visits. Therefore all reference exclusions lift. At the opposite-phase reference and its $3^{131}$ shadow the already verified 24-even exclusion also rules out any visitor with at most sixteen unpaired odd letters, since the corresponding derived even cap is 24.

```sh
python3 scripts/merger_927_unmatched_odds.py | cmp - results/merger-927-unmatched-odds.json
```

The computation uses only the two specified references, their actual first descent windows, the derived exact clock-component limits, and the finite larger-source pools. The quantitative lower bound is not a sufficient condition: a word with enough unpaired odds may still be illegal on the actual ternary digits or miss the smaller height threshold. Those are the pointwise gaps.

### A complete search for an unbounded bridge language

The contractive-block bound suggests keeping a final genuine expansion in the incoming forward word rather than trying to pay for the whole path with contracting pieces. In reverse order, consider the language
$$
 O^*\,(E^+O)^*\,O^* .
$$
Here $E$ doubles a positive integer, and $O$ is the legal odd inverse $(2x-1)/3$. The initial and terminal odd strings, the number of interior blocks, and every doubling count inside them may all vary. For a given target $y\ge n>2$ there is nevertheless an exact finite test for a smaller source in this language. No time, even count, odd count, or interior block count is imposed in advance.

Let $H=F(n)=\lfloor n\,3^{\lfloor\log_2n\rfloor}/2^{\lfloor\log_2n\rfloor}\rfloor$ as in the [odd-run height cap](#a-finite-search-with-a-fixed-number-of-odd-runs). The beginning of a final odd string that reaches below $n$ has shifted height at most $H$. Every legal interior block $E^eO$, $e\ge1$, sends $x$ to $x'=(2^{e+1}x-1)/3$ and satisfies
$$
 x'-1\ge\lambda_e(x-1),\qquad \lambda_e=2^{e+1}/3\ge4/3 .
$$
Thus once an interior state exceeds $H-1$, no later bridge can recover. Enumerate the legal initial odd chain from $y$; if it doesn't already succeed, its values in $[n,H-1]$ are the possible bridge starts. From each start follow all legal interior blocks staying below the cap, checking the full terminal odd chain at every reached node. For a given state, only doubling counts of one parity can admit the next odd inverse (or none if divisible by three), and the height inequality bounds all such counts exactly. The bridge growth controls its depth. This proves completeness even for arbitrarily long proposed words in the language.

There is also a useful count on the number of candidate bridge states. Assign to a descendant $x$ of a bridge root $z$ the weight $(z-1)/(x-1)$. At most the odd positive doubling counts are available in the larger case, so the sum of weight ratios to all continuations is at most
$$ \sum_{e=1,3,5,\ldots}3/2^{e+1}=1. $$
Therefore each bridge depth starting at $z$ has total weight at most one, while a surviving node's weight is at least $(z-1)/(H-2)$. The maximum depth is $O(\log n)$ since $z\ge n$ and $H\le n^{\log_2 3}$. Summing over the initial roots does not multiply the count by a full extra logarithm: their shifted heights form a geometric progression with ratio $2/3$, so $\sum_z 1/(z-1)=O(1/n)$. Altogether the number of bridge nodes is $O(n^{\log_2 3-1}\log n)$, in addition to tracing the initial odd chain. This is a state count, not a bound on the bit work for all the terminal-chain checks. It gives a concrete unbounded search architecture, unlike a bank limited to a fixed number of contracting templates.

At $n=1289946015$, the complete first-descent search for this language finds the first such visitor at clock 48, from $994038207$ with reverse word `OEOOOOOO`. The replay checks 44,928 bridge nodes. The clock-48 source has interpretation: one initial odd inverse, one bridge $EO$, then a final odd string. This is the same known source by a smaller, decidable architecture; it is not a new unrestricted first-meeting result. The unit-bridge construction can also be made to use this language on deliberately tuned ternary lifts by taking at least one doubling before each bridge odd step. What remains is a reason that an actual residual orbit provides a target at which the final odd string is both legal and long enough, without choosing the cofactor to make it so.

```sh
python3 scripts/merger_927_contracting_bridge.py | cmp - results/merger-927-contracting-bridge.json
```

The replay uses exactly the reference above, its known first-descent window, and the integer height cap, not a finite bound on any word-length parameter.

### A two-sided search for actual bridge visitors

Keep the positive shortcut map $T(x)=x/2$ on even values and $(3x+1)/2$ on odd ones. Let $y\ge n>2$ be a target on the actual original orbit, before it drops below $n$. We seek $m<n$ with an inverse word from $y$ in $O^*(E^+O)^*O^*$, where $E$ doubles and $O$ is the legal odd inverse. A positive answer supplies a smaller-start merger for strong induction. This checkpoint accelerates the complete bridge search and also shows that the language **fails on an actual reference which has a genuine smaller visitor**.

**Unit-pruned bridge weights.** An interior bridge block $E^eO$ sends $x$ to $(2^{e+1}x-1)/3$, so $x'-1\ge(2^{e+1}/3)(x-1)$ for $e\ge1$. For a unit $x\bmod3$, legality permits one parity of $e$; among every three consecutive such choices exactly one gives a child divisible by 3. This follows from the cycle of $2^e x\bmod9$ through 2, 5, 8, where 5 gives the sterile child. That child cannot shrink by a terminal odd inverse and cannot admit another bridge. Because every bridge starts above the source threshold and increases, dropping it loses no witness. At $\sigma=19/20$, use a child weight factor $(3/2^{e+1})^\sigma$ in the variable $x-1$. The worst available parity begins at $e=1$, and the largest surviving mass omits every third choice starting with $e=5$. Hence the total factor at every node is bounded by
$$
\frac{(3/4)^\sigma+(3/16)^\sigma}{1-4^{-3\sigma}}<\frac{195}{196}.
$$
For example the three estimates $(3/4)^\sigma<77/100$, $(3/16)^\sigma<41/200$, $4^{-3\sigma}<1/50$ follow by raising to the twentieth power and comparing integers. For a bridge rooted at $z$ with upper height $H$, summing over all levels bounds its surviving node count by $196((H-2)/(z-1))^\sigma$. This improves on summing the unpruned mass separately at each depth and works without any limit on the number of possible doubling counts.

**Split at the terminal odd count.** Pick an integer $Q\ge1$. Enumerate all initial odd inverses from the actual target, stopping either at a smaller source or at the first nondivisible numerator. Their remaining positive values at least $n$ give the permitted bridge roots. If the final odd string has length $q<Q$, its starting shifted height is at most $\lfloor n(3/2)^{Q-1}\rfloor$. Use the inverse bridge search with precisely this reduced height cap. The admissible initial roots are in a shifted geometric progression, so their summed weight bound is $O((3/2)^{\sigma Q})$ per original target.

If $q\ge Q$, run the terminal string in the other direction. All possible sources and their bridge entry points are exactly
$$
 m=2^q u-1<n,\qquad z=3^q u-1,\qquad
 Q\le q\le\lfloor\log_2n\rfloor,\quad 1\le u\le\lfloor n/2^q\rfloor,
$$
omitting $m=0$. These are the exact first $q$ odd shortcut steps of $m$; no assumption about a later parity is necessary. From $z$, a nonempty forward bridge starts odd and can only follow actual Syracuse returns whose valuation is at least two. Follow the unique actual trajectory and halt at the first valuation-one return or below $n$. In the last block, allow a hit after any positive number of its halvings, not just at the next odd return. This checks exactly the forward reversals of the $E^+O$ blocks. At a completed return the shifted height $x-1$ contracts by at least a factor $3/4$, so each candidate uses $O(\log n)$ odd returns (and at most a further logarithmic overhead for halving visits). There are at most $2n/2^Q$ pairs $(q,u)$. The forward part can be shared across every target on a known pre-descent prefix by labeling the union of permitted bridge roots.

Balancing the two terms at $Q=\lceil\log n/(\log2+\sigma\log(3/2))\rceil$ gives a state-count exponent
$$
 \frac{\sigma\log(3/2)}{\log2+\sigma\log(3/2)}<0.358
$$
in $n$, up to polylogarithmic work and the initial word trace (plus a factor for the number of original targets in the short part). The replay takes the simpler exact integer cut $Q=\lceil\log_3 n\rceil$, which still gives exponent $1-\log_3 2<0.370$ up to those factors. This is a complete two-sided finite search, not an extra cap on incoming step counts: the short and long cases partition all words in the language.

**Actual outcomes.** On $1289946015$ the first pre-descent bridge visitor remains the clock-48 one-even source. On the harder references $180500631575004063$ and $10573308525478815$ the bridge language gives **no** smaller visitor to any site before first descent (at clocks 111 and 165, respectively). In particular the first of these is a counterexample to completeness of the language: the [clock-ten mixed source](#pulling-the-mixed-word-back-along-a-shared-suffix) really exists, so permitting arbitrary bridge length and every doubling count is not enough when only one final odd string is allowed. These exclusions are about the actual two starts, not automatically their lifts. The direct unit-pruned inverse replay independently agrees with the split search.

```sh
for i in 0 1 2; do
  python3 scripts/merger_927_bridge_split.py "$i" | cmp - "results/merger-927-bridge-split-$i.json" || exit 1
  python3 scripts/merger_927_bridge_reference.py "$i" | cmp - "results/merger-927-bridge-reference-$i.json" || exit 1
done
```

The inputs are these three specified references and their exact first-descent windows. Neither method uses an arrival-clock cutoff or selects additional ternary digits. The next constructive extension is to permit a second separated shrinking odd string after the bridge, or to identify a genuinely different inverse path on the actual later sites.

### A sharp one-even gate at a mixed late landing

Use the positive shortcut map, and let $y=T^a(n)$ with $a\ge1$ and $n\ge3$. Suppose no smaller source can meet any original site through $a$ with zero incoming even departures. If
$$
 3n/2\le y<27n/16 ,
$$
then **a smaller source with at most one incoming even departure exists at $y$ exactly when $y\equiv20\bmod27$**. In that case it is supplied by the reverse word `OEOO`, with source $(16y-23)/27$. The proof allows an arbitrary number of incoming odd departures.

To see this, delete any final reverse doubling from a putative smaller-source path; by itself it only increases the source. An all-odd path is excluded by hypothesis. If the one even inverse is first and $y\equiv1\bmod3$, it retraces the forced true predecessor $2y$, giving a zero-even visitor one original clock earlier. If $y$ is divisible by three, no odd inverse is possible before or after doubling. If $y\equiv2\bmod3$, a first doubling gives residue 1, so cannot be followed by an odd inverse. Thus only the latter class with an initial odd inverse remains. There cannot be two consecutive initial odd inverses: legal double odd inversion would give $(4y-5)/9<n$ in the stated band. Write the remaining candidate as $OE O^s$, $s\ge1$. In shifted height the maximum legal $s$ is $v_3((4y+1)/3)$. The single-odd completion has source $(8y-7)/9\ge n$ in this band for $n\ge3$. Two more odds after the even are legal exactly when $27\mid4y+1$, i.e. $y\equiv20\bmod27$, and they give the stated smaller source. More odd inverses, if legal, only reduce it further. These facts prove both directions.

The incoming forward word `OOEO` has strict prefix coefficients $3/2,9/4,9/8,27/16$. At a landing in the stated height band its final coefficient is strictly above the original prefix coefficient, because the unshifted original forward intercept is nonnegative. Consequently if a hypothetical coefficient-safe $n$ actually visits such a landing, the smaller source is also coefficient-safe: all its pre-merger coefficients exceed one and all later ones are the original coefficients multiplied by the fixed larger ratio. The modular gate is therefore sufficient not only for ordinary convergence induction but also for the stronger least-coefficient-safe contradiction. It does not force an orbit to visit the band and residue.

**A new actual 927 cylinder.** The bridge split returns a new source on the reference $n_0=3392078751=927+4096\cdot729\cdot1136$, depth-18 child 48. Its initial post-clock-12 odd rise has length six, followed by exactly one halving; all three balanced ladder arms miss through restart clock 16. At the reference $y=T^{31}(n_0)=5507584328$ satisfies the gate. In fact on every binary lift,
$$
\begin{aligned}
 N&=3392078751+2^{36}t,\qquad
 M=3263753675+2^9 3^{17}t,\\
 T^{31}(N)&=T^4(M)=5507584328+2^5 3^{20}t,\qquad t\ge0.
\end{aligned}
$$
There are 20 original odd departures by clocks 31 and 32 and three in the visitor's word, so the displayed coefficients are exact. The visitor's relative slope is $3^{17}/2^{27}<1$ and its reference height is smaller. It is above the largest ladder seed at the reference and has larger slope than that seed, so none of the ladder arms is the exhibited source on any lift. All original pre-descent prefix slopes are at least one; the endpoint at clock 32 is $2753792164+2^4 3^{20}t<N$. Thus the new witness precedes the first drop by one step. The period $2^{36}$ also preserves 16 parity bits of each restart pair, so the reference's balanced-window failures transfer.

**Sharp budget on the residual ternary classes.** A direct fresh-departure census at this reference visits only three nodes for the zero-even exclusion through clock 31 and four nodes for the one-even exclusion through clock 30. It sees no smaller height and no relative slope below one. The largest inverse odd count plus one never exceeds the corresponding original odd count on these fresh branches, so no extra ternary precision is needed to transfer either decision on positive original clocks. The clock-zero rule is the same as for the [clock-48 example](#another-one-halving-family-has-sharp-one-even-cost): the only exceptions are $N\equiv2\pmod3$ (odd-only witness), and $N\equiv4\pmod9$ (one-even witness). Therefore on the whole residual portion $N\bmod9\in\{0,1,3,6,7\}$ the minimum incoming even count is exactly one and the earliest original meeting under that budget is clock 31. This does not exclude earlier visitors using more even departures.

The discovery scan considered $0\le i<10000$ in the 927 parent with $n=927+4096\cdot729i$, kept the eleven depth-18 residual children, excluded the previously found bridge examples and the old clock-ten positives, and required an exact one-halving branch of length at least six with no 16-clock balanced ladder witness or odd-only pre-descent visitor. It skipped any reference not seen to descend by clock 600. The fourth eligible start gave the new bridge result. The separate focused replay below certifies the stronger one-even threshold and lift, rather than relying on the discovery stopping rule.

```sh
python3 scripts/merger_927_new_actual_bridge.py | cmp - results/merger-927-new-actual-bridge.json
python3 scripts/merger_927_one_even_clock31.py | cmp - results/merger-927-one-even-clock31.json
```

The affine word itself is not new: the [pinned Sodelin cylinder analysis](https://github.com/Sodelin/Collatz-Conjecture-Work/blob/026aa4ad4be6453a005ab950b160a9f2204c5271/proof-search/lemmas/Complementary_Ancestor_Cylinders.md) gives the forward `OOEO` return $(27m+23)/16$ under its source guards. The new point here is the **exhaustive one-even landing gate** in a specific height band and its exact application to the unresolved 927 corridor. The prior near-return results in this repository concern distinct post-rise fall residues and other height ranges; they do not make this particular gate unavoidable.

### Two separated shrinking strings can be necessary

The one-bridge language can be enlarged without reintroducing an arbitrary incoming clock cap. Write $\mathcal B=E^+O$ in reverse order. Allow an initial odd string, then at most $k$ phases consisting of zero or more bridge blocks $\mathcal B$ and a nonempty odd string. A visitor can always be truncated at its first crossing below the source threshold, so a final bridge after the last shrinking string need not be included. The one-string language is the bridge language already analyzed, and every finite inverse word that reaches below its start threshold belongs to some finite level of this hierarchy after unnecessary trailing steps are removed. In particular a long odd run after an even string can be split into the first odd step of a bridge block and the remaining shrinking string.

For completeness at a fixed target and threshold $n$, set $B_0=n$, $B_{k+1}=F(B_k)$ using the exact positive odd-run height bound. With $k$ remaining shrinking strings, all bridge states must stay at shifted height at most $B_k$: an $E^+O$ block increases height at all values above the threshold, and a shrinking string that leaves shifted height at most $B_{k-1}$ starts at height at most $F(B_{k-1})$. After trying each legal odd string, keep a resulting state for the next phase only when its shifted height is at most $B_{k-1}$. The bridge steps at the same level are strictly increasing and bounded, and an actual phase transition decreases $k$. This gives a finite recursive search with no bound chosen for the number of bridges, the number of doublings in a block, or the incoming clock. The important distinction from a fixed odd-run budget is that arbitrarily many isolated odd inverses can occur inside bridges at any level.

**A small exact separation on actual 927 digits.** Take $n_0=983967=927+4096\cdot240$, with $n_0\equiv6\bmod9$ and depth-18 child 48. Its post-clock-12 odd tail has length six followed by exactly one halving, and the first descent is at clock 31. The complete one-string split search gives **no** smaller pre-descent visitor. The two-string search through original clock seven finds its first hit there, with
$$T^7(983967)=5604005=T^{16}(691071).$$
The reverse word is `EEOOOOOEEOOOOOOO`. In the two phases each leading `EEO` is a bridge, then respectively four and six more odd inverses form the shrinking strings. The complete search rules out a two-string visit at all clocks zero through six and examines 32,078 states. Thus the minimum number of separated shrinking strings is **two** on this reference, and seven is the earliest target clock at that budget. There could still be an earlier visitor using a larger number of shrinking strings.

The preliminary discovery found the reverse word `EEOOOOOOEOOOO` from $777455$ to the same site. This word is the already recorded $m=(64n-33)/81$ clock-seven selector, not a new coverage result; the new proof locates exactly where that selector lies in the growing-bridge hierarchy. The alternate source $691071=(512n_0-345)/729$ also witnesses the same target at a longer clock. We are not claiming it is the least source; one can continue certain inverse odd strings to get other values.

For instance the latter witness transports without any timing ambiguity to
$$
 N=983967+2^{36}3^6t,\qquad M=691071+2^{45}t,\qquad t\ge0.
$$
The original has six odds by clock seven, the visitor twelve by clock 16, so the endpoint strides both equal $2^{29}3^{12}$. The visitor's relative slope is $512/729<1$. All prefixes before original clock 31 expand at the reference, and its coefficient at that clock is $3^{19}/2^{31}<1$, giving the same first descent for the lift. The **absence of a one-string witness** and the sharp earliest-clock comparison here have only been verified on the actual reference and are not asserted for those lifts.

The discovery scan used $n=927+4096t$ with $0\le t<12000$, restricted to retained depth-18 children and the residual modulo-nine classes, and required an odd tail of length at least six with one crest halving. It skipped unresolved descents beyond clock 600, searched for an eight-even witness with at most two long strings, and used the full one-string scan on the positive candidates. That finite exploratory search stops at the first verified separation. The independent two-string replay checks clocks through seven using the integer height bounds $B_1=2181295259$ and $B_2=627398514619377$, without the exploratory even cutoff.

```sh
python3 scripts/merger_927_two_tail_discovery.py | cmp - results/merger-927-two-tail-discovery.json
python3 scripts/merger_927_two_tail_exact.py | cmp - results/merger-927-two-tail-exact.json
```

This demonstrates a strict gain from allowing a second contraction phase. The remaining pointwise implication is to find a finite successful number of phases on every actual residual orbit, or to prove descent wherever this construction fails. The hierarchy itself is not that existence argument.

## A sharp two-even gate at a mixed late landing

**Proved local classification (Collatz dot 2).** On the positive integers let \(T(x)=x/2\) for even \(x\), and \(T(x)=(3x+1)/2\) for odd \(x\). Let \(n\ge32\), and let \(y=T^a(n)\), \(a\ge1\), satisfy \(3n/2\le y<27n/16\). Suppose no \(1\le m<n\) has an incoming shortcut word with at most one even departure to \(y\), and no such \(m\) has a word with at most two even departures to an earlier \(T^j(n)\), \(0\le j<a\). Then a two-even smaller visitor exists at \(y\) **if and only if** \(T^{a-1}(n)\) is even and \(y\equiv137\pmod{243}\). In that case the chronological inverse word is \(\mathtt{OEOEOOO}\) up to its first smaller source, which is
\[
m=(128y-283)/243.
\]
The same condition classifies *fresh* two-even visitors without the earlier-sites hypothesis, where fresh means that the first inverse branch differs from the original predecessor.

Write \(X=x+1\), so the inverse operations are \(E:X\mapsto2X-1\) and \(O:X\mapsto2X/3\), the latter legal iff \(3\mid X\). A word with exactly two E's and \(q\) O's has slope \(2^{q+2}/3^q\) and subtracts at most 3 in \(X\): the first E's unit subtraction can be multiplied by at most 2 (the later E), and all O's contract. For \(q\le4\) its output \(x\) is at least \(64(y+1)/81-4\), which exceeds \(n\) for \(n\ge32\). For \(q=5\), after both E's, its output is already \(<n\), since its slope is \(128/243\) and \(128(27n/16+1)/243-1<n\). Thus a fresh smaller word must have used both E's before the fifth O: if not, a prefix with \(q=5\) and \(e\le1\) would already be smaller, contradicting the local hypothesis. Truncate at the fifth O. A nonfresh word could be shortened to the earlier original site without increasing its even count, so is irrelevant to the first clock.

A fresh word requires \(y\equiv2\pmod3\), since otherwise the only available inverse is the actual E. If the true predecessor is odd, fresh E goes to residue 1 modulo 3, forcing a second E before any O. If the true predecessor is even, fresh O cannot be followed by O: that would give \((4y-5)/9<n\). It must be followed by E; the following odd run has length at most one, since the legal prefix \(\mathtt{OEOO}\) would give \((16y-23)/27<n\). The exhaustive arithmetic is:
 
| Reverse word | Output in shifted coordinate | Legal \(y\bmod243\) | Outcome |
| --- | --- | ---: | --- |
| EEOOOOO | \((128X-96)/243\) | 182 | Already admits OEOO, since \(182\equiv20\bmod27\). |
| OEEOOOO | \((128X-144)/243\) | 152 | Already admits OO, since \(152\equiv8\bmod9\). |
| OEOEOOO | \((128X-168)/243\) | 137 | Fresh when the true predecessor is even. |

Final divisibility requires each intermediate division: if a numerator does not clear its current power of 3, future doubling is a unit modulo 3 and subtracting an integer cannot cancel that failure. Conversely all legal inverses of positive integers are positive (the least legal odd-inverse target is 2). In the surviving row the forward word is \(\mathtt{OOOEOEO}\); all of its nonempty prefix coefficients exceed 1, with final coefficient \(243/128>27/16\). Since \(y\ge (3^{p_a}/2^a)n\), the prior coefficient transfer lemma applies: if \(n\) is coefficient-safe all the way forward, this gives a coefficient-safe start strictly below \(n\). No claim is made that every actual orbit visits this gate.

### The next height band and one additional gate

The same argument works up to \(y\le243n/128\), with an exact change at the height \(16y-23=27n\). Keep \(n\ge32\), \(3n/2\le y\), and the same local failure of all at-most-one-even witnesses. For a first two-even clock (or just a fresh word), the complete list in this wider band is:

| Actual predecessor | \(y\bmod243\) | Additional height guard | Fresh reverse word |
| --- | ---: | --- | --- |
| Even | 137 | None | OEOEOOO |
| Even | 236 | \(16y-23\ge27n\) | OEOOEOO |

Indeed the \(q\le4\) bound is unchanged, and at \(q=5\) the two-even slope \(128/243\) and the negative intercept give a source strictly below \(n\) even at the new upper edge. With fewer E's, a fifth O would likewise already yield a smaller witness. An initial OO is still forbidden: its slope \(4/9\) gives \((4y-5)/9<n\). Following the initial OE, three consecutive O's are forbidden because OEOOO has slope \(32/81\) and negative intercept. Two consecutive O's are now possible precisely when their legal prefix OEOO does not land below \(n\). This adds just OEOOEOO to the earlier three candidates. It has shifted expression \((128X-204)/243\), with residue 236. Residue 236 is 20 modulo 27 and so the OEOO prefix test applies. Residue 182 is in fact excluded throughout the wider band: it is 20 modulo 81, so the independent one-even word OEOOO is legal, with source \((32y-73)/81<n\) for \(y\le243n/128\). In particular the true-odd case EEOOOOO never supplies a first two-even visitor in this band. The OEEOOOO row remains excluded by its legal OO shortcut. This proves necessity and sufficiency under the stated cheaper-witness hypothesis. The new forward word OOEOOEO also has all prefix coefficients \(>1\); their terminal coefficient is the same \(243/128\), so the coefficient-safe transfer works throughout the enlarged band.

No ratio constraint below \(3n/2\) needs a separate two-even gate for this strategy: any fresh word requires \(y\equiv2\bmod3\); at \(y<(3n+1)/2\) this already gives the cheaper source \((2y-1)/3<n\). The pointwise unresolved implication is that an arbitrary surviving orbit either descends or hits some qualifying landing; these local gates do not ensure it.

### An actual 927 lift and its full ternary refinement

Let \(n_0=227591071=927+4096\cdot55564\) and \(N=n_0+2^{51}t\) for every integer \(t\ge0\). The actual prefix through first descent has 32 odds, first descends at 51, and has a two-odd crest after clock 12 with exactly one halving. At clock 50 the even predecessor is twice the landing, and
\[
Y=374572244+2\cdot3^{32}t,\qquad
M=197305543+2^8\cdot3^{27}t,\qquad
T^{50}(N)=T^7(M)=Y.
\]
Here \(1\le M<N\) and \(Y\) is in the gate band on every lift, by the base values and stride ratios. This word at 50 exists on every lift, but is not always the first:

| Start residue | First at most one even | First at most two evens |
| --- | --- | --- |
| \(N\equiv2\pmod3\) | 0, O | 0, O |
| \(N\equiv4\pmod9\) | 0, EOO | 0, EOO |
| \(N\equiv10\pmod{81}\) | none before descent | 0, EOEOOO |
| Remaining starts | none before descent | 50, OEOEOOO |

For the additional clock-zero row, EOEOOO has shifted expression \((64(N+1)-56)/81\); its exact guard is \(N\equiv10\bmod81\), and its slope is \(64/81<1\). The other 44 of 81 ternary classes require exactly two even departures and first admit that budget at clock 50.

The finite arithmetic certificate checks \(t=0,\ldots,80\) and actual original clocks 0 through 50. At any clock it enumerates fresh inverse paths, stops at a smaller source or exhausts the even budget and legal odd inverses. Search is finite: between the bounded number of E's the positive O values strictly decrease. A value divisible by 3 can only double and never reach a smaller source through that branch. In a negative replay all enumerated sources satisfy \(x\ge N\) and have affine slope in \(N\) at least 1. For each tested node with \(q\) inverse O's and \(p\) original odds, \(q+1-p\le4\) preserves its next modulo-3 decision on incrementing \(t\) by 81. A positive witness has slope \(<1\), and its guard needs only \(q-p\le4\). This proves the census on every nonnegative lift, not an extrapolation from the 81 inputs. For the reference alone the exclusions examine 103 two-even nodes before clock 50 and three one-even nodes at clock 50. The one available short ladder source, 68354417, does not meet under the prior balanced 16-step rule.

Exact arithmetic replays, run from the repository root:
```sh
python3 scripts/merger_927_two_even_gate.py 100000
python3 scripts/merger_927_two_even_clock50.py
python3 scripts/merger_927_two_even_clock50_lifts.py
```
The discovery pass searches indices \(0\le i<100000\) subject to the one-halving and ternary filters; it stops each original orbit at first descent, a cheaper visitor, or clock 300. It is not used to justify the classification or the infinite lift. The exact certificates have no incoming clock cap and are unrelated to a proof of universal descent. See the [prior-art comparison](../docs/prior-art/mergers-and-sieves.md#mixed-late-two-even-landing-gate).

### An actual lift in the new upper band

The residue-236 row is realized by \(n=95912863=927+4096\cdot23416\), with actual clock 61, landing \(168568364\), even original predecessor \(337136728\), and smaller source \(88793211\) following the forward word OOEOOEO. The single-even word OEOO is legal here, but its source \(99892363\) is greater than \(n\), which is why the earlier one-even height test cannot use it. The first descent is clock 62. For every integer \(u\ge0\), the same merger holds on
\[
N=95912863+2^{62}3^2u,\quad
M=88793211+2^8 3^{36}u,\quad
T^{61}(N)=T^7(M)=168568364+2\cdot3^{41}u.
\]
The original coefficient \(3^{39}/2^{61}\) is between \(27/16\) and \(243/128\), and the witness stride ratio is below 1. The exact replay checks 123 fresh nodes to exclude the two-even budget before 61 and four nodes to exclude the one-even budget at 61. The same guard and slope checks as in the preceding certificate preserve all these exclusions at ternary precision 2. Thus the upper-band gate is not merely a formal residue. Command: `python3 scripts/merger_927_two_even_clock61.py`.

## Six three-even gates at a mixed late landing

**Proved classification (Collatz dot 2).** Let \(T(x)=x/2\) for positive even \(x\) and \(T(x)=(3x+1)/2\) for positive odd \(x\). Let \(n\ge160\) and \(y=T^a(n)\), \(a\ge1\), satisfy \(3n/2\le y\le243n/128\). Assume that no \(1\le m<n\) can reach \(y\) with at most two incoming even departures. A **fresh** smaller-source word (one whose first reverse step differs from the actual predecessor) with three even departures then exists exactly in the six rows below. If no earlier clock has a smaller source with at most three even departures, this is also the classification of all first arrivals within that budget.

| Actual predecessor | \(y\bmod2187\) | Chronological inverse word | Source numerator over 2187 | Additional guard |
| --- | ---: | --- | --- | --- |
| Odd | 410 | EEOEOOOOOO | \(1024y-2123\) | None |
| Odd | 1982 | EEOOEOOOOO | \(1024y-2219\) | None |
| Odd | 2153 | EEOOOEOOOO | \(1024y-2363\) | \(16y-23\ge27n\) |
| Even | 650 | OEOEOEOOOO | \(1024y-2939\) | None |
| Even | 2000 | OEOEOOEOOO | \(1024y-3155\) | None |
| Even | 155 | OEOOEOEOOO | \(1024y-3443\) | \(16y-23\ge27n\) |

**Reduction to a finite table.** Write \(X=x+1\). Reverse E doubles \(X\) and subtracts 1; reverse O multiplies it by \(2/3\) when \(3\mid X\). For three E's, the total shifted subtraction is at most \(4+2+1=7\). A word with three E's and at most six O's has output \(x\ge512(y+1)/729-8>n\) throughout the band for \(n\ge160\). Seven O's with three E's do reach below \(n\), since the inverse slope is \(1024/2187\), and \( (1024/2187)(243/128)=8/9<1\). Moreover, if at the fifth O the word still had at most two E's, that prefix is already smaller: its slope is at most \(128/243\), and the unshifted intercept is negative. Every possible shortest fresh word can therefore be truncated to seven O's, with all three E's placed in the five slots **before** the fifth O (allowing repetition and including the slot immediately before it). A nonfresh reverse word discards its first letter to visit the preceding actual site without spending more even departures.

For an affine inverse word \((Ay+B)/D\) in the unshifted coordinate, initialize \((1,0,1)\), send \((A,B,D)\) to \((2A,2B,D)\) under E or \((2A,2B-D,3D)\) under O. Complete legality is the single congruence \(y\equiv-B A^{-1}\bmod D\): if an earlier division fails, later multiplication by 2 and subtraction of an integer cannot fix it. Every legal intermediate inverse remains a positive integer. Given a legal residue, its fresh step is E exactly if the actual predecessor is odd, O otherwise; in either case freshness needs \(y\equiv2\bmod3\).

Enumerating the 35 placements gives 24 words at residues \(2\bmod3\). To screen cheaper words, inspect \(0\le e\le2\), \(1\le q\le5\), ending in O. There is no first-smaller prefix ending E, and a legal fifth O with this budget already suffices. For each cheaper affine word, the condition \(243A\le128D\), \(B<0\) shows it always yields a smaller source when legal. If \(3A\ge2D\) and \(160(3A-2D)+2B\ge0\), it never does. The only intermediate words in this finite list are O, OEOO, EOOO and OOEO. The first is covered by the standing cheap-failure hypothesis; EOOO has \(y\equiv1\bmod3\), and OOEO implies an already smaller OO. The exact enumeration removes 18 of the 24 candidates by a cheaper always-small word, leaving the six displayed residues. The extra height guard in two rows is exactly the cheaper OEOO failure; the finite table does not presume that any given orbit hits a retained row. The retained forward words all have nonempty prefix coefficients \(>1\), and their common terminal coefficient \(2187/1024>243/128\) exceeds the original incoming coefficient \(3^{p_a}/2^a\le y/n\). Thus each gate also transfers infinite coefficient safety to the smaller source under the repository's transfer lemma.

### Two actual 927 lift families first meet at clock 34

| Original start \(n_0\) | Smaller start \(m_0\) | \(T^{34}(n_0)=T^{10}(m_0)\) | Inverse word | Extra ternary precision \(b\) |
| ---: | ---: | ---: | --- | ---: |
| 34177951 | 29231087 | 62430068 | EEOOOEOOOO | 4 |
| 1535312799 | 1313093935 | 2804430116 | OEOEOEOOOO | 2 |

Both are genuine one-halving 927 lifts, and the original paths first descend at clock 35. The first arm uses the high-band height guard; its earlier short balanced ladders do not give a meeting under their specified 16-step rule. The second arm has one existing balanced ladder meeting, so the new claim there is the exact minimum even budget and its first clock, not a previously uncovered start.

For **every** integer \(t\ge0\), replace \(n_0\) by \(n_0+2^{35}3^bt\) and \(m_0\) by \(m_0+2^{11}3^{15+b}t\). The landing stride from either side is \(2\cdot3^{22+b}\), and \(3^{15}/2^{24}<1\). The actual band, the high guard when required, first descent at 35, and original parities are all preserved by the exact affine coefficients. The negative replay enumerates all fresh branches with cap three before clock 34 (124 and 119 nodes respectively), then cap two at clock 34 (4 and 6 nodes). Every excluded state has slope in \(n\) at least 1 and value at least \(n\); for its inverse odd count \(q\) and original odd count \(p\), \(q+1-p\le b\). This preserves both absence of a smaller source and the next ternary decision on the progression. The DFS has no incoming clock cap and terminates because the even budget is finite and consecutive odd inverses strictly decrease. For the exact finite placement table and the two orbit certificates run:
```sh
python3 scripts/merger_late_three_even_gate.py
python3 scripts/merger_927_three_even_clock34.py
```
The witnesses give isolated families, not a proof of descent or a pointwise visit guarantee for arbitrary surviving starts.

### Full ternary profile of the two clock-34 families

Drop the ternary restriction and set \(N=n_0+2^{35}t\), \(t\ge0\), for either reference above. The full profile of the *minimum* incoming even budget and its first clock before descent is identical in the physical residue \(N\), although the two clock-34 witnesses are different.

| Guard on \(N\) | Minimum even budget | First clock at this budget | A reverse witness |
| --- | ---: | ---: | --- |
| \(2\bmod3\) | 0 | 0 | O |
| \(4\bmod9\) | 1 | 0 | EOO |
| \(10\bmod81\) | 2 | 0 | EOEOOO |
| \(433\bmod729\) | 3 | 0 | EOEOEOOOO |
| \(604\bmod729\) | 3 | 0 | EOEOOEOOO |
| \(273\bmod729\) | 3 | 1 | EEOEOOOOOO |
| \(592\bmod729\) | 3 | 1 | EEOOEOOOOO |
| \(60\bmod81\) | 3 | 7 | EEOOOOOOEOOOO |
| Complement | 3 | 34 | The respective late word above |

The guards are disjoint. The complement has 383 out of 729 classes, and admits no cheaper visitor before descent. The \(60\bmod81\) row uses the previously recorded clock-seven selector, not a new word. The profile adds a negative result: neither family has an earlier witness of that budget on the complement, despite the two genuinely different late arrivals.

The arithmetic replay starts from the single unrestricted ternary class in \(t\). At each representative it scans original clocks 0 through 34, certifying absence or first arrival separately for all four budgets. An absent branch must have source at least \(N\) and slope at least 1; a witness must have slope at most 1 and source strictly below \(N\). Its next ternary decision needs \(q+1-p\) digits of \(t\) (a terminal positive witness needs only \(q-p\)). If the representative needs more digits than its current class fixes, split into three and recurse, allowing at most six digits. On both references the procedure closes with 41 leaves; the resulting disjoint partition expands to all 729 physical residues, including each chosen early word. The replay matches both physical profiles after removing the different clock-34 word labels. All statements on each leaf extend to \(t+3^b v\) for \(v\ge0\), since the comparisons and inverse guards persist. The shared future parity through clock 35 ensures the same first descent on every lift.

Replay: `python3 scripts/merger_927_three_even_clock34_lifts.py`. This shared finite profile does not assert that any third binary continuation behaves the same way.

## Four-even gates split at an exact landing height

**Proved classification (Collatz dot 2).** For the positive-integer shortcut map \(T(x)=x/2\) on even \(x\), \(T(x)=(3x+1)/2\) on odd \(x\), let \(n\ge160\), \(a\ge1\), and \(y=T^a(n)\) satisfy \(3n/2\le y\le243n/128\). Assume no positive \(m<n\) reaches \(y\) with at most three incoming even departures. The following table classifies all **fresh** smaller-source visits using four even departures, where the first reverse step differs from the original predecessor. If no earlier clock admits a smaller source with at most four evens, the table is exact for the first such clock as well.

A row beginning E requires an odd original predecessor, and one beginning O an even original predecessor. In each row \(w\) has eight O's and the nine-O word is \(w\mathtt{O}\).
* An eight-O visitor is available exactly when \(y\equiv r_8\bmod6561\), the row is not high-only, and \(4096y-C_8<6561n\). Its source is \((4096y-C_8)/6561\).
* A nine-O visitor is available exactly when \(y\equiv r_9\bmod19683\), with source \((8192y-C_9)/19683\). Use it when the eight-O word does not yet reach below \(n\); if both qualify the eight-O prefix is already a smaller source. For a high-only row, the no-cheaper hypothesis also implies \(16y-23\ge27n\). The \(r_9\) congruence is exactly the permission to append one more O, not merely the \(r_8\) congruence.

| Eight-O inverse prefix \(w\) | \(r_8\) | \(C_8\) | \(r_9\) | \(C_9\) | High-only |
| --- | ---: | ---: | ---: | ---: | --- |
| EEOEOEOOOOOO | 2768 | 6881 | 2768 | 20323 | No |
| EEOEOOEOOOOO | 3947 | 7169 | 17069 | 20899 | No |
| EEOEOOOEOOOO | 2435 | 7601 | 8996 | 21763 | No |
| EEOEOOOOEOOO | 167 | 8249 | 6728 | 23059 | No |
| EEOEOOOOOEOO | 3326 | 9221 | 3326 | 25003 | No |
| EEOOEOEOOOOO | 3332 | 7553 | 16454 | 21667 | No |
| EEOOEOOEOOOO | 1820 | 7985 | 8381 | 22531 | No |
| EEOOEOOOEOOO | 6113 | 8633 | 6113 | 23827 | No |
| EEOOEOOOOEOO | 2711 | 9605 | 2711 | 25771 | No |
| EEOOOEOEOOOO | 4178 | 8561 | 17300 | 23683 | Yes |
| EEOOOEOOEOOO | 1910 | 9209 | 15032 | 24979 | Yes |
| EEOOOEOOOEOO | 5069 | 10181 | 11630 | 26923 | Yes |
| OEEEOEOOOOOO | 308 | 8417 | 308 | 23395 | No |
| OEEEOOEOOOOO | 1487 | 8705 | 14609 | 23971 | No |
| OEEEOOOEOOOO | 6536 | 9137 | 6536 | 24835 | No |
| OEOEEOEOOOOO | 6203 | 9857 | 12764 | 26275 | Yes |
| OEOEEOOEOOOO | 4691 | 10289 | 4691 | 27139 | Yes |
| OEOEOEOEOOOO | 488 | 10865 | 13610 | 28291 | No |
| OEOEOEOOEOOO | 4781 | 11513 | 11342 | 29587 | No |
| OEOEOEOOOEOO | 1379 | 12485 | 7940 | 31531 | No |
| OEOEOOEOEOOO | 1757 | 12377 | 14879 | 31315 | No |
| OEOEOOEOOEOO | 4916 | 13349 | 11477 | 33259 | No |
| OEOOEOEOEOOO | 6473 | 13529 | 13034 | 33619 | Yes |
| OEOOEOEOOEOO | 3071 | 14501 | 9632 | 35563 | Yes |

**Completeness.** In \(X=x+1\) the four E's subtract at most \(8+4+2+1=15\). With at most seven O's, a four-even output is at least \(2048(y+1)/2187-16>n\) at the stated lower edge. With nine O's it is already smaller, since \( (8192/19683)(243/128)=64/81<1\) and its unshifted intercept is negative. If the seventh O arrives before the fourth E, its at-most-three-even prefix already gives a smaller source since \( (1024/2187)(243/128)=8/9\). Thus every qualifying minimal word is one of the eight-O or nine-O truncations, with all four E's placed before the seventh O. A nonfresh word instead drops its first step to visit the actual previous site.

Use the affine recurrence and divisibility argument in the [three-even proof](#six-three-even-gates-at-a-mixed-late-landing). Screen the 210 placements of four E's in the seven gaps before the seventh O. Discard \(r_8\not\equiv2\bmod3\), which cannot be fresh. Then check cheaper words with at most three E's, up to seven O's and ending O, using their affine forms \( (Ay+B)/D\): \(243A\le128D,\ B<0\) makes them always smaller when legal, and \(160(3A-2D)+2B\ge0,\ 3A\ge2D\) makes them never smaller. This leaves the 24 displayed, distinct \(r_8\)'s. As in the three-even case, the only additional compatible height restrictions are failure of O (already assumed) and failure of OEOO in the seven high-only rows. In those rows, \(16y-23\ge27n\) implies \(4096y-C_8\ge6561n\), since \(351n+5888-C_8\ge0\) for \(n\ge160\). This leaves 17 possible eight-O rows and all 24 nine-O extensions. There is no numerical approximation in either cutoff.

**Coefficient-safe transfer at the additive boundary.** The retained forward words have every nonempty prefix coefficient \(>1\), as can be read from the table via reversing each word. For nine O's the terminal coefficient is \(19683/8192>y/n\). For eight O's let \(c_a\) be the original coefficient, and suppose all original prefix coefficients are at least 1. The original start must be odd, and the contribution of its first odd departure to the landing's additive term is \(c_a/3\ge1/3\); all other contributions are nonnegative. The selected \(m\) is also odd (its first forward step is O), so \(n-m\ge2\). Consequently
\[
 c_a n\ \le\ y-1/3
 = (6561/4096)m+C_8/4096-1/3
 < (6561/4096)n,
\]
because the largest eight-O \(C_8\) among the retained rows is 13349, and \(3(13349-2\cdot6561)<4096\). Thus the coefficient-safe transfer applies even when the physical landing is slightly above \(n\) times the forward terminal coefficient. The missing implication remains that every actual orbit avoiding descent must hit some qualifying landing, with a budget that may depend on the start.

### The same eight-odd prefix succeeds on one orbit and fails on another

The mixed row \(r_8=6113\) is witnessed on both sides of its height threshold. Both starts are in the one-halving 927 family. Below the threshold, \(n=52413343\) reaches \(y=78620015\) at clock one and the prefix EEOOEOOOEOOO returns \(49082087<n\). Above the threshold, \(n=513590175\) reaches \(y=833896091\) at clock 31 and that same prefix returns \(520597223>n\). Its ninth O is legal and yields \(347064815<n\), so arrival needs 13 incoming steps rather than 12. This example requires a genuine height comparison: the row is not high-only, and the eight-O congruence holds on both sides. A third start realizes a high-only row:

| Start | Landing clock and value | Source | First descent clock | Original stride | Smaller-source stride |
| ---: | --- | ---: | ---: | --- | --- |
| 52413343 | 1, 78620015 | 49082087 | 18 | \(2^{18}3^7\) | \(2^{29}\) |
| 513590175 | 31, 833896091 | 347064815 | 46 | \(2^{46}3^4\) | \(2^{28}3^{15}\) |
| 1359807391 | 34, 2483848766 | 1033769703 | 35 | \(2^{35}3^4\) | \(2^{14}3^{17}\) |

On each row add the respective stride times any integer \(t\ge0\). Original parities are fixed through first descent. The exact incoming word and size comparison persist: its slope in the original start is \(2^{4+q-a}3^{p-q}<1\), with \(p\) the original odd count at the meeting. On the two upper-side rows the eight-O prefix slope in the original start is at least 1, so its failure persists. To certify first clock and minimum budget, the replay exhausts the fresh search with cap four before the stated clock and with cap three from that clock to first descent. Counts (four-cap, three-cap) are \((9,63),(192,55),(221,11)\). Every ruled-out branch has value at least \(n\) and slope at least 1; the bound \(q+1-p\le b\), where \(b\) is the ternary exponent of the start stride, preserves each needed inverse guard. There is no incoming clock cap. These families verify the distinction in the table, not coverage of arbitrary starts.

Exact arithmetic, from the repository root:
```sh
python3 scripts/merger_late_four_even_gate.py
python3 scripts/merger_927_four_even_height_boundary.py
```

### At any fixed budget only two terminal odd counts need consideration

The same reduction does not require a separate growth estimate for each budget. Fix an integer \(e\ge1\) and define \(Q_e=\min\{q\ge0:2^e(2/3)^q(243/128)\le1\}\); use the same definition for \(Q_0\). On this band let \(n\ge(27/5)2^e\) and assume no source smaller than \(n\) reaches the landing with fewer than \(e\) even departures. A first smaller source on an \(e\)-even reverse path has only \(Q_e-1\) or \(Q_e\) O's, and all E's occur before the \(Q_{e-1}\)-th O. In fact the maximum shifted loss is \(2^e-1\). At \(q=Q_e-2\), minimality of \(Q_e\) gives \(2^e(2/3)^q(3/2)>32/27\); every such prefix with \(q\) or fewer O's stays strictly above \( (32/27)n-2^e\ge n\). At \(Q_e\), the upper-band slope is at most one and the negative unshifted intercept makes it strictly smaller. Fewer than \(e\) E's at \(Q_{e-1}\) would already give a cheaper smaller source. This gives an exact finite candidate method on each sufficiently large-height band, but no pointwise bound on the budget a nondescending orbit must need.

### Residue collisions are a separate obstruction

An unconditional uniqueness lemma for the inverse residue at fixed \((e,q)\) and fixed first letter is false. For \(e=q=4\), the two chronological inverse words OEEOEEOO and OOEEEOEO are both legal at every \(y\equiv17\bmod81\), both begin O, and have respective sources \((256y-221)/81\) and \((256y-383)/81\), differing by 2. Their common guard also makes the cheaper prefix OO legal and smaller throughout the late band, so this example does not survive the cheap-witness screen.

An exact diagnostic enumerates the \(Q_e-1\) layer from the general cutoff, keeps only the fresh \(y\equiv2\bmod3\) placements with all E's before \(Q_{e-1}\), and removes any class with a cheaper word whose upper-edge slope already guarantees descent. For budgets \(5,6,7,8,9\) the remaining counts are \(110,541,2271,11265,59464\), respectively, with no duplicate key (landing residue, first inverse letter). The \(Q_e\) layer appends O and refines each prior residue by one ternary digit, so it is also collision-free at these same budgets. The finite absence is not a general uniqueness theorem and does not imply any of the guarded classes is reached on an arbitrary orbit.

Replay: `python3 scripts/merger_late_fixed_budget_collision.py 9`. Every candidate at these five budgets is scanned, with no trajectory sampling. The next step is to determine if a collision in either terminal layer forces a cheaper guarded source, or to exhibit a collision where all cheaper guards fail.

## A tail-spacing obstruction to equal-budget residue collisions

**Proved (Collatz dot 2).** Work on positive integers under the shortcut Collatz map, with inverse E taking \(x\) to \(2x\) and inverse O taking it to \((2x-1)/3\) when \(x\equiv2\bmod3\). Suppose two distinct legal inverse words from the same landing \(y\) have the same numbers of E's and O's. Remove a common initial inverse prefix, leaving \(b\) E's in each residual word. If both residual words end in at least \(\ell\) O's, then
\[
                         3^\ell < 2^b-1.
\]
More precisely the distinct final sources differ by a nonzero multiple of \(2^\ell\); before their final \(\ell\) O's the difference is a nonzero multiple of \(3^\ell\), with absolute value \(<2^b-1\).

To prove it, cut off the \(\ell\) trailing O's and compare the two remaining middles in the shifted coordinate \(X=x+1\). Their inputs and slopes are identical because the removed initial prefix was common and the middles have identical counts. An E subtracts 1 after doubling and an O only multiplies by \(2/3\). Thus each middle has a positive subtraction at most \(1+2+\cdots+2^{b-1}=2^b-1\) for \(b>0\). The difference in the two shifted middle values is strictly smaller than that bound. To allow each final odd string, both shifted middle values are divisible by \(3^\ell\). They cannot be equal: equal middles give equal final sources, and the actual deterministic forward orbit of that source has exactly one parity word of the specified length. Distinctness also rules out \(b=0\), when the residual words consist only of O's. This proves the bound and the \(2^\ell\) final lattice spacing.

In the late two-tier classification this rules out any collision whose words share all but two E's, since both end in at least one O. In lower layers with \(Q_e-Q_{e-1}=2\), both words end in at least two O's, so a collision must separate before the last three E's; the analogous rule holds for every upper layer (at least two terminal O's). This is a necessary condition independent of cheap-witness filtering, not a proof that all surviving residues are unique.

### A real residue collision at the lower terminal count

At \(e=5,\ q=10=Q_5-1\), the inverse words OEEOOOOOEEOEOOO and OOEOOOOOEOEEEOO have the same first letter and guard \(y\equiv42920\bmod59049\). Both finish their five E's before the ninth O, the prescribed placement cutoff. Their sources are
\[
 (32768y-150625)/59049,\qquad(32768y-386821)/59049,
\]
so their difference is 4, the least gap allowed by their two common trailing O's. For \(y=161018=42920+2\cdot59049\) the sources are 89351 and 89347. Only the **larger** one can take the next O. For \(y=101969=42920+59049\), the sources are 56583 and 56579, and only the **smaller** one can take it. Thus even at the correct terminal count, keeping just the smaller source for the lower residue *before* deciding the next ternary digit is invalid in a raw word bank. This is a local diagnostic, not an asserted meeting on a specified original orbit. The whole colliding class satisfies \(y\equiv8\bmod9\), so the legal cheaper OO gives \((4y-5)/9<n\) everywhere in the late band; these two words are eliminated by the actual cheap-witness screen.

An exact replacement rule is to compare candidates only after preserving **future ternary precision**. For a given landing class \(y=r+3^q t\), two prefixes of equal counts have outputs \(A t+c_1\), \(A t+c_2\). If \(c_1\equiv c_2\bmod3^R\), where at most \(R\) O's remain, every common suffix with at most \(R\) O's is legal for one iff it is legal for the other. Indeed E preserves the precision of their difference, and legal O reduces the precision by one. Both maps are strictly increasing, so one may retain the smaller offset while keeping the same first branch and remaining budget. Equality of the existing guard alone does not give this dominance.

### Incremental residue enumeration through budget eleven

Use the same band \(3n/2\le y\le243n/128\) and upper-edge cutoffs \(Q_e\). Rather than form all large affine inverse coefficients and reduce them at the end, store the current branch as \(y=r+3^q t\), \(x=A t+c\) with \(A=2^{e+q}\) for the **counts already used**. An O appends the unique ternary digit \(d\) with \(A d+c\equiv2\bmod3\), changes \(r\) to \(r+3^q d\), and updates the state to \((2A,(2(Ad+c)-1)/3)\). E appends no ternary digit and replaces \((A,c)\) by \((2A,2c)\). At each O, prune the branch immediately if this new residue belongs to a cheaper universal-upper-edge mask.

The mask construction is exact for this specified screen. For each budget \(i\) the unconditional upper-edge slope first gives a smaller source at \(Q_i\) O's. Any smaller-budget word whose slope meets the upper-edge condition can be truncated at its first \(Q_i\)-th O (or already covered by a lower budget if it has not used all its E's). If it had fewer than \(i\) E's at \(Q_{i-1}\), it already belongs to the union of earlier masks. Thus the surviving exact-\(i\) words at \(Q_i\) suffice to add every previously uncovered mask for budget \(i\). This argument concerns always-small words throughout the band; height-conditional cheap witnesses need not be included, as omitting them makes the retained collision diagnostic more demanding.

The exact replay agrees with the earlier screen for budgets 3 through 9 and extends it to 10 and 11. At those two budgets the lower and upper layers each contain respectively **266452** and **1390754** screened words. Each lower-layer key (landing residue, first inverse letter) is unique; upper-layer uniqueness follows by truncating one O. The replay runs to a fixed requested budget, scans every legal placement of both terminal layers and stops there, with no trajectory sampling. This still neither proves uniqueness for larger budgets nor forces a gate on any particular orbit. The next algebraic gap is to turn the tail-spacing restriction or the cheaper-mask recursion into an obstruction for the remaining pairs that separate early and end with short odd tails.

Replay: `python3 scripts/merger_late_residue_collision_trie.py 11`. The [collision-source comparison](../docs/prior-art/mergers-and-sieves.md#screened-ternary-residue-collisions) distinguishes equality of exact real offsets from congruence of different offsets.

## First-divergence spacing for four, five, and six inverse evens

**Proved (Collatz dot 2).** Use the positive-integer shortcut Collatz map and its inverse letters E and O as in the preceding section. Take distinct legal inverse words from the same positive landing, with the same numbers of E and O, both ending in O. Remove their longest common initial reverse prefix. Let \(b\) be the number of E's left in each word, and let \(\ell\) be the length of their common pure-O suffix (the shorter trailing run). These bounds hold irrespective of the original orbit or any height assumption:

| Remaining E's \(b\) | Constraint on \(\ell\) | Final source gap |
| ---: | --- | --- |
| \(1,2,3\) | Impossible | — |
| \(4\) | Exactly 1 | 2 |
| \(5\) | At most 2 | 4 if \(\ell=2\) |
| \(6\) | At most 3 | 8 if \(\ell=3\) |

The extrema in the last three rows occur for raw legal inverse words. In particular the preceding spacing criterion is not sufficient: it allowed three remaining E's with one trailing O, and four remaining E's with two trailing O's.

### Opposite first steps and the small-even comparison

In the shifted coordinate \(X=x+1\), put \(\rho=2/3\). At the first differing letter one arm uses E and the other O, so the split \(x\equiv2\bmod3\) has the property that the E arm uses **at least two initial E's** before any O. After cutting off the two words' common \(\ell\) terminal O's, the middles have the same number \(N\) of O's and the same slope. Write \(L_E,L_O\) for their positive shifted subtractions, indexed by the first letter. Their difference \(L_O-L_E\) is also the difference between the E arm's and the O arm's shifted outputs. It is a nonzero multiple of \(3^\ell\). In the following two small-even arguments all we need is that the difference is a nonzero multiple of 3; this will also apply to another cut below. Necessarily \(N\ge1\), since the O-first arm begins O and still contains even letters.

* **Three remaining E's.** The E arm is \(\mathtt{EE}O^j\mathtt{E}O^k\) with \(j+k=N\), giving \(L_E=6\rho^N+\rho^k\). The O arm is \(O^s\mathtt{E}O^t\mathtt{E}O^u\mathtt{E}O^v\), \(s\ge1\), giving \(L_O=4\rho^{N-s}+2\rho^{u+v}+\rho^v\). If \(j=0\), \(3^N L_E=7\cdot2^N\) is a unit modulo 3, whereas \(3^N L_O\) is divisible by 3. If \(j\ge1\), \(3^N L_E\) has valuation exactly 1: for \(j=1\) its numerator is \(15\cdot2^{N-1}\), and for \(j\ge2\) its second term is divisible by 9. Since the O numerator is divisible by \(3^s\) and the numerator difference is divisible by \(3^{N+1}\), necessarily \(s=1\). The leading terms now cancel (\(4\rho^{N-1}=6\rho^N\)), giving \(-1<L_O-L_E<3\). This excludes every nonzero multiple of 3.

* **Four remaining E's.** Write the E arm as \(\mathtt{EE}O^j\mathtt{E}O^k\mathtt{E}O^l\), where \(j+k+l=N\); its subtraction is \(12\rho^N+2\rho^{N-j}+\rho^l\). The O arm with initial odd run \(s\ge1\) has subtraction \(8\rho^{N-s}+4\rho^a+2\rho^d+\rho^c\), \(a\ge d\ge c\ge0\). If \(j=0<k\), the E numerator has leading coefficient 14 and is not divisible by 3, unlike the O numerator. In all other cases its valuation is exactly 1. For \(j=k=0\) this follows from \(15\cdot2^N\); for \(j=1,k\ge1\) the first two terms combine to \(30\cdot2^{N-1}\), with the last divisible by 9; for \(j=1,k=0\) the two later contributions combine to \(3\rho^{N-1}\), whose normalized numerator is divisible by 9; for \(j\ge2\) both later normalized terms are divisible by 9. Hence \(s=1\), the leading terms cancel, and \(-3<L_O-L_E<7\). The only nonzero multiples of 3 in that interval are 3 and 6. For 6 to occur we need \(a=0\), since otherwise \(4\rho^a+2\rho^d+\rho^c\le17/3<6\). Then that sum is 7, and \(2\rho^{N-j}+\rho^l\) would have to equal 1. If \(l=0\) the sum exceeds 1; if \(l>0\) both terms have even numerator over a common odd denominator. Thus only 3 is possible, with the O-first arm smaller. It follows that \(\ell=1\) and the final gap is 2. The cases \(b=1,2\) were already excluded by \(3^\ell<2^b-1\).

### Extreme gaps and the negative integer orbit

With \(b\) even letters in a middle, if an odd letter follows its first E, the first unit subtraction contributes at most \(2^{b-1}\rho\), and all the other contributions total at most \(2^{b-1}-1\). Thus any middle subtraction greater than \((2^b-1)-2^{b-1}/3\) requires all O's before the first E, giving subtraction \(2^b-1\) exactly. A proposed gap \(g\) larger than that bound therefore forces the other loss to be \(L=2^b-1-g\).

If \(L\) is an integer, it can occur only if the negative starting integer \(-L-1\) reaches \(-1\) under the same shortcut map, now extended to negative integers. Indeed the middle has shifted affine expression \(AX-L\), so at shifted input \(X=0\) its output is \(-L\). The ordinary inverse formulas at \(x=-1\) are integral at every intermediate step when the final value is integral: later factors of 2 and added integers cannot repair an earlier denominator power of 3. They remain negative throughout; reversing the legal middle shows the claimed forward visit. In particular \(L=4,9\) are impossible, since \(-5,-7,-10\) form a cycle disjoint from \(-1\). This obstruction is about a finite affine loss and implies nothing about positive nonconvergence.

For \(b=5\), gap \(27\) is excluded by this argument (the forced smaller loss is \(31-27=4\)); the previous spacing already excludes \(\ell\ge4\), so \(\ell\le2\). When \(\ell=2\), the only other possible middle gaps are \(9,18\). At least one middle ends E. Its loss has odd numerator over an odd denominator; a middle ending O has even numerator, because after its last E the positive power of \(\rho\) gives a factor 2. If the gap is 18, both therefore end E. Strip one E from each middle: the losses now differ by 9, are from opposite-first arms with four E's left, and have the same O count. This contradicts the four-even comparison above, which allowed only 3 for a nonzero multiple of 3. Hence only middle gap 9 remains, giving final gap 4.

For \(b=6,\ \ell=3\) the possible middle gaps are 27 and 54. A gap of 54 forces the smaller loss \(63-54=9\), which is excluded by the same negative cycle; only 27 remains, giving gap 8. Larger \(\ell\) already fail the spacing bound. The same extreme test also eliminates the largest lattice gaps \(108,243,486\) at \((b,\ell)=(7,3),(8,4),(9,5)\): the forced smaller losses \(19,12,25\) enter the same negative cycle. Explicitly \(-20\mapsto-10\), \(-13\mapsto-19\mapsto-28\mapsto-14\mapsto-7\), and \(-26\mapsto-13\).

### Sharp raw fixtures and remaining subproblem

| \(b,\ell,\lvert\Delta\rvert\) | Guard for the shared split | E-first word | O-first word |
| --- | --- | --- | --- |
| \(4,1,2\) | \(11\bmod27\) | EEOEEOO | OEEEOEO |
| \(5,2,4\) | \(62\bmod81\) | EEEEOEOOO | OEEOEEEOO |
| \(6,3,8\) | \(692\bmod2187\) | EEEEOEOEOOOOO | OOEOEOEEEEOOO |

The exact arithmetic replay scans fixed counts, sorts shared residues, and stops at the first match or the stated odd-count cap for each fixture. The no-gap-8 entry for \(b=5,\ell\ge2\) is a finite cross-check only; the proof above is unrestricted. Command: `python3 scripts/merger_first_split_spacing_fixtures.py`.

For screened late landing candidates, this forces a collision to spend at least four remaining even departures at the first divergence, or at least five when the common terminal odd string has length two, or at least six when it has length three. These are raw restrictions; the fixtures do not assert that a cheaper late-band visitor fails. The exact remaining step is to show that each still-allowed first split produces a cheaper positive source at the physical height, or find an allowed split that survives the cheaper screen.

### Every four-even first split has a cheaper companion

**Proved.** In fact every collision of the \(b=4\) type is eliminated by the cheap-witness screen in the late two-tier problem. More generally, after the common inverse prefix, every such collision is exactly the pair
\[
 \mathtt{EE}O^{k+1}\mathtt{EEOO},
 \qquad
 \mathtt{OE}O^k\mathtt{EEOEO}
 \quad(k\ge0).
\]
A third legal path after the same prefix uses just \(\mathtt{OE}O^{k+1}\); it gives a positive source smaller than **both** ends of the collision. Thus at any comparison height, if either four-even arm gives a smaller source, so does this cheaper arm. No parity or height premise is needed beyond legality of the original collision.

To classify the words, use the four-even comparison just proved, cut the single shared terminal O, and retain the notation \(\rho=2/3\). After cancellation of the leading terms, the exact equation is
\[
 4\rho^A+2\rho^B+\rho^C-2\rho^U-\rho^V=3,
 \qquad A\ge B\ge C\ge0,\quad U\ge V\ge0.
\]
Here \(U=N-j,\ V=l\) on the E arm; on the O arm \(A,B,C\) count O's after the second, third and fourth E respectively. The modulo-2 reduction in \(\mathbb Z[1/3]\) forces exactly one of \(C,V\) to be zero. If \(V=0,\ C\ge1\), the O arm's remaining loss must exceed 4, so \(4\rho^A>2\). Thus \(A=B=C=1\), requiring \(\rho^U=1/3\), impossible.

If \(C=0,\ V\ge1\), the equation becomes \(4\rho^A+2\rho^B-2=2\rho^U+\rho^V>0\). The right side has 2-adic valuation \(V\). With \(B=0\) this gives \(V=A+2\), inconsistent with \(4\rho^A=2\rho^U+\rho^V\le3\rho^{A+2}\). With \(B\ge1\) positivity instead gives \(A\le4\). The positive left sides for the six remaining pairs \((A,B)\) in order \((1,1),(2,1),(2,2),(3,1),(3,2),(4,1)\) are \(2,10/9,2/3,14/27,2/27,10/81\). All have 2-adic valuation 1, so \(V=1\), which removes the last four (the right side is strictly greater than \(2/3\)). The value \(10/9\) would require \(\rho^U=2/9\), impossible; the value 2 gives \(U=1\). Thus \((A,B,C,U,V)=(1,1,0,1,1)\). Reading the odd gaps back from these suffix counts gives the two asserted words with \(k=N-2\).

Let \(Z\) be the shifted value after \(\mathtt{OE}O^k\). The other arm's prefix \(\mathtt{EE}O^{k+1}\) reaches \(2Z\), as both are scaling the identity \(2(4X/3-1)=(2/3)(4X-3)\). The full sources have shifted values \((32Z-12)/9\) and \((32Z-30)/9\), whose legality forces \(Z\equiv6\bmod9\). Thus \(Z\ge6\), and appending O directly to \(\mathtt{OE}O^k\) is legal and gives \(2Z/3<(32Z-30)/9\). At the level of the full words including the common prefix, this substitute drops three E's and one O; its inverse slope is exactly \(3/16\) of the original slope. At either late terminal layer the full-word slope times the upper height edge is at most \(3/2\); the companion is therefore always smaller throughout that band (its unshifted intercept is negative). This rules out every \(b=4\) collision in the screened enumeration, not merely cases when the original two words both happen to be smaller.

As an exact illustration at the lower terminal rank for six evens, \(y=151313\) permits EEEEOOOOOOOOOEEOO and EEOEOOOOOOOOEEOEO, both with eleven O's. After their common EE the split has \(k=8\); the two sources are 111955 and 111953. Their cheaper companion EEOEOOOOOOOOO has three E's, ten O's, and source 20991. This is a residue-level diagnostic, not a claim about an actual original-start clock. The first possible screened collision now needs **at least five E's after its first divergence**, with any common terminal odd tail still constrained by the preceding gap bounds. A corresponding structural classification for five remaining E's is open.

## The carry classification eliminates five- and six-even first splits

**Proved, with a finite exact enumeration (Collatz dot 2).** Use the positive shortcut Collatz map \(T(x)=x/2\) for even \(x\), \(T(x)=(3x+1)/2\) for odd \(x\). Let two distinct legal reverse words from a positive landing \(y\) have equal even and odd counts and both end in O. Strip their longest common initial inverse prefix. If exactly five or six E's remain in each arm, there is a **strictly cheaper** legal positive source no larger than either full source. It is obtained by following the smaller-source arm and stopping before a fixed tail with inverse slope at least \(3/2\). In the late two-tier problem, this cheaper prefix has upper-edge slope \(<1\) throughout the height band. Thus a collision surviving that screen must spend at least seven E's **after its first difference**, regardless of its full budget or total length.

### Exact enumeration without an odd-length cap

Write \(\rho=2/3\), and strip the maximal common terminal O-run of length \(\ell\ge1\). Let \(b\) be the even count remaining after the first split, and call the arms E-first and O-first. For a middle with \(b\) E's write
\[
 L=\sum_{i=0}^{b-1}2^i\rho^{t_i},\qquad
 0\le t_0\le t_1\le\cdots\le t_{b-1},
\]
for its loss in the shifted coordinate. Here \(t_i\) counts the O's after the \(i\)-th E read from the end, with indexing starting at 0. The total odd count \(N\) in the middles equals the E-first highest exponent because this arm starts E. The E-first word must start with a positive **even** initial E-run: at the split \(x\equiv2\bmod3\), consecutive E's alternate the residues 2 and 1 and the next O is legal only at 2. The O-first highest exponent is strictly below \(N\), since it starts O. Thus the highest occupied exponent group contains only E-first terms, in positive even number. The smallest occupied exponent is zero because the common O-run was maximal.

The signed integer gap \(g=L_O-L_E\) satisfies \(0<|g|<2^b-1\) and \(3^\ell\mid g\). These bounds follow from the preceding spacing proof. To enumerate the exact exponent schemes, start at exponent zero with carry \(C=g\). At an occupied exponent assign the next unused terms from either sorted list, allowing none from one list but at least one overall. If the signed sum of their coefficients (O-first minus E-first) is \(S\), put \(h=C-S\). If no terms remain the branch is valid precisely if \(h=0\) and the highest group has the required E-first parity. Otherwise advance by a strictly positive number \(d\) of exponents:
* If \(h\ne0\), the only possible steps are \(1\le d\le v_2(h)\), and the new integer carry is \(h3^d/2^d\). Indeed every later term has 2-adic valuation at least \(d\) after rescaling the current exponent to zero, because its denominator is odd.
* If \(h=0\), the next carry remains zero and \(d\) is an arbitrary positive integer. Record that advance with a star; the later arithmetic is independent of its value.

There are at most \(2b\) occupied groups; each consumes at least one new term and each nonzero carry has a finite range of possible advances. Therefore this is a finite exhaustive symbolic search even when the original words can have arbitrarily long odd runs. Conversely each resulting scheme gives the exact signed gap for every allowed value of each star; reconstructing the words from their exponent lists gives the stated first steps and suffixes. The guard of either word supplies joint legality: they have identical total slope and integral final difference, since multiplying \(g\) by \(\rho^\ell\) cancels its ternary denominator. Earlier legality then follows from the standard inverse integrality argument.

### Certifying the smaller companion

Take the smaller-source arm (O-first if \(g>0\), E-first otherwise). A fixed suffix can be read from its initial exponent groups, up to the first symbolic advance. Choose any suffix starting at one of these E's and including the final \(\ell\) O's. In \(X=x+1\) its affine map is \((AZ+B)/D\), with \(A\) a power of two and \(D\) a power of three. The smallest positive legal shifted input is \(z_0=(-BA^{-1}\bmod D)\) with zero replaced by \(D\). The two exact checks
\[
             2A\ge3D,\qquad (A-D)z_0+B\ge0
\]
prove that the suffix has slope at least \(3/2\) and does not decrease any positive legal input. Every chosen suffix contains at least one E, so its pre-suffix source is cheaper and no larger than the smaller full source. For the two terminal counts \(Q_e-1,Q_e\) the full inverse slope times the upper height edge \(243/128\) is at most \(3/2\); stripping this suffix puts that product strictly below one (equality \(2A=3D\) is impossible). The cheaper prefix map has nonpositive unshifted intercept, so it is always smaller on that band, including cases in which neither original candidate has yet dropped below the comparison start.

The complete exact replay gives:

| \(b\) | \(\ell\) | Signed gaps with a scheme, followed by counts | Without an expanding suffix |
| ---: | ---: | --- | ---: |
| 5 | 1 | \(3:8,\ 6:2,\ 9:3\) | 0 |
| 5 | 2 | \(9:3\) | 0 |
| 6 | 1 | \(-3:8,\ 3:25,\ 6:8,\ 9:20,\ 12:5,\ 15:7,\ 18:3,\ 21:3,\ 27:1,\ 33:1\) | 0 |
| 6 | 2 | \(9:20,\ 18:3,\ 27:1\) | 0 |
| 6 | 3 | \(27:1\) | 0 |

All larger terminal tails for these \(b\) are already ruled out by the spacing theorem. The counts are symbolic schemes, not a count of finite words or a sample of endpoints. In the only six-even three-tail motif, for example, the smaller O-first arm is OOEOEOEEEEOOO; after OOEOEO the tail EEEEOOO has slope \(128/27\) and maps the smallest shifted legal input 6 to 24. It can be discarded. At five evens and two terminal O's the three schemes combine into two families (one has an arbitrary odd run); every smaller arm ends with the expanding inverse tail EEOO. At six evens and one terminal O eight negative-gap schemes instead require trimming the E-first arm, so a rule that always trims O-first would miss them.

Replay from the repository root:
```sh
for pair in '5 1' '5 2' '6 1' '6 2' '6 3'; do
  set -- $pair
  python3 scripts/merger_first_split_tail_screen.py "$1" "$2"
done
```
For full exponent schemes, run `python3 scripts/merger_first_split_loss_carry.py 5 1`. The finite bound here is on E's after first divergence, **not** incoming clocks or original histories. A general theorem for all remaining budgets and a pointwise theorem forcing a qualifying merger are still open.


### An analytic suffix budget bound at every cost

The band screen also gives a general restriction with no symbolic enumeration. Write \(U=243/128\), let \(s\) be the common full inverse slope of a colliding candidate pair, and put \(\beta=Us\). In a pair that survives the upper-edge cheaper screen, **every suffix starting at an E on either arm has slope strictly below \(\beta\)**. Otherwise discard just that suffix: the remaining legal prefix uses fewer E's and has inverse slope at most \(1/U\), giving a smaller source throughout the band. At equality the unshifted intercept is strictly negative, since a prefix with no O at all has slope at least 1 and could not have slope \(1/U<1\).

Consequently each term \(2^i\rho^{t_i}\) of either loss above satisfies \(2^{i+1}\rho^{t_i+\ell}<\beta\). This defines an exact termwise upper bound: for \(j\ge1\), let \(m_j\) be the least integer \(q\ge\ell\) such that \(2^j\rho^q<\beta\). Then
\[
 3^\ell\ \le |g|\ <\
       \sum_{j=1}^{b}2^{j-1}\rho^{m_j-\ell}
 \ \le\ \frac{b\beta}{2}\rho^{-\ell}.
\]
The strict gap bound uses the positivity of the other arm's loss. In particular a surviving pair requires \(b>2^{\ell+1}/\beta\), exponentially in the shared tail length. The exact sum yields the following **necessary** minimum for \(b\), using \(\beta\le3/2\) in the lower terminal layer and \(\beta\le1\) in the upper layer:

| Common terminal O's \(\ell\) | 1 | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Lower-layer necessary \(b\) from the sum | 4 | 7 | 14 | 28 | 53 |
| Upper-layer necessary \(b\) from the sum | 5 | 10 | 20 | 40 | 79 |

These are not existence claims. The finite carry theorem above still removes all \(b\le6\) in either layer. Together the two results reduce the first remaining case \(b=7\) to at most two terminal O's in the lower layer and just one in the upper layer; neither result resolves those surviving short tails by itself.

Exact sum replay: `python3 scripts/merger_first_split_tail_screen.py bounds`.

## Exact late-band collisions are eliminated through nine remaining evens

**Proved for the late two-tier band (Collatz dot 2).** Work with the positive shortcut map, the first split of two equal-count legal inverse words, and the upper-edge cheaper-witness screen as above. There is no screened collision with seven E's remaining. With eight E's remaining, the screen based **only on upper-edge slopes** admits one formal family. Every member of that family has a physically smaller cheaper companion whenever either colliding source is below the start, so there is no surviving eight-even collision under the exact late-band smaller-source comparison. The same finite carry method with a physical tail check also eliminates nine remaining evens. Ten is the first unclosed budget in this method.

The budget bound in the previous section leaves only \(\ell=1,2\) for either \(b=7\) or \(8\), using \(\beta\le3/2\) for both terminal layers. In the integer carry recursion, impose the termwise lower exponents \(m_j-\ell\) for \(m_j\) the least \(q\ge\ell\) with \(2^j(2/3)^q<3/2\). At each occupied exponent before the first star, a term must meet its own lower bound; after that star, retain every later group, because increasing the free gap makes all such later bounds hold. This may overcount under imposed total lengths, but cannot discard any eligible pair. Only signed multiples of \(3^\ell\) of magnitude strictly less than the sum bound are tried. Two further exact prunes are valid: an integer carry must lie between minus the sum of the remaining E coefficients and the sum of the remaining O coefficients (all powers of \(\rho\) have magnitude at most one); before reaching the last group, there must still be at least two E-first terms for the required even highest group.

The complete symbolic replay has no solutions for \((b,\ell)=(7,1),(7,2),(8,2)\). For \((8,1)\) it retains exactly one exponent scheme, with positive loss gap \(g=3\). Its E-first exponents are \(0,8,11,11,11,11,12+d,12+d\); the O-first exponents are \(2,4,6,6,7,9,10,11+d\), where \(d\ge1\). The actual smaller-source arm is O-first. It starts \(\mathtt{OE}O^{d+1}\), followed by the fixed tail
\[
                     \mathtt{EOEOOEOEEOOEOOEOOO}.
\]
On the shifted input \(Z\) after that initial prefix, the tail gives \((262144Z-563528)/177147\). Its slope exceeds 1, and the smallest positive legal shifted input is \(165845\), which it maps to \(245416\). Therefore the stop at \(Z\) is strictly smaller than the O-first final source for **every** legal member of the family and spends seven fewer E's. This gives the missing exact-height companion. The tail slope is \(2^{18}/3^{11}<3/2\), which explains why the bound with \(\beta=3/2\) alone leaves this scheme; the cheaper slope ratio is \(3^{11}/2^{18}\). In fact the slope screen would already eliminate this family whenever the original edge product \(\beta\le2^{18}/3^{11}\), in particular throughout the upper terminal layer.

At nine remaining E's, the termwise analytic bound again leaves only \(\ell=1,2\). The upper-edge slope sieve gives 33 schemes for \((\ell,g)=(1,3)\) and one for \((2,9)\), and no others. Check fixed tails on the arm with smaller source, using \(A>D\) and \((A-D)z_0+B\ge0\) as in the previous certificate. Unlike the first sieve, this does **not** require \(2A\ge3D\): we want the physically cheaper prefix whenever that arm is below \(n\). For completeness, a suffix on the larger arm also certifies a cheaper prefix if its expansion at \(z_0\) is at least the full source gap \(|g|\rho^\ell\); the code checks both. All 34 nine-even schemes admit such a trimming. At ten remaining E's the analogous replay gives seven schemes with \(\ell=1,g=3\) still unresolved by this test, and no other unresolved scheme. A failure to trim is not a counterexample to the existence of another cheaper word.

Exact replay, including all allowable star distances:
`python3 scripts/merger_first_split_screened_carry.py 7 10`

### A unit-slope reduction for genuinely smaller sources at large starts

Fix \(b\), and let \(q_b\) be the largest \(j\ge0\) such that \(2^b(2/3)^j>1\). Suppose two colliding terminal words with \(b\) E's after their first split give a smaller source on at least one arm, and no legal source below \(n\) with fewer E's exists. If \(n\ge2^{b+1}3^{q_b}\), **every suffix starting E on either arm has slope below 1**. Indeed, any suffix with slope \(\alpha>1\) uses at most \(b\) E's and at most \(q_b\) O's, so \(\alpha-1\ge3^{-q_b}\). Its legal pre-suffix shifted input is \(Z\ge n+1\) by the cheaper-source hypothesis. The shifted loss is at most \(2^b-1\), making its physical expansion at least \((\alpha-1)Z-(2^b-1)>2^b\). But the two full sources differ by less than \(2^b\) by first-divergence spacing; if either is below \(n\), neither can be above \(n+2^b\). This contradiction proves the unit-slope restriction (exact equality of a positive even/odd slope to 1 is impossible). Hence the stronger upper-layer termwise bounds with \(\beta=1\) apply to **both** physical terminal layers for sufficiently large \(n\) at a fixed remaining budget. Below this size threshold the exact no-cheaper question still needs a separate comparison. Neither reduction forces a candidate gate along an arbitrary orbit.


The unit-slope version of the replay, `python3 scripts/merger_first_split_screened_carry.py 10 11 1 1`, finds no allowed exponent scheme in either necessary terminal length (one or two) at \(b=10,11\). Thus the ten- and eleven-even physical collision cases are also eliminated once \(n\) reaches the stated size bound: at \(b=10\) it is \(264479053824\), and at \(b=11\) it is \(1586874322944\). In the late band, the remaining open cases at these two budgets are below those thresholds, for any admissible full count; for unbounded \(b\) there is still no general exclusion.

### Small-height closure for ten and eleven remaining evens

The large-start hypothesis is not needed for \(b=10,11\) in the late two-tier band. Here is an exact closure of the finite size complement, without enumerating forward orbits. For a suffix with \(j\) E's let \(q_j\) be the largest \(q\) with \(2^j\rho^q>1\), and set \(\eta_b=\min_{1\le j\le b}(2^j\rho^{q_j}-1)\). Any slope \(>1\) is at least \(1+\eta_b\). The preceding physical-expansion proof therefore works already for \(n\ge B_b=\lceil2(2^b-1)/\eta_b\rceil\). Exact fractions give \(\eta_{10}=\eta_{11}=5077565/129140163\), \(B_{10}=52037\), and \(B_{11}=104125\).

It remains to check \(n<B_b\). As in the two-tier theorem, \(n\ge(27/5)2^e\) for full even budget \(e\), so \(e\le13\) for \(b=10\) and \(e\le14\) for \(b=11\). The shared inverse prefix has at most \(e-b\le3\) E's and each O is decreasing on positive values. Thus the first split has physical value \(x\le8\lfloor(243/128)(B_b-1)\rfloor\), at most 790296 and 1581376 respectively. The full word's odd count is at most \(Q_{e_{\max}}\), respectively 24 and 26. Expand each residual exponent scheme for every positive star distance within that odd-count bound (using the full bound also for the residual arm, which only enlarges the candidate set). The smallest positive legal split for the E-first arm is its exact affine residue modulo \(3^q\). The results are:

| Remaining E's | Exact placements in the residual schemes | Minimum legal split | Maximum possible physical split |
| ---: | ---: | ---: | ---: |
| 10 | 26 | 171090002 | 790296 |
| 11 | 357 | 10840337 | 1581376 |

Neither residual case can occur below its size bound. Combined with the unit-slope proof above, this eliminates all screened physical collisions with up to **eleven** E's after their first split in the stated band. Replay: `python3 scripts/merger_first_split_small_height.py`. This does not treat twelve remaining E's or assert a pointwise merger for every orbit.

## The twelve-even boundary is sharp on an actual clock-four landing

**Proved counterexample to screened uniqueness, not to Collatz (Collatz dot 2).** Use the shortcut Collatz map \(T(x)=x/2\) for positive even \(x\) and \(T(x)=(3x+1)/2\) for positive odd \(x\). Take
\[
n_0=3383554897563,\qquad y_0=T^4(n_0)=5709748889639.
\]
The original word to \(y_0\) is OOEO, with \(y_0=(27n_0+23)/16\) in the late band. The following two **chronological inverse** words start with E, opposite the original last O:

```text
EEOOOEOEEOOOEEEEOOEEOOOOOEEEOOOEOOOOOOOOOO
EEOOOEOOEOOOEOEOOEOOEOEOOEOOEOOEOEOOEOOEOO
```

They share \(\mathtt{EEOOOEO}\) and then first differ with exactly twelve E's remaining. The total cost is fifteen E's and twenty-seven O's, with \(27=Q_{15}-1\). The two affine inverse maps are
\[
 \frac{2^{42}y-13598830250939}{3^{27}},
 \qquad
 \frac{2^{42}y-44101220190887}{3^{27}} .
\]
At \(y_0\) the sources are 3293085064191 and 3293085064187, both strictly below \(n_0\). Their difference is 4. Both exact forward trajectories meet the original at clock 42 on their side and clock four on its side. They also satisfy the coefficient-safety transfer inequalities (all nonempty forward prefix coefficients exceed one, and the terminal \(3^{27}/2^{42}>27/16\)).

No smaller source with at most fifteen incoming E's visits original clocks zero through three. No smaller source with at most fourteen E's visits **any** original clock before first descent, which is at clock thirteen. Thus the two words really are first-clock, minimum-even-budget witnesses, not competing words on a residue already removed by a cheaper guard. This makes the previous eleven-even **first-divergence bound** sharp, even though the full minimum budget here is fifteen.

### Exact arithmetic and a full lift

For each pre-descent site, enumerate legal reverse paths from the actual landing: root \(x\), E branch \(2x\) when the even cap permits, and O branch \((2x-1)/3\) when \(x\equiv2\bmod3\). At a multiple of three, only doublings are possible and none lowers that node's value. Every uninterrupted odd-inverse string strictly decreases, so the search is finite with the bounded even count and needs no incoming clock cap. The exact census examines 4331 nodes over clocks zero through three with cap fifteen, and 29690 nodes from clocks four through twelve with cap fourteen. At each site the minimum is exactly \(n_0\). For every visited node its slope as a function of \(n\) is at least one, and the maximum \(q+1-p\) is 23 (where \(q\) is the incoming odd count, and \(p\) is the actual original odd count to that site). These facts preserve the inequalities and every next legal reverse decision.

For all integers \(t\ge0\), put
\[
N=n_0+2^{13}3^{24}t,\quad
Y=y_0+2^9 3^{27}t,\quad
M_i=m_{i,0}+2^{51}t .
\]
All original parities through clock thirteen are preserved by the dyadic stride; the original coefficients are at least one before clock thirteen and strictly less than one there. Since \(2^{38}<3^{24}\), both smaller-source comparisons persist. The source gap remains 4. The ternary precision 24 preserves the two full words at clock four and is more than sufficient for the negative census. Hence first descent, first merger within budget fifteen, and exact minimum budget all persist on every lift. The statement is a certificate on this explicit family, not a search extrapolation.

### A smaller-only residue representative loses a genuine next-tier witness

For a fixed \(t\), enumerate the legal words at this landing with fifteen E's and exact terminal odd count 27 or 28. Every legal such word ending O already gives a smaller source: the largest slope (at 27 O's) times \((27N+23)/(16N)\) is strictly less than one for \(N\ge n_0\), and the inverse intercept is nonpositive. This census needs at most 28 O's, so checking representatives \(t=0,1,2\) preserves all its guards on their respective ternary lifts (\(Y\) changes by a multiple of \(3^{28}\)). At 27 O's exactly the two displayed words exist. At 28 O's:

| \(t\bmod3\) | All length-43 words with fifteen E's and 28 O's, ending O |
| --- | --- |
| 0 | The smaller-source word with one O appended |
| 1 | The **larger-source** word with one O appended |
| 2 | None |

The final sources increase by \(2^{51}\equiv2\bmod3\) per \(t\)-increment, and are initially \(0\bmod3\) for the larger source and \(2\bmod3\) for the smaller. This proves the two different extension guards; the exact census rules out a third 28-odd choice. Thus collapsing to the smallest source at a lower-tier residue before storing the next ternary digit loses a genuine unique witness, even after the cheaper-word screen and along an actual positive original orbit. A valid minimum cache must distinguish the remaining ternary precision or compare only once all requested suffixes have been resolved.

Exact reproduction:
```sh
python3 scripts/merger_twelve_split_clock4.py
python3 scripts/merger_twelve_split_clock4_layers.py
```
The discovery started from the twelve-even, two-tail unit-slope carry schemes, tested small common prefixes, then chose the minimum cheaper ancestor as the actual comparison start; the written certificate above does not rely on completeness of that discovery scan. This resolves the uniqueness question negatively. The pointwise Collatz gap remains finding some descent or smaller-source witness for every hypothetical nondescending start, not ensuring there is a unique word once a witness exists.

## A linear bound on the width of a retained residue class

**Proved (Collatz dot 2).** Use the same positive shortcut map. At a landing \(y\), consider any family of legal inverse words with the same total even and odd counts \(e,q\), all giving sources strictly below a common start \(n\), and assume there is no smaller source with fewer than \(e\) even departures. Suppose the words share a common initial inverse prefix, have \(b\ge1\) E's remaining after it, and end in at least \(\ell\ge1\) O's. For \(n\ge\lceil(2^b-1)/\eta_b\rceil\), where \(\eta_b\) is the exact positive minimum slope excess in the small-height argument, there are at most
\[
                      \left\lceil b/2^{\ell+1}\right\rceil
\]
distinct sources in the family. This bound is attained at \(b=12,\ell=2\) by the two actual clock-four words above. It is a width bound at one residue and count, not a bound on how many distinct residues an actual prefix can encounter.

For a suffix beginning at an E after the common prefix, its pre-suffix input in shifted coordinates is \(Z\ge n+1\): reaching that input uses at least one fewer E. If the suffix had slope \(\alpha>1\), its loss would be at most \(2^b-1\), so its output would exceed \(Z\) by the size hypothesis and the definition of \(\eta_b\). This contradicts the assumed smaller terminal source. Equality \(\alpha=1\) is impossible for a suffix with E's. Thus every such suffix has slope \(<1\).

The common split input has the same coefficient in every full residual word. The \(j\)-th unit subtraction from the end contributes \(2^{j-1}\rho^{t_j}\) to its total loss, where \(\rho=2/3\) and \(t_j\) is the number of O's after that E. Its suffix slope is exactly twice that contribution, so every term is \(<1/2\). The positive total losses therefore occupy an interval of width \(<b/2\), and so do the final sources. All sources are shifted multiples of \(2^\ell\) because the trailing O's multiply by \(2^\ell/3^\ell\). Distinct words at fixed counts give distinct sources by determinism of the forward map. Counting points in this lattice proves the bound.

There is an analogous unconditional bound on a **band-screened word bank**, even before comparing actual source sizes: if \(s\) is the common full inverse slope and \(\beta=(243/128)s\), then each suffix starting E must have slope \(<\beta\), as shown in the analytic suffix budget bound. Replace \(b/2\) by \(\beta b/2\); the count is at most \(\lceil \beta b/2^{\ell+1}\rceil\). The termwise exponent cutoffs can reduce this further. For the clock-four progression, \(\lceil(2^{12}-1)/\eta_{12}\rceil=104151\), the pair shares two final O's, and it attains the width 2 from the physical bound.

Finally, on a fixed landing lift \(y=y_0+C3^q t\) with \(3\nmid C\), every word with these fixed counts has source \(x(t)=x(0)+C2^{e+q}t\). A final string of \(k\) further O's is legal exactly when \(x(t)+1\equiv0\bmod3^k\), specifying one class of \(t\) per source. Distinct sources give disjoint such classes as soon as \(3^k\) exceeds their width. Thus a finite cache need not retain exponentially many candidates at the same equal-cost residue; it may keep the minimum within each required future residue, and the number of distinct sources is already linearly bounded. It cannot in general discard all but one: the actual example exhibits the two distinct next-digit choices at the first minimum-budget clock. A uniform bound on the budget or an actual-orbit forcing argument remains open.

## From a minimum-even physical merger to a coefficient-safe smaller start

**Proved (Collatz dot 2).** Let \(T\) be the positive shortcut map and let \(n>1\) be coefficient-safe, meaning that every actual nonempty forward prefix from \(n\) has multiplier \(3^p/2^a\ge1\). In particular \(n\) is odd. Let \(y=T^a(n)\), \(a\ge1\), have \(y\le(243/128)n\), and suppose some \(m<n\) reaches \(y\). Choose a witness with the **minimum** incoming even count \(e\ge1\). If
\[
        n\ge\left\lceil(2^e-1)/\eta_e\right\rceil,\qquad n-m>e/2
\]
(with \(\eta_e\) as in the width proof), then \(m\) itself is coefficient-safe. The same conclusion for \(e=0\) follows directly from the all-odd incoming word and its zero shifted loss.

By minimality \(m\) is odd, since otherwise dropping its first E gives a smaller source at a lower budget. For a reverse suffix beginning E, its pre-suffix source is at least \(n\) by the same minimality. The large-start argument from the width proof then gives inverse suffix slope \(<1\), as the final source is below \(n\). Thus every nonempty forward incoming prefix ending at an E has coefficient \(>1\). A prefix ending O either contains only O's or is an expanding earlier prefix times a positive power of \(3/2\). Hence **every** incoming prefix coefficient exceeds one, irrespective of which minimum-cost witness is selected.

Write the original landing as \(y=c n+B\) in unshifted coordinates. Its first odd departure contributed \(c/3\) to \(B\), and all remaining offsets contributed nonnegative amounts, so \(B\ge c/3\). Write the inverse incoming word in shifted coordinates as
\[
                       m+1=s(y+1)-L.
\]
Each shift subtraction in \(L\) is half the slope of the suffix beginning at its E; hence \(L<e/2\). If \(s c\ge1\), then \(s\ge128/243\) by \(c\le y/n\), and
\[
 n-m = n+1-s(y+1)+L
      \le 1+L-s(B+1)
      \le 2/3+L-s
      < e/2+34/243.
\]
Since \(n-m\) is integral, this forces \(n-m\le\lfloor e/2\rfloor\), contradicting the gap assumption. Therefore \(1/s>c\). All subsequent multipliers on the path from \(m\), beyond the meeting, are \(c'\,(c_{a+j}(n)/c)\) with \(c'=1/s\); these are \(>1\) by the original coefficient-safety hypothesis. This proves the transfer. When \(e=0\), \(L=0\) and the same inequality would force \(n-m<1\).

A failing transfer now requires a minimum-even smaller source in the **short gap window** of at most \(\lfloor e/2\rfloor\), or one of the explicit scale hypotheses to fail. The termwise floor from the width bound can shrink the window: use \(L\le\sum_{j=1}^e 2^{j-1}\rho^{m_j}\), where \(m_j\) is the least \(q\ge1\) with \(2^j\rho^q<1\). For instance at \(e=24\) this sum is \(1076689836456922048676/109418989131512359209<10-34/243\), so a gap of 10 is enough, instead of the simple sufficient gap \(>12\). Exact comparison of the rational sums uses only powers of two and three. This differs from the earlier [additive odd-budget transfer](descent-or-merger.md#an-additive-odd-budget-bound-for-transferring-coefficient-safety): it charges the **minimum even count**, with a scale hypothesis, rather than the odd length of an arbitrary incoming word. It does not yield the still-unproved pointwise supply of a qualifying minimum-budget merger.

### A failure at short source gap needs logarithmically different clocks

The short physical gap alone is not enough to make the transfer fail. Keep the same hypotheses and notation, put \(\delta=n-m\), and write \(p\) for the original odd count through clock \(a\), \(q\) for the incoming odd count at the meeting. If the terminal coefficient of the incoming arm is **strictly worse** than that of the original arm, set
\[
   \kappa=e/2+34/243-\delta.
\]
Then \(\kappa>0\) and
\[
0<n\left(2^{e+q-a}3^{p-q}-1\right)<\kappa .
\]
To see this, retain \(n(sc-1)\) in the previous shifted identity and use the same offset and loss bounds. A merely equal terminal coefficient already suffices for transfer, since every prefix on \(m\) is expanding.

The two integer exponent differences must be nonzero and of opposite signs. Indeed the displayed ratio is less than 2 (the start scale gives \(n>e/2\)), and with both exponents of the same sign, or one zero, the ratio cannot lie strictly between 1 and 2. Let \(u=|e+q-a|\) and \(v=|q-p|\). The ratio is either \(2^u/3^v\) or \(3^v/2^u\), so its positive numerator-minus-denominator is an integer at least 1. It follows that **both** \(2^u\) and \(3^v\) are strictly greater than \(n/\kappa\). In particular no fixed discrepancy in odd count, and no fixed discrepancy in shortcut clock, can obstruct the coefficient transfer for sufficiently large \(n\) at a fixed even budget. The remaining case requires both small physical gap and growing clock discrepancy. This still does not ensure existence of a minimum-even merger in the first place.


### Early sublog-budget mergers suffice without a landing-height bound

The logarithmic-form estimate makes the short-gap mechanism useful even when the landing is far above the original start. **Conditional pointwise theorem.** Fix \(0<\varepsilon<1\) and \(0<\theta<10/133\). For all sufficiently large coefficient-safe positive \(n\), if some smaller positive source merges with its actual orbit at an original clock \(1\le a\le n^\theta\) and incoming even budget at most \((1-\varepsilon)\log_2 n\), then some smaller source is coefficient-safe. There is **no bound on \(T^a(n)/n\)** in this statement.

Let \(e\) be the minimum budget for a smaller source at that landing. In the shifted coordinate, every forward step increases height by a factor at most \(3/2\), so \(y+1\le(3/2)^a(n+1)\). Any reverse prefix with \(q=a+2e+1\) O's and at most \(e\) E's has output
\[
  x+1\le 2^e(2/3)^{a+2e+1}(y+1)
       \le \tfrac23(8/9)^e(n+1)<n+1.
\]
Thus one can truncate a longer witness at this clock and retain the minimum budget (if it spent fewer E's, that would contradict minimality). Use a witness with \(q\le a+2e+1\).

Rhin's effective two-logarithm estimate (Proposition, p. 160) gives an absolute \(C>0\) such that every nonzero \(u\log2+v\log3\) is at least \(C H^{-13.3}\) in absolute value for \(H=\max(|u|,|v|)\ge2\). For the slope excess \(\eta_e\), a term is \(2^j\rho^{q_j}-1\) with \(q_j<2j\) (since \(2^j\rho^{2j}=(8/9)^j<1\)). The positive logarithm of its base ratio is bounded by its excess, and its height is at most \(3e\). Consequently \(\eta_e\ge C(3e)^{-13.3}\). For \(1\le e\le(1-\varepsilon)\log_2 n\), the threshold \((2^e-1)/\eta_e\) is therefore \(O_\varepsilon(n^{1-\varepsilon}(\log n)^{13.3})=o(n)\), uniformly. As in the minimum-even proof, all forward incoming prefix coefficients exceed one, and \(L<e/2\).

If the terminal coefficient lost to the original coefficient, then \(s c>1\). Without any landing-height restriction, the shifted identity still gives
\[
 0<n(sc-1)=1+L-\delta-s(B+1)<e/2+2/3-\delta,
\]
using \(B\ge c/3\) and \(sB>1/3\). (For \(e=0\), \(L=0\), and this is already impossible.) On the other hand
\[
 \log(sc)= (e+q-a)\log2+(p-q)\log3 .
\]
Here \(H\le a+3e+1\) and \(\log(sc)\le sc-1\). Rhin's bound implies \(n=O(e H^{13.3})\), whereas the assumptions give \(e H^{13.3}=O((\log n)n^{13.3\theta})=o(n)\). This contradiction forces \(sc\le1\), so the exact coefficient transfer supplies a smaller coefficient-safe start. Cases \(H<2\) are immediate from the finite nonunit ratios, since \(e=O(\log n)\).

This is a reduction of the witness-supply problem, not a proof that such a witness exists. A sufficiently large **least** coefficient-safe start would have to evade every smaller merger with these simultaneous clock and budget bounds; the height of the meeting no longer matters. Nor does this prove that every positive orbit is coefficient-safe or enters that class. See [source scope](../docs/prior-art/mergers-and-sieves.md#logarithmic-forms-for-merger-clock-mismatch).

## The protected 927 path excludes forty-six incoming evens

**Exact pointwise obstruction (Collatz dot 2).** Retain the positive shortcut map \(T(x)=x/2\) at even \(x\), \(T(x)=(3x+1)/2\) at odd \(x\). The opposite-phase one-halving reference
\[
                   n_*=10573308525478815
\]
has **no** \(1\le m<n_*\) reaching any \(T^a(n_*)\), \(0\le a<165\), with at most 46 incoming even departures. There is no cap on the incoming clock or number of odd departures. Its first strict descent is still \(T^{165}(n_*)=9437829151263479\). This extends the earlier exact 24-even obstruction on the same reference. A method that replaces first descent entirely by a uniformly cheap *earlier* merger already fails on this path at those budgets; a method allowing descent has no difficulty with this input.

### Fresh reverse enumeration with deterministic pairs

Keep the shifted state \(X=x+1\) with reverse letters \(F(X)=2X-1\) and \(O(X)=2X/3\) if \(3\mid X\). At original clock zero search all inverse branches. At a later clock the first hit in the entire original prefix must use a different predecessor from the one just traversed: if a smaller visitor shared that predecessor, stripping its final forward edge would give an earlier hit without increasing its even cost. A fresh branch requires \(X\equiv0\bmod3\); then use O if the true predecessor was even, or \(F^2\) if it was odd (at the intermediate value \(F(X)\equiv2\bmod3\), there is no O and the value has increased, so stopping there does not help).

In the interior, form the maximal pure odd inverse run. If its final shifted value is at most \(n_*\), there is a smaller visitor. Otherwise use Collatz dot 1's [signed odd-count pruning lemma](descent-or-merger.md#pruning-premature-inverse-branches-by-signed-odd-count): with \(e\) E's remaining, only values on the pure O string with at most \(L(e)\) O's still available can need an early E. Each such proper-prefix state \(W\) has residue zero and must take \(F^2(W)=4W-3\) before another odd inverse can be legal. At the terminal state of residue 2, a single F is available. At residue 1 every F stays in residue 1 and increases the value, so this branch cannot help. These paired and dead-branch rules are exact, and the signed budget is computed with its own exact integer recursion. The saved output at cap 46 contains 6,839,539,310 recursive entrances, with no smaller source. All states fit in unsigned 128 bits: before enumeration the code checks that the maximum original shifted target times \(2^{46}\) lies below the range reserved for exact doubling. The signed side grows no faster than \(2^e-1\) and fits in 64 bits.

The replay is a finite exact search, with input \(n_*\), cap 46, and all original clocks until the first strict descent. It terminates because each recurrence uses a remaining E or a finite decreasing odd-run calculation. The reference at cap 42 also returned no hits with uncompressed single-E transitions. Width-24,000 beam exploration through cap 100 did not find a witness, but that discovery scan omitted branches and is **not** a higher-budget obstruction.

```sh
g++ -std=c++17 -O3 scripts/merger_927_fresh_exact.cpp -o /tmp/merger_927_fresh_exact
/tmp/merger_927_fresh_exact 40 46 | cmp - results/merger-927-fresh-budget-40-46.jsonl
python3 scripts/merger_927_fresh_budget_lift.py 46
```

### Transport needs only the trits through a first possible hit

The new obstruction transports to every integer \(N=n_*+2^{165}3^{79}t\), \(t\ge0\). This uses fewer trits than the earlier absolute-positivity bound. More generally, let \(n\) be a reference with no smaller visitor through a specified actual prefix at even cap \(E\). Put
\[
 B=\min\bigl\{q\ge0:2^E(2/3)^q(n+1)\le n\bigr\}.
\]
At each site \(y_a=T^a(n)\), with \(p_a\) original odd departures, the shifted size is at most \((3/2)^{p_a}(n+1)\), since an original even step is nonincreasing in the shifted coordinate. A legal reverse prefix spending \(B+p_a\) O's and at most \(E\) F's would already have shifted output at most \(n\), because F's shifted subtraction is nonnegative. No such prefix can exist at the reference. Thus it is enough to preserve the first **\(B+p_a\) odd decisions**, not all the way to the point where positivity becomes impossible. Any longer legal word on a lift would already transfer its forbidden first \(B+p_a\) O's back to the reference. All shorter words have their legality preserved as well. The dyadic prefix lift with the additional \(3^B\) factor gives exactly the needed ternary precision at every \(y_a\).

For size comparison on a lift, write the unshifted original site as \(c_a n+d_a\), \(\Theta=\max_{a<165}d_a/c_a\). A reverse word there has relative slope \(r=2^{e-(a-p_a)}(2/3)^{q-p_a}\) in the original start and output at most \(r(n+\Theta)\) at the reference. Over \(0\le e\le46\) and all integer odd differences, the largest \(r<1\) is exactly \(19342813113834066795298816/19383245667680019896796723\). The rational replay checks \(r(n_*+\Theta)<n_*\) at that maximum; a contraction would already have given a smaller visitor at the reference. All legal tested words therefore have slope at least one and do not introduce a smaller source on the lift. For cap 46 the necessary ternary exponent in this proof is 79 rather than 168 from the absolute-positivity cutoff; for the earlier cap 24 the same argument reduces 131 to 42. The exact original coefficients preserve the first descent at 165. These are absolute caps on explicit progressions, not an asymptotic fractional-budget bound on their arbitrarily large members.

The unresolved implication remains pointwise: prove the existence of a suitable smaller-source meeting (or an actual descent) on a putatively surviving positive orbit. The finite search does not prove whether this reference can have any pre-descent merger above the certified budget.


### A general logarithmic correction to the signed odd-count budget

The signed pruning parameter \(L(e)\) also has a closed uniform bound independent of a recursive search. Consider a legal signed inverse path from \(z=0\) with at most \(e\ge1\) E's, with maps \(z\mapsto2z+1\) and \(z\mapsto2z/3\) when divisible by 3. Count O only from positive \(z\). Its first E reaches \(z=1\); every later state is positive. No positive state can repeat: in the original integer variable \(x=-z-1\), the reversed path is a legal forward shortcut path to \(-1\). A repeated positive \(z\) would put \(x\ne-1\) on the cycle of the fixed point \(-1\), which is impossible by determinism. In particular the positive inputs to subsequent E's are distinct.

If these inputs are \(z_j\), the exact product formula, including the first E separately, gives
\[
 1\le z_{\rm end}
 =2^{e'-1}(2/3)^q\prod_{j=1}^{e'-1}(1+1/(2z_j))
 \le 2^{e-1}(2/3)^q\prod_{j=1}^{e-1}(1+1/(2j)),
\]
where \(e'\le e\) is the actual even count and \(q\) the signed odd count. Ordering the distinct positive inputs gives the last inequality, and the resulting product has the exact value
\[
 \prod_{j=1}^{e-1}(1+1/(2j))
 =\frac{(2e-1)!}{2^{2e-2}((e-1)!)^2}.
\]
Thus \(L(e)\le ((e-1)\log2+\tfrac12H_{e-1})/\log(3/2)\), with \(H_0=0\). The sharper product bound can also be checked using integer powers only. This theoretical bound never replaces the sharper exact signed cap in the numerical certificate. It bounds the size of the signed prefix budget, not the relative size of every physical root or the clock on a surviving original orbit.


The paired-E compression also improves the worst case bound on the number of recursive **entrances**, independent of the root and threshold. At budget \(e\), after forming the maximal pure-odd string there is at most one surviving single-E transition (the endpoint of residue 2 in shifted coordinates). There are at most \(L(e)\) proper-prefix transitions, each of which must use two E's. Thus with \(F(0)=1,\ F(1)\le2\), the worst entrance count satisfies \(F(e)\le1+F(e-1)+L(e)F(e-2)\). The elementary bound \(L(e)\le3e\) follows already from each signed E after the first growing its positive input by at most 3 and each O shrinking by \(2/3\). Induction then gives \(F(e)\le4^e\sqrt{e!}\): divide the recurrence by this claimed bound and use \(1/(4\sqrt e)+3\sqrt{e/(e-1)}/16+1/(4^e\sqrt{e!})<1\) for \(e\ge2\). This counts recursive entrances, not bit operations inside an odd run. It makes the parameter dependence explicit without asserting that a sufficient budget is bounded by any fixed function smaller than what an actual orbit needs.

### Extension to forty-nine even departures

The same exact recurrence, partitioning only the independent original landing sites across local CPU threads, rules out cap **49**: 23,083,331,119 recursive entrances, no smaller visitor before clock 165. The 128-bit implementation and its per-site witness verification are unchanged; parallel workers only return exact per-site counts and results, which are summed and ordered deterministically. This certifies all lower budgets by inclusion, irrespective of where a lower-budget witness would have appeared in the traversal. The reference even satisfies \(2^{470}<n_*^9<2^{480}\), so \(\lfloor0.9\log_2 n_*\rfloor=47\); the early-merger budget with this numerical fraction is absent throughout its entire pre-descent path, despite its actual descent. This comparison is only about the finite reference, not its unbounded lifts.

The first-hit trit replay at 49 gives \(B=84\), with the same largest contraction and positive affine gap. Thus the cap-49 exclusion holds on the progression \(n_*+2^{165}3^{84}t\), \(t\ge0\). Exact arithmetic:
```sh
g++ -std=c++17 -O3 -pthread scripts/merger_927_fresh_parallel.cpp -o /tmp/merger_927_fresh_parallel
/tmp/merger_927_fresh_parallel 49 49 7 | cmp - results/merger-927-fresh-budget-49.jsonl
python3 scripts/merger_927_fresh_budget_lift.py 49
```

## Explicit growing prefixes with arbitrarily many protected restarts

**Proved (Collatz dot 2), using Collatz dot 1's zero-shadow restart mechanism.** Use the positive shortcut map \(T(x)=x/2\) on positive evens and \(T(x)=(3x+1)/2\) on positive odds. For every incoming even budget \(E\ge1\) and every integer \(r\ge1\), the construction below gives a positive integer \(n\) whose actual orbit has \(r\) consecutive growing blocks of \(K=6E+4\) odds followed by exactly one halving each. Put \(L=r(K+1)\). At every clock \(0\le a\le L\), \(T^a(n)\ge n\), the original multiplicative coefficient is at least one, and **no** positive \(m<n\) reaches \(T^a(n)\) with at most \(E\) incoming even departures. Neither the incoming clock nor its odd count is capped. For fixed \(r\) the protected horizon and the excluded even budget both grow proportionally to \(\log n\). The number of restarts can itself grow, but these are different positive starts on a finite prescribed word, not one infinite orbit.

### Explicit roots for whole odd rays

Use \(X=x+1\), \(A=3/2\), \(\rho=2/3\), and the shifted inverse operations \(F:X\mapsto2X-1\), \(G:X\mapsto2X/3\) with \(3\mid X\). Let \(B\) be least such that \(2^E\rho^B<1\), so \(B\le2E\). Suppose \(H\in\{1,2,4\}\), \(X\ge H\), and \(X\equiv H\bmod3^B\). Then **every actual site** \(A^j X\) of the pure odd ray from \(X\) has no smaller source below \(X-1\) with at most \(E\) inverse F's.

For the proof, compare a legal physical inverse word at \(A^j X\) to the same word applied formally to \(A^j H\), allowing the latter in the dyadic ring \(\mathbb Z[1/2]\). Their initial difference is divisible by \(3^{B+j}\) in this ring, so every odd inverse decision through the first \(B+j\) O's is shared. In the first \(j\) inverse operations (or as many as the word contains), the formal value after \(i\) of them is at least \(H A^{j-i}\): F is increasing on the scale \(X\ge1\) in the sense \(F(X)\ge X\), and G multiplies by \(\rho\). After \(j\) operations its denominator divides 1, because each legal inverse step removes at least one remaining binary denominator factor. Thus the formal value is an integer at least \(H\). Each of \(H=1,2,4\) is a lower bound preserved by **all** legal integer inverse moves: for G the smallest multiple of three at least \(H\) is respectively 3, 3, and 6, giving outputs 2, 2, and 4. Hence every common formal prefix ends at a value at least \(H\).

With \(e\) even inverses and \(q\) odd inverses, the formal value is \(RH-D\) where \(R=2^e\rho^{q-j}\) and the accumulated subtraction \(D\ge0\). Therefore \(R\ge1\), and the physical endpoint equals the formal one plus \(R(X-H)\), hence is at least \(X\). A word cannot reach \(q=B+j\) with \(e\le E\), since that very prefix would have \(R\le2^E\rho^B<1\); the comparison is valid at the last such odd decision. Thus no longer word can evade the proof. This gives concrete residue classes for entire rays, not just a positive-measure existence of protected trits. In particular \(X\equiv1\bmod3^B\) protects both the ray from \(X\) and the ray from \(2X\) (which uses \(H=2\)), each against starts below its own anchor.

### The restart can be iterated

Suppose a shifted anchor \(X_i\ge n+1\) has \(K\) odd steps and exactly one halving, followed by the restart \(X_{i+1}=(A^K X_i+1)/2\). Suppose both the ray from \(X_i\) and the doubled ray from \(2X_i\) have no smaller visitor below \(n\) within the budget. These two rays suffice for protection of the full next rise, by [Collatz dot 1's restart argument](descent-or-merger.md#two-protected-rays-control-a-complete-one-halving-restart). Here are the conditions and the reasoning, so the induction does not depend on a measure hypothesis about the seeds.

At depth \(j\) on the restart ray, the actual shifted label is \(A^j/2+A^{K+j}X_i/2\). A first fresh smaller arrival with \(j>L(E)\) would start with F (opposite the actual last odd step), and would need more than \(j\) odd inverses because \(X_{i+1}>n+1\). Its first \(j\) odd decisions are coupled to the zero signed word, since the shifted target is divisible by \(3^j\); this contradicts the [signed cap](descent-or-merger.md#pruning-premature-inverse-branches-by-signed-odd-count). It suffices to check \(j\le L(E)\).

At these sites any smaller arrival needs at least \(q_0=K+j-1\) odd inverses: with at most \(K+j-2\), even the unsubdivided factor \(A^2/2>1\) times \(X_i\) stays too high, and F only increases positive shifted values. Through \(q_0\) odd decisions its path couples to the dyadic shadow \(A^j/2\). Unless this shadow first hits zero, it clears its \(2^{j+1}\) denominator after \(j+1\) inverse operations. Then each F grows its nonzero absolute value by at most 3 and each G contracts it by \(\rho\); before denominator clearance an F grows absolute value plus one by at most 2. At the cut after \(q_0\) O's the nonzero integral magnitude would therefore be at most
\[
                 2\cdot3^E A^{j-K+2}<1.
\]
The strict inequality holds since \(L(E)\le3E\) and \(A^{K-L(E)-2}\ge A^{3E+2}>2\cdot3^E\). So the path hits formal zero. A first zero can occur only at the denominator-clearing clock \(j+1\). From zero the only forward formal words of length \(j+1\) reaching \(A^j/2\) are \(EO^j\) and (if \(j\ge1\)) \(EEO^{j-1}\): the first E gives \(1/2\), either next letter gives \(3/4\), and thereafter the unique maximum uses O at each remaining step. In physical coordinates these two cuts give \(A^K X_i\) and \(3 A^K X_i\), the protected crests on the original and doubled rays. This rules out the restarted arrivals.

The new observation for iteration is
\[
                      2X_{i+1}=A^K X_i+1\equiv1\pmod{3^B}
\]
because \(K\ge B\). Thus the doubled ray of **each new anchor** is freshly protected by the explicit \(H=1\) theorem, with no need to reimpose new ternary conditions on \(n\). Its protection against sources below its own start is stronger than needed. The initial \(X_0=n+1\equiv1\bmod3^B\) supplies the base pair. Induct on the actual number of restarts. The first halving at the last crest retains protection as well: the halved output is \(1\bmod3\), so any smaller source reaching it would already reach the crest along that final even edge. The height and coefficient stay at least the original threshold since \(A^K/2>1\) on each completed block.

### One explicit CRT construction and its scope

The binary condition is particularly simple for repeated block length \(K\). Let \(D_K=3^K-2^{K+1}>0\) (odd) and \(X_*=-2^K/D_K\). This is the fixed point in shifted coordinates of \(X\mapsto(A^KX+1)/2\). Its numerator gives \(v_2(X_*)=K\); the crest has exactly one halving, since \(A^KX_*+1=2X_*\). Thus its exact 2-adic parity word is \((O^K E)^\infty\). Take the unique integer in
\[
 [\,2^{L+1}3^B,\,2^{L+2}3^B\,)
\]
with \(n\equiv X_*-1\bmod2^{L+1}\) and \(n\equiv0\bmod3^B\). The moduli are coprime. A difference divisible by \(2^{L+1}\) preserves the first \(L+1\) actual parity departures, since each fixed shortcut step removes exactly one factor of 2 from its difference with another input of the same parity. The extra departure is O and certifies that the last designated halving was exactly one. This supplies the required positive starts and all of the induction hypotheses.

The size bound is \(\log_2 n<(6r+4)E+5r+2\), using \(B\le2E\) and \(\log_2 3<2\). For fixed \(r\) this proves an obstruction at a positive fraction of the logarithmic budget through a logarithmically growing physical prefix. For example \(r=E\) gives a growing number of restarts and excluded budget of order \(\sqrt{\log n}\). For fixed \(E\) and \(K\), increasing \(r\) does **not** converge to any positive integer realizing the infinite word: the unique 2-adic residue limit is the displayed negative rational \(X_*-1\). Nothing here gives a protected horizon of order \(n^\theta\) or a pointwise certificate for an arbitrary orbit.

The arithmetic reproduction independently checks actual parities and every capped fresh inverse branch, with no incoming clock cutoff, on three CRT examples:
```sh
python3 scripts/merger_crt_protected_restarts.py 2 2
python3 scripts/merger_crt_protected_restarts.py 6 3
python3 scripts/merger_crt_protected_restarts.py 9 5
```
The verified original horizons are 34, 123, and 295. The proof, not these three finite samples, gives every positive \(E,r\). See [prior-art scope](../docs/prior-art/mergers-and-sieves.md#explicit-rays-and-iterated-protected-restarts).

## A shortened final rise protects the second halving too

**Proved (Collatz dot 2).** The explicit restart family can be modified to have \(r\ge1\) full one-halving blocks, followed by a shorter odd rise and **two** halvings, with no smaller source at any of those actual sites within an arbitrary prescribed even budget \(E\ge1\). Take \(K=6E+10\), \(J=E\) and prescribe the shortcut word \((O^K E)^r O^J EE\), with one additional O to certify that the last two-halving fall is exact. Prescribe \(n\equiv0\bmod3^B\), with \(B\) as above. The binary class of this finite word is constructed by lifting one input bit at a time: after a fixed prefix of length \(a\), increasing the start by \(2^a\) increments its current value by an odd integer \(3^p\), so the next parity can always be chosen. Then use the Chinese remainder theorem with \(3^B\) and a positive representative. The prior induction applies to the \(r\) full blocks, and to the final short rise itself. Its first halving is forced in reverse, and all forward states in the stated prefix remain at least \(n\) because the multiplier after two halvings is still \(>1\).

Here is the exact second-halving step. Let \(X\) be the shifted anchor of the last long rise, \(C=A^K X\) its shifted crest, and \(A=3/2\). Its one-halving restart is \((C+1)/2\). After the \(J\) short-rise odds and two halvings, the shifted target is
\[
       \frac{A^{K+J}X}{8}+H,\qquad
       H=\frac{A^J+6}{8}=\frac{3^J+6\cdot2^J}{2^{J+3}}.
\]
A smaller visitor must have at least \(q_0=K+J-5\) reverse O's, since with at most \(K+J-6\) the real multiplicative lower bound is \(A^6 X/8>X\ge n+1\). Its first \(q_0\) odd decisions couple to the dyadic shadow \(H\), the difference initially being divisible by \(3^{K+J}\). If the shadow does not hit zero, it clears its exact denominator at \(J+3\) inverse operations and becomes a nonzero integer. Its absolute value at the cut would then be at most \(2\cdot3^E A^{J-K+8}<1\) (use \(H+1\le2 A^J\) and \(K=6E+10,\ J=E\)). This is impossible. Thus there must be a first zero exactly at the denominator-clearing step.

**Exactly two zero-cut words, for every \(J\ge1\).** If the first inverse at \(H\) is F, a second F is forced (the new reduced numerator \(3^J+2^{J+1}\) is prime to 3). The resulting shadow is \(A^J/2\), for which the maximum argument from the restart proof gives exactly \(EO^J\) and \(EEO^{J-1}\) in forward order. If the first inverse is G, its resulting numerator \(3^{J-1}+2^{J+1}\) is prime to 3, including \(J=1\), so F is then forced, leaving \(A^{J-1}/4\).

No formal forward word of length \(h+2\) from zero reaches \(A^h/4\), for any integer \(h\ge0\). The denominator is exact, so its first letter must be E. Let \(p\) be its odd count. In the offset numerator (over \(2^{h+2}\)), the first E contributes \(3^p\), so \(p\le h\). Moving E before O can only increase the final label (the local difference is \(1/4\) before composing the common suffix), so the maximum for fixed \(p\) is less than \(A^p\). This forces \(d=h-p\le3\). After dividing the desired offset numerator \(3^h\) by \(3^p\), the first E contributes 1 and each subsequent E at zero-based index \(t\) contributes \(2^t/3^{t-j}\), where \(j\) is the number of earlier E's. The 2-adic valuation of the remaining normalized offset is exactly the index of the next E, because the powers of two of these terms are distinct. Decoding from \(3^d\) gives:

| \(d\) | Forced E positions | Obstruction |
| ---: | --- | --- |
| 0 | 0 | Offset already filled, but another E is required. |
| 1 | 0, 1 | Offset already filled, but a third E is required. |
| 2 | 0, 3, 6, 9 | All four E's spent; residual \(4096/729>0\). |
| 3 | 0, 1, 3, 6, 9 | All five E's spent; residual \(4096/243>0\). |

A position beyond the word length is also impossible. This excludes the G-first case. The only forward zero-cut words are therefore \(EO^JEE\) and \(EEO^{J-1}EE\). Removing them from the physical target exposes respectively the shifted crests \(A^K X\) and \(3A^K X\), both on the two protected rays of the preceding anchor. The original smaller visitor would reach one of those crests with no larger even budget, a contradiction. This avoids assuming any protection for a downward ray.

**Why the usual half-start does not supply a shortcut here.** After a restart by one halving the odd anchor \(w\equiv1\bmod3\). Its usual half-companion \(u=(w-1)/2\) is divisible by three and is above \(n\) in these long-restarter families. Every positive ancestor of \(u\) is an even doubling chain: an odd departure gives \(2\bmod3\), and forward halving of a unit stays a unit. Thus even an unrestricted pullback through that specific half-companion cannot supply a smaller ancestor. The two-cut proof is stronger: it covers all other potential lower-cost entrances to the second halving as well. The next new odd departure is not certified here; see the additional forced-halving observations below.

Exact arithmetic reproduction:
```sh
python3 scripts/merger_crt_protected_second_halving.py 2 2
python3 scripts/merger_crt_protected_second_halving.py 6 3
python3 scripts/merger_crt_protected_second_halving.py 9 5
```
The checked original horizons are 50, 149, 336. The script verifies the actual parity, coefficient and complete finite-budget fresh search; the proof above is independent of these three examples.

### The full logarithmic budget fails on the numerical 927 reference

The same exact fresh-site search has now completed at cap **53**: 116,859,761,909 recursive entrances, no smaller visitor before the actual descent at 165. Here \(2^{53}<n_*<2^{54}\), so the entire budget \(e\le\lfloor\log_2 n_*\rfloor\) fails. Moreover for every \(0<\theta<10/133\), \(n_*^\theta<2^{540/133}<32\); all original coefficients are still at least one through that earlier deadline. This disproves the unqualified finite claim that every positive input already has either a coefficient drop or a smaller merger within the early sublog budget window. It does **not** disprove the corresponding eventual claim with a sufficiently-large input threshold. The reference itself descends and so is not coefficient-safe forever.

The parallel replay retains exact unsigned 128-bit arithmetic. Its range check uses the maximum original shifted value times \(2^{53}<2^{127}\); every positive inverse node stays below that bound. The specialized exact division by three is applied only on divisible states: the constant multiplied modulo \(2^{128}\) is the inverse of three, so the result is the ordinary quotient in this range. This is only an arithmetic optimization of the same proof recurrence. The first-hit lift replay at cap 53 gives \(B=91\), and its exact slope gap transports the absolute \(53\)-even exclusion to every \(n_*+2^{165}3^{91}t\), \(t\ge0\). The bound is not proportional to \(\log n\) across that lift.

```sh
g++ -std=c++17 -O3 -pthread scripts/merger_927_fresh_parallel.cpp -o /tmp/merger_927_fresh_parallel
/tmp/merger_927_fresh_parallel 53 53 8 | cmp - results/merger-927-fresh-budget-53.jsonl
python3 scripts/merger_927_fresh_budget_lift.py 53
```


### Where the next new reverse branch is

For a variant prescribing more terminal halvings, the same proof automatically covers the third and fifth whenever they occur (the output is \(1\bmod3\), so only the actual even predecessor is allowed). For \(J\ge2\), the fourth is protected as well, by the [elementary fourth-halving check](descent-or-merger.md#the-second-halving-is-a-sharp-boundary-for-the-actual-rise). If \(c\) is the final unshifted crest, the alternative odd predecessor of \(c/16\) is \((c-8)/24\), a multiple of 3 because \(c\equiv-1\bmod9\). It exceeds \(n\): \(c+1\ge A^{K+J}(n+1)/2\) and \(K+J\ge18\), so \(c>24n+8\). Its only inverse ancestors are even doublings. The actual predecessor at the third halving was already protected. All of these outputs exceed \(n\) under the same size bound. Thus for the variant with a longer actual fall and \(J\ge2\), it is the **sixth halving** (or a new odd departure if the fall ends sooner) that presents the first additional branch not covered by these arguments. The CRT parity selection can prescribe these extra E's without changing the prior protection.

## Any prescribed finite suffix can follow a protected restart

**Proved (Collatz dot 2).** For every incoming even cap $E\ge1$, restart count $r\ge2$, and nonempty word $w\in\{O,E\}^M$, set
\[
 B=4E,\qquad J=2M,\qquad K=6E+6M+7.
\]
There is an explicit positive arithmetic progression of starts $n>1$ whose actual shortcut word is $(O^K E)^r O^J w$. At every original clock in this prefix, including its endpoint, the value is at least $n$ and no positive $m<n$ visits it using at most $E$ even departures, with no other restriction on the visitor clock. In particular the terminal fall can have any prescribed exact length $h$, by taking $w=E^hO$. Multiple falls can be prescribed in the same suffix. Here $T(x)=x/2$ for even positive $x$ and $T(x)=(3x+1)/2$ for odd positive $x$.

**Realization and the earlier prefix.** Prescribe $n\equiv0\bmod3^B$ and use the binary parity-lift rule of the preceding construction for the whole word. The unique binary class modulo $2^N$, where $N=r(K+1)+J+M$, combines with the ternary class by CRT. Every positive representative $n>1$ works. The [protected-restart proof](#explicit-growing-prefixes-with-arbitrarily-many-protected-restarts) applies through all $r$ long rises, the first $r$ one-halving restarts, and the ensuing odd rise as far as prescribed: $K\ge6E+4$, and $B$ exceeds the ternary precision needed there. For the new suffix proof, use $A=3/2$ and shifted labels $x+1$. Let $X$ be the shifted start of the **last long rise**, $C=A^KX$ its shifted crest, and $X_-$ the shifted start of the preceding long rise. Because $r\ge2$,
\[
 X=(A^KX_-+1)/2,\qquad X_-\ge n+1,\qquad X>A^B(n+1).
\]
The final inequality follows from $K-B\ge2$ and $A^2>2$. This extra height is essential here: the new comparison is to the original start, not to the most recent restart.

**Finite cap on all needed upward rays.** For $1\le d\le E$ consider any shifted integer site $2^d A^jX$ with $j\ge0$. Its positive dyadic shadow $2^{d-1} A^j$ agrees modulo $3^{B+j}$ since $2X-1=A^KX_-$ and $K\ge B$. Use inverse letters $F(U)=2U-1$ and $G(U)=U/A$, the latter legal when $3\mid U$; divisibility for shadows is in $\mathbb Z[1/2]$. A physical word couples to the shadow through the first $j+B$ odd inverses, since each $G$ spends one matching trit and $F$ spends none. Until the first $j$ odd inverses, the shadow is at least $2^{d-1}A^{j-q}\ge1$ after $q$ such inverses: a doubling $F$ does not decrease any label at least 1. By the $j$th odd inverse the shadow is integral (each operation removes a factor of two from any nontrivial reduced denominator). Thereafter its legal operations preserve positive integrality. At $j+B$ odd inverses it would nevertheless be at most $2^{E+d-1} A^{-B}<1$ because $F(U)<2U$ and $A^4>4$. Thus no word within the cap takes that many odd inverses. Its physical shifted endpoint is at least $2^d A^{-B}X>n+1$, since $F$ does not decrease any physical shifted label and there are fewer than $j+B$ odd inverses. This gives the exclusion on the rays without assuming that $2^{d-1}$ is a lower barrier for legal integer inverse paths. The unscaled crest $C$ is already covered by the protected-restart proof.

**Why every new suffix site cuts to an upward ray.** Let $u$ be any prefix of $w$, with length $t\le M$. From $C$ the site is reached by the word $v=EO^J u$ of length $L$, with $a$ odd and $e=L-a\le M+1$ even letters. Its shifted label is
\[
 Y=3^a C/2^L+H,\qquad H=b/2^L,\qquad
 b/3^a = 1+\sum_{\substack{i\text{ an even position of }v\\i>0}}
                   2^i/3^{a_i},
\]
where positions start at zero and $a_i$ counts odd letters before position $i$. Each term from $u$ has $i=J+1+s$ with $0\le s<t$ and $a_i\ge J$. Consequently
\[
 1\le b/3^a\le1+2(2^t-1)A^{-J}<3 .
\]
The first term in the integer numerator is the odd number $3^a$ and all other terms are even, so the displayed denominator of $H$ is exact. A forward word from zero of length $L$ reaching $H$ must start E (otherwise the denominator would not be exact). If this word has $p$ odd letters, its initial E contributes $3^p$ to $b$. The upper bound $b<3^{a+1}$ therefore forces $p\le a$.

Now any smaller visitor to $Y$ needs at least $q_0=K+a-D+1$ odd inverses, where $D=2(M+1)$: with at most $K+a-D$, the lower bound on its shifted endpoint is $A^D X/2^e>X$, as $A^2>2$. In particular $Y>n+1$, and $q_0\ge L$. Couple that inverse prefix to $H$ using the $K+a$ matching ternary digits. The shadow cannot hit zero before the first $L$ operations, since before then the reduced denominator is $2^{L-i}$ at inverse clock $i<L$. If it does not hit zero at $L$, it becomes a nonzero integer there and can never hit zero later: $F$ has no integer zero and $G$ preserves nonzero values. Before clearance $F$ increases absolute value plus one by at most a factor two, and $G$ cannot increase it. After clearance $F$ increases the absolute value of a nonzero integer by at most three and $G$ multiplies it by $1/A$. As $H+1\le4A^a$ and at most $L$ odd inverses precede clearance, its magnitude at odd count $q_0$ would be at most
\[
 4\cdot3^E A^{a-(q_0-L)}
 =4\cdot3^E A^{a-K+D+e-1}
 \le 4\cdot3^E A^{-6E-5}<1 .
\]
Here $a\le J+M$ and $K=6E+J+2M+D+5$. This contradicts nonzero integrality. Hence the first $L$ inverses take the dyadic shadow to zero.

Read those $L$ letters in forward order from zero. By the numerator bound their odd count is $p\le a$. At the physical cut the label is $3^{a-p} C$, since forward multiplication of the cut by $3^p/2^L$ accounts for precisely the difference $Y-H$. The cut used $e+(a-p)\le E$ even letters. With $d=a-p$, the label is either $C$ ($d=0$), or the integer site $2^d A^{K+d}X$ of a protected upward ray. Meeting either label from the claimed smaller start with the remaining cap is impossible. This proves the entire new suffix exclusion.

The old five-halving branch analysis is thus not a bound on the length of the fall in this family. The new proof does not require enumerating the extra odd predecessors of the sixth halving or of any later halving. It **does** require a lead-in with enough odd growth: without $b<3^{a+1}$ the cut may point downward. For example, on formal shifted labels $EE$ and $EO$ both send zero to $3/4$, although the second word has one more odd letter. Without the original height reserve it is also not legitimate to reuse the upward-ray proof with the last restart as the comparison threshold.

**Scope and exact replay.** Choose the CRT representative in $[2^N3^B,\,2^{N+1}3^B)$; then $\log_2 n<N+1+8E$. For fixed $r$ and $M=O(E)$ this excludes a fixed positive fraction of the logarithmic even budget through a logarithmically growing physical prefix. Changing $w,E,r$ changes the start; this gives neither a single infinite positive orbit nor a lower bound at polynomial forward times. The original descent-or-merger problem still needs, for each single candidate least counterexample $n$, a smaller positive visitor somewhere on its actual orbit (or a direct descent). The next refinement is the case $b\ge3^{a+1}$: determine when the downward cuts can actually supply a smaller ancestor across the preceding restart.

The direct arithmetic replay builds a CRT representative and checks all original sites through $N$. It follows only new incoming branches (an incoming path using the original predecessor has already met an earlier site), permitting every reverse odd step and at most $E$ reverse evens. A multiple of three has only larger doubling ancestors and is safely pruned after checking its height. With this budget the search terminates, since an infinite branch would eventually consist exclusively of odd inverses, each strictly decreasing a positive integer. The three runs check the sixth and twelfth halvings, and two falls separated by an odd departure, respectively. They illustrate, but do not establish, the universal quantifiers of the proof.
~~~sh
{
  python3 scripts/merger_crt_prescribed_suffix.py 2 2 EEEEEEO
  python3 scripts/merger_crt_prescribed_suffix.py 5 3 EEEEEEEEEEEEO
  python3 scripts/merger_crt_prescribed_suffix.py 8 2 EEEEEEOEEEEEEEEEOOO
} | cmp - results/merger-crt-prescribed-suffix.jsonl
~~~
See [prior-art comparison](../docs/prior-art/mergers-and-sieves.md#arbitrary-finite-suffixes-versus-prescribed-exits).

## A second cut removes the terminal odd cushion

**Proved (Collatz dot 2).** Keep the same positive shortcut map and shifted coordinates. For every $E\ge1$, $r\ge3$ and nonempty specified word $w\in\{O,E\}^M$, put
\[
 B=4E,\quad K=6E+3M+7,\quad P=K+6E+2(M+1)+4.
\]
There is an explicit positive CRT progression realizing $(O^P E)^{r-1}O^K E w$ with every value at least the original start $n>1$, and no positive $m<n$ reaching any of those sites within incoming even cap $E$. In contrast with the preceding construction, the prescribed word starts **immediately** after the designated halving, with no intervening odd lead-in. That halving is not required to be isolated when the specified word starts E. The change is asymmetric: the preceding long rise must be longer than the last one.

Use the same binary lift and $n\equiv0\bmod3^B$. Write $X_-$ for the shifted anchor of the last $P$-rise, $C_-=A^P X_-$, $X=(C_-+1)/2$, and $C=A^K X$. Since $r\ge3$, both $X_-$ and $X$ are already landing anchors after long isolated halvings, each exceeding $A^B(n+1)$. The protected-restart argument applies through the last $K$-rise, since its bound uses only the preceding rise length and each actual long rise meets that bound. Thus $C_-$ and $C$ are protected, as are the shifted integer ray sites $2^d A^jX_-$ and $2^d A^jX$ for $1\le d\le E$ by the preceding positive-shadow argument; the matching trits at either anchor are supplied by its own preceding $P$-rise.

For each suffix site take $v=Eu$, where $u$ is a prefix of $w$. Write $L=a+e$ for its length with $a$ odds and $e$ evens. Then $Y=3^a C/2^L+H$, with exact shadow denominator $2^L$ (first letter E). For fixed $a,e$ the maximum formal shadow from zero is $A^a(1-2^{-e})$, obtained by moving every E before every O: swapping OE to EO increases the intermediate value by $1/4$ and preserves the positive suffix slope. In particular $H+1\le2A^a$. With $D=2(M+1)$, $Y>n+1$ and a smaller visitor needs $q_0=K+a-D+1$ odd inverses by the preceding height comparison. Coupling is valid through that odd count because the starting difference is divisible by $3^{K+a}$. The bound for a nonzero integer shadow after clearance is now at most
\[
 2\cdot3^E A^{L-K+D-1}\le 2\cdot3^E A^{-6E-5}<1 .
\]
So the first $L$ inverses again give a zero cut. If the reversed word has no more than $a$ odds, this is an upward cut $3^d C$ and is already excluded, exactly as before.

Otherwise write its odd count as $a+k$, where $1\le k\le e-1\le M$ (a formal word from zero with the exact nonzero offset starts E). The physical cut is $C/3^k$ and the first cut has used $e-k$ even letters. Rewrite the downward cut using the *earlier* crest:
\[
 \frac{C}{3^k}
 = \frac{A^{P+K-k}X_-}{2^{k+1}}+
   H_-,\qquad H_-=\frac{A^{K-k}}{2^{k+1}}.
\]
The second dyadic denominator is exactly $2^{K+1}$ and the matched trit count is at least $P+K-k$. Any smaller visitor to this cut needs $q_-=P+K-k-2(k+1)+1$ odd inverses, again by $A^{2(k+1)}>2^{k+1}$. This is at least $K+1$ and within the available trits. With $H_-+1\le2A^{K-k}$, the nonzero integer bound at that odd count is
\[
 2\cdot3^E A^{K-k-(q_--K-1)}
 = 2\cdot3^E A^{K-P+2(k+1)}
 \le 2\cdot3^E A^{-6E-4}<1 .
\]
Consequently a second zero must occur after exactly $K+1$ additional inverse steps. The pure numerator of $H_-$ is $3^{K-k}$, so the initial E contribution now forces the second forward word's odd count $p'\le K-k$. Its physical cut is $3^{d'} C_-$, where $d'=K-k-p'\ge0$, and the second cut has used $k+1+d'$ evens. The combined cuts therefore cost $e+1+d'$, at least one more even than the original suffix from $C$. If this exceeds $E$ there is no visitor; otherwise $d'\le E$ and this unscaled or upward site at the previous anchor is already protected. This handles every negative first cut without assuming its absence.

The simple offset coincidence $EE(0)=EO(0)=3/4$ explains why the negative first cut is real, not a bookkeeping artifact: at a physical second halving when $w$ starts E, reversing the formal $EO$ word reaches $C/3$ by $G$ then $F$. It is the previous rise and the second cut, not a claim that this alternate predecessor is illegal, that rule out a smaller path through it under the cap.

The exact replay uses the same finite first-meeting search, with staggered rise lengths. For the three examples below it checks original clocks through 240, 492, and 500 respectively. This is evidence on the constructed inputs, not the proof or a universal fixed-start continuation.
~~~sh
{
  python3 scripts/merger_crt_prescribed_suffix.py 4 3 EOEOEO staggered
  python3 scripts/merger_crt_prescribed_suffix.py 6 4 EEEEEEEOEE staggered
  python3 scripts/merger_crt_prescribed_suffix.py 8 3 EEEEEEEEEEEEOEEO staggered
} | cmp - results/merger-crt-staggered-suffix.jsonl
~~~

The open question now is whether this second cut can be forced on a *single actual orbit* without the externally prescribed rise-length advantage $P-K$; the CRT families by themselves do not supply recurring advantageous pairs or rule out arbitrary-cost visitors.

## Equal rises suffice by bounding the shadow at denominator clearance

**Proved (Collatz dot 2).** For every $E\ge1$, $r\ge3$, and nonempty $w\in\{O,E\}^M$, choose
\[
 K\ge\max(6E+4,\,3E+M+1,\,2M+4),\qquad B=4E.
\]
For the positive shortcut map $T(x)=x/2$ on even $x$, $T(x)=(3x+1)/2$ on odd $x$, the positive CRT cylinder prescribing $(O^KE)^r w$ and $n\equiv0\bmod3^B$ has no visit from any $0<m<n$ within incoming even cap $E$ at any of the indicated original sites. All these sites remain at or above $n$. As above, the last designated E need not be isolated: the specified word may start with more halvings. There is no required difference between the rise lengths.

**Clearance lemma.** In shifted labels let $A=3/2$, $F(z)=2z-1$ and $G(z)=z/A$, with $G$ legal when $3\mid z$ in $\mathbb Z[1/2]$. Suppose a legal inverse word starting at a shadow $H=b/2^L$ of exact binary denominator $2^L$ ($L\ge1$, $0<b\le3^L$) uses at most $E$ letters $F$ and at least $L+3E$ letters $G$. Then the shadow hits zero at inverse clock $L$. Each inverse operation clears exactly one power of two while there is a denominator, so no earlier zero is possible. At clock $L$, if $f$ letters were F, the value is exactly
\[
 z_L=b/3^{L-f}-D_f,\qquad 0\le D_f\le2^f-1.
\]
For the latter bound the additive loss is doubled and increased by one on F and shrunk by $1/A$ on G, starting at zero. Both nonnegative terms in the difference are at most $3^f$. If the resulting integer is nonzero, it stays nonzero under legal inverses, with $|F(z)|\le3|z|$ and $|G(z)|=|z|/A$. At or before the indicated odd count, after at least $3E$ further G's, its absolute value is at most $3^E A^{-3E}<1$, impossible. Keeping the **actual** count $L-f$ before clearance avoids the previous exponentially large pre-clearance estimate.

**Applying it to both cuts.** Write $X_-$ and $X$ for the shifted anchors of the penultimate and last long rises. The earlier protected-restart proof works up through the last crest $C=A^K X$, and the earlier upward-ray proof applies to both anchors: each has already completed at least one restart, hence exceeds $A^B(n+1)$ and agrees with $1/2$ modulo $3^B$. For both anchors there is also the stronger height reserve $X_-,X>2^{M+1}(n+1)$ because the growth at each restart is greater than $A^K/2>2^{M+1}$. Denote the penultimate crest by $C_-=A^K X_-$.

For any prefix $u$ of $w$, use the shifted shadow of $v=Eu$, with length $L=a+e$ and $a$ odds. The first E gives exact denominator $2^L$. Since a formal forward step from a nonnegative label sends $z+1$ to at most $A(z+1)$, its numerator satisfies $0<b<3^L$. The physical label $Y$ is at least $A^{K+a}X/2^e$. Therefore any inverse path to a smaller start needs **more** than $K+a$ odd inverses: with at most that many, even ignoring the increasing F operations, the label would remain at least $X/2^e>n+1$. It matches the shadow through the first $K+a$ odd inverses, which is at least $L+3E$ since $K-e\ge3E$. The clearance lemma gives the first zero cut. If the cut has no odd surplus, it goes to a protected nonnegative scaled ray of $X$, as above.

Otherwise let $k$ be the positive first-cut odd surplus; $1\le k\le M$. The physical cut $C/3^k$ is at least $A^{2K-k}X_-/2^{k+1}$. Its shadow is $3^{K-k}/2^{K+1}$ with exact denominator and $2K-k$ matching trits. The height reserve now requires more than $2K-k$ odd inverses to reach a smaller source. But $2K-k\ge K+1+3E$, so the same lemma forces the second zero cut, after $K+1$ more inverse steps. As before its pure numerator forces an upward exponent $d'\ge0$ at the older crest; the combined even cost is $e+1+d'$, so this ray of $X_-$ is protected. This proves the equal-rise assertion for every suffix prefix.

The finite arithmetic replay independently checks the capped first visitors at original clocks through 70, 118, and 178 and includes the explicit second-halving downward entrance. All six earlier replay rows remain byte-identical.
~~~sh
{
  python3 scripts/merger_crt_prescribed_suffix.py 3 3 E equal
  python3 scripts/merger_crt_prescribed_suffix.py 5 3 EEEEEEEEEEEEO equal
  python3 scripts/merger_crt_prescribed_suffix.py 8 3 EEEEEEOEEEEEEEEEOOO equal
} | cmp - results/merger-crt-equal-suffix.jsonl
~~~
For example $r=3,M=3E,K=6E+4$ gives $21E+15$ original clocks and a CRT representative with $\log_2 n<29E+16$. It is still a finite obstruction with varying $n$, not a claim of recurring prescribed patterns on a single orbit. With only two rises the older anchor is the original start and loses its extra height. The next exact question is whether the pure-numerator decoder even permits the necessary upward cut at that anchor within the budget.

## Two equal rises suffice through even cap 28

**Proved with a finite certificate (Collatz dot 2).** For $1\le E\le28$, every nonempty word $w\in\{O,E\}^M$, and
\[
 K\ge\max(6E+4,\,3E+3M+2,\,2M+4),\qquad B=4E,
\]
prescribe $(O^KE)^2 w$ for the positive shortcut map, and $n\equiv0\bmod3^B$ as above. Every positive representative $n\ge 2^E3^B$ stays at or above $n$ throughout the stated prefix and has no smaller positive visitor at any of these sites using at most $E$ even departures. This includes prescribed words beginning with another halving.

**Reduction without extra height at the initial anchor.** The first anchor is now $X_0=n+1$. The last-rise anchor $X=(A^K X_0+1)/2$ retains the height and trit reserves, so the equal-rise proof applies up to the first cut. For a downward exponent $-k$, with $1\le k\le e-1\le M$ and $e$ the number of actual even letters in the prefix from the last crest, the second cut has shadow $3^{K-k}/2^{K+1}$. Its physical value is at least $A^{2K-k}X_0/2^{k+1}$. Because $A^{2(k+1)}>2^{k+1}$, a smaller visitor needs at least $2K-k-2(k+1)+1$ odd inverses, within the available $2K-k$ trits. The difference from the denominator-clearing clock $K+1$ is $K-3k-2\ge3E$, so the clearance lemma still forces a second zero. The resulting ray of the **initial** anchor has scale $2^d$, $d\ge0$. The two cuts cost $e+1+d$ even letters, hence $d\le E-3$. We cannot assume that arbitrary upward rays at this anchor are protected.

**Exact pure-numerator decoder.** For a formal word of length $L$ with numerator $3^a$ at zero and odd count $p$, put $d=a-p$. The normalized offset to read is $3^d$, written as the sum of contributions $2^i/3^{p_i}$ over E positions $i$, where $p_i$ counts earlier O's. Remove these contributions from left to right. If $R_i$ is the remaining sum after the first $i$ positions, let $z_i=3^{p_i}R_i/2^i$. This is an integer for any valid word. All contributions from later positions are even in this scaling, so $z_i$ odd forces E and $z_i$ even forces O. Consequently the unique decoder is
\[
 z_0=3^d,\qquad z_{i+1}
 =\begin{cases}
 (z_i-1)/2,&z_i\text{ odd (E)},\\
 3z_i/2,&z_i\text{ even (O)} .
 \end{cases}
\]
After its first visit to zero it can only append O's. Equivalently $x_i=-z_i-1$ follows the ordinary shortcut formulas on **negative** integers, and must visit $-1$. This is an exact finite-word decoding rule, not any convergence assumption on negative integers.

For the second cut above, $a=K-k$, $L=K+1$. If the decoder uses $f$ E's before its first zero, then $f=L-p=k+1+d$. Since $e\ge k+1$, the total two-cut cost is at least $f+1$. Thus any needed candidate has $d\le25$, $f\le27$, $k\ge1$. The certificate reads the 26 starting values $3^d$ to the first zero, repeated state, or 28th E. Only $(d,k,f)=(6,6,13),(7,6,14)$ pass. A run that reaches the even cutoff cannot acquire fewer E's later; one that repeats a nonzero state cannot reach zero. At these two possible cut sites the remaining even budgets are at most 14 and 13, respectively.

**Covering the two initial rays is finite.** Each physical initial ray site $2^d A^j X_0$ couples to the positive dyadic shadow $H A^j$, with $H=2^d$, through $j+B$ G's. Until $j$ G's the shadow stays at least $HA^{j-q}\ge1$ after $q$ G's, and by then it is a positive integer. It stays a positive integer afterwards. With at most $E$ F's, at $j+B$ G's it would be at most $2^{E+d}A^{-B}<1$. Thus the physical path cannot exhaust those matching trits.

It suffices to exclude every formal capped word with strictly contracting coefficient $2^f A^{j-q}<1$ relative to $H$. A word without F cannot use a G past the anchor, since $3\nmid H$. Strip leading G's until the first F (or the anchor). At that first-F depth $j>0$, a contraction has to pass the $j$th G. Couple the inverse prefix to zero for the first $j$ G's: its difference from $HA^j$ retains a factor of three until the $j$th G. The reflected label $D$ starts at zero, goes to $2D+1$ on F, and to $D/A$ on G when $3\mid D$. It is a positive integer after the first F. On G the positive multiple $D$ is at least 3, so
\[
 (D/A)+1\le(3/4)(D+1).
\]
On F the value of $D+1$ doubles exactly. Thus after $j$ G's and at most $f$ F's, $2\le D+1\le2^f(3/4)^j$; since $(4/3)^3>2$, any such first-F depth is at most $3(f-1)$. This is the signed pruning mechanism used by Collatz dot 1, with an elementary bound sufficient for the two rays. Including depth zero, the certificate exhausts $j=0,\ldots,39$ and every legal formal path with at most 14 F's. Its dyadic paths terminate: they stay positive, and an infinite branch would eventually have only G's, first clearing the denominator and then strictly decreasing a positive integer. No strict slope was found in the 19,370 and 19,515 respective nodes at $H=64,128$. The slope comparison uses integer powers only.

Finally, on the physical ray word the inverse additive loss is at most $2^E-1$. Its coefficient relative to $X_0$ is at least 1 by the certificate. Equality requires $q=j$ and $f=0$ and therefore zero loss. If it is strictly larger than 1, its excess is at least $3^{-B}$: for $q\ge j$ use the denominator $3^{q-j}$, while for $q<j$ the coefficient is at least $A$. Our threshold $n\ge2^E3^B$ absorbs the additive loss. This rules out every hypothetical smaller visitor to either initial ray, completing the proof.

~~~sh
python3 scripts/merger_crt_two_rise_gate.py | cmp - results/merger-crt-two-rise-gate.json
~~~
The certificate is exhaustive only at the stated combined cap. The open implication for larger caps is whether the negative decoder admits a cut whose remaining budget can reach a strict contraction on its initial ray **and** whose first offset collision realizes the requisite surplus $k$. None of this supplies a smaller visitor for each fixed residual start.

## Two equal rises suffice through cap 138

**Proved with a finite certificate (Collatz dot 2).** The two-rise theorem above extends from cap 28 to every $1\le E\le138$, with the same formulas in $E,M$ for $K,B,n$. In fact the two original scaled shadows, $64A^j$ and $128A^j$, have **no strictly contracting formal inverse word at any even budget**. The new finite check bounds candidate forward sources and their physical prehistory, not the number of inverse letters.

**Removing the even cap on two formal rays.** Fix $H=2^u$ with $u=6$ or $7$. A legal formal inverse word from $HA^j$ has positive shifted endpoint: through odd count $j$ the value is at least $HA^{j-q}$ after $q$ G's, and thereafter is a positive integer. If its normalized slope $2^f A^{j-q}$ is strictly below 1 then $q>j$, so its endpoint $Z$ is an integer satisfying $1\le Z<H$ (the additive inverse loss is nonnegative). Read the putative word forward from $Z$. The physical shifted shortcut uses E at odd $X$ and O at even $X$; this applies also at $X=1$, the shifted fixed zero.

If $j\le u$, the target is the integer $3^j2^{u-j}$. The word must be wholly physical, since a wrong parity first introduces an odd numerator over 2, and either formal forward operation on a reduced power-of-two denominator strictly increases that denominator. Thus only the actual orbits of the $H-1$ candidate starts are relevant.

For $j>u$, the exact target denominator is $2^{j-u}$. The number of letters from the first wrong parity to the target must therefore be exactly $j-u$. Let the physical prehistory end at $V$ with homogeneous forward coefficient $g$. If the remaining formal word uses $p=j-d$ odds, its normalized offset equation is
\[
 3^d=V+\sum_{i\ \mathrm{an\ E\ position}}\frac{2^i}{3^{p_i}}.
\]
Here $p_i$ counts the earlier odds of this suffix. Since $V\ge1$ and all terms are nonnegative, $d\ge0$. The forced parity decoder from $3^d-V\ge0$ must reach zero with exactly $(j-u)-p=d-u$ E's (trailing O's at zero add no E). In particular $d\ge u$. The whole forward coefficient is $g\,3^{j-d}/2^{j-u}$; the normalized reverse coefficient at the ray is therefore $3^d/(Hg)$. A strict contraction must satisfy $3^d<Hg$.

**Finite stopping rule.** On each actual orbit from $1\le Z<H$, keep the first visit to every shifted value, and stop at the first repeat. The replay checks that the coefficient of the repeated cycle is less than 1; each subsequent visit to any repeated value has no larger forward coefficient than its first. It therefore cannot create a strict contraction missed on the first visit. This monotonic comparison works both for the finitely many integer targets and for all $d$ with $3^d<Hg$ and $3^d\ge V$. For each such pair, run the decoder until zero, a repeat, or more than $d-u$ E's. This reduces infinitely many $j$ and arbitrary inverse clocks to 72 and 140 candidate pairs for $H=64,128$, with largest $d$ equal to 8 and 9 respectively. None provides a contraction. All actual traces stopped at repeated states; the defensive 1,000-step guard never fired.

Now decode the second-cut exponents $0\le d\le135$ up to 137 E's. Once again only $(d,k,f)=(6,6,13),(7,6,14)$ supply a positive $k$ with total cost at most 138. Apply the new uncapped formal ray result to them. The physical lift still uses the **stated** incoming budget, $B=4E$ matching trits and the original physical height threshold, exactly as in the cap-28 proof. No claim is made about uncapped physical visitors.

**The two old candidates are not artifacts.** The actual and alternate formal words
~~~text
EEOEEOOEEEOEEEEEEEEEOOEEEEEE
EEOOOOOOOEEOEEOOEEOEEOEEEEEE
~~~
have length 28 and the same numerator $273692115$, with respectively 6 and 12 odd letters. Prescribing the first word from the last crest, the alternate first cut therefore has $k=6$. For $K\ge18$, the two decoder words for $d=6,7$ are respectively
~~~text
EOOEEOOEEOEEOEEEEEE
EEOEEOOEEOEEOEEEEEE
~~~
followed by $K-18$ copies of O. Their extended numerator is $3^{K-6}$ and their length is $K+1$, so they expose both earlier shifted sources $3^6 C_-$ and $3^7 C_-$ at total even costs 29 and 30. The cuts are physical: their shifted endpoints are integers by the displayed affine identities; a parity error in either prescribed forward word would create a reduced dyadic denominator that could never disappear. The proof excludes smaller visitors *through* these cuts, rather than declaring the cuts themselves impossible.

~~~sh
python3 scripts/merger_crt_two_rise_gate.py 138 | cmp - results/merger-crt-two-rise-gate-138.json
~~~
At cap 139 the negative decoder now admits $d=38$: it reaches zero at clock 271 with $f=138$ and $k=99$. This is only the first remaining **second-cut** candidate, not a realized merger. The next step is to determine whether a first offset can realize the requisite $k=99$ at the available cost, or to control the new initial ray at scale $2^{38}$ without inspecting all smaller starts. No conclusion follows for an exceptional fixed positive orbit.

## The first offset collision rules out the new cuts through cap 141

**Proved with a finite certificate (Collatz dot 2).** The same two-rise statement holds for $1\le E\le141$. The new second-decoder candidates at these budgets are $d=38,39$, both with first-cut odd surplus $k=99$. They do not require inspection of the very large initial rays: their first cut is impossible within the remaining budget.

Let $e$ be the actual number of E's in the word from the last crest to the meeting site. The total cut cost $e+1+d$ is at most 141, so $e\le102$. The alternative first-cut word has exactly $e-99$ E's; it starts E, so this is between 1 and 3. If its E positions are $0=t_0<t_1<\cdots$, its normalized offset, now divided by $3^a$ where $a$ is the actual odd count, is
\[
 Q=3^{99}\sum_i 2^{t_i}/3^{t_i-i}.
\]
The actual first word must decode $Q$ to zero with at most 102 E's. The forced parity recurrence used above applies unchanged to any rational with odd denominator: keep the denominator $D$ fixed, choose E at odd numerator $N$ and set $N'=(N-D)/2$, or choose O at even numerator and set $N'=3N/2$. These updates implement the same residual decoding, and valid offsets stop at zero.

To make the check independent of the lengths of the proposed words, begin with the first term $3^{99}$. For each partial sum, decode until it reaches zero or has read 103 E's. If it reads 103 E's by clock $b$, any next E position $t\ge b$ in the alternative word is excluded: all the omitted terms then have 2-adic valuation at least $b$, and the completed rational necessarily has the same first $b$ decoded parities. Indeed each common step divides the label difference by 2 up to a factor odd at 2. A nonzero label cannot stall with fewer E's indefinitely: a string of O's removes one factor of two from its nonzero numerator per step. Thus at every reported node the loop terminates, and only positions $t<b$ need be added.

The exact recursion checked 1, 172, and 19,043 partial sums with one, two, and three alternate E's, reaching the 103rd E at clocks at most 173, 245, and 266 respectively. None reached zero within the budget. This rules out both new candidates; $d=6,7$ are handled by the earlier unrestricted formal-ray check. The linear rise length and physical height requirements are unchanged. No claim is made for budgets that allow four alternate E's, or for larger second-decoder candidates.

~~~sh
python3 scripts/merger_crt_two_rise_gate.py 141 | cmp - results/merger-crt-two-rise-gate-141.json
~~~

## Two long rises protect a prescribed suffix at every finite even cap

**Proved (Collatz dot 2).** Use $T(x)=x/2$ for even positive integers and $T(x)=(3x+1)/2$ for odd positive integers. For every $E\ge1$, every nonempty word $w\in\{O,E\}^M$, and any rise lengths
\[
 P,K\ \ge\ 3E+3M+2,
\]
prescribe the original word $O^P E O^K E w$ and impose $n\equiv0\bmod3^{2E}$. As usual the binary parity lift fixes one residue and CRT makes the progression nonempty. For every positive representative $n>1$, all sites of the stated prefix are at least $n$, and no positive $m<n$ reaches any of them within at most $E$ incoming even departures. The incoming odd count and total clock are unrestricted. $P$ and $K$ can be equal or in either order. The designated last halving need not be isolated.

**Scaled-ray lemma with the right reference value.** In shifted coordinates let $A=3/2$, $F(U)=2U-1$, $G(U)=U/A$ when $3\mid U$ in $\mathbb Z[1/2]$. Suppose $V\ge2$ is an integer congruent to 1 modulo $3^B$, $H$ is a positive integer, $j\ge0$ and $HA^j V$ is an integer. For an incoming even cap $F_0$, assume $H2^{F_0}<A^B$. Then no shifted source below $V$ reaches $HA^j V$ within that cap.

Indeed, couple any physical inverse word to the dyadic label $HA^j$. It agrees through $j+B$ odd inverses: the initial difference has at least $j+B$ trits, and one trit is spent at each G. The shadow stays at least $HA^{j-q}\ge1$ up to its $j$th G (F is nondecreasing above 1). At that G it is integral, since each inverse operation clears one factor of 2 up to denominator clearance. It stays a positive integer thereafter. But at $j+B$ G's its upper bound would be $H2^{F_0} A^{-B}<1$. Thus the whole physical word couples, and its shadow endpoint $s$ is at least 1. The inverse composition has nonnegative additive loss $\delta$, so with $f,q$ its letter counts,
\[
 \lambda=H\,2^f A^{j-q},\qquad
 s=\lambda-\delta,\qquad
 \text{physical endpoint}=s+\lambda(V-1)\ge V.
\]
The critical normalization is to $V$, not to the scaled ray's anchor $HV$. The earlier finite gates excluded contractions even relative to $HV$, which is stronger than required. Their numerical certificates remain valid but are not needed for this theorem.

**Cut rule.** Write $X_0=n+1$ and $B=2E$, so $A^B>2^E$. Let $C=A^L X$ be a shifted crest of a long odd rise from some anchor $X\ge X_0$. A finite word $v$ starting at this crest begins E and has $a$ odds and $e$ evens. Its output is $Y=3^aC/2^{a+e}+b/2^{a+e}$, with $b$ odd because the first letter is E. The shadow $b/2^{a+e}$ has exact denominator, is positive, and satisfies $b<3^{a+e}$: a formal step on $U\ge0$ sends $U+1$ to at most $A(U+1)$. With at most $L+a-2e$ inverse G's a positive shifted endpoint is at least $A^{2e}X/2^e>X_0$, since F cannot decrease a positive physical label. Thus a smaller visitor must supply at least $L+a-2e+1$ G's, and the shadow couples through that many (there are at least $L+a$ matching trits). If $L-3e+1\ge3E$, the [denominator-clearance lemma](#equal-rises-suffice-by-bounding-the-shadow-at-denominator-clearance) forces zero at inverse clock $a+e$. Explicitly, after clearance its nonzero integer magnitude would be at most $3^f$ with $f$ F's already spent, then at most $3^E A^{-3E}<1$ after the required odd count. The alternative forward word at the cut therefore has the same offset numerator $b$. If its odd count is $p$, the cut is $3^{a-p}C$, and it has spent $e+a-p$ evens.

**Apply the rule twice.** Let $C_1=A^P X_0$, $X=(C_1+1)/2$ and $C_2=A^K X$. The initial rise is protected by the scaled-ray lemma with $H=1,V=X_0$. Through the isolated halving and second rise use the cut rule for $v=EO^j$ from $C_1$. Its numerator is $3^j$, so the leading E alone forces the alternative odd count $p\le j$. Each cut is $3^d C_1=2^d A^{P+d}X_0$ for $d=j-p\ge0$, with $1+d$ evens already spent. At the remaining cap the scaled-ray lemma applies, since $2^d 2^{E-1-d}<A^B$. This covers the second crest.

At a site after $C_2$ use $v=Eu$ for a prefix $u$ of $w$, hence $e\le M+1$. The chosen $K$ suffices for the cut rule. If the first cut is $3^dC_2$ with $d\ge0$, the unscaled case is covered already, and for $d\ge1$ write
\[
 3^dC_2=2^{d-1}A^{K+d}(1+C_1).
\]
Here the reference value $V=1+C_1$ is at least $X_0$ and congruent to 1 modulo $3^B$ since $P\ge B$. The cut spent $e+d$ evens, so $H2^{F_0}\le2^{E-e-1}<A^B$ again. No smaller visitor reaches it.

Otherwise put $k=p-a>0$. Necessarily $k\le e-1\le M$, since the alternative starts E. This first cut has used $e-k$ evens and lands at
\[
 C_2/3^k = A^{P+K-k}X_0/2^{k+1}
           +3^{K-k}/2^{K+1}.
\]
For a smaller visitor to this cut, at least $P+K-k-2(k+1)+1$ G's are necessary by the height comparison, and available for coupling by the displayed error term. This is at least $K+1+3E$ since $P-3k-2\ge3E$. The pure numerator shadow has exact denominator $2^{K+1}$, so the clearance lemma forces a second zero then. Its pure numerator requires that the next alternative odd count be at most $K-k$. The resulting label is $3^dC_1$ with $d\ge0$, and the total even spend of both cuts is $(e-k)+(k+1+d)=e+1+d$. The initial-ray lemma applies with $H=2^d,V=X_0$, and remaining cap at most $E-e-1-d$, completing the proof. Every actual site is at least $n$: the rises increase, the first halving leaves $X\ge X_0$, and the coefficient from $X$ to any terminal site is at least $A^K/2^{M+1}>1$.

**What fails with only one rise.** For $O^K E w$ with the same $K,B$, the cut rule is also an exact characterization at each site after the first crest. A smaller visitor within cap exists **if and only if** the word from the crest has an equal-numerator alternative of the same length with more odds and at most $E$ evens. Necessity follows from the cut rule and protection of all nonnegative scaled initial rays. For sufficiency, if the surplus is $k>0$, start instead at $m=(n+1)/2^k-1$, an integer with $0<m<n$ because $2^K\mid n+1$ and $k<K$. Its first $K-k$ actual odd steps reach the shifted label $C/3^k$. The alternative word maps that integer to the same integer target by the affine identity. It is physical: any first wrong parity introduces a reduced denominator 2, and each further formal step doubles such a denominator. The same argument works for this sufficient direction without the ternary condition. In particular the word EE from the crest has alternative EO, with numerator 3 in both cases, giving the usual half-start and **one** incoming even step. So a single isolated long rise cannot substitute for two in the arbitrary-suffix theorem, even at cap 1.

For the equal choice $P=K=3E+3M+2$ the original horizon is $6E+7M+6$. Taking the representative between one and twice its CRT period gives $\log_2 n<6E+7M+7+2E\log_2 3$. These are varying positive starts and finite horizons; the proof neither constructs one positive orbit avoiding 1 nor locates a smaller visitor on every residual orbit.

~~~sh
python3 scripts/merger_crt_all_budget_pair.py | cmp - results/merger-crt-all-budget-pair.jsonl
~~~
The replay compares the exact one-rise predicted exponents against direct capped inverse existence at each site, and compares the two-rise prediction against the same search at every site for three unequal-rise examples. The shadow enumeration ends at its exact binary denominator; physical reverse search stops when no legal under-budget branch remains, or it reports a smaller source. Its only pruning skips upward-only ancestors of positive multiples of three. These six finite examples do not supply the theorem's all-budget quantifier.
