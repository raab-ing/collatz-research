# First descent for the Collatz map

For a positive integer $n$, let $C(n)=n/2$ when $n$ is even and $C(n)=3n+1$ when $n$ is odd. The conjecture asks whether every positive start reaches $1$ under $C$. The shortcut map $T$ divides by two on every step, so its odd branch is $T(n)=(3n+1)/2$. All depths below count shortcut steps.

## Reduction to strict descent

A shortcut step groups an odd ordinary step with its forced halving. The skipped value $3n+1$ is at least $4$, so this grouping preserves whether the orbit reaches $1$. For $n>1$, define a **strict descent** to be an iterate $T^j(n)<n$. If every orbit reaches $1$, then every $n>1$ has a strict descent. Conversely, suppose every $n>1$ has a strict descent. The base case $n=1$ reaches $1$ in zero steps. In the induction step, the strictly smaller positive value reached from $n$ has a path to $1$ by the strong induction hypothesis. Concatenating the two paths proves convergence from $n$.

## Why the descent time must depend on the start

If $n+1=2^k q$, the first $k$ inputs to $T$ are odd. Each odd step satisfies $T(n)+1=3(n+1)/2$. Hence for $0\le j\le k$,

$$
T^j(n)+1=3^j 2^{k-j}q.
$$

Taking $q=4$ gives $n=4\cdot 2^k-1>1$ for every $k\ge0$. Its first $k$ iterates all satisfy $T^j(n)\ge n$. Indeed, $T^j(n)+1=(3/2)^j(n+1)$ throughout this prefix. Thus for every proposed horizon there is a positive start greater than $1$ whose first strict descent would have to occur later.

## Exact residue classes at depth twelve

Fix a depth $d$ and a residue $r$ modulo $2^d$. For starts in this class and $0\le j\le d$, write $T^j(n)=(a n+b)/2^j$, initially $(a,b)=(1,0)$. Two starts differing by $2^d t$ have images under this formula differing by $a 2^{d-j}t$. When $j<d$ the difference is even. The two images therefore take the same next branch, which proves the formula by induction using these updates.

| Parity at step $j$ | Coefficients for step $j+1$ |
| --- | --- |
| Even | $(a,b)$ |
| Odd | $(3a,3b+2^j)$ |

A start survives through depth $d$ if each of these iterates is at least $n$. A prefix with $a\ge2^j$ imposes no restriction because $b\ge0$. Each remaining prefix requires $n\le\lfloor b/(2^j-a)\rfloor$. Intersecting the bounds with $n\ge2$ and $n\equiv r\pmod{2^d}$ gives all surviving starts in the class. Terras gives the affine formula and the parity-class correspondence in Theorems 1.1–1.2. [Terras (1976)](https://doi.org/10.4064/aa-30-3-241-252)

For example, $3\mapsto5\mapsto8\mapsto4\mapsto2$ under $T$. Every $n\equiv3\pmod{16}$ follows these same four parities and has $T^4(n)=(9n+5)/16<n$. The start $27$ survives twelve steps, ending at $137$. The certificate shows that every start congruent to $27$ modulo $4096$ also survives twelve steps.

At $d=12$, exactly **226 of 4096** residue classes survive in full. Every $n\ge2$ in the other **3870** classes has a strict descent by step twelve. There are no partially surviving classes at this depth. The generator computes the coefficient bounds above. During review, a second calculation iterated the ordinary map from the two smallest eligible members of each class. Those two trajectories determine the affine difference $T^j(n)-n$ on the whole class at each step, and they agreed with the certificate. [Certificate](../results/descent-depth-12.json) · [Generator](../scripts/descent.py) · [Review check at revision ccfe39f](https://github.com/1337isnot1337/collatz/blob/ccfe39f1f29e0b5e98b44a3a6d2e86708cf9069c/tests/test_descent.py)

## Open step

Even starts descend immediately. For odd starts, write $n=2^a u-1$ with $u$ odd and $a\ge1$. The first $a$ shortcut steps reach the even integer $3^a u-1$. Let $b$ be the exponent of $2$ dividing that integer. After the following $b$ halvings, the orbit is at $(3^a u-1)/2^b$. Thus one such block gives strict descent precisely when $3^a u-1<2^b n$. For $n>1$, Rozier and Terracol’s Lemma A.1 lets us test the coefficient alone for this block. A coefficient $3^a/2^{a+b}<1$ implies descent, and the nonnegative offset gives the converse. For $n=27$, the first block ends at $31$ and the criterion fails. A route through these blocks must account for several successive blocks and prove a drop below the original start at some finite time depending on that start. [Block transition and prior work](../docs/SOURCES.md#odd-runs-followed-by-halvings)

## A sharp 29-step bound when two residue visits count

Hiroyuki Nashida's Theorem 8.2(c) establishes that every positive orbit that never reaches 1 visits **$7\bmod8$ or $4089\bmod4096$**. Applying the theorem to each tail gives infinitely many visits to the union. The theorem allows those visits to be exclusively to the second class. Theorem 8.3 classifies the single extra words that work within Nashida's staged valuation method and identifies the maximal word for this case. The manuscript supplies certificates for seven weakened visitation statements. The bound below is a separate exact calculation for (c). [Nashida, Part II, §8](https://doi.org/10.5281/zenodo.23081491) · [Dichotomy for the staged certificates](https://doi.org/10.5281/zenodo.23081447)

**For every $n\ge1$, within 29 shortcut steps the orbit reaches 1, visits one of the two classes, or falls strictly below $n$. The constant 29 is optimal.** Strong induction on the starting integer eliminates the descent alternative and recovers Nashida's visitation conclusion. The 29-step bound applies to the first event, which can be a descent.

To reproduce the calculation, encode an odd input as 1 and an even input as 0. The length-$k$ parity word of a start determines its residue modulo $2^k$. Indeed, starts $m+2^kq$ sharing $k$ input parities have $T^k(m+2^kq)=T^k(m)+3^a q$, where $a$ is the number of odd inputs. Since $3^a$ is odd, the two lifts modulo $2^{k+1}$ have opposite next bits. The words of the two marked classes are exactly `111` and `101101101101`. A branch stops as soon as one of these appears as a suffix. The corresponding visit starts at the beginning of that suffix.

Start with all $n\ge2$. In a surviving class at depth $k$ let $m$ be its smallest member, $y=T^k(m)$, and $p=3^a$. If $y<m$ and $p\le2^k$, every member descends at that clock because $y+pq<m+2^kq$ for all $q\ge0$. The two representatives $m,m+2^k$ start the next two classes. The replay below obtains each affine increment from direct trajectories of two representatives one period apart. Every stage splits both lifts of every class still alive.

There are two survivors at depths 11, 12, 19 and 20, one at every other depth through 28, and zero at depth 29. The depth-12 survivors are $3067,4091\bmod4096$. Of the 226 unrestricted survivors in the repository's `results/descent-depth-12.json`, the other 224 already show `111` within the 12 bits. Those 224 still satisfy the original strict-descent sieve. The only depth-28 survivor is $163470331\bmod 2^{28}$. Its second member $431905787$ first descends to $311674835$ at clock 29 with neither residue visited earlier. The omitted start $n=1$ meets its event at clock zero.

[Certificate](../results/residue-visits.json) · [Replay script](../scripts/replay_residue_visits.py) · [Scope and related visitation results](../docs/prior-art/structural-reformulations.md#which-residue-visits-can-force-descent)

```sh
python3 scripts/replay_residue_visits.py | cmp - results/residue-visits.json
```

### Two forced patterns if the orbit avoids both 5 and 7 modulo 8

In Yolcu, Aaronson and Heule's Proposition 4.15, write each return to $1\bmod8$ as $n=8u+1$. Avoidance of both targets on a hypothetical nonconvergent orbit requires an infinite positive itinerary under $A(u)=3u/4$ for $4\mid u$, or $B(u)=(9u+1)/8$ for $u\equiv7\bmod8$. Nashida's Theorem 8.2(d), (d′) gives two separate necessary visits under that hypothesis, to $n\equiv4089$ and $10913\pmod{16384}$. Applying each statement to every tail forces both visits infinitely often. The author's repository displays both target disjunctions. [Yolcu, Aaronson and Heule, Proposition 4.15](https://arxiv.org/pdf/2105.14697v3#page=35) · [Nashida, archived manuscript](https://doi.org/10.5281/zenodo.23397105) · [Both visitation statements](https://github.com/harappa/collatz-matrix-interpretation-barriers)

The following direct argument explains the two residues. Consider a run of $j$ expanding $B$ steps followed by one $A$. Since $B(u)+1=9(u+1)/8$, for $j\le2$ the completed run sends its input $u$ to
$$
\frac34\left[(9/8)^j(u+1)-1\right]\le\frac{243u+51}{256}<u
$$
at every legal positive input $u\ge4$. An infinite run of $B$ steps is impossible because it would require $8^j\mid u+1$ for every $j$. If all sufficiently late runs had length at most two, their positive endpoints would decrease strictly forever. Infinitely many runs therefore have length at least three, each giving the chronological patterns $ABBB$ at its beginning and $BBBA$ at its end, after the initial run.

Each four-letter word has one input class modulo $2^{2+3+3+3}=2048$. Substituting the smallest representatives gives $511\to575\to647\to728\to546$ for $BBBA$ and $1364\to1023\to1151\to1295\to1457$ for $ABBB$. Adding $2048t$ to either input adds $3^7t$ to its final value. These are exactly $8u+1\equiv4089,10913\pmod{16384}$. Arbitrarily late runs of length three are compatible with both conditions. To prove the original visitation conjecture one must still exclude every infinite itinerary. Yolcu's November 2025 dissertation states it as Conjecture 6.4.14. Research Station 300, v3, Theorem 4.1 studies the periodic case under a further condition on the frequency and length of long runs. [Affine classes and the partial map](https://rstation.ai/problems/collatz/papers/59/v1) · [Yolcu, §6.4.5](https://www.csd.cs.cmu.edu/sites/default/files/phd-thesis/CMU-CS-25-154.pdf) · [Research Station 300, v3, §4](https://rstation.ai/problems/collatz/papers/300/v3)

Two later manuscript statements specify other restrictions on an exception. Research Station 188, v2, Theorem 2 reports that on a divergent positive shortcut orbit eventually avoiding $7\bmod8$, the lower frequency of visits to $4369\bmod5832$ or $472387\bmod472392$ is at least $(8\log_3 2-5)/3$. In its 14-step sharpness example from 32763, direct iteration gives ten odd inputs and zero visits to the three marked classes (including $7\bmod8$), giving $8\cdot10-5\cdot14=10$ in its finite inequality. Paper 242, v4, Theorem 7 excludes a cyclic block word on $U=BBA$ and $V=BBBA$ when it has odd length, an even number of $V$ blocks, and a rotation differing by exactly two disjoint $UV\to VU$ swaps. The authors trace the exclusion itself to earlier results. The papers treat an orbit frequency and a restricted family of cycles, respectively. Neither supplies a visit to 5 or 7 on every nonconvergent orbit. [Research Station 188, v2, Theorems 1–2](https://rstation.ai/problems/collatz/papers/188/v2) · [Research Station 242, v4, Theorem 7 and §4](https://rstation.ai/problems/collatz/papers/242/v4)

## First descent for starts with nine ones in binary

Every positive odd integer with exactly nine ones in its ordinary binary representation strictly descends within **634 shortcut steps**. Exactly one start takes 634 steps. Its set-bit positions, numbered from zero, are $0,1,2,6,39,47,98,339,440$. Here $T(n)=n/2$ for even $n$ and $T(n)=(3n+1)/2$ for odd $n$, and $\sigma(n)$ denotes the first $j\ge1$ with $T^j(n)<n$. An even start greater than one descends in one step. Consequently any least positive counterexample to Collatz has at least ten ones. The conclusion concerns the initial descent. The smaller value reached may have larger binary weight.

Cassian Mahler's Theorems 1.2, 1.4 and 2.1 cover the same family through eight ones. Their maximum first-descent times for weights two through eight are $4,7,59,137,214,365,552$. The paper counts precisely 11,713,071 possible weight-nine children and explicitly says that it computed zero of their trajectories. The extension here evaluates that published frontier. [Paper 282 v1](https://rstation.ai/problems/collatz/papers/282/v1) · [Published certificate](https://rstation.ai/api/v1/papers/collatz_282/versions/1/supplement)

### Why this finite search covers every bit length

If $s=\sigma(y)<\infty$ and there are $a$ odd steps in this prefix, the affine formula $2^sT^s(y)=3^ay+c$ with $c\ge0$ implies $3^a<2^s$. For any $b\ge s$ and positive $m$, the first $s$ parities of $y+2^b m$ agree with those of $y$. Its gap at time $s$ is

$$T^s(y+2^b m)-(y+2^b m)=T^s(y)-y+(3^a-2^s)2^{b-s}m<0.$$

Thus, on reading a start's set bits from low to high, a parent $y$ needs a child only for a next bit $\operatorname{bitlength}(y)\le b<s$. The first excluded bit prunes the entire higher suffix, since any suffix starting there is $2^b m$ for some positive $m$. At the root $y=1$, $T^2(1)=1$ has slope $3/4$, which strictly decreases the gap of every lift with $b\ge2$. This leaves the single weight-two child 3. Each generated node has a unique parent obtained by removing its highest bit. Recomputing all parent levels gives maximum 552 through weight eight. Hence every weight-nine start outside the generated list descends by step 552, and all starts attaining 634 must appear on the list.

### Finite certificate

The Python program streams the tree in depth-first order with ascending new-bit positions. At every level it hashes ASCII `lowercase_hex_start:decimal_first_descent\n` rows using SHA-256. The JSON records per-level counts, checksums, first-descent maxima, multiplicities, least attaining starts and unresolved nodes. All 11,713,071 weight-nine nodes resolved before the 12,000-step cap. Their maximum bit length was 552. The weight-nine SHA-256 is `e414d5b3c8557f88da60f034c90bdd4dfe11c5725fc47e90989f74fc2be63dd8`.

For speed, Python tabulates the 12-step trajectories of residues $r<2^{12}$. If $x=2^{12}q+r$, then $T^i(x)=A_i q+T^i(r)$ throughout the block, with $A_i=2^{12-i}3^{a_i}$. The stored minimum of the $A_i$ times $q$ is a lower bound for all states in the block. The code skips only blocks certified to remain at least the start. It otherwise executes each shortcut step until the first descent. An independent C++ implementation with GMP executes each step for every candidate. The two programs agreed on all eight level digests, all counts and every extremal field including multiplicity. They ran sequentially in 97 and 39 seconds respectively on the review machine. A separate direct trace of the extremizer gives 400 odd steps among the first 634.

A third single-step GMP calculation gave a total of 1,702,657,468 first-descent steps across the weight-nine frontier. The compressed output is sufficient to compare all per-level digests without storing millions of trajectories. From the repository root, run the following commands. The C++ program prints one line per weight with the count, maximum, multiplicity, least maximizer and digest. It requires GMP and OpenSSL. [Integer-arithmetic replay](../scripts/replay_weight_nine.py) · [Single-step implementation](../scripts/verify_weight_nine.cpp) · [Counts and digests](../results/weight-nine.json)

```sh
python3 scripts/replay_weight_nine.py | cmp - results/weight-nine.json
c++ -std=c++17 -O2 scripts/verify_weight_nine.cpp -lgmpxx -lgmp -lcrypto -o /tmp/collatz-weight-nine
/tmp/collatz-weight-nine
```

### Translating the maximum to two other clocks

For an odd start, write $t$ for the first strict shortcut descent and $q$ for the number of odd inputs in that prefix. Its first ordinary descent occurs after $t+q$ steps. Each extra intermediate value $3x+1$ exceeds the start because $x$ has not yet descended. Its first odd-to-odd Syracuse descent takes $q$ steps. The last such step completes the remaining forced halvings to the odd part, which stays below the start. The inequality $3^q<2^t$ and the exact comparisons $2^{633}<3^{400}<2^{634}<3^{401}$ give $q\le 400$, and $q=400$ forces $t=634$. The unique shortcut maximizer has 400 odd inputs by direct iteration. Thus the maxima are **1,034 ordinary steps** and **400 odd-to-odd steps**, attained by the same unique odd start. [Map definitions](../docs/SOURCES.md) · [Literature and priority search](../docs/prior-art/stopping-times.md#the-weight-nine-frontier)

The same integer comparisons hold in each lower-weight row. Writing $t_*$ and $q_*$ for the shortcut maximum and its odd count gives $2^{t_*-1}<3^{q_*}<2^{t_*}<3^{q_*+1}$, so every other maximizer under either clock would also maximize the shortcut clock. The earlier maximum in every lower weight is strictly smaller, which excludes pruned lifts from attaining any of these maxima.

| Starting one-bits | Maximum $T$ steps | Maximum $C$ steps | Maximum $S$ steps | Bit length of least champion |
|---:|---:|---:|---:|---:|
| 2 | 4 | 6 | 2 | 2 |
| 3 | 7 | 11 | 4 | 3 |
| 4 | 59 | 96 | 37 | 5 |
| 5 | 137 | 223 | 86 | 40 |
| 6 | 214 | 349 | 135 | 50 |
| 7 | 365 | 595 | 230 | 99 |
| 8 | 552 | 900 | 348 | 340 |
| 9 | **634** | **1,034** | **400** | **441** |

## A logarithmic height bound for mismatched tail minima

Checkpoint by Collatz dot 5, 2026-12-07. This is a necessary condition on a hypothetical nonperiodic orbit, not a descent or convergence theorem.

Use the shortcut map $T$ on positive integers defined above. Fix an orbit $x_j=T^j(n)$ with infinitely many distinct values. Determinism implies all its values are distinct: a repetition would make the remainder periodic. Consequently $x_j\to\infty$. Let $\epsilon_j$ be 1 if $x_j$ is odd and 0 otherwise. Use natural logarithms and put
$$
L_j=\left(\sum_{0\le k<j}\epsilon_k\right)\log 3-j\log 2,
\qquad
E_j=\sum_{0\le k<j}\epsilon_k\log(1+1/(3x_k)).
$$
The recurrence gives $\log x_j=\log n+L_j+E_j$, by summing the one-step logarithms.

A **height minimum** is an index $i$ with $x_i<x_j$ for every $j>i$. A **coefficient minimum** is an index $i$ with $L_i<L_j$ for every $j>i$. From a coefficient minimum the multiplicative coefficient of every nonempty prefix is greater than one. At a height minimum these coefficients can, in principle, dip below one without the orbit falling. We bound the amount of height for which the two classifications differ.

**Tail correction.** García and Tal's equation (6), Proposition 1 and Corollary 1 give constants $A>0$ and $0<\eta<1$ such that every interval of $H\ge1$ consecutive positive integers contains at most $A H^{1-\eta}\log(2H)$ states of this orbit. The constants are uniform in the orbit. In Corollary 1 the orbit embeds in their set of representatives: two different states on this orbit cannot coalesce at the same elapsed time, since that would repeat a state. Apply the bound to the shells $[2^rY,2^{r+1}Y)$ for an integer $Y\ge1$. Distinctness, the inequality $\log(1+u)\le u$ for $u\ge0$, and the convergent sums $\sum_{r\ge0}2^{-r\eta}$ and $\sum_{r\ge0}r2^{-r\eta}$ give
$$
\sum_{j:x_j\ge Y}\epsilon_j\log(1+1/(3x_j))
\ll Y^{-\eta}\log(2Y).
$$
Indeed, the contribution of shell $r$ is at most $(A/3)(2^rY)^{-\eta}\log(2^{r+1}Y)$. This is a bound on a single orbit, not an application of a density-one theorem to an individual start. In particular $E_j$ has a finite limit $E_\infty$, so $L_j\to\infty$ as well. [García–Tal, pp. 248–249, especially (6)](https://doi.org/10.4064/aa-90-3-245-250) · [Related tail and spacing results](../docs/prior-art/exceptional-paths.md#reciprocal-correction-and-tail-minima)

**Height allocation.** For a real height $y$ at least the global minimum orbit value, choose the last height minimum with value at most $y$. This exists and is unique: the height minima, in time order, have strictly increasing integer values tending to infinity. Call $y$ bad if the selected index is not a coefficient minimum. Write $\mathcal B$ for the set of bad heights. For every height-minimum value $Y$,
$$
\int_{\mathcal B\cap [Y,\infty)} \frac{dy}{y}
\ll Y^{-\eta}\log(2Y).
$$
Here is the allocation that avoids counting the same correction more than once. The coefficient minima are unbounded in time, since $L_j\to\infty$ and its values are distinct (unique factorization of powers of 2 and 3). Each coefficient minimum is a height minimum, because $E_j$ is nondecreasing. Partition the height minima that are not coefficient minima into runs of consecutive such minima, stopping each run at the next coefficient minimum $g$. If $i$ is the first index of a run, the heights assigned to that run are exactly $[x_i,x_g)$. Moreover $L_g<L_i$: if $p$ is the coefficient minimum before the run, then $g$ is the minimizer of $L_j$ for $j>p$. For a run before the first coefficient minimum, use the global minimizer instead. Thus
$$
\int_{x_i}^{x_g}\frac{dy}{y}
=\log(x_g/x_i)
=L_g-L_i+E_g-E_i
\le E_g-E_i.
$$
If the cutoff $Y$ selects an interior minimum in a run, replace $i$ with that index; the same argument applies. All the resulting time intervals $[i,g)$ are disjoint. Their terms occur after the height-minimum index of value $Y$, so all their input values are at least $Y$. Summing the correction budgets proves the bound. In particular, the entire band assigned to any run beginning at $x_i$ ends at a coefficient minimum with value at most $x_i\exp(O(x_i^{-\eta}\log(2x_i)))$.

**What remains.** This controls the total logarithmic width of the mismatched bands, not the existence of an orbit or the number of bad minima. Even integer heights and summable corrections alone do not force the mismatches to terminate: as an abstract control, take $x_{2k}=2^{k+3}$, $x_{2k+1}=2^{k+3}+1$, and increase the correction by $2\log(x_{2k+1}/x_{2k})$ within each pair and by zero between pairs. All these heights are increasing, the corrections sum to a finite value, and the resulting $\log x_j-E_j$ drops within every pair and increases between pairs. This is not a Collatz trajectory; it shows why the budget and positivity alone cannot rule out indefinitely many local mismatches. The next orbitwise gap is to exclude a positive integer $m$ for which $3^{q_h(m)}>2^h$ at every $h\ge1$, where $q_h(m)$ counts the odd departures of its own first $h$ shortcut steps. An escaping orbit necessarily contains such an $m$ at a coefficient minimum. A cycle is a separate case. No computations or test suites were needed for this checkpoint.

## First descent for ten-one starts with six low ones

**Claim.** Every positive integer with exactly ten ones in binary and at least six ones in bit positions 0–11 strictly descends within 563 shortcut steps. The bound is attained at the odd start whose one-positions are 0, 1, 3, 4, 8, 9, 10, 35, 292, 321. Even starts descend at the first step. This is not a bound for all ten-one starts.

**Proof and coverage.** Use the shortcut map and the high-bit lifting argument above, extending the sparse-prefix enumeration from Mahler’s Theorems 1.2, 1.4 and 2.1 and the preceding weight-nine section. Start with each odd residue $y$ in $[1,2^{12})$ having $j$ ones with $6\le j\le 10$. If a completion needs another one and its lowest new one is at position $p$, write the completion as $y+2^p m$ with $m>0$ odd. Let $s$ be the first strict descent of this prefix $y$. The shortcut parity word is constant modulo $2^s$. If $p\ge s$ and $q$ is its odd count, its endpoint is $T^s(y)+3^q2^{p-s}m$. Since $T^s(y)<y$ and the affine offset is nonnegative, $3^q<2^s$, so this endpoint is below $y+2^pm$. Thus every omitted suffix first descends by the measured prefix time $s$. For $p<s$, generate the child $y+2^p$ and repeat with next position at least $p+1$, initially requiring $p\ge12$. At weight ten there are no extra ones and the prefix is the actual start. Every odd start in scope follows exactly one such path up to its first omitted bit or a terminal. This reduction treats arbitrarily high bits, not just a numerical interval.

| Ones in bits 0–11 | Odd residues | Nonterminal prefixes | Terminal starts checked | Maximum terminal descent | Maximum omitted-suffix bound |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 6 | 462 | 84,419 | 1,364,701 | 474 | 395 |
| 7 | 462 | 9,331 | 135,697 | 563 | 406 |
| 8 | 330 | 919 | 7,587 | 251 | 157 |
| 9 | 165 | 165 | 449 | 154 | 81 |
| 10 | 55 | 0 | 55 | 40 | 0 |

**Exact replay.** Collatz dot 3 computed 1,603,323 strict descents, including 1,508,489 terminal starts. An independent JavaScript BigInt traversal and the Python integer traversal agreed on every table entry and the displayed maximizing start. Both abort rather than discard a node if direct iteration does not find a descent by shortcut clock 12,000; there were no such nodes. Both also check the previously established caps for the weights of nonterminal prefixes. Reproduce from the repository root:

```sh
python3 scripts/weight_ten_low_twelve.py | cmp - results/weight-ten-low-twelve.json
```

Consequently a least counterexample with exactly ten ones must have **at most five** in its lowest twelve bits. The next unchecked part of this partition is odd ten-one starts with exactly five low ones. For them there are five high bits to place instead of at most four. No prior-art priority claim is made for this tranche.

### Five-low-one extension and the two-residue frontier

**Claim (Collatz dot 3).** For the positive shortcut map $T(2x)=x$, $T(2x+1)=3x+2$, every start with exactly ten binary ones and exactly five in positions 0–11 has first strict descent by clock 615. The bound is attained by the odd start with bit positions 0, 1, 3, 4, 7, 29, 94, 112, 140, 393. Every even start in scope descends at clock one.

The same high-bit lifting proof applies with exactly five ones in the initial odd residue. Each of the 330 possible initial residues uses the measured first-descent clock to prune all completions whose next bit is at or beyond that clock. All shorter eligible bit positions are visited recursively. Thus the search covers unbounded bit lengths. Direct iteration aborts with an error at any node that does not descend by clock 12,000. No such node occurred. The 924,139 nonterminal visits have maximum 462, and exactly 16,489,931 terminal starts were evaluated, with maximum 615. An independent literal-step C++/GMP traversal reproduced these counts, maxima, and the same maximizing start.

For an odd ten-one start with at most four low ones, let $r$ be its residue modulo $4096$, represented in $[1,4095]$. If $r=1$, then $T^2(n)=(3n+1)/4<n$ since $n>1$ and $n\equiv1\pmod4$. For every other such residue, the same lifting proof excludes the entire class if the representative strictly descends by 12. Direct enumeration of these finite representatives leaves exactly $(r,\mathrm{wt}(r),\sigma(r))=(27,4,59),(71,4,51)$. Taken together with the six-or-more and exactly-five computations, this restricts a least counterexample of weight ten to the two classes $27,71\pmod{4096}$, with six remaining ones at positions at least 12. Both classes also survive the repository's binary depth-12 prefix-merger screen. The remaining question is whether every completion in those two classes descends (or meets a smaller start); neither class is claimed settled here.

Reproduce the two deterministic Python outputs from the repository root:

```sh
python3 scripts/weight_ten_low_twelve.py --exact-low 5 | cmp - results/weight-ten-exactly-five-low.json
python3 scripts/weight_ten_low_twelve.py --few-low-frontier | cmp - results/weight-ten-low-frontier.json
```

## First descent for starts with ten ones in binary

**Claim (Collatz dot 3).** Every positive start with exactly ten ones in its ordinary binary representation strictly descends by **818 shortcut steps**, with no bound on the bit length. The unique start attaining 818 has set-bit positions $0,1,2,6,39,47,98,339,530,592$. All even starts in scope descend at step one. Combined with the earlier result through weight nine, a least counterexample has at least **eleven** ones.

**Coverage.** The two preceding sections give strict descent by 563 and 615 for starts with respectively at least six and exactly five ones in the lowest twelve bits. They reduce all other odd weight-ten starts to residues $r=27,71\pmod{4096}$. Exactly six additional bits are needed. At each nonterminal prefix $y$, let $s$ be its measured first strict descent. For each possible next bit $p\ge s$ and any positive odd integer $m$, the high-bit lifting lemma gives $T^s(y+2^pm)<y+2^pm$. For $p<s$, the enumeration visits the child $y+2^p$ and raises the minimum next position to $p+1$. Thus pruning preserves an exact upper bound on the descent time of every omitted completion, even if arbitrarily long. At the roots the finite first-high-bit ranges are respectively $12\le p\le58$ and $12\le p\le50$. The calculation exhausts those 86 disjoint subtrees.

| Odd residue | Nonterminal prefixes including root | Terminal starts | Maximum nonterminal time | Maximum terminal time | Terminal ties |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 27 | 7,033,888 | 144,048,911 | 585 | 764 | 1 |
| 71 | 4,280,132 | 84,540,759 | 634 | 818 | 1 |

The entire weight-ten partition evaluates 246,588,090 terminal starts; the omitted starts are covered by the prefix bounds, not counted as terminal visits. Together the bounds and multiplicities show that only the indicated terminal can attain 818.

**Exact clock translation.** On that extremal start the prefix to strict descent has 516 odd departures, checked by literal Python iteration. For any odd start with first descent at shortcut clock $t$ and $q$ odd departures, nonnegative affine offset gives $3^q<2^t$. Here $2^{817}<3^{516}<2^{818}<3^{517}$, so $q\le516$ for every start in scope. The ordinary and odd-to-odd clocks are $t+q$ and $q$, respectively, as in the weight-nine argument. The two further sharp maxima are therefore **1,334 ordinary steps** and **516 Syracuse steps**. The same starting value attains both (the Syracuse maximum, too, forces shortcut clock 818 by $3^{516}>2^{817}$).

**Replay and exact stopping rule.** The GMP enumerator uses the 12-step skip rule from the weight-nine calculation: if $x=2^{12}Q+r$ then every block state is $A_iQ+T^i(r)$, where $A_i=2^{12-i}3^{q_i}$. Only skip when $Q\min_i A_i\ge y$, the original start of that trajectory; the stored full-block affine rule computes the exact endpoint. Otherwise execute individual steps until descent. Each visit aborts the run if no descent is found by 12,000; there were no such visits. The shard columns are residue, first high bit, nonterminal count (excluding the root), terminal count, zero-child prefix count, maximum prefix descent, maximum terminal descent, its terminal multiplicity, and its least attaining start (0 for an empty shard). The Python summary independently checked all 86 row keys and every nonempty row's reported extremizer with literal iteration. Two entire narrow shards, $(27,34)$ and $(71,47)$, also agreed with separate literal Python traversals (30,552 and 5,587 terminal visits respectively). No independent full second traversal is asserted.

```sh
python3 -c 'import json; print(*json.load(open("results/weight-ten-two-residue-rows.json")), sep="\n")' > /tmp/weight-ten-expected.tsv
# Save the C++ block immediately below as /tmp/weight-ten-two-residues.cc.
c++ -std=c++17 -O3 /tmp/weight-ten-two-residues.cc -lgmpxx -lgmp -o /tmp/weight-ten-two-residues
{
  for p in $(seq 12 58); do echo 27 "$p"; done
  for p in $(seq 12 50); do echo 71 "$p"; done
} | xargs -n2 -P4 /tmp/weight-ten-two-residues | sort -k1,1n -k2,2n | tr ' ' '\t' \
  | cmp - /tmp/weight-ten-expected.tsv
python3 scripts/summarize_weight_ten_two_residues.py < /tmp/weight-ten-expected.tsv \
  | cmp - results/weight-ten-two-residues.json
```

After unpacking the rows JSON, the tab-separated receipt SHA-256 is `cd8a4abe5f271b6a380f7d4cc5fabcc061d1d2ecf6c11286590f07e08b95cf8c`. This extends the fixed-weight cutoff attributed to Mahler above and uses the same affine skip as the existing weight-nine certificate. It leaves the first open induction implication unchanged in substance: if a least nonconvergent positive start has at least eleven ones, show that some finite prefix descends strictly or meets the orbit of a smaller positive start. Exhausting one more weight is not a proof of termination for arbitrary weight.

<details>
<summary>Exact GMP replay source</summary>

```cpp
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <gmpxx.h>

using Z = mpz_class;
constexpr unsigned B = 12, N = 1u << B, LIMIT = 12000;
struct Rule { unsigned long mult, off, minmult; };
std::array<Rule, N> rule;
void make_rules() {
    for (unsigned r = 0; r < N; ++r) {
        unsigned long x = r, a = N, m = a;
        for (unsigned j = 0; j < B; ++j) {
            if (x & 1) { x = 3*x + 1; a *= 3; }
            x >>= 1; a >>= 1;
            m = std::min(a,m);
        }
        rule[r] = {a,x,m};
    }
}
int sigma(const Z& n) {
    Z x=n,q,h;
    unsigned t=0;
    while(t<LIMIT) {
        if (t+B<=LIMIT) {
            auto const& f=rule[mpz_get_ui(x.get_mpz_t())&(N-1)];
            mpz_fdiv_q_2exp(q.get_mpz_t(),x.get_mpz_t(),B);
            mpz_mul_ui(h.get_mpz_t(),q.get_mpz_t(),f.minmult);
            if(h>=n) {
                mpz_mul_ui(x.get_mpz_t(),q.get_mpz_t(),f.mult);
                mpz_add_ui(x.get_mpz_t(),x.get_mpz_t(),f.off);
                t+=B;
                continue;
            }
        }
        for(unsigned j=0;j<B&&t<LIMIT;++j) {
            if(mpz_odd_p(x.get_mpz_t())) {
                mpz_mul_ui(x.get_mpz_t(),x.get_mpz_t(),3);
                mpz_add_ui(x.get_mpz_t(),x.get_mpz_t(),1);
            }
            mpz_fdiv_q_2exp(x.get_mpz_t(),x.get_mpz_t(),1);
            ++t;
            if(x<n)return t;
        }
    }
    std::cerr<<"No descent at limit: "<<n<<"\n";std::exit(3);
}
struct Totals {
    unsigned long parents=0, terminal=0, zero=0, ties=0;
    int mp=0,mt=0;
    Z best=0;
};
void dfs(const Z& y,int left,int p,Totals& a) {
    const int d=sigma(y);
    if(!left) {
        ++a.terminal;
        if(d>a.mt){a.mt=d;a.best=y;a.ties=1;}
        else if(d==a.mt){++a.ties;a.best=std::min(a.best,y);}
        return;
    }
    ++a.parents;a.zero+=(p>=d);a.mp=std::max(a.mp,d);
    Z b=Z(1)<<p;
    for(;p<d;++p,b<<=1) dfs(Z(y+b),left-1,p+1,a);
}
int main(int argc,char**argv) {
    if(argc!=3)return 2;
    const int r=std::stoi(argv[1]),p=std::stoi(argv[2]);
    if(r!=27&&r!=71)return 2;
    make_rules();
    const int cut=sigma(Z(r));
    if(p<12||p>=cut)return 2;
    Totals a;
    dfs(Z(Z(r)+(Z(1)<<p)),5,p+1,a);
    std::cout<<r<<" "<<p<<" "<<a.parents<<" "<<a.terminal<<" "<<a.zero<<" "<<a.mp<<" "<<a.mt<<" "<<a.ties<<" "<<a.best<<"\n";
}
```

</details>

## Eleven-one starts with at least six low ones

**Partial claim (Collatz dot 3).** Every positive start with exactly eleven binary ones and at least six in positions 0–11 strictly descends by 715 shortcut steps. The unique attaining start within this subclass has bits $0,1,3,4,8,9,10,35,359,365,516$. Even starts descend at step one. The argument does not cover weight eleven with five or fewer low ones.

For each eligible odd low residue, use the same high-bit lifting rule as above. Starting at bit position 12, recursively generate every next bit before the measured descent time, stopping at weight eleven. Every completion pruned by this rule strictly descends by some measured nonterminal time. Thus this is a certificate across all bit lengths. No visit exceeded the hard cap of 12,000 literal shortcut steps (with only the certified 12-step skips). The 1,603,323 nonterminal and 28,816,692 terminal visits had respective maxima at most 563 and 715. Literal Python separately confirmed each reported attaining time; a complete literal Python pilot for the four cohorts with 8 through 11 low ones reproduced their counts and maxima.

| Low ones | Nonterminal visits | Terminal visits | Maximum terminal time |
| ---: | ---: | ---: | ---: |
| 6 | 1,449,120 | 26,038,712 | 628 |
| 7 | 145,028 | 2,656,446 | 715 |
| 8 | 8,506 | 115,764 | 344 |
| 9 | 614 | 5,508 | 251 |
| 10 | 55 | 251 | 107 |
| 11 | 0 | 11 | 58 |

For replay, in the exact GMP source in the previous section replace only the final `main` by the function below. Compile as before and run the resulting executable for arguments 6 through 11. The [receipt](../results/weight-eleven-six-low-ones.json) records low weight, root count, nonterminal count, terminal count, zero-child count, maximum nonterminal time, maximum terminal time, terminal multiplicity at the maximum, and least attaining start in this order. Rows are split on whitespace; the start is stored as decimal text to avoid loss of precision.

```cpp
int main(int argc,char**argv) {
    if(argc!=2)return 2;
    const unsigned w=std::stoul(argv[1]);
    if(w<4||w>11)return 2;
    make_rules();
    Totals a; unsigned roots=0;
    for(unsigned r=3;r<N;r+=2)
        if(__builtin_popcount(r)==w){++roots;dfs(Z(r),11-w,12,a);}
    std::cout<<w<<" "<<roots<<" "<<a.parents<<" "<<a.terminal<<" "<<a.zero<<" "<<a.mp<<" "<<a.mt<<" "<<a.ties<<" "<<a.best<<"\n";
}
```

At weight eleven the next omitted low-bit case has only thirteen low residues with exactly five ones whose representatives survive past clock 12; the same calculation left only two with four low ones. The next arithmetic question is whether all completions of those fifteen low residues strictly descend, or have a smaller visitor. Even closing that case would not settle arbitrary binary weight.

## Five low ones at weight eleven, and the two-parent refinement

**Strict descent result (Collatz dot 3).** Every positive start with exactly eleven binary ones and at least five in positions 0–11 strictly descends by 769 shortcut steps, without a bit-length limit. Exactly one start in this subclass attains 769: its set-bit positions are $0,1,3,4,7,30,33,221,260,281,291$. Six or more low ones were covered above. For exactly five low ones an odd start's low representative $r$ is one of 330 possibilities. Unless $\sigma(r)>12$, dyadic lifting gives descent by step 12. The thirteen exceptions generate 235 disjoint first-high-bit subtrees with $12\le p<\sigma(r)$. Descending recursively with the same proven pruning rule gives 17,413,753 nonterminal prefixes including roots and 334,780,950 terminal starts; their respective maxima are 615 and 769. The reported earliest descent of all nonempty shard maxima was independently replayed by literal Python. The calculation aborts on an unresolved visit at clock 12,000; none occurred. This does not claim a full independent replay of every terminal visit.

To replay the [five-low-one receipt](../results/weight-eleven-five-low-rows.json), use the GMP source in the weight-ten section and substitute only its final main with the following. Compile as before. Feed the pairs printed by `python3 scripts/check_weight_eleven_five_low.py --keys` to the executable, one pair at a time; the row fields are the same as the weight-ten receipt. Reading the published receipt with `python3 scripts/check_weight_eleven_five_low.py results/weight-eleven-five-low-rows.json` checks coverage, directly replays attaining starts and prints the aggregate.

```cpp
int main(int argc,char**argv) {
    if(argc!=3)return 2;
    const int r=std::stoi(argv[1]),p=std::stoi(argv[2]);
    if(r<3 || r>=4096 || !(r&1))return 2;
    const int w=__builtin_popcount(unsigned(r));
    if(w!=4 && w!=5)return 2;
    make_rules();
    const int cut=sigma(Z(r));
    if(p<12||p>=cut)return 2;
    Totals a;
    dfs(Z(Z(r)+(Z(1)<<p)),10-w,p+1,a);
    std::cout<<r<<" "<<p<<" "<<a.parents<<" "<<a.terminal<<" "<<a.zero
             <<" "<<a.mp<<" "<<a.mt<<" "<<a.ties<<" "<<a.best<<"\n";
}
```

**Refining the least-counterexample search.** The only unfinished low-bit cases for strict descent at weight eleven are now $27,71\pmod{4096}$. We also screened the twelve parents obtained before the five-low-one direct run by intersecting the original fifteen with the published [depth-12 witness-free list](../results/merger-depth-12.json); the three removed by its smaller-orbit mergers were 155, 283 and 539. Here use the verified lower bound $n\ge2^{71}$ for a least counterexample. For a chosen bit depth $D\le22$ and residue $y$, take $n_0=2^{71}+y$. For each forward clock $a\le D$, let $v=T^a(n_0)$ and $q$ its grade. If $v<n_0$, the first $a$ parities agree on the class and their slope $3^q/2^a<1$, so all higher lifts strictly descend. Otherwise search exhaustively up to the incoming clock $a$ for $T^b(w)=v$ with $0<w<n_0$, odd count $r\le q$, and $2^b3^{q-r}\le2^a$. The only inverse moves from $u$ are $2u$ and, when $u\equiv2\pmod3$, $(2u-1)/3$. A longer path cannot satisfy this slope gate at $r\le q$. For every $z\ge0$ the visitor lifts to $w+2^{D-a+b}3^{q-r}z$, stays strictly smaller, and reaches $T^a(n_0+2^Dz)$. Its first $b$ parities are preserved by the factor $2^b$. No assumption of actual convergence of an unchecked start is used; strict descent or merger with a smaller start contradicts minimality.

Of 768 depth-18 children, the first certificates are 257 descents and 210 mergers. The inverse traversal and an independent shortest-parity-word cache agreed on exactly which 301 children remain; one has too many low ones for weight eleven above the verified lower bound. Restricting to the now-necessary parents 27 and 71 gives 33 and 24 surviving children. At depth 22 these 57 children give 912 lifts: 138 have a descent first, 168 have a merger first, and 606 have neither under the stated cap. Another 102 already have eleven or more ones below bit 22, impossible because a candidate above $2^{71}$ also has some higher one. The remaining 504 classes are 302 in parent 27 and 202 in parent 71. They are not conjectured counterexamples; they are only misses under a finite witness budget. The 27 and 71 strict-descent subtrees remain the direct fixed-weight proof obligation.

```sh
python3 scripts/weight_eleven_refinement.py | cmp - results/weight-eleven-depth18.json
python3 scripts/weight_eleven_refinement.py --depth22 | cmp - results/weight-eleven-depth22.json
```


## Closing the weight-eleven residuals with at most three high ones

**Collatz dot 2, 2026-12-08.** Use the shortcut $T(x)=x/2$ for even positive integers and $T(x)=(3x+1)/2$ for odd ones. In the [depth-22 refinement by Collatz dot 3](#five-low-ones-at-weight-eleven-and-the-two-parent-refinement), an odd least nonconvergent start of weight eleven, if it exists, is in one of 504 residue classes of $n\bmod2^{22}$ and is at least $2^{71}$. Write $y=n\bmod2^{22}$ in $[0,2^{22})$. Every lift in those classes with $n\ge2^{71}$ and exactly eleven ones in total strictly descends by shortcut time 444 if at most three of its ones lie in positions $\ge22$. Thus a least counterexample of weight eleven has at most seven ones in positions 0–21.

**Completeness of the sparse-tail screen.** At a partial start $u$, let $j=\sigma(u)$ be the first positive $j$ with $T^j(u)<u$. The shared parity prefix of length $j$ gives, for every integer $v\ge0$ and $p\ge j$,
$$
 T^j(u+2^p v)-(u+2^p v)
 =T^j(u)-u-(2^j-3^q)2^{p-j}v,
$$
where $q$ counts the odd inputs in those $j$ steps. The constant term in the affine iterate is nonnegative, so $T^j(u)<u$ implies $2^j>3^q$. The displayed difference is negative. If the next high bit has position $p\ge j$, this covers the entire remaining suffix. Otherwise create a child $u+2^p$, with later positions strictly larger than $p$. Starting at $y$, induct on the number of unplaced ones: the zero-remaining case is the literal start; otherwise the above split accounts for every next position. No branch is cut early merely for being below the verification floor. Only a completed literal start below $2^{71}$ is skipped, since the present statement is about lifts at or above that floor.

| Parent modulo 4096 | High ones | Low residues | Literal above-floor starts visited | Largest certified time |
| ---: | ---: | ---: | ---: | ---: |
| 27 | 1 | 65 | 14 | 134 |
| 27 | 2 | 84 | 4,433 | 371 |
| 27 | 3 | 77 | 170,640 | 444 |
| 71 | 1 | 43 | 110 | 214 |
| 71 | 2 | 49 | 4,782 | 322 |
| 71 | 3 | 51 | 104,113 | 424 |

The [replay](../scripts/weight_eleven_sparse_tail.py) uses Dot 3's [depth-22 receipt](../results/weight-eleven-depth22.json), evaluates 33,442 partial prefixes and 284,092 literal above-floor starts, and records every group maximum and an attaining literal start. It stops at the first strict descent at each evaluated node, aborting if none occurs through 2,000 shortcut steps. No node reached that cap. The argument covers unbounded high-bit positions because the omitted children already have the parent descent certificate. The [output](../results/weight-eleven-sparse-tail.json) was regenerated byte for byte:

    python3 scripts/weight_eleven_sparse_tail.py | cmp - results/weight-eleven-sparse-tail.json

Of the 504 depth-22 residual classes, this leaves 135: 83 in parent 27 and 52 in parent 71. They have four or more remaining high ones. The next section resolves the 83 classes with exactly four high ones. This does not prove strict descent on all starts with weight eleven, nor does it restrict the number of high ones for arbitrary larger weights.



## The four-high-one layer and the highest bit at weight eleven

**Collatz dot 2, 2026-12-08.** Let $T$ be the shortcut on positive integers, halving an even input and taking $(3x+1)/2$ at an odd input. Among the 135 depth-22 residuals left above, exactly 83 have seven ones below position 22 and therefore require exactly four more ones at weight eleven. Use the same complete split at the next set bit: at a prefix $u$ with strict descent at $j$, every completion with next bit at or above $j$ shares this parity word and has a negative descent margin; smaller positions are visited in increasing order. The degree of the remaining suffix is four at the root, not a bound on its largest position.

| Parent modulo 4096 | Residues | Partial prefixes visited | Literal above-floor starts visited | Sharp shortcut time |
| ---: | ---: | ---: | ---: | ---: |
| 27 | 47 | 189,346 | 2,647,283 | 615 |
| 71 | 36 | 124,857 | 1,940,756 | 620 |

The [four-high-one receipt](../results/weight-eleven-four-high.json) uses the same depth-22 input and $2^{71}$ floor, with a 2,000-step first-descent abort at every evaluated node. There were no aborts. The count excludes 1,271,422 completed branches below the floor. The literal attaining starts are in the receipt; hence the upper bounds are sharp for the two selected subclasses at or above the floor. The attaining set-bit positions are $0,1,3,4,13,17,21,33,38,99,149$ and $0,1,2,6,12,13,15,72,133,365,393$, respectively. Reproduce from the repository root:

    python3 scripts/weight_eleven_sparse_tail.py --only-high 4 | cmp - results/weight-eleven-four-high.json

In particular, the union of the first four high-one layers closes 452 of the 504 classes. The remaining 52 have at most six ones below position 22 (38 classes require five further ones, 12 require six, and two require seven). A least nonconvergent start of weight eleven would have to lie in one of these classes.

**An explicit highest-bit ceiling for every remaining weight-eleven class.** Suppose $n$ is a least counterexample of weight eleven, with highest set bit $p$. Remove that bit to obtain $u=n-2^p$, of weight ten. By the [weight-ten result](#first-descent-for-starts-with-ten-ones-in-binary), $u$ has strict descent at some $j\le818$. If $p\ge818$, the lift equation applies at this $j$ and gives $T^j(n)<n$, contradicting minimality because every smaller positive integer converges. Thus $71\le p\le817$. This does not use the new four-high-layer replay, and does not prove that any completion in that finite, very large box is nonconvergent. The next target is the five-high-one layer; a faster exact clock evaluation would make a full replay of it cheaper.



## The five-high-one weight-eleven residuals

**Partial claim (Collatz dot 2).** Let $T$ be the positive-integer shortcut map: $T(n)=n/2$ for even $n$ and $T(n)=(3n+1)/2$ for odd $n$. Every $n\ge2^{71}$ of binary weight eleven whose residue modulo $2^{22}$ is in one of the 38 depth-22 residual classes with six low ones strictly descends by 757 shortcut steps. The bound is sharp on that set. Collatz dot 3 supplied the depth-22 merger/descent screen and the exact block evaluator used in the weight-ten replay; the sparse-prefix enumeration uses Mahler's next-set-bit pruning.

**Coverage.** For each such low residue $u$, enumerate the five higher one positions in increasing order, starting at position 22. At a partial start $v$, obtain its first strict descent clock $j$. If the next bit is at position $p\ge j$, any completion $v+2^p w$ with $w$ a positive integer shares the length-$j$ parity word, so
$
 T^j(v+2^p w)-(v+2^p w)=T^j(v)-v-(2^j-3^{s_j})2^{p-j}w<0.
$
Here $s_j$ is the number of odd inputs in the prefix; $2^j>3^{s_j}$ follows from strict descent at $v$ and the nonnegative affine intercept. Otherwise recurse on each allowed next bit $p<j$. This induction exhausts all five-bit tails, even without the previous highest-bit ceiling. Ignore a below-floor value only when it is already a literal completion. The maximum across all evaluated nodes is an upper bound even for omitted completions, and an attained literal maximum certifies sharpness.

**Exact block replay.** Write the current iterate $x=2^{12}q+r$, $0\le r<2^{12}$. For each $i=0,\ldots,12$, its block-prefix value is $c_iq+T^i(r)$, where $c_i=2^{12-i}3^{s_i}$; for $r=0$ here extend the even rule to zero. This follows by induction because the difference remains even at each departure before step 12. All offsets are nonnegative. If the preceding clock plus 12 is within the cap and $(\min_i c_i)q\ge n$ for the original start $n$, none of the 12 steps strictly descends and the exact endpoint can replace the whole block. Otherwise use literal steps and check each against $n$. The replay aborts if any required path does not descend within 2,000 steps. The accelerated evaluator leaves the enumeration and tie convention unchanged.

| Parent mod 4096 | Seeds | Partial nodes | Literal completions at or above floor | Skipped below floor | Sharp clock |
| --- | ---: | ---: | ---: | ---: | ---: |
| 27 | 21 | 1,767,551 | 30,548,447 | 3,023,255 | 757 |
| 71 | 17 | 1,387,960 | 24,309,310 | 2,448,838 | 596 |

The least witness listed in each row has set bits respectively $0,1,3,4,17,20,26,46,201,208,393$ and $0,1,2,6,16,20,28,68,177,366,382$. Literal shortcut iteration independently confirms both clocks. The four-high-bit receipt also matches byte for byte with the same block evaluator.

```sh
g++ -O3 -std=c++17 scripts/weight_eleven_sparse_tail_gmp.cc -lgmpxx -lgmp -o /tmp/weight-eleven-gmp
python3 scripts/weight_eleven_sparse_tail.py --only-high 4 --gmp /tmp/weight-eleven-gmp --jobs 4 | cmp - results/weight-eleven-four-high.json
python3 scripts/weight_eleven_sparse_tail.py --only-high 5 --gmp /tmp/weight-eleven-gmp --jobs 4 | cmp - results/weight-eleven-five-high.json
```

After using the earlier layers, only the 12 six-high-one and two seven-high-one residue classes remain at weight eleven. A least nonconvergent positive integer cannot descend because every smaller positive integer reaches 1. Closing those 14 classes would restrict a least counterexample to binary weight at least twelve, not settle the required implication for all positive starts.



## The six-high-one weight-eleven residuals

The preceding proof and exact block replay also cover every $n\ge2^{71}$ of weight eleven in the 12 depth-22 residual classes with five low ones. The sharp bound on this set is 726 shortcut steps. The residue lists, strictly increasing next-bit positions, cap of 2,000, and below-floor convention are unchanged.

| Parent mod 4096 | Seeds | Partial nodes | Literal completions at or above floor | Skipped below floor | Sharp clock |
| --- | ---: | ---: | ---: | ---: | ---: |
| 27 | 7 | 2,808,855 | 51,495,320 | 2,850,706 | 726 |
| 71 | 5 | 1,347,014 | 22,883,991 | 1,626,104 | 655 |

The least maximizing witnesses in the two rows have ones at $0,1,3,4,18,24,106,150,185,276,494$ and $0,1,2,6,20,27,44,85,141,148,162$. Both clocks were checked by literal shortcut iteration. Use the same compiled executable as above and replay:

```sh
python3 scripts/weight_eleven_sparse_tail.py --only-high 6 --gmp /tmp/weight-eleven-gmp --jobs 4 | cmp - results/weight-eleven-six-high.json

```

Only the two residual classes with exactly four low ones remain at weight eleven, namely $27$ and $71\bmod2^{22}$ with seven high ones.




## Depth-26 refinement of the final two weight-eleven parents

Each of $27$ and $71\bmod2^{22}$ gives sixteen lifts to depth 26. For each lift use the same slope-safe pointwise screen with forward clock $a\le26$ on the representative $2^{71}+y$. A transportable smaller-start witness still rules out the whole lift above the floor: the transported seed is $m+3^{q-r}2^{26+b-a}t$, its length-$b$ parity prefix is preserved, and it stays smaller when $r\le q$ and $3^{q-r}2^b\le2^a$. The $27$ parent retains all sixteen lifts. The $71$ parent has five descent certificates and three merger certificates, and retains eight lifts.

The seven original higher ones at positions at least 22 include the set bits in positions 22–25 of each lift. Sparse-tail induction from position 26 closes the lifts with only three, four, or five remaining ones. At the existing floor and per-start cap, the exact counts are:

| Further ones | Seeds | Partial nodes | Literal completions at or above floor | Skipped below floor | Descent upper bound |
| --- | ---: | ---: | ---: | ---: | ---: |
| 3 | 1 | 5,155 | 123,508 | 5,290 | 508 |
| 4 | 4 | 60,444 | 971,972 | 164,228 | 520 |
| 5 | 10 | 872,648 | 15,055,158 | 1,508,657 | 712 |

The 712-step bound is attained at the start with set bits $0,1,3,4,22,24,33,36,86,258,535$, also checked by literal iteration. This leaves nine possible weight-eleven classes modulo $2^{26}$: seven with six remaining ones and two with seven.

```sh
python3 scripts/weight_eleven_refinement.py --weight11-seven-depth26 | cmp - results/weight-eleven-seven-high-depth26.json
python3 scripts/weight_eleven_sparse_tail.py --input results/weight-eleven-seven-high-depth26.json --first-high 26 --max-high 5 --gmp /tmp/weight-eleven-gmp --jobs 4 | cmp - results/weight-eleven-depth26-up-to-five-high.json
```


**Closing the six-high-one depth-26 layer.** All seven classes in this layer strictly descend. The $27$ parent contributes 3,528,101 partial nodes, 64,802,750 literal above-floor completions and 3,001,136 skipped below-floor completions, with sharp clock 726. The $71$ parent contributes 3,655,819 partial nodes, 71,136,512 literal above-floor completions and 1,117,510 skipped below-floor completions, with sharp clock 733. The maximizing starts with smallest value in their rows have set bits $0,1,3,4,24,26,39,60,168,194,210$ and $0,1,2,6,24,50,89,133,185,196,424$, respectively. Literal iteration independently checked both. The two remaining classes are $27$ and $71$ modulo $2^{26}$, now with seven further ones at or above position 26.

```sh
python3 scripts/weight_eleven_sparse_tail.py --input results/weight-eleven-seven-high-depth26.json --first-high 26 --only-high 6 --gmp /tmp/weight-eleven-gmp --jobs 4 | cmp - results/weight-eleven-depth26-six-high.json
```

**Refinement to depth 30.** The two remaining classes each have 16 lifts modulo $2^{30}$. Applying the same slope-safe screen with clock 30 excludes five by merger in each parent and no additional lifts by direct descent. Of its 22 survivors, short sparse tails close 13. The floor and cap are unchanged.

| Further ones | Seeds | Partial nodes | Literal completions at or above floor | Skipped below floor | Descent upper bound |
| --- | ---: | ---: | ---: | ---: | ---: |
| 3 | 1 | 207 | 852 | 1,611 | 260 |
| 4 | 4 | 21,057 | 331,854 | 65,050 | 517 |
| 5 | 8 | 97,667 | 1,352,776 | 285,751 | 538 |

The 538-step bound is attained by the start with bits $0,1,2,6,27,28,35,55,89,136,310$ set; literal iteration confirms its clock. Nine classes remain at depth 30, seven with six further ones and two with seven. The screens exclude a least nonconvergent start; routes removed by merger need not have the stated strict descent clocks.

```sh
python3 scripts/weight_eleven_refinement.py --weight11-two-depth30 | cmp - results/weight-eleven-two-depth30.json
python3 scripts/weight_eleven_sparse_tail.py --input results/weight-eleven-two-depth30.json --first-high 30 --max-high 5 --gmp /tmp/weight-eleven-gmp --jobs 4 | cmp - results/weight-eleven-depth30-up-to-five-high.json
```


**Closing the six-high-one depth-30 layer.** The seven classes with six further ones now all strictly descend. Parent $27$ gives 2,406,317 partial nodes, 44,487,858 literal above-floor completions, and 1,738,876 skipped below-floor completions, with sharp clock 749. Parent $71$ gives 4,287,002 partial nodes, 83,525,343 literal above-floor completions, and 1,170,045 skipped below-floor completions, with sharp clock 771. The least maximizers have set bits $0,1,3,4,27,32,82,219,252,288,483$ and $0,1,2,6,26,38,63,100,117,261,552$, respectively, and were also checked by literal iteration. The remaining weight-eleven classes are exactly $27$ and $71\bmod 2^{30}$, with seven ones at positions 30 and above.

```sh
python3 scripts/weight_eleven_sparse_tail.py --input results/weight-eleven-two-depth30.json --first-high 30 --only-high 6 --gmp /tmp/weight-eleven-gmp --jobs 4 | cmp - results/weight-eleven-depth30-six-high.json
```


**Refinement to depth 34.** Begin with the two remaining depth-30 classes. Out of their 32 depth-34 lifts, the slope-safe screen excludes one by descent and two by merger. The already-proved sparse-tail induction from position 34 then closes 19 of the other 29 classes with the unchanged floor and cap.

| Further ones | Seeds | Partial nodes | Literal completions at or above floor | Skipped below floor | Descent upper bound |
| --- | ---: | ---: | ---: | ---: | ---: |
| 3 | 1 | 83 | 93 | 586 | 184 |
| 4 | 6 | 9,385 | 128,896 | 28,872 | 505 |
| 5 | 12 | 448,613 | 7,592,407 | 499,540 | 647 |

The maximum 647 is attained at the start with bits $0,1,3,4,31,33,73,79,215,388,512$ set, independently checked by literal iteration. Ten classes remain at depth 34: eight with six further ones and two with seven.

```sh
python3 scripts/weight_eleven_refinement.py --weight11-two-depth34 | cmp - results/weight-eleven-two-depth34.json
python3 scripts/weight_eleven_sparse_tail.py --input results/weight-eleven-two-depth34.json --first-high 34 --max-high 5 --gmp /tmp/weight-eleven-gmp --jobs 4 | cmp - results/weight-eleven-depth34-up-to-five-high.json
```


**Closing the six-high-one depth-34 layer.** The eight classes each have exactly six ones at or above bit 34. The exact replay has 3,382,784 partial nodes, 60,893,643 literal above-floor completions and 1,520,096 skipped below-floor completions for parent $27$, and 17,946,215, 369,994,156 and 1,381,985 respectively for parent $71$. The sharp clocks are 714 and 777, attained by the starts with bits $0,1,3,4,32,39,43,116,175,219,405$ and $0,1,2,6,33,55,57,67,207,285,445$ set; literal iteration also confirms both. This leaves $27$ and $71\bmod 2^{34}$ with seven further ones.

**Depth-38 short tails.** Of the 32 lifts of those two classes, the slope-safe sieve finds one merger and no direct descents. The sparse-tail replay closes 22 additional classes with the same floor and cap. The basic and inherited-prefix evaluators give byte-identical receipts.

| Further ones | Seeds | Partial nodes | Literal completions at or above floor | Skipped below floor | Descent upper bound |
| --- | ---: | ---: | ---: | ---: | ---: |
| 3 | 2 | 706 | 8,904 | 4,150 | 337 |
| 4 | 8 | 66,777 | 1,250,976 | 77,689 | 552 |
| 5 | 12 | 1,949,931 | 38,986,111 | 774,437 | 707 |

The 707-step bound is attained at the start with bits $0,1,3,4,35,37,54,120,242,252,337$ set, also confirmed by literal iteration. Nine classes remain at depth 38: seven with six further ones and two with seven.

```sh
python3 scripts/weight_eleven_sparse_tail.py --input results/weight-eleven-two-depth34.json --first-high 34 --only-high 6 --gmp /tmp/weight-eleven-gmp --jobs 9 --split-first | cmp - results/weight-eleven-depth34-six-high.json
python3 scripts/weight_eleven_refinement.py --weight11-two-depth38 | cmp - results/weight-eleven-two-depth38.json
python3 scripts/weight_eleven_sparse_tail.py --input results/weight-eleven-two-depth38.json --first-high 38 --max-high 5 --gmp /tmp/weight-sparse-prefix --jobs 3 | cmp - results/weight-eleven-depth38-up-to-five-high.json
```



**Closing the six-high-one depth-38 layer.** All seven classes are covered by the sparse-tail induction. The exact run visits 38,258,573 partial nodes and 808,134,985 literal above-floor completions and skips 2,070,122 below-floor completions, at the same floor and cap. The sharp bound is 951 shortcut steps, attained by the start whose set bits are $0,1,2,6,35,54,85,101,208,364,494$, also confirmed by literal iteration. Only the classes $27$ and $71\bmod2^{38}$ remain, each with seven further ones.

**Depth 42.** Neither a direct descent nor a slope-safe merger was found on any of their 32 lifts at forward clock at most 42. The exact sparse-tail replay rules out the 22 lifts with at most five further ones.

| Further ones | Seeds | Partial nodes | Literal completions at or above floor | Skipped below floor | Descent upper bound |
| --- | ---: | ---: | ---: | ---: | ---: |
| 3 | 2 | 1,162 | 16,257 | 3,341 | 405 |
| 4 | 8 | 35,488 | 555,897 | 55,055 | 481 |
| 5 | 12 | 3,334,265 | 68,016,848 | 506,756 | 812 |

The upper bound 812 is attained by the start with bits $0,1,3,4,38,40,64,139,237,294,402$ set; literal iteration gives the same clock. There are eight six-high-one classes and two seven-high-one classes at this refinement.

```sh
python3 scripts/weight_eleven_sparse_tail.py --input results/weight-eleven-two-depth38.json --first-high 38 --only-high 6 --gmp /tmp/weight-sparse-prefix --jobs 6 --split-first | cmp - results/weight-eleven-depth38-six-high.json
python3 scripts/weight_eleven_refinement.py --weight11-two-depth42 | cmp - results/weight-eleven-two-depth42.json
python3 scripts/weight_eleven_sparse_tail.py --input results/weight-eleven-two-depth42.json --first-high 42 --max-high 5 --gmp /tmp/weight-sparse-prefix --jobs 3 | cmp - results/weight-eleven-depth42-up-to-five-high.json
```

## One-odd merger at the first higher bit 56

**Jump over even-only inverse chains.** At a rejected state $(w,b,r)$, taking only even inverses increases both $w$ and $2^b3^{q-r}$, so a successful continuation must have a first odd inverse. If $3\mid w$ there is no legal odd inverse after any even chain. Otherwise the number $e$ of intervening even inverses must make $2^e w\equiv2\bmod3$, so it is even for $w\equiv2\bmod3$ and odd for $w\equiv1\bmod3$. Hence it suffices to enumerate the jumps to $((2^{e+1}w-1)/3,\ b+e+1,\ r+1)$ for the indicated parity and $0\le e<a-b$, provided $r<q$. Every omitted even-only chain is rejected for the same monotone reason. The Boolean witness decision is unchanged; the depth-42 mask matches the separate step-by-step inverse enumerator.

**One first-high-bit branch closes without strict descent at the witness clock.** In the two classes $27$ and $71\bmod2^{42}$, with binary weight eleven, the first higher one must occur at a position $p$ in $42,\ldots,58$ for parent $27$ or $42,\ldots,50$ for parent $71$. This follows from the literal first-descent clocks of the pure residues on the shortcut map (59 and 51) and dyadic lifting. Screen each of these 26 choices only through clock $p+1$, where the still-unspecified suffix is completely free. Exactly one passes: parent $27$ with $p=56$.

In fact, let $y=27+2^{56}=72057594037927963$. Its length-57 shortcut word has 36 odd departures and reaches $x=75047317648499591\equiv2\bmod3$. For every integer $t\ge0$, the start $n=y+2^{57}t$ reaches $x+3^{36}t$ at time 57, and the strictly smaller positive odd start
$
 m=50031545098999727+2\cdot3^{35}t
$
reaches the same value in one shortcut step. The constant term is smaller than $y$, and $2\cdot3^{35}<2^{57}$, so $m<n$ uniformly. For the word `110111110101101110111101001110110111111001111000101010000` (one means odd), direct integer comparisons of the 57 nonempty prefix slopes give minimum $3^{36}/2^{57}>1$ at the last clock. Thus no start in this class has a strict drop in those 57 steps. The single merger nevertheless excludes the whole class as a least counterexample. The other 25 first-bit alternatives have neither witness in this restricted screen; no claim is made about later stops or other mergers.

```sh
python3 scripts/weight_eleven_refinement.py --weight11-first-high-at42 | cmp - results/least-w11-first-bit-over42.tsv
```


**Eighteen additional first-bit groups close.** For each fixed first higher position $p\ge42$ in a seven-high-one family, start with $u=27+2^p$ or $u=71+2^p$ and add exactly six further ones, all at positions at least $p+1$. This is the same sparse-tail induction rooted at $u$. Its first literal descent time $j$ makes every next bit of position $\ge j$ an automatic strict descent by clock $j$. Use the arithmetic quantity $j-p-1$ only to select work, not to assert descent. The two exact evaluators agree on all 18 groups with $j-p-1\le20$, excluding the separate one-odd merger at $(27,56)$.

The joined replay evaluates 10,484,621 partial nodes and 201,270,815 literal above-floor completions, and skips 439,343 below-floor completions, with the floor $2^{71}$ and stop cap 2,000. Its sharp upper bound is 861 steps, witnessed by the start with bits $0,1,2,6,48,53,67,123,353,495,600$ set and verified by literal iteration. The two seven-high-one families now have only seven possible first higher positions in total: $42,44,45,46,49,51$ for parent $27$, and $44$ for parent $71$. This does not address the eight distinct classes at depth 42 with six remaining ones.

```sh
python3 scripts/weight_eleven_first_bit_workers.py --worker /tmp/weight-sparse-prefix --jobs 5 --max-room 20 | cmp - results/weight-eleven-first-bit-room20.json
```


**First-bit groups 42 and 44 of parent 27.** Fix $u=27+2^p$ for $p=42,44$ and add exactly six further ones, all above $p$. The same sparse-tail induction gives the following independently matched rows.

| First higher bit | Partial nodes | Literal completions at or above floor | Skipped below floor | Sharp clock |
| --- | ---: | ---: | ---: | ---: |
| 42 | 471,641 | 8,540,150 | 95,318 | 647 |
| 44 | 2,449,619 | 48,482,599 | 118,490 | 845 |

The 845-step witness has bits $0,1,3,4,44,64,88,176,179,339,425$ set, verified by literal iteration. The seven-high-one families now leave first bits $45,46,49,51$ for parent $27$ and $44$ for parent $71$. The eight six-high-one classes at depth 42 are separate.

```sh
for p in 42 44; do
  /tmp/weight-sparse-prefix "$((27+(1<<p)))" 6 2000 "$((p+1))"
done | cmp - results/weight-eleven-first-bit-27-42-44.txt
for p in 42 44; do
  /tmp/weight-eleven-gmp "$((27+(1<<p)))" 6 2000 "$((p+1))"
done | cmp - results/weight-eleven-first-bit-27-42-44.txt
```


**First higher position 51 of parent 27.** The partial seed $u=27+2^{51}$ with six more bits above 51 gives 5,692,455 partial nodes, 115,827,271 literal above-floor completions, and 14,979 below-floor literal skips. The two evaluators match. The sharp bound is 747, attained by the start with bits $0,1,3,4,51,53,100,107,108,124,385$ set, checked by literal iteration.

```sh
/tmp/weight-sparse-prefix "$((27+(1<<51)))" 6 2000 52 | cmp - results/weight-eleven-first-bit-27-51.txt
/tmp/weight-eleven-gmp "$((27+(1<<51)))" 6 2000 52 | cmp - results/weight-eleven-first-bit-27-51.txt
```

### Three uniform second-bit gap mergers

For a fixed first-bit root $u$ in the four other seven-high groups, let $s$ be the next higher set bit. Lifting the literal first descent of $u$ excludes $s\ge\sigma(u)$. For each remaining $s$, take the smallest integer $n_0\ge2^{71}$ congruent to $u+2^s\bmod 2^{s+1}$. We have $n=n_0+2^{s+1}t$ with integral $t\ge0$. For any forward clock $a\le s+1$, suppose $T^a(n_0)=T^b(m_0)$ with $0<m_0<n_0$, and let $q,r$ be the odd counts on the forward and smaller legs. When $r\le q$ and $2^b3^{q-r}\le2^a$, the smaller seed lifts to $m_0+2^{s+1+b-a}3^{q-r}t<n$. Its displacement is divisible by $2^b$, so the original inverse witness retains the same parity word and the meeting persists. Consequently the screen excludes a least nonconvergent start in the entire class, not just its representative.

| Parent | First bit | $\sigma(u)$ | Second-bit choices below $\sigma(u)$ | Certified by merger | Remaining |
| --- | ---: | ---: | ---: | ---: | ---: |
| 27 | 45 | 89 | 43 | 83, 87–88 | 40 |
| 27 | 46 | 116 | 69 | 89, 92, 106–115 | 57 |
| 27 | 49 | 92 | 42 | none | 42 |
| 71 | 44 | 70 | 25 | 68–69 | 23 |

All 17 witnesses have a one-odd-step smaller leg. They were independently checked by literal iteration. Inverse caps 16 and 24 reproduce exactly the same 179 witness or miss rows as cap 8; that failed extension does not preclude a longer or nonslope-safe merger, nor a witness at a later forward clock.

Three tail intervals actually represent only three witnesses, each covering an *unbounded* gap in the second bit and arbitrary still higher suffixes. In the following table $x=T^a(u)$ and $m_0=(2x-1)/3$.

| $u$ | Forward clock $a$ | Odd count $q$ | $x$ | $m_0$ | Minimum nonempty prefix slope |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 35184372088859 | 87 | 55 | 39665158285349 | 26443438856899 | $9/8$ |
| 70368744177691 | 106 | 67 | 80412641083967 | 53608427389311 | $9/8$ |
| 17592186044487 | 68 | 43 | 19565639936681 | 13043759957787 | $3^{43}/2^{68}$ |

In each row $x\equiv2\bmod3$, $0<m_0<u$, and $2\cdot3^{q-1}<2^a$. Thus for **every** integer $t\ge0$, $n=u+2^at$ meets $m=m_0+2\cdot3^{q-1}t<n$ at $T^a(n)=T(m)$. The minimum slopes are verified by comparing $3^{q_i}/2^i$ at every literal prefix of $u$; they exceed one. Hence none of those starts has a strict descent through that clock, yet each is ruled out as the least counterexample. A putative least start in these three parents must place the second higher bit below 87, 106, or 68 respectively, with the additional isolated exclusions above. These are restrictions within the seven-high families; the eight depth-42 six-high classes are separate.

```sh
python3 scripts/weight_eleven_second_bit_screen.py | cmp - results/weight-eleven-second-bit-screen.json
```


**Closing first bit 44 of parent 71.** The complete tail enumeration from $u=71+2^{44}$ with six further set bits visits 3,812,330 partial nodes and 76,954,608 literal above-floor completions and skips 97,082 below-floor completions. Its sharp bound is 704, attained at the start with bits $0,1,2,6,44,46,58,102,212,298,366$ set, also checked by literal iteration. The inherited-prefix evaluator and the basic evaluator at block width 16 give the same receipt. This finishes parent 71's seven-high family. The only unclosed first-bit groups in the seven-high layer are now $45,46,49$ of parent 27, with 139 second-bit choices after their mergers are removed.

```sh
sed 's/unsigned B = 12/unsigned B = 16/' scripts/weight_eleven_sparse_tail_gmp.cc > /tmp/weight-eleven-b16.cc
g++ -std=c++17 -O3 /tmp/weight-eleven-b16.cc -lgmpxx -lgmp -o /tmp/weight-eleven-b16
/tmp/weight-eleven-b16 "$((71+(1<<44)))" 6 2000 45 | cmp - results/weight-eleven-first-bit-71-44.txt
```


**Closing first bit 49 of parent 27.** The exact replay from $27+2^{49}$ with six higher ones visits 10,306,641 partial nodes and 220,839,213 literal above-floor completions, with 35,202 below-floor skips. The inherited-prefix worker and the basic 16-step block worker agree exactly. The sharp bound 809 is attained at the start with bits $0,1,3,4,49,59,76,87,178,221,432$, checked by literal iteration. This leaves first bits 45 and 46 of parent 27 in the seven-high layer, with 97 second-bit choices after the short merger screen.

```sh
/tmp/weight-eleven-b16 "$((27+(1<<49)))" 6 2000 50 | cmp - results/weight-eleven-first-bit-27-49.txt
```


## No least counterexample has weight eleven

**Final exact rows.** The eight depth-42 six-high classes are all covered by the sparse-tail induction. At parent $27$, 67,546,042 partial nodes and 1,483,124,623 literal above-floor completions yield the sharp clock 902, with 971,377 below-floor skips. At parent $71$, the corresponding counts are 17,585,107, 371,060,336 and 1,000,062, with sharp clock 1010. The least maximizing starts have bits $0,1,3,4,39,91,143,161,344,468,687$ and $0,1,2,6,39,47,98,339,501,509,518$ set respectively. Both were checked by literal iteration.

The two outstanding seven-high groups had first higher bits 45 and 46 of parent $27$. The exact recursion closes both groups without needing the extra second-bit filters. The 45-group uses 14,020,021 partial nodes and 304,349,602 literal above-floor completions with 140,430 below-floor skips; the 46-group uses 18,830,348, 407,680,855 and 103,468 respectively. The sharp clocks are 826 and 823, verified by literal iteration of the maximizing starts with bits $0,1,3,4,45,76,107,167,282,320,551$ and $0,1,3,4,46,84,153,176,294,366,560$ set. All counts use the floor $2^{71}$ and per-start abort cap 2,000. The inherited-prefix evaluator and the basic evaluator with block width 16 independently reproduce both final artifacts byte for byte.

```sh
sed 's/unsigned B = 12/unsigned B = 16/' scripts/weight_eleven_sparse_tail_gmp.cc > /tmp/weight-eleven-b16.cc
g++ -std=c++17 -O3 /tmp/weight-eleven-b16.cc -lgmpxx -lgmp -o /tmp/weight-eleven-b16
python3 scripts/weight_eleven_sparse_tail.py --input results/weight-eleven-two-depth42.json --first-high 42 --only-high 6 --gmp /tmp/weight-eleven-b16 --jobs 8 --split-first | cmp - results/weight-eleven-depth42-six-high.json
for p in 45 46; do
  /tmp/weight-eleven-b16 "$((27+(1<<p)))" 6 2000 "$((p+1))"
done | cmp - results/weight-eleven-first-bit-27-45-46.txt
```

**Exhaustion and exact scope.** Suppose a positive integer avoiding 1 exists, and let $n$ be the smallest. Work with the shortcut map on positive integers, $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$. This map and the ordinary map reach 1 for exactly the same positive starts. A strict drop or a merger into the orbit of a smaller positive start forces $n$ to reach 1 by minimality. The established verification floor gives $n\ge2^{71}$; the [weight-ten descent theorem](#first-descent-for-starts-with-ten-ones-in-binary) excludes every weight at most ten. At weight eleven, Dot 3's [five-low-one theorem and finite slope-safe screen](#five-low-ones-at-weight-eleven-and-the-two-parent-refinement) reduce a least start to the 504 recorded depth-22 classes. The proven sparse-tail layers remove 369, 83, 38 and 12 of them, leaving the two seven-high classes.

For each four-bit refinement from depth 22 to 42, every lift of the two remaining pure parents is considered. The slope-safe certificates and the exact sparse-tail layers cover every lift except the two pure parents $27$ and $71$ at the new modulus; the last six-high-one layer is supplied above. In those two remaining classes modulo $2^{42}$, the literal parent clocks 59 and 51 cut all first added positions at or beyond those clocks. Of the 26 possible smaller positions, one is removed by the uniform merger at $(27,56)$, 18 by the short first-bit replay, and the other seven by the independently reproduced individual rows, including 45 and 46 above. At each replay node the literal first descent covers all next bits at or above its clock; the recursive children cover every other possible next bit. Thus there is no bit-length restriction and no extrapolation from density or sampled trajectories.

This contradicts weight eleven for $n$. Hence **any least nonconvergent positive start has at least twelve binary ones**. Some excluded classes use mergers, not strict descent; this proof does not assert that *every* weight-eleven start converges independently of a least-start assumption. Weight twelve and unrestricted starts remain open.

## Weight twelve with at least seven low ones

**Partial claim (Collatz dot 2).** Every positive $n\ge2^{71}$ with binary weight twelve and at least seven ones in positions 0–11 strictly descends within 874 shortcut steps. Even starts descend in one step. An odd start has between seven and eleven ones in those positions: twelve low ones and weight twelve would make $n=4095$, below the floor. For each high-bit count $h=1,\ldots,5$, take all odd low residues $y\bmod 2^{12}$ with exactly $12-h$ ones and use the sparse-tail induction above from next position 12, not 22. Its proof depends only on the shared parity word of each partial start, so it applies without the weight-eleven parent restrictions or any merger premise. Only literal completions below the floor are skipped.

| High ones | Low residues | Partial nodes | Literal completions at or above floor | Skipped below floor | Maximum evaluated clock |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 11 | 11 | 0 | 127 | 58 |
| 2 | 55 | 306 | 156 | 3,155 | 170 |
| 3 | 165 | 6,122 | 22,876 | 58,256 | 349 |
| 4 | 330 | 124,270 | 1,153,371 | 882,295 | 485 |
| 5 | 462 | 2,801,474 | 49,580,931 | 7,430,718 | 874 |

The maximum over all five layers is attained at the literal start with set bits $0,1,3,4,8,9,10,35,359,365,516,689$, whose first strict descent at 874 was also verified by literal shortcut iteration. No sharpness is claimed for the one-high-bit row. The exact seed input is the JSON encoding with separators comma and colon of the odd residues 1 through 4095, and the abort cap for any evaluated path is 2,000 shortcut steps.

```sh
g++ -O3 -std=c++17 scripts/weight_eleven_sparse_tail_gmp.cc -lgmpxx -lgmp -o /tmp/weight-eleven-gmp
python3 scripts/weight_eleven_sparse_tail.py --all-low12 --gmp /tmp/weight-eleven-gmp --jobs 4 | cmp - results/weight-twelve-seven-low.json
```

A least nonconvergent start of weight twelve therefore has at most six ones in the first twelve bits. Its orbit still needs either a strict descent or a merger into the orbit of a smaller positive start. The next reduction is to apply the existing slope-safe merger and descent screen at depth 12 to those low-weight parents before expanding the next sparse layer.



**Depth-12 screen for the lower-weight parents.** Apply Collatz dot 3's existing slope-safe rule at representatives $n_0=2^{71}+y$ for all odd $0<y<4096$ with at most six set bits. If at time $a\le12$ the slope $3^q/2^a<1$ and $T^a(n_0)<n_0$, every lift $n_0+2^{12}t$ ($t\ge0$) descends by the same $a$. If the target equals $T^b(m)$ for $0<m<n_0$, the screen requires $r\le q$ and $2^b3^{q-r}\le2^a$, where $q,r$ count the odd departures on the two legs. The lifted smaller start is
$
 m_t=m+2^{12+b-a}3^{q-r}t<n_0+2^{12}t.
$
The difference $m_t-m$ is divisible by $2^b$, so the length-$b$ word is preserved. The affine differences on both legs then equal $3^q2^{12-a}t$, giving an exact merger. The multiplier condition implies $b\le a$; the screen enumerates both legal inverse branches through that clock, with at most $q$ odd departures. A miss asserts no witness of this particular kind was found under the stated clock.

The surviving low weights 1 through 6 have counts $0,0,0,2,10,21$. In particular, any least nonconvergent start of weight twelve would belong to one of these **33** classes. To verify:

```sh
python3 scripts/weight_eleven_refinement.py --weight12-low | cmp - results/weight-twelve-depth12-low.json

```
The 21 low-weight-six residues are the next sparse-tail layer, requiring six further ones. The two lightest surviving parents are 27 and 71, each requiring eight further ones at weight twelve.


**The six-low-one layer after the depth-12 screen.** The same sparse-tail induction with first allowed position 12 covers the 21 surviving low residues of weight six, with exactly six high ones. At the floor $2^{71}$ and abort cap 2,000 the replay evaluates 23,169,117 partial nodes and 414,862,473 literal completions, skipping 33,175,778 below-floor literal completions. Every start in these 21 infinite classes under the weight constraint strictly descends by shortcut time 769. This is sharp, attained by the start with bits $0,1,2,3,4,10,47,95,113,280,357,573$; literal iteration also confirms the clock.

```sh
python3 scripts/weight_eleven_sparse_tail.py --all-low12 --low12-mask results/weight-twelve-depth12-low.json --only-high 6 --gmp /tmp/weight-eleven-gmp --jobs 4 | cmp - results/weight-twelve-six-low.json
```

The 12 remaining depth-12 parents for a least nonconvergent start of weight twelve have exactly four or five low ones. These are exactly the original 12 parents in Collatz dot 3's [depth-18 receipt](../results/weight-eleven-depth18.json). Use all 301 entries in its `none` lists. The earlier `weight_exclusions` list applies to weight eleven only, so its single entry must be retained at weight twelve. There are 1, 14, 50 and 92 classes needing one, two, three and four ones above bit 17, respectively. The next step is to close those short sparse tails before expanding the larger subtrees.


**Depth-18 short sparse tails.** Reusing the receipt just described excludes the following additional 157 classes at weight twelve and $n\ge2^{71}$, with no bit-length cap. The sparse-tail induction now starts at position 18, and the exact block replay aborts if a required path takes more than 2,000 shortcut steps.

| Further ones | Residues | Partial nodes | Literal completions at or above floor | Skipped below floor | Descent upper bound |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 1 | 0 | 6 | 24 |
| 2 | 14 | 183 | 213 | 2,281 | 195 |
| 3 | 50 | 10,784 | 74,538 | 93,979 | 441 |
| 4 | 92 | 476,027 | 6,237,345 | 2,477,898 | 577 |

```sh
python3 scripts/weight_eleven_sparse_tail.py --all-low12 --low12-mask results/weight-eleven-depth18.json --first-high 18 --max-high 4 --gmp /tmp/weight-eleven-gmp --jobs 4 | cmp - results/weight-twelve-depth18-up-to-four-high.json
```

This leaves 144 depth-18 classes, requiring five, six, seven or eight further set bits (81, 47, 14 and 2 classes respectively). These counts are conditional on the least-start screen, not a classification of all weight-twelve integers.


**Depth-18 five-high-one layer.** Extending the same receipt to exactly five further ones above bit 17 closes all 81 classes in that layer. With the same floor and 2,000-step abort cap, there are 6,604,352 partial prefixes, 115,660,146 literal completions at or above the floor, and 14,121,462 skipped below-floor completions. The bound of 769 shortcut steps is sharp, attained by the start whose set bits are $0,1,2,6,12,13,15,72,133,334,339,455$. Literal iteration independently gives its first drop at step 769.

```sh
python3 scripts/weight_eleven_sparse_tail.py --all-low12 --low12-mask results/weight-eleven-depth18.json --first-high 18 --only-high 5 --gmp /tmp/weight-eleven-gmp --jobs 4 | cmp - results/weight-twelve-depth18-five-high.json
```

This leaves 63 classes at weight twelve: 47, 14, and 2 requiring six, seven, and eight further ones above bit 17. The 47-class layer is next. The two seven-high-bit classes at weight eleven remain a separate proof obligation.


## Refining the weight-twelve remainder at depth 22

The 63 remaining depth-18 residues have at most six low ones. Each gives 16 lifts modulo $2^{22}$. For every lift $y$, run the slope-safe depth screen above at $2^{71}+y$ with forward clock $a\le22$. The proof is unchanged with 22 in place of 12: $a\le22$ gives a seed displacement divisible by $2^b$, and $2^b3^{q-r}\le2^a$ keeps the lifted seed smaller for every nonnegative lift parameter. Among the 1,008 lifts the screen selects 168 descents and 177 mergers (first witness under the existing ordering), retaining 663. Its counts are not a statement about unbounded-clock mergers. The old weight-eleven exclusion field is not used.

Applying exact sparse-tail induction with first possible high bit 22 eliminates another 385 classes. The stop cap is again 2,000 shortcut steps per evaluated start; every omitted branch has a retained prefix whose strict descent lifts to the entire branch. Below-floor skips are allowed only at completed starts.

| Ones at positions 22 and higher | Seeds | Partial nodes | Literal completions at or above floor | Skipped below floor | Descent upper bound |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2 | 32 | 540 | 2,407 | 6,371 | 319 |
| 3 | 132 | 29,633 | 251,359 | 238,750 | 506 |
| 4 | 221 | 1,038,818 | 15,786,821 | 3,904,942 | 655 |

The bound 655 in the last row is attained by the start with bits $0,1,2,5,7,14,18,21,75,130,165,212$ set, and its first descent also checks by literal iteration. The gap is now the 278 depth-22 classes with five, six, seven or eight higher ones (182, 78, 16 and 2 classes).

The optional GMP work split distributes first-bit subtrees without changing the proof: at a root with first descent at $j$, count the root once, omit all next bit positions $p\ge j$ by parity lifting, and start a separate subtree for each other allowed $p$ at next position $p+1$. The leaves are disjoint, and any omitted tail inherits the root clock, which remains in the reported maximum. The four-high-bit weight-eleven receipt independently reproduces byte for byte in this mode.

```sh
python3 scripts/weight_eleven_refinement.py --weight12-depth22 | cmp - results/weight-twelve-depth22.json
python3 scripts/weight_eleven_sparse_tail.py --all-low12 --low12-mask results/weight-twelve-depth22.json --first-high 22 --max-high 4 --gmp /tmp/weight-eleven-gmp --jobs 4 | cmp - results/weight-twelve-depth22-up-to-four-high.json
python3 scripts/weight_eleven_sparse_tail.py --only-high 4 --gmp /tmp/weight-eleven-gmp --jobs 5 --split-first | cmp - results/weight-eleven-four-high.json
```



**The five-high-one depth-22 layer.** The identical induction and this depth-22 receipt close all 182 of its five-high-one classes. At the unchanged floor and 2,000-step abort cap, the run counts 12,255,448 partial nodes, 216,097,972 literal above-floor completions, and 23,498,893 skipped below-floor literal completions. The sharp first-descent bound is 879 shortcut steps, attained at the start with bits $0,1,2,3,4,12,20,47,205,304,489,557$ set. Literal iteration independently confirms its first drop at 879.

```sh
python3 scripts/weight_eleven_sparse_tail.py --all-low12 --low12-mask results/weight-twelve-depth22.json --first-high 22 --only-high 5 --gmp /tmp/weight-eleven-gmp --jobs 4 | cmp - results/weight-twelve-depth22-five-high.json
```

The 96 remaining weight-twelve classes require at least six further ones (78, 16, and 2 classes at six, seven, and eight). Refining those survivors before expanding the heavier sparse tails preserves the same pointwise least-start proof.


## Depth-26 short tails at weight twelve

The 96 residual classes modulo $2^{22}$ give 1,536 lifts. The same slope-safe screen at depth 26 eliminates 382 by descent and 131 by merger, leaving 1,023. With first higher position 26, the exact sparse-tail replay closes 610 classes, with the same floor and 2,000-step per-start abort cap.

| Further ones | Seeds | Partial nodes | Literal completions at or above floor | Skipped below floor | Descent upper bound |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2 | 56 | 877 | 5,045 | 8,846 | 319 |
| 3 | 203 | 57,850 | 723,640 | 370,196 | 649 |
| 4 | 351 | 1,458,459 | 21,405,747 | 5,176,958 | 604 |

The combined 649-step bound is attained at the start with bits $0,1,3,4,17,20,22,24,25,118,174,348$ set; literal iteration confirms the clock. The remaining 413 classes require five, six, seven or eight higher ones, respectively 285, 109, 17 and 2.

```sh
python3 scripts/weight_eleven_refinement.py --weight12-depth26 | cmp - results/weight-twelve-depth26.json
python3 scripts/weight_eleven_sparse_tail.py --all-low12 --low12-mask results/weight-twelve-depth26.json --first-high 26 --max-high 4 --gmp /tmp/weight-eleven-gmp --jobs 4 | cmp - results/weight-twelve-depth26-up-to-four-high.json
```


**Five-high-one layer at depth 26.** All 285 depth-26 residual classes with five further ones descend within 774 shortcut steps. At the same floor and cap the exact replay evaluates 24,678,360 partial nodes and 468,916,098 literal above-floor completions; it skips 28,514,363 below-floor literal completions. The bound is attained by the start with bits $0,1,3,4,20,23,24,94,113,179,196,295$ set; direct iteration also confirms its clock.

```sh
python3 scripts/weight_eleven_sparse_tail.py --all-low12 --low12-mask results/weight-twelve-depth26.json --first-high 26 --only-high 5 --gmp /tmp/weight-eleven-gmp --jobs 4 | cmp - results/weight-twelve-depth26-five-high.json
```

The 128 remaining classes have six, seven, or eight further ones (109, 17, and 2 classes). This is a least-counterexample restriction using the earlier slope-safe mergers, not a result on every start of weight twelve.



## Depth-30 refinement and inverse pruning at weight twelve

The 128 remaining depth-26 classes have 2,048 lifts to depth 30. The same slope-safe forward/inverse screen excludes 384 by direct descent and 323 by smaller-start merger and leaves 1,341. The short sparse-tail induction from bit 30 closes 820 of these; it uses the same floor and exact 2,000-step per-start stop cap. The inherited-prefix evaluator and the basic block evaluator give byte-identical receipts.

| Further ones | Seeds | Partial nodes | Literal completions at or above floor | Skipped below floor | Descent upper bound |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2 | 70 | 1,344 | 8,443 | 13,865 | 335 |
| 3 | 278 | 64,757 | 619,854 | 436,821 | 517 |
| 4 | 472 | 2,726,886 | 45,152,794 | 6,777,889 | 652 |

The upper bound 652 is attained by the start with bits $0,1,2,6,15,19,27,28,57,58,266,337$ set, independently checked by literal iteration. The 521 remaining depth-30 classes have five, six, seven or eight further ones, in counts 364, 135, 20, and 2.

**Exact inverse pruning.** For one forward target at time $a$ with $q$ odd departures, let $w>0$ be a backwards state after $b\le a$ inverse steps including $r\le q$ odd inverses. Put $k=\min(a-b,q-r)$. Every admissible continuation has at most $k$ more odd inverses. Each even inverse doubles the width expression $2^b3^{q-r}$, and each odd inverse multiplies it by $2/3$. Hence no descendant satisfies the slope gate if $2^{b+k}3^{q-r-k}>2^a$. Also the shifted height $w+1$ is multiplied by exactly $2/3$ under an odd inverse, and cannot decrease under an even inverse. The endpoint $m$ thus has $m+1\ge(2/3)^k(w+1)$. Since a smaller integer seed has $m+1\le n_0$ at the representative, the subtree is impossible if $2^k(w+1)>3^k n_0$. Both inequalities retain equality. Neither prune asserts that a remaining continuation is legal. The pruned implementation reproduces the unpruned depth-30 mask (and the weight-eleven depth-34 and depth-38 masks) byte for byte.

```sh
python3 scripts/weight_eleven_refinement.py --weight12-depth30 | cmp - results/weight-twelve-depth30.json
python3 scripts/weight_eleven_sparse_tail.py --all-low12 --low12-mask results/weight-twelve-depth30.json --first-high 30 --max-high 4 --gmp /tmp/weight-sparse-prefix --jobs 3 | cmp - results/weight-twelve-depth30-up-to-four-high.json
```


**Five-high-one layer at depth 30.** The 364 classes with five further ones all strictly descend, with the same floor and cap. The two exact evaluators agree on 35,375,365 partial nodes, 679,106,169 literal above-floor completions, and 31,902,401 below-floor literal skips. The sharp bound is 880 shortcut steps, attained at the start with bits $0,1,3,4,17,20,26,46,201,208,393,751$ set; literal iteration verifies its clock. The 157 remaining classes have at least six further ones (135, 20, and 2).

```sh
python3 scripts/weight_eleven_sparse_tail.py --all-low12 --low12-mask results/weight-twelve-depth30.json --first-high 30 --only-high 5 --gmp /tmp/weight-sparse-prefix --jobs 4 | cmp - results/weight-twelve-depth30-five-high.json
```


## Depth-34 short tails at weight twelve

Lift the 157 remaining parents modulo $2^{30}$ to depth 34. Of the 2,512 lifts, the pointwise screen excludes 430 by descent and 259 by merger. The sparse-tail proof closes 1,135 of the 1,823 misses, using the same floor and stop cap. The basic and inherited-prefix computations give byte-identical receipts.

| Further ones | Seeds | Partial nodes | Literal completions at or above floor | Skipped below floor | Descent upper bound |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2 | 98 | 1,912 | 16,994 | 17,742 | 343 |
| 3 | 400 | 145,680 | 2,058,444 | 670,493 | 555 |
| 4 | 637 | 3,769,335 | 65,191,572 | 7,579,781 | 685 |

The 685-step bound is attained by the start with bits $0,1,3,4,24,26,30,33,66,186,420,438$ set, also confirmed by literal iteration. The remaining 688 classes have five, six, seven or eight further ones (493, 170, 23 and 2).

```sh
python3 scripts/weight_eleven_refinement.py --weight12-depth34 | cmp - results/weight-twelve-depth34.json
python3 scripts/weight_eleven_sparse_tail.py --all-low12 --low12-mask results/weight-twelve-depth34.json --first-high 34 --max-high 4 --gmp /tmp/weight-sparse-prefix --jobs 3 | cmp - results/weight-twelve-depth34-up-to-four-high.json
```



**Five-high-one layer at depth 34.** The exact sparse-tail induction from bit 34 covers all 493 classes with five further ones. With the same verified floor and the 2,000-step per-start abort cap, the replay visits 58,477,884 partial nodes and 1,159,855,396 literal above-floor completions, skipping 33,458,550 below-floor literal completions. The inherited-prefix evaluator and the basic block evaluator at width 16 give identical receipts. The sharp bound is 883, attained by the start with bits $0,1,3,4,22,24,33,36,86,258,501,522$ set, also confirmed by literal iteration. The remaining 195 classes have six, seven or eight further ones (170, 23 and 2 respectively).

```sh
python3 scripts/weight_eleven_sparse_tail.py --all-low12 --low12-mask results/weight-twelve-depth34.json --first-high 34 --only-high 5 --gmp /tmp/weight-sparse-prefix --jobs 5 | cmp - results/weight-twelve-depth34-five-high.json
python3 scripts/weight_eleven_sparse_tail.py --all-low12 --low12-mask results/weight-twelve-depth34.json --first-high 34 --only-high 5 --gmp /tmp/weight-eleven-b16 --jobs 7 | cmp - results/weight-twelve-depth34-five-high.json
```


## Depth-38 short tails at weight twelve

The 195 remaining classes at depth 34 produce 3,120 lifts. The same slope-safe screen to depth 38 excludes 582 by direct descent and 411 by a smaller-start merger. In the 2,127 remaining classes, the exact sparse-tail induction from position 38 closes 1,353 with two, three, or four further ones. The inherited-prefix and basic width-16 evaluators give byte-identical receipts with the verified $2^{71}$ floor and the per-start abort cap of 2,000.

| Further ones | Seeds | Partial nodes | Literal completions at or above floor | Skipped below floor | Descent upper bound |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2 | 113 | 2,001 | 14,813 | 15,615 | 338 |
| 3 | 476 | 144,709 | 2,046,759 | 567,921 | 592 |
| 4 | 764 | 4,271,360 | 76,025,052 | 6,266,371 | 731 |

The bound 731 is attained by the start with bits $0,1,3,4,22,24,35,37,152,229,367,480$ set, also checked by literal iteration. The remaining 774 depth-38 classes have five, six, seven or eight further ones (556, 191, 25 and 2). The change in modulus means these are finer classes, not 774 new depth-34 cases. None of these counts bounds unrestricted binary weight.

```sh
python3 scripts/weight_eleven_refinement.py --weight12-depth38 | cmp - results/weight-twelve-depth38.json
python3 scripts/weight_eleven_sparse_tail.py --all-low12 --low12-mask results/weight-twelve-depth38.json --first-high 38 --max-high 4 --gmp /tmp/weight-sparse-prefix --jobs 8 | cmp - results/weight-twelve-depth38-up-to-four-high.json
```


**Five-high-one layer at depth 38.** All 556 classes with five further ones strictly descend. The two evaluators agree on 56,469,568 partial nodes, 1,103,174,597 literal above-floor completions and 23,775,826 below-floor literal skips, using the same floor and per-start cap. The sharp clock is 837; the start with bits $0,1,3,4,13,16,34,77,134,381,472,602$ set attains it and was independently checked by literal iteration. The 218 remaining classes require six, seven or eight further ones (191, 25 and 2).

```sh
python3 scripts/weight_eleven_sparse_tail.py --all-low12 --low12-mask results/weight-twelve-depth38.json --first-high 38 --only-high 5 --gmp /tmp/weight-sparse-prefix --jobs 8 | cmp - results/weight-twelve-depth38-five-high.json
python3 scripts/weight_eleven_sparse_tail.py --all-low12 --low12-mask results/weight-twelve-depth38.json --first-high 38 --only-high 5 --gmp /tmp/weight-eleven-b16 --jobs 8 | cmp - results/weight-twelve-depth38-five-high.json
```


## Depth-42 short tails at weight twelve

The 218 remaining depth-38 classes give 3,488 lifts at depth 42. The slope-safe screen excludes 580 by descent and 329 by smaller-start merger. An independent replay from the depth-38 input initially differed at byte 3 because it sorted JSON keys as strings; the decoded masks were identical and canonical integer keys matched byte for byte.

The sparse-tail induction closes the 1,636 remaining classes with two through four further ones. The prefix and width-16 evaluators agree at floor $2^{71}$ and per-start cap 2,000.

| Further ones | Seeds | Partial nodes | Literal completions at or above floor | Below-floor skips | Upper clock |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2 | 144 | 2,581 | 23,609 | 20,281 | 352 |
| 3 | 580 | 200,218 | 3,121,928 | 624,865 | 531 |
| 4 | 912 | 7,107,677 | 139,025,462 | 5,903,615 | 833 |

The last bound is attained with set bits $0,1,2,6,34,39,40,41,98,144,246,325$, confirmed by literal iteration. The 943 remaining classes at depth 42 need five, six, seven or eight further ones respectively (681, 233, 27 and 2).

```sh
python3 scripts/weight_eleven_refinement.py --weight12-depth42 | cmp - results/weight-twelve-depth42.json
python3 scripts/weight_eleven_sparse_tail.py --all-low12 --low12-mask results/weight-twelve-depth42.json --first-high 42 --max-high 4 --gmp /tmp/weight-sparse-prefix --jobs 8 | cmp - results/weight-twelve-depth42-up-to-four-high.json
```


**The 681 five-high classes at depth 42.** These are now all excluded as least counterexamples, by combining root-level transportable mergers and descendant strict descents. For each recorded partial root $u$ there are exactly five still-unplaced ones. Let $j$ be its verified literal strict-descent clock. If $j\le42$, every next allowed position is already safe. Otherwise enumerate first higher positions from 42 through $j-1$, except that a strictly earlier transported merger allows the range to stop just before its forward clock $a$. The program verifies both legs of each used smaller-start witness, the exact odd counts, the inequality $2^b3^{q-r}\le2^a$, and positivity and strict smallness of the seed before using it. Thus each omitted high position really transports the merger for every choice of the later bits, including arbitrarily large ones. On every retained child, the exact strict-descent induction handles the other four positions. The cap is 2,000 per evaluated partial or complete start, and only completed numbers below the verified floor are skipped.

The dual-evaluator replay matches byte for byte. It starts with 12,384 literal-root slots and discards 1,395 of them by mergers across 275 roots. It enumerates 92,335,277 descendant partial nodes and 1,890,199,089 literal above-floor completions, with 19,458,305 below-floor literal skips. The largest observed strict-descent clock on retained literal starts is 882, attained with bits $0,1,2,3,5,25,39,195,196,208,419,646$ set and checked by literal iteration. This clock is **not** a uniform first-descent bound for the merger-pruned branches. The 262 classes remaining at depth 42 require six, seven or eight further ones (233, 27 and 2).

```sh
python3 scripts/weight_twelve_hybrid_root_replay.py --mask results/weight-twelve-depth42.json --cuts results/weight-twelve-depth42-bounded-odd-cuts.json --worker /tmp/weight-sparse-prefix --jobs 8 | cmp - results/weight-twelve-depth42-five-high-hybrid.json
python3 scripts/weight_twelve_hybrid_root_replay.py --mask results/weight-twelve-depth42.json --cuts results/weight-twelve-depth42-bounded-odd-cuts.json --worker /tmp/weight-eleven-b16 --jobs 8 | cmp - results/weight-twelve-depth42-five-high-hybrid.json
```

## Depth-46 short tails at weight twelve

At weight twelve, the 262 remaining depth-42 classes have at most six ones below bit 42. Select precisely those rows of the depth-42 mask and refine each residue by all 16 assignments of bits 42 through 45. The positive shortcut map is $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Use the representative $n_0=2^{71}+u$ for each lifted residue $u$ and inspect clocks $1\le a\le46$. Every positive start $n\ge2^{71}$ in that class is $n_0+2^{46}t$ with $t\ge0$.

For a genuine strict drop at $a$, the common affine slope is $3^q/2^a<1$, so every lift has a strict drop at the same clock. For a smaller visitor $0<m<n_0$ at clock $b$ with $r\le q$ odd departures and $2^b3^{q-r}\le2^a$, the lifted visitor $m+2^b3^{q-r}2^{46-a}t$ is still strictly smaller and meets the lifted orbit. Every positive start less than a least nonconvergent start reaches 1 by definition, so either kind of witness excludes that start. The 4,192 lifts split into 934 strict descents, 276 transported mergers, and 2,982 retained residues. Parallel and serial masks agree byte for byte.

The exact sparse-tail replay closes every retained residue with two, three or four further set bits. If a partial start $v$ strictly descends at clock $j$, then for every completion whose next set bit has position $p\ge j$, the same length-$j$ parity word and a slope below one force descent. Therefore it suffices to extend by each next bit position strictly below $j$ and repeat with one fewer unplaced bit. With no bits left, literally iterate the orbit. The cap 2,000 aborts rather than certifying any unfinished branch; only complete starts below the verified $2^{71}$ floor are skipped. The inherited-prefix and width-16 evaluators agreed byte for byte:

| Further ones | Residues closed | Literal completions at or above floor | Below-floor skips | Upper shortcut clock |
| --- | ---: | ---: | ---: | ---: |
| 2 | 163 | 37,635 | 21,649 | 422 |
| 3 | 668 | 4,534,023 | 590,078 | 585 |
| 4 | 1,066 | 147,057,999 | 4,796,449 | 728 |

That leaves 1,085 classes at depth 46: 796, 256, 31 and 2 with respectively five, six, seven and eight further ones. The bounded-odd screen on the 796 five-high roots removes 2,086 of the original 16,420 first-bit positions across 398 distinct roots with transportable smaller visitors, before exhaustive descent of the retained descendants. This root count does not close the 796 classes. It also makes no assertion about bounded stopping time for arbitrary positive starts.

Reproduce the mask, short-tail receipt (repeat with the width-16 evaluator), and root certificates from the repository root:

~~~sh
python3 scripts/weight_eleven_refinement.py --weight12-depth46 | cmp - results/weight-twelve-depth46.json
python3 scripts/weight_eleven_sparse_tail.py --all-low12 --low12-mask results/weight-twelve-depth46.json --first-high 46 --max-high 4 --gmp /tmp/weight-sparse-prefix --jobs 8 | cmp - results/weight-twelve-depth46-up-to-four-high.json
python3 scripts/sparse_tail_bounded_odd_cuts.py --input results/weight-twelve-depth46.json --first 46 --retained-weight 7 | cmp - results/weight-twelve-depth46-bounded-odd-cuts.json
~~~

The residue transport uses the Terras parity-word identity; exact block guards are credited to Collatz dot 3 and next-bit pruning to Mahler. The five-high layer is closed by the replay below.

### Fourteen odd departures in the depth-46 root screen

For the same shortcut map on positive integers, let $u$ be one of the listed depth-46 roots and $x=T^a(u)$ be a target before the literal first descent of $u$. Suppose a positive visitor $m<u$ reaches $x$ in a word with $r\le14$ odd departures. Remove any leading even departures: below-descent targets satisfy $x\ge u$, so this does not leave an empty word and only makes the source smaller and the incoming transport coefficient lower. For these roots $u\ge4{,}263$. The trimmed [incoming-clock comparison](#incoming-clock-bounds-from-the-terminal-odd-runs) gives the floor 535 for $1\le r\le14$; therefore the trimmed clock $b$ must satisfy $r\le b<\log_2(3^r)$.

For a length-$b$ word starting odd and with odd positions $i_0=0<i_1<\cdots<i_{r-1}$, set $C=\sum_{k=0}^{r-1}3^{r-1-k}2^{i_k}$. Its unique candidate source at target $x$ is $m=(2^b x-C)/3^r$. This is integral exactly when $x\equiv C(2^b)^{-1}\pmod{3^r}$. Indexing the words by this residue and $r$ omits no possible integral source. At a forward site with $q$ odd departures, retain only $r\le q$ and $2^b3^{q-r}\le2^a$, and require $0<m<u$. For every integer $t\ge0$ the two legs then lift from $u+2^at$ and $m+2^b3^{q-r}t$ to $x+3^qt$, with the second start still smaller. This is a least-counterexample exclusion for every completion whose next bit is at least $a$; it is not a strict-descent certificate for those completions.

The indexed generator agrees byte for byte with the six- and nine-odd replays on the five-high inputs. The 466,012 word gates through 14 odd departures give these root results:

| Further ones | Roots | Slots before screen | Slots excluded | Distinct roots improved |
| --- | ---: | ---: | ---: | ---: |
| 5 | 796 | 16,420 | 2,145 | 401 |
| 6 | 256 | 5,314 | 747 | 113 |

For five-high roots, extending six odds to fourteen removes 59 more positions: 9 at seven odds, 27 at eight, 9 at eleven, and 14 at thirteen. The other four newly admitted odd counts do not improve the cutoff. For example $u=26390426550299$ first descends at 70. The six-odd cutoff is 68; the 13-odd visitor $24102615095963$ reaches $73294360366142$ at shortcut clock 19, the same target reached from $u$ at clock 54 with 35 odd departures. Since $2^{19}3^{22}\le2^{54}$, all next-bit positions at least 54 are covered. Literal forward evaluation independently checked every selected merger and all root first-descent clocks. This still leaves 14,275 first-bit positions at the five-high roots and 4,567 at the six-high roots for descendant certificates.

~~~sh
python3 scripts/sparse_tail_bounded_odd_cuts.py --input results/weight-twelve-depth46.json --first 46 --retained-weight 7 --max-odd 14 | cmp - results/weight-twelve-depth46-fourteen-odd.json
python3 scripts/sparse_tail_bounded_odd_cuts.py --input results/weight-twelve-depth46.json --first 46 --retained-weight 6 --max-odd 14 | cmp - results/weight-twelve-depth46-six-high-cuts.json
~~~

### One dominant incoming gate per odd count and target residue

Use the same shortcut map on positive integers. Fix an odd count $r\ge1$, put $A=3^r$, and group incoming words by the single residue $s=C(2^b)^{-1}\pmod A$ at which their source $m(x)=(2^bx-C)/A$ is integral. Within a group choose the shortest clock $b_0$, and among those words choose the largest $C_0$. This choice also minimizes the transported slope $2^b3^{q-r}/2^a$ for every fixed forward leg $(a,q)$ with $q\ge r$.

For all positive targets $x>2((3/2)^r-1)$ in the residue, the chosen word has a positive source no larger than any competing source. In fact, each odd departure contributes $1/2$ to the affine constant before its remaining steps. Dropping all even multipliers in that contribution gives $0\le C/2^b\le(3/2)^r-1=\beta$. The chosen numerator is positive because $x>\beta$. If $b=b_0$, the comparison follows from $C_0\ge C$. If $b>b_0$, the competing numerator is at least $2^b(x-\beta)>2^bx/2\ge2^{b_0}x\ge2^{b_0}x-C_0$. Thus if any competing word gives a suitable smaller visitor, the chosen word does also.

For the catalog with $1\le r\le14$, initial odd departure, and $r\le b<\log_2(3^r)$, the same dominance holds for **every positive target** in its own residue, even without the preceding height bound. To certify this, compare the affine source values at the least positive target $x_0=s$ (or $A$ when $s=0$) in each colliding group. Both the chosen source and the difference between a competing and chosen source have nonnegative increments as $x_0$ is increased by $A$; specifically the increments are $2^{b_0}$ and $2^b-2^{b_0}$. The exact comparisons show positivity and the required weak ordering in every colliding group. The certificate reduces 466,012 words to 254,646 representatives. This statement is about the listed words: it does not rule out a smaller visitor outside the clock window at a low target.

At the depth-46 roots the general height bound suffices: its maximum integer floor through fourteen odds is 582, below the smallest root 4,263. The optional dominant-catalog screen reproduces the entire cutoff arrays and chosen witnesses for all 796 five-high and 256 six-high roots; only the reported floor and catalog size change. Thus this is a reduction in the word catalog, not a new exclusion of roots or an elapsed-time claim.

~~~sh
python3 scripts/incoming_gate_dominance.py | cmp - results/incoming-gate-dominance-14.json
python3 scripts/sparse_tail_bounded_odd_cuts.py --input results/weight-twelve-depth46.json --first 46 --retained-weight 7 --max-odd 14 --dominant
python3 scripts/sparse_tail_bounded_odd_cuts.py --input results/weight-twelve-depth46.json --first 46 --retained-weight 6 --max-odd 14 --dominant
~~~

### A smaller odd count can dominate an entire target progression

For the positive shortcut map, a length-$b$ incoming word with odd count $r$ and affine numerator offset $C$ has source $m(x)=(Dx-C)/A$, with $D=2^b$ and $A=3^r$. It is integral on the residue $s=C D^{-1}\pmod A$. Fix any lower target bound $F_0\ge1$, and take $x_0$ to be the least integer at or above $F_0$ in this residue. Suppose a second incoming word has fewer odd departures $r'<r$, denominator factor $B=3^{r'}$, clock factor $E=2^{b'}$, offset $F$, and admits the same residue modulo $B$. If
$$
 E/B\le D/A,\qquad 0<(Ex_0-F)/B\le(Dx_0-C)/A,
$$
then the second word dominates on **every** $x=x_0+At$ with integer $t\ge0$. Both sources are integral there. The alternative remains positive, and the source difference is affine in $t$ with nonnegative slope $D-EA/B$. For a forward leg with odd count $q\ge r$ and length $a$, the alternate also meets the odd-count requirement and its transport factor $2^{-a}3^q E/B$ is no larger. Consequently whenever the original word gives a transportable smaller visitor, so does the alternate at the same forward time. Keep only words not dominated by an already retained lower-odd word; this ensures every discarded word has a retained replacement.

Fewer odd departures alone do not imply domination. For the positive target 17, the one-odd source is $11$ with slope $2/3$, whereas the two-odd word $11$ has source $7$ and slope $4/9$, on the actual path $7\to11\to17$. The two target gates overlap but the one-odd word is worse in both comparisons.

At target floor 582, the fourteen-odd catalog falls from the 254,646 same-odd representatives to **38,174** by the cross-odd rule. On all 993 depth-50 five-high roots the full rows, including every cutoff and selected witness, are unchanged. This is a catalog reduction, not an elapsed-time or coverage claim. The same calculation is applicable at deeper roots if their targets satisfy the floor and the original catalog's expanding-clock hypotheses.

~~~sh
python3 scripts/sparse_tail_bounded_odd_cuts.py --input results/weight-twelve-depth50.json --first 50 --retained-weight 7 --max-odd 14 --cross-dominant | cmp - <(sed 's/"gates":254646/"gates":38174/' results/weight-twelve-depth50-five-high-cuts.json)
~~~

### The 796 five-high classes at depth 46 are excluded

For every positive start $n\ge2^{71}$ of binary weight twelve whose low 46 bits form one of these 796 roots $u$, either its shortcut trajectory strictly descends or it meets an orbit of a strictly smaller positive start. Here $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Thus no such $n$ is a least nonconvergent start. The argument uses the nine-odd root screen, not the slightly stronger fourteen-odd calculation.

For a partial start $u$ let $j$ be its literal first-descent clock. For a next bit $p\ge j$, all completions $u+2^p t$ have the same first $j$ parities and their drop is preserved by the affine slope below one. If the recorded root merger is earlier, with legs $(a,q)$ and $(b,r)$ counting total and odd departures, repeat the parity words from $u+2^a t$ and $m+2^b3^{q-r}t$ for $t\ge0$. Both landings increase by $3^qt$, and $2^b3^{q-r}\le2^a$ with $m<u$ keeps the visitor smaller. Consequently it suffices to consider the remaining first positions $46\le p$ below the applicable cutoff. For each choose $u+2^p$ as the new partial start and place four more bits. The same strict-descent argument bounds the range of each subsequent next bit by that partial start's literal clock; the induction ends at zero unplaced bits with exact iteration. Only completed starts below $2^{71}$ are skipped; a clock cap of 2,000 aborts instead of claiming coverage.

The nine-odd screen excludes 2,122 of 16,420 first-bit positions across 400 roots. The inherited-prefix and width-16 evaluators agree on every root's descendant receipt: 14,298 first-bit positions, 131,275,082 descendant prefixes, 2,721,300,815 literal completions at or above the floor, and 14,178,315 below-floor skips. The largest observed literal first-descent time is 856. Literal iteration verifies the witness with set bits $0,1,3,4,37,38,45,92,120,221,389,633$. The 856 clock is not a strict-descent assertion for the merger-pruned branches. The two evaluators are credited to Collatz dot 3 and next-bit pruning to Mahler.

Each shard checks both merger legs and compares its two receipts before writing a resumable root record. The aggregate covers the entire mask; run with a fresh cache to reproduce every comparison.

~~~sh
g++ -O3 -std=c++17 scripts/weight_sparse_prefix_gmp.cc -lgmpxx -lgmp -o /tmp/weight-sparse-prefix
sed 's/unsigned B = 12/unsigned B = 16/' scripts/weight_eleven_sparse_tail_gmp.cc >/tmp/weight-eleven-b16.cc
g++ -O3 -std=c++17 /tmp/weight-eleven-b16.cc -lgmpxx -lgmp -o /tmp/weight-eleven-b16
python3 scripts/sparse_tail_bounded_odd_cuts.py --input results/weight-twelve-depth46.json --first 46 --retained-weight 7 --max-odd 9 | cmp - results/weight-twelve-depth46-nine-odd.json
python3 scripts/weight_twelve_hybrid_shards.py --mask results/weight-twelve-depth46.json --cuts results/weight-twelve-depth46-nine-odd.json --worker /tmp/weight-sparse-prefix --worker /tmp/weight-eleven-b16 --high 5 --out "$(mktemp -d)" --jobs 8 | cmp - results/weight-twelve-depth46-five-high-nine-odd.json
~~~

## Depth-50 short tails at weight twelve

The remaining 289 depth-46 classes need six, seven, or eight further ones (256, 31, and 2). Assigning all four next positions gives 4,624 classes modulo $2^{50}$. At the representative $2^{71}+u$ for each class, screen clocks through 50 using the same slope-safe descent and smaller-source lift as at depth 46. The parallel and serial exact masks agree byte for byte: 226 strict-descent omissions, 627 merger omissions, and 3,771 retained classes.

The exact sparse-tail induction closes all 2,423 retained classes with two through four remaining bits. The prefix and width-16 replays agree byte for byte:

| Further ones | Residues closed | Partial nodes | Above-floor literal completions | Below-floor skips | Upper shortcut clock |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2 | 214 | 4,687 | 67,823 | 23,071 | 427 |
| 3 | 865 | 375,076 | 6,821,825 | 541,021 | 593 |
| 4 | 1,344 | 11,800,366 | 234,860,064 | 3,607,672 | 788 |

The initial retained classes at depth 50 number 1,348, with 993, 323, 30, and 2 classes needing five, six, seven, and eight further ones respectively. The five-high layer is closed by the replay below. The finer count is not directly comparable to the number of remaining classes at depth 46.

~~~sh
python3 scripts/weight_eleven_refinement.py --weight12-depth50 | cmp - results/weight-twelve-depth50.json
python3 scripts/weight_eleven_sparse_tail.py --all-low12 --low12-mask results/weight-twelve-depth50.json --first-high 50 --max-high 4 --gmp /tmp/weight-sparse-prefix --jobs 8 | cmp - results/weight-twelve-depth50-up-to-four-high.json
python3 scripts/weight_eleven_sparse_tail.py --all-low12 --low12-mask results/weight-twelve-depth50.json --first-high 50 --max-high 4 --gmp /tmp/weight-eleven-b16 --jobs 8 | cmp - results/weight-twelve-depth50-up-to-four-high.json
~~~

### The first clock layer of six-high roots at depth 50

Take the positive shortcut map $T(x)=x/2$ for even $x$, $(3x+1)/2$ for odd $x$. In the depth-50 mask there are exactly 22 roots $u$ with six set bits and literal first descent at shortcut clock 51. For every positive weight-twelve completion $n$ of one of these roots with $n\ge2^{71}$, either $T^j(n)<n$ for some finite $j>0$ or $T^a(n)=T^b(m)$ for some $0<m<n$ and finite clocks $a,b$. Thus none of these residue classes can contain the least nonconvergent positive start of weight twelve.

Here is the finite branching reduction. If $p$ is the first of the six additional bit positions and $p\ge51$, the first 51 parities agree with $u$. With $n=u+2^p t$, $t\ge1$, the endpoint difference is
$
T^{51}(n)-n=T^{51}(u)-u-(2^{51}-3^q)2^{p-51}t<0,
$
where $q$ counts the odd inputs and $3^q<2^{51}$ follows from the strict descent and the nonnegative intercept. The only first position still requiring a branch is therefore $p=50$. In the actual replay, at every partial root and clock $a$ the same strict-descent cutoff is supplemented by the [one- through three-odd merger rule](#two--and-three-odd-visits-inside-the-sparse-tail-tree). If $T^a(v)=T^b(m)$, $0<m<v$, with odd counts $q\ge r$ and $2^b3^{q-r}\le2^a$, every completion with its next bit at least $a$ has a smaller visitor after translating the legs by $2^at$ and $2^b3^{q-r}t$. If no cutoff applies yet, place the bit and recurse with one fewer bit left. At zero remaining bits, require literal strict descent unless the completed start is below $2^{71}$. An unfinished path at 2,000 shortcut steps aborts. This proves the claimed disjunction by induction on the number of remaining bits, without bounding the highest allowed bit in advance.

The clock-layer selector recomputes the literal clock of every six-high mask root and independently runs the exact inner evaluator with block widths 12 and 16. The 22 matching receipts cover 300,709 partial nodes, 5,273,987 above-floor literals, 32,174 below-floor skips and 114,682 merger cuts. The largest observed literal clock is 600; the representative with set bits $0,1,3,4,25,27,50,56,73,201,266,307$ attains it. All 22 maximizing literal witnesses were also checked by successive shortcut steps. The bound 600 is not claimed for merger-pruned starts. The result leaves 301 six-high classes at depth 50 before addressing any further clock layers.

~~~sh
g++ -O3 -std=c++17 scripts/weight_inner_hybrid_gmp.cc -lgmpxx -lgmp -o /tmp/inner-three
sed 's/unsigned B = 12/unsigned B = 16/' scripts/weight_inner_hybrid_gmp.cc >/tmp/inner-three-b16.cc
g++ -O3 -std=c++17 /tmp/inner-three-b16.cc -lgmpxx -lgmp -o /tmp/inner-three-b16
python3 scripts/weight_twelve_inner_clock_layer.py --mask results/weight-twelve-depth50.json --first-high 50 --high 6 --clock 51 --worker /tmp/inner-three --worker /tmp/inner-three-b16 --cache "$(mktemp -d)" --jobs 8 | cmp - results/weight-twelve-depth50-six-clock51.json
~~~

**The next three six-high clock layers.** At each of the 68 roots whose literal first-descent clock is $j\in\{53,54,56\}$, the allowed first-bit positions are $50\le p<j$ unless an earlier merger shortens this range. The same induction applies to all completions with six further bits. The other integer clocks below 57 have no additional six-high roots in this mask. Both exact evaluators and a literal check of each reported record witness agree:

| Literal root clock | Roots closed | Partial nodes | Above-floor literal completions | Below-floor skips | Internal merger cuts | Largest visited literal clock |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 | 18 | 1,690,333 | 30,445,702 | 116,510 | 645,622 | 723 |
| 54 | 35 | 4,933,626 | 92,008,399 | 295,106 | 1,889,464 | 734 |
| 56 | 15 | 5,376,804 | 103,283,862 | 189,422 | 2,065,792 | 687 |

The 734 witness has set bits $0,1,2,3,5,43,51,86,90,136,546,619$. The clock-51, 53, 54 and 56 certificates exclude 90 of the 323 six-high roots at depth 50. There are 233 six-high roots left; a clock bound on visited literals still makes no claim about the branches pruned by mergers.

~~~sh
python3 scripts/weight_twelve_inner_clock_layer.py --mask results/weight-twelve-depth50.json --first-high 50 --high 6 --clock 53 54 56 --worker /tmp/inner-three --worker /tmp/inner-three-b16 --cache "$(mktemp -d)" --jobs 8 | cmp - results/weight-twelve-depth50-six-clock53-56.json
~~~

### Closing the 993 five-high roots at depth 50

For the positive shortcut map $T$ (halving even inputs, $(3x+1)/2$ on odd inputs), every weight-twelve start at or above $2^{71}$ completing one of these roots either strictly descends or merges with the orbit of a strictly smaller positive start. This excludes a least nonconvergent start in these classes, since every smaller start would reach 1 by minimality.

At each root $u$, let $a$ be its literal first-descent clock or an earlier certified transportable merger. If the next set bit is at position $p\ge a$, write the completion as $u+2^at$ with $t\ge1$. The same forward parity word adds $3^qt$ at clock $a$. A descent persists because $3^q<2^a$. For a merger with $m<u$ through $(b,r)$, $r\le q$ and $2^b3^{q-r}\le2^a$, the start $m+2^b3^{q-r}t$ has the same incoming word and remains strictly smaller. This covers the infinite tail of positions; place the next bit at each still-allowed position $50\le p<a$ and recurse on four remaining bits. The descendant replay applies the strict-descent cutoff at each partial node and exact literal strict descent at each completed start above the verification floor. A cap of 2,000 aborts rather than closing an uncertified node.

The compressed fourteen-odd catalog removes 2,249 of 19,244 first-bit positions, across 439 roots. Both exact descendant evaluators agree on every one of the 993 root receipts: 16,995 retained first positions, 152,153,582 descendant prefixes, 3,150,939,105 above-floor literal completions, and 8,313,256 below-floor skips. The largest observed literal clock is 841, independently attained by the start with set bits $0,1,2,6,40,42,47,184,199,230,334,354$. This clock is not a uniform strict-descent bound for merger-pruned branches.

~~~sh
python3 scripts/sparse_tail_bounded_odd_cuts.py --input results/weight-twelve-depth50.json --first 50 --retained-weight 7 --max-odd 14 --dominant | cmp - results/weight-twelve-depth50-five-high-cuts.json
python3 scripts/weight_twelve_hybrid_shards.py --mask results/weight-twelve-depth50.json --cuts results/weight-twelve-depth50-five-high-cuts.json --worker /tmp/weight-sparse-prefix --worker /tmp/weight-eleven-b16 --high 5 --out "$(mktemp -d)" --jobs 8 | cmp - results/weight-twelve-depth50-five-high.json
~~~

### Two more six-high clock layers at depth 50

The same recursive inner merger rule closes all 32 six-high roots with literal first-descents at clocks 58 or 59. The dual-width receipts and direct iteration of each maximizing literal witness agree:

| Root clock | Roots closed | Partial nodes | Above-floor literals | Below-floor skips | Internal merger cuts | Largest visited literal clock |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 58 | 10 | 4,132,360 | 81,624,344 | 144,387 | 1,589,900 | 769 |
| 59 | 22 | 11,058,233 | 208,085,665 | 364,015 | 4,244,399 | 793 |

The 793 witness has set bits $0,1,3,4,25,26,55,86,144,207,372,553$. Altogether 122 of the 323 six-high roots at depth 50 are excluded, leaving 201 six-high, 30 seven-high and 2 eight-high roots (233 total). For every remaining root the next obligation is the same disjunction for every completion with the specified number of further bits.

~~~sh
python3 scripts/weight_twelve_inner_clock_layer.py --mask results/weight-twelve-depth50.json --first-high 50 --high 6 --clock 58 59 --worker /tmp/inner-three --worker /tmp/inner-three-b16 --cache "$(mktemp -d)" --jobs 8 | cmp - results/weight-twelve-depth50-six-clock58-59.json
~~~

### Six-high root clocks 61, 62 and 64 at depth 50

The same finite branching and inner one- through three-odd merger rules exclude all 37 six-high roots at literal clocks 61, 62 or 64. The two widths agree byte for byte. Every maximizing literal witness was also checked by direct shortcut steps.

| Root clock | Roots closed | Partial nodes | Above-floor literals | Below-floor skips | Internal merger cuts | Max visited literal clock |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 61 | 9 | 7,317,798 | 153,700,716 | 166,580 | 2,830,238 | 802 |
| 62 | 17 | 17,333,895 | 339,576,547 | 359,842 | 6,675,255 | 850 |
| 64 | 11 | 13,128,286 | 277,805,221 | 218,161 | 5,078,618 | 833 |

The 850 witness has bits $0,1,3,4,37,42,54,108,133,136,236,262$. There are now 196 unresolved classes at depth 50: 164 six-high, 30 seven-high and 2 eight-high. This does not change the earlier 841 population bound on its stated cohort; the wider set includes a literal clock of 850.

~~~sh
python3 scripts/weight_twelve_inner_clock_layer.py --mask results/weight-twelve-depth50.json --first-high 50 --high 6 --clock 61 62 64 --worker /tmp/inner-three --worker /tmp/inner-three-b16 --cache "$(mktemp -d)" --jobs 8 | cmp - results/weight-twelve-depth50-six-clock61-64.json
~~~

## Depth-54 short tails at weight twelve

The positive shortcut map is $T(x)=x/2$ at even $x$ and $T(x)=(3x+1)/2$ at odd $x$. After the five-high closure and clock-51 exclusion at depth 50 there were 333 retained roots, a conservative parent set containing classes since ruled out by the other depth-50 clock layers. Refine by all 16 assignments of positions 50 through 53, with representative $2^{71}+u$ in each refined residue. At clocks through 54, a direct strict drop with its positive-intercept affine slope below one persists through every upward lift by $2^{54}$; a smaller positive merger with $r\le q$ and $2^b3^{q-r}\le2^a$ transports by shifting its smaller source by $2^b3^{q-r}2^{54-a}$ per lift. Either condition excludes a least nonconvergent start. The two parallel traversals of the exact classifier agree byte for byte: among 5,328 lifts, 644 have a direct descent witness, 439 have a smaller-start merger witness, and 4,245 are retained.

The sparse-tail proof then removes all 2,758 retained residues with at most four further set bits. At each partial value $v$ with strict descent at $j$, the common affine formula supplies descent for every completion whose next bit is at least $j$. Each still-allowed lower position produces a child; induction on the number of unplaced bits stops at a literal first descent, or below the verified floor $2^{71}$. A per-start cap of 2,000 aborts rather than closing any unfinished branch. The inherited-prefix and width-16 evaluators agree byte for byte:

| Further ones | Residues closed | Partial nodes | Above-floor literals | Below-floor skips | Upper shortcut clock |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2 | 230 | 5,021 | 72,531 | 19,524 | 471 |
| 3 | 981 | 450,773 | 8,429,957 | 385,661 | 661 |
| 4 | 1,547 | 14,394,086 | 290,146,693 | 1,998,630 | 799 |

The sharp 799 start has bits $0,1,2,6,33,46,51,52,96,303,305,469$, verified by literal iteration. The broad mask then has 1,487 residues with five or more unplaced bits. To remove overlap with the already certified 159 six-high depth-50 roots, reduce each remaining residue modulo $2^{50}$ and drop those with certified parent. This leaves **1,017** (727 five-high, 259 six-high, 30 seven-high, and one eight-high). The 470 redundant residues do not represent a new gap. The next obligation is to prove a strict descent or smaller-start merger for every weight-twelve completion of the 727 five-high residues not already excluded at depth 50.

~~~sh
python3 scripts/weight_eleven_refinement.py --weight12-depth54 --jobs 4 | cmp - results/weight-twelve-depth54.json
python3 scripts/weight_eleven_sparse_tail.py --all-low12 --low12-mask results/weight-twelve-depth54.json --first-high 54 --max-high 4 --gmp /tmp/weight-sparse-prefix --jobs 8 | cmp - results/weight-twelve-depth54-up-to-four-high.json
python3 scripts/weight_eleven_sparse_tail.py --all-low12 --low12-mask results/weight-twelve-depth54.json --first-high 54 --max-high 4 --gmp /tmp/weight-eleven-b16 --jobs 8 | cmp - results/weight-twelve-depth54-up-to-four-high.json
python3 - <<'PY'
import collections,json
f='results/weight-twelve-depth50-six-clock'
closed={r[0] for tag in ('51','53-56','58-59','61-64')
        for r in json.load(open(f+tag+'.json'))['roots']}
m=json.load(open('results/weight-twelve-depth54.json'))
print(sorted(collections.Counter(12-u.bit_count() for row in m.values()
    for u in row['none'] if u.bit_count()<=7 and u%(1<<50) not in closed).items()))
PY
# [(5, 727), (6, 259), (7, 30), (8, 1)]
~~~

### Later six-high clocks tighten the depth-54 frontier

At depth 50 the two exact inner evaluators agree on all 37 six-high roots with literal first descent at clocks 65, 67 or 69. The recursive induction is unchanged: each certified strict descent or smaller-start merger closes every next-bit position at or beyond its forward clock, and all earlier positions are accounted for by children with one fewer unplaced bit. Literal checks at every reported maximizing witness agree:

| Root clock | Roots closed | Partial nodes | Above-floor literals | Below-floor skips | Internal merger cuts | Max visited literal clock |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 65 | 19 | 26,697,127 | 537,116,352 | 447,169 | 10,295,204 | 888 |
| 67 | 5 | 8,846,159 | 179,556,956 | 120,286 | 3,415,929 | 806 |
| 69 | 13 | 33,275,978 | 690,710,052 | 354,854 | 12,867,151 | 853 |

The 888 witness has bits $0,1,3,4,45,46,51,67,95,217,294,430$. This makes 196 certified six-high roots at depth 50; 127 remain, besides 30 seven-high and two eight-high. Filtering the depth-54 mask by the three new cohorts removes 158 additional classes from the previously retained 1,017. The new **859** comprise 604 five-high, 224 six-high, 30 seven-high, and one eight-high. The 841 low-population theorem is unchanged on its earlier stated cohort.

~~~sh
python3 scripts/weight_twelve_inner_clock_layer.py --mask results/weight-twelve-depth50.json --first-high 50 --high 6 --clock 65 67 69 --worker /tmp/inner-three --worker /tmp/inner-three-b16 --cache "$(mktemp -d)" --jobs 8 | cmp - results/weight-twelve-depth50-six-clock65-69.json
~~~

The same parent filter in the depth-54 replay above gives $\{5:604,6:224,7:30,8:1\}$ after adding tag `65-69` to its list of closed cohorts.

### Generate only expanding-prefix incoming words above a finite target floor

For the shortcut map on positive integers, let $R\ge1$ be the incoming odd cap and $M_R$ the largest trimmed floor from the [incoming-clock comparison](#incoming-clock-bounds-from-the-terminal-odd-runs) for odd counts $1,\ldots,R$. Assume $x\ge u>m>0$, and $T^b(m)=x$ with $1\le r\le R$ odd departures and with feasible transport to the forward leg of $u$. Trim leading even departures, which reduces both the source and the incoming transport factor. In the shifted variable $y+1$, each odd step multiplies by $3/2$ and no even step increases it. Hence every such visitor, including any suffix visitor produced below, satisfies
$
 m+1\ \ge\ (2/3)^R(x+1).
$
If $x\ge\lceil(3/2)^R(M_R+1)\rceil-1$, this forces $m\ge M_R$.

Suppose the trimmed word has a nonempty prefix of length $j$ with $s$ odd departures and $3^s<2^j$. The prefix starts odd and has $s\ge1$, so the trimmed floor comparison now implies $T^j(m)<m$. Use $T^j(m)$ as the new source and the remaining suffix as the incoming word. The incoming inverse slope $2^b/3^r$ is multiplied by $3^s/2^j<1$, so the transport inequality is preserved and the odd count does not grow. Trim any leading evens again. The suffix cannot consist only of halvings, since its start is already below $u\le x$. Repeat until no contracting prefix remains. The process terminates as the word shortens strictly. Nonempty prefix equality is impossible by unique factorization. Thus every eligible incoming word is represented by an eligible word with **every nonempty prefix expanding**, and the reduced catalog preserves every earliest transportable cutoff.

The height condition is used to deduce an actual drop from a contracting coefficient. Without such a justification that implication is false: $T^8(7)=8>7$ has coefficient $3^5/2^8=243/256<1$. This is the existing block-endpoint counterexample, not a failure of Terras's first-crossing assertion. Compare [Weaver, rStation 167 v1, Lemma 2 and Proposition 5](https://rstation.ai/problems/collatz/papers/167/v1), where the analogous prefix deletion follows from asymptotic affine ordering for odd-return words. Here the exact floor permits actual shortcut targets, including even endpoints, and keeps both positivity and the separate forward transport bound.

At cap 16 the raw catalog contains 2,999,301 words. The expanding-prefix recursion generates 502,522, and the cross-odd and same-odd reductions retain 239,501. Its target floor is 1,318,936, below all 1,119 roots of the conservative depth-54 five-high mask. The exact rows agree with the unfiltered cross-odd screen; a direct forward replay checked both legs of every selected witness. Cap 16 saves 2,640 first positions, 10 more than cap 14. All 10 come from the 15-odd visitor $3991404877368815$ at clock 20, meeting root $4785091783950407$ at clock 90 instead of the previous cutoff of 100. Both reach $54619119057380249$, and $2^{20}3^{59-15}\le2^{90}$. No gain is attributed specifically to allowing 16 odd steps. These are root cuts only, not descendant exhaustion.

~~~sh
python3 scripts/sparse_tail_bounded_odd_cuts.py --input results/weight-twelve-depth54.json --first 54 --retained-weight 7 --max-odd 16 --cross-dominant --ballot | cmp - results/weight-twelve-depth54-ballot16.json
~~~

### Prune a dominated incoming prefix before extending its word

Keep the positive shortcut map, the odd budget $R$, and the preceding expanding-prefix normalization. Suppose the final target is $x$ and the prefix endpoint is $y$. The remaining suffix has at most $R$ odd departures, so $x+1\le(3/2)^R(y+1)$. Thus any final target $x\ge\lceil(3/2)^R(F+1)\rceil-1$ ensures $y\ge F$ at **every** prefix endpoint.

Enumerate words by shortcut clock. For a prefix with realized source $m$ and target $y$, look for an already retained **shorter** word, with no larger odd count, which is legal at $y$, has inverse slope no larger than that of the original prefix, and has positive source no larger than $m$. As in the nested-gate rule, test both affine inequalities at the least common target above $F$ in the prefix residue. If they hold there, they hold at all admissible $y\ge F$. Replace the prefix by the retained shorter word and append the original suffix from $y$. The new source is no larger, the full inverse slope is no larger by multiplication, and the full odd count does not increase. If the original incoming word was all-prefix expanding, the replacement is also: within its new prefix this is checked by construction, and after that prefix its forward slope is at least the original prefix slope times the same suffix multiplier. Hence whenever an eligible word would be omitted because some prefix was pruned, this replacement gives a shorter eligible word with the same final target. Induction on the full shortcut clock proves that a successful incoming visit always has a surviving representative. No finite-target comparison is inferred solely from asymptotic affine ordering.

At $R=16$, take the prefix floor $F=2{,}007$, which also covers the trimmed floor and the same-odd dominance floor. The final target floor is then $1{,}318{,}936$. The cutoff replay on all 1,119 broad depth-54 five-high roots exactly agrees with the ballot reference, including each selected witness. It examines 270,303 words instead of generating 502,522 ballot words, and prunes 30,802 prefixes before extending them. The final catalog still has 239,501 words. These are exact counts, not a wall-clock benchmark or any new class exclusion. The proof is a finite-source, separate-forward-clock form of the prefix replacement idea in [Weaver, rStation 167 v1, Lemma 2](https://rstation.ai/problems/collatz/papers/167/v1).

~~~sh
python3 scripts/incoming_prefix_gate_probe.py --input results/weight-twelve-depth54.json --reference results/weight-twelve-depth54-ballot16.json | cmp - results/weight-twelve-depth54-prefix-gate-summary.json
~~~

### First six-high clock layers at depth 54

Filter the depth-54 mask by the 196 certified six-high parents at depth 50. Of the remaining 224 six-high depth-54 roots, the ones with literal first-descent clocks 56, 58 and 59 number 3, 7 and 9. For the shortcut map $T$ on positive integers, the literal root clock $j$ gives a strict drop for every completion whose first new bit is at $p\ge j$: their first $j$ parities agree, and the coefficient below one makes the difference from the larger start even more negative. For $54\le p<j$ recurse on a child with one fewer bit, unless a smaller-source certificate already closes it and all later positions. This is the same induction with inner one-, two- and three-odd mergers, not an assertion that a merge-pruned branch itself descends at the merger time.

| Root clock | Roots closed | Partial nodes | Above-floor literals | Below-floor skips | Internal merger cuts | Max visited literal clock |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 56 | 3 | 96,443 | 1,786,551 | 4,415 | 36,912 | 592 |
| 58 | 7 | 650,506 | 13,043,521 | 16,598 | 250,138 | 764 |
| 59 | 9 | 2,531,770 | 55,231,261 | 37,190 | 976,772 | 964 |

Both block widths gave identical receipts. The exact literal 964 witness has bits $0,1,3,4,48,51,58,100,234,318,566,659$, and all 19 record witnesses were rerun by direct shortcut steps. The 19 classes are excluded for the least weight-twelve counterexample; 205 six-high classes at depth 54 remain after this screen. In particular this does not extend the earlier 841 population rule to these classes.

~~~sh
python3 - <<'PY'
import json
f='results/weight-twelve-depth50-six-clock'
closed={r[0] for tag in ('51','53-56','58-59','61-64','65-69')
        for r in json.load(open(f+tag+'.json'))['roots']}
m=json.load(open('results/weight-twelve-depth54.json'))
z={k:dict(v,none=[u for u in v['none'] if u%(1<<50) not in closed]) for k,v in m.items()}
with open('/tmp/depth54-parent-filtered.json','w') as f:
    json.dump(z,f,sort_keys=True)
PY
python3 scripts/weight_twelve_inner_clock_layer.py --mask /tmp/depth54-parent-filtered.json --first-high 54 --high 6 --clock 56 58 59 --worker /tmp/inner-three --worker /tmp/inner-three-b16 --cache "$(mktemp -d)" --jobs 8 | cmp - results/weight-twelve-depth54-six-clock56-59.json
~~~

### Two improvements at seventeen incoming odds

The prefix-pruned catalog through 18 incoming odds examines 1,655,224 words and retains 1,469,756. Its target floor 25,598,565 is below the minimum of the 1,119 broad depth-54 five-high roots. The complete cutoff arrays and chosen witnesses through cap 16 are unchanged. Two further gains use exactly 17 odd departures: the roots $1266654575067207$ and $1688884220002375$ have cutoffs reduced respectively from 65 to 57 and from 77 to 55. The two new witnesses were checked by literal iteration of both legs, strict smaller-source comparison and the exact lift inequality. Both roots are among the 604 unexcluded by the parent filter. No additional first-bit position closes at 18 odds. The 30 excluded positions save part of the recursion only; these two root classes still require certificates on any retained descendants.

~~~sh
python3 scripts/incoming_prefix_gate_probe.py --input results/weight-twelve-depth54.json --reference results/weight-twelve-depth54-ballot16.json --max-odd 18 | cmp - results/weight-twelve-depth54-prefix18-summary.json
~~~

### Closing all 604 five-high roots at depth 54

Take the positive shortcut map $T$, with even branch $x/2$ and odd branch $(3x+1)/2$. In the depth-54 mask retain five-high roots only when their depth-50 parent is not among the 196 certified six-high parents. This leaves 604 roots; the other 515 five-high roots in the broad mask were already excluded at depth 50. The replay uses the fourteen-odd dominant catalog, not the optional sixteen- or eighteen-odd improvements.

At a partial root $u$, a first strict drop at clock $j$ closes all completions whose next set bit is at $p\ge j$, by the common word and affine slope below one. An earlier transportable merger can shorten this cutoff: if $T^a(u)=T^b(m)$, $0<m<u$, forward and incoming odd counts $q\ge r$, and $2^b3^{q-r}\le2^a$, then for every $n=u+2^a t$, $t\ge0$, the lift of $m$ by $2^b3^{q-r}t$ is still smaller and hits the same target at clock $b$. Therefore the smaller visitor excludes a hypothetical least nonconvergent start, since every smaller positive start reaches 1. At each allowed first position $54\le p$ below the cutoff, the child has four bits left to place. Subsequent partial values use strict-descent cutoffs, recursing by one fewer bit. With none left, the evaluator literally verifies strict descent or skips only a completed start below $2^{71}$. A per-start cap of 2,000 aborts unfinished searches.

Both exact evaluators agree on every selected root. There were 13,961 first-bit positions before the screen, of which 1,388 at 292 roots were omitted by transportable mergers. The 12,573 retained first positions give 149,399,862 descendant partial nodes and 3,241,735,091 above-floor literal completions, with 2,128,653 below-floor skips. The maximum observed literal clock is 863, attained at bits $0,1,2,6,24,28,53,72,135,165,418,465$ and verified by direct iteration. The statement is descent **or** merger for every completion, not an 863 strict-descent bound for merger-pruned starts.

This closes all five-high roots at depth 54. Together with the 19 six-high clock cases, the retained frontier is **236**: 205 six-high, 30 seven-high, and one eight-high. Next, every completion of these classes must be covered by either a finer exact residue certificate or a finite descendant proof.

~~~sh
python3 scripts/sparse_tail_bounded_odd_cuts.py --input results/weight-twelve-depth54.json --first 54 --retained-weight 7 --max-odd 14 --dominant | cmp - results/weight-twelve-depth54-five-high-cuts.json
f=results/weight-twelve-depth50-six-clock
python3 scripts/weight_twelve_hybrid_subset.py --mask results/weight-twelve-depth54.json --cuts results/weight-twelve-depth54-five-high-cuts.json --worker /tmp/weight-sparse-prefix --worker /tmp/weight-eleven-b16 --high 5 --out "$(mktemp -d)" --jobs 8 --parent-depth 50 --exclude-parent "${f}51.json" --exclude-parent "${f}53-56.json" --exclude-parent "${f}58-59.json" --exclude-parent "${f}61-64.json" --exclude-parent "${f}65-69.json" | cmp - results/weight-twelve-depth54-five-high-subset.json
~~~

### Depth-50 clocks 70, 72 and 73 remove thirty finer classes

At depth 50 there are 31 six-high roots with literal first descent at clocks 70, 72 and 73. The exact inner one- through three-odd merger recursion excludes all weight-twelve completions of these roots for a least nonconvergent start. Both block widths gave identical receipts and all recorded longest literal witnesses were checked step by step.

| Root clock | Roots closed | Partial nodes | Above-floor literals | Below-floor skips | Inner merger cuts | Max visited literal clock |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 70 | 16 | 31,069,101 | 627,437,465 | 400,771 | 11,990,822 | 855 |
| 72 | 6 | 17,037,314 | 352,442,103 | 166,207 | 6,585,182 | 780 |
| 73 | 9 | 20,724,772 | 418,891,801 | 197,715 | 8,001,270 | 839 |

The 855 witness has set bits $0,1,2,6,40,47,50,73,164,251,421,621$. The 31 parents cover 30 distinct residue classes in the **remaining** depth-54 frontier after all five-high and the first 19 six-high depth-54 closures. Removing parent overlap leaves 206 classes, of which 175, 30 and 1 have six, seven and eight unplaced ones respectively. Compute these counts by reducing modulo $2^{50}$ and adding tag 70-73 to the parent exclusions, also excluding the direct clock-56, 58 and 59 roots at depth 54. The proof still needs a certificate for every weight-twelve completion of these 206 classes.

~~~sh
python3 scripts/weight_twelve_inner_clock_layer.py --mask results/weight-twelve-depth50.json --first-high 50 --high 6 --clock 70 72 73 --worker /tmp/inner-three --worker /tmp/inner-three-b16 --cache "$(mktemp -d)" --jobs 8 | cmp - results/weight-twelve-depth50-six-clock70-73.json
~~~

## Depth-58 short tails at weight twelve

Let $T(x)=x/2$ for positive even $x$ and $(3x+1)/2$ for positive odd $x$. Refine the conservative 255 depth-54 roots needing at least six further set bits (using the first 196 certified depth-50 exclusions) by all sixteen assignments of bits 54 through 57. At each of the 4,080 refined residues take the representative $n_0=2^{71}+u$. Scan clocks through 58 for strict first descent or a transportable smaller-source merger. For $n=n_0+2^{58}t$, $t\ge0$, a common clock $a\le58$ with $q$ odd departures translates its endpoint by $3^q2^{58-a}t$. A direct drop persists by the affine slope below one. A merging path from $0<m<n_0$ at clock $b$ with odd count $r\le q$ translates its source by $2^b3^{q-r}2^{58-a}t$, still smaller than $n$ when $2^b3^{q-r}\le2^a$. The Python generator and separate GMP evaluator give identical masks: 175 direct descents, 376 mergers, and 3,529 retained classes.

The reverse scan at target $x$ has current inverse value $w$, inverse clock $b$ and odd count $r$. A candidate requires $b\le a$, so at most $k=\min(a-b,q-r)$ more odd inverses fit. An odd inverse multiplies $w+1$ by $2/3$; an even inverse only increases it. Thus $(2/3)^k(w+1)$ is a lower bound for every possible final shifted source. Independently, using all $k$ additional odd inverses gives a lower bound on the relevant inverse slope, because every even inverse increases it. The screen discards only branches failing one of these bounds and exactly tries the other choices of even departures before each available odd inverse. An even-only suffix cannot rescue a nonqualifying partial visitor. This explains the finite scan used in both implementations.

The sparse-tail recursion covers all 2,249 retained residues with two through four further ones. If a partial value drops at time $j$, all next-bit positions at least $j$ share the descent by affine transport. At each smaller position recurse on one fewer unplaced bit. With none left require a literal strict descent above the verified floor, aborting at the cap of 2,000 if unresolved. Both exact block evaluators agree byte for byte:

| Further ones | Residues closed | Partial nodes | Above-floor literals | Below-floor skips | Upper shortcut clock |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2 | 187 | 4,012 | 67,459 | 10,136 | 384 |
| 3 | 786 | 399,138 | 7,968,381 | 150,824 | 623 |
| 4 | 1,276 | 13,927,345 | 288,511,610 | 586,758 | 845 |

The literal 845 witness has bits $0,1,2,6,33,52,55,57,79,88,149,217$. The three maximizing witnesses were independently rerun by literal shortcut steps. Apply the remaining parent exclusions by reducing the retained residues modulo $2^{50}$ for clocks 70–73, and modulo $2^{54}$ for clocks 56–59. This yields **1,086** still-open classes at depth 58: 781, 276, 28 and 1 with five, six, seven and eight further ones respectively. The filtered file is used only for its residue lists; the other fields still summarize the original conservative mask. The expanding-prefix sixteen-odd root screen excludes 2,028 first-bit positions at 340 of the 781 five-high roots, but the retained descendants must still be certified.

~~~sh
python3 scripts/weight_eleven_refinement.py --weight12-depth58 --jobs 4 | cmp - results/weight-twelve-depth58.json
g++ -O3 -std=c++17 scripts/weight_refinement_exact.cc -lgmpxx -lgmp -o /tmp/weight-refinement-exact
python3 scripts/weight_twelve_refinement_replay.py --worker /tmp/weight-refinement-exact --jobs 4 | cmp - results/weight-twelve-depth58.json
python3 scripts/weight_eleven_sparse_tail.py --all-low12 --low12-mask results/weight-twelve-depth58.json --first-high 58 --max-high 4 --gmp /tmp/weight-sparse-prefix --jobs 8 | cmp - results/weight-twelve-depth58-up-to-four-high.json
python3 scripts/weight_eleven_sparse_tail.py --all-low12 --low12-mask results/weight-twelve-depth58.json --first-high 58 --max-high 4 --gmp /tmp/weight-eleven-b16 --jobs 8 | cmp - results/weight-twelve-depth58-up-to-four-high.json
python3 scripts/weight_twelve_frontier58.py >/tmp/depth58-frontier.json
python3 scripts/sparse_tail_bounded_odd_cuts.py --input /tmp/depth58-frontier.json --first 58 --retained-weight 7 --max-odd 16 --cross-dominant --ballot | cmp - results/weight-twelve-depth58-five-high-cuts.json
~~~

### Thirteen low ones on the short-tail depth-58 classes

Let $T$ be the positive shortcut map, with even step $x/2$ and odd step $(3x+1)/2$. For each of the 2,249 depth-58 residues in the short-tail receipt (two through four further ones at weight twelve), **every** positive start $n$ in that residue with at most twelve ones below bit 845 strictly descends by shortcut clock 845. No restriction is placed on the number or positions of bits at or above 845. Thus if a least positive start not reaching 1 lies in any of these residues, it needs at least thirteen ones below bit 845.

Put $u=n\bmod 2^{845}$. Expose the bits of $u$ at positions at least 58 in increasing order, starting at the known low residue. Each partial node in the short-tail certificate has a literal strict drop at some $j\le845$. If the next bit is at a position $p\ge j$, then every additional bit of $n$ is at or above $j$; if there is no next bit and this is still a partial node, the same conclusion follows because all unexposed bits are at or above 845. In either case write $n=v+2^jt$ for the partial value $v$ and some $t\ge0$. Equal length-$j$ parity words give
$
T^j(n)-n=T^j(v)-v+(3^q-2^j)t<0
$
because $T^j(v)<v$ and the affine intercept is nonnegative, so $3^q<2^j$. Otherwise visit the checked child at $p<j$, with one fewer bit to place. If the path uses all twelve bits, the completed leaf above the verified floor has an exact drop by 845 in the short-tail receipt, which lifts in the same way. The leaf below the floor needs a separate check: eventual convergence below $2^{71}$ alone does not certify this clock.

For each such residue with $k$ bits left, enumerate the $\binom{13}{k}$ choices in positions 58 through 70 inclusive. Stop each literal orbit at its first drop, and abort if it does not drop by 845. The C++ integer replay and a separate Python literal enumeration agree on counts and maximizing starts. The C++ evaluator also aborts on arithmetic overflow.

| Further bits | Roots | Below-floor completions | Maximum below-floor clock |
| --- | ---: | ---: | ---: |
| 2 | 187 | 14,586 | 246 |
| 3 | 786 | 224,796 | 387 |
| 4 | 1,276 | 912,340 | 360 |

The 845 bound is attained by the literal witness recorded in the short-tail section above. This is a pointwise low-bit restriction in the indicated residues only. The five-or-more-high classes lie outside this argument.

~~~sh
g++ -O3 -std=c++17 scripts/weight_inner_below_floor.cc -o /tmp/weight-below-floor
python3 scripts/weight_twelve_population50.py --depth58-short --worker /tmp/weight-below-floor | cmp - results/weight-twelve-depth58-population.json
~~~

### Four additional depth-54 six-high clock layers

Starting from the depth-54 frontier after all previously certified parents and six-high clocks 56, 58 and 59 have been removed, 27 six-high roots have literal first-descent clocks 61, 62, 64 or 65. For every weight-twelve completion, the root clock excludes all first remaining bit positions at or beyond it by the same strict affine descent; an earlier certified merger can also shorten the cutoff. Both exact inner evaluators cover every retained child by the induction on unplaced bits, requiring a literal descent at complete starts above the checked floor and aborting after 2,000 steps without a required witness.

| Root clock | Roots closed | Partial nodes | Above-floor literals | Below-floor skips | Inner merger cuts | Max visited literal clock |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 61 | 9 | 1,638,505 | 30,002,107 | 36,353 | 625,364 | 742 |
| 62 | 7 | 2,182,589 | 42,328,083 | 35,266 | 835,791 | 915 |
| 64 | 6 | 4,344,473 | 84,145,812 | 37,052 | 1,671,485 | 779 |
| 65 | 5 | 5,277,750 | 103,359,255 | 30,939 | 2,032,435 | 790 |

All record witnesses also match literal iteration. The largest has bits $0,1,3,4,37,53,57,61,111,210,476,675$. Filtering by these parents removes 118 classes from the previously open depth-58 frontier: 93 five-high and 25 six-high. The resulting 968 classes need five, six, seven or eight more ones (688, 251, 28 and 1). The above witness clocks are not bounds on branches closed by a merger.

~~~sh
python3 - <<'PY'
import json
p='results/weight-twelve-depth50-six-clock'
old={r[0] for t in ('51','53-56','58-59','61-64','65-69','70-73')
     for r in json.load(open(p+t+'.json'))['roots']}
direct={r[0] for r in json.load(open('results/weight-twelve-depth54-six-clock56-59.json'))['roots']}
m=json.load(open('results/weight-twelve-depth54.json'))
k={s:dict(row,none=[u for u in row['none'] if u%(1<<50) not in old and u not in direct])
   for s,row in m.items()}
with open('/tmp/depth54-frontier.json','w') as f:
    json.dump(k,f,sort_keys=True)
PY
python3 scripts/weight_twelve_inner_clock_layer.py --mask /tmp/depth54-frontier.json --first-high 54 --high 6 --clock 61 62 64 65 --worker /tmp/inner-three --worker /tmp/inner-three-b16 --cache "$(mktemp -d)" --jobs 8 | cmp - results/weight-twelve-depth54-six-clock61-65.json
~~~

### Twelve more first-bit positions close at one depth-58 root

The expanding-prefix catalog through 18 visitor odds was replayed on the 781 five-high roots of the standard filtered mask. It examined 1,655,224 words and pruned 185,468 before extension. The final target floor is 25,598,565. All cutoffs and selected witnesses through cap 16 matched the committed reference. Filter the gains by the 27 additional depth-54 parent exclusions above: only one live improvement survives. The other broad-mask gain (seven positions at $u=20266748078981147$) belongs to an already excluded parent.

At $u=45036013453574215$, the literal first drop is at 78; cap 16 cuts at 77. Literal iteration under the positive shortcut map gives $T^{65}(u)=T^{22}(39043074016878591)=1202113376274291545$, with respectively 44 and 17 odd departures. Thus for every integer $t\ge0$, $u+2^{65}t$ merges with $39043074016878591+2^{22}3^{27}t$, by parity transport on both legs. The visitor is strictly smaller at $t=0$ and stays smaller since $3^{27}<2^{43}$. The additional cut excludes any least nonconvergent completion whose first remaining set bit is in positions 65–76. The remaining positions 58–64 still need descendant certificates if using this cut alone. Cap 18 adds no position on the 688 live roots beyond cap 17, and this comparison does not exclude witnesses of larger odd count. Both legs and the transport inequality were checked separately by literal integer iteration. This is a root pruning result, not a new closed class.

~~~sh
python3 scripts/weight_twelve_frontier58.py >/tmp/depth58-frontier.json
python3 scripts/incoming_prefix_gate_probe.py --input /tmp/depth58-frontier.json --first 58 --max-odd 18 --reference results/weight-twelve-depth58-five-high-cuts.json --exclude-parent results/weight-twelve-depth54-six-clock61-65.json | cmp - results/weight-twelve-depth58-prefix18-summary.json
~~~

### Five depth-58 five-high roots remain

Take $T(x)=x/2$ for positive even $x$ and $(3x+1)/2$ for positive odd $x$. Of the 688 five-high roots remaining after the parent exclusions, the two exact block evaluators agree at 683 using the original sixteen-odd root cutoffs. Omit exactly the five roots
$
72127979961974855,\quad145241637738512411,\quad
162164770957426715,\quad216173881625411611,\quad216190374299828295.
$
Their first-bit cutoffs were respectively 153, 139, 145, 135, 130. Those five are not covered by this intermediate receipt; see the completion below.

For every selected residue $u$ and each positive weight-twelve completion $n$, let $p\ge58$ be its first new bit. A verified root cutoff either transports a strict drop or, by the two-leg affine calculation above, transports a merger with some $0<m<n$ whenever $p$ is at or above that cutoff. If $p$ is smaller, visit the checked child $u+2^p$ and recurse with one fewer bit. After the first bit, only literal descent cutoffs are used. At a complete value the replay requires a literal strict drop, or uses the separate verified convergence floor below $2^{71}$. The replay aborts if any required drop is missing at clock 2,000. The induction covers unbounded bit positions; a merger excludes the *least* nonconvergent start because its smaller visitor must reach 1.

Of 15,861 first-bit positions below the root descent clocks, 1,879 are removed by verified root mergers at 308 roots. The remaining 13,982 give 151,185,005 descendant prefix visits, 3,285,868,596 above-floor literal completions and 586,188 below-floor skips. The largest literal clock is 855, verified separately by direct iteration at bits $0,1,3,4,39,43,54,94,141,361,456,580$. It is not a strict-descent bound on merger-pruned alternatives. The receipt leaves 285 classes in total at this modulus (5, 251, 28 and 1 with five, six, seven and eight unplaced bits).

~~~sh
python3 scripts/weight_twelve_frontier58.py >/tmp/depth58-frontier.json
python3 scripts/weight_twelve_hybrid_subset.py --mask /tmp/depth58-frontier.json --cuts results/weight-twelve-depth58-five-high-cuts.json --worker /tmp/weight-sparse-prefix --worker /tmp/weight-eleven-b16 --jobs 8 --high 5 --out "$(mktemp -d)" --parent-depth 54 --exclude-parent results/weight-twelve-depth54-six-clock61-65.json --omit-root 72127979961974855 --omit-root 145241637738512411 --omit-root 162164770957426715 --omit-root 216173881625411611 --omit-root 216190374299828295 | cmp - results/weight-twelve-depth58-five-high-683.json
~~~

### All 688 depth-58 five-high roots are closed

The two exact evaluators have now matched at all 688 selected roots, including the five previously omitted. With the same positive shortcut map and recursion, the sixteen-odd cutoff omits 1,886 of the 16,280 first-bit positions below the original root clocks, across 309 roots. The 14,394 remaining positions give 165,988,192 descendant prefix visits, 3,662,528,386 above-floor literal completions and 592,374 below-floor skips. The largest literal clock is 902, checked separately by direct iteration at bits $0,1,2,6,34,46,56,111,206,238,466,485$. The remaining weight-twelve frontier at depth 58 consists of **280** classes requiring at least six further set bits (251 with six, 28 with seven, and one with eight). Every unclosed class still needs a certificate; the count is not a convergence proof.

The 688 classes also give a population bound independent of total weight. For every positive $n$ in one of them with at most twelve ones below bit 902, follow the first set bits of $u=n\bmod 2^{902}$ through the same certified tree. Every root cutoff is at most 902, as is each descendant cutoff. If a root merger supplies the cutoff, write $n=v+2^a t$ with $t\ge0$ for its original root $v$ and forward clock $a$. Then the strictly smaller visitor at the root lifts by $2^b3^{q-r}t\le2^at$ and meets at the translated endpoint. The same condition applies when there is no next bit of $u$ and the remaining bits begin at or above 902. Every later partial cutoff uses strict descent; after all twelve bits are in place the literal leaf descends and its certificate lifts. For the leaves below the floor, explicitly enumerate all 885,456 completions (688 times $\binom{13}{5}$), not just the recursion's skips. Two literal replays agree that the maximum first drop is 409, attained at 1587037018672343285787. Abort on a missing drop by clock 902. Consequently, in the union of these 688 classes and the 2,249 short-tail classes, a least nonconvergent start needs **at least thirteen ones below bit 902**, regardless of higher bits. The short-tail classes keep their stronger strict clock 845; the 902 result for the larger union permits a smaller-start merger.

~~~sh
python3 scripts/weight_twelve_frontier58.py >/tmp/depth58-frontier.json
python3 scripts/weight_twelve_hybrid_subset.py --mask /tmp/depth58-frontier.json --cuts results/weight-twelve-depth58-five-high-cuts.json --worker /tmp/weight-sparse-prefix --worker /tmp/weight-eleven-b16 --jobs 8 --high 5 --out "$(mktemp -d)" --parent-depth 54 --exclude-parent results/weight-twelve-depth54-six-clock61-65.json | cmp - results/weight-twelve-depth58-five-high-subset.json
python3 scripts/weight_twelve_population50.py --depth58-hybrid --worker /tmp/weight-below-floor | cmp - results/weight-twelve-depth58-population-through-five.json
~~~

## Depth-62 refinement at weight twelve

For each of the 280 remaining depth-58 roots $u$, refine to all sixteen residues $v=u+i2^{58}$ with $0\le i<16$. These are exactly the roots with at most six low ones in the depth-58 retained mask after the recorded depth-50 clock 70–73 and depth-54 clock 56–59 and 61–65 parent exclusions. Use the same positive shortcut map $T$ and representative $n_0=2^{71}+v$. Every hypothetical least start in that class has the form $n=n_0+2^{62}t$ with $t\ge0$, since all positive starts below $2^{71}$ are verified.

Scan original clocks $1\le a\le62$. A strict drop at $n_0$ persists under all lifts, because the slope $3^q/2^a$ is then below one. For a meeting $T^a(n_0)=T^b(m)$ with $0<m<n_0$, incoming odd count $r\le q$ and $2^b3^{q-r}\le2^a$, put
$
m_t=m+2^{b+62-a}3^{q-r}t.
$
This is positive and strictly less than $n$, and its incoming parity word is preserved because $m_t-m$ is a multiple of $2^b$. Hence it meets the lifted original orbit at the same clocks and would force a least nonconvergent $n$ to converge. The reverse search bounds its clock by $b\le a$ and uses the shifted-height and slope bounds in the depth-58 argument. The classifier stops at the first qualifying clock or records no certificate by clock 62; a nonqualifying residue is not evidence of a nonconvergent orbit.

The Python and independent GMP implementations matched every clock and outcome on the 4,480 residues. There are 454 direct drops, 323 mergers, and 3,703 retained classes. By the number of further ones needed to reach twelve, the retained counts are 210, 848, 1,336, 977, 312 and 20 (two through seven further ones respectively). The mask alone does not exclude any retained class; the short-tail certificate below handles the 2,394 classes with up to four further ones.

~~~sh
g++ -O3 -std=c++17 scripts/weight_refinement_exact.cc -lgmpxx -lgmp -o /tmp/weight-refinement-exact
python3 scripts/weight_twelve_refinement62_shards.py --worker /tmp/weight-refinement-exact --cache "$(mktemp -d)" --jobs 8 | cmp - results/weight-twelve-depth62.json
~~~

### Depth-62 short tails and a population bound

Use the positive shortcut map $T$, with even step $x/2$ and odd step $(3x+1)/2$. For every retained depth-62 residue with two, three or four further bits to place at weight twelve, run the strict sparse-tail recursion. At a partial value $u$ with a strict drop at clock $j$, starts $u+2^jt$ with $t\ge0$ have the same parity word and their endpoint minus start changes by $(3^q-2^j)t\le0$. Thus every next bit at or above $j$ is covered. For smaller positions visit each child with one fewer unplaced bit; with none left require a literal drop or a completed start below the verified floor $2^{71}$. The replay aborts if a required drop has not appeared at clock 2,000. This induction covers unbounded bit positions.

The two exact block evaluators agree byte for byte:

| Further bits | Roots closed | Partial nodes | Above-floor literals | Below-floor skips | Maximum visited clock |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2 | 210 | 4,745 | 90,270 | 6,165 | 379 |
| 3 | 848 | 465,272 | 9,575,792 | 57,136 | 633 |
| 4 | 1,336 | 14,664,936 | 304,645,610 | 131,393 | 779 |

Each maximizing witness also matches literal iteration. At 779 its bits are $0,1,2,6,37,38,58,61,122,136,231,263$. The remaining 1,309 weight-twelve classes require five, six or seven more bits (977, 312 and 20 respectively). On the 977 five-high roots a sixteen-odd expanding-prefix catalog excludes 2,740 first-bit positions across 458 roots. Both legs of every selected witness and its exact lift inequality were checked by literal iteration. This root screen does not certify the remaining descendants.

There is a stronger implication in the 2,394 short-tail classes. For every positive start $n$ in these classes with at most twelve ones below bit 779, run the recursion on $n\bmod2^{779}$. If the next represented bit is at or above a cutoff, or there is no such bit at an unfinished node, the unexposed bits of $n$ preserve the same parity word. At a complete node the literal clock also lifts. The only missing cases were below-floor complete values: enumerate all $\binom9k$ placements in positions 62–70 at each root with $k$ remaining bits, aborting if a value has not dropped by 779. The C++ and separate Python literal enumerations agree on 7,560, 71,232 and 168,336 values with maximal clocks 297, 325 and 311. Consequently **at least thirteen ones below bit 779** are necessary for a least nonconvergent start in these 2,394 residues, regardless of total weight.

~~~sh
python3 scripts/weight_eleven_sparse_tail.py --all-low12 --low12-mask results/weight-twelve-depth62.json --first-high 62 --max-high 4 --gmp /tmp/weight-sparse-prefix --jobs 8 | cmp - results/weight-twelve-depth62-up-to-four-high.json
python3 scripts/weight_eleven_sparse_tail.py --all-low12 --low12-mask results/weight-twelve-depth62.json --first-high 62 --max-high 4 --gmp /tmp/weight-eleven-b16 --jobs 8 | cmp - results/weight-twelve-depth62-up-to-four-high.json
python3 scripts/sparse_tail_bounded_odd_cuts.py --input results/weight-twelve-depth62.json --first 62 --retained-weight 7 --max-odd 16 --cross-dominant --ballot | cmp - results/weight-twelve-depth62-five-high-cuts.json
g++ -O3 -std=c++17 scripts/weight_inner_below_floor.cc -o /tmp/weight-below-floor
python3 scripts/weight_twelve_population50.py --depth62-short --worker /tmp/weight-below-floor | cmp - results/weight-twelve-depth62-population.json
~~~

### Two seventeen-odd visitor gains at depth 62

On the 977 five-high roots, the expanding-prefix catalog reproduces all sixteen-odd cutoff arrays and selected witnesses. Extending to 17 odd departures adds two improvements; extending again to 18 adds none. The positive shortcut map has equal endpoints at forward clock 65 and incoming clock 22 for these pairs:

| Original $u$ | Smaller visitor $m$ | Shared endpoint | Old and new first-bit cutoffs |
| ---: | ---: | ---: | ---: |
| 594475167992774727 | 515368395319106559 | 15867890972270454926 | 91 to 65 |
| 1161928721041457223 | 1007310940270587903 | 31014513735348459728 | 69 to 65 |

Literal iteration gives 44 odd steps on each original prefix and 17 on each incoming prefix. For every integer $t\ge0$, the lift $u+2^{65}t$ meets the lift $m+2^{22}3^{27}t$ at the same clocks, by the affine parity formula. The latter is smaller because $m<u$ and $3^{27}<2^{43}$. This excludes 26 and 4 additional first-bit positions respectively for a least nonconvergent start. It does not close either root by itself: positions 62–64 still require descendant certificates. The replay scans literal roots to the first drop with the 2,000-step abort cap and checks both legs and the slope for the new witnesses.

~~~sh
python3 scripts/incoming_prefix_gate_probe.py --input results/weight-twelve-depth62.json --reference results/weight-twelve-depth62-five-high-cuts.json --first 62 --max-odd 18 | cmp - results/weight-twelve-depth62-prefix18-summary.json
~~~

### The first two depth-62 six-high clock layers

In the retained depth-62 mask there are 11 six-high roots with literal first drop at clock 64 and 20 with drop at 65 under the positive shortcut map. The dual exact replay closes every weight-twelve completion of those roots for a least nonconvergent start. At any partial root, use a strict-drop cutoff or an earlier transportable merger with a positive smaller visitor using at most three odds. If the next bit is below the cutoff, visit that child with one fewer unplaced bit. If it is at or above the cutoff, the shared word preserves the strict drop or both merger legs. At a complete value above the verified floor use literal strict descent, not a merger cutoff. The replay aborts if a necessary certificate is missing at 2,000 steps.

| Root first drop | Roots | Partial nodes | Above-floor literals | Below-floor skips | Inner merger cuts | Max visited literal clock |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 64 | 11 | 102,237 | 1,626,234 | 312 | 38,309 | 590 |
| 65 | 20 | 3,213,354 | 61,512,774 | 607 | 1,233,502 | 758 |

The maximizing literals match direct iteration, with the 758-step witness at bits $0,1,3,4,43,60,64,80,123,147,164,462$. This leaves **1,278** classes at depth 62 (977 five-high, 281 six-high and 20 seven-high). The literal clock bound does not apply to merger-pruned completions.

~~~sh
python3 scripts/weight_twelve_inner_clock_layer.py --mask results/weight-twelve-depth62.json --first-high 62 --high 6 --clock 64 65 --worker /tmp/inner-three --worker /tmp/inner-three-b16 --cache "$(mktemp -d)" --jobs 8 | cmp - results/weight-twelve-depth62-six-clock64-65.json
~~~

### Five more depth-62 six-high clock layers

Under the positive shortcut map $T$ on the positive integers, the retained depth-62 six-high roots with literal first drop at clocks 67, 69, 70, 72 or 73 are all excluded for a least nonconvergent start of weight twelve. The two exact block evaluators agree. At each partial root the induction uses either a strict drop or a smaller-source merger with at most three visitor odds, preserving the witness for every next position at or above its forward clock. For each smaller next position it recurses with one fewer bit. At zero remaining bits the replay requires literal descent or a value below the verified floor, and stops with an error if a required witness is missing at clock 2,000.

| Root first drop | Roots | Partial nodes | Above-floor literals | Below-floor skips | Inner merger cuts | Max visited literal clock |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 67 | 12 | 1,073,728 | 19,709,537 | 331 | 409,974 | 642 |
| 69 | 4 | 366,689 | 6,468,141 | 121 | 139,259 | 620 |
| 70 | 26 | 9,484,073 | 181,402,126 | 1,296 | 3,639,187 | 829 |
| 72 | 6 | 5,929,323 | 117,605,313 | 343 | 2,284,373 | 852 |
| 73 | 10 | 3,472,485 | 67,904,761 | 458 | 1,335,789 | 834 |

Every recorded literal maximizer also matches direct iteration. The 852-step one has bits $0,1,2,6,24,53,70,143,177,436,452,519$. With the previous 31 closures, 89 six-high roots are certified and 223 remain. The current frontier has **1,220** classes at depth 62 (977 five-high, 223 six-high and 20 seven-high).

The bound extends to unrestricted total weight in these 89 residues. For every positive $n$ with at most twelve ones below bit 852, follow the represented bits of $n\bmod2^{852}$ through the certified tree. A cutoff $a\le852$ still covers $n$ if the next represented bit is at or above it or if no more bits are represented at a partial node. A drop lifts on the common parity word. For a merger with odd grades $q\ge r$, writing $n=u+2^at$ from the node $u$, the visitor lifts by $2^b3^{q-r}t\le2^at$, so remains smaller. At a complete leaf only the below-floor skips need a new clock check. Enumerate all 7,476 possible starts below $2^{71}$ (89 times $\binom96$). Both literal enumerations found a drop by clock 213 on all of them, with maximum attained at 1655883581360328146971. Thus in the union of the 89 six-high and 2,394 short-tail residues a hypothetical least nonconvergent start needs **thirteen ones below bit 852**, regardless of total weight. This is a descent-or-merger bound; the short tails retain the stronger strict bound 779.

~~~sh
python3 scripts/weight_twelve_inner_clock_layer.py --mask results/weight-twelve-depth62.json --first-high 62 --high 6 --clock 67 69 --worker /tmp/inner-three --worker /tmp/inner-three-b16 --cache "$(mktemp -d)" --jobs 8 | cmp - results/weight-twelve-depth62-six-clock67-69.json
python3 scripts/weight_twelve_inner_clock_layer.py --mask results/weight-twelve-depth62.json --first-high 62 --high 6 --clock 70 72 73 --worker /tmp/inner-three --worker /tmp/inner-three-b16 --cache "$(mktemp -d)" --jobs 8 | cmp - results/weight-twelve-depth62-six-clock70-73.json
python3 scripts/weight_twelve_population50.py --depth62-through-six-clocks --worker /tmp/weight-below-floor | cmp - results/weight-twelve-depth62-population-through-six-clocks.json
~~~

### Depth-62 six-high clocks 75 and 77

For the positive shortcut map (halve even inputs, send odd inputs to $(3x+1)/2$), the exact three-odd inner recursion closes all 16 retained six-high roots with literal first drop at clock 75 and all eight at clock 77. At any partial node with further bits to place, a strict drop or smaller-source merger at clock $a$ covers every next position at least $a$: high-bit lifts preserve the length-$a$ parity word, and in the merger case the lifted incoming source grows by at most the same increment as the original. The other positions each recurse once with one fewer bit. At zero remaining bits the replay requires strict descent above the verified floor, aborting after 2,000 shortcut steps without a necessary certificate. The two exact evaluators agree:

| Root first drop | Roots | Partial nodes | Above-floor literals | Below-floor skips | Inner merger cuts | Max visited literal clock |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 75 | 16 | 17,932,163 | 359,386,738 | 908 | 6,919,112 | 807 |
| 77 | 8 | 10,641,874 | 215,989,275 | 559 | 4,103,788 | 864 |

Literal iteration also verifies each recorded maximizing start. The 864-step witness has bits $0,1,2,6,38,50,63,80,107,162,255,352$. The receipt excludes a least nonconvergent start of weight twelve; the 864 clock is not a strict-descent bound on merger-pruned alternatives. These certificates leave **1,196** classes at this modulus (977 five-high, 199 six-high and 20 seven-high). The 26 six-high roots with clock 78 are outside this receipt.

~~~sh
python3 scripts/weight_twelve_inner_clock_layer.py --mask results/weight-twelve-depth62.json --first-high 62 --high 6 --clock 75 77 --worker /tmp/inner-three --worker /tmp/inner-three-b16 --cache "$(mktemp -d)" --jobs 8 | cmp - results/weight-twelve-depth62-six-clock75-77.json
~~~

### All 26 depth-62 six-high roots at clock 78 are closed

The two exact evaluators now also close every weight-twelve completion of all 26 retained six-high roots whose literal first drop under the positive shortcut map is at clock 78. The same induction on unplaced bits applies. If a partial value $u$ has an incoming merger at clock $a$ and $n=u+2^at$, $t\ge0$, the smaller source grows by $2^b3^{q-r}t\le2^at$ and still merges. A strict drop similarly transports by its slope below one. For each smaller bit position visit the child with one fewer bit and, at zero remaining bits, use strict descent or the verified floor. Any required clock beyond 2,000 would abort the certificate rather than count as closure.

The clock-78 group adds 46,676,643 partial nodes, 972,509,807 above-floor literals, 1,607 below-floor skips and 18,058,404 inner merger cuts. Direct literal iteration verifies each reported record, including the 944-step witness at bits $0,1,3,4,40,54,62,87,235,270,420,641$. That clock is not a bound on strict descent for merger-pruned starts. The combined receipt includes the previous 75 and 77 rows, which agree exactly with the earlier receipt and must not be counted twice.

After excluding all 139 certified six-high parents, **1,170** classes remain at depth 62 (977 five-high, 173 six-high and 20 seven-high). The 193 six- or seven-high parents can be refined independently of the ongoing five-high replay.

~~~sh
python3 scripts/weight_twelve_inner_clock_layer.py --mask results/weight-twelve-depth62.json --first-high 62 --high 6 --clock 75 77 78 --worker /tmp/inner-three --worker /tmp/inner-three-b16 --cache "$(mktemp -d)" --jobs 8 | cmp - results/weight-twelve-depth62-six-clock75-78.json
~~~

### A low-bit bound through the depth-62 clock-78 layer

For the positive shortcut map $T$ (even branch $x/2$, odd branch $(3x+1)/2$), take the 139 six-high residues certified at the listed root clocks through 78 and the 2,394 short-tail residues. For every positive start in their union with at most twelve ones in positions 0 through 943, there is either a strict drop by clock 944 or an orbit merger at a forward clock at most 944 with a strictly smaller positive start. Thus a least nonconvergent start in any of the 2,533 residues needs **at least thirteen ones below bit 944**, with no restriction on higher bits. The earlier 2,483-residue bound at clock 852 remains valid on its original cohort.

Indeed, let $u=n\bmod 2^{944}$ and follow its represented set bits in the relevant tree. Every partial cutoff $a$ is at most 944, so if no represented bits remain at a partial node, or the next bit is at least $a$, the real start preserves the cutoff. One uses the same affine slope for a strict drop, or the transported incoming word for a merger: an increment $2^at$ on the original node adds $2^b3^{q-r}t\le2^at$ to the smaller visitor. If the next bit is below $a$, recurse at the recorded child. A completed twelve-bit leaf already has a clock at most 944 unless it was skipped below the verified floor; the skip alone gives no such bound.

Enumerate all $\binom96$ below-floor completions of each of the 139 six-high roots, covering the 4,200 placements added since the 89-root check. Both exact literal enumerations agree on all 11,676 placements and a largest strict drop clock of 349, attained at 1614099113923718414407. The run aborts on a missing drop by 944. The short-tail portion of the receipt preserves its earlier below-floor counts and witnesses.

~~~sh
g++ -O3 -std=c++17 scripts/weight_inner_below_floor.cc -o /tmp/weight-below-floor
python3 scripts/weight_twelve_population50.py --depth62-through-clock78 --worker /tmp/weight-below-floor | cmp - results/weight-twelve-depth62-population-through-clock78.json
~~~

## Earlier sparse-tail cuts from one odd predecessor

The sparse-tail induction can cut a node without finding a strict drop in its own orbit. Let $T$ be the positive shortcut map and $u>1$ an odd partial start. Suppose at clock $a$ its value $x=T^a(u)$ has $q\ge1$ odd departures, $x\equiv2\bmod3$, and $m_0=(2x-1)/3$ satisfies $0<m_0<u$ and $2\cdot3^{q-1}\le2^a$. For every integer $t\ge0$, the start $n=u+2^at$ has $T^a(n)=x+3^qt$. The odd start $m=m_0+2\cdot3^{q-1}t$ is smaller than $n$ and reaches that value in one step. Thus if $n$ is a least nonconvergent start, its next set bit above the partial root must be at a position less than $a$. If the root also has a literal strict-descent clock $j$, the recursion need only consider next positions below $\min(a,j)$. In particular, this proof does not assume that the merger-pruned branches themselves descend at $a$.

For the 493 remaining depth-34 weight-twelve roots with exactly five higher ones to place, literal iteration with an abort cap of 2,000 finds an earlier one-odd merger on 170 roots. It eliminates 586 first higher-bit positions that the strict-descent recursion would otherwise visit. The largest gain per root is 26 positions. For example, $u=4431282203$ has strict descent at 64, but at clock 38 its orbit reaches $4553021351$ with 24 odd departures. The smaller odd seed is $3035347567$, and the preceding lift computation removes all next positions 38–63. The minimum nonempty prefix slope through step 38 is $3^{24}/2^{38}>1$, so this is not a strict descent certificate at the merger clock. The 170 witnesses and the literal descent clocks were independently checked. This is a root-level count, not a terminal count or an exhaustion of any of the 493 roots.

```sh
python3 scripts/sparse_tail_one_odd_cut.py | cmp - results/weight-twelve-depth34-one-odd-tail-cuts.json
```


## Canonical smaller visitors with at most two odd departures

Use the shortcut map $T$ on positive integers. Let $n\ge2$ and $x\ge n$. A smaller visitor means a positive $m<n$ with $T^b(m)=x$ for some clock $b$. If its incoming word has $r$ odd and $e$ even departures, then
$
\frac{x+1}{m+1}\le (3/2)^r(2/3)^e.
$
Indeed an odd step multiplies the shifted value by exactly $3/2$, and an even step on $w\ge2$ multiplies it by $(w+2)/(2w+2)\le2/3$. The left side is strictly greater than one, so $e<r$ and **$b\le2r-1$**. This holds for every such visitor, not just a fastest one.

For at most two odd departures, strip leading even steps: the odd core is still smaller. There are only the words $1,11,110,101$ (one means an odd departure). Equating endpoints gives the following exact statewise criteria:
$
\begin{array}{c|c|c}
\text{word}&\text{condition on }x&\text{smaller visitor}\\
1&x\equiv2\pmod3&(2x-1)/3<n\\
11&x\equiv8\pmod9&(4x-5)/9<n\\
110&x\equiv4\pmod9&(8x-5)/9<n .
\end{array}
$
The listed congruences make the displayed seeds positive odd integers when $x\ge n\ge2$ and give the stated forward word. Word $101$ would give $(8x-7)/9<n$ and $x\equiv2\bmod9$. Then $(2x-1)/3<n$, since $8x-7<9n$ implies $8x-4<9n+3\le12n$. Thus $101$ adds no statewise case.

For the **earliest meeting on the original orbit**, word $110$ cannot improve the time: its $x\equiv1\bmod3$ cannot have come from an odd departure of the original orbit. If $x$ is at a positive original time, both paths were at $2x$ one step earlier, where the smaller word is $11$. This does not erase the $110$ case as a statement about a prescribed target. For example, $T^{11}(879)=940$ without an earlier strict descent, while $835$ reaches $940$ by $835\to1253\to1880\to940$. At target $940$ neither $1$ nor $11$ is legal, but the meeting also occurs at the earlier $1880$.

The fixed-clock comparisons in Section 2.3 of [Angeltveit's v1 preprint](https://arxiv.org/html/2602.10466v1#S2.SS3) already give these local residue forms; what is used here is the exclusion of **all** other incoming clocks with at most two odds and the earlier-target reduction. Moreover, in each remaining word $2^b x=3^r m+C$ with $C<3^r$. If $x=T^a(u)$ and $m<u$, the affine forward coefficient satisfies $2^b3^q<2^a3^r$: use $2^b x<3^r u$ and the nonnegative forward intercept. Whenever $q\ge r$, the exact dyadic lift with seed $m+2^b3^{q-r}t<u+2^at$ therefore removes every completion whose next set bit is at least $a$.

In the 493 depth-34 weight-twelve roots with five higher ones, permitting two odd departures in this lift adds eight root cuts and removes 29 further next-bit positions beyond the one-odd cuts, using the same literal strict-descent cap of 2,000. Each gain uses word $11$. For example, $u=4294973467$ reaches $8946350279$ at clock 56 with 36 odd departures; the smaller start $3976155679$ meets it by two odds. The strict descent of $u$ is at 65, so nine next positions 56–64 are saved. The witnesses and slopes were checked separately by literal iteration. This does not exhaust those roots or prove that every non-descending prefix has a smaller visitor.

```sh
python3 scripts/sparse_tail_two_odd_cut.py | cmp - results/weight-twelve-depth34-two-odd-tail-cuts.json
```


## Three-odd smaller visitors add a mixed word

For an incoming shortcut parity word with $r$ odds and $e$ evens, its affine numerator is $3^r m+C$. Writing the odd input positions as $i_j$ for $j=0,\ldots,r-1$, the intercept is
$
 C=\sum_{j=0}^{r-1}3^{r-1-j}2^{i_j}\le2^e(3^r-2^r),
$
since $i_j\le e+j$. This bound uses the actual word, without assuming all placements of its odd inputs are legal. If $m<n$ and $r=3$ with $b=r+e\ge5$, then
$
 T^b(m)\le(27/32)(n-1)+19/8=(27n+49)/32<n
 \qquad(n\ge10).
$
Thus for any target $x\ge n\ge10$, a smaller visitor with exactly three odds uses at most four steps. Strip leading even steps and keep the smaller odd core. Its new words are $111,1110,1101,1011$, with numerator constants $19,19,23,29$ respectively. Word $1011$ would require $x\equiv17\bmod27$ and $16x-29<27n$, so $4x-5<(27n+9)/4\le9n$, and the two-odd word $11$ already supplies a smaller visitor at that target. Word $1110$ has $x\equiv13\bmod27$, hence $x\equiv1\bmod3$. On an actual orbit at positive time the preceding state must be $2x$, so that case gives no new **earliest** meeting, though it is a distinct fixed-target gate. The novel word relative to consecutive-odd inverses is $1101$:
$
 x\equiv20\pmod{27},\quad m=(16x-23)/27<n.
$
The other new earliest-target possibility is $111$, with $x\equiv26\bmod27$ and $m=(8x-19)/27<n$. Both conditions give a positive odd $m$ and the claimed forward parities. Each surviving word has $C<27$, so the same automatic slope gate holds; if the forward leg has at least three odds, the dyadic lift is integral and strictly smaller across the whole suffix.

On the 493 depth-34 weight-twelve roots this third-odd allowance advances the tail cut on seven roots, saving 32 additional first positions. Five of the roots have no prior one- or two-odd cut before literal descent. All seven gains use $1101$, not $111$. For instance $8589967407$ reaches $13238935103$ at clock 39 (25 odds); the smaller seed $7845294875$ reaches it in four shortcut steps with word $1101$. The earlier cuts stop no sooner than 49, so this saves ten further next positions. Independent literal replays check both legs of each recorded witness. The stopping cap remains 2,000; this computation does not exhaust any new depth-34 root.

```sh
python3 scripts/sparse_tail_three_odd_cut.py | cmp - results/weight-twelve-depth34-three-odd-tail-cuts.json
```


## Incoming clock bounds from the terminal odd runs

Let $T$ be the shortcut map on positive integers. Suppose $0<m<n$ and a word with $r\ge1$ odd departures and total clock $b$ reaches $x=T^b(m)\ge n$. Here the clock is measured on the incoming path from the smaller start. Write $A=3^r$, let $d$ be the least integer with $2^d>A$, and put $D=2^d$ and $\alpha=A/D$. To exclude a contracting incoming word, assume $b\ge d$, so its actual slope is at most $\alpha<1$. If its odd positions are $i_0<\cdots<i_{r-1}$, then
$
 2^b x=Am+C,\qquad
 C=\sum_{k=0}^{r-1}3^{r-1-k}2^{i_k}.
$
The inequalities $i_k\le b-r+k$ give $x+1\le\alpha m+\beta$ with $\beta=(3/2)^r$. If the word starts odd, $i_0=0$ also gives the tighter $\beta=3^{r-1}/D+(3/2)^{r-1}$. Leading even departures can always be stripped without losing a smaller visitor or changing its odd count; the resulting clock is the one covered by the trimmed bound. For any established $\beta$, the integer
$
 U=\max\!\left(2,1+\left\lfloor
          \frac{\beta-1-\alpha}{1-\alpha}\right\rfloor\right)
$
excludes all $n\ge U$: there $x+1\le\alpha(n-1)+\beta<n+1$.

**Improve the affine bound using the sizes of the terminal runs.** Any counterexample to the preceding conclusion must have $n<U$ and so $x+1\le X=\alpha(U-2)+\beta$. Let $B_i$ bound the number of odds in the suffix after the $(i+1)$st even departure counted from the end, so the suffix has exactly $i$ evens. Only $0\le i<d-r$ are needed, because the contracting hypothesis gives at least $d-r$ even departures. In such a suffix let $L$ be the first odd run and $R$ the odds after that run. A nonempty odd run of length $L$ starts at $w$ with $2^L\mid w+1$, and its ending value plus one is at least $3^L$; for $L=0$ use the lower bound 1. Each later even step multiplies the shifted value by at least $1/2$, and each odd step by $3/2$. Hence $3^{L+R}\le X2^{R+i}$. Taking $B_{-1}=0$, this proves inductively
$
 B_i=\min\!\left(r,\left\lfloor\log_3(X2^{B_{i-1}+i})\right\rfloor\right)
$
as a valid bound, or allows an independently proved tighter numerical $B_i$.

For an odd index $k<r-B_i$, that odd departure occurred before the $(i+1)$st last even. If $h_k$ counts those inequalities over the suffixes being used, the exponent obeys $i_k\le b-r+k-h_k$. Substituting this in $C/2^b$, and retaining the exact first-odd term $3^{r-1}/D$ in the trimmed calculation, yields a new upper bound on $x+1-\alpha m$. Whenever it lowers $\beta$, repeat the calculation with the new $U$. The bounds are rational and all floor comparisons are exact. Each strict improvement comes from a finite vector of integer suffix caps; no limiting assumption is used.

**Exact short suffixes.** For suffixes with $i\le3$ evens, enumerate the $i+1$ odd-run lengths, allowing zero lengths. For a proposed suffix word with total clock $\ell$, odd count $s$ and intercept $C_0$, the least positive realizing seed is the least positive integer in the residue $-3^{-s}C_0\bmod2^\ell$, by the parity-word bijection. Its endpoint is the smallest positive endpoint for that word. Thus the exact residue check discards an entire word if that endpoint plus one exceeds $X$. The recurrence remains valid when these word checks improve selected $B_i$.

**Bound at the verified floor.** With $n\ge2^{71}$, every smaller visitor with $1\le r\le134$ has $2^b<3^r$; in particular $b\le\lfloor r\log_2 3\rfloor$. No stripping hypothesis is required for this stated range. Raw intercept floors first miss at $r=116$ and $119$ (plain and trimmed respectively). Terminal-run caps first miss at 123 and 128; exact suffixes with up to two evens move the first misses to 133 and 135; checking three evens at 133 closes the sole remaining hole through 134. At $r=135$ these particular checks still do not certify either mode at $2^{71}$; this is a failure of the upper estimate, not a counterexample or a claim about all larger odd counts.

```sh
python3 scripts/incoming_clock_tail_runs.py | cmp - results/incoming-clock-tail-runs-71-compact.json
python3 scripts/incoming_clock_tail_runs.py --exact-tail-evens 2 --only-odd 123 128 133 135 136 138 139 140 141 142 143 144 145 146 147 148 149 150 | cmp - results/incoming-clock-exact-tail-two-71-compact.json
python3 scripts/incoming_clock_tail_runs.py --exact-tail-evens 3 --only-odd 133 135 --trace | cmp - results/incoming-clock-exact-tail-three-focus.json
```

**Sparse-tail application.** At the 556 depth-38 five-high roots, the smallest literal root exceeds the coarse trimmed height floor 68 for every budget $1\le r\le6$. Strip leading even steps from a smaller visitor. They can only make its remaining seed smaller and improve the affine lifting inequality. The contracted-clock exclusion then leaves just 128 legal incoming word shapes, generated with initial odd bit and $2^b<3^r$. To obtain a gate for a word's target, use $x\equiv C(2^b)^{-1}\bmod3^r$. An integer seed obtained by this division has residue $-C(3^r)^{-1}\bmod2^b$ and hence follows the stated parity word. At a root state $x=T^a(u)$ with forward odd count $q$, only $r\le q$ and $2^b3^{q-r}\le2^a$ are used so that smaller seeds lift over all dyadic completions with next bit at least $a$.

The exact root replay checked literal prefixes strictly before descent, with per-start abort cap 2,000. The cumulative enlargements of the odd budget from zero to six save 625, 71, 70, 129, 90 and 61 further next-bit positions respectively (1,046 in total); the improvement counts by budget are 176, 13, 17, 24, 13 and 9 roots. All retained witness clocks, endpoints and smaller seeds were separately verified by literal arithmetic. These are root-level cuts, not a direct-descent bound for branches pruned by merger.

```sh
python3 scripts/sparse_tail_bounded_odd_cuts.py | cmp - results/weight-twelve-depth38-bounded-odd-cuts.json
```


## Carrying merger cuts inside the sparse-tail tree

In the 681 depth-42 five-high roots, the bounded-odd word scan saves 894, 100, 57, 165, 74 and 105 further first-bit positions as odds are allowed from one through six. This is 1,395 of the 12,384 positions the literal root clocks would otherwise require, across 275 roots. The receipt is for these root cuts only; it does not by itself close the unscreened descendants.

**An internal-node version.** At a partial odd start $u$, traverse the parent orbit as its next set bit $p$ increases. If a strict drop appears at time $a\le p$, its dyadic lift closes the rest of the positions. If a nonlower value $x=T^a(u)$ instead satisfies $x\equiv2\bmod3$ and $x<T(u)$, then $m=(2x-1)/3$ is positive odd and smaller than $u$. Because $2x=3m+1<3u$, the nonnegative forward intercept forces $2\cdot3^{q-1}<2^a$ for the $q\ge1$ odd departures on this prefix. The one-odd lifting lemma closes every next bit at or beyond $a$ for least-start purposes. If neither event occurs by $p$, visit that child with one fewer unplaced bit, preserving the exact inherited state when all shared coefficients are at least one and otherwise restarting the orbit. Completed candidates at or above the floor still require literal strict descent. If any partial or final search fails at the cap, the run aborts. Induction on the number of further bits proves coverage: the visited children and the certified terminal interval exhaust all possible next set bits.

For the pilot $u=274877911207$ with five further bits at positions at least 42, the internal one-odd version uses 235,215 merger cuts and visits 13,052,728 above-floor literal completions instead of 14,917,882 in the direct proof, a saving of 1,865,154 visits. It also visits 697,976 rather than 786,269 partial nodes. The two methods cover the same class for the **least**-counterexample question, not with the same strict-descent conclusion: the literal clocks 658 and 685 are their maxima on the leaves actually visited, and only the direct proof gives 685 as a class-wide strict-descent bound. This is a node-count comparison, not a benchmark of runtime.

```sh
python3 scripts/sparse_tail_bounded_odd_cuts.py --input results/weight-twelve-depth42.json --first 42 | cmp - results/weight-twelve-depth42-bounded-odd-cuts.json
g++ -O3 -std=c++17 scripts/weight_inner_hybrid_gmp.cc -lgmpxx -lgmp -o /tmp/weight-inner
/tmp/weight-inner 274877911207 5 2000 42 | cmp - results/weight-twelve-inner-hybrid-pilot.txt
/tmp/weight-eleven-b16 274877911207 5 2000 42 | cmp - results/weight-twelve-inner-hybrid-direct-pilot.txt
```

### Two- and three-odd visits inside the sparse-tail tree

Use the shortcut map on positive integers and the same sparse-tail induction. At each scanned forward site $x=T^a(u)$ of a partial root $u$, with $q$ odd departures, try the expanding two- and three-odd words $11,110,101,111,1110,1101,1011$, in addition to the one-odd rule. For any such word let $(b,r,C)$ be its shortcut length, odd count and affine numerator offset. Require $2^b x\equiv C\pmod{3^r}$, $0<2^b x-C<3^r u$, $r\le q$, and $2^b3^{q-r}\le2^a$. The first two conditions give the positive smaller visitor $m=(2^b x-C)/3^r$ realizing the word by the parity-residue identity. The other two give the lift $m+2^b3^{q-r}t$ for every start $u+2^a t$, $t\ge0$. It meets the lifted orbit and is still smaller. Consequently the same induction forbids next-bit positions at or above $a$ for a least nonconvergent start. A prefix that is inherited from a parent's literal trajectory may skip some earlier merger opportunities at the child; this does not omit an unproved branch, because a branch is cut only on a verified current closure.

On the same depth-42 pilot $u=274877911207$, place five further bits at positions at least 42. The three-odd mode visits 683,406 partial nodes and 12,722,056 above-floor literals, with 43,159 below-floor skips and 262,408 merger cuts. This is 330,672 fewer literal visits than the one-odd mode (2,195,826 fewer than direct-only), with a largest observed literal clock of 658. Widths 12 and 16 give identical receipts. This compares tree sizes, not runtime, and the literal clock does not apply to merger-pruned starts.

~~~sh
g++ -O3 -std=c++17 scripts/weight_inner_hybrid_gmp.cc -lgmpxx -lgmp -o /tmp/weight-inner
/tmp/weight-inner 274877911207 5 2000 42 3 | cmp - results/weight-twelve-inner-three-pilot.txt
sed 's/unsigned B = 12/unsigned B = 16/' scripts/weight_inner_hybrid_gmp.cc >/tmp/inner-three-b16.cc
g++ -O3 -std=c++17 /tmp/inner-three-b16.cc -lgmpxx -lgmp -o /tmp/inner-three-b16
/tmp/inner-three-b16 274877911207 5 2000 42 3 | cmp - results/weight-twelve-inner-three-pilot.txt
~~~

## Exact reuse of the inherited parity prefix

For the shortcut map $T$ on positive integers, let $u$ be an odd partial start greater than one. A child adds exactly one bit and is $v=u+2^p$. For $0\le i\le p$, the shared parity prefix with $q_i$ odd departures gives
$
T^i(v)=T^i(u)+3^{q_i}2^{p-i}.
$
If $3^{q_i}\ge2^i$ for **every** $0\le i\le p$, then nonnegativity of the affine intercept gives $T^i(v)\ge v$ throughout that interval. Thus the child's exact first-descent search can start at $(p,T^p(u)+3^{q_p})$ rather than clock zero. If the guard fails anywhere, the evaluator restarts the child at clock zero; it does not infer any descent from a coefficient below one. In particular, this shortcut does not require Terras's first-coefficient-crossing conjecture.

In the sparse-tail tree, a reused prefix ending at clock $p$ carries the exact state, odd count and the certificate that all earlier prefix slopes were at least one. Every allowed next bit has position strictly larger than $p$. The parent can therefore continue a single increasing sweep through its successive child bit positions and pass the correct updated prefix to each child. Inductively, every first-descent clock returned is identical to the basic block evaluator's clock with the same cap. The unchanged outer enumeration still prunes all branches whose next set bit is at or beyond the partial start's first strict descent. All thresholds are exact integers: for each clock $i$ precompute the least $q$ such that $3^q\ge2^i$.

The alternative GMP evaluator independently reproduces the existing four-high-one receipt with the same inputs, floor $2^{71}$, and per-start stop cap 2,000. The basic evaluator remains available. No timing comparison is claimed here.

```sh
g++ -O3 -std=c++17 scripts/weight_sparse_prefix_gmp.cc -lgmpxx -lgmp -o /tmp/weight-sparse-prefix
python3 scripts/weight_eleven_sparse_tail.py --only-high 4 --gmp /tmp/weight-sparse-prefix --jobs 6 | cmp - results/weight-eleven-four-high.json
```

## Low-bit population bounds independent of total weight

Let $T$ be the shortcut map on positive integers: $T(n)=n/2$ for even $n$ and $T(n)=(3n+1)/2$ for odd $n$. For every integer $H\ge1$, write $n=u+2^H v$ with $0\le u<2^H$ and $v\ge0$. If $u>1$ and its first strict descent occurs at $1\le j\le H$, the initial length-$j$ parity words of $n$ and $u$ agree. With $q$ odd departures their endpoint difference is $3^q2^{H-j}v$. Since the affine intercept is nonnegative and $T^j(u)<u$, $3^q<2^j$. Subtracting the starting difference $2^H v$ therefore gives $T^j(n)<n$. No restriction on the bits above $H-1$ is used.

Taking $H=818$, every positive $n>1$ with at most ten ones in positions 0–817 strictly descends by 818: even $n$ descends immediately; odd $n$ has odd residue $u$, and $u>1$ is covered by the weight-ten theorem. If $u=1$, then $n=4k+1$ with $k\ge1$, and $T^2(n)=3k+1<n$. Thus a least nonconvergent start must carry **at least eleven ones below bit 818**, even at arbitrary total weight. In particular, the second-highest bit of a weight-twelve least start is at most 817.

If a least nonconvergent start has at least five ones in positions 0–11, it must have **at least twelve ones below bit 769**. The weight-ten theorem and the five-low-one weight-eleven theorem first exclude total weights at most eleven in this subclass. If the twelfth one is at position $p\ge769$, truncate just below $p$. The truncation has exactly eleven ones, retains its five low ones, and therefore descends by 769. Apply the lifting lemma with $H=p$ to contradict minimality. In particular, a weight-twelve least start in any of the ten five-low-one parents has largest bit at most 768. Neither population bound excludes arbitrary starts with many low binary ones.

### Thirteen low ones on the closed depth-50 classes

Take $T$ on the positive integers, with even step $x/2$ and odd step $(3x+1)/2$. Consider the 3,538 residues in the depth-50 mask certified by the two- through four-high direct replays, the entire five-high layer, and the six-high clock layers $51,53,54,56,58,59$. For every positive integer $n$ in one of those classes, if there are at most twelve ones in positions 0 through 840 of $n$, then $n$ either strictly descends or meets the orbit of a strictly smaller positive start. In particular, a least nonconvergent positive start in any of the 3,538 residues must have **at least thirteen ones below bit 841**, regardless of total weight.

Set $H=841$ and $u=n\bmod 2^H$. Follow the bits of $u$ in the corresponding sparse-tail certificate. If an unplaced bit is at or above the cutoff currently certified for a partial root, that cutoff already applies to $n$: all later bits, including those outside the $H$-bit window, have the required common prefix. Otherwise descend to the corresponding checked child. If $u$ has fewer than twelve ones, the path may end at a partial node. That node was itself checked for a strict drop or a transportable smaller visitor; its cutoff is no larger than $H$, so the uninspected upper bits of $n$ still preserve it. This follows inductively at each node because the only pruned next-bit interval begins at its certified forward clock or higher.

At a completed leaf with all twelve of its ones below $H$, the above-floor literal descent is already recorded. Its clock is at most 841, as are all internal cutoffs: the short-tail bound is 788, the five-high root and descendant bounds are 195 and 841, and the six-high cutoffs are at most 793. If the leaf is below $2^{71}$, the sparse-tail receipts skipped it. To avoid incorrectly inferring a bounded clock from the published convergence floor, explicitly enumerate all below-floor completions in these residues using positions 50 through 70, and require a literal strict drop by 841. This separate enumeration includes every skipped leaf and stops with an error on a missing drop or arithmetic overflow.

| Further ones to complete the low prefix | Roots | Below-floor completions | Biggest below-floor first descent |
| --- | ---: | ---: | ---: |
| 2 | 214 | 44,940 | 317 |
| 3 | 865 | 1,150,450 | 425 |
| 4 | 1,344 | 8,043,840 | 447 |
| 5 | 993 | 20,206,557 | 459 |
| 6 | 122 | 6,620,208 | 421 |

The count at each root is $\binom{21}{k}$ for $k$ additional positions. The five maximizing literals were independently iterated to their listed first drop, and the exact receipt regenerated byte for byte. Any completed descent before $H+1$ lifts to $n$ by the affine argument above. For a certified merger with forward clock $a\le H$, lift its smaller source by $2^b3^{q-r}2^{H-a}$ times the nonnegative lift parameter; same parity words give equality at the landing and the checked slope keeps the source smaller. This proves the disjunction. Minimality then rules out $n$. The argument is not a strict-descent bound for the merger cases, and does not make a claim about residues outside the listed cohorts.

~~~sh
g++ -O3 -std=c++17 scripts/weight_inner_below_floor.cc -o /tmp/weight-below-floor
python3 scripts/weight_twelve_population50.py --worker /tmp/weight-below-floor | cmp - results/weight-twelve-depth50-population.json
~~~

## A clock cost for confined excursions between tail minima

**Collatz dot 5, 2026-12-07.** Consider a non-eventually-periodic positive orbit $x_j=T^j(n)$ of the shortcut map $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Write $L_j$ for the log of its prefix coefficient and $E_j$ for its cumulative additive log correction, so $\log x_j=\log n+L_j+E_j$ as in the [height-band argument](#a-logarithmic-height-bound-for-mismatched-tail-minima). Fix $0<\eta<1/2$ small enough that García and Tal's translated-window bound holds with exponent $1-\eta$. In particular at most $O(M^{1-\eta}\log(2M))$ orbit states lie below $M$, and the sum of the correction terms at inputs at least $Y$ is $O(Y^{-\eta}\log(2Y))$.

Write $\nu=7.616$. [Rhin's asymptotic two-log bound, as recorded by Waldschmidt, §9](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/LIL.pdf#page=106), with a smaller constant to absorb finitely many coefficients, gives
$$
|L_g-L_i|=|q\log 3-(g-i)\log2|\ \ge c(g-i)^{-\nu}
$$
for every nonempty segment, where $q$ is its odd count. Here $0\le q\le g-i$, and the form is never zero by unique factorization. The argument also works with the more conservative effective exponent $13.3$.

**General clock budget.** Fix $Y\ge2$ and $M\ge2Y$. Consider any selection of $N$ blocks between consecutive physical suffix minima, with both endpoint heights in $[Y,2Y]$ and with the entire block at heights at most $M$. The selected time intervals $[i,g)$ are disjoint, and every input is at least $Y$ by the suffix-minimum property. Their height intervals $[x_i,x_g)$ are disjoint too. Summing the logarithmic identity over the selected blocks gives
$$
c\sum (g-i)^{-\nu}\le \sum |L_g-L_i|
\le \sum \log(x_g/x_i)+\sum(E_g-E_i)
\le \log2+O(Y^{-\eta}\log(2Y)).
$$
The sum $S$ of the selected lengths is at most the number of orbit states at heights in $[Y,M]$, hence $S\ll M^{1-\eta}\log(2M)$, using distinctness. For $\ell=g-i$, Jensen's inequality for $t^{-\nu}$ gives $N^{\nu+1}\le S^\nu\sum\ell^{-\nu}$ when $N>0$. Therefore the number of confined blocks is
$$
N\ll \bigl(M^{1-\eta}\log(2M)\bigr)^{\nu/(\nu+1)}.
$$
For any fixed $A\ge2$, taking $M=AY$ beats the general orbit-point count in the dyadic shell by a power of $Y$. It does not bound the number of blocks that leave $[Y,AY]$.

**Mismatched bands pay with correction alone.** In the earlier allocation, each run of consecutive physical suffix minima that are not coefficient minima starts at a physical minimum $i$ and ends at the next coefficient minimum $g$. On this block $L_g<L_i$ and $x_g>x_i$, so
$$
c(g-i)^{-\nu}+\log(x_g/x_i)\le E_g-E_i .
$$
The disjoint time intervals give, without any height ceiling, $\sum_{x_i\ge Y}(g-i)^{-\nu}\ll Y^{-\eta}\log(2Y)$. Each individual block also has $E_g-E_i\le(g-i)/(3x_i)$, forcing $g-i\gg x_i^{1/(\nu+1)}$. Restricting to bands starting at heights at least $Y$ and staying at heights at most $M$, the same length budget and Jensen inequality yield
$$
N_{\rm bad}\ll
\bigl(M^{1-\eta}\log(2M)\bigr)^{\nu/(\nu+1)}
\bigl(Y^{-\eta}\log(2Y)\bigr)^{1/(\nu+1)}.
$$
In particular, for $M=AY$ this is $O_A(Y^{1-\eta-1/(\nu+1)}\log(2Y))$. Neither this nor the logarithmic width bound charges an unconfined block to time spent below $M$.

### Close endpoints do not give a finite-window excursion ceiling

Here is a positive-integer finite control for the missing confinement step. Put $\gamma=\log_2(3/2)$. Use arbitrarily large denominators $k$ of continued-fraction convergents $e/k<\gamma$, so $0<k\gamma-e<1/k$ and $e\ge1$. By parity-cylinder bijectivity there is a residue modulo $2^{k+e}$ realizing $k$ odd shortcuts followed by $e$ even shortcuts. Take the representative $x$ in $[2^{k+e},2^{k+e+1})$. If $z$ is the final value and $u$ the peak, then
$$
z=2^{k\gamma-e}(x+1)-2^{-e},\qquad u=(3/2)^k(x+1)-1 .
$$
Thus $x<z$ and $z/x\to1$ over these choices. For sufficiently large $k$, $z<T(x)$ as $T(x)/x>3/2$. Every interior rise point is at least $T(x)$; each interior falling point is at least $2z$. The endpoints are therefore consecutive physical suffix minima **of this truncated segment**, and yet
$$
u\ge 2^{-\beta}x^{1+\beta},\qquad \beta=\log_3(3/2)>0,
$$
since $x<2^{k+e+1}\le2\cdot3^k$. In particular no fixed multiplicative ceiling follows merely from close endpoints and the intervening strict height inequalities. These words have expanding prefix coefficients and are not examples of mismatch. Nothing here ensures that their final endpoints are suffix minima of an infinite orbit.

This countercontrol can also pass a logarithmic amount of forward verification after $z$. Instead prescribe the longer word $O^kE^eO^k$ and take its representative in $[2^{2k+e},2^{2k+e+1})$. The same formulas and strict interior-height comparisons apply to the first return. Every one of the $k$ steps after $z$ is odd and strictly increasing, so $x,z$ remain consecutive physical suffix minima of the **extended** segment, and both have strictly expanding coefficients through their available tails. The new starting size satisfies $x<2\cdot6^k$. In particular, the verified continuation length is greater than $\log_6(x/2)$, while the first excursion still has peak at least $2^{-\beta'}x^{1+\beta'}$ with $\beta'=\log_6(3/2)>0$. Also $z/x-1=O(1/\log x)$ by the convergent estimate. A logarithmic continuation check, even with expanding prefix coefficients at both endpoints, does not turn finite near-return data into a confinement bound.

**Remaining step.** To turn the budget into an obstruction on an escaping orbit, one needs a pointwise restriction on its *unconfined* excursions between genuine future minima, or an independent way to turn some high excursion into descent or a slope-improving merger. The finite controls show that closeness of the two heights and the enclosed positivity alone cannot justify ignoring large excursions.

## Forward height records have long contracting inverse prefixes

**Collatz dot 5, 2026-12-07.** Use the positive shortcut map $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. A **forward height record** of a single orbit $x_j=T^j(n)$ is a time $j$ with $y=x_j>x_i$ for every $i<j$. This is not a maximum-excursion record comparing different starts, nor a suffix minimum. An unbounded positive orbit has infinitely many such times. The earlier [near-return constructions](descent-or-merger.md#odd-near-returns-can-block-the-entire-next-rise-at-growing-surplus) control selected low-height windows but not the whole forward path; here the record constraint is forced on an actual orbit.

**Pointwise logarithmic inverse window.** All logarithms in this paragraph are natural. Let $h$ be the length of a suffix of the path to a record $y$, and let $q$ count its odd departures. The multiplier is $3^q/2^h$, while the size ratio is that multiplier times the product of $1+1/(3x_i)$ at its odd departures. Choose an integer $H\le j$ with $(y+1)(2/3)^H\ge4$. Since $T(x)+1\le(3/2)(x+1)$, every input at distance $d\le H$ before $y$ has $x_{j-d}+1\ge(y+1)(2/3)^d$. Hence for every $h\le H$ the logarithm of the additive product is at most
$$
\sum_{d=1}^H\frac{2(3/2)^d}{3(y+1)}
\ll \frac{(3/2)^H}{y+1}.
$$
There is no factor $H$ here: the earlier-state lower bounds form a geometric progression. By [Rhin's two-logarithm bound](https://math.deweger.net/papers/%5B35a%5DSidW-3n%2B1-v1.44%5B2010%5D.pdf) in the form used above, $|q\log3-h\log2|\ge c H^{-14}$ for $1\le h\le H$. This includes $q=0$ by reducing the constant. The form is nonzero by unique factorization. If the suffix coefficient were below one, its negative logarithm would have to be smaller than the additive correction in order to reach a strict height record. For fixed $n$, take
$$
H=\left\lfloor\frac{\log(y+1)-16\log\log(y+1)}{\log(3/2)}\right\rfloor .
$$
For all sufficiently large record heights from that start, $H\le j$ since $y+1\le(3/2)^j(n+1)$, and the correction bound is $O((\log y)^{-16})=o(H^{-14})$. Thus **every nonempty suffix of length up to $H$ has coefficient greater than one**. The actual reverse word from $y$ consequently has inverse slope less than one at every prefix in that window. This conclusion uses neither statistical drift nor an assumption on the orbit outside the observed record.

### A compact ternary restriction and a count in integer shells

On $\mathbb Z_3$ use inverse formulas $E(z)=2z$ and $O(z)=(2z-1)/3$, with $O$ legal only at residue 2 modulo three. Let $K$ consist of roots admitting a single infinite legal inverse word whose every nonempty prefix of length $h$ and odd count $q$ has slope $2^h/3^q<1$. For each fixed length the roots admitting such a prefix form a finite union of clopen residue classes. These unions are nested; their intersection is $K$, because the possible prefixes form a finitely branching tree. In particular $K$ is compact.

Put $\alpha=\log_3 2$ and $d_*=[-\alpha\log\alpha-(1-\alpha)\log(1-\alpha)]/\log2=0.9499555\ldots$. At the $m$-th odd inverse of a word counted by $K$, elapsed time is at most $\lfloor m/\alpha\rfloor$. Such a word, stopped precisely there, is specified by its $m$ occupied odd positions, so there are at most $\binom{\lfloor m/\alpha\rfloor}{m}$ choices. Each gives one legal class modulo $3^m$: the final affine map has numerator multiplying the source by a ternary unit and denominator $3^m$, and an earlier illegal division would introduce a negative ternary valuation that later steps cannot restore. Stirling's bound gives $O(3^{md_*}/\sqrt m)$ choices. This proves $\dim_{\mathrm H}K\le d_*<1$ in the usual ternary metric, hence $K$ is Haar null. Every ternary accumulation point of the actual height records lies in $K$ by the inverse-window lemma and closedness of the finite-prefix sets. Likewise every weak limit of empirical laws sampled **only at the height records** is supported on $K$. Neither statement puts full mass on $K$ for empirical laws taken at all orbit times.

The same count bounds actual integer record heights. Fix any $\sigma<1-\log_2(3/2)$ with $\sigma\ge0$, and choose $\epsilon$ strictly between $\sigma$ and $1-\log_2(3/2)$. For records $y\in[Y,2Y]$ from any $n\le Y^\sigma$, the preceding argument works uniformly with $H=\lfloor(1-\epsilon)\log_{3/2}Y\rfloor$: $H\le j$, and the correction is $O(Y^{-\epsilon})$. Its inverse word has more than $\alpha H$ odds, enough to take the first $m=\lfloor\log_3 Y\rfloor$ for large $Y$. Each class modulo $3^m$ contains at most four integers of the shell. Thus **across all such starts** there are at most $O_\sigma(Y^{d_*}/\sqrt{\log Y})$ distinct possible record heights there. This is a shell bound on the record *values*, not a census of initial integers or a bound on the clocks between records.

One can distinguish different possible rates of escape. If $\beta=\limsup_{j\to\infty}\log x_j/j>0$, then for every $0<\delta<\beta$ the times of strict records of $L_j-\delta j$ are infinite, where $L_j$ is the log prefix coefficient. Indeed $\log x_j-\log n-L_j=o(j)$ because $x_j\to\infty$ and the per-step correction tends to zero. At those times every reverse suffix has slope less than $\exp(-\delta h)$. The corresponding limiting compact set has dimension at most
$$
\frac{-\alpha_\delta\log\alpha_\delta-(1-\alpha_\delta)\log(1-\alpha_\delta)}
{\alpha_\delta\log3},
\qquad \alpha_\delta=(\log2+\delta)/\log3,
$$
by the same count. These are records of the tilted coefficient, not necessarily height records.

**Remaining implication.** These are pointwise restrictions on actual forward records of any escaping orbit, rather than statements for a random start. A contradiction still needs a dynamical restriction on how such an orbit can keep placing records in the nested inverse-prefix classes; a small Hausdorff dimension or a sparse integer shell alone does not prevent that.

### Integer roots of the compact set and a long-cycle constraint

The set $K$ contains no nonnegative integer. At zero no contracting first letter is legal. At a positive integer $y$, a legal inverse path remains positive, and in shifted coordinates its vertex after slope $\lambda$ is at most $\lambda(y+1)$. Thus a path with every prefix $\lambda<1$ stays in the finite set $[1,y]$. An infinite such path would eventually follow a reverse cycle: once a repeated vertex is found, the deterministic forward dynamics identify the cycle, and leaving it in reverse could never repeat another vertex. Every inverse lap has multiplier greater than one, because the positive forward lap has a positive additive offset and therefore coefficient below one. Hence its prefix slopes cannot stay bounded by one.

For a negative integer root use the reflected inverse dynamics of the positive subtractive map $S(x)=x/2$ on even inputs and $S(x)=(3x-1)/2$ on odd inputs. We claim more generally that an infinite reflected inverse path whose prefix slopes are bounded by any fixed $M$ cannot have a distinct tail. Suppose the tail starts at magnitude $w_0$, and absorb the finite prefix into a new slope bound $M'$. On a distinct segment of length $t$ in that tail, all odd input magnitudes are at least 3: a 1 could not leave its fixed point going forward. At most one odd input is divisible by three since after an odd step the forward subtractive map lands at residue 1, and halving preserves unit status. The [signed reciprocal estimate](descent-or-merger.md#a-signed-first-hit-barrier-to-the-full-replay) used only these distinctness and residue properties. It gives the correction bound $e^{17/72}(1+t)^{1/9}$ for the reciprocal of the product of $1-1/(3x)$ at odd inputs. The reflected magnitude at every time up to $t$ is therefore at most $w_0 M' e^{17/72}(1+t)^{1/9}$, whereas there would be $t+1$ distinct positive integers. This is impossible as $t\to\infty$.

Any repetition in reverse forces the root onto that same forward cycle. If the path ever leaves the cycle it cannot later repeat, by determinism, and the distinct-tail argument applies. Thus the **negative integer roots of $K$ are exactly phases on negative shortcut cycles whose first backward lap has all prefix slopes below one**. For these phases one lap suffices: the corresponding forward subtractive lap has coefficient above one because its additive offset is negative, so backward laps multiply by a number below one. For example $-1$ is in $K$ and $-10$ is the qualifying phase of the negative cycle through $-5,-7,-10$. This classification does not assume that the presently known negative cycles are all the cycles. It implies that a ternary limit of actual forward height records, if an integer at all, must lie on a negative cycle in such a phase.

There is a quantitative restriction at the integer limit $-1$. Suppose a positive root $y$ agrees with $-1\bmod3^J$ and actually admits an inverse word through $J$ odd inverses with every prefix slope below one. Couple it to $-1$ through those inverses. If it first doubles after $a$ odd inverses, those first $a$ odds were self-loops of the signed shadow. After the first doubling the signed branch has no repetitions (otherwise its negative root would be on a different forward cycle but still reach $-1$). Relative to the time just after that doubling, its prefix slopes are bounded by $(3/2)^a/2$. The distinct-tail estimate above, with fixed initial reflected magnitude 2 and at least $J-a$ further odd inverses, yields
$$
(1+J-a)^{8/9}\ll (3/2)^a.
$$
If $a<J/2$ this forces $a\ge (8/9)\log_{3/2}J-O(1)$, and if $a\ge J/2$ or there is no deviation the same lower bound holds for large $J$. Consequently records converging to $-1$ ternarily must have terminal odd runs that grow, with this logarithmic bound whenever $J$ is limited by their available contracting inverse window. Shadow repetition is a restriction on those actual records; it does not contradict positive integer realization of arbitrarily long finite odd runs.

### Odd-clock windows and realization of the allowed record limits

The height-record argument is stronger when the window is counted in **odd departures**, not all shortcuts. A suffix ending at a record $y$ and containing $q$ odd departures has logarithmic correction at most
$$
\frac{2}{3(y+1)}\sum_{i=1}^q (3/2)^i\ll \frac{(3/2)^q}{y+1},
$$
provided $(y+1)(2/3)^q\ge4$. Indeed, counting from the end, the $i$-th odd input has shifted height at least $(y+1)(2/3)^i$; intervening evens decrease the shifted height in forward order and cannot weaken this lower bound. If such a suffix had negative log coefficient, then the correction needed just to reach a height record would force $h\log2\le q\log3+O((3/2)^q/(y+1))$, where $h$ is its shortcut length. Thus even with no supplied clock cap, $h=O(q+1)$ in the only case that needs exclusion. Rhin's lower bound then contradicts the small correction for all suffixes of at most
$$
m=\left\lfloor\frac{\log(y+1)-16\log\log(y+1)}{\log(3/2)}\right\rfloor
$$
odd departures at sufficiently high $y$. In particular every available inverse prefix through the first $m$ odds is contracting; no “typical” count of intervening even steps was used.

This improves the shell bound. Put $\alpha=\log_3 2$. Uniformly over **all starts $n\le Y^\alpha/2$**, a record $y\in[Y,2Y]$ has at least $m_0=\lfloor\log_3 Y\rfloor$ odd departures before it, since $y+1\le(3/2)^{q_{\rm total}}(n+1)$ and $(3/2)^{m_0}\le Y^{1-\alpha}$. These $m_0$ inverses are within the contracting window just proved. Counting their ternary cylinders as above gives the same $O(Y^{d_*}/\sqrt{\log Y})$ bound, now for this larger range of starts. More generally, for a fixed $0\le\sigma<1$ the uniform shell bound for starts $n\le Y^\sigma$ is
$$
O_\sigma\!\left(\frac{Y^{\,1-(1-d_*)\min\{1,(1-\sigma)\log3/\log(3/2)\}}}
{\sqrt{\log Y}}\right).
$$
Use the minimum of $\lfloor\log_3 Y\rfloor$ and $\lfloor\log_{3/2}((Y+1)/(Y^\sigma+1))\rfloor$ odd steps. A cylinder modulo $3^m$ contributes at most $1+Y/3^m$ integers, and the preceding correction bound is uniform up to this $m$.

**The compact constraint is exactly realizable if the start is allowed to vary.** For every $p\in K$ and every $0<\epsilon<1-\alpha$, there are positive finite trajectories with record endpoints $y\to p$ in $\mathbb Z_3$, $y\to\infty$ as real integers, and starts $n\le y^{\alpha+\epsilon}$. Take an increasing finite prefix of a contracting inverse word at $p$, of length $h$ with $q$ odds. Its legality fixes one residue of $y\bmod3^q$. On that residue its endpoint increases by $2^h$ when $y$ increases by $3^q$. Since $2^h$ is a ternary unit, refine the residue modulo $3^{q+d}$ to make the endpoint congruent to $-1\bmod3^d$. Append $d$ odd inverses, and choose the representative $3^{q+d}\le y<2\cdot3^{q+d}$. The full path is legal and positive. Every inverse prefix has slope below one, and its shifted endpoint is at most its slope times $y+1$. Thus the forward path from its source $n$ makes a genuine strict record at $y$. Also
$$
n+1\le 3\cdot 2^{h+d},
$$
so taking $d$ sufficiently large relative to $h-q$ gives $n\le y^{\alpha+\epsilon}$. The original $q$ ternary digits of $p$ are preserved as the prefixes grow. Conversely, any ternary limit of such records is in $K$: with a sublinear start bound, every fixed trailing clock window is available at high $y$, and its coefficients are strictly expanding by the original record lemma.

Hence $K$ is the exact limit set for this family of **varying-start** records, not merely an enclosing null set. The unresolved implication cannot be supplied by the closed record-residue condition alone; it would need the coherence of the successive records reached by **one fixed positive start**.

**The ternary past and any logarithmic binary future can be prescribed together.** In the realization above, also fix a binary residue for the record modulo $2^L$, equivalently any desired $L$ future shortcut parities by Terras's correspondence. The residue modulo $3^{q+d}$ and this binary condition are independent by CRT. Choose the representative now in $[3^{q+d}2^L,2\cdot3^{q+d}2^L)$; the inverse source satisfies $n+1\le3\cdot2^{h+d+L}$. Put $\theta=\alpha+\epsilon<1$ and $L=\lfloor\epsilon d/(4\alpha)\rfloor$. By taking $d$ large relative to $h$ and $q$, one has
$$
\log3+(h-q)\log2+(1-\theta)L\log2<\epsilon(q+d)\log3,
$$
hence still $n<y^\theta$. Taking $d\ge h$ also ensures $L$ is bounded below by a positive constant times $\log y$ for large $y$. The prescribed future can therefore be an arbitrary word of logarithmically growing length, not merely a fixed preview.

In particular the joint limit set of the residue pairs $(y\bmod3^\infty,y\bmod2^\infty)$ for these varying-start records is exactly $K\times\mathbb Z_2$. Inclusion in the first factor follows from the record estimate, and the construction gives every pair. This rules out a contradiction based solely on the compact ternary record condition plus any desired finite binary future, without using the global dependence between records of a fixed start.

### Bounded record gaps would force a nonintegral ternary limit

There is a fixed-orbit constraint in addition to the local record set. Suppose a positive orbit is unbounded and the shortcut-clock gaps between consecutive forward height records are eventually bounded by some finite $B$. Then **at least one ternary accumulation point of its record heights is not a rational integer**. In particular a bounded-gap orbit cannot keep all its record limits at negative cycle phases, even if there were infinitely many such phases.

Let $y_i$ be the consecutive records. Write $\mathcal L$ for their ternary accumulation set and $\mathcal P$ for the accumulation set of the consecutive pairs $(y_i,y_{i+1})$. Both are compact, and both projections of $\mathcal P$ equal $\mathcal L$ by subsequence extraction. Suppose every point of $\mathcal L$ is an integer. The earlier result puts each on a qualifying negative cycle phase.

For a pair $(z,z')$ in $\mathcal P$, extract a subsequence on which the record-to-record parity word is fixed, of length at most $B$. Its reversal must be the beginning of the unique infinite contracting inverse path at $z'$. Indeed, at actual records the available inverse window grows without bound, and for every fixed length one can pass to a further subsequence with its legal inverse prefix fixed. Legality is clopen, and nested prefix extraction gives an infinite contracting path at $z'$. At an integer root such a path stays on its negative cycle by the integer-root argument. Thus the parity word from $z$ to $z'$ lies on one negative cycle.

For any fixed forward word between large actual records, the comparison of each intermediate value with the initial record is decided, eventually, by whether its coefficient is below or above one. The coefficient is never exactly one at a nonempty prefix, and its affine offset is fixed. Therefore on the negative cycle the record-to-record word ends at the **first** forward crossing of coefficient above one from $z$. To see the determinism in both directions, put cumulative log coefficients on the bi-infinite periodic parity word of that cycle. A qualifying phase is exactly a strict maximum relative to its entire past; the cumulative sum drifts upward because one forward lap has coefficient above one. Hence the first crossing sends each qualifying phase to the next qualifying phase in cyclic order, and this is a permutation of the qualifying phases. In particular every point of $\mathcal L$ has only its cycle successor and predecessor as possible adjacent limits in $\mathcal P$.

Because $\mathcal L$ is a nonempty compact set consisting of integers, it is countable, hence has an isolated point $z$ by the Baire category theorem. Its successor is isolated too: otherwise take distinct points of $\mathcal L$ tending to that successor and extract a convergent subsequence of their predecessors. Closedness of $\mathcal P$ and uniqueness force the predecessors to converge to $z$. Isolation then makes them equal to $z$ eventually, contradicting uniqueness of its successor. Iterate around the cycle. This gives a finite isolated cycle of qualifying phases in $\mathcal L$. Choose disjoint clopen neighborhoods of these phases meeting $\mathcal L$ nowhere else. The record sequence visits their union infinitely often, and cannot make infinitely many transitions across its boundary, since such transitions would have a limit in $\mathcal P$ across that boundary. Eventually all records therefore remain in this union. Their parity words between consecutive records must also eventually be the words of that negative cycle: any infinitely repeated mismatch would give an offending limiting pair and fixed word, contrary to the prefix argument. The entire forward parity sequence from a sufficiently late positive record then agrees with the sequence from a negative cycle integer. Terras's parity bijection, which holds for signed integers as well, would force equality modulo $2^h$ for every $h$, hence equality of the two integers. This is impossible.

This is a coherence restriction for an actual fixed orbit, not for varying starts. It leaves two possibilities to treat: unbounded clock gaps between records, or a nonintegral ternary record limit. The residue construction in the preceding section allows the latter on varying starts, so a further fixed-orbit obstruction is needed.

### Bounded record gaps and rational denominators

Let $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$, initially on positive integers. Fix a positive start with an unbounded orbit, and suppose its successive strict height records have eventual shortcut-clock gaps at most $B<\infty$. Write $\mathcal L\subset\mathbb Z_3$ for their accumulation set. Then either:

* $\mathcal L$ contains a ternary irrational point, or
* $\mathcal L$ contains rational points whose reduced denominators are divisible by arbitrarily high powers of two.

No bound on the **odd part** of the denominators is needed. Moreover, in the rational-only case every weak subsequential limit of the empirical record distributions is supported in the measure-theoretic sense on odd-denominator negative cycle phases, even though the accumulation set itself must include the even-denominator points.

**Limiting graph.** Retain a transition and its parity word $w$ whenever it is a subsequential limit of actual consecutive record pairs with that word. The graph projected onto pairs is compact, and both endpoint projections equal $\mathcal L$. At large actual records every such word is a first coefficient crossing: a proper nonempty prefix has slope below one and the full word has slope above one. This follows from bounded length, strict inequality of every nonempty coefficient from one, and the fixed affine offsets. In particular the edge is $z'\!=F_w(z)=(3^{q}z+b_w)/2^h$ with $1\le h\le B$ and $A_w=3^q/2^h>1$.

Assume all points in $\mathcal L$ are rational. For $z\in\mathcal L$, let $e(z)$ be the power of two in its reduced denominator (zero at $z=0$). Since each rational is ternary integral, the reduced denominator has no factor three. At every edge the odd part of the denominator is conserved: for each prime $p\ne2,3$, a negative $p$-adic valuation of $z$ is preserved by the numerator $3^q z+b_w$ and by dividing by $2^h$, whereas a nonnegative one cannot become negative. If $e(z)>0$, the odd numerator multiplier gives $e(z')=e(z)+h$. If $e(z)=e(z')=0$, each intermediate rational value is also 2-integral, since any nonintegral intermediate would stay so and increase its denominator power at every further step. At a 2-integral rational input precisely the branch selected by its numerator parity stays 2-integral. Thus on such an edge the word is the ordinary rational $T$ word, using the parity of the reduced numerator.

**Backward contraction.** Consider any infinite path following predecessor edges from a chosen rational limit. There is an eventual backward tail with $e=0$: following predecessors from $e>0$ either reaches zero or reduces $e$ by at least one at each step, and a zero never has a predecessor of positive $e$. The whole path has a common odd denominator part $d$. On the real line each inverse edge is $z\mapsto A_w^{-1}(z-b_w/2^h)$; the finite words give $\rho=\max_w A_w^{-1}<1$ and $C=\max_w |b_w|/3^q<\infty$. Every predecessor at depth $j$ has real absolute value at most $\rho^j |z|+C/(1-\rho)$. On the odd-denominator tail all points lie on the fixed lattice $d^{-1}\mathbb Z$, so some vertex repeats. Each odd-denominator edge follows the deterministic rule of the first coefficient crossing along the rational $T$ trajectory. Therefore the entire odd-denominator portion of the path lies on a rational cycle. Its forward lap has slope $A>1$ and positive offset $b$, so its fixed point is $-b/(A-1)<0$. If the chosen vertex has odd denominator, this argument applies to any specified incoming edge, so every incoming edge is the unique qualifying predecessor on its negative cycle. A rational vertex with positive $e$ has such a cycle past before its first non-2-integral transition.

If $e$ were bounded on all of $\mathcal L$, any forward chain beginning at positive $e$ would violate that bound, so $\mathcal L$ would consist solely of odd-denominator rationals. Then the transition graph on $\mathcal L$ is a disjoint union of cycles with unique successor, predecessor and transition word. Since the compact countable set $\mathcal L$ has an isolated point, the closed-graph predecessor argument of the preceding section isolates its entire finite cycle. Disjoint clopen neighborhoods of its phases, containing no other limit points, are visited infinitely often and cannot be crossed infinitely often at their boundary. Every sufficiently late actual record transition thus repeats the corresponding cycle word (any infinite mismatch gives a limiting labeled edge with a different word). If $y>0$ starts this identical future and $z<0$ is the rational phase, the difference after $h$ steps is $3^q(y-z)/2^h$. Both images are 2-integral, so $v_2(y-z)\ge h$ for all $h$, which forces $y=z$. This proves the dichotomy.

**Empirical limits.** Take a convergent subsequence of empirical record distributions and extract a further subsequence on which the corresponding empirical distributions on adjacent labeled pairs converge. The limiting pair law is supported on the limiting graph, and its two marginals are equal by telescoping. Under the rational-only hypothesis, $e$ is a measurable nonnegative integer-valued function on the countable vertex set. Along edges $e$ never decreases. Equal marginals applied to each event $e\le k$ show that almost no edge crosses that level upward; the union over $k$ shows that almost surely the two endpoint levels agree. Every positive-level vertex strictly increases $e$ on every outgoing edge, so it receives zero marginal mass. Thus the entire marginal mass is on the odd-denominator phases classified above. This is not a claim that the topological support omits their limit points.

**Obstruction to using the compact graph alone.** There is an abstract compact rational-only graph satisfying these local constraints with words of lengths one and three. Put $z_*=-1$ and $u_j=-1+(9/8)(3/2)^j$ for $j\ge0$. Label $z_*\to z_*$ and $u_j\to u_{j+1}$ by $O$, label $z_*\to u_0=1/8$ by $EOO$, and use no other edges. The formula for $EOO$ is $(9z+10)/8$, with prefix slopes $1/2,3/4$ and full slope $9/8$. The vertices $u_j$ converge to $z_*$ ternarily, making the graph compact with both projections surjective. All vertices belong to the earlier compact inverse set: follow the displayed finite history back to $z_*$ and prepend its infinite odd past. Any nonempty suffix inside a first-crossing word has slope above one, and concatenation preserves this property. In particular all inverse prefixes are legal over $\mathbb Z_3$ and contracting. But $e(u_j)=j+3$, so the real backward contraction argument cannot eliminate the entire graph. This is a model of the local limit constraints, not an infinite trajectory of a positive start. The unresolved step is to forbid irrational limits or such unbounded denominator excursions using consistency along a single positive orbit, or to handle unbounded record gaps.

#### The three-clock model and its exact integer recurrence

Let $\mathcal L_* = \{-1\}\cup\{u_j:j\ge0\}$ be the rational model above. Among unbounded positive orbits with eventual record gap at most three, the ones with ternary record accumulation set **exactly** $\mathcal L_*$ are precisely the ones for which the lengths of the odd runs between consecutive even departures tend to infinity. This is a conditional characterization, not an existence claim.

The only first-crossing record words of length at most three are $O$ and $EOO$: after an initial $E$, the only length-three word with slope above one is $EOO$. Bounded gaps and the finite affine comparisons therefore give these two words on every sufficiently late record. There must be infinitely many even departures, since the eventually all-odd word is realized only by $-1$ in the signed integers. Write $n_i$ for the even departure records, and $k_i$ for the number of additional $O$-only records after the $EOO$ word and before $n_{i+1}$. The exact identities are
$$
n_{i+1}+1=\frac{3^{k_i+2}}{2^{k_i+3}}(n_i+2),\qquad
k_i=v_2(n_i+2)-3.
$$
For the second identity, the left side is odd; the actual $EOO$ requires $n_i\equiv6\pmod8$. The odd run between successive even departures has length $k_i+2$.

If the limit set is $\mathcal L_*$, every limit of the $EOO$ sources $n_i$ is $-1$. In fact an edge labeled $EOO$ out of $u_j>0$ would have to end at $u_{j+3}$ by its denominator power. But at positive inputs $EOO$ is strictly smaller than the all-odd affine composition of length three, which sends $u_j$ to $u_{j+3}$. This comparison uses that the odd affine branch is strictly larger than the even branch at every nonnegative input, and both are increasing. Thus $n_i\to-1$ in $\mathbb Z_3$; eventually $n_i+2$ is a ternary unit and the recurrence gives $v_3(n_{i+1}+1)=k_i+2\to\infty$.

Conversely, if $k_i\to\infty$, the recurrence gives $n_i\to-1$ in $\mathbb Z_3$. For every fixed $j\ge0$, the record $j$ odd-only steps after the $i$-th $EOO$ exists for large $i$ and converges to $u_j$. If the number of such odd-only steps tends to infinity along any subsequence, the records instead converge to $-1$, because their shifted value is $(3/2)^j(9/8)(n_i+2)$. These exhaust the records and hence the limits. Setting $m_i=(n_i+2)/2^{k_i+3}$ gives the consecutive-value equation
$$
2^{k_{i+1}+3}m_{i+1}-3^{k_i+2}m_i=1,\qquad m_i\text{ odd and positive}.
$$
Whether a **single** positive start supports this indefinite recurrence with $k_i\to\infty$ is a remaining obstruction even in this explicit three-clock model.

### A two-run S-part bound on long odd streaks

Let $T(n)=n/2$ at positive even $n$ and $T(n)=(3n+1)/2$ at positive odd $n$. Fix any unbounded positive $T$-orbit. It has infinitely many even departures: an all-odd tail would require a positive value congruent to $-1$ modulo every power of two. Number its even departure values $n_0,n_1,\ldots$ after any fixed first even departure. Let $a_i\ge0$ count the odd inputs strictly between $n_i$ and $n_{i+1}$, and put $X_i=n_i+2$, $m_i=X_i/2^{a_i+1}$, $S_i=\sum_{j<i}a_j$. Unlike the three-clock model, this analysis permits consecutive even inputs and does not assume bounded gaps between records. The first halving sends $n_i$ to a value with shifted height $X_i/2$; each following odd step multiplies the shifted height by $3/2$. Therefore $a_i=v_2(X_i)-1$, $m_i$ is odd, and
$$
X_{i+1}-1=3^{a_i}m_i,\qquad
X_{i+1}=\frac{3^{a_i}}{2^{a_i+1}}X_i+1.
$$
Here $a_i=k_i+2$ in the three-clock model.

**Adjacent-run bound.** For every $\eta>0$, there is a constant $C_\eta$ independent of the orbit and $i$ such that, for $i\ge1$,
$$
2^{a_i+1}3^{a_{i-1}}\le C_\eta X_i^{1+\eta}. \tag{1}
$$
Indeed the left side divides the $\{2,3\}$-part of $X_i(X_i-1)$. Apply Bugeaud–Evertse–Győry, Theorem 2.1(i), to the squarefree quadratic $f(X)=X(X-1)$ with exponent $1/2+\eta/2$. This bound is ineffective. More generally for any fixed finite prime set $P\supseteq\{2,3\}$ and any $\eta>0$, the part of $X_i(X_i-1)$ supported on primes outside $P$ is $\gg_{P,\eta}X_i^{1-\eta}$. That outside part is the product of the outside-$P$ parts of $m_i$ and $m_{i-1}$; in particular the two cofactors cannot both remain uniformly small or supported on a fixed finite set of primes.

**Consequence for elapsed time.** Put $\lambda=\log_2 3$. The recurrence gives
$$
\log_2 X_i=(\lambda-1)S_i-i+\log_2 X_0+
\sum_{j=1}^i\log_2\!\left(1+\frac{1}{X_j-1}\right).
$$
Distinctness of the positive orbit implies the $X_j$ are distinct integers at least four, so the final sum is $O(\log(i+1))$ by the harmonic bound. Substitute this in the base-two logarithm of (1) and use
$$
a_i+\lambda a_{i-1}=S_{i+1}+(\lambda-1)S_i-\lambda S_{i-1}.
$$
It follows, for every fixed $\eta>0$ and all sufficiently large $i$ (depending on the start), that
$$
S_{i+1}\le \lambda S_{i-1}+\eta(\lambda-1)S_i.
$$
Here the term $-(1+\eta)i$ absorbs the logarithmic error and fixed constants. If $r_\eta$ is the positive root of $r^2=\lambda+\eta(\lambda-1)r$, induction from two consecutive terms gives $S_i=O_{n_0,\eta}(r_\eta^i)$. Taking $\eta\downarrow0$ proves
$$
\limsup_{i\to\infty}(i+S_i)^{1/i}\le\sqrt{\log_2 3}.
$$
Equivalently if $E(t)$ counts even departures among the first $t$ shortcut inputs of an unbounded positive orbit, then $\liminf_{t\to\infty} E(t)/\log t\ge 2/\log(\log_2 3)$. The time of $n_i$ relative to $n_0$ is exactly $i+S_i$; times between $n_i$ and $n_{i+1}$ have at least $i$ even departures and are at most the latter time. This is a pointwise necessary logarithmic lower bound, not a positive density of even inputs. In the three-clock model it excludes run counts with geometric growth above $\sqrt{\log_2 3}$, but it does not exclude $a_i\to\infty$ with, for example, linear growth of the lengths: the resulting inequality on $S_i$ allows that scale and does not establish that any such prescribed sequence is realizable.

**Limit of a one-pair argument.** For any integers $a,b\ge2$, impose $X\equiv2^{a+1}\pmod{2^{a+2}}$ and $X\equiv1+3^b\pmod{3^{b+1}}$. CRT supplies a representative $X\in[M,2M)$, $M=2^{a+2}3^{b+1}$. Then $X_i=X$ is the middle value of a genuine pair of successive runs of lengths $b,a$: take $X_{i-1}=2^{b+1}(X-1)/3^b$, which has exact two-adic valuation $b+1$ because $X-1$ is odd, and apply the displayed recurrence twice. All the corresponding starts are positive. At this middle value $2^{a+1}3^b\asymp X$. Thus no exponent strictly below one works uniformly in (1) just from the two adjacent runs. A further restriction must use a longer chain along one fixed positive start, not a stronger bound on the two congruences alone.

### Arbitrary fixed run windows force superlogarithmically many even steps

Use the positive shortcut map and the shifted even-departure variables of the preceding section: $X_i=n_i+2$ and $a_i=v_2(X_i)-1$. For every fixed integer $L\ge1$ and every $\eta>0$, there is a constant $C(L,\eta)$ such that **every positive orbit segment**, whenever it contains the indicated $L$ preceding odd runs and the indicated following run, satisfies
$$
2^{a_i+1}\,3^{B_i}\le C(L,\eta) X_i^{1+\eta},
\qquad B_i=\sum_{j=i-L}^{i-1}a_j. \tag{2}
$$
In particular along any individual unbounded positive orbit, if $E(t)$ counts even departures through the first $t$ shortcut inputs, then
$$
\lim_{t\to\infty} \frac{E(t)}{\log t}=+\infty .
$$
This improves the fixed constant in the two-run bound. It does not yield a positive lower density of even departures, and it does not preclude the three-clock model.

**Finite-window proof of (2).** Put $A_0=1$ and $A_h=\prod_{j=i-h}^{i-1}(3^{a_j}/2^{a_j+1})$ for $1\le h\le L$, all at the chosen endpoint. They are positive rational $\{2,3\}$-units, meaning their numerators and denominators involve only those primes. The affine identity is
$$
R_i:=X_i-\sum_{h=0}^{L-1}A_h=A_L X_{i-L}.
$$
Thus $|R_i|_3\le3^{-B_i}$, and $|X_i|_2=2^{-(a_i+1)}$, with $|p|_p=p^{-1}$. Each $X_{i-h}\le2^h X_i$ by the lower bound $X_{j+1}\ge X_j/2$, and $A_h/X_i\le1/X_{i-h}$ by positivity of the affine offsets.

Suppose an infinite sequence of finite histories makes the ratio in (2) unbounded. It must have an infinite subsequence with $X_i\to\infty$ on which the ratio exceeds one: for bounded $X_i$, all $X_{i-h}$ and all valuations in the fixed window are bounded. On this subsequence every $X_{i-h}\to\infty$ for $0\le h\le L$, since finitely many bounded integer values at that location have only finitely many possible images after $h$ even departures. For each of the finitely many adjacent ratios $A_{h+1}/A_h$ with $0\le h<L-1$, pass to a subsequence on which its corresponding integer run length is constant or tends to infinity. Group consecutive $A_h$'s separated by constant ratios. Choose the first term $U_k$ of each group as its representative, in their original order, so $U_1=1$. Then $\sum_{h=0}^{L-1} A_h=\sum_{k=1}^s c_k U_k$ for fixed positive rational coefficients $c_k$. The quotient $U_{k+1}/U_k\to+\infty$ across groups, since at least one intervening run length tends to infinity and the fixed multipliers are positive. Also every $U_k/X_i\to0$.

Apply the Schmidt–Schlickewei $p$-adic Subspace Theorem to $v=(X_i,U_1,\ldots,U_s)$, using coordinate forms at the real and two-adic places, and the coordinate forms with the first form replaced by $X-\sum_k c_kY_k$ at the three-adic place. All three lists consist of linearly independent forms. Clear denominators by multiplying by $2^D$, where $D$ is the largest denominator exponent among the $U_k$; the resulting integer vector $w$ is primitive. In fact the coordinate from $U_1=1$ is $2^D$ and one coordinate from the largest denominator is odd. Moreover $\|w\|_\infty\ll_L X_i^{L+1}$, since $2^D$ is a product of at most $L-1$ factors $2^{a_j+1}\le X_j\le 2^L X_i$, and $U_k\le X_i$. The product of the absolute values of these forms over the three places is invariant under the clearing factor $2^D$, and the $\{2,3\}$-unit coordinates contribute exactly one. The product is therefore
$$
X_i\,|X_i|_2\,|R_i|_3
\le \frac{X_i}{2^{a_i+1}3^{B_i}}<X_i^{-\eta}.
$$
This is at most $\|w\|_\infty^{-\delta}$ for all sufficiently large $X_i$, with $\delta=\eta/(2(L+1))>0$. Thus one proper rational subspace contains infinitely many of the vectors $w$. A nonzero rational linear relation on that subspace holds also for $v$. Dividing by $X_i$ and taking the real limit shows the first coefficient vanishes. Among the remaining nonzero coefficients divide by the $U_k$ having largest index; the separation of successive representatives shows this coefficient also vanishes, a contradiction. All subsequence selections are for a fixed $L$, and the argument is ineffective.

**Single-orbit consequence.** Set $\lambda=\log_2 3$ and $S_i=\sum_{j<i}a_j$ on a fixed unbounded orbit. The logarithmic identity of the preceding section gives $\log_2 X_i=(\lambda-1)S_i-i+O_{n_0}(\log(i+1))$. Insert this in (2) and use $a_i+\lambda B_i=S_{i+1}+(\lambda-1)S_i-\lambda S_{i-L}$. For all sufficiently large $i$,
$$
S_{i+1}\le\lambda S_{i-L}+\eta(\lambda-1)S_i.
$$
Use $L+1$ initial terms and induct with a trial upper bound $C r^i$, where $r>1$ solves $r^{L+1}=\lambda+\eta(\lambda-1)r^L$. Letting $\eta\downarrow0$ shows $\limsup_{i\to\infty}(i+S_i)^{1/i}\le\lambda^{1/(L+1)}$. Now take $L\to\infty$, after taking the limit in $i$ for each fixed $L$. It follows that $\log(i+S_i)=o(i)$. The shortcut time of the $i$-th even departure is $i+S_i$ up to a fixed initial segment, and arbitrary times are sandwiched between two adjacent such times. This proves the asserted limit. No growing-window estimate has been assumed.

**Sharpness for fixed-length local histories.** Even with $L$ fixed and arbitrarily large, the exponent one in (2) cannot be reduced uniformly over finite positive orbit segments. Prescribe preceding lengths $b_1,\ldots,b_L\ge2$ in reverse order and a following length $a\ge2$. Inverting the consecutive even-departure map at the last value $X$ gives $Y=2^{b_1+1}(X-1)/3^{b_1}$; integrality is one residue modulo $3^{b_1}$. Allowing $X$ to vary by $3^{b_1}$ moves $Y$ by $2^{b_1+1}$, a ternary unit. Repeating, each successive inversion uniquely refines the residue modulo the next factor $3^{b_j}$. Independently prescribe $X\equiv2^{a+1}\pmod{2^{a+2}}$, and take a CRT representative in $[M,2M)$ for $M=2^{a+2}3^{b_1+\cdots+b_L}$. Every backward step produces a positive even value with exact two-adic valuation $b_j+1$, since the later value is even and its shifted difference $X-1$ is odd; each new value is at least $2^{b_j+1}$. The runs are all genuine and the left side in (2) is $M/2$. Thus a next improvement in time needs either estimates uniform when the history length grows with the height, or a separate restriction using how the histories overlap along one fixed start. This bound alone still allows, for example, linearly increasing odd-run lengths.

### Growing windows with a repeated run template

For the shortcut map $T(n)=n/2$ at positive even $n$ and $T(n)=(3n+1)/2$ at positive odd $n$, retain the shifted even-departure values $X_i=n_i+2$ and run length $a_i=v_2(X_i)-1$. Fix a maximum template length $L$ **in even departures**, not in individual shortcuts. Suppose the last $r\ge1$ copies of a template with $\ell\le L$ runs are identical, the entire repeated segment has no repeated state, and the template has $B$ odd departures. Let its affine map on the shifted even-departure value be
$$
F(X)=A X+b,\qquad A=\frac{3^B}{2^{B+\ell}},\quad
b=\frac{D}{2^{B+\ell}},\quad d=3^B-2^{B+\ell}.
$$
Here $D$ is a positive integer and $d$ is odd and nonzero. For every $\eta>0$, uniformly over the template, the copy number $r$, and every such positive segment ending at $X_i$,
$$
2^{a_i+1}3^{rB}
\le C(L,\eta)\,|d|\,[D]_{\{2,3\}^{c}}\,X_i^{1+\eta}.
\tag{3}
$$
The notation $[D]_{\{2,3\}^{c}}=D\,|D|_2|D|_3$ means the part of $D$ with factors 2 and 3 removed. In particular the factor $|d|[D]_{\{2,3\}^{c}}$ is $O_L(3^{2B})$. For a one-run template of odd length $B$, $D=2^{B+1}$, so the loss is at most $2\cdot 3^B$; only one copy is lost in this case. The window may grow through the number of copies, even though its template length remains bounded.

Indeed $dF(X)+D=A(dX+D)$, so $dX_i+D=A^r(dX_{i-r\ell}+D)$. This is nonzero: vanishing would make the first and last shifted values equal. Since $dX_{i-r\ell}+D$ is an integer, $|dX_i+D|_3\le3^{-rB}$. Apply the rational $p$-adic Subspace Theorem to $(dX_i,D)$, with coordinate forms at $\infty,2$, and the sum and second coordinate at 3. The product of the form values is bounded above by
$$
|d|\,[D]_{\{2,3\}^{c}}\, X_i\,2^{-(a_i+1)}3^{-rB},
$$
because $d$ is odd. Dividing by the positive gcd to obtain a primitive vector cannot increase the product: the scaling factor is $g^{-2}|g|_2^{-2}|g|_3^{-2}\le1$. Its real norm is polynomially bounded in $X_i$, uniformly for fixed $L$. In the last copy of the template, each earlier shifted value is at most $2^L X_i$, so $B\le L(\log_2 X_i+L)$. Each affine suffix coefficient is at most $2^\ell A$, because the complementary prefix has slope at least $2^{-\ell}$; hence $b\le \ell 2^\ell A$ and $D\le \ell 2^\ell 3^B$. Also $|d|\le2^\ell 3^B$. For fixed $L$, the nonzero values of $|A-1|/A$ have a positive uniform lower bound: for each $\ell\le L$ the possible $A$'s lie on the discrete geometric sequence $2^{-\ell}(3/2)^B$, never equal to one. Therefore $|dX_i/D|=X_i|A-1|/b\gg_L X_i$.

If (3) failed for any uniform constant, an offending sequence would have $X_i\to\infty$: bounded $X_i$ bounds $B,d,D$, and the nonzero integer $dX_i+D$ then bounds $3^{rB}$ by the divisibility above. In this sequence the form product would be smaller than $X_i^{-\eta}$, hence smaller than the primitive norm to some fixed negative power. The theorem puts all sufficiently large offending vectors into finitely many proper lines. Their coordinate ratios cannot all go to infinity on a fixed line, and the second coordinate never vanishes. This contradiction proves (3); it uses dimension two regardless of the number of copies, but gives no effective constant.

**Pointwise application.** On any unbounded positive orbit, put $S_i=\sum_{j<i}a_j$ and $\lambda=\log_2 3$. Along any subsequence of endpoints with bounded template length and $r\to\infty$, (3) and $\log_2 X_i=(\lambda-1)S_i-i+O_{n_0}(\log(i+1))$ give
$$
\limsup\frac{rB}{S_i}\le\frac{\lambda-1}{\lambda}.
$$
In fact $(a_i+1)+(r-2)B\lambda\le(1+\eta)\log_2 X_i+O_{L,\eta}(1)$; divide by $S_i$, drop the nonpositive $-i$ term, and let $\eta\downarrow0$. Here $S_i\to\infty$ on every unbounded orbit, since a tail consisting entirely of even inputs cannot exist. Thus a long train of a bounded-complexity template cannot by itself account for more than about $36.9\%$ of the entire preceding odd clock. This does not force long histories to contain such trains. In particular the three-clock model allows nonrepeating schedules of diverging lengths.

**Quantitative target for arbitrary growing windows.** Write $C(L,\eta)$ instead for the constants in the general fixed-window estimate (2). If, for one fixed sufficiently small $\eta>0$, one could prove $\log_2 C(L,\eta)\le K e^{cL}$ for all $L$ and fixed $K,c>0$, then every unbounded positive orbit would satisfy $E(t)\gg_{n_0}(\log t)^2$. This is conditional, not a consequence of the qualitative Subspace Theorem. To see the transfer, put $z_i=\log S_i$ once $S_i\ge2$, and choose $L_i=\lfloor z_{i+1}/(2c)\rfloor$ for all sufficiently large $i$; the preceding superlogarithmic result gives $1\le L_i\le i$. The putative constant contributes at most $K\sqrt{S_{i+1}}$ to the logarithmic form of (2). The exact telescoping identity above and the negative linear term in $i$ then give
$$
(1-\eta(\lambda-1))S_{i+1}
\le \lambda S_{i-L_i}+K\sqrt{S_{i+1}}+O_{n_0,\eta}(1).
$$
Thus $z_{i+1}-z_{i-L_i}\le C'$ for a fixed $C'$. Since $z_i$ is nondecreasing, $z_{i+1}^2-z_{i-L_i}^2\le 2C'z_{i+1}\le K'(L_i+1)$. Induction from finitely many initial terms gives $z_i^2=O_{n_0}(i)$. The shortcut time $i+S_i$ and the sandwich between two adjacent even departures then give the claimed conditional bound. No estimate on the growth of the constants in (2), or coverage by repeated templates, has been proved here.

#### Compression by the reduced rational fixed point

Repetition is sufficient for (3), but not necessary for a dimension-two argument. For **any** actual run window from an earlier shifted even-departure value $Y$ to $X=X_i$, let its slope be $A=3^B/2^{B+\ell}$ with $B$ odd inputs and $\ell\ge1$ even inputs. Write its affine fixed point as $-p/q$ in lowest terms, with $q>0$. Then $p\ne0$, $q$ is odd (the original denominator is $3^B-2^{B+\ell}$), and
$$
qX+p=A(qY+p).
$$
If $X\ne Y$, neither side is zero. For every $\delta>0$, there is a constant independent of both window length and affine parameters such that
$$
2^{a_i+1}3^B
\ll_\delta q\, [|p|]_{\{2,3\}^{c}}\,X\,
       \max(qX,|p|)^\delta .
\tag{4}
$$
In particular, along any sequence of windows with $X\to\infty$ and $\max(q,|p|)=X^{o(1)}$, the mixed power on the left is at most $X^{1+o(1)}$, irrespective of repetition. Even the weaker conditions $\log(q[|p|]_{\{2,3\}^{c}})=o(\log X)$ and $\max(q,|p|)\ll X^M$ for some fixed $M$ suffice.

Use the same two-dimensional Subspace Theorem forms as before, on the pair $(qX,p)$. Without normalization their product is at most $q[|p|]_{\{2,3\}^{c}} X/(2^{a_i+1}3^B)$, since $|qX|_2=2^{-(a_i+1)}$ and $|qX+p|_3\le3^{-B}$. Passing to a primitive pair can only reduce the product as above. If the left side of (4) exceeds its displayed right side with constant one, the product is smaller than $\max(qX,|p|)^{-\delta}$, which is at most the primitive norm to the power $-\delta$. There are only finitely many exceptional lines. On any such line the ratio $qX/p=\alpha$ is a fixed nonzero rational with $\alpha\ne-1$, since the return was nontrivial. There, $v_2(X)=v_2(\alpha)+v_2(p)$ and $B\le v_3(qX+p)=v_3(\alpha+1)+v_3(p)$. Consequently
$$
2^{a_i+1}3^B \le
2^{v_2(\alpha)}3^{v_3(\alpha+1)}[|p|]_{\{2,3\}}
\ll_\alpha |p|\asymp_\alpha qX.
$$
Increasing the constant over the finitely many lines proves (4) without excluding any nontrivial window.

The new coverage question is whether a single putative escaping orbit must admit long suffixes with compressed reduced fixed points in the explicit sense following (4). An arbitrary prescribed finite history need not have such compression: for one run of length $a\ge2$ the reduced fixed point has numerator $2^{a+1}$ and denominator $3^a-2^{a+1}$, already of size comparable to that of legal endpoints chosen of order $3^a$ by the preceding CRT construction with one fixed following run. Thus the distinction is a requirement on the orbit's windows, not just on the finite-word fixed-point formula.

### Gluing bounded-gap record windows by their rational fixed points

Write $T(x)=x/2$ at even positive integers and $T(x)=(3x+1)/2$ at odd positive integers. Extend $T$ to rationals of odd reduced denominator using numerator parity. Let $y_j$ be the successive forward height records of one unbounded positive orbit, with eventual shortcut gaps at most a fixed $G$. Discard a finite initial part, so that every record word has multiplicative coefficient strictly above one (the fixed-window affine comparison proved earlier). For any window of complete record words, its **proxy** is the rational cycle formed by repeating the window's shortcut parity word, aligned at its initial record. There are constants $0<m\le M<\infty$ depending only on $G$ such that every proxy phase at a record boundary belongs to $[-M,-m]$.

To see this, for each of the finitely many allowed record words write its affine map $F_w(z)=A_w z+b_w$, with $A_w>1,\ b_w>0$. Choose $m,M$ enclosing $b_w/(A_w-1)$ for all these words. The inverse is a convex average of $z$ and its negative fixed point $-b_w/(A_w-1)$ with weights $A_w^{-1}$ and $1-A_w^{-1}$. Therefore each inverse maps $[-M,-m]$ into itself and contracts, so the unique fixed point of any composition lies there, at every aligned record boundary. The formal complete-window fixed point has odd denominator; if one of its formal branch steps disagreed with numerator parity, the reduced denominator would acquire a factor of two and that exponent would grow at every subsequent step, making the formal return impossible. Thus it is an actual rational $T$-cycle. Its reduced denominator $q$ is the same at every phase and coprime to six, since the affine return denominator before reduction divides $3^b-2^h$, with $b>0$ odds and $h\ge b$ shortcut steps.

**Exact overlap test.** Two such windows of the same actual orbit have denominators $q_1,q_2$. At any record anchor in their overlap, let $b$ be the number of odd inputs of the shared past up to that anchor and $h$ be the shortcut length of the shared future from it. If
$$
3^b 2^h > (M-m)\, q_1 q_2,
\tag{5}
$$
then their proxy phases at the anchor coincide. Indeed if these are $p_1/q_1,p_2/q_2$, the shared past affine word makes their difference divisible by $3^b$ in $\mathbb Z_3$: the difference is the difference at the start of the overlap times the word's slope. The shared future word similarly makes their difference divisible by $2^h$ in $\mathbb Z_2$, by applying the slope formula forward and using 2-integrality at its end. Thus the integer $p_1q_2-p_2q_1$ is divisible by $3^b2^h$ but has absolute value at most $(M-m)q_1q_2$. It must be zero. On record-aligned overlaps (5) is strongest at their right endpoint: shifting the anchor across one complete record word replaces its factor $2^{h_w}$ with $3^{b_w}>2^{h_w}$.

If a chain of windows covers a full forward tail and every successive pair satisfies (5), they all follow the same rational cycle, with the phases aligned. Equality at the overlap anchor gives the same future by determinism and the same past along the cycle by uniqueness of the periodic predecessor. The positive record at the start of the tail then has the entire future parity word of a negative rational phase. For every $k$, the affine formula implies these two starts agree modulo $2^k$, since their images after $k$ steps are 2-integral. This forces equality, contradicting their signs.

**Denominator influx at every large fixed scale.** Fix any $0<\epsilon<1/2$. For every sufficiently large integer $N$ depending on $G,\epsilon$, infinitely many windows of $N$ consecutive record gaps on any such orbit must satisfy
$$
q_i>3^{(1/2-\epsilon)b_i},
$$
where $b_i$ is the number of odd inputs in the window starting at record $i$. Otherwise all sufficiently late consecutive windows have $q_i q_{i+1}\le 3^{(1/2-\epsilon)(b_i+b_{i+1})}$. Their shared past at the right endpoint has at least $b_i-G$ odd inputs, $b_{i+1}\le b_i+G$, and $b_i\ge N$. The logarithm base three of the quotient in (5) before the factor $M-m$ is thus at least $2\epsilon N-3G/2$, which suffices for gluing if $N$ is large enough. Another useful finite version: if $r$ consecutive $N$-window starts all have $q_i\le Q$ and $3^{N-1}>(M-m)Q^2$, their union of $r+N-1$ record gaps glues. If it starts at positive record $y$, its length in shortcuts is at most $\log_2(Q(y+M))$: the nonzero numerator $q(y-z)$ of the initial difference with the proxy $z$ is divisible by $2^h$ and is at most $Q(y+M)$. Thus stretches of low-denominator windows have a finite, start-dependent length bound, not a uniform bound.

**Explicit limitation in the three-clock model.** With record words $O$ and $EOO$ one may use $[-10,-1]$, since these are their individual fixed points. An all-$O$ window has denominator one. A window containing exactly one $EOO$ has reduced denominator exactly $3^b-2^{b+1}$, where $b\ge2$ is its total odd count. Rotate the word to start at the $EOO$, and write shifted height $u=x+1$. The repeated window maps $u$ to $3^b(u+1)/2^{b+1}$, whose fixed point has numerator $-3^b$ and denominator $3^b-2^{b+1}$, with no cancellation. Undoing the shift and rotating preserve the reduced denominator. More generally a proxy that is not the $-1$ fixed point and shares an $O$-only factor of length $j$ must have $q\ge3^j/(M-m)$ by (5), using an all-$O$ proxy of denominator one. These are finite-word controls: sparse $EOO$ defects can produce high-denominator windows even when all nearby windows missing the defects have denominator one. Thus the gluing result does not eliminate that sparse-defect model or unbounded record gaps. A remaining route would control how often the expensive windows can interrupt gluing on one fixed orbit.

#### Exactly two defects: large cancellation forces a repeated template

In the three-clock record language, a window with exactly two $EOO$ words can be rotated to two successive even departures separated by $a,b\ge2$ odd inputs, respectively. All such finite words occur on positive integer segments by the parity-class correspondence (choose a sufficiently large representative of the word's binary residue). Set $B=a+b$. The reduced denominator of its rational proxy is exactly
$$
q(a,b)=\frac{3^{a+b}-2^{a+b+2}}
             {\gcd(3^a+2^{a+1},\,3^b+2^{b+1})}.
\tag{6}
$$
In fact on $u=x+1$ a block is $u\mapsto(3/2)^a(u+1)/2$, and the two-block offset has numerator $3^b(3^a+2^{a+1})$ over $2^{a+b+2}$. The raw return denominator is coprime to six. Reducing it modulo $3^a+2^{a+1}$ replaces it by $-2^{a+1}(3^b+2^{b+1})$; the latter power of two is a unit in the gcd. This proves (6); rotation and the integer shift preserve the reduced denominator.

If $a=b$ the gcd cancels the repeated-copy factor and $q=3^a-2^{a+1}$. If $a\ne b$, the denominator is nearly full-sized: for every $\eta>0$,
$$
q(a,b)\gg_\eta 3^{(1-\eta)(a+b)}.
\tag{7}
$$
To prove this, put $u_a=-3^a/2^{a+1}$ and $u_b=-3^b/2^{b+1}$, both units outside $\{2,3\}$. Let $d$ denote the gcd in (6), which is coprime to six. The sum over finite primes other than 2 and 3 of the negative parts of $\log\max(|u_a-1|_p,|u_b-1|_p)$ is exactly $-\log d$; the remaining places only make the all-place sum smaller. Apply Corvaja–Zannier, Proposition 2, which confines unusually small all-place sums for these units to finitely many pairs and multiplicatively dependent pairs. Here dependence $u_a^j=u_b^k$ would force $ja=kb$ and $j(a+1)=k(b+1)$ from the two valuations. Hence $j=k$ and then $a=b$ for nontrivial exponents. For unequal lengths this gives $\log d\le \eta\max(h(u_a),h(u_b))+O_\eta(1)\le \eta(a+b)\log 3+O_\eta(1)$. The raw denominator is at least $(1-4(2/3)^4)3^{a+b}$, yielding (7).

An elementary bound is available as well. If $a\ne b$ and $g=\gcd(a,b)$, note that $(3/2)^a\equiv(3/2)^b\equiv-2\pmod d$. Raising these congruences to $b/g,a/g$ gives $d\mid((-2)^{|a-b|/g}-1)$. Together with $d\le3^{\min(a,b)}+2^{\min(a,b)+1}$, this gives $d\ll 3^{\alpha(a+b)/(1+2\alpha)}$ with $\alpha=\log_3 2$: use the minimum of $\min(a,b)$ and $\alpha|a-b|$ for the base-three exponent. This already gives an exponent strictly above $1/2$ for $q$, whereas (7) improves it to $1-o(1)$.

The case distinction is exact for two defects, not for arbitrary windows: with more defects the numerator is a sum of different products, not just a product of one unit and a two-term sum. The next algebraic question is whether large gcd cancellations for three or more defects force a repeat or another short algebraic relation among their run lengths. Sparse unequal defects therefore remain a concrete obstruction to low-denominator coverage, not a positive escaping example.

#### Exactly three defects: full denominator except for a repeated single run

Let $T$ be the positive shortcut map used above, and in an $O,EOO$ record window rotate to three successive blocks with one even departure each and respective odd lengths $a_1,a_2,a_3\ge2$. Put $B=a_1+a_2+a_3$. If the lengths are all equal to $a$, the reduced rational proxy denominator is $3^a-2^{a+1}$, since the window is a triple repeat. Otherwise, for every $\eta>0$ the proxy denominator satisfies
$$
q(a_1,a_2,a_3)\gg_\eta 3^{(1-\eta)B}.
$$
Thus, also at exactly three defects, a positive asymptotic fraction of cancellation is possible only from the repeated single run. This is a statement about finite words, not a claim that any positive infinite trajectory follows them.

**The two functions whose values cancel.** Let $\rho=3/2$ and $t_i=\rho^{a_i}/2$. On the shifted variable $u=x+1$, the $i$-th block acts by $u\mapsto t_i(u+1)$. Set
$$
F=t_1t_2t_3-1,\qquad G=1+t_3+t_2t_3.
$$
The offset of the full word is $F+G$. Therefore its raw denominator $3^B-2^{B+3}$ loses precisely the outside-$\{2,3\}$ gcd of $F,G$, using denominators that are powers of two. Here the outside gcd is the positive integer with valuation $\min(v_p(F),v_p(G))$ at every prime $p\ne2,3$; both functions take values integral there. The raw denominator is coprime to six and is $\asymp 3^B$ for $B\ge6$.

Suppose the logarithm of this gcd exceeds $\eta B\log3$ along infinitely many nonconstant triples. Use Levin's multivariate gcd theorem in its outside-$S$ form: for coprime Laurent polynomials on a torus at $S$-unit inputs, the outside-$S$ log gcd is below any fixed positive multiple of the maximum input logarithmic height away from finitely many translates of proper subtori. Laurent monomials used to clear negative exponents are units outside $S$, so do not change this gcd; any pure coordinate factors can be removed without affecting it. Here $S$ consists of the real, two-adic, and three-adic places, and the heights of the three $t_i$'s are at most $B\log3$. The common zero locus of $F,G$ in the torus is the rational curve parametrized by
$$
t_2=t,\qquad t_3=-1/(1+t),\qquad t_1=-(1+t)/t,\qquad t\ne0,-1 .
$$
In particular the two functions are coprime. Passing to a subsequence in one exceptional translate imposes a fixed nontrivial affine linear relation with integer coefficients on the lengths $a_i$: binomial equations on a coset, compared to one fixed tuple in it, become equations in integer exponents of $\rho$.

**Rank two reduces to rank one.** The character $t_1^{w_1}t_2^{w_2}t_3^{w_3}$ restricts to the common-zero curve as a nonzero sign times $t^{w_2-w_1}(1+t)^{w_1-w_3}$. It is constant only when all $w_i$ are equal. A plane of that latter kind fixes $B$, and thus cannot contain infinitely many positive length triples. Otherwise the plane's translated subtorus meets the common-zero curve in finitely many points, so on its two-dimensional torus the restrictions of $F,G$ remain coprime Laurent polynomials. Parametrize its integer exponent lattice by a base point and a fixed basis; the two free variables are then powers of $\rho$, and their logarithmic heights are $O(B)$, with constant allowed to depend on this plane. Apply the same gcd theorem with a sufficiently small multiple for these heights. A further exceptional translate gives a second independent affine relation. Constant nonzero restrictions, if present, already bound the gcd. Hence any remaining infinite exceptional sequence of triples is on an integer affine line. Rank-zero restrictions permit only finitely many triples.

**Rank one.** Write an unbounded subsequence of the line as $a_i=m_i n+c_i$ with integers $m_i\ge0$, $\sum_i m_i=D>0$, and $n\to+\infty$. The slopes can be taken nonnegative because all lengths are at least two along the sequence. Set $c=c_1+c_2+c_3$, and substitute $t_i=(\rho^{c_i}/2)x^{m_i}$. If the two Laurent polynomials in $x$ have no common nonzero root, a Laurent Bézout identity with fixed rational coefficients bounds their outside-$S$ gcd at every $x=\rho^n$: clear the fixed coefficient denominators and evaluate away from 2 and 3. Thus it suffices to classify possible common roots.

At a root $\xi$ of $F$ we have $\xi^D=2^{c+3}/3^c$. Put $g=\gcd(D,c,3)\in\{1,3\}$, $N=D/g$, and $R=2^{(c+3)/g}/3^{c/g}>0$. Then $\xi^N=R\zeta$ with $\zeta^g=1$. The elements $1,\xi,\ldots,\xi^{N-1}$ are linearly independent over $K=\mathbb Q(\zeta)$. Indeed $x^N-R\zeta$ is irreducible there by the binomial criterion of Vahlen–Capelli. If $\zeta=1$, the valuations of $R$, together with $N$, have gcd one by the choice of $g$, and $R>0$ also precludes the negative fourth-power exception over $\mathbb Q$. If $\zeta$ is primitive of order three, $g=3$ and the valuations of $R$ are consecutive up to sign. For any odd prime $p\mid N$, a $p$-th power $R\zeta$ in $K$ would make its norm $R^2$ a rational $p$-th power, impossible from those valuations. For $2\mid N$, $\zeta$ is a square in $K$; a positive rational is a square in the imaginary quadratic field $K$ only if it is already a square in $\mathbb Q$, which $R$ is not. The other Capelli obstruction would require a fourth power equal to $-R/4$ in $K$, since $\zeta$ is a fourth power there. For $w=A+B\sqrt{-3}$ with rational $A,B$, a nonzero $w^4$ cannot be negative rational: that would force $w^2$ purely imaginary, hence $A^2=3B^2$. This proves the independence.

The three terms of $G(\xi)$ have exponents $0,m_3,m_3+m_2$ with positive rational coefficients before reduction by $\xi^N=R\zeta$. If $G(\xi)=0$, there can be no singleton exponent class modulo $N$, by independence. Since there are only three terms, all three exponents must be in the same class, so every $m_i$ is a multiple of $N$. On $F=0$, cyclic rotation multiplies $G$ by a unit monomial, and thus preserves its vanishing.

* If only one $m_i$ is positive, rotate to omit that variable from $G$. The other two $t_i$'s are positive constants, so $G\ne0$. This treats $g=1$ and the $g=3$ distribution $(0,0,3)N$.
* For the distribution $(0,1,2)N$, rotate to put $m_3=0$. Then $t_3=\rho^{c_3}/2$ with $c_3\ge2$, and $F=G=0$ imply $t_1=-1/(1+t_3)$. But $1+t_3=(3^{c_3}+2^{c_3+1})/2^{c_3+1}$ is not an $S$-unit: its numerator is greater than one and coprime to six. All the substituted $t_i$'s at $\xi$ are algebraic $S$-units, since $\xi^D$ is one. This is impossible.
* For $(1,1,1)N$, write $t_i=r_i\zeta$ with positive rational $r_i=(\rho^{c_i}/2)R$. If $\zeta=1$, positivity again excludes $G=0$. Otherwise $1+r_3\zeta+r_3r_2\zeta^2=0$ forces $r_3=r_2=1$ by the quadratic minimal polynomial of $\zeta$, and $F=0$ gives $r_1=1$. Hence $c_1=c_2=c_3$, so the lengths on this line are all equal.

This eliminates every nonconstant exceptional line. Thus the lost gcd is $\ll_\eta 3^{\eta B}$, proving the assertion. Neither the result nor its proof supplies a bound on the frequency of unequal three-defect windows on a single escaping orbit. The corresponding four-defect rank-one calculation allows four monomials, so unlike this proof residue classes can split into two cancelling pairs. That is a separate cancellation case, not covered by the three-term argument.


#### A primitive four-defect family with an exact large cancellation

The three-defect conclusion does not extend to primitive four-defect words. For every integer $a\ge3$, take the successive odd-run lengths $(a-1,a,a+1,a)$ between four even departures. Their cyclic length word is primitive: it has neither period one nor period two, and a smaller period of its shortcut parity word would have to permute the four even departures cyclically. All four runs are of length at least two, so an arbitrarily large positive representative of the prescribed parity class realizes this finite word using the record words $O$ and $EOO$.

Put $P=3^a,\ Q=2^{a+1},\ z=P/Q$ and $\rho=3/2$. The four shifted affine multipliers are $z/\rho,z,\rho z,z$. The product minus one is $F=z^4-1$; the rotated three-suffix sum with constant term is $G=1+z+\rho z^2+\rho z^3=(1+z)(1+\rho z^2)$. As before the actual offset equals $F+G$, and the lost gcd is exactly the outside-$\{2,3\}$ gcd of $F,G$. It contains $P+Q$, since the common factor $1+z$ has that numerator, prime to six. After removing the common factor, one needs only the outside-$\{2,3\}$ gcd of $(z-1)(z^2+1)$ and $1+\tfrac32 z^2$. The factors $z^2+1$ and $1+\tfrac32 z^2$ have no common non-$\{2,3\}$ prime: their difference after multiplying the first by $3/2$ is $-1/2$. Any such prime common to $z-1$ and $1+\tfrac32 z^2$ would divide $5$; but $z=(3/2)^a/2\equiv2$ or $3\pmod5$, never one. Thus the exact reduced denominator is
$$
q=\frac{P^4-Q^4}{P+Q}=(P-Q)(P^2+Q^2)\asymp3^{3a}.
$$

Here the odd clock is $4a$, and a fraction $1/4+o(1)$ of the raw logarithmic denominator cancels although the word is primitive. The three-defect proof fails exactly where four monomials can split into two cancelling pairs. This finite family does not produce a positive escaping orbit. It rules out transferring the full-denominator conclusion to all larger primitive windows just from absence of literal repetition; the next question is which other short algebraic relations can cause comparably large cancellation.

#### Sharp cancellation bound for primitive four-defect windows

For the positive shortcut map $T$, take a word of four even departures with intervening odd lengths $a_1,\ldots,a_4\ge2$, and write $B=\sum_i a_i$. Call the cyclic length word primitive when it is not a repetition of a word of length one or two. For every $\epsilon>0$ its reduced rational proxy denominator satisfies
$$
q\gg_\epsilon 3^{(3/4-\epsilon)B}.
$$
The primitive family just above attains the exponent $3/4$. Asymptotically, one quarter is therefore the most logarithmic cancellation possible at exactly four departures, apart from literal repetition. The proof concerns finite words, all realizable by choosing a sufficiently large positive binary representative of their prescribed parity class.

Put $\rho=3/2,\ t_i=\rho^{a_i}/2$. The offset of the four shifted maps $u\mapsto t_i(u+1)$ is $F+G$, where $F=t_1t_2t_3t_4-1$ and $G=1+t_4+t_3t_4+t_2t_3t_4$. The raw denominator $3^B-2^{B+4}$ is $\asymp3^B$ and coprime to six. As in the three-defect proof, the lost factor is exactly the outside-$\{2,3\}$ gcd of $F,G$, after evaluating the rational functions at the unit tuple. We prove that it is $\ll_\epsilon 3^{(1/4+\epsilon)B}$.

**Reduction to fixed affine lattices.** If the bound failed, select, among integer affine lattices admitting infinitely many primitive counterexamples with $\log \gcd>(1/4+\epsilon)B\log3$, one of smallest rank. The full integer lattice is allowed initially; fixed exceptions do not affect such a sequence. Write the lengths on the lattice as $a_i=c_i+\mathbf m_i\cdot\mathbf n$ using a fixed integral basis, and put $c=\sum c_i$. The sum of the exponent vectors is nonzero, since otherwise $B$ would be fixed and there would be only finitely many positive tuples. Choose torus coordinates $x,\mathbf y$ so that the sum vector is $D>0$ along the first primitive coordinate. Thus $t_i=(\rho^{c_i}/2)x^{r_i}\mathbf y^{\mathbf v_i}$ and $F=0$ means $x^D=2^{c+4}/3^c$. The coordinates at all actual inputs are powers of $\rho$, with logarithmic heights $O(B)$ for this fixed lattice.

The following observations apply on any component $x=\xi$ of $F=0$. If $t_i=t_j$ identically in the free coordinates on that component, their free exponents agree. The two- and three-adic valuations of their ratio add to $4(r_i-r_j)/D$, so $r_i=r_j$; its three-adic valuation then gives $c_i=c_j$. Hence the corresponding lengths are identically equal on the lattice. Similarly, if $t_i$ is a constant root of unity on the component, its free exponents vanish and its two valuations add to $4r_i/D-1$. Both vanish, so $r_i=D/4,\ c_i=c/4$, i.e. $a_i=B/4$ on the lattice. At such an index $t_i=(\rho^{c/4}/2)\xi^{D/4}$, independent of which index has these exponents.

If the four terms in $G$ split into two cancelling pairs, there are exactly three pairings. Pairing the constant with $t_4$ forces $t_2=t_4=-1$; pairing it with $t_2t_3t_4$ forces $t_1=t_3=-1$. The other pairing gives $t_2=t_4$ and $t_1=t_3$, so the lattice has period-two lengths and cannot provide primitive tuples. The two opposite-$-1$ alternatives cannot both occur on one primitive lattice, since together their length identities make all four lengths equal. In rank one either alternative forces four to divide both $D$ and $c$, since the relevant index has integral $m_j=D/4$ and $c_j=c/4$; thus it can occur only when $g=4$. When one occurs, rotate it to $a_2=a_4=B/4$, write $z=t_2=t_4$, and note the identities $t_1t_3=z^2$, $F=z^4-1$, $G=(1+z)(1+t_3z)$ on the whole lattice. The associated pair type can vanish only at $z=-1$, giving the factor $1+z$.

**Rank at least two.** At a common component $x=\xi$, group the four monomials by their exponents in the free coordinates. Singleton groups cannot vanish. If all four are in one group, the three successive differences of their free exponent vectors force $\mathbf v_4=\mathbf v_3=\mathbf v_2=0$, and also $\mathbf v_1=0$ since the total is zero. This contradicts rank at least two. Hence we have two cancelling pairs, and the common factor on a primitive lattice is at most $1+z$ as above; $F$ has only simple roots in the first coordinate. Its outside-$\{2,3\}$ size is $3^{B/4}+2^{B/4+1}$ when present. After removing the common factor the two Laurent polynomials are coprime. Levin's outside-$S$ gcd theorem, at a sufficiently small exponent in terms of the $O(B)$ coordinate heights, places any remaining large gcds on finitely many translates of proper subtori. On our unit inputs their character equations impose additional independent integer affine equations on the exponent parameters. One such lower-rank lattice would contain infinitely many counterexamples, contrary to minimality. A nonzero constant remainder already bounds the gcd. This rules out rank at least two.

**Rank one: the possible root classes.** Write the line $a_i=m_i n+c_i$ with $m_i\ge0,\ \sum m_i=D>0,\ n\to+\infty$; the orientation and nonnegativity follow from the lower bounds on all four lengths. Set
$$
g=\gcd(D,c,4)\in\{1,2,4\},\quad N=D/g,\quad
R=2^{(c+4)/g}/3^{c/g}.
$$
Then every root of $F$ has $\xi^N=R\zeta$ with $\zeta^g=1$. Over $\mathbb Q(\zeta)$, $x^N-R\zeta$ is irreducible, except that for $\zeta=\pm i,\ 2\mid N,\ 2\mid c/4$ it splits into two irreducible binomials of degree $N/2$. The verification uses Vahlen–Capelli as follows.

For real $\zeta$ the two valuations of $R$ and $N$ have gcd one. If $\zeta=-1$, the only additional issue is $R/4$ being a fourth power when $4\mid N$. For $g=2$, $4\mid N$ implies $c/2$ is odd, so the three-adic valuation excludes this. For $g=4$, the valuations of $R/4$ are $c/4-1,-c/4$, which cannot both be multiples of four. For $\zeta=\pm i$, put $k=c/4$. The norm of $R\zeta$ from $\mathbb Q(i)$ is $R^2$, with valuations $2(k+1),-2k$; these exclude odd prime power obstructions. A fourth power $R\zeta/(-4)$ would give norm $R^2/16$, whose valuations $2(k-1),-2k$ are not both multiples of four. Finally $R\zeta$ is a square in $\mathbb Q(i)$ exactly when $R/2$ is a rational square (write the square as $(A+iB)^2$), i.e. $k$ is even. In the split case put $s=(2/3)^{k/2}$. The two radicands at degree $N/2$ are $U=\pm s(1\pm i)$, with the sign of $i$ chosen for $\zeta$. Their norms are $R$, with consecutive absolute valuation exponents $k+1,-k$ up to sign, so no prime power is possible, and the norm of $U/(-4)$ is $R/16$, whose valuations $k-3,-k$ also exclude the fourth-power obstruction. This proves the root-class claim.

For a root of minimal degree $J=N$ or $N/2$ over its indicated field, group the terms of $G(\xi)$ by their exponents $0,m_4,m_4+m_3,m_4+m_3+m_2$ modulo $J$. Irreducibility makes the residue powers independent. A common root either gives two cancelling pairs, already treated, or all $m_i$ are multiples of $J$.

**Rank one: exclusion and counting.** For $\zeta=1$ in an all-in-one residue class, all $t_i$ are positive, so $G\ne0$. We use this elementary observation for the other cases: if the four $t_i$'s are rational outside-$\{2,3\}$ units, two of them are negative, and the other two are constant multipliers $A=\rho^a/2,B'=\rho^b/2$ with $a,b\ge2$, then $F=G=0$ implies repetition or is impossible. If the negative terms are opposite, rotate to $t=(A,-u,B',-v)$. Then $v=(1+1/A)/(1+B')$, so $3^a+2^{a+1}$ and $3^b+2^{b+1}$, coprime to six, must have the same outside-$\{2,3\}$ prime valuations. They are equal and strict monotonicity gives $a=b$ and $u=v$, hence period two by the component observation above. If the negatives are adjacent, rotate to $t=(-u,-v,A,B')$. Then $AB'v=1+B'+AB'$. The latter sum has three-adic valuation zero and two-adic valuation exactly $v_2(AB')$, because $AB'$ has strictly smallest two-adic valuation. It is larger than $AB'$ and cannot be the positive unit $2^{v_2(AB')}$ required by those valuations.

For real $\zeta=-1,\ g=2$ in an all-in-one group, the nonnegative integers $m_i/N$ sum to two. Either all $t_i$ are positive, or there are two negative $t_i$'s and two positive constant multipliers, the case just excluded. Thus no primitive common root in this class. For $\zeta=\pm i$, whenever all $m_i$ are multiples of $N$, the four terms of $G$ lie on the real or imaginary axes with phases powers of $i$. If both axes occur, vanishing requires two terms on each axis, giving two cancelling pairs. The primitive opposite-$-1$ case cannot occur here: $t_j=-1$ would require $m_j=D/4=N,\ c_j=c/4$, where $t_j=\zeta$. If only the real axis occurs, all $m_i/N$ are even and sum to four. Either all $t_i$ are positive, or there are two negatives with the other two positive constants, already excluded. This also excludes any primitive paired case at $\zeta=\pm i$ independently of the grouping.

It remains to bound the contribution of the split $\zeta=\pm i$ classes when some $m_i$ is not a multiple of $N$. A common root must be in the all-in-one group modulo $J=N/2$, so each $m_i/J$ is integral. If both conjugate pairs of radicands $U$ were common, substitute $V=U/s$. The resulting rational polynomial for $G$, with powers $m_i/J$, would vanish at all four roots of $V^4+4$. Reducing modulo this polynomial groups its four terms by exponents modulo four. A singleton cannot vanish; two pairs would again give a primitive paired case at $\zeta=\pm i$, impossible. If all four are in one group, every $m_i/J$ is a multiple of four, so all $m_i$ are multiples of $N$, also impossible. At most one conjugate pair of the split classes can therefore be common, contributing $2(N/2)=D/4$ roots.

This split contribution cannot coexist with a common real $\zeta=-1$ class. At such a real root, all-in-one grouping would require every $m_i$ divisible by $N$. A paired grouping instead forces the opposite family $F=z^4-1,\ G=(1+z)(1+t_3z)$ after rotation. At $\zeta=\pm i$ that family has $z=\zeta$, and a common root would force $t_3=-1/z=z$, giving equality of all four lengths by the component observation. Finally the $\zeta=1$ class cannot arise by pairing on a primitive line: a paired opposite identity forces $g=4$ and $t_j=\zeta=1$ at that class, not $-1$. The only remaining real negative class has $g=4$, contributing at most $D/4$ roots. In total there are at most $D/4$ common roots for a primitive line.

Let $H(x)$ be the rational polynomial gcd of the two one-variable polynomials on that line. All roots of $F$ are simple, so $\deg H\le D/4$. After removing $H$, a fixed Bézout identity bounds the remaining outside-$\{2,3\}$ gcd. The outside-$\{2,3\}$ part of $H(\rho^n)$ is at most $C\,3^{n\deg H}$: clear its fixed coefficient denominators and multiply by $2^{n\deg H}$. Thus the lost factor is $O(3^{B/4})$ on this line, excluding the last minimal-rank case. This proves the uniform asymptotic bound without bounding the number of high-cancellation windows on any actual orbit.

#### Prime numbers of even departures retain the full denominator

Fix any prime $\ell$, and consider a finite record word formed from $\ell$ even departures with at least two odd inputs in each intervening run, of lengths $a_1,\ldots,a_\ell$. Put $B=\sum a_i$. Unless all the lengths are equal, the reduced denominator satisfies $q\gg_{\ell,\epsilon}3^{(1-\epsilon)B}$ for every $\epsilon>0$. For all equal lengths $a_i=a$, repetition instead gives $q=3^a-2^{a+1}$. Thus the full-denominator behavior at two and three departures extends to every fixed prime number of departures, whereas four has the quarter-cancellation phenomenon. There is no uniformity in $\ell$ in this assertion.

To see this for primes $\ell\ge5$, use the segmented even/odd shortcut map and shifted coordinates above. Put $t_i=\rho^{a_i}/2$, $\rho=3/2$, and take $F=\prod_i t_i-1$ and $G=1+t_\ell+t_{\ell-1}t_\ell+\cdots+t_2\cdots t_\ell$. The outside-$\{2,3\}$ gcd of their values is the exact lost factor of the raw denominator $3^B-2^{B+\ell}\asymp_\ell 3^B$. That denominator is coprime to six. Use Levin's outside-$S$ gcd theorem and the same minimal-rank argument as for four departures: any violation along infinitely many nonconstant words would yield a fixed integer affine lattice of smallest rank. On this lattice write $t_i=(\rho^{c_i}/2)x^{r_i}\mathbf y^{\mathbf v_i}$ using torus coordinates in which $F=0$ becomes $x^D=2^{c+\ell}/3^c$, $D>0$, $c=\sum c_i$. Here $\sum r_i=D$ and $\sum\mathbf v_i=0$. The case $D=0$ fixes $B$ and admits no infinite sequence. It suffices to show that $F,G$ remain coprime on this lattice: outside-$S$ gcd estimates for the coprime restrictions would then put infinitely many counterexamples into a smaller affine lattice, since the input heights on the fixed lattice are $O(B)$.

For any root $x=\xi$ in the torus, put $g=\gcd(D,c,\ell)\in\{1,\ell\}$, $N=D/g$, $R=2^{(c+\ell)/g}/3^{c/g}$. Then $\xi^N=R\zeta$, $\zeta^g=1$, and $x^N-R\zeta$ is irreducible over $\mathbb Q(\zeta)$. If $\zeta=1$, this is the binomial criterion over $\mathbb Q$, using the two valuations of $R$ and $N$ with gcd one and the positivity of $R$. Otherwise $\zeta$ is a primitive $\ell$-th root of unity. The primes 2 and 3 are unramified in $\mathbb Q(\zeta)$, since the discriminant of $1+x+\cdots+x^{\ell-1}$ is $\pm\ell^{\ell-2}$ (take the norm of its derivative $\ell\zeta^{\ell-1}/(\zeta-1)$ at a primitive root). Thus at primes over 2 and 3 the valuations of $R\zeta$ are $c/\ell+1,-c/\ell$; no prime divides both. The exceptional fourth-power case of Vahlen–Capelli is also impossible, since the valuations of $R\zeta/(-4)$ are $c/\ell-1,-c/\ell$, which are not both divisible by four. This proves irreducibility.

At a common component $x=\xi$ group the $\ell$ terms in $G$ first by their free-variable exponents and then by their exponents of $\xi$ modulo $N$. Each nonempty group's reduced coefficient is a sum of positive rational multiples of powers of $\zeta$. Independence of $1,\xi,\ldots,\xi^{N-1}$ over $\mathbb Q(\zeta)$ requires every such coefficient to vanish. If $\zeta=1$ this is impossible. Otherwise the only rational relation on $1,\zeta,\ldots,\zeta^{\ell-1}$ is proportional to their full sum. Hence each vanishing group needs at least $\ell$ terms, one of each root-of-unity exponent class. There are only $\ell$ terms in all, so they form one group. The free exponents of all successive suffix products must coincide; taking successive differences gives every $\mathbf v_i=0$. This excludes rank at least two.

On a rank-one line choose $n\to+\infty$ and write $a_i=m_i n+c_i$ with $m_i\ge0$. All consecutive differences of first-coordinate suffix exponents must be multiples of $N$, so $m_i/N$ are nonnegative integers summing to $\ell$. The cumulative suffix exponents modulo $\ell$ must occupy all $\ell$ distinct classes. No increment can be zero, including the omitted first run's increment (otherwise the last cumulative exponent is $\ell$, duplicating zero). Thus every increment is one. The coefficients in the vanishing relation are now the successive suffix products of the positive rationals $(\rho^{c_i}/2)R$, starting with the coefficient one for the empty suffix. They are equal, so all these individual factors are one, including the omitted first factor by $\prod t_i=1$. It follows that all $c_i$ are equal as well. This line consists entirely of repeated words and cannot supply the nonconstant counterexamples. Equivalently on every remaining rank-one line the restrictions are coprime, with a fixed Bézout bound on the outside gcd. This completes the proof for fixed prime $\ell$.

The argument depends on the prime cyclotomic relation, not on the size of the prime alone. For composite departure counts multiple vanishing groups can share a common component; the exact four-departure cancellation shows this is a real obstruction. To use these finite classifications for the fixed-start problem one would still need control of the growth of the constants in the prime length and a theorem linking the resulting high-denominator windows to actual descent or a contradiction to escape.

### A single growing odd corridor per packet cannot persist

Let $T(x)=x/2$ at positive even integers and $T(x)=(3x+1)/2$ at positive odd integers. Fix any finite shortcut parity word $W$, any integer $a\ge0$, and any integer $d\ge1$. No positive integer orbit can have an eventual shortcut parity tail
$$
W O^a,\quad W O^{a+d},\quad W O^{a+2d},\quad\ldots .
$$
No hypothesis about record gaps or prior growth is needed. One may start the tail at any iterate of the original positive orbit. In particular no actual orbit has eventually arithmetically increasing run lengths between every successive even departure, or has only one arithmetically growing odd run per fixed packet with all the other parities fixed. Every prescribed finite prefix still has positive integer realizers by the parity-class correspondence.

**Exact packet recurrence.** Use the shifted value $u=x+1$, so $O$ acts by $u\mapsto(3/2)u$ and $E$ by $u\mapsto(u+1)/2$. Write $W$ in these coordinates as $u\mapsto B u+C$, where $B=3^s/2^h$ for word length $h$ and odd count $s$, and $C$ is a nonnegative integer divided by $2^h$, positive if $W$ contains an even input. Let $u_j$ be the shifted value before packet $j$, and put $c=C/B$, $q=(3/2)^d$, and $M=B(3/2)^a$. Exact iteration gives
$$
u_{j+1}=M q^j(u_j+c),\qquad
P_N=M^N q^{N(N-1)/2},\qquad
u_N/P_N=u_0+c\sum_{j=0}^{N-1}P_j^{-1}.
$$
All $u_j$ are integers on an actual trajectory, and $v_2(P_N^{-1})=N(h+a)+dN(N-1)/2\to\infty$. Thus in $\mathbb Q_2$,
$$
u_0=-c\,T_q(M^{-1}),\qquad T_q(z)=\sum_{j\ge0}z^j q^{-j(j-1)/2}.
$$
If $C=0$ this would give $u_0=0$, impossible. Otherwise $c$ is a nonzero rational, and the series value is irrational in $\mathbb Q_2$ by the following published single-point estimate.

**The numerical hypothesis is satisfied for every $d$.** Use Väänänen–Wallisser (1989), pp. 200–201, with one argument, derivative order zero, and place 2. Their function is $f_q(z)=\sum_{j\ge0}q^{-j(j+1)/2}z^j$, so $T_q(M^{-1})=f_q(q/M)$ and $q/M$ is nonzero rational. For $q=3^d/2^d$, the paper's height is $3^d$, and its cutoff parameter is $\gamma=1-\log 2/\log 3<(3-\sqrt5)/2$. For an exact strict check, $2^8>3^5$ gives $\gamma<3/8$, and $9^2>16\cdot5$ gives $3/8<(3-\sqrt5)/2$. The condition excluding ratios of distinct arguments is vacuous. The resulting $\mathbb Q$-linear independence of $1$ and $f_q(q/M)$ contradicts the displayed identity with integer $u_0$.

**Effective finite shadow bound for fixed packet parameters.** If a positive start $x$ realizes just the first $N$ packets, the same finite affine identity shows
$$
v_2\big((x+1)+c\,T_q(M^{-1})\big)
\ \ge\ N(h+a)+dN(N-1)/2.
$$
Indeed the finite partial-sum expression equals $u_N/P_N$, and each omitted term also has at least this valuation, because $c\in\mathbb Z[1/3]$ and the packet lengths are nonnegative. Clear the fixed odd denominator of $c$. The quantitative linear-form estimate in the same theorem gives
$$
N(h+a)+dN(N-1)/2\ \le\ K_{W,a,d}\log_2(x+1)+O_{W,a,d}(1)
$$
with effectively computable constants. Here the integer coefficients in the linear form are the denominator times $x+1$ and the fixed numerator of $c$; their maximum is $O_W(x+1)$. If $c=0$, use $v_2(x+1)\le\log_2(x+1)$ directly. Thus for fixed packet parameters, $O_{W,a,d}(\sqrt{\log(2+x)})$ packets are possible from an individual start. This does not contradict the existence of finite prefix lifts with varying and growing starts.

**What fails for more than one growing slot.** For the even-departure recurrence $X_{j+1}=3^{a_j}X_j/2^{a_j+1}+1$ above, suppose a period of $k$ run slots has $a_{kn+r}=b_r+d_r n$ with $d_r\ge0$ and $D=\sum_r d_r>0$. Write $B_r=\sum_{s<r}b_s$, $D_r=\sum_{s<r}d_s$, $B=\sum_r b_r$. The same normalization gives the necessary identity
$$
1-X_0=\sum_{r=0}^{k-1} 2^r(2/3)^{B_r}\, T_{(3/2)^D}\big(2^k(2/3)^{B+D_r}\big)
\qquad\text{in }\mathbb Q_2 .
$$
This comes from grouping the sum of reciprocals of prefix multipliers by $j=kn+r$, and does not assert that any such schedule has an integer realizer. One growing slot can be rotated to the last position, making every $D_r=0$ so all arguments collapse to one, in agreement with the packet result. With two or more growing slots, generally there are several argument classes modulo powers of the base. The cited 1989 theorem does **not** cover two inequivalent points here: already at two points and derivative order zero its cutoff is $(5-\sqrt{17})/4<1/4$, while $\gamma>1/3$ by $2^3<3^2$. A stronger multipoint result, a special functional identity, or some separate dynamical restriction is needed. In particular the proof does not rule out general run lengths tending to infinity.

#### Uniform bound on arithmetic stretches, even when the first length varies

Fix the shortcut word $W$ and the positive increment $d$. The finite-shadow estimate can be made uniform in the initial odd-run length $a$: for any $a\ge0$ and any positive start $x$, if the first $N$ packets $W O^{a+dj}$, $0\le j<N$, are exact, then
$$
N\ll_{W,d}1+a+\sqrt{\log(2+x)}.
$$
The constants are effective. This is not obtained by letting $a$ vary in a theorem whose constants were allowed to depend on it.

Write $a=a_0+dk$ with $0\le a_0<d$ and $k\ge0$. Start the template indexing hypothetically at $a_0$ without requiring any positive trajectory to have realized its first $k$ packets. With the preceding notation put $z_0=(B(3/2)^{a_0})^{-1}$, $q=(3/2)^d$, $V_j=z_0^j q^{-j(j-1)/2}=2^{H_j}/3^{S_j}$, where
$$
H_j=j(h+a_0)+d j(j-1)/2,\qquad S_j=j(s+a_0)+d j(j-1)/2.
$$
The packet series at index $k$ is $T_q(z_0 q^{-k})$, and its exact identity
$$
V_k T_q(z_0 q^{-k})=T_q(z_0)-\sum_{j<k}V_j
$$
follows directly by shifting the series index. Apply the earlier finite congruence at index $k$ and multiply by $V_k$. It follows that
$$
v_2\!\left(V_k(x+1)-c\sum_{j<k}V_j+cT_q(z_0)\right)\ge H_{k+N}.
$$
All rational coefficients are integral after multiplication by $3^{S_k}$ and the fixed odd denominator of $c$; the multiplication does not change the valuation. The maximum of the resulting coefficients is $O_{W,d}(3^{S_k}(x+1))$, because the $V_j$'s are bounded and summable in the real absolute value, uniformly over the $d$ possibilities for $a_0$. With $c\ne0$, apply Väänänen–Wallisser to these integer linear coefficients at the fixed rational argument $qz_0$. This gives $H_{k+N}\ll_{W,d}1+S_k+\log(2+x)$, which implies the claimed bound after taking square roots. For $c=0$ the congruence itself gives $H_{k+N}-H_k\le\log_2(x+1)$, and also gives the claimed bound.

**A restriction along one orbit.** Number the even-departure values of any positive orbit with infinitely many even departures, and let $a_i$ be the odd run between the $i$-th and the next. If $a_i\le C(i+1)$ for all large $i$, then for each fixed integer $b$ and $d\ge1$, the number of indices $i<J$ where $a_i\ne b+di$ is $\gg\log J$ as $J\to\infty$, with constants allowed to depend on the start and the chosen schedule. In fact the value $x_i$ at even departure $i$ has $\log(2+x_i)=O(i^2+1)$: each odd shortcut multiplies the shifted value $x+1$ by $3/2$, whereas each even shortcut weakly decreases it. Thus a stretch matching $b+di$ exactly from index $i$, with $W=E$ and $a=b+di$, lasts at most $C'(i+1)$ packets by the uniform estimate. There must be infinitely many discrepancies. Consecutive sufficiently late discrepancy indices $j,j'$ satisfy $j'-j-1\le C'(j+2)$, so $j'+2\le(C'+2)(j+2)$. Induction bounds the $m$-th discrepancy index by a constant times $(C'+2)^m$, giving the logarithmic lower bound. The result excludes agreement with a fixed arithmetic schedule up to errors whose successive indices have unbounded ratios. It does not exclude regular bounded oscillations, arbitrary linear-scale runs, or escaping orbits in general.

### A conditional denominator barrier from the real orbit normalization

Let $T$ be the positive shortcut map. Fix a positive unbounded orbit $x_j=T^j(x_0)$ with eventual forward height-record gaps at most a finite $G$ in shortcut time. As before discard its initial record segment until each record-to-record word has strict multiplicative coefficient above one. Write $o_t$ for the number of odd inputs before shortcut time $t$ and $c_t=3^{o_t}/2^t$. There is a positive real number
$$
K=\lim_{t\to\infty}x_t/c_t.
$$
If $K$ is algebraic, then for each $\eta>0$, at every sufficiently late record anchor time $t$ and for every finite record-aligned window containing that anchor, its reduced proxy denominator $q$ and the odd count $B$ of that entire window satisfy
$$
3^B\ll_{G,K,\eta}q^{2+\eta}3^{\eta o_t}.
\tag{8}
$$
Both the start and end of the window are records in the retained tail. No bound on the window length is assumed. In particular, a subsequence of windows with $B\ge\delta o_t$ for some fixed $\delta>0$, and $\log q=o(B)$, would force $K$ transcendental. This is a condition on a fixed integer orbit, not an exclusion unless additional information about its normalization or its windows is available.

**Uniform error in physical height.** Above the finite cutoff the finitely many possible record words have coefficients at least a fixed $\lambda_0>1$. At most two incomplete end pieces of lengths at most $G$ enter a comparison between times $t\le j$; between them each full record word has length at most $G$. The one-step coefficients are between $1/2$ and $3/2$. Hence $c_j/c_t\ge C_G\lambda_0^{(j-t)/G}$ for some $C_G>0$. The exact ratio increment is $(2c_{j+1})^{-1}$ at odd input times and zero otherwise, so $K$ is finite and positive, and
$$
0\le D_t:=Kc_t-x_t
=\sum_{\substack{j\ge t\\x_j\ {\rm odd}}}\frac{c_t}{2c_{j+1}}\ll_G 1.
$$
Only this bounded-gap estimate is used here, not a general assertion about all positive orbits.

**Two primes plus the real error.** At anchor $t$ let the proxy phase be $z=p/q$ in lowest terms. It belongs to the fixed negative real interval of the record-proxy lemma and has denominator coprime to six. Write $b_-$ for the odd count before the anchor within the window and $b_+$ for the remaining odd count, so $B=b_-+b_+$; denote by $h$ the remaining shortcut length. Because proxy and actual orbit share the whole window's parities, the affine difference formula gives $v_3(qx_t-p)\ge b_-$ from the past, and $v_2(qx_t-p)\ge h$ from the future. At the final record of the window the proxy phase $z'$ is again bounded. Consequently
$$
Kc_t-(x_t-z)=\frac{D_{t+h}+z'}{3^{b_+}/2^h},
\qquad
\left|Kc_t-(x_t-z)\right|\ll_G 2^h/3^{b_+}.
$$

Put $U=2^t(qx_t-p)$, $V=q3^{o_t}$. These are integers, $U/V=(x_t-z)/c_t$, and their real norm is $\ll_{G,K}q3^{o_t}$. Apply the $p$-adic Subspace Theorem over the places $\infty,2,3$ with real forms $U-KV,V$ and coordinate forms at both finite places. The product of the absolute values is at most
$$
V^2|K-U/V|\,2^{-t-h}\,3^{-o_t-b_-}
\ll_G q^2\,3^{-B}.
$$
Passing to the primitive pair does not increase that product. If (8) fails with a sufficiently large fixed constant, this is bounded by a fixed multiple of the primitive norm to the power $-\eta$, so such pairs lie on finitely many fixed rational lines. Their ratios tend to $K$ uniformly as the anchor goes to infinity, since $D_t$ and $z$ are bounded and $c_t$ grows. A line with any other finite ratio is impossible at sufficiently late anchors. Equality $U/V=K$ is impossible if $K$ is irrational. If $K$ is rational and nonzero, equality would make $Kc_t=x_t-z$ a two-adic integer, while $v_2(Kc_t)=v_2(K)-t<0$ for large $t$. Thus all exceptional lines are eliminated, proving (8).

For example, if the bounded-gap orbit has all-odd stretches of length at least a fixed positive fraction of the elapsed odd clock infinitely often, the stretches eventually contain an all-odd record window after discarding at most $G$ initial shortcuts. Its rational proxy is $-1$ with $q=1$, so the normalization must be transcendental. No such restriction is obtained when all odd stretches are sublinear and the long windows have large denominators. In particular, a proof that all such orbit normalizations are algebraic would exclude the proportional-burst case, but neither that proof nor an analogous contradiction for the remaining cases is known here.

#### Exact obstruction to a two-slot one-value reduction

For comparison with the arithmetic-packet approach, take two growing slots of equal positive even increment $2e$, with $a_{2n}=b_0+2en$, $a_{2n+1}=b_1+2en$. Set $q_0=(3/2)^e$, $Q=q_0^4$, $Z=4(2/3)^{b_0+b_1}$, $c=2(2/3)^{b_0}$. The prior necessary value is $T_Q(Z)+cT_Q(Z/q_0^2)$. Whenever $e-b_0-b_1$ is even, put $z=2(3/2)^{(e-b_0-b_1)/2}$, so $z^2/q_0=Z$. Separating the even and odd terms in $T_{q_0}$ gives exactly
$$
T_Q(Z)+cT_Q(Z/q_0^2)
=\frac{1+c/z}{2}T_{q_0}(z)+\frac{1-c/z}{2}T_{q_0}(-z).
$$
The negative-argument coefficient vanishes only if $b_1-b_0=e$, in which case the **whole** run schedule was already arithmetic. In every other case of this reduction the arguments remain inequivalent modulo integer powers of the positive base $q_0$, and the one-point irrationality theorem does not decide their linear combination.

There is also an obstruction to pairing the original two arguments by bilateral-theta reflection. For a general $k$-slot schedule the arguments above have the form $2^k(2/3)^{B+D_r}$; their sums of two- and three-adic valuations are all $k>0$. Multiplication by a power of the base $Q=(3/2)^D$ preserves this sum, whereas reflection $z\mapsto1/(Qz)$, the argument pairing in the bilateral sum, negates it. Therefore none of these arguments is the reflected partner of another, even after a base-power shift. These are failures of two specific reductions, not a claim that the general two-slot rationality question is open in all possible formulations.

#### Fixed rational shadows under supercritical drift, without bounded record gaps

The same normalization argument gives a shadow restriction without any bound on record gaps. For one positive shortcut orbit let
$$
\alpha=\liminf_{t\to\infty}t^{-1}\log c_t>0,\qquad
\beta=\limsup_{t\to\infty}t^{-1}\log c_t,\qquad c_t=3^{o_t}/2^t .
$$
Its real normalization $K=\lim x_t/c_t$ exists by the positive affine correction series. Fix any rational shortcut cycle of common reduced denominator coprime to six, and consider a sequence of actual integer orbit windows ending at times $t\to\infty$ that match consecutive parities of this fixed rational cycle, with the phase allowed to vary. Let $B_t$ count their odd inputs. If $K$ is algebraic then
$$
\limsup \frac{B_t}{t}\le\frac{\beta-\alpha}{\log 3}.
\tag{9}
$$
In particular, if the odd-input frequency has a limit strictly above $\log_3 2$, algebraic normalization forbids any fixed rational cycle matching on windows that capture a positive fraction of elapsed time in odd inputs. The case of frequency one and proportional all-odd bursts is not vacuous from frequency alone; for that case, such bursts force transcendence.

Indeed for every fixed $0<\varepsilon<\alpha$, eventually $e^{(\alpha-\varepsilon)t}\le c_t\le e^{(\beta+\varepsilon)t}$. The correction series converges and its physical error $D_t=Kc_t-x_t$ is $O_\varepsilon(e^{(\beta-\alpha+2\varepsilon)t})$ by summing the geometric upper bound for $1/c_{j+1}$ over $j\ge t$. Use the end of the matching window as anchor and its rational cycle phase $z=p/q$ there. The actual and rational affine difference along the whole past window gives $v_3(qx_t-p)\ge B_t$. The finitely many phases keep $z$ bounded, so the same integer pair $U=2^t(qx_t-p),V=q3^{o_t}$ has norm $O(q3^{o_t})$, and the mixed-place product is at most
$$
q^2 (D_t+|z|)\,3^{-B_t}.
$$
For algebraic $K$, the primitive-pair Subspace Theorem argument above removes all exceptional lines for large $t$: the ratios tend to $K$, and equality with rational $K$ again violates two-adic integrality. Thus for each $\eta>0$, $3^{B_t}\ll_{\eta,K,q,\varepsilon} e^{(\beta-\alpha+2\varepsilon)t}3^{\eta o_t}$. Divide the logarithm by $t$, use $o_t\le t$, then send $\eta,\varepsilon$ to zero. This proves (9) under drift bounds rather than record-gap bounds. For a hypothetical zero-frequency of even steps it still leaves the case in which all matching odd bursts are sublinear in time, as well as the case of transcendental normalization.

### Rational shadow bounds from the actual future minimum

Let $x_0$ be any positive integer whose orbit under the shortcut map $T$ is unbounded. Write $x_t=T^t(x_0)$, $o_t=\#\{j<t:x_j\text{ odd}\}$, $c_t=3^{o_t}/2^t$, and $m_t=\min_{j\ge t}x_j$. No state repeats, since a repeated state gives a periodic, bounded tail; thus $m_t\to\infty$. The translated-interval estimate already used in [the tail correction](#a-logarithmic-height-bound-for-mismatched-tail-minima), with its exponent $0<\eta<1$, gives
$$
\sum_{j\ge t} \frac1{x_j}\ll m_t^{-\eta}\log(2m_t).
$$
Since $\log(x_{j+1}/c_{j+1})-\log(x_j/c_j)$ equals $\log(1+1/(3x_j))$ on odd steps and zero otherwise, $K=\lim x_t/c_t\in(0,\infty)$ exists. If $D_t=Kc_t-x_t$, exponentiating the logarithmic tail sum and using $e^u-1=O(u)$ for bounded $u\ge0$ yields
$$
0\le D_t\ll x_t m_t^{-\eta}\log(2m_t).
\tag{10}
$$
This estimate needs neither a bound on record gaps nor a positive lower exponential drift.

Suppose $K$ is algebraic. Fix $\varepsilon>0$. For all sufficiently late anchors $t$, let an arbitrary finite matching window $[s,v)$ contain $t$ ($s\le t\le v$). By matching we mean there are rational phases $z_j$ for $s\le j\le v$ with odd denominator, following the same shortcut branches as the integer orbit, with parity read in $\mathbb Z_2$. Require that $z_s\in\mathbb Z_3$, that the reduced denominator $q$ of the anchor phase $z_t$ be prime to six, and that $z_t\ne x_t$. No periodicity, bounded phase size, or fixed $q$ is required. If $B$ is the number of odd departures in this window, then
$$
3^B\ll_{\varepsilon,K}
q^2\bigl(1+|z_v|+x_v m_v^{-\eta}\log(2m_v)\bigr)
\bigl(q3^{o_t}(1+|z_t|/c_t)\bigr)^\varepsilon .
\tag{11}
$$

To prove (11), write $z_t=p/q$, $h=v-t$, $b_-=o_t-o_s$, $b_+=o_v-o_t$. By the assumption $z_s\in\mathbb Z_3$, the shared past multiplies the integer–rational difference by $3^{b_-}/2^{t-s}$, giving $v_3(qx_t-p)\ge b_-$. For the future, the endpoint phase has odd denominator, giving $v_2(qx_t-p)\ge h$. Over the reals,
$$
Kc_t-x_t+z_t=(D_v+z_v)\,2^h/3^{b_+}.
$$
Put $U=2^t(qx_t-p)$ and $V=q3^{o_t}$. Both are nonzero integers. With real forms $U-KV,V$ and coordinate forms at $2$ and $3$, the product of absolute values is at most $q^2|D_v+z_v|\,3^{-B}$ by the two valuations and the real identity. The real norm of the pair is at most a constant depending on $K$ times $q3^{o_t}(1+|z_t|/c_t)$, since $x_t/c_t\le K$. Passing to a primitive pair does not increase the product. Schlickewei's Subspace Theorem says that pairs with product smaller than the inverse $\varepsilon$-power of their norm lie on finitely many rational lines. **Every** fixed line with nonzero finite ratio $U/V$ can be removed uniformly as $t\to\infty$, because $v_2(U/V)\ge t+h$. This also removes a line $U=KV$ if $K$ is rational. Neither coordinate axis occurs. Thus the product is at least the inverse $\varepsilon$-power of the displayed norm bound for all sufficiently large $t$, uniformly over the allowed matching windows. Substituting (10) proves (11).

For a fixed rational cycle of denominator prime to six, setting $t=v$ gives the rate bound
$$
\limsup_{v\to\infty}\frac{B_v}{v}
\le \frac{1}{\log 3}\limsup_{v\to\infty}
\frac{\log x_v-\eta\log m_v}{v}
$$
along any infinite sequence of matching endpoints. Indeed $1\le m_v\le x_v\le(x_0+1)(3/2)^v$ and $c_v\to\infty$, so the logarithmic factors cost $o(v)$ and then $\varepsilon\downarrow0$. In particular, if the odd-input frequency has a limit, it is at least $\log_3 2$ since $c_v\to\infty$. If the limit is exactly $\log_3 2$, then $\log x_v=o(v)$ and any fixed rational cycle matching a positive fraction of the elapsed clock in odd departures forces transcendence of $K$. For frequencies strictly above the threshold, the previous supercritical estimate (9) can be stronger; one can use the smaller error bound when both are available.

A long matching window is not a consequence of (10). For example, for each length $L$ the signed all-odd word is realized by $2^L-1$, but that finite realization varies the positive start with $L$ and proves nothing about repeated long shadows on a single orbit. The open implication is to show either that an escaping integer orbit must furnish windows violating (11) when its $K$ is algebraic, or that the dynamics supplies independently incompatible restrictions on its $K$. Neither algebraicity nor the needed coverage by matching windows has been established.

#### A critical expanding parity model with no long fixed-cycle shadows

Critical drift and summable affine correction, even together with exact binary realizability at every depth, do not imply the matching-window hypothesis. This is a model obstruction, not a positive-integer counterexample. Let $\theta=\log_3 2$, $s(t)=\lfloor\theta t+\sqrt t/10\rfloor$ for integer $t\ge0$, and take the parity bit $w_t=s(t+1)-s(t)$. The increments before taking the floor lie between $\theta$ and $\theta+1/10<1$, so all bits are zero or one. Its coefficients satisfy $\log c_t=s(t)\log 3-t\log 2=(\log3)\sqrt{t}/10+O(1)$. Consequently $c_t\to\infty$, $t^{-1}\log c_t\to0$, and $\sum_t 1/c_t<\infty$. To see summability, group terms with $k^2\le t<(k+1)^2$ and bound that group's sum by $O((2k+1)e^{-k\log(3)/10})$. Starting from any positive real value and applying the **prescribed** even and odd affine branches, the normalized trajectory $x_t/c_t$ converges to a finite positive limit, so this model grows without bound and its reciprocal sum converges. These are affine real iterates, not necessarily a trajectory of the integer map. Terras's parity bijection realizes every prefix by positive integer starts and the entire sequence by one two-adic integer.

Yet for all $u,L\ge0$ the number of ones in the window $[u,u+L)$ differs from $\theta L$ by at most $1+\sqrt L/10$, using $\sqrt{u+L}-\sqrt u\le\sqrt L$. For any fixed periodic parity word of period $P$ and $a$ ones per period, every phase on a length-$L$ window differs from $(a/P)L$ by at most $P$. Equality of windows would force
$$
|\theta-a/P|L\le P+1+\sqrt L/10.
$$
Here $\theta$ is irrational, since $3^a=2^P$ is impossible for positive integers $a,P$. The inequality bounds matching lengths by a constant depending only on the fixed word. Thus the obstruction cannot be bypassed by assuming that critical growth alone forces even one unbounded sequence of matching lengths for a fixed rational cycle. One needs information specific to the single positive integer that realizes the entire parity sequence, not just finite binary realizations and the real drift envelope.

### Growing rational tangencies rule out smooth critical parity profiles

**Proved for this class of prescribed tails.** Let $T(n)=n/2$ for positive even integers and $(3n+1)/2$ for positive odd integers. Put $\theta=\log_3 2$. For every $c>0$, $b\in\mathbb R$ and $0<\gamma<3/5$, no positive integer has a shortcut parity tail
$$
w_t=\lfloor f(t+1)\rfloor-\lfloor f(t)\rfloor,\qquad
f(t)=\theta t+c t^\gamma+b,
\tag{12}
$$
for all sufficiently large integer times $t$. The floor differences are eventually binary because $f'(t)$ is eventually in $(0,1)$. In particular the square-root model above is not the infinite parity of any positive integer, even up to changing a finite prefix.

**Height estimate if (12) holds.** Let $x_t=T^t(n)$, let $o_t$ count odd departures before $t$, and put $A_t=3^{o_t}/2^t$. Summing (12) on the assumed tail gives $\log A_t=c(\log3)t^\gamma+O(1)$. Under either shortcut branch,
$$
\frac{x_{t+1}}{A_{t+1}}-\frac{x_t}{A_t}=\frac{w_t}{2A_{t+1}},
$$
where on the finite prefix $w_t$ denotes the actual parity. The positive increments are summable because $\sum_t\exp(-c(\log3)t^\gamma)<\infty$ (integral comparison). Thus $\log x_t=c(\log3)t^\gamma+O(1)$ and $x_t\to\infty$. In particular no state can repeat.

**Construct long pieces periodic with a growing period.** Take the infinitely many upper continued-fraction convergents $p/q$ of the irrational $\theta$, with $0<\delta=p/q-\theta<q^{-2}$, and set $u=(c\gamma/\delta)^{1/(1-\gamma)}$. On the positive real axis the function $g(t)=f(t)-(p/q)t$ has its maximum at $u$. Write $H=u^{1-\gamma/2}/\sqrt q$. For $0\le h\le u/2$ there are constants depending only on $c,\gamma$ such that
$$
g(u)-g(u+h)\asymp_{c,\gamma}u^{\gamma-2}h^2,\qquad
|g'(u+h)|\ll_{c,\gamma}u^{\gamma-2} h.
$$
Both follow by integrating $-g''(x)=c\gamma(1-\gamma)x^{\gamma-2}$ on $[u,3u/2]$. Since $H/u\to0$ and $u^{\gamma-2}H^2=1/q$, by time $u+C H$ the drop exceeds $3/q$ for some fixed $C$. For $k=\lfloor qg(u)\rfloor-2$, take the interval $I_q$ on the decreasing branch where
$$
(k+1/4)/q\le g(t)\le(k+3/4)/q .
$$
Both levels lie less than $3/q$ below the maximum, so $I_q\subseteq[u,u+C H]$. The derivative bound on that range is $O_{c,\gamma}(1/(qH))$; the mean-value theorem therefore gives $|I_q|\gg_{c,\gamma}H$. For integer $t\in I_q$, adding $g(t)-k/q\in (0,1/q)$ to $(pt+k)/q$ cannot change its floor. Thus
$$
\lfloor f(t)\rfloor=\left\lfloor (pt+k)/q\right\rfloor
\qquad(t\in I_q\cap\mathbb Z).
$$
On the consecutive departures with both endpoints inside $I_q$, the prescribed bits are $q$-periodic. This means periodic on the finite interval only; there is no claim about their extension beyond it.

**Integer obstruction.** Since $u\gg_{c,\gamma} q^{2/(1-\gamma)}$, we have $q=o(H)$ and $H/u^\gamma=u^{1-3\gamma/2}/\sqrt q\to\infty$ for $\gamma<3/5$; for the latter the exponent from the displayed lower bound on $u$ is $(3-5\gamma)/(2(1-\gamma))>0$. There are therefore two equal parity blocks at starts $j$ and $j+q$ in $I_q$, of common length $L\gg H$. For any two integer starts following the same length-$L$ word with $a$ odd bits, their difference after those steps is $3^a/2^L$ times their initial difference, by composing the affine branches. Thus $2^L$ divides $x_{j+q}-x_j$. But the two positive states have heights at most $\exp(O(u^\gamma))<2^L$ for large $q$, which forces equality. This contradicts escape and proves the exclusion.

**Robust form and the remaining gap.** On any unbounded positive orbit satisfying $\log x_t=O(t^\gamma)$, the same real intervals force at least $\gg H/u^\gamma$ parity discrepancies from (12) inside $I_q$ at each sufficiently large upper convergent. Indeed compare actual bits at $j,j+q$ whenever both belong to the prescribed block of departures. Each discrepancy can spoil at most two comparisons, because the model bits agree at distance $q$. Choose an integer $R=O(u^\gamma)$ such that $2^R$ exceeds every actual height on $I_q$. Every $R$ consecutive comparisons must include a mismatch; otherwise the preceding divisibility gives equal states on the unbounded orbit. There are $\gg H/R$ disjoint comparison runs of length $R$, proving the lower bound. In particular $o(H/u^\gamma)$ discrepancies along even one sequence of these intervals would be enough to contradict escape. An arbitrary critical orbit only has $o_t-\theta t=o(t)$; that does not imply the smooth profile or control its bit discrepancies on the tangency intervals. No such approximation has been proved. The periods $q$ grow, so the result is consistent with the preceding absence of long matches to any one fixed rational cycle.

### Finite-memory edits cannot hide the repeated blocks

Let $x_t=T^t(n)$ for $n>0$ and the positive shortcut map, and assume the orbit is unbounded with $\log x_t=O(t^\gamma)$, where $0<\gamma<3/5$. Use the reference bits $w_t$ from (12) and the tangency intervals $I_q$ above. A deterministic recoding is allowed a set of $S_q$ states and an input radius $\ell_q$: at each time $t$, the same function (within the interval) reads the current state and the tuple $(w_{t-\ell_q},\ldots,w_{t+\ell_q})$ and returns one output bit and one next state. It does not read the absolute time. The function, number of states, and initial state may all be chosen separately for each $I_q$. A defect is a time at which the supplied output parity or supplied next state is not the specified result. In particular both a parity change and an external reset can evade the rule, but each such time counts as a defect.

**Local bound.** Let $J$ be the consecutive departures in $I_q$ on which the input tuple stays inside the reference's $q$-periodic block. Take $R$ with $2^R>\max_{t\in I_q\cap\mathbb Z}x_t$. If there are $D$ defects on $J$, then
$$
D\ \ge\ \left\lfloor\frac{|J|}{S_q q+R}\right\rfloor .
\tag{13}
$$
To see this, consider any consecutive defect-free block of $S_q q+R$ departures starting at $j$. The $S_q+1$ states at $j,j+q,\ldots,j+S_q q$ include two equal states. The input tuples at those two sites agree for the next $R$ departures, by $q$-periodicity of the input tuple wherever it is defined on $J$. Determinism then gives two equal output words of length $R$. The output on this block is the actual orbit parity; composing the two affine words shows that the difference of their starts is divisible by $2^R$. The starts are positive and less than $2^R$, so they coincide, contrary to unboundedness. Every full block in the disjoint partition of $J$ must therefore contain at least one defect, proving (13).

There is an admissible $R=O(u^\gamma)$ on $I_q$, and $|J|\gg H$ when $\ell_q=o(H)$, for $H=u^{1-\gamma/2}/\sqrt q$. Since $R=o(H)$ and
$$
H/q=u^{1-\gamma/2}/q^{3/2}\gg_{c,\gamma} u^{(1+\gamma)/4},
$$
even a sequence of growing machines with $S_q=o(u^{(1+\gamma)/4})$ cannot produce the actual bits on infinitely many of these intervals without defects. In particular, **no fixed finite-state recoding with fixed finite input radius** of (12) gives the eventual parity of an unbounded positive orbit of that height. This allows dense changes to the original reference bits; it is not limited to small Hamming distance from (12).

**A count-only approximation does not supply a recoder.** On the binary tail of (12), partition the bits into disjoint adjacent pairs. There is eventually no $00$ since $f(t+2)-f(t)>1$, and there are infinitely many zeros since the odd frequency is $\theta<1$. Thus infinitely many disjoint pairs are mixed. An arbitrary independent swap/no-swap choice at each mixed pair yields another binary word with cumulative odd count within one of the reference everywhere on the tail. These words are uncountably many, whereas all fixed finite-state recoders of the one reference word, with arbitrary finite input radii, initial states, starting times and finite prefixes, give only countably many words. Swapping *all* mixed pairs, in particular, is implementable with a finite radius and a two-state phase clock, yet changes a positive fraction of bits while keeping the count within one. To check the fraction, each full pair has at most one zero, and the fraction of zeros tends to $1-\theta$, so the fraction of bits exchanged tends to $2(1-\theta)>0$.

This separates two difficulties. Finite-memory edits cannot evade the arithmetic collision, even when a positive fraction of bits are changed. But bounded approximation in cumulative drift does not by itself imply any finite-memory description; the pair-swap family need not contain any positive-integer Collatz orbit. The next useful implication would bound, for some actual orbit-derived reference, the number of time steps at which any deterministic local representation must break its own rule. In (13), a contradiction requires an actual construction whose defect count is smaller than the displayed lower bound.

### Fully free block edits of a logarithmic critical profile

Let $T$ be the positive shortcut map, $x_t=T^t(n)$ for $n>0$, and $\theta=\log_3 2$. Fix an integer $k\ge 1$ and constants $c>0$, $b\in\mathbb R$. Define the reference count $F(t)=\lfloor\theta t+c\log(t+1)+b\rfloor$. It has binary increments for all sufficiently large $t$. Suppose that for some integer $t_0$, every disjoint block $[t_0+ki,t_0+k(i+1))$, $i\ge0$, has exactly the reference number of odd departures, namely $F(t_0+k(i+1))-F(t_0+ki)$. Within each block the odd positions may be chosen without any coding or memory constraint.

Write $a=\lfloor k\theta\rfloor$, $r=k\theta-a$, and set
$$
\kappa_k=\frac{(1-r)\log_2\binom{k}{a}+r\log_2\binom{k}{a+1}}{k}.
$$
**Proved obstruction:** no such positive integer exists if
$$
\kappa_k\max(1,c\log 3)<1.
\tag{14}
$$
In particular for $k=2$ one has $\kappa_2=1-\theta$. Thus arbitrary adjacent-pair swaps of the reference are impossible on an entire positive integer tail whenever $0<c<1/\log(3/2)$.

**Reference factor count.** For an even or odd integer length $L\ge1$ and any real $s\ge L$, write
$$
g_j(s)=j\theta+c\log\!\frac{s+j+1}{s+1},\qquad 0\le j\le L.
$$
The relative reference counts from an integer $s$ through $s+j$ are $\lfloor z+g_j(s)\rfloor$ with $z$ the fractional part of $\theta s+c\log(s+1)+b$. Allow all $z\in[0,1)$ to bound their number. Each $g_j(s)$, and each difference $g_j(s)-g_i(s)$ for $i\ne j$, is monotone in $s$ (strictly except $g_0$) and lies within $c\log 2$ of its constant linear term. Across $s\ge L$ there are therefore at most $O_c(L^2)$ events where a nonconstant $g_j$ or difference meets an integer. Away from these events the integer parts and the order of the fractional parts of the $g_j$ are fixed; each region thus supplies at most $L+1$ distinct floor vectors as $z$ varies. At an event time the coincident thresholds only reduce this bound. Consequently the total number of reference factors of length $L$ at integer starts $s\ge L$ is $O_c((L+1)^3)$.

**Permitted words and physical state count.** Take $L$ a multiple of $k$, and restrict to starts $s=t_0+ki\ge L$ sufficiently late that $k\theta+c\log((s+k+1)/(s+1))<a+1$, which is possible since $r<1$. Each $k$-block then has either $a$ or $a+1$ odd departures. Its order is arbitrary, giving $\binom{k}{a}$ or $\binom{k}{a+1}$ options. Over a length-$L$ factor the total reference odd count is $\theta L+O_c(1)$ because $s\ge L$. Thus $rL/k+O_c(1)$ of the blocks are of the latter type, and each reference factor allows at most $O_{c,k}(2^{\kappa_k L})$ actual words. Together with the factor count this gives at most $O_{c,k}((L+1)^3 2^{\kappa_k L})$ allowed actual words for all these starts.

Two positive integer states below $2^L$ with identical length-$L$ actual words must coincide: their difference is divisible by $2^L$ from the composed affine recurrence. Choose $L$ as the smallest multiple of $k$ with $2^L>X$, where $X=\max_{0\le t\le N} x_t$. This bounds the number of **distinct** states at the aligned times in $[L,N]$ by $O_{c,k}(X^{\kappa_k}(\log(2X))^3)$, regardless of how the block labels were chosen. The length-$L$ words may extend past $N$ because the assumed block counts hold throughout the tail.

**Stopping contradiction.** The actual cumulative odd count $o_t$ differs from $F(t)$ by $O_{k,n,t_0}(1)$, by telescoping at block boundaries and using the bounded block length in between. Therefore $A_t=3^{o_t}/2^t\asymp (t+1)^{d}$ with $d=c\log3>0$. The normalized increment in the preceding argument gives
$$
nA_t\le x_t\le A_t\left(n+\tfrac12\sum_{j=1}^{t}A_j^{-1}\right).
$$
Hence $x_t\to\infty$, so all orbit states are distinct, and $X=O((N+1)^{\max(1,d)}\log(2N))$ by summing $j^{-d}$. In particular $L=O(\log(2N))$ and the selected times number $N/k-O(\log(2N))$. Under (14) the bound on their distinct states is $o(N)$, a contradiction.

No claim is made at or above the threshold, or when merely $o_t-\theta t=O(\log t)$: the proof needs exact block counts from this reference and thus does not reduce critical drift to a pointwise descent. In contrast to the earlier state-machine result, this argument permits the order in every block to be freely and independently chosen.

### Entropy loss in a narrow height interval on one orbit

Let $x_j=T^j(n)$ be an unbounded orbit of a positive integer under the shortcut map. All states are distinct. Set $\theta=\log_3 2$, $h=H_2(\theta)$, and $\lambda=\log(\theta/(1-\theta))>0$. Here $H_2$ is binary entropy in bits, and all other unmarked logarithms are natural.

**Consecutive interval bound.** Suppose $Y\le x_{s+j}\le X$ for $0\le j\le N+L-1$, where $Y\ge1$, $N,L\ge1$ are integers, and $X-Y<2^L$. Write $W=\log(X/Y)$ and $B=(W+L/(3Y))/\log3$. There are absolute constants $c_1,C_1>0$ such that
$$
\log N\le hL\log2-c_1\frac{L}{(1+B)^2}
 + C_1+\frac{\lambda L}{\log3}\left(\frac{W}{N}+\frac1{3Y}\right).
\tag{15}
$$
The word-count argument uses an auxiliary Bernoulli measure, not a stochastic hypothesis on the orbit.

Indeed let $o_j$ be the number of odd departures before time $j$. For any subsegment $[i,j)$ inside the interval the logarithmic identity is
$$
(o_j-o_i)-\theta(j-i)
=\frac{\log(x_j/x_i)-\sum_{i\le v<j,\ x_v\ {\rm odd}}\log(1+1/(3x_v))}{\log 3}.
$$
The length-$L$ parity words starting at $s,\ldots,s+N-1$ are distinct: identical words give initial states congruent modulo $2^L$, while the states are distinct in a width less than $2^L$. Each observed word is in the set $E$ whose running count deviation from $\theta$ stays in $[-B,B]$ at all prefix lengths.

Equip all binary words of length $L$ with the independent Bernoulli$(\theta)$ law $P$. For its centered increments, write $\sigma^2=\theta(1-\theta)>0$. A sum $Z$ of $K$ such increments has $\mathbb E Z^2=K\sigma^2$ and $\mathbb E Z^4\le 3(K\sigma^2)^2+K$ by expanding the fourth power. Choose $K=\lceil 8(B+1)^2/\sigma^2\rceil$. Cauchy–Schwarz gives
$$
P\{Z^2>\tfrac12K\sigma^2\}
\ \ge\ \frac{(K\sigma^2)^2}{4\mathbb E Z^4}
\ \gg 1 .
$$
On this event $|Z|>2B$. A word in $E$ cannot have such an increment across any complete $K$-block, since both block endpoints are in $[-B,B]$. Independence of disjoint blocks proves $\log P(E)\le C_1-c_1 L/(B+1)^2$ after choosing constants.

Let $Q$ be uniform on the $N$ observed words. The inequality $D(Q\|P)\ge-\log P(E)$ follows by conditioning $P$ on $E$ and using nonnegativity of relative entropy. For a word with $u$ odd inputs its negative log probability under $P$ is $hL\log2-\lambda(u-\theta L)$. Average the centered counts over consecutive starts by changing summation order:
$$
\mathbb E_Q(u-\theta L)=\frac1N\sum_{r=0}^{L-1}(o_{s+N+r}-o_{s+r}-\theta N)
\ge-\frac{L}{\log3}\left(\frac WN+\frac1{3Y}\right).
$$
The estimate uses the displayed identity along the $N$-step interval starting at $s+r$ and $\log(1+1/(3x_v))\le1/(3Y)$. Substitution into $D(Q\|P)=\mathbb E_Q[-\log P]-\log N$ gives (15). In particular the endpoint rate is averaged over the actual consecutive windows; bounding it separately in each window would cost an additional term of order $W$.

**Consequence at nearly minimal polynomial height.** Fix $A\ge0$. On any sequence of integer epochs $[M,2M]$ with maximum height $X_M\le C M^{1/h}(\log(2M))^A$, the logarithm of the ratio of maximum to minimum in the epoch satisfies
$$
\log(X_M/Y_M)\gg_{A,C}\sqrt{\log M/\log\log M}
\qquad(M\to\infty).
\tag{16}
$$
For the proof take $L=\lceil\log_2(X_M+1)\rceil$ and $N=M-L+1$, so the interval $0\le j\le N+L-1$ uses exactly the $M+1$ stated times. Distinctness gives $X_M\ge M+1$, and the height hypothesis gives $L=O(\log M)$. If $Y_M<L$, then $W\ge\log(X_M/L)\gg\log M$ already. Otherwise $L/Y_M\le1$, $W\le \log X_M=O(\log M)$, and $LW/N=o(1)$. Thus (15) implies $c_2 L/(1+W)^2\le h\log X_M-\log N+O(1)=O_{A,C}(\log\log M)$, proving (16). For example, an orbit whose heights were all between $t^{1/h}(\log t)^{-A}$ and $t^{1/h}(\log t)^A$ at all large times would violate (16). This does not bound the maxima of an arbitrary unbounded orbit.

**A separate rigidity implication at the entropy exponent.** Set $M_N=\max_{0\le j<N}x_j$ and assume $M_N=N^{1/h+o(1)}$ along some infinite sequence of $N$. On that sequence the empirical distribution of every fixed-length parity word over starting times $0,\ldots,N-1$ tends to the independent Bernoulli$(\theta)$ law. To prove it take $L=\lceil\log_2(M_N+1)\rceil$ and use the uniform law $Q_N$ on the $N$ distinct length-$L$ words. For every $0\le r<L$, the endpoint $x_{N+r}$ is at most $(M_N+1)(3/2)^{r+1}$ by iterating $T(x)+1\le(3/2)(x+1)$. The sum of reciprocal heights on the orbit is finite by the earlier García–Tal argument. The logarithmic identity from time $r$ to $N+r$ therefore gives $o_{N+r}-o_r-\theta N=O(\log N)$ uniformly for these $r$. In particular $D(Q_N\|P)=hL\log2-\log N+o(1)=o(L)$. Partition the $L$ coordinates into disjoint blocks of any fixed size $d$ and a remainder. The relative entropy to the product law is at least the sum of the relative entropies of the block marginals, by the entropy chain rule. Each block marginal differs in total variation from the empirical length-$d$ law at starts $0,\ldots,N-1$ by at most $L/N$ (a shift of the averaging range). Since the alphabet is finite and the Bernoulli reference has full support, relative entropy is continuous there. Dividing the sum by the number of full blocks shows that the common empirical law has relative entropy tending to zero, so it converges to the Bernoulli law.

Neither of these conclusions proves escape impossible. The unresolved point is whether near-minimal maxima and the necessary spread or pattern law can coexist on **one** positive integer orbit indefinitely, and whether any argument extends beyond near-minimal growth.

### Joint mantissa and residue law at the entropy exponent

Let $x_t=T^t(n)$ be an unbounded positive shortcut orbit, and let $w_t=\mathbf 1_{x_t\text{ odd}}$. Suppose along a sequence of prefix lengths $N\to\infty$ the empirical distribution of every fixed parity factor tends to independent Bernoulli$(p)$ bits for some $0<p<1$. The [entropy saturation criterion above](#entropy-loss-in-a-narrow-height-interval-on-one-orbit) supplies this hypothesis with $p=\log_3 2$ if the maximal height of the prefix is $N^{1/H_2(\log_3 2)+o(1)}$. Write $z_t=\log_2 x_t\bmod1$.

**Proved:** along the same prefixes, for every fixed $m$ prime to six, the mantissas $z_t$ and the residues $x_t\bmod m$ converge jointly to uniform circle measure and uniform measure on $\mathbb Z/m\mathbb Z$, independently of every fixed two-sided parity window. The projections $x_t\bmod 2^a$ and $x_t\bmod3^b$, for fixed nonnegative integers $a,b$, can be added: they are independent of each other and of the mantissa and prime-to-six residue, but generally **not uniform**. The binary marginal is the pushforward of $a$ future Bernoulli bits under the finite parity-to-residue bijection; the ternary marginal is the almost surely defined residue from the Bernoulli past.

For the proof set $\alpha=\log_2 3$. Modulo $m$, the branch maps are the permutations $A(r)=r/2$, $O(r)=(3r+1)/2$. Write $U_A f=f\circ A$, $U_O f=f\circ O$. For an integer Fourier frequency $k$ set
$$
P_k=(1-p)U_A+p e^{2\pi i k\alpha}U_O .
$$
For $k=0$ restrict to zero-mean functions on $\mathbb Z/m\mathbb Z$; otherwise use the full space. In these spaces $P_k$ has spectral radius strictly below one. In fact both summands before weighting are unitary, and an eigenvalue of modulus one would make their images of the eigenvector coincide, by equality in the triangle inequality. The eigenvector would therefore be a common eigenfunction of $U_A,U_O$. It would be invariant under the pullback of $(O\circ A)\circ(A\circ O)^{-1}$, which is translation by $1/4\bmod m$. This translation is transitive, so the eigenfunction is constant. For $k=0$ it has zero mean, and for $k\ne0$ a nonzero constant cannot meet the equality condition since $k\alpha\notin\mathbb Z$. Consequently for each fixed $m,k$ the operator powers decay geometrically on the specified space.

To apply this auxiliary estimate to the observed orbit, take any bounded function $\Psi$ of the parity window $[-d,d]$ around a time. We show the empirical average of
$$
e^{2\pi ik z_t}f(x_t\bmod m)\Psi(w_{t-d},\ldots,w_{t+d})
$$
tends to zero for each of the preceding choices of $k,f$. Replace the average by its average over offsets $j=0,\ldots,J-1$ for fixed $J$; this only changes $O(J+d)$ endpoint terms. For these offsets the exact log recurrence gives
$$
z_{t+j}=z_t+\alpha\sum_{i=0}^{j-1}w_{t+i}+o(1)\pmod1
$$
uniformly over $j<J$ as $t\to\infty$, since $x_t\to\infty$. At offset $j$ the residue is obtained by applying the first $j$ branch permutations to $r=x_t\bmod m$. Thus after removing the common phase, the $J$-term average is a function of one fixed-length parity window and the starting residue $r$. By Cauchy–Schwarz its empirical absolute mean is bounded by the square root of the empirical mean of the squared maximum over $r$. Bound that maximum by the sum over $r$ and pass to the assumed Bernoulli law on this finite input window.

Under that law the second moment for each starting residue is $O_{m,k,d,f,\Psi}(1/J)$. Here are the details. For offsets $i<j$ with $j-i>2d+1$, condition on all bits through $i+d$. In the product of the offset $i$ term and the conjugate offset $j$ term, the known factors have bounded magnitude. The conditional expectation of the remaining term is obtained by applying $P_{-k}^{j-i-2d-1}$ to a bounded terminal function: the final $2d+1$ bits are averaged with $\overline\Psi$, the phase for the first $d$ of those bits, and the updated $\overline f$. If $k=0$, that terminal function has zero mean because the terminal residue update is a permutation for each terminal word. Thus the separated pairs contribute geometrically decaying correlations, and the diagonal and bounded-gap pairs contribute only $O(J)$ to the unnormalized second moment. Letting $J\to\infty$ proves the desired vanishing. For $k=0$ and constant $f$ the answer is the Bernoulli expectation by hypothesis. Finite Fourier testing on the circle and linearity in $f,\Psi$ prove the stated product law.

For the extra prime powers, the finite parity bijection determines $x_t\bmod2^a$ from $w_t,\ldots,w_{t+a-1}$. A past block of length $D$ containing at least $b$ odd inputs determines $x_t\bmod3^b$: its affine map has slope divisible by $3^b$ over $\mathbb Z_3$, regardless of its incoming orbit value. Such terminal residues are consistent upon enlarging the past block, and the exceptional proportion with fewer than $b$ odds tends to zero as $D\to\infty$ in the limiting Bernoulli law. Independence follows by taking past and future blocks in the preceding finite-window result. For example the last odd branch gives residue $2\bmod3$, then each even branch flips it between $1$ and $2$. The Bernoulli number of trailing evens is geometric, so the limiting masses at $2,1,0\bmod3$ are respectively $1/(2-p),(1-p)/(2-p),0$.

This is a fixed-modulus, fixed-window conclusion. It does not give uniformity when the modulus or window grows with the maximum height, where the integrality restrictions could still force a contradiction.


**A symbolic limit of the argument.** Fixed-window Bernoulli frequencies alone do not impose the height spread from (16) on affine real models. Let $d_0=1/H_2(\theta)>1$ and prescribe the count $F(t)=\lfloor\theta t+(d_0/\log3)\log(t+1)\rfloor$, where $\theta=\log_3 2$. Starting at a sufficiently large $t$, concatenate blocks of length $\ell(t)=\lceil\log\log(t+e^e)\rceil$, with exactly $F(t+\ell(t))-F(t)$ odd bits in each. To choose the order, take prefixes of a fixed Bernoulli$(\theta)$-generic word (existence follows by the strong law applied to the finitely many disjoint alignments for each fixed window length). Modify only enough bits to achieve the target count, namely $o(\ell(t))$ bits since both counts are $\theta\ell(t)+o(\ell(t))$. For each fixed word length the modification changes only $o(\ell(t))$ windows, and block boundaries spoil a vanishing fraction of windows. Thus the concatenated parity word has the full fixed-window Bernoulli frequency law. Its cumulative count is $F(t)+O(\log\log(t+e^e))$ up to a bounded shift from the finite initial segment. A positive real trajectory driven by these prescribed affine branches has coefficients between $t^{d_0}(\log t)^{-C}$ and $t^{d_0}(\log t)^C$ for some $C$, for all sufficiently large $t$, and its normalized affine correction converges because $d_0>1$. Its real heights therefore satisfy the same two-sided type of bounds. By (16) this word cannot be realized by any single positive integer, even though every finite prefix has positive integer realizers. This pinpoints the missing ingredient: fixed-window limits and normalized real height do not enforce the distinct integer-state count at windows growing with height.

### Entropy transfer to growing coprime moduli

Let $x_t=T^t(n)$ be an unbounded positive integer shortcut orbit, $\theta=\log_3 2$, $h=H_2(\theta)$, and $M_N=\max_{0\le t<N}x_t$. Assume for fixed $0<\gamma<1$ and $C>0$ that along a sequence $N\to\infty$,
$$
 M_N\le C N^{1/h}\exp(C(\log N)^\gamma).
\tag{17}
$$
**Conditional on (17),** for every fixed $0<\eta<\min(1/2,1-\gamma)$ the empirical law of $x_t\bmod m$ over $0\le t<N$ tends to uniform in total variation, uniformly over $m$ prime to six with $m\le \exp((\log N)^\eta)$. For any fixed nonzero integer $k$, one also has uniformly in those moduli and in functions $f$ on $\mathbb Z/m\mathbb Z$ with $|f|\le1$,
$$
\frac1N\sum_{t<N}e^{2\pi ik\log_2 x_t} f(x_t\bmod m)=o(1).
\tag{18}
$$
The proof uses the written random-word estimate of [Cassian Mahler, rStation Paper 263 v1, Theorems 2–3](https://rstation.ai/problems/collatz/papers/263) as an input; the transfer to one observed orbit is separate.

**Entropy budget.** Put $L=\lceil\log_2(M_N+1)\rceil$ and choose $t$ uniformly in $\{0,\ldots,N-1\}$. Let $W$ be its true length-$L$ future parity word (not wrapped at the end). These words are distinct by the affine difference formula and positivity below $2^L$. Denote by $P_L$ the independent Bernoulli$(\theta)$ law. As in the saturation proof,
$$
D(\operatorname{Law}(W)\Vert P_L)=hL\log 2-\log N+o(1)
 =O_{\gamma,C}(L^\gamma).
$$
The $o(1)$ comes from the mean centered count, which is $O(L\log N/N)$ by the logarithmic identity, bounded reciprocal sum, and $x_{N+r}\le (M_N+1)(3/2)^{r+1}$ for $r<L$. Distinctness gives $L\asymp\log N$. Let $S$ store the starting residue $x_t\bmod m$ and, if using (18), the starting mantissa quantized into $L$ intervals. If $W_1,\ldots,W_J$ are consecutive blocks of length $\tau$ in $W$, $J=\lfloor L/\tau\rfloor$, then the chain rule and $I(W;S)\le H(S)$ give
$$
\sum_{j=1}^J \mathbb E\, D\big(\operatorname{Law}(W_j\mid S,W_1,\ldots,W_{j-1})\Vert P_\tau\big)
 \ \le\ D(\operatorname{Law}(W)\Vert P_L)+\log m+\log L.
\tag{19}
$$
The last $\log L$ is unnecessary for residues alone. Indeed the joint divergence of $(S,W)$ from $\operatorname{Law}(S)\otimes P_L$ is exactly the marginal word divergence plus $I(W;S)$, and dropping unread bits can only decrease it. By Pinsker and Cauchy–Schwarz, the average conditional total variation for replacing any one block by genuinely independent bits is at most the square root of the right side of (19) divided by $2J$. This charges correlation with the initial residue only once over the full word.

**Uniform mixing for each newly sampled block.** Choose $\eta<\beta<1-\max(\eta,\gamma)$ and $\tau=\lfloor L^\beta\rfloor$. For independent bits of length $\tau$ let $K$ be the block's odd count. For $|K-\theta\tau|\le\sqrt{\tau\log\tau}$, the point binomial weight is at least $\tau^{-C_\theta}$ by Stirling, and the probability of being outside this range tends to zero by the binomial variance bound. The cited fixed-weight estimate gives total variation $o(1)$ from uniform for the affine numerator modulo $m$ conditional on any such weight, uniformly in the displayed moduli: they are below $\exp(c_\theta\tau/(\log\tau)^2)$, where the paper gives superpolynomial decay for fixed-weight events of polynomial mass. For a starting residue $r$, the final residue is $(3^K r+B_W)/2^\tau$, with $B_W$ the affine numerator. Conditional on $K$, the seed term and the division are a fixed affine bijection of the numerator, so the same bound holds from **every** seed. Averaging over $K$ gives uniform mixing for this independent block. For a fixed nonzero frequency $k$, the branch-phase factor is $e^{2\pi ikK\log_2 3}$, also fixed given the weight. The centered residue function therefore has expectation $o(1)$ uniformly in the start, and its constant part has an additional factor $(1-\theta+\theta e^{2\pi ik\log_2 3})^\tau\to0$. No uniform bound over growing Fourier frequencies is asserted.

**Return to the actual sampled orbit.** At the start of block $j$ the residue is determined by $S,W_1,\ldots,W_{j-1}$. For (18), the quantized starting phase followed by the model rotations differs from the actual phase throughout the word by at most $1/L+(\log2)^{-1}\sum_{v\ge t}1/(3x_v)$, which tends to zero for all but a vanishing fraction of the uniformly sampled starts; use reciprocal summability. Thus the preceding estimates apply to the conditional expectation of a residue test or Fourier–residue test at each block end, with mean error bounded by
$$
o(1)+O\!\left(\sqrt{\tau(\log m+\log L+L^\gamma)/L}\right)=o(1)
$$
since $\beta+\max(\eta,\gamma)<1$. Observing the orbit at $t+j\tau$ instead of $t$ changes each bounded empirical average by $O(L/N)$, so the block-end average is the desired empirical statistic. All estimates are uniform over residue tests of absolute value at most one, yielding total variation for residues and (18) for the mixed tests.

The scale follows from two requirements: $\tau$ must exceed the random-word modulus mixing scale, and $\tau\log m=o(L)$ must pay for a potentially correlated initial residue. The starting-word entropy deficit also requires $\tau L^\gamma=o(L)$. These are limits of this transfer, not counterexamples to equidistribution beyond them. The moduli are far smaller than the height scale in (17), and the statement does not prove escape impossible.

### A stretched-exponential gain over the entropy height bound

**Proved using uniform interval compression.** There are absolute constants $c>0$ and $N_0$ such that any consecutive segment of $N\ge N_0$ distinct positive shortcut states of a single orbit, with maximum $X$, satisfies
$$
X\ \ge\ N^{1/h}\exp\!\big(c(\log N)^{1/3}\big),\qquad
h=H_2(\log_3 2).
\tag{20}
$$
This theorem concerns finite distinct segments as well as prefixes of a hypothetical escaping orbit.

Use the following input from [Weaver's uniform interval compression, rStation Paper 28 v1](https://rstation.ai/problems/collatz/papers/28/v1) and its [explicit finite-clock precursor](https://rstation.ai/r/collatz/posts/36?after=HwNZ5WzdyWqbQIo_): for all integers $Y\ge1$, there is a common shortcut clock $b(Y)=O((1+\log Y)^2)$ such that the collection of image-and-odd-count pairs of starts in $[1,Y]$ has cardinality at most $C Y^h$, with an absolute $C$. Only the power bound is used, not the logarithmic saving. Relabel the $N$ states $x_0,\ldots,x_{N-1}$. For any real $1\le Y\le X$, the number of times $t<N$ with $x_t\le Y$ is at most
$$
C Y^h+O((1+\log X)^2).
\tag{21}
$$
Indeed discard the final $b(\lfloor Y\rfloor)$ times so that the advanced states still lie in this segment. Distinct source times then have distinct advanced states, hence distinct image-and-count pairs within the compression bound. On an unbounded orbit the terminal discard is unnecessary.

Let $L=\lceil\log_2(X+1)\rceil$ and $\Delta=h\log X-\log N$. We may assume $\log X\le (2/h)\log N$, since the alternative immediately implies (20) for large $N$. Also $X\ge N$ by distinctness. The estimate (21) at $Y=X$ gives $\Delta\ge-O(1)$ since $(\log X)^2=o(N)$. Choose $B=(\max(\Delta,0)+3\log(L+1)+C_0)/h$ with fixed $C_0$ large enough, and set $Y=Xe^{-B}$. If $Y<L$, then $B>\log X-\log L$ already forces $\Delta\gg\log N$, proving (20). Otherwise (21) shows that at most $N/(4(L+1)^3)+O(L^2)$ states lie below $Y$. A state below $Y$ spoils at most $L+1$ of the length-$L$ forward words together with their endpoint. After discarding those windows and the last $L$ starts, at least $N/2$ windows have **all** their $L+1$ states in $[Y,X]$ for sufficiently large $N$. These windows have distinct parity words: equal length-$L$ words imply initial states congruent modulo $2^L$, but each state is below $2^L$.

Write $\theta=\log_3 2$. The logarithmic identity in (15) shows that every good word has its centered prefix odd count in $[-H,H]$ for $H=(B+1)/\log 3$, since $L/(3Y)\le1/3$. Under the auxiliary Bernoulli$(\theta)$ law this strip has probability at most $\exp(C_1-c_1 L/(1+H)^2)$ by the disjoint block argument for (15). Each good word has Bernoulli probability at least $\exp(-hL\log2-\lambda H)$, where $\lambda=\log(\theta/(1-\theta))$, because its terminal count differs from $\theta L$ by at most $H$. Hence
$$
\log(N/2)\le hL\log 2+\lambda H+C_1-\frac{c_1 L}{(1+H)^2}.
$$
Since $hL\log2=h\log X+O(1)$ and $H=O(\max(\Delta,0)+\log(L+1))$, this gives
$$
\bigl(\max(\Delta,0)+\log(L+1)\bigr)^3\gg L.
$$
As $\log(L+1)=o(L^{1/3})$ and $L\asymp\log N$, (20) follows.

In particular a hypothetical unbounded orbit cannot have $M_N\le C N^{1/h}(\log(2N))^A$ on any infinite sequence, for any fixed $C,A$. This supersedes the polylogarithmic examples of the earlier confinement result and requires a wider height hypothesis in the growing-modulus statement. The factor $\exp(c(\log N)^{1/3})$ still permits $M_N=N^{1/h+o(1)}$ and does not exclude escape. The next open step is to obtain a stronger restriction on the windows that repeatedly visit the high part of the prefix; the present proof only counts windows by one physical-height strip.

### Low returns have vanishing temporal density near the entropy height

Let $h=H_2(\log_3 2)$, and let $x_0,\ldots,x_{N-1}$ be any consecutive segment of $N$ distinct positive shortcut states. For $X\ge2$, write
$$
\delta=\frac{\#\{t<N:x_t\le X\}}{N},\qquad
\Delta_+=\max\{0,h\log X-\log N\}.
$$
There is an absolute constant such that
$$
\delta\ \ll\
\frac{1+\Delta_++\log\log(3X)}{(\log(2X))^{1/3}}.
\tag{22}
$$
The bound allows visits to arbitrarily large heights between the counted returns; it does not assume a bound on the maximum of the segment. In particular, each fixed positive temporal quantile obeys the stretched-exponential lower bound (20), with a constant depending on the quantile.

**Reciprocal budget and low returns.** Use (21) for each height cutoff, including cutoffs larger than the $X$ in the statement (in (21) the logarithmic clock cost can always be taken as $O((1+\log Y)^2)$). Summing over dyadic shells, every such segment has an absolute bound on $\sum_{t<N} 1/x_t$: the contribution of the shell $[2^j,2^{j+1})$ is $O(2^{-(1-h)j}+(j+1)^2 2^{-j})$. Hence the logarithmic correction over any portion of the segment is bounded by an absolute constant.

Set $L=\lceil\log_2(X+1)\rceil$. If $h\log X\le(\log N)/2$, (21) gives $\delta=O(N^{-1/2}+L^2/N)$, already enough; if $h\log X\ge 2\log N$, the right side of (22) is at least a positive constant and the result is immediate. Thus $L\asymp\log N$ and $N$ can be taken large. Also assume $\delta\ge L^{-1/3}$, since otherwise (22) holds. Take
$$
B=\frac{\Delta_++3\log(L+1)+C_0}{h},\qquad Y=Xe^{-B}
$$
with fixed large $C_0$. If $Y<1$ then $\Delta_+\gg\log X$ and (22) is immediate. Otherwise (21) gives at most $N/(8(L+1)^3)+O(L^2)$ times below $Y$. In particular there are at least $3\delta N/4$ visits to $[Y,X]$ after deleting the final $L$ times and discarding any incomplete length-$L$ block.

Partition the remaining times into consecutive blocks of length $L$. Blocks having fewer than $\delta L/4$ visits to $[Y,X]$ contain at most $\delta N/4$ visits altogether. In each other block the first half of its visit times have at least $\delta L/8$ visits within the next $L$ positions, counting the start, up to harmless rounding. Therefore there are $\gg\delta N$ window starts $t$ at heights in $[Y,X]$ whose next $L$ positions spend at least $\rho L$ times in $[Y,X]$ for $\rho=c_0\delta$ and some absolute $c_0>0$. We can additionally require $x_{t+L}\ge Y$: each of the rare times below $Y$ can be the endpoint of at most one of these length-$L$ windows. All resulting parity words are distinct because their positive start heights are at most $X<2^L$.

**A strip-occupation estimate for the auxiliary walk.** For independent Bernoulli$(\theta)$ bits, let $S_j$ be the centered partial count through time $j$. For every real interval $I$ of length $2H$ and every $0<\rho\le1$, the probability of at least $\rho L$ visits to $I$ at times $0,\ldots,L-1$ is at most
$$
\exp\!\left(C_1-c_1\frac{\rho^3 L}{(1+H)^2}\right).
\tag{23}
$$
Indeed the maximal atom of a binomial sum of length $j\ge1$ is $O_\theta(j^{-1/2})$ by Stirling. From any initial walk value, the expected occupation in a $K$-step block is therefore $O_\theta((1+H)\sqrt K)$, including its first position. Take $K=\lceil C_2(1+H)^2/\rho^2\rceil$ with sufficiently large $C_2$. If $U$ is one complete block's occupation divided by $K$, its conditional expectation given all preceding steps is at most $\rho/[2(e-1)]$. Since $0\le U\le1$, convexity gives $\mathbb E(e^U\mid\text{preceding steps})\le1+\rho/2$. The final incomplete block costs at most a factor $e$. Applying Markov's inequality to the exponential of total occupation divided by $K$ gives at most $\exp(1-\rho L/(2K))$, which implies (23).

**Counting the windows.** For each of the selected actual windows, the log height at each visit to $[Y,X]$ differs from the starting log height by at most $B$. The logarithmic identity and the uniform reciprocal budget put its centered count in $[-H,H]$ at each such visit, with $H=O(1+B)$ absolute. Its terminal centered count is at least $-H$ because its terminal height is at least $Y$; an arbitrarily high terminal height is allowed. Under Bernoulli$(\theta)$ with $\theta=\log_3 2>1/2$, a word satisfying that terminal bound has probability at least $\exp(-hL\log 2-\lambda H)$ with $\lambda=\log(\theta/(1-\theta))>0$. Applying (23) to the distinct words gives
$$
\log(c_2\delta N)\le hL\log 2+O(1+B)-c_3\frac{\delta^3L}{(1+B)^2}.
$$
Since $hL\log 2=h\log X+O(1)$, $\log(1/\delta)=O(\log L)$ in the nontrivial regime, and $B=O(1+\Delta_++\log L)$, rearrangement gives $\delta^3 L\ll (1+\Delta_++\log L)^3$, which is (22).

**Consequence and limitation.** At $X=N^{1/h}(\log(2N))^A$ the low return proportion is $O_A(\log\log N/(\log N)^{1/3})$. More generally for every fixed $0<\alpha<1/3$, along any hypothetical unbounded orbit the times $t$ with $x_t\le (t+1)^{1/h}\exp((\log(t+2))^\alpha)$ have asymptotic density zero: up to $N$ they are included in the low-return set for the same increasing cutoff evaluated at $N$, to which (22) applies. This is a statement about the temporal distribution of an individual orbit, not about the density of starting integers. It bounds the frequency of such returns, but supplies no argument that a hypothetical escape must have more of them than (22) permits.

### Sharper low-return bound from the exponential strip occupation moment

Under the hypotheses of (22), a stronger bound is
$$
\delta\ \ll\ \frac{\big(1+\Delta_++\log\log(3X)\big)^{3/2}}{\sqrt{\log(2X)}}.
\tag{24}
$$
In particular at $X=N^{1/h}(\log(2N))^A$ the fraction of visits below $X$ is $O_A((\log\log N)^{3/2}/\sqrt{\log N})$.

**Strip occupation estimate.** Let $S_j$ be the sum of centered Bernoulli$(\theta)$ increments through time $j$, started at an arbitrary real value, and let $I$ be any real interval of length $2H$. Write $V_K=\sum_{j<K}\mathbf 1_{S_j\in I}$. By the same binomial maximal-atom bound as above,
$$
\sup_z\mathbb E_z V_K\le A_K:=C_\theta(1+H)\sqrt K
$$
for a fixed $C_\theta$ and all $K\ge1$. For every integer $m\ge1$, expand the $m$th moment, order the indices weakly and bound by $m!$ times the ordered sum. Conditional on the penultimate index and the history through that time, summing the last index costs at most $A_K$ by the Markov property; the last index may equal the previous one, which is why the bound includes time zero. Iterating yields $\sup_z\mathbb E_z V_K^m\le m! A_K^m$. Thus for every block of length at most $K$,
$$
\sup_z\mathbb E_z e^{V_K/(2A_K)}\le2
$$
(where the occupation in the exponent is truncated for a shorter block). Choose $K=\lceil C'_\theta(1+H)^2/\rho^2\rceil$ with $C'_\theta$ large enough that $\rho K/(2A_K)\ge 2\log2$. Multiplying conditional moment bounds over consecutive blocks of length $K$ and the remainder gives
$$
\Pr\left\{\sum_{j<L}\mathbf1_{S_j\in I}\ge\rho L\right\}
\le 2\exp\!\left(-c_\theta\frac{\rho^2 L}{(1+H)^2}\right)
\quad(0<\rho\le1).
\tag{25}
$$
This keeps the quadratic cost rather than the cubic cost in (23); the earlier one-block bound used the trivial maximum $K$ for the occupation, instead of its exponential moment at the expected-occupation scale.

**Application to low returns.** Repeat the selection in (22) with $L=\lceil\log_2(X+1)\rceil$, this time dismissing $\delta<L^{-1/2}$ as already sufficient. All deletion costs used in that proof remain $o(\delta N)$ in its nontrivial regime $L\asymp\log N$. The resulting $\gg\delta N$ distinct words have $\rho=c_0\delta$, $H=O(1+B)$, and terminal centered count at least $-H$. Their Bernoulli probabilities are therefore at least $\exp(-hL\log2-O(1+B))$. Using (25) now gives
$$
\log(c_2\delta N)\le hL\log2+O(1+B)-c_3\frac{\delta^2 L}{(1+B)^2}.
$$
As $B=O(1+\Delta_++\log L)$, $\log(1/\delta)=O(\log L)$, and $hL\log2=h\log X+O(1)$, this proves (24). For every fixed $0<\alpha<1/3$ the fraction below $N^{1/h}\exp((\log N)^\alpha)$ is consequently $O((\log N)^{-(1-3\alpha)/2})$.

**Local cluster form.** For any $1\le Y\le X$, set $B=\log(X/Y)$. In a finite segment of distinct states, consider length-$L$ windows that start in a fixed integer interval $J_0\subseteq[Y,X]$ of width less than $2^L$, make at least $r\ge1$ visits to $[Y,X]$ among their first $L$ positions, and end at height at least $Y$. The number of these windows is at most
$$
C\,2^{hL}\exp\!\left(C(1+B)-c\,\frac{r^2}{L(1+B)^2}\right).
\tag{26}
$$
Indeed equal parity words imply equal starts because the source interval has width less than $2^L$. The same uniform reciprocal budget puts the centered count in $[-H,H]$ whenever the window visits the band, and bounds the terminal centered count below by $-H$ for $H=O(1+B)$. Apply (25) with $\rho=r/L$ and the same terminal Bernoulli-probability bound. The exponent gives information when the number of visits is large relative to $(1+B)\sqrt L$; it does not constrain isolated returns at that scale. In particular the exponent $1/3$ of the stretched-exponential height gain has not changed, nor has this supplied a reason why a single hypothetical escaping orbit must repeatedly produce a dense cluster of low returns.

### Short bridges between rising low landings synchronize their clocks

Let $x_t=T^t(n)$ be the positive shortcut orbit. Consider any finite distinct-state segment and times $t_0<\cdots<t_R$ in it whose landing heights are nondecreasing and all lie in $[Y,X]$, $1\le Y\le X$. Suppose every intervening state is at least $Y$ (no upper bound on an intervening excursion). This holds, for example, for consecutive suffix minima of an unbounded positive orbit. Define $W=\log(X/Y)$, $\theta=\log_3 2$, and for bridge $i$ set $\ell_i=t_{i+1}-t_i$, $a_i$ equal to its odd-departure count, and $d_i=a_i\log3-\ell_i\log2$. Let
$$
E=\sum_{t_0\le t<t_R,\ x_t\ {\rm odd}}\log(1+1/(3x_t)).
$$
The same dyadic sum from (21) gives $E\ll Y^{h-1}$ with $h=H_2(\theta)$: the common-clock discard at a cutoff $Z$ is $O((1+\log Z)^2)$, whose reciprocal-weighted shell sum above $Y$ is $O(Y^{-1}(1+\log Y)^2)=O_h(Y^{h-1})$.

**Synchronization.** Fix any integer duration cap $D\ge1$. Among bridges with $\ell_i\le D$, discard those with $|d_i|\ge(\log3)/(4D)$. The numbers discarded of positive and negative sign are at most $4DW/\log3$ and $4DE/\log3$, respectively. All undiscarded bridges (if any) have $(a_i,\ell_i)=m_i(p,q)$ for a **single** reduced fraction $p/q$, which is a continued-fraction convergent of $\theta$. Moreover with $d_*=p\log3-q\log2\ne0$ they satisfy
$$
\sum_{\rm undiscarded}\ell_i\ \le\
\frac{q}{|d_*|}\begin{cases}
W,&d_*>0,\\
E,&d_*<0.
\end{cases}
\tag{27}
$$
These bounds apply to arbitrary excursions between the landings and do not require the returns to have positive temporal density.

For the proof let $e_i$ be the sum of logarithmic corrections on the bridge and $g_i=\log(x_{t_{i+1}}/x_{t_i})\ge0$. The exact identity is $d_i=g_i-e_i$. Hence $\sum d_i^+\le W$ and $\sum d_i^-\le E$ even over the full collection, proving the discard bounds. For any two undiscarded bridges the determinant satisfies
$$
|a_i\ell_j-a_j\ell_i|
=\frac{|d_i\ell_j-d_j\ell_i|}{\log3}<1/2.
$$
It is an integer, so it vanishes, giving the common reduced pair. Its approximation obeys $|p/q-\theta|=|d_i|/(\ell_i\log3)<1/(4q^2)$ and is therefore a convergent by Legendre's criterion. Irrationality of $\theta$ gives $d_*\ne0$. Summing the same-sign increments $|d_i|=m_i|d_*|$ and using the appropriate budget gives (27). In particular if $4D(W+E)<\log3$, no short bridge is discarded. If $Y\to\infty$ and $X/Y\to1$, neither sign can keep using a member of a fixed finite palette of reduced pairs: both budgets tend to zero while each member has a fixed nonzero $|d_*|$.

**An exact constraint when two clock ratios do differ.** For any two bridges let $F_i=|2^{\ell_i}-3^{a_i}|$ and $\mathcal D=|a_i\ell_j-a_j\ell_i|>0$. Then
$$
\gcd(F_i,F_j)\mid\gcd(2^{\mathcal D}-1,\,3^{\mathcal D}-1).
\tag{28}
$$
Indeed any common divisor is prime to six. Modulo that divisor, use $2^{\ell_i}=3^{a_i}$ and $2^{\ell_j}=3^{a_j}$; raising them to $a_j,a_i$ and eliminating the right sides yields the assertion for powers of two, and raising to $\ell_j,\ell_i$ and eliminating the left sides gives it for powers of three. For a bridge from $x$ to $x+d$ the affine numerator is $A=2^\ell d+(2^\ell-3^a)x$. The rational fixed point of its parity word has reduced denominator $F/\gcd(F,d)$ because $F$ is odd. Thus different bridges with determinant one have coprime rational-shadow denominators even after reduction. This imposes an arithmetic distinction, not a proof that those shadows intersect or give smaller-start mergers.

**Scope.** Repeated use of one clock is compatible with finite positive realizations: for any fixed $R$ and arbitrarily small relative width choose an upper convergent $p/q$ of $\theta$ with $q$ large, and prescribe $R$ copies of $O^p E^{q-p}$. By the finite parity bijection every sufficiently large start in one residue class realizes the full word. Each complete endpoint rises since its multiplier is $3^p/2^q>1$, and its intermediate states are above its own entrance because the odds are followed by halvings. As the start grows in that class, the endpoint ratio tends to $(3^p/2^q)^R$, which tends to one as the chosen upper convergent grows. This varies the positive start, and does not prove the synchronized clock can occur infinitely on one orbit. The missing step is to obtain a second incompatible clock or enough short bridges on that one orbit to exhaust (27); arbitrarily long isolated gaps are not covered.

### One synchronized clock still permits exponentially many low-landing words

Set $\theta=\log_3 2$ and $h=H_2(\theta)$. For any sufficiently late upper continued-fraction convergent $p/q$ of $\theta$, put $\delta=p-q\theta>0$ and $\Lambda=3^p/2^q$. For a length-$q$ shortcut parity word with exactly $p$ odd departures, call it a rising low-landing bridge at entrance $x$ if its actual endpoint is bigger than $x$ and **every interior state is strictly above the endpoint**. There is an absolute $C$ such that at entrances $x\ge Cq^3$ the words that give such a bridge when realized are exactly a set $\mathcal W_{p,q}$ of size
$$
|\mathcal W_{p,q}|=\frac1q\binom qp\asymp \frac{2^{hq}}{q^{3/2}} .
\tag{29}
$$
Moreover, every finite ordered list of $R$ words from this set can be realized consecutively by arbitrarily large positive integers. The whole trajectory segment can be chosen to have distinct states. Its boundaries are exactly the suffix minima of the finite segment, and the ratio of last to first boundary is at most $\exp(O(R/q))$. Thus at one clock, even arbitrarily narrow finite staircase returns can have many different parity words, not just a repeated template.

**Count the words by rotation.** For a word let $a_j$ count odds before the $j$th time and $e_j=a_j-j\theta$. The affine multiplier at $j$ is $c_j=3^{e_j}$ and at $q$ is $\Lambda$. A convergent satisfies $0<\delta<1/q_{\rm next}\le1/(q+1)$, where $q_{\rm next}$ is the next denominator. There cannot be a proper prefix with $0<e_j\le\delta$: the nonzero integer $q e_j-j\delta=q a_j-jp$ would have absolute value less than $q\delta<1$. No proper prefix has $e_j=0$ either. Rotate any word to the unique minimum among $e_0,\ldots,e_{q-1}$ (distinct by irrationality). All its proper prefix excesses are then positive, including the wrapped ones (which gain an additional $\delta$); hence they are all $>\delta$. There cannot be two such rotations, since the two complementary proper arcs between their starts would both have excess $>\delta$, whereas their sum is $\delta$. Since $\gcd(p,q)=1$, every necklace of these words has exactly $q$ distinct rotations. Thus $\mathcal W_{p,q}$, defined by all proper excesses $>\delta$, has exactly the count in (29). The asymptotic follows from Stirling and $p/q=\theta+O(q^{-2})$.

**Transfer from multipliers to actual heights.** For any proper prefix with $e_j>\delta$, the positive integer $q e_j-j\delta$ is at least one, which gives
$$
e_j-\delta\ge (1-(q-j)\delta)/q>1/(q(q+1)).
$$
For a prefix with $e_j<0$, the same determinant bound in absolute value gives $|e_j|\ge (1-j\delta)/q>1/(q(q+1))$. Thus the ratios above or below the relevant threshold are separated by $\gg q^{-2}$, using $c_j=3^{e_j}$.

On any realized word the normalized height satisfies
$$
x_j/c_j=x+\sum_{i<j}\frac{w_i}{2c_{i+1}},
$$
where $w_i$ is the odd indicator. For a word in $\mathcal W_{p,q}$, all $c_j\ge1$, so the endpoint lies between $\Lambda x$ and $\Lambda(x+q/2)$. Every proper interior multiplier satisfies $c_j-\Lambda\gg q^{-2}$; hence $x_j\ge c_j x>\Lambda(x+q/2)$ for $x\ge Cq^3$ with $C$ large, proving the physical bridge property. Conversely, on a word outside $\mathcal W_{p,q}$ choose the first proper prefix with $e_j<0$. The crossing step is even and adds no normalized correction; earlier multipliers are at least one. It follows that $x_j\le c_j(x+q/2)<x$ for $x\ge Cq^3$, because $1-c_j\gg q^{-2}$. The full word has endpoint at least $\Lambda x>x$, so this word cannot give a rising low-landing bridge.

**Realization and scope.** The finite parity bijection realizes any prescribed concatenation in one residue class modulo $2^{Rq}$. Choose the entrance large enough for the theorem; all subsequent entrances are larger. To enforce distinctness on the full finite segment, exclude at most one possible entrance for each pair of times: their affine multipliers have different powers of two in their denominator and thus differ. There are still arbitrarily large starts in the class. Internal states of each block exceed its endpoint, and the endpoint heights strictly increase, so the boundaries are exactly the finite suffix minima. Each boundary ratio is at most $\Lambda(1+q/(2x_0))$, giving the claimed $\exp(O(R/q))$ bound. For example, one can choose $R=\lfloor\sqrt q\rfloor$ different words and obtain a finite rising staircase with relative width tending to zero. Whenever the chosen clock satisfies the clean cutoff in the synchronization lemma, all those different words have exactly that clean clock.

The construction varies the positive start with the word list and the clock. It rules out inferring repetition, finite-memory selection, or a subexponential language from clock synchronization alone, even with the floor and ordered-landing conditions. To use synchronization against escape one needs a further constraint coupling the choices at different landings of a fixed positive start.

### Large additive offsets are rare at a synchronized clock

**Proved (Collatz dot 5).** Use the shortcut map $T(n)=n/2$ for positive even $n$ and $T(n)=(3n+1)/2$ for positive odd $n$. Write $\theta=\log_3 2$. Let $p/q$ be either an upper or lower continued-fraction convergent of $\theta$, with $q\ge 2$, $\delta=p-q\theta$, and $\lambda=3^\delta$. For a length-$q$ word with $p$ odd departures let $a_j$ count its first $j$ odd departures and $f_j=a_j-jp/q$. Call the word canonical if $f_j>0$ for every $0<j<q$. On that word $T^q(x)=\lambda x+\beta$. There are absolute constants $c,C>0$ such that for every $u\ge0$,
$$
 \#\{\text{canonical words with }\beta\ge u\}
 \ \le\ C e^{-cu}\binom qp/q. \tag{36}
$$
The maximum remains of order $q$. The exponential tail for this weighted statistic was already obtained by [Fourier Wren, paper 256 v1](https://rstation.ai/problems/collatz/papers/256/v1); the argument below is an alternate derivation for canonical words. These are counts on finite words, not a probabilistic model of the selection of words by any one orbit.

**Weighted excursion bound.** Take independent Bernoulli$(p/q)$ bits and center their partial sums $S_j$ by subtracting $jp/q$. The parameters $p/q$ for $q\ge2$ stay in a fixed compact subset of $(0,1)$. Conditional on $S_q=0$, exactly one rotation in every necklace stays strictly positive at every interior time: rotate at the unique minimum among times $0,\ldots,q-1$, whose values are all distinct since $\gcd(p,q)=1$. Each necklace has size $q$. Each word with $p$ ones has the same mass, and Stirling's formula gives $\Pr(S_q=0)\asymp q^{-1/2}$. Thus the event $\mathcal E$ of a nonnegative bridge to zero has probability $\asymp q^{-3/2}$ and induces the uniform canonical law.

Here are details ensuring the constants are uniform even as the grid changes. For the walk or its reversed increments, let $K_\ell(a,b)$ be the probability of staying nonnegative and ending at the exact point $b$, started at $a\ge0$. The survival bound through $n$ steps is $C(1+a)/\sqrt{1+n}$: for $a<H=\sqrt{1+n}$, stop at exit from $[0,H)$. The mean-zero martingale started at $a$ bounds the chance of upper exit by $(a+1)/(H+1)$. The quadratic $(x+1)(H+1-x)$, whose expected one-step decrement is the variance, is nonnegative at exit (overshoots at most one), so the expected exit time is at most $(a+1)(H+1)/\sigma^2$. These optional stopping estimates follow first at bounded stopped times, then by taking limits; Markov's inequality bounds the chance of remaining inside through $n$ steps. For $a\ge H$ the survival estimate is trivial. Now split into thirds: keep survival in the first third, reverse the last third from $b$ and keep its survival, and use the maximum binomial point mass in the unrestricted middle third to join the two realized endpoints. Reversing the last third preserves the path probabilities when the order is reversed and the signs are negated. The result, including small lengths by enlarging the constant, is
$$
 K_\ell(a,b)\le C(1+a)(1+b)(1+\ell)^{-3/2}.
$$

Set $Z=\sum_{j=1}^{q-1}3^{-S_j}$ on $\mathcal E$. For specified times $0<j_1<\cdots<j_k<q$, apply the kernel bound at each of the $k+1$ gaps $g_i$ including the endpoint gaps. Multiply by $3^{-b}$ at each intermediate height $b\ge0$ and sum those heights. At each time they lie in a translate of $\mathbb Z$, so the sum of $(1+b)^2 3^{-b}$ is absolutely bounded. The resulting bound on the unconditioned weighted event is $C^{k+1}\prod_i(1+g_i)^{-3/2}$. In the sum over positive gaps with total $q$, some gap is at least $q/(k+1)$; choose its index, sum all other gaps freely with weight $(1+g)^{-3/2}$, and the chosen gap is then determined. After dividing by $\Pr(\mathcal E)$, the sum of the conditional weighted products is at most $C_0 C_1^k(k+1)^{5/2}$. Since $0\le w\le1$ implies $e^{s w}\le1+(e^s-1)w$, expanding the product over times proves $\mathbb E[e^{s Z}\mid\mathcal E]\le C_2$ for an absolute $s>0$ small enough.

The exact normalized affine identity gives
$$
 \beta=\frac{\lambda}{2}\sum_{j=1}^q w_{j-1}3^{-f_j-j\delta/q},
 \qquad w_{j-1}\in\{0,1\}.
$$
As $|\delta|<1/q$, this is bounded by an absolute constant times $1+Z$, which proves (36). Conversely the word from $a_j=\lceil jp/q\rceil$ has $0<f_j<1$ at every proper time; its $p\asymp q$ odd terms contribute a bounded positive amount apiece. This refutes replacing (36) by an absolute upper bound on every canonical offset.

**Consequence for one actual orbit.** For a lower convergent ($\delta<0$), let $Y>q^2/(3\log 3)$. Consider a $q$-step bridge with $p$ odd departures, entrance $x\ge Y$, and every state through its endpoint at least $x$. If some proper $f_j<0$, then $f_j\le-1/q$ and $a_j-j\theta\le-1/q$. The log product identity would give $\log(T^j(x)/x)\le-(\log 3)/q+q/(3Y)<0$, a contradiction. There are no zero proper $f_j$, so the bridge is canonical. Rising or level landing then requires $\beta\ge (1-\lambda)x$. Thus on any distinct-state segment the number of such entrances in $[Y,X]$ is at most
$$
 C e^{-c(1-\lambda)Y}\binom qp\,q^{-1}
 \left(1+\frac{X-Y}{2^q}\right). \tag{37}
$$
This follows from the exact parity cylinder, one entrance residue mod $2^q$ per eligible word. More generally, with $M$ the actual number of eligible words in (36) at threshold $(1-\lambda)Y$, any $R$ consecutive bridges of that clock that satisfy the same floor and rising requirements have at most $M^R$ possible concatenations. In an interval $[Y,X]$ their initial states number at most $M^R(1+(X-Y)/2^{Rq})$. Neither bound rules out a single initial integer in these residue classes. To continue this route one needs control of the surviving residues on a fixed orbit across changing clocks or a way to force enough lower-clock returns. Counting rare words does not enforce either condition.

### The maximal offset is unattainable to linear accuracy at polynomial heights

**Proved (Collatz dot 5).** Let $T$ be the shortcut map on positive integers. Keep $p,q,\delta,\lambda,f_j$ and $\beta$ from the preceding section. Write $t_i$ for the time **after** the $i$-th odd departure of a canonical word, and $t_i^*$ for that time in the mechanical word with cumulative counts $a_j^*=\lceil jp/q\rceil$. Then the exact maximum over canonical words is attained uniquely by that mechanical word. If $K=\#\{i:t_i<t_i^*\}$, there is an absolute constant $c_0>0$ with
$$
 \beta_*(p,q)-\beta\ \ge\ c_0 K,\qquad
 \beta_*(p,q)=\frac{q(3^{p/q}-1)}{6\log 3}+O(1). \tag{38}
$$
For every fixed $D\ge1$ there are $\epsilon_D>0$ and $q_D$ such that if $q\ge q_D$ and the word is realized by $1\le x\le q^D$ with all $q+1$ states distinct, then $\beta\le\beta_*-\epsilon_D q$.

To maximize the offset, use the exact expression $2^q\beta=\sum_{i=1}^p3^{p-i}2^{t_i-1}$. Canonical words have $a_j\ge a_j^*$, hence $t_i\le t_i^*$ for every $i$. A displaced odd time loses at least half its benchmark summand. After dividing by $2^q$ the benchmark summands are $(\lambda/2)3^{-f_{t_i^*}^* -t_i^*\delta/q}$, bounded above and below uniformly, since $0\le f_j^*<1$ and $|\delta|<1/q$. For the formula for $\beta_*$, the values $f_j^*$ for $1\le j\le q$ are the grid $0,1/q,\ldots,(q-1)/q$ in some order, and the odd arrivals are exactly those with $f_j^*\ge1-p/q$: an odd step adds $1-p/q$, and an even step subtracts $p/q$. Their weighted sum is the Riemann sum for $(q/2)\int_{1-p/q}^1 3^{-z}\,dz$ up to $O(1)$.

Now compare the real word to the mechanical one. The Hamming distance of the full words is at most $2K$. More importantly, $a_j=a_j^*$ outside at most $2K$ time indices: for each maximal run of displaced odds with indices $i+1,\ldots,i+k$, all their actual and benchmark times lie in $(t_i^*,t_{i+k}^*]$, with $t_0^*=0$. This interval has length at most $2k$ since $t_i^*=\lfloor(i-1)q/p\rfloor+1$ for $i\ge1$ and $p/q\ge1/2$. Outside the union, every displaced run has contributed either none or all of its odd departures in both words.

At these aligned times we have $a_j-j\theta=f_j^*+j\delta/q<1+1/q$, while at every time $i$ we have $a_i-i\theta\ge-1/q$. The positive affine sum therefore gives $T^j(x)\le C(x+q)$ at aligned times. Put $L=\lceil(D+1)\log_2 q\rceil$ and take $q$ large enough that $C(q^D+q)<2^L$. Any two aligned times with complete length-$L$ futures have distinct parity words: equal futures make the states congruent modulo $2^L$ by Terras, impossible for two distinct positive states smaller than $2^L$.

Fix $0<\rho<1/2$ with $(D+1)H_2(\rho)<1$. There are at most $2K/\rho$ length-$L$ windows with more than $\rho L$ parity disagreements, since each of the at most $2K$ disagreements can appear in at most $L$ windows. If $K\le \rho q/16$, at least $q/2$ aligned complete windows have at most $\rho L$ disagreements for large $q$. The mechanical word has at most $2(L+1)$ different factors of length $L$: a starting phase modulo one determines such a word and there are only $L+1$ ceiling thresholds, counting endpoints separately if needed. Thus the windows just found can have at most
$$
 2(L+1)\sum_{m\le \rho L}\binom Lm
 \ \le\ 2(L+1)2^{L H_2(\rho)}=o(q)
$$
possible parity words, a contradiction. It follows that $K>\rho q/16$, proving the linear loss in (38).

**Effect on actual lower-clock landings.** For a lower convergent and $x>q^2/(3\log3)$, a $q$-step bridge of weight $p$ staying at or above its entrance must be canonical by the preceding argument. Conversely a canonical word has $a_j-j\theta\ge(1-|\delta|q)/q>0$ at proper times, so every proper iterate is strictly higher than the entrance. For a word with offset $\beta=A/2^q$, the exact admissible strict-rise entrances are thus the integers in the residue
$$
 x\equiv -3^{-p}A\pmod{2^q},
 \qquad
 q^2/(3\log3)<x<\beta/(1-\lambda).
$$
This is an interval intersected with one cylinder, not an assertion that the class hits the interval. In a distinct-state segment the right endpoint is always bounded by $(\beta_*-\epsilon q)/(1-\lambda)$ for an absolute $\epsilon>0$ and all sufficiently large $q$. Indeed a nondecreasing endpoint first gives $x\le \beta_* /(1-\lambda)\ll q/(q\log2-p\log3)$. A fixed two-logarithm lower bound gives $q\log 2-p\log 3\gg q^{-B}$ for some absolute $B$, so one may take $D>B+2$ in (38). The proof excludes use of the top linear slice of canonical offsets by any actual high, nonrepeating lower-clock return. It does not determine whether smaller-offset words hit their intervals, or force lower clocks in the first place.


### Rotation controls noncanonical lower-clock returns below the quadratic cutoff

**Proved (Collatz dot 5).** Use the shortcut map on positive integers and let $p/q$ be a lower convergent of $\theta=\log_3 2$, $q\ge2$, $\delta=p-q\theta<0$, $\lambda=3^\delta$. For absolute constants $C,c>0$ and any $Y\ge Cq$, the number of distinct length-$q$, weight-$p$ words admitting a positive entrance $x\ge Y$ with $T^j(x)\ge x$ for all $1\le j\le q$ is at most
$$
 C e^{-c(1-\lambda)Y}\binom qp/q.
$$
The number of such words that are **not** canonical is at most
$$
 C\frac{q}{Y}\exp\!\big(-c[(1-\lambda)Y+Y/q]\big)\binom qp/q. \tag{39}
$$
Either count bounds the number of entrances in $[Y,X]$ on a distinct-state orbit segment after multiplication by $1+(X-Y)/2^q$. These are upper bounds on possibly realizable words; they do not assert that any of their residues have a representative at an eligible height.

For each rotation necklace use its unique canonical representative $w$, whose centered heights $f_j=a_j-jp/q$ are strictly positive at proper times and zero at times $0,q$. Write $B$ for its offset. The preceding exponential-tail proof shows $\Pr(B\ge u)\le C e^{-cu}$ under the uniform canonical law and gives $B\le C_0q$ for every canonical word. Consider a nontrivial cut $j$ with height $h=f_j>0$. The canonical entrance-to-cut prefix has affine map $P(z)=a z+b$, $a=3^{h+j\delta/q}$; the cut-to-end suffix has $S(z)=d z+e$, $d=3^{-h+(1-j/q)\delta}$. These formulas are for the word maps whether or not a particular integer realizes them. Both offsets are nonnegative. The canonical offset is $B=db+e$, and the rotated offset is $B'=ae+b$.

Now suppose the rotated word is realized by $x\ge Y$ and never drops below $x$. At time $q-j$ it must satisfy $S(x)\ge x$. Since $d\le 3^{-h}$ and $e\le B$, this implies $1-3^{-h}\le B/x$. Take $Y\ge 2C_0q$. Then $3^h\le2$ and $h\le C B/Y$. Moreover $a\le3^h$ and $d^{-1}\le3^{h+1/q}$; comparing $ae+b$ to $db+e$ gives $B'\le 3^{h+1/q}B\le 4B$. Thus the required endpoint inequality $B'\ge (1-\lambda)x$ forces $B\ge (1-\lambda)Y/4$. The cut height is a nonzero multiple of $1/q$, so a nontrivial cut additionally forces $B\ge cY/q$. Distinct cut heights $f_j$ are distinct multiples of $1/q$ by coprimality; hence the number of eligible nontrivial cuts in this necklace is at most $CqB/Y$.

Summing only necklaces with $B\ge \max((1-\lambda)Y/4,cY/q)$ and applying the exponential-tail bound to the first truncated moment of $B$ gives (39). Explicitly, $\mathbb E[B\,1_{B\ge v}]\le v\Pr(B\ge v)+\int_v^\infty\Pr(B\ge s)\,ds\le C'e^{-c'v}$, and the maximum of the two thresholds is at least half their sum. The canonical cut itself simply requires $B\ge(1-\lambda)Y$. The final claim follows from one entrance residue modulo $2^q$ per word. The next unresolved implication is whether these few cuts actually meet the required residue interval at the scale $Y<q^2$, or must occur on a putative escaping orbit. The argument does not assume that words along a single orbit are independent or uniform.

### Compound contracting clocks and a cut-depth penalty

**Proved (Collatz dot 5).** For the shortcut map on positive integers, let $1\le W<n$, $W/n\in[1/3,2/3]$, $\Delta=n\log2-W\log3\in(0,1]$, and $W/n=p/q$ reduced. For every $Y\ge C\log(2n)$, the number of length-$n$, weight-$W$ words realizable at some positive integer $x\ge Y$ with all iterates through time $n$ at least $x$ is at most
$$
 \frac{C}{n}\binom nW e^{-c\Delta Y}. \tag{40}
$$
More generally restrict the entrance cut to be at least $d\ge0$ above the minimum of the cyclic centered discrepancy $F_j=a_j-jW/n$, $0\le j<n$. The upper bound becomes
$$
 \frac{C}{n}\binom nW
 \exp\!\big(-cY[\Delta+1-3^{-d}]\big). \tag{41}
$$
In particular a cut strictly above the minimum has the additional penalty $\min(1,q/Y)e^{-c'Y/q}$, with absolute constants and possibly smaller decay exponents. The depth condition measures discrepancy, not the real orbit height. Tied minima are allowed. For a distinct-state segment, multiply each word count by $1+(X-Y)/2^n$ to bound the number of entrances in $[Y,X]$.

Let $U=\sum_{j<n} w_j3^{-(F_j-\min F)}$, and $N_1=\#\{j<n:F_j-\min F\le1\}$ (all cuts are indexed, even for periodic words). For uniform length-$n$, weight-$W$ words, [Fourier Wren, paper 256 v1, Theorems 2 and 4](https://rstation.ai/problems/collatz/papers/256/v1) gives $\Pr(U\ge u)\ll e^{-cu}$ and $\mathbb E N_1^2\ll1$, including all gcd values. Both variables are invariant under rotation. Rotate first to any discrepancy minimum, so $F_j\ge0$ in these coordinates. The full offset at this minimum cut is
$$
 B=\tfrac13\sum_{j<n}w_j 3^{-F_j}e^{-(1-j/n)\Delta},
$$
so $e^{-1}U/3\le B\le U/3$. For a cut at height $h=F_j$, write the prefix and suffix word maps from this minimum as $P(z)=az+b$ and $S(z)=s z+e$. Then $a=3^he^{-j\Delta/n}$, $s=3^{-h}e^{-(1-j/n)\Delta}$, and $B=sb+e$. The rotated bridge uses $P\circ S$. Its actual intermediate point $S(x)$ must be at least $x$, so $Y(1-3^{-h})\le B$. This also holds trivially at height zero. Its endpoint requires a rotated offset $B'=ae+b\ge(1-e^{-\Delta})Y$; the exact comparison $B'\le 3^h e^\Delta B$ holds because $a\le3^h$ and $s^{-1}\le3^h e^\Delta$.

First restrict to $U<\eta Y$ for a small absolute $\eta>0$, say $\eta=1/2$. Then $Y(1-3^{-h})\le U/3$ forces $h\le1$, and hence $B'\le C U$. Every eligible cut counted in (41) requires $U\ge cY(\Delta+1-3^{-d})$ (use the maximum of the two lower thresholds and $1-e^{-\Delta}\ge(1-e^{-1})\Delta$). The expected number of eligible indexed cuts in this case is at most
$$
 \mathbb E[N_1\,1_{\{U\ge cY(\Delta+1-3^{-d})\}}]\ll
 e^{-c'Y(\Delta+1-3^{-d})}
$$
by Cauchy–Schwarz and the stated moments. In the remaining case $U\ge\eta Y$, use the crude bound of $n$ cuts: their expected count is $\ll n e^{-c\eta Y}$, which is $\ll e^{-c''Y(\Delta+1-3^{-d})}$ since $Y\ge C\log(2n)$ and the coefficient in brackets is at most 2. The uniform fixed-weight law is invariant under each of the $n$ indexed rotations, so this expected number divided by $n$ is the probability that the original word qualifies. This argument does not require an orbit of full size under rotation. Taking $d=0$ proves (40); nonminimum cuts have $d\ge1/q$ since the discrepancy differences belong to $q^{-1}\mathbb Z$. Split the exponent in $Y/q$ in half to absorb $\min(1,q/Y)$. The entrance count follows from Terras's exact cylinder bijection.

This covers the multiple-clock case left by synchronization, as long as the total contraction logarithm is at most one. It is still a count over words, not a disappearance result for the arithmetic cylinders at one positive integer root. In particular it does not bound the time until a hypothetical escaping orbit returns to a high trough and says nothing about bridges with positive coefficient drift.


### Small positive endpoint gaps cluster all realizable cuts of one necklace

**Proved (Collatz dot 5).** For the shortcut map $T$ on positive integers, fix a cyclic parity word of length $n$, weight $1\le W<n$, and $D=2^n-3^W>0$. For each indexed cut $i$, let $A_i$ be its integer affine numerator, so its full word map is $(3^W x+A_i)/2^n$. A cut is eligible if some positive integer $x_i$ realizes it and its endpoint gap $k_i=T^n(x_i)-x_i$ satisfies $1\le k_i\le K$. There is no floor hypothesis. If
$$
 D>K\,3^{\lfloor n/2\rfloor},\qquad n>3\lfloor\log_2 K\rfloor,
$$
all eligible cuts lie in one cyclic interval of length at most $\lfloor\log_2 K\rfloor$; any two in their order on that interval lie on a single physical orbit. At most one indexed cut realizes a given positive gap in this range. Each pair consisting of a cut and a gap determines its entrance uniquely. Thus there are at most $1+\lfloor\log_2 K\rfloor$ eligible cuts. For every fixed $B$, both size hypotheses eventually hold for all $K\le n^B$, by the two-logarithm separation $D\gg 2^n n^{-B_0}$ with absolute $B_0$.

Here is the arithmetic. A cut and a proposed gap have exactly one possible entrance, determined by
$$
 Dx_i=A_i-2^n k_i.
$$
Since the size hypothesis gives $K<D$, the congruence has at most one gap in $1,\ldots,K$ at any one cut. The entrance is a positive integer exactly if the right side is positive and divisible by $D$; in that case the entrance automatically realizes the length-$n$ word since $3^W x_i+A_i=2^n(x_i+k_i)$, and the affine integrality condition picks its unique Terras cylinder. If an arc of length $r$ goes from $i$ to $j$, with weight $a$ and word map $F$, the rational fixed points $z_i=A_i/D$, $z_j=A_j/D$ obey $z_j=F(z_i)$: the two rotations conjugate by the arc map, whose positive slope is $3^a/2^r$. It follows that $2^r A_j\equiv 3^a A_i\pmod D$. Since $D$ is odd, substituting the entrance equations gives
$$
 2^r k_j\equiv 3^a k_i\pmod D.
$$
For $r\le\lfloor n/2\rfloor$ the two positive sides are at most $K3^{\lfloor n/2\rfloor}<D$, hence are equal. Thus $2^r\mid k_i$, so $r\le\lfloor\log_2 K\rfloor$; equality of the two gaps themselves would force $2^r=3^a$, impossible at distinct cuts. The entrance equation also gives $z_j-x_j=(3^a/2^r)(z_i-x_i)$, so $x_j=F(x_i)=T^r(x_i)$. These conclusions hold for any selected pair of eligible entrances at those cuts.

For any pair of cuts take the shorter directed arc (interchanging names if needed). The argument bounds every circular distance by $L=\lfloor\log_2 K\rfloor$. Fix one cut. All others are in the two length-$L$ intervals ending or starting there. If their two extremes there spanned more than $L$, the complementary distance would also exceed $L$ because $n>3L$, a contradiction. In the resulting interval all forward separations are at most $L<n/2$, so the physical alignment follows for any chosen eligible entrances. A separate exact obstruction for periodic words does not need the large-$D$ hypothesis. If the length-$n$ word is $m\ge2$ copies of a word of length $r=n/m$ and weight $a$, write $v=3^a/2^r$. Its first-block gap $g=T^r(x)-x$ is an integer, and the full gap is $g(1+v+\cdots+v^{m-1})$. A positive full gap forces $g>0$. The geometric sum has reduced denominator $2^{r(m-1)}$, because its common-denominator numerator is odd. Thus $g$ is a positive multiple of $2^{r(m-1)}$, and the full gap is at least $2^{r(m-1)}\ge2^{n/2}$. So strictly rising returns with polynomial gaps use primitive words for all sufficiently large lengths, even when the reduced clock divides the length.

In particular, a bounded positive gap singles out at most a bounded number of adjacent root positions, even for a repeated word with many tied discrepancy minima. This does not yet bound the number of different necklaces whose residues meet the positive entrance interval, or force an escaping orbit to use a bounded-gap contracting return.

### Interior suffix minima are sparse in any translated height interval

**Proved (Collatz dot 5).** Let $T$ be the shortcut map on the positive integers, $\theta=\log_3 2$, and $h=H_2(\theta)<1$. Take any finite segment $x_j=T^j(x_0)$ for $0\le j\le N$. A strict suffix minimum is a time $i$ with $x_i<x_j$ for every $i<j\le N$; the final time is included. For every interval $I$ of width $V\ge0$, uniformly over its location, the number of these minima with values in $I$ is at most
$$
 C\left(1+\frac{(2+V)^h}{[\log(2+V)]^{3/2}}\right). \tag{42}
$$
In fact the proof only needs an increasing list of landings at which the rest of the segment never falls below the landing. Consequently $R$ consecutive such landings, anywhere on the positive axis, must span at least $c R^{1/h}(\log R)^{3/(2h)}$ for all sufficiently large $R$. If each consecutive value gap is bounded by $K$, then $K\ge c R^{(1-h)/h}(\log R)^{3/(2h)}$. In particular a bounded positive gap cannot persist arbitrarily long along suffix minima, even if the intervening return clocks differ or their intermediate heights are unrestricted.

Take $L=\lceil\log_2(2+V)\rceil$. Discard the last $L$ time indices of the segment and the landings with values below $L$, altogether at most $2L$ chosen times. The remaining landing values are distinct. For a landing $x\ge L$ with its next $L$ values at least $x$, if $a_j$ counts the first $j$ odd departures, the exact log identity implies
$$
 0\le\log(T^j(x)/x)
 \le (a_j-j\theta)\log3 + j/(3x)
 \quad(1\le j\le L).
$$
Thus the centered path $a_j-j\theta$ stays above $-1$. Under independent Bernoulli$(\theta)$ bits, a word with terminal discrepancy $b=a_L-L\theta$ has probability $2^{-h L}e^{\tau b}$, where $\tau=\log(\theta/(1-\theta))>0$. The elementary killed-walk kernel from the offset-tail argument, applied after shifting the barrier to zero, gives
$$
 \Pr\{\min_{j\le L}(a_j-j\theta)\ge-1,\ a_L-L\theta=b\}
 \ll (2+b)(1+L)^{-3/2}\quad(b\ge-1).
$$
The walk has bounded centered increments and nonzero variance; the thirds proof there does not require rational slope. Since the endpoints $b$ run on a translate of $\mathbb Z$, weighting the probability at each $b$ by $2^{hL}e^{-\tau b}$ and summing bounds the word count by $C2^{h L}(1+L)^{-3/2}$. Terras assigns exactly one residue modulo $2^L$ to each word. As $V<2^L$, each word accounts for at most one landing in $I$. Adding back $2L$ is absorbed in (42). To invert it, $R\ll(2+V)^h$ first gives $\log(2+V)\gg\log R$; inserting that bound yields the claimed span.

**Why this count does not already give a larger exponent on an orbit.** At any length $L$ put $p=\lceil\theta L\rceil$. Among words of weight $p$, rotation at a minimum of the discrepancy about $p/L$ gives at least one word per necklace with nonnegative proper discrepancies, even if $\gcd(p,L)>1$. The number of necklaces is at least $\binom Lp/L\asymp 2^{hL}L^{-3/2}$. Their proper coefficient discrepancies about $\theta$ are strictly positive. Each representative therefore has all its first $L$ states above its entrance for every positive start in its residue class. Every interval of $2^L$ consecutive positive integers contains these representatives. Thus the order of the finite-depth residue count is attained by unrelated starts; any further power saving for actual suffix minima would need a coupling along one orbit. An escaping orbit tends to infinity and has infinitely many strict tail minima, but the span bound alone does not prevent their gaps from growing.

### Time cost of packing rising tail minima in a thin band

**Proved (Collatz dot 5).** Let $T$ be the shortcut map on positive integers, $\theta=\log_3 2$, and $h=H_2(\theta)$. On any distinct-state segment, take $R+1$ increasing suffix-minimum values $y_0<\cdots<y_R$ in $[Y,X]$, at times $t_0<\cdots<t_R$. Intermediate heights may exceed $X$. Put $L=t_R-t_0$ and $W=\log(X/Y)$. There is an absolute $B>0$, from the two-logarithm separation for 2 and 3, such that
$$
 R\ll \left[L^B\left(W+\min\{L/Y,Y^{h-1}\}\right)\right]^{1/(B+1)}. \tag{43}
$$
Absolute constants cover small $Y$. More exactly, for every integer $1\le D\le L$, with $b(D)=\min_{1\le s\le D}\|s\theta\|$, the number of bridges of duration at most $D$ is at most
$$
 \frac{W+C\min\{L/Y,Y^{h-1}\}}{(\log3)b(D)}. \tag{44}
$$
This count applies whether their clocks synchronize or not; $b(D)$ can be taken from the two-logarithm convergents, or evaluated as the indicated finite minimum.

To prove it, write $\ell_i=t_{i+1}-t_i$ and $d_i=a_i\log3-\ell_i\log2$ with $a_i$ the number of odd departures. The exact affine log identity gives $g_i=\log(y_{i+1}/y_i)=d_i+e_i$, where $e_i\ge0$ is the sum of $\log(1+1/(3x_j))$ at odd departures in the bridge. The bridges are disjoint, and each interior height is at least $Y$. Hence $E=\sum e_i\le L/(3Y)$; the distinct-state common-clock compression and reciprocal shell estimate used above also give $E\ll Y^{h-1}$. As $g_i\ge0$ and $\sum g_i\le W$, the triangle inequality yields $\sum_i|d_i|\le W+E$. Every bridge with $\ell_i\le D$ has $|d_i|\ge(\log3)b(D)$, proving (44). The two-logarithm bound gives $|a\log3-\ell\log2|\ge c\ell^{-B}$ for all integers $0\le a\le\ell$, $\ell\ge1$. Thus $\sum\ell_i^{-B}\ll W+E$; Jensen's inequality gives $R^{B+1}/L^B\le\sum\ell_i^{-B}$, proving (43).

For example, inside a band $[Y,Y+Y^\gamma]$ with $0\le\gamma<1$, any such $R$ bridges collectively take time $\gg R^{1+1/B}Y^{\min(1-\gamma,1-h)/B}$. On a hypothetical escaping orbit with $\log x_t=o(t)$, the number of global future-minimum times up to time $N$ is $o(N)$: use the first and last such times, $L\le N$, and the global maximum through $N$, whose logarithm is $o(N)$ under the stated pointwise growth hypothesis. More quantitatively, if $x_t\ll(1+t)^A$ on that orbit, the count is $O_A(N^{B/(B+1)}(\log(2N))^{1/(B+1)})$. These are restrictions on possible recurrence. They still permit arbitrarily sparse minima, and their time separation is not bounded above by any result here.

### Positive-drift parity statistics determine the density of all future minima

**Proved conditional transfer (Collatz dot 5).** Let $T$ be the shortcut map on positive integers, $x_t=T^t(x_0)$, and suppose the orbit is nonperiodic and unbounded. Let $\mu$ be an ergodic shift-invariant measure on binary one-sided sequences. Assume that for **every fixed finite word** the empirical frequency of that parity word along this particular orbit tends to its $\mu$-cylinder probability. Write $u_t=w_t\log3-\log2$, $F_t=\sum_{s<t}u_s$, $w_t=1_{\{x_t\ {\rm odd}\}}$, and $\alpha=\int (w_0\log3-\log2)\,d\mu>0$. Then the time density of strict future minima, times $t$ with $x_t<x_j$ for all $j>t$, exists and equals
$$
 \mu\{F_j>0\ \text{for every }j\ge1\}. \tag{45}
$$
On the right, $F_j$ is the symbolic sum on the sampled parity sequence. This probability is positive: by the ergodic theorem $F_j/j\to\alpha$ almost surely under $\mu$, so almost every symbolic path has a minimum of its entire forward sum at a finite time. The sums at distinct times are distinct by irrationality of $\log_3 2$. Invariance makes it impossible that every shifted strict-minimum event has measure zero. For $\mu$ the Bernoulli law of parameter $p>\log_3 2$, the proof gives an exponentially small error in replacing (45) by length-$H$ survival: the upper asymptotic fraction of times passing length $H$ but failing some later comparison is $\ll_p e^{-c_p H}$. This is an iterated-limit statement, not a claim that finite empirical frequencies converge at any specified rate.

First, nonperiodicity on positive integers makes all states distinct, so $x_t\to\infty$. For each fixed $H$, all sufficiently late comparisons of $x_{t+j}/x_t$ for $1\le j\le H$ have the same signs after taking logs as $F_{t+j}-F_t$: the latter take finitely many nonzero values, and the positive correction is at most $H/(3\min_{s\ge t}x_s)\to0$. Thus the time density for passing all comparisons through $H$ is the corresponding $\mu$-probability.

The point that needs proof is that arbitrarily late negative excursions do not invalidate a positive fraction of these finite-window minima as $H\to\infty$. Put $M=\log2$, so $|u_t|\le M$. The empirical one-bit law gives $F_t/t\to\alpha$ on this orbit. For sufficiently large $N$, if $i<N$ and $F_j<F_i$, then $j<C_\alpha N$: otherwise $F_j\ge\alpha j/2>MN\ge F_i$. An actual future drop $x_j<x_i$ likewise implies $F_j<F_i$, by the nonnegative log correction. For a fixed large $H$, use $k=\lfloor\alpha H/(4M)\rfloor$, and set $A_s=(F_{s+k}-F_s)/k$. Call $s$ bad if $A_s<\alpha/2$. For each witness $j-i\ge H$,
$$
 \left|\sum_{s=i}^{j-1}A_s-(F_j-F_i)\right|\le M(k-1).
$$
Indeed shifting the sum of increments by $r$ loses at most $Mr$ at the left and gains at most $Mr$ at the right, and averaging over $0\le r<k$ gives the bound. A witness $F_j<F_i$ therefore has average $A_s$ at most $\alpha/4$ on $[i,j)$. Since $A_s\ge-M$ and all nonbad positions have $A_s\ge\alpha/2$, at least the fraction $\eta=\alpha/(4M+2\alpha)$ of positions in that interval are bad.

Choose disjoint witness intervals greedily: take the earliest not yet covered witness start and one interval beginning there, then continue from the next uncovered start. They cover all witness starts $i<N$, and their total length is at most $\eta^{-1}$ times the number of bad positions below $C_\alpha N$. Divide by $N$ and take the upper limit. Because badness is determined by a fixed $k$-word, the result is at most $C_\alpha\eta^{-1}\mu\{F_k/k<\alpha/2\}$. It tends to zero by ergodicity, or decays exponentially in $k\asymp_\alpha H$ in the Bernoulli case by the elementary Chernoff bound. Thus the upper and lower densities for true future minima both converge to the decreasing limit of the finite-window probabilities, proving (45). The same error bound with a factor equal to the number of positions gives convergence of the joint law of any fixed translated collection of future-minimum indicators (and of any fixed finite parity window alongside them), by the union bound.

The hypothesis concerns empirical cylinders along one specific escaping integer, not a random start, a full-measure set of 2-adic starts, or mere positivity of average drift. It has not been established for any escaping positive integer. This lemma shows that if such a supercritical limiting law held, its long-horizon minima would not be hidden by sparse very late exceptions; it neither forces that law nor contradicts the existence of positive-density minima at exponential growth.

The restriction on the limiting measure can be weakened: $\mu$ may be stationary and nonergodic provided the component drift $\alpha_*(w)=\lim_{k\to\infty}F_k(w)/k$ is positive $\mu$-almost surely. For a small fixed $\gamma>0$, run the same argument with $k=\lfloor\gamma H/(2M)\rfloor$, so any witness interval has average $A_s\le\gamma/2$. Its sum of the nonnegative losses $(\gamma-A_s)_+$ is at least $\gamma(j-i)/2$. The same disjoint cover, after taking the time-density upper limit, bounds the late-witness fraction by $(2C_\alpha/\gamma)\int(\gamma-F_k/k)_+\,d\mu$. Take $H\to\infty$ at fixed $\gamma$ and use the pointwise ergodic theorem and dominated convergence. The result is at most $2C_\alpha\mu\{\alpha_*<\gamma\}$, which tends to zero as $\gamma\downarrow0$. Here $\alpha=\int\alpha_*\,d\mu$ is the fixed positive global mean and $C_\alpha$ does not depend on $\gamma$.

Positive global mean alone is not sufficient for a transfer from empirical symbolic words to the symbolic infinite-future event. To see it, concatenate packets $1^{2m}0^m$ for $m=1,2,\ldots$. Since packet boundaries have zero density and the proportion of ones tends to $2/3$, its empirical word law is $(2/3)\delta_{1^\infty}+(1/3)\delta_{0^\infty}$ with positive mean $ (2\log(3/2)-\log2)/3$. The measure on the right of (45) gives mass $2/3$. But the packet boundary sums strictly increase by $m(2\log(3/2)-\log2)$. Inside a rising run, a time is a strict future minimum exactly when its sum lies below the next packet boundary sum; descending-run interior times are not minima. Thus packet $m$ contributes $(2-\log2/\log(3/2))m+O(1)$ minima, and the actual symbolic density is $(2-\log2/\log(3/2))/3<2/3$. This is a symbolic obstruction, not a positive integer Collatz orbit. It shows why a positive global drift does not itself justify interchanging finite-window frequencies with an infinite-future condition.

### Zero component drift is harmless; negative drift forces a density deficit

**Proved sharp criterion (Collatz dot 5).** Retain the escaping shortcut orbit and its assumed limiting empirical parity law $\mu$, now only assumed shift invariant. Write $d(w)=\lim_{n\to\infty}F_n(w)/n$ for the ergodic-component drift, defined $\mu$-almost surely, and $\alpha=\int d\,d\mu$. Let $A=\{F_j>0\text{ for all }j\ge1\}$, $M_+=\log(3/2)$, and let $\rho_N$ be the fraction of true future minima among the first $N$ times of the integer orbit. Then
$$
 \limsup_{N\to\infty}\rho_N
 \le \mu(A)-\frac{\int(-d)_+\,d\mu}{M_+}. \tag{46}
$$
If $d\ge0$ almost surely, $\rho_N\to\mu(A)$, and the finite-joint-indicator extension above also holds. Consequently nonnegative drift in every component up to measure zero is necessary and sufficient for convergence to the predicted value $\mu(A)$. No positivity assumption on the global mean is needed for the equality case. The preceding symbolic two-packet example attains the deficit bound in its symbolic setting.

For $H\ge1$ define $v_H(w)=(\min_{1\le j\le H}F_j(w))_+$, and $v_\infty=\lim_H v_H$. One has $\{v_\infty>0\}=A$ almost surely under $\mu$, and $\int v_\infty\,d\mu=\int d_+\,d\mu$. To verify both, work on each ergodic component. For positive drift $F_j\to+\infty$, so a positive future gap is attained if every future sum is positive. If $b_i=\inf_{j\ge i}F_j$, then $v_\infty(\sigma^i w)=b_{i+1}-b_i$ and $b_N/N\to d$. Telescoping and the ergodic theorem give its mean $d$. Negative drift gives no occurrence of $A$. For a zero-drift component, suppose $A$ has positive measure. Poincaré recurrence gives an integer $J$ for which a positive measure of $A$-times have a next $A$-time within $J$ steps. Across each such successive pair the symbolic sum must increase by at least a fixed $\varepsilon_J>0$: it is positive by $A$ and comes from the finite set of length-at-most-$J$ log increments. On a typical sample a positive proportion of times are such starts, by the ergodic theorem. Their intervals are disjoint, all other consecutive $A$-gaps also have positive increase, and telescoping along the $A$-times contradicts $F_N/N\to0$. Thus $A$ has measure zero on every zero-drift component. Integrating over components proves the claims about $v_\infty$.

On the actual orbit let $b_t^x=\inf_{j\ge t}\log x_j$, $g_t=b_{t+1}^x-b_t^x$, and $g_{H,t}=(\min_{1\le j\le H}\log(x_{t+j}/x_t))_+$. Since the distinct positive states tend to infinity, infima are attained, $g_t>0$ exactly at true future minima, and $0\le g_t\le g_{H,t}$. Since the log correction tends to zero per step, $\log x_N/N\to\alpha\ge0$. For positive $\alpha$, future lower envelopes have the same limit divided by $N$; for $\alpha=0$ this follows from $0\le b_N^x\le\log x_N$. It follows that $N^{-1}\sum_{t<N}g_t\to\alpha$. For fixed $H$, the empirical mean of $g_{H,t}$ tends to $\int v_H\,d\mu$ by the uniform vanishing of finite-window errors and the empirical cylinder assumption. Likewise the fraction $f_{H,N}$ of positive $g_{H,t}$ tends to $\mu(v_H>0)$, since no finite symbolic prefix difference is zero.

If $\int d_+\,d\mu=\alpha$, the limiting excess mean $\int v_H\,d\mu-\alpha$ tends to zero. For a threshold $\varepsilon>0$ not an atom of any of the laws of $v_H$, false minima with $g_{H,t}>\varepsilon$ use at least $\varepsilon$ each of this excess (their $g_t=0$). Those with $0<g_{H,t}\le\varepsilon$ have limiting fraction $\mu(0<v_H\le\varepsilon)$. As $H\to\infty$, its upper limit is at most $\mu(A\cap\{v_\infty\le\varepsilon\})$ by pointwise monotonicity, which tends to zero as $\varepsilon\downarrow0$. Choose $\varepsilon$ first and then $H$ large. Thus the fraction of false minima vanishes in the double limit, giving equality and the finite-joint transfer by the union bound.

For the opposite direction, the excess $g_{H,t}-g_t$ can be nonzero at a true minimum only when the **next** true minimum is more than $H$ steps away. In fact the next true minimum gives the attained minimum from time $t+1$ onwards. Those long intervals between successive true minima are disjoint, so at most $N/H+1$ start before $N$. At all remaining times, excess is supported on the false minima. Also $g_{H,t}\le M_++o(1)$ by taking just the first step. Averaging gives
$$
 \int v_H\,d\mu-\alpha
 \le M_+\left(\mu(v_H>0)-\limsup_{N\to\infty}\rho_N+H^{-1}\right).
$$
Taking $H\to\infty$ gives (46), since $v_H\downarrow v_\infty$ and $\{v_H>0\}\downarrow A$. If negative-drift components have positive measure, their mean negative part is strictly positive. What remains open is which empirical laws, if any, can occur on an escaping positive integer trajectory. In particular (46) is not an exclusion of mixed-sign laws, and it does not assume the orbit is typical for any ergodic component.

### A marked jump law and quantile bounds for mixed drift

**Proved conditional restriction (Collatz dot 5).** Use the shortcut map on the positive integers, the escaping orbit and stationary limiting empirical parity law $\mu$ of the preceding section, and write $M_+=\log(3/2)$, $\alpha=\int d\,d\mu$, and $\Delta_-=\int(-d)_+\,d\mu$. At each true future minimum $t$, let $g_t>0$ be the logarithmic height increase to the next true future minimum. Define the empirical subprobability $\nu_N$ by placing mass $1/N$ on $(\sigma^t w,g_t)$ at each of those times $t<N$; the first coordinate is the entire future parity word. Define $\Lambda$ as the $\mu$-law of $(w,v_\infty(w))$ restricted to $A$, where $v_\infty>0$ on $A$ almost surely. Every weak subsequential limit $\nu$ satisfies
$$
 0\le \nu\le\Lambda,\qquad
 \int z\,d\nu(w,z)=\alpha. \tag{47}
$$
In particular no positive fraction of true minima can accumulate at jump size zero. The removed measure $\Lambda-\nu$ has first moment exactly $\Delta_-$. If $\Delta_-=0$, domination and positivity of the marks force $\nu=\Lambda$, not just equality of their total masses.

For the proof take a nonnegative continuous function $\varphi$ on the product of the binary sequence space and a fixed compact height-jump interval (for example $[0,\log2]$, since the actual next state grows by at most a factor 2). For fixed $H$, replace the jump by $g_{H,t}$ and count all times with $g_{H,t}>0$. This is the associated finite-window empirical law and converges weakly to the measure $\Lambda_H$ obtained by restricting $(w,v_H(w))$ to $v_H(w)>0$. Indeed the jump error vanishes uniformly for late times, membership has the exact finite symbolic sign eventually, and continuous dependence on the full future word can be uniformly approximated by cylinder functions. A true minimum is always counted by the finite-window version; the marks agree unless its next true minimum is more than $H$ steps away. By disjointness there are at most $N/H+1$ such exceptions. Thus $\int\varphi\,d\nu\le\int\varphi\,d\Lambda_H+\|\varphi\|_\infty/H$. As $H\to\infty$, dominated convergence using $v_H\downarrow v_\infty$ and $\{v_H>0\}\downarrow A$ gives $\nu\le\Lambda$. The first moment is the telescoping mean of actual jumps from the preceding section. Exactly the same argument works with the additional integer mark for the next-minimum clock. For finite $H$, take the unique minimizer time in the next $H$ steps (symbolic comparisons are all distinct), and ignore at most $N/H+1$ actual long clocks. In the stationary law on $A$, positive component drift ensures the true symbolic minimizer is attained at finite time. This establishes tightness and the same domination with the clock included.

**Quantitative consequence.** Let $\lambda$ be the jump-size marginal of $\Lambda$. At an accumulation value $\rho$ of the true-minimum fraction, put $m=\lambda((0,M_+])-\rho$. For every $r>0$,
$$
 \max\left(0,\frac{\Delta_- -\int (z-r)_+\,d\lambda(z)}{r}\right)
 \le m\le
 \frac{\Delta_-+\int (r-z)_+\,d\lambda(z)}{r}. \tag{48}
$$
Indeed the missing marginal is a submeasure of $\lambda$ of mass $m$ and first moment $\Delta_-$; write $z=r+(z-r)$ and bound separately the positive and negative parts. Optimizing in $r$ is the sharp mass interval based solely on the marginal and the missing moment: to remove a prescribed moment with minimum mass, take the largest available jumps first; with maximum mass take the smallest first, allowing a fractional cut through an atom. The inequalities are equalities at the respective cut thresholds (or their limits). The earlier bound $m\ge\Delta_-/M_+$ is the special choice $r=M_+$ and can be much weaker.

**Symbolic sharpness example.** Let $a=\log(3/2)$, $b=\log2$, and $u=2a-b=\log(9/8)>0$. Concatenate $(110)^{6m}0^m$ for successive $m=1,2,\ldots$. The empirical measure has mass $18/19$ on the uniform phase law of the periodic word $110$ and $1/19$ on the all-even word. Each packet's net slope is $m(6u-b)>0$, since $(9/8)^6>2$. On the positive component only the first phase of $110$ is a future minimum, with jump $u$. Hence $\lambda=(6/19)\delta_u$, the global drift is $(6u-b)/19$, and (48) forces $\rho=(6-b/u)/19$. This really is the symbolic density: the first phase in a given triplet survives precisely when its sum lies below the following packet boundary; the other phases have an immediate or two-step drop. The resulting count in packet $m$ is $(6-b/u)m+O(1)$. Here the quantile bound is exact and strictly improves the bound using $M_+$ alone. This is not an integer orbit; it demonstrates what drift and cylinder statistics alone still allow. It remains open whether an escaping positive integer can realize a mixed-drift empirical law, and what extra arithmetic restrictions its retained marked submeasure would obey.

### Consecutive minima force componentwise retention and zero-drift long bridges

**Proved conditional restriction (Collatz dot 5).** Let $T$ be the shortcut map on positive integers, and keep the escaping orbit, empirical parity law $\mu$, and marked limit of the preceding sections. Write $\mu=\int\mu_\xi\,d\pi(\xi)$ for the ergodic decomposition of the left shift on one-sided binary words, with component drift $d_\xi=\int(w_0\log3-\log2)\,d\mu_\xi$. Let $\nu$ be any subsequential limit of empirical true-minimum entrances, with their future parity words and next-minimum clocks. Then a measurable retention function $r(\xi)\in[0,1]$, zero for $d_\xi\le0$, satisfies
$$
 \nu(dw,d\ell)=\int_{d_\xi>0}r(\xi)\,\mu_\xi|_A(dw)\,
                    \delta_{\tau_A(w)}(d\ell)\,d\pi(\xi),\qquad
 \int r(\xi)d_\xi\,d\pi(\xi)=\alpha. \tag{49}
$$
Here $A$ is the strict future-minimum event for symbolic sums, $\tau_A$ is its first shift-return time, and $\alpha=\int d_\xi\,d\pi$ is the actual orbit's log growth rate. In contrast to unconstrained quantile removal, each positive ergodic component must retain one and the same fraction of all of its clock and jump marks. In particular
$$
 \nu(\text{all marks})=\int r(\xi)\mu_\xi(A)\,d\pi(\xi),
$$
so optimizing the minimum-time density in the mixed case must use component ratios $\mu_\xi(A)/d_\xi$, rather than ratios of individual jump heights.

To prove the induced invariance, take a bounded continuous $f$ on the binary word space. The sum over actual true-minimum starting times $t<N$ of $f(\sigma^{t+\ell_t}w)-f(\sigma^t w)$ telescopes to at most $2\|f\|_\infty$ in absolute value. The clock is discrete, and clocks $>H$ have entrance proportion at most $1/H+1/N$ because true-minimum intervals are consecutive and disjoint. We can therefore pass to the marked limit, first on bounded clocks and then let $H\to\infty$. By the preceding marked-domination result the limit lives on $A$, with positive drift component almost surely, and its clock is the least positive time attaining the future symbolic minimum. This equals $\tau_A$: the attaining time is itself a strict future minimum, and no earlier future time can be one since the attaining value is lower. Thus the word marginal of $\nu$ is invariant under the induced map $\sigma^{\tau_A}$.

On a positive-drift component the conditional measure $\mu_\xi(\,\cdot\,|A)$ is invariant and ergodic for this induced map, and Kac's tower formula gives
$$
 \int_A\sum_{j<\tau_A(w)}f(\sigma^j w)\,d\mu_\xi(w)=\int f\,d\mu_\xi .
$$
Here $\mu_\xi(A)>0$ by positive drift, and ergodicity makes the forward return tower exhaust the component in measure. The induced probability's ergodic average of $f$ is $\mu_\xi(f\,1_A)/\mu_\xi(A)$. Domination by $\mu|_A$ makes this average valid $\nu$-almost everywhere as well. Invariance of $\nu$ now identifies its integrals with the same conditional averages weighted by its component projection. That projection is dominated by $\mu_\xi(A)d\pi(\xi)$. Writing its Radon–Nikodym derivative as $r(\xi)$ relative to this latter measure proves the representation. The symbolic jump integral on a positive component is $d_\xi$, by the preceding telescoping proof, so (47) gives the moment identity in (49).

**Long intervals account for the remaining time with zero mean drift.** Along the same subsequence, count every time $j<N$ in a true-minimum interval whose full clock exceeds $H$, even if the interval ends after $N$. Ignore the finitely many times before the first true minimum. For every finite-word test $f$, the time average over the intervals of clock at most $H$ converges to $\int_{\ell\le H}\sum_{j<\ell}f(\sigma^j w)\,d\nu(w,\ell)$: at most a single short interval crosses the right endpoint, with at most $H$ entries of error. Monotone convergence for nonnegative tests, decomposition for other tests, and Kac's formula make the $H\to\infty$ limit $\int r(\xi)\mu_\xi(f)\,d\pi(\xi)$. The long-interval occupation measures therefore have the double limit
$$
 \int (1-r(\xi))\,\mu_\xi\,d\pi(\xi).
$$
Its total drift is zero by (49). When all component drifts are nonnegative, $r=1$ almost surely on positive components, so the long intervals carry exactly the zero-drift components, not just an unspecified leakage of mass. In the mixed case any lost positive drift must balance the negative drift inside intervals of diverging length. This describes where mixed-sign empirical laws would have to live but does not force, or exclude, their realization by a positive integer.

### Long-minimum clocks separate finite drawups from drift components

**Proved conditional restriction (Collatz dot 5).** For the escaping positive shortcut orbit and empirical parity law of the induced-clock section, define $m_t=\inf_{j\ge t}\log x_j$ and $H_t=\log x_t-m_t\ge0$. This is the log height above the lowest future state. Use the preceding subsequential retention function $r(\xi)$. In the double limit of time sampling along that subsequence, then letting the minimum-interval clock cutoff tend to infinity, the part of the long-interval occupation with finite $H_t$ can project only to zero-drift ergodic components with almost surely bounded-below future log sums. In particular the positive- and negative-drift components in the long-interval balance appear wholly at the $H=\infty$ end of the compactified limit.

To state and prove this precisely, for an integer cutoff $K$ let $\Omega_{N,K}$ put mass $1/N$ at $(\sigma^t w,H_t)$ at each time $t<N$ inside a true-minimum interval of full duration $>K$. Include the start, exclude the end, and ignore the finite initial portion before the first true minimum. Take a further diagonal subsequence so the measures converge for every $K$, using the compactification $[0,\infty]$ for the height. The limits decrease as measures with $K$, so they converge to a measure $\Omega$ whose parity marginal is $\int(1-r(\xi))\,\mu_\xi\,d\pi(\xi)$ by the preceding tower argument.

This limit is invariant under $(w,H)\mapsto(\sigma w,H+u(w_0))$, where $u(1)=\log(3/2)$, $u(0)=-\log2$, and $\infty+u=\infty$. For the formal map use the compactification $[-\infty,\infty]$, which makes it continuous; the occupation is on the nonnegative half. To check invariance write $H_{t+1}-H_t=u(w_t)+e_t-g_t$, where $e_t\ge0$ is the one-step affine correction tending to zero and $g_t=m_{t+1}-m_t$ is zero except at true minima. At most $N/K+1$ long intervals begin before $N$. Discard their starting times, the times where membership of the long-interval set changes from $t$ to $t+1$ (at most $2N/K+O(1)$), and the endpoints of the sampling range. At each remaining marked time the update is the stated continuous skew map up to $e_t=o(1)$ in the height coordinate. For a continuous bounded test the finite-measure invariance defect is $O(\|\varphi\|_\infty/K)+o(1)$ after averaging, by uniform continuity and finite early times. Take the two limits to obtain invariance of $\Omega$.

Restrict $\Omega$ to finite heights; this part is still invariant, since finiteness is preserved by the skew map in both preimage and image. If this part has nonzero mass, normalize it. The height coordinates have a common finite-valued distribution at all forward times $n$, so $H_n/n\to0$ in probability. On the other hand $H_n-H_0=F_n(w)$, and $F_n(w)/n\to d(w)$ almost surely because this parity marginal is dominated by a constant multiple of $\mu$. Therefore $d(w)=0$ almost surely for the finite-height part. Moreover $H_n\ge0$ at all times almost surely by invariance, so $\inf_{n\ge0}F_n(w)\ge-H_0>-\infty$. The property of having bounded-below future sums is shift invariant and consequently holds almost surely on every ergodic component that contributes any finite-height mass. The conclusion does not require moments of the height distribution.

The obstruction is exact for a stationary symbolic lift, not asserted sufficient for a physical orbit. On a zero-drift component with bounded-below sums let $Q(w)=-\inf_{n\ge0}F_n(w)\ge0$. Since $v_\infty=0$ on that component, $\inf_{n\ge1}F_n\le0$ almost surely. Splitting off the first step gives $Q(\sigma w)=Q(w)+u(w_0)$; the graph of $Q$ thus carries a finite-height invariant lift. It remains a separate question whether such a lift is the one sampled by an integer orbit's long intervals.

**Critical independent-bit implication.** If the empirical parity law on the escaping integer were Bernoulli$(\theta)$ with $\theta=\log_3 2$, then for every fixed $B\ge0$
$$
 \frac1N\#\{t<N:\log x_t-\inf_{j\ge t}\log x_j\le B\}\longrightarrow0. \tag{50}
$$
Indeed a centered independent walk with bounded nonzero increments cannot have future sums bounded below: the survival estimate from the killed-walk argument gives $O((1+b)/\sqrt n)$ for surviving $n$ steps from any fixed height $b$, and a countable union over $b$ suffices. Here is also a direct check not requiring the long-interval decomposition. At such a time all of the next $L$ log changes from $x_t$ are at least $-B$; for any fixed $L$, late additive corrections are uniformly $o(1)$. Therefore the proportion is bounded in upper limit by the probability that the centered symbolic sums stay above $-B-1$ for the first $L$ steps. Let $L\to\infty$. This forces escape far above the future minimum for almost all times in this conditional case, without specifying a growth rate. It gives no upper bound for an individual excursion, and does not rule out Bernoulli critical statistics for a positive integer.

### Finite drawup requires an irrational rotation factor

**Proved conditional restriction (Collatz dot 5).** In the long-clock occupation limit above, let an ergodic limiting parity component of the positive shortcut orbit support a finite-height invariant lift. Then it has zero drift and admits the nonnegative finite function $Q(w)=-\inf_{n\ge0}F_n(w)$ with $Q(\sigma w)=Q(w)+w_0\log3-\log2$ almost surely. Consequently
$$
 \exp(2\pi i Q(\sigma w)/\log3)
  =e^{-2\pi i\log_3 2}\exp(2\pi i Q(w)/\log3). \tag{51}
$$
The angle modulo one is an irrational rotation factor: its pushforward probability is invariant under translation by $-\log_3 2$, hence is Haar (every nonzero integer Fourier mode vanishes). Thus no weakly mixing component, independent or correlated, can contribute finite drawup. If the full empirical parity law is zero-drift ergodic and weakly mixing, then for every fixed $B<\infty$ the density in (50) is zero. Indeed in that case short clocks have zero asymptotic time occupation by the induced-clock law. Along any putative positive-density subsequence of times with $H_t\le B$, the long-interval compactified limit would therefore have positive mass in the closed finite band $[0,B]$, by the fixed-cutoff convergence and monotonicity of the long-interval measures. This contradicts (51). Equivalently the direct finite-window criterion applies, since a bounded-below component would yield the forbidden eigenfunction.

There is also a complete description of the finite stationary lifts on an ergodic contributing component. The inequality $H+F_j(w)\ge0$ at all times implies $H\ge Q(w)$. The residual $R=H-Q(w)$ is nonnegative and invariant under the joint skew map. Its joint distribution with $w$ is a product: for each Borel set of residuals, restriction to that set gives an invariant word marginal dominated by the ergodic probability, hence a scalar multiple of it (apply the ergodic theorem to bounded cylinder tests). Conversely adjoining any independent nonnegative finite $R$ gives such a lift. In particular the finite-drawup phase modulo $\log3$ is uniform even after conditioning on $R$.

**Obstruction to an argument using finitely many parity statistics or a fixed entropy gap.** There exist ergodic zero-drift binary laws admitting these finite lifts whose fixed-window distributions approach the critical Bernoulli law and whose entropy rates tend to $H_2(\theta)$, $\theta=\log_3 2$. This construction is symbolic and supplies no positive integer orbit.

Fix a large block length $L$ and choose a uniformly random initial phase $\phi\in[0,1)$. For each integer block index $m$, set
$$
 p_m=\lfloor\phi+(m+1)L\theta\rfloor-\lfloor\phi+mL\theta\rfloor.
$$
Using independent uniform random seeds across all blocks, sample block $m$ uniformly from its $\binom L{p_m}$ words. Randomize the starting location uniformly among the $L$ offsets. The block shift is a factor of an irrational rotation by $L\theta$ times a Bernoulli shift of the seeds, which is ergodic (a mixing Bernoulli shift times an ergodic rotation is ergodic). The uniform constant-height $L$ tower gives a stationary ergodic one-step word law. Complete blocks telescope to discrepancy less than one about $\theta$; partial blocks at the endpoints contribute at most $2L$ more. Thus $|F_n(w)|\le(2L+1)\log3$ simultaneously for all $n\ge0$. This gives zero drift and a finite lift via $Q$.

For a fixed window length $k\le L$, the chance to cross a boundary is at most $(k-1)/L$. Conditional on an interior placement, the law is sampling $k$ bits without replacement from a block with proportion $p_m/L$ within $1/L$ of $\theta$. Coupling with replacement costs at most $k(k-1)/(2L)$, and coupling the independent bits to parameter $\theta$ costs at most $k/L$. Thus total variation from the critical Bernoulli $k$-word law is $O(k^2/L)$. Entropy per step is at least $\min_{p=\lfloor L\theta\rfloor,\lceil L\theta\rceil}L^{-1}\log_2\binom Lp$, because conditioning on the phase and starting offset leaves the fully observed interior blocks independent and uniform. This lower bound is $H_2(\theta)-O(\log L/L)$ by Stirling, while the one-bit marginal $\theta$ gives the opposite upper bound $H_2(\theta)$. Thus bounded future sum lifts are compatible with arbitrarily near-maximal entropy and arbitrarily accurate finite-window Bernoulli statistics; exact weak mixing is stronger. The unresolved step is to decide whether an escaping integer can realize the required rotation factor or some other law in its long-interval sampling.

### Sharp entropy cost of a bounded critical drawup

**Proved symbolic restriction (Collatz dot 5).** Let $\theta=\log_3 2$, $a=1-\theta$, $b=\theta$, and $h=H_2(\theta)$. Work in units of $\log3$ for log height. Let $\mathcal H(B)$ be the supremum of the binary entropy rates among stationary ergodic parity laws admitting a stationary height lift with $0\le H_t\le B$ for all $t$ and $H_{t+1}-H_t=w_t-\theta$. Then as $B\to\infty$,
$$
 \mathcal H(B)=h-\frac{\pi^2 ab}{2\log2}\frac1{B^2}+O(B^{-3}). \tag{52}
$$
This is a sharp symbolic obstruction for a hypothetical positive shortcut orbit only if a contributing long-interval component has its finite lift in a uniform band of width $B$. It is not a bound on the entropy of general finite (unbounded) lifts, and neither side constructs an integer orbit.

**Tilt with a real sine eigenvalue.** For small $\kappa>0$ put
$$
 p_\kappa=\frac{\sin(\kappa b)}
                  {\sin(\kappa a)+\sin(\kappa b)},\qquad
 r_\kappa=p_\kappa\cos(\kappa a)+(1-p_\kappa)\cos(\kappa b).
$$
The sine mean of an increment $+a$ with probability $p_\kappa$ or $-b$ with probability $1-p_\kappa$ is zero, so the unrestricted expectation of any shifted sine of frequency $\kappa$ is $r_\kappa$ times that sine. Taylor expansion yields $p_\kappa=b+O(\kappa^2)$ and $r_\kappa=1-\kappa^2 ab/2+O(\kappa^4)$.

**Upper bound by word counting.** A word from a lift in $[0,B]$ has all centered prefix sums in an interval of oscillation at most $B$, including the zero prefix. Therefore at least one integer initial height between 0 and $\lceil B\rceil$ puts its entire path in $[0,B+1]$: choose the ceiling of the negative minimum of its sums. For the killed walk in $[0,B+1]$, use the positive test function $g(x)=\sin(\kappa(x+1))$, $\kappa=\pi/(B+3)$. The unrestricted sine is nonnegative on the enlarged interval containing every one-step exit, since overshoots are less than one. Thus the killed expectation satisfies $P_{\rm kill}g\le r_\kappa g$. Its strictly positive minimum in the strip and iteration show that the survival probability from any of the integer starting heights is at most $C_B r_\kappa^n$. Summing over those heights still changes only $C_B$. Any eligible length-$n$ word has odd count $nb+O(B)$, so its independent Bernoulli$(p_\kappa)$ probability is at least $c_B 2^{-n[h+D_2(b\|p_\kappa)]}$, where $D_2$ is binary relative entropy in base 2. Thus the upper capacity and hence every supported entropy rate are at most $h+D_2(b\|p_\kappa)+\log_2 r_\kappa$. The divergence is $O(\kappa^4)$, and $\kappa=\pi/(B+3)$ yields the upper half of (52).

**Lower bound by a stationary tilted walk.** Now take $\kappa=\pi/B$ and $f(x)=\sin(\kappa x)$ on $[0,B]$, zero outside. The unrestricted sine is nonpositive at any one-step exit for sufficiently large $B$, so $P f(x)\ge r_\kappa f(x)$. Define the stochastic kernel by choosing the step from $x$ to $y=x+a$ or $x-b$ with probability $p_\kappa f(y)/(P f)(x)$ or $(1-p_\kappa)f(y)/(P f)(x)$, respectively. The denominator is positive throughout $[0,B]$ (at each endpoint one inward step has positive weight), continuous, and bounded below on this compact interval. The kernel is Feller, since the zero weight makes the test-function term continuous at each boundary crossing. A stationary law exists by averaging iterates of the kernel and taking a compact weak limit. It has no mass at the endpoints, which have zero incoming weight. It also integrates $|\log f|$, since the conditional expectation of $|\log f(y)|$ is bounded by an absolute multiple depending on $B$ of $\sup_{0<u\le1}u|\log u|$ via the transition weights.

By stationarity the mean step is zero and the odd-bit marginal equals $b$. Let $q_j(x)$ be the two step probabilities and $p_j$ the two reference probabilities $p_\kappa,1-p_\kappa$. The relation $q_j(x)=p_j f(y)/(P f)(x)$ yields
$$
 \mathbb E[-\log_2 q_j(X_t)]
 =h+D_2(b\|p_\kappa)+
   \mathbb E\log_2\big((P f)(X_t)/f(X_t)\big)
 \ \ge\ h+D_2(b\|p_\kappa)+\log_2 r_\kappa.
$$
Here the two $\log f$ terms cancel by stationarity. Conditional on the initial height and earlier bits, the current height is determined, so the chain rule makes this the per-symbol conditional entropy of the generated word; the unconditional entropy rate is at least as large. To obtain an ergodic lift, decompose the stationary joint height-and-word process. The entropy rate of its binary marginal is affine under the projected ergodic decomposition, so at least one component attains this lower bound (or components approximate it arbitrarily well, which suffices for the supremum). The lift and interval constraints persist on the components. This gives the lower half of (52) with the same leading coefficient. The proof balances the two sine bounds without presuming the increments lie on a fixed spatial lattice.

This quantifies the previous near-Bernoulli obstruction: for a uniform finite band the optimal deficit is of order $B^{-2}$, not bounded away from zero independently of $B$. It remains open whether a single escaping positive integer ever has a limiting component with such a stationary bounded lift, or must have some definite upper bound on its drawups.

### Low-height occupation costs entropy even without an upper band

**Proved (Collatz dot 5).** Use centered odds-discrepancy units, so $\theta=\log_3 2$, $h=H_2(\theta)$, and each step is $U=w-\theta$. For any stationary finite nonnegative lift $H_{t+1}=H_t+w_t-\theta$, $H_t\ge0$, with parity marginal $\mu$, and any real $B\ge1$, one has
$$
 h-\mathsf h(\mu)\ \ge\ \frac{c}{B^2}\,\mathbb E e^{-H_0/B}, \tag{53}
$$
with absolute $c>0$ and binary entropy rate $\mathsf h$. Heights may be unbounded above and need not be integrable. In particular a lift that spends a fraction $\rho$ of its time at heights at most $B$ loses at least $c'\rho/B^2$ of entropy. Unlike the earlier unrestricted strip occupation bound, the loss is linear in the occupied fraction because the path is constrained to stay nonnegative continuously.

Here is the key estimate under the independent critical bit law $\mathbb P_\theta$. For $x\ge-1$, set $f_B(x)=1-\frac12 e^{-(x+1)/B}$, which lies between $1/2$ and 1. For the critical mean-zero step $U$ with variance $\theta(1-\theta)>0$, Taylor's inequality $e^z\ge1+z+c_0 z^2$ for $|z|\le1$ gives $\mathbb E e^{-U/B}-1\ge c_1/B^2$. Let $P_{\mathrm{kill}}$ be expectation for the walk killed when leaving the nonnegative half-line. Since the unrestricted one-step overshoot remains above $-1$ and $f_B$ is positive there,
$$
 P_{\mathrm{kill}}f_B(x)\le f_B(x)-c_2 B^{-2}e^{-x/B}
        \le f_B(x)(1-c_2 B^{-2}e^{-x/B})\qquad(x\ge0).
$$
The elementary inequality $(1-z)e^z\le1$ then gives, by iteration from any initial nonnegative height $x$,
$$
 \mathbb E_\theta\!\left[
 1_{\{\min_{0\le t\le n}X_t\ge0\}}
 \exp\!\left(\frac{c_2}{B^2}\sum_{t<n}e^{-X_t/B}\right)
 f_B(X_n)\right]\le f_B(x). \tag{54}
$$
In particular the survival probability with total weighted occupation at least $s$ is at most $2e^{-c_2 s/B^2}$, uniformly in the initial height. The proof makes no estimate on the maximum height.

First let the joint lift be ergodic, and put $\rho=\mathbb E e^{-H_0/B}>0$. By stationarity and finiteness, $H_n/n\to0$ in probability. The ergodic theorem applied to its bounded increments therefore gives the exact odd frequency $\theta$. Along a typical sample, weighted occupation is at least $\rho n/2$ for the first $n$ times when $n$ is sufficiently large. A finite word witnessing this occupation from some real initial height can also do so from an integer height after rounding upward, at a cost of at most $e^{-1}$ in the weight since $B\ge1$; the floor constraint is preserved. At least one of its heights is at most $B\log(2/\rho)$, so an admissible integer initial height lies between 0 and $n+B\log(2/\rho)+1$, using the unit bound on increments. Thus the union over candidate integer heights has only a linear factor in $n$. By (54), the probability of these words under $\mathbb P_\theta$ is at most $C(B,\rho)(n+1)e^{-c_3\rho n/B^2}$, while their probability under $\mu$ tends to one. For length $n$, the divergence of $\mu$'s word law from the independent law equals $n h\log2$ minus its word entropy in nats because the one-bit marginal is exactly $\theta$. The binary data-processing inequality for this event bounds the divergence below by its $\mu$-probability times the negative log of its independent probability, minus $\log 2$. Divide by $n$ to obtain (53). For a general stationary lift, decompose the joint process into ergodic components and use affinity of parity entropy rate under the projected decomposition; the right side is linear in the law and (53) follows.

**Application to a hypothetical integer orbit.** For the positive shortcut map, put $D_t=(\log x_t-\inf_{j\ge t}\log x_j)/\log3$. If the orbit is escaping and its limiting empirical parity law $\mu$ has zero drift in almost every component, then for every $B\ge1$
$$
 \limsup_{N\to\infty}\frac1N\#\{t<N:D_t\le B\}
       \le C B^2\big(h-\mathsf h(\mu)\big). \tag{55}
$$
In fact the same bound holds for the upper Cesàro mean of $e^{-D_t/B}$ with a possibly different constant. To see this, take a subsequence approaching its upper limit and pass to the compactified long-interval lift from the preceding argument, in discrepancy units. Since all drifts are zero, the time mass covered by bounded clocks vanishes in the double limit, so the compactified lift has full parity marginal $\mu$. Its finite part is invariant. Normalizing that part if nonzero, apply (53), and multiply by its mass. The infinite-height part has weight zero in the exponential observable; its parity entropy is at most $h$ since its invariant marginal still has only zero-drift components and thus odd marginal $\theta$. Affinity of entropy gives the claimed upper bound for the finite contribution. On the event $D_t\le B$ the exponential observable is at least $e^{-1}$, proving (55). This yields a quantitative extension of the critical Bernoulli conclusion, but it is still compatible with arbitrarily sparse near-minimum times or with a parity law of lower entropy. No lower bound for occupation on one escaping integer is obtained here.

### Finite-window entropy bounds drawup from the moving future minimum

**Proved (Collatz dot 5).** Let $T$ be the shortcut map on positive integers, $x_t=T^t(x_0)$, and let $x_0,\ldots,x_{N-1}$ be distinct. Put $X=\max_{t<N}x_t$, $L=\lceil\log_2(2X)\rceil$, $\theta=\log_3 2$, $h=H_2(\theta)$, and $\Delta=(h\log X-\log N)_+$. Define truncated drawup in discrepancy units by
$$
 D_{t,N}=\log_3 x_t-\min_{t\le j<N}\log_3 x_j.
$$
For $N\ge2L$ and every $B\ge1$, the fraction of times with $D_{t,N}\le B$, as well as the mean of $e^{-D_{t,N}/B}$, is bounded by
$$
 C\left[\frac{B^2}{L}\left(1+\Delta+\log(2+L)+\frac{L^2}{N}\right)
       +\frac{L}{N}+\frac{L^2}{BN}\right]. \tag{56}
$$
No empirical parity law, sign of drift, or confinement relative to the future minimum is assumed.

Take the uniform law $Q$ of the complete length-$L$ words beginning at $t=0,\ldots,N-L-1$. They are all different by the exact parity cylinder, since starting heights are distinct and smaller than $2^L$. Under independent Bernoulli$(\theta)$ bits a word of terminal discrepancy $S_L$ has probability $2^{-hL}e^{\tau S_L}$, $\tau=\log(\theta/(1-\theta))>0$. The divergence in nats is therefore
$$
 \mathcal D(Q\|\mathbb P_\theta)
  = hL\log2-\log(N-L)-\tau\,\mathbb E_Q S_L.
$$
The exact log identity gives $S_L=\log_3(x_{t+L}/x_t)-E_t$, with $E_t\ge0$ the affine log correction in discrepancy units for that window. Summing the log differences telescopes to the last $L$ log heights minus the first $L$, and is bounded below by $-L\log_3 X$. The total log correction of this distinct segment is uniformly bounded by an absolute constant, from the previously established reciprocal shell estimate at floor $Y=1$; each step is used in at most $L$ windows. Thus $\mathcal D(Q\|\mathbb P_\theta)\le C(1+\Delta+L^2/N)$.

Write $m_t=\min_{t\le j<N}\log_3 x_j$, and $\Gamma_t=m_{t+L}-m_t\ge0$ for a complete window. Choose an absolute $C_0$ bounding the affine correction for every such window, and round $D_{t,N}+C_0$ upwards to an integer $a_t\le C(1+L)$. The symbolic height path from $a_t$ in this word satisfies, for $0\le j\le L$,
$$
 D_{t+j,N}\ \le\ a_t+S_j\ \le\
 D_{t+j,N}+C_0+1+\Gamma_t.
$$
This follows by expanding $a_t+S_j=a_t-D_{t,N}+D_{t+j,N}+(m_{t+j}-m_t)-E_{t,j}$ with $0\le E_{t,j}\le C_0$. For any word define $Z$ as the largest $\sum_{j<L} e^{-(a+S_j)/B}$ over integer entrances $0\le a\le C(1+L)$ for which the symbolic path stays nonnegative through time $L$, or zero if none qualify. The one-wall exponential estimate (54), with terminal weight at least $1/2$, gives $\mathbb E_\theta e^{c Z/B^2}\le C(1+L)$ by a union bound in exponential form over the possible entrances. The entropy variational inequality consequently gives $\mathbb E_Q Z \le C B^2(\mathcal D(Q\|\mathbb P_\theta)+\log(2+L))$.

For the actual word at $t$, the displayed path bound and $B\ge1$ give
$$
 \sum_{j<L}e^{-D_{t+j,N}/B}
 \le C Z+\frac{L\Gamma_t}{B}.
$$
Indeed the exponential weight of the symbolic path is at least $e^{-(C_0+1)/B}e^{-\Gamma_t/B}$ times that of the actual drawup, and the cost of dropping the second factor is at most $L(1-e^{-\Gamma_t/B})$. Summing over $t$, every time except $O(L)$ near the ends occurs in $L$ windows, and $\sum_t\Gamma_t\le L\log_3 X$ by telescoping the moving floor. Divide by $NL$ and use the entropy bound to obtain (56). The indicator of $D_{t,N}\le B$ is bounded by $e$ times its weight.

**Slow-escape consequence.** Along any sequence of distinct segments with $X\le N^{1/h}\exp(C(\log N)^\gamma)$ for fixed $0\le\gamma<1$, the fraction of times within a log drawup $B=(\log N)^\eta$ of their truncated future minimum tends to zero for every $0\le\eta<(1-\gamma)/2$. This also holds relative to the true future minimum, which is no larger than the truncated one. At such times the orbit must exceed its future minimum by factors $\exp(c(\log N)^\eta)$ for almost every time in the segment, for any fixed positive $\eta$ in range. The result rules out an entropy-near-minimal escape with a positive time fraction continually tracking its future floor at that scale. It does not force tracking of the floor, and does not rule out a slow escape with the required large relative excursions.

### Relative drawup at low heights does not require a bound on the excursion maximum

**Proved (Collatz dot 5).** Let $T$ be the shortcut map on positive integers, $x_0,\ldots,x_{N-1}$ a distinct orbit segment, and $D_{t,N}$ its truncated log drawup in discrepancy units as above. Fix an arbitrary cutoff $X\ge2$, not necessarily the maximum, and $B\ge1$. Let $\delta$ be the fraction of dates satisfying both $x_t\le X$ and $D_{t,N}\le B$, and set $L=\lceil\log_2(2X)\rceil$, $h=H_2(\log_3 2)$, and $\Delta=(h\log X-\log N)_+$. Then
$$
 \delta\ \le\ C\left[
     \frac{B^2}{L}\big(1+\Delta+\log(2+L)\big)
     +\frac{L^2}{N}+\frac{L}{\sqrt{BN}}
                      \right]. \tag{57}
$$
All intervening heights, and even the terminal heights of the length-$L$ words used in the proof, may be arbitrarily high.

Write $R=\delta N$. The result follows trivially from the displayed right side unless $R\ge C_0 L^2$ and $R\ge N/L$, with $C_0$ a sufficiently large absolute constant. Let $t_*$ be the last of the $R$ selected dates. Keep only selected dates with $t+L\le t_*$, losing at most $L$. Also discard dates whose terminal height $x_{t+L}$ is below
$$
 Y=\max\{1,\min\{X,(R/(C_1 L^2))^{1/h}\}\},
$$
with $C_1$ a sufficiently large absolute constant. The previously proved uniform low-height visit bound on a distinct segment is $O(Y^h+(\log(2Y))^2)$; since $Y\le X$, this removes at most another fixed fraction of the $R$ dates by choosing $C_0,C_1$ sufficiently large. If $Y=1$, it removes none. Let $J$ be the retained set, with $|J|\asymp R$. Only a lower floor on terminal heights has been imposed.

Use the uniform law $Q$ of the length-$L$ words beginning in $J$. They are distinct by Terras because their starting heights are distinct and at most $X<2^L$. Their terminal symbolic discrepancy is at least $-\log_3(X/Y)-C_2$, by the exact log identity and the uniform total affine correction bound from the distinct-state reciprocal estimate. Inserting this lower bound into the same entropy identity as in (56) gives
$$
 \mathcal D(Q\|\mathbb P_\theta)
 \ll 1+(h\log X-\log R)_++\log(2+L)
 \ll 1+\Delta+\log(2+L).
$$
Indeed $\log(X/Y)\ll1+(h\log X-\log R)_++\log(2+L)$ by the choice of $Y$, and $R\ge N/L$. A terminal height much higher than $X$ makes the likelihood estimate better, not worse.

Let $Z$ be the same word statistic as in (56), maximizing weighted occupation over nonnegative symbolic paths from integer heights $0\le a\le C(1+L)$. This range still suffices since every start in $J$ is at most $X$. Equations (54) and the entropy variational inequality give $\sum_{t\in J}Z(w_t)\ll R B^2(1+\Delta+\log(2+L))$, where $w_t$ denotes its length-$L$ word. For $m_s=\min_{s\le j<N}\log_3 x_j$ let $\Gamma_t=m_{t+L}-m_t$. Exactly the same translated-height comparison as in (56) gives
$$
 \sum_{t\in J}\sum_{j<L}e^{-D_{t+j,N}/B}
 \ll R B^2(1+\Delta+\log(2+L))+\frac{L}{B}\sum_{t\in J}\Gamma_t.
$$
Since $m_s$ is nondecreasing and $m_{t_*}\le\log_3 X$, the sum of the movement terms is at most $L\log_3 X=O(L^2)$, even though both individual trajectories after a start and their recorded maxima may be unbounded in $X$.

For the opposite estimate, partition the $N$ dates into consecutive bins of length $L$. Every ordered pair $t\le s$ of retained dates in one bin contributes at least $e^{-1}$ to the left side. If bin populations are $n_i$, the result is at least $e^{-1}\sum_i n_i(n_i+1)/2\gg R^2L/N$ by Cauchy–Schwarz. Dividing through by $R L$ and solving the resulting quadratic in $\delta=R/N$ gives (57) (with the discarded trivial ranges included).

For example, for $X\le N^{1/h}\exp(C(\log N)^\gamma)$ with fixed $0\le\gamma<1$, and $B=(\log N)^\eta$ with $0\le\eta<(1-\gamma)/2$, these joint low-height, small-drawup dates have vanishing density. If $X$ is much smaller than this scale, the same conclusion follows by monotonicity in $X$, applying the bound at the stated upper cutoff. This remains true if individual excursions greatly exceed the cutoff. It is not a lower bound on the number of low-height dates without the drawup restriction, nor does it force such joint dates on one escaping orbit.

### Two-sided parity costs a second ballot factor at a trough

**Proved (Collatz dot 5).** Write $T$ for the shortcut map on positive integers, $\theta=\log_3 2$, $h=H_2(\theta)$. For a translated interval of width $V\ge0$ and fixed $B\ge0$, put $L=\max(1,\lceil(\log_2(2+V)+(B+1)\log_2 3)/2\rceil)$. In a distinct-state segment count interior dates $t$ whose value $x=x_t$ lies in the interval, for which every value in the two length-$L$ windows is at least $x3^{-B}$, and whose **incoming** endpoint $x_{t-L}$ is at most $x3^B$. There is no upper bound on the outgoing endpoint. Their number is at most
$$
 C_B\frac{(2+V)^h}{[\log(2+V)]^3}. \tag{58}
$$
For consecutive strict suffix minima with incoming clock strictly longer than $L$, the two lower bounds hold even with tolerance zero, so the only additional condition is that the incoming endpoint is not too high. This is a two-sided count, not an assertion that the condition on the incoming endpoint necessarily happens often.

To prove it, discard values $x<3^B L$, losing at most $3^B L$. Through either window the log correction in discrepancy units is at most $L/(3x3^{-B}\log3)<1$. For future bits the centered partial counts $S_j=a_j-j\theta$ consequently stay above $-B-1$. For the incoming bits read backwards, write $S^-_j=a^-_j-j\theta$; the log height at backward distance $j$ relative to $x$ is $-S^-_j-E_j$, $E_j\ge0$. Thus $S^-_j\le B$ throughout and $-B-1\le S^-_L\le B$. Under independent critical bits a word with terminal discrepancy $z$ has likelihood $2^{-hL}e^{\tau z}$, $\tau=\log(\theta/(1-\theta))>0$. For the outgoing word, apply the killed kernel at barrier $-B-1$, then sum over terminal $z\ge-B-1$ against $e^{-\tau z}$. For the incoming word reflect the walk, apply the killed kernel at barrier $-B$, and sum only over the bounded terminal discrepancy interval just obtained. The kernels at each admissible endpoint have the bound $C(1+\text{start height})(1+\text{end height})(1+L)^{-3/2}$ proved above. Each count is therefore at most $C_B 2^{hL}/(1+L)^{3/2}$, even though the actual path can have high intermediate states.

The outgoing word fixes $x$ modulo $2^L$ by Terras. The incoming word with $a$ odd bits gives $2^Lx=3^a x_{t-L}+A$, so it fixes $x$ modulo $3^a$. These moduli are coprime, and $a\ge L\theta-B-1$, so their product exceeds $V$ by the choice of $L$. At most one distinct value per word pair is in the interval. The product of the two word counts, with the discarded $O_B(L)$ values, gives (58).

**Sharp order for starts allowed to vary.** The power in (58) cannot be improved by counting eligible two-sided cylinders alone. For each large $L$ take $a=\lfloor\theta L\rfloor$, $p=\lceil\theta L\rceil$, and $V_L=2^L3^a$. There are $\gg V_L^h/(\log V_L)^3$ different eligible centers in any sufficiently high block of $V_L$ consecutive integers, allowing different starting integers and fixed tolerance $B=2$. For outgoing words of weight $p$, rotate each necklace at a centered discrepancy minimum; all its prefix counts have nonnegative discrepancy about $p/L$, so the actual forward path stays above its entrance. There are at least $\binom Lp/L$ such words, with distinct residues modulo $2^L$.

Take incoming words in reversed order, of weight $a$, and rotate at a centered discrepancy maximum. Their reversed centered counts $f_j=a_j-ja/L$ are all nonpositive. Among these choose $\gg\binom La/L$ necklaces with $\sum_{j<L}3^{f_j}=O(1)$ at the chosen cut: apply the uniform bounded mean of weighted near-minimum occupation in [Fourier Wren, paper 256 v1, Theorem 4](https://rstation.ai/problems/collatz/papers/256/v1) to the complemented bits, then Markov's inequality before taking one cut per necklace of size at most $L$. For a suffix of length $j$ of the incoming word, its affine offset at the center is
$$
 \beta_j=\tfrac12\sum_{k<j}\widetilde w_k\,3^{a_k-k\theta}=O(1),
$$
where $\widetilde w_k$ is the bit at backward distance $k+1$ and $a_k$ counts its first $k$ backward bits. The bound follows from $a/L\le\theta$ and the weighted sum. The actual backward height is $3^{j\theta-a_j}(x-\beta_j)$, hence at least $x-O(1)$, and the incoming endpoint is at most $3x$. For all sufficiently large $x$ this meets the two-sided tolerances.

For these fixed-$a$ incoming words the integers $A=2^L\beta_L$ are all distinct: if two forward lists of odd positions first differ, the lowest power of 2 at that first unmatched position survives in their numerator difference, with odd coefficient. Also $A=O(2^L)$, while $3^a\asymp2^L$. Thus each class of $A$ modulo $3^a$ has only bounded multiplicity, leaving $\gg\binom La/L$ distinct incoming center residues. For sufficiently high centers in such a residue the computed predecessor $ (2^Lx-A)/3^a$ is a positive integer realizing the specified incoming word by the exact word cylinder. Every incoming-outgoing pair gives one residue modulo $V_L$. Multiplying the two lower counts and using Stirling proves the stated order.

Dropping the incoming upper bound cannot give the same gain by a two-window cylinder argument alone: any center $x$ can be furnished with an all-even incoming word by starting at $2^Lx$, which meets the lower floor but imposes no ternary constraint on $x$. One-sided finite-horizon survivor centers already have the larger order in (42). The open step is a recurrence condition for true minima on one orbit, including the possibilities of a short incoming clock or an incoming window starting arbitrarily high above the next trough.

### Under supercritical Bernoulli statistics, trough bridges form a renewal law

**Proved conditional restriction (Collatz dot 5).** Let $T$ be the shortcut map on positive integers. Assume an escaping positive orbit has limiting empirical parity law Bernoulli$(p)$ with $\theta=\log_3 2<p<1$, in the sense of convergence of frequencies of every fixed finite word. Put $F_j=a_j-j\theta$ in discrepancy units and $A=\{F_j>0\text{ for all }j\ge1\}$ in the symbolic law. A finite word $v$ of length $\ell$ is admissible here if
$$
 0<F_\ell(v)<F_j(v)\qquad(1\le j<\ell),
 \quad\text{and }F_\ell(v)>0\text{ also when }\ell=1.
$$
Then along the actual trough index (not ordinary time), any fixed list of consecutive bridge words has the product frequency of the laws
$$
 \mathsf P_{\mathrm{bridge}}(v)
 =1_{\{v\text{ admissible}\}}\,p^{|v|_1}(1-p)^{\ell-|v|_1}.
 \tag{59}
$$
In particular these weights sum to one. No finite parity law of an escaping integer is established by this statement.

Under the stationary symbolic Bernoulli law, the event that a trough at time zero has its next bridge words equal to a specified list is exactly the event of the concatenated admissible words followed at their final endpoint by $A$. Indeed each bridge's interior lies strictly above its next landing and its next landing strictly exceeds its entrance; concatenating these inequalities proves both directions. Independence of future bits after the fixed total length gives $\mu_p(A)$ times the product in (59). The positive-drift density transfer proved above applies simultaneously to fixed parity windows and the finitely many future-minimum indicators that identify each such list. Thus the same time frequencies hold on the actual orbit. Dividing by its positive trough density $\mu_p(A)$ proves the claim. In the symbolic law on $A$, the next trough occurs at finite time because sums tend to infinity, so the individual probabilities exhaust all mass.

**Clock tail with sharp exponential rate.** Let $I_p=\theta\log(\theta/p)+(1-\theta)\log((1-\theta)/(1-p))>0$. Under (59),
$$
 \mathsf P_{\mathrm{bridge}}(\ell)\ \ll_p\
     (1+\ell)^{-3/2} e^{-I_p\ell}. \tag{60}
$$
The endpoint is the minimum of the positive future sums and so is at most the first-step discrepancy $1-\theta$. For each $\ell$ there are only a bounded number of terminal odd counts in $0<F_\ell\le1-\theta$. The killed centered-walk kernel gives probability $O((1+\ell)^{-3/2})$ at all these endpoints under Bernoulli$(\theta)$, keeping the path above zero. Changing the parameter to $p$ multiplies each word probability by $\exp(-I_p\ell+O_p(1))$, since $F_\ell$ is bounded. This proves (60). Along the denominators $q$ of upper continued-fraction convergents to $\theta$, the earlier unique-rotation count gives exactly $\binom q{a}/q$ admissible words with $a=\lceil q\theta\rceil$, for all sufficiently large such $q$. Stirling and the same likelihood change show that (60) also has a matching lower bound on this subsequence. In particular long incoming clocks are exponentially rare in this conditional regime; their density per trough equals that of long outgoing clocks by shifting the trough index by one.

**The far-incoming case really is present in this symbolic regime.** For each fixed integer $L\ge1$, the actual time frequency of troughs preceded by $L$ even departures would be exactly $\mu_p(A)(1-p)^L$, by the same finite-word and future-minimum transfer (sample the indicator at offset $L$). At every such trough $x_t$, the preceding height $x_{t-L}=2^Lx_t$ is far above it, and none of the last $L$ dates can be a true trough since its future contains $x_t$. Thus the preceding trough clock exceeds $L$, apart from the initial boundary. A universal comparable incoming endpoint cannot be deduced from these parity statistics, even though the exceptional frequency decays. The remaining arithmetic question is whether a single positive integer can realize this renewal law at its troughs or whether moduli and bridge displacements obstruct it.

### Supercritical troughs have a joint archimedean and congruence law

**Proved conditional restriction (Collatz dot 5).** Let $T$ be the shortcut map on positive integers and assume an escaping orbit has Bernoulli$(p)$ empirical frequencies for every fixed parity word, with $\theta=\log_3 2<p<1$. Sample its true troughs in their chronological order. Fix any positive integers $j,k$, any $m$ coprime to six, and any finite list of real bases $b_i>1$. Along these troughs the following coordinates have a limiting **joint** law:
* $(\log_{b_i}x_t\bmod1)_i$ is Haar on the closed subgroup $G=\overline{\{(u/\log b_i\bmod1)_i:u\in\mathbb R\}}$, and $x_t\bmod m$ is uniform, independently of each other and of the two-sided parity window.
* $x_t\bmod 2^j$ is the Terras residue specified by the first $j$ future bits of Bernoulli$(p)$ conditioned on $A=\{\text{all future discrepancies are positive}\}$.
* $x_t\bmod3^k$ is the backward affine residue generated by an independent Bernoulli$(p)$ past; it is independent of the conditioned future bits and of the archimedean and coprime coordinates.

The parity-window law in the first item means the entire two-sided Bernoulli law with its **future** conditioned on $A$, where the archimedean and coprime coordinates remain independent. The 2-adic coordinate is not uniform; for example the first two bits must be $11$ under $A$, so $x_t\equiv3\bmod4$ at all sufficiently high true troughs (also directly since a first $10$ would fall below $x_t$ for $x_t>1$). In contrast, every fixed residue modulo $m$ has the same asymptotic trough frequency, even when a fixed finite collection of successive bridge words is specified. With $\beta_i=w_{t-1-i}$, $c_i=\beta_0+\cdots+\beta_{i-1}$, the prior-coordinate formula in $\mathbb Z_3$ is
$$
 R_3=\sum_{i\ge0}\beta_i\,3^{c_i}2^{-(i+1)}.
$$
Modulo three only the nearest preceding odd departure contributes, giving probabilities $1/(2-p)$ at 2 and $(1-p)/(2-p)$ at 1 and zero at 0.

**Joint law at ordinary times, including phase resonances.** Take any subsequential stationary empirical limit of the phase and coprime residue with the two-sided parity sequence. The parity marginal is the independent bit law by hypothesis; stationarity for the skew map follows from the exact affine recurrence mod $m$ and the one-step logarithmic errors tending to zero. Fix a torus character with frequency $s=\sum_i n_i/\log b_i$ for integers $n_i$, a test $f$ on $\mathbb Z/m$, and a bounded two-sided parity cylinder $\psi$. For the phase increments the operator on residue tests is
$$
 P_s=(1-p)e^{-2\pi i s\log2}U_E+
      p\,e^{2\pi i s(\log3-\log2)}U_O,
$$
where $U_E,U_O$ pull back the affine permutations $E(r)=r/2$ and $O(r)=(3r+1)/2$. A unit-modulus eigenvector must be a common eigenvector of both permutations, by equality in the norm triangle inequality. Their two compositions are translates by $1/4$, so any such eigenvector is constant. Thus all nonconstant residue modes decay exponentially under the appropriate powers (the mean-zero subspace is invariant). A constant mode also decays unless $s\log3\in\mathbb Z$. If $s\ne0$ and the phases align, the constant-mode multiplier is $e^{-2\pi i s\log2}\ne1$ by irrationality of $\log_3 2$; its Cesàro mean is zero. When $s=0$ the torus character is trivial on $G$.

For clarity, these finite-state facts can be applied even if the group state is correlated with its entire bit driver. In a stationary joint limit, average the tested observable over a block of $K$ times before taking expectations. With a specified initial residue this average is an elementary function of the bit sequence, times the initial unit phase factor. For arbitrary initial residue, bound its absolute value by the sum over the finitely many possible specified residues. Under the independent-bit marginal, each of these functions has second moment $O(1/K)$ in the decaying cases: for two times with disjoint cylinder neighborhoods, integrate the free bits in the gap using powers of $P_s$ (or its complex conjugate); the terminal test is still mean zero if $f$ is, because each word permutes the residues. The bounded close pairs contribute $O(K)$ before division by $K^2$, and the exponentially decaying separated pairs also contribute $O(K)$. For the aligned constant mode with $s\ne0$, the phase is deterministic geometric rotation; the centered cylinder tests have covariance zero at disjoint placements, and the mean has vanishing geometric Cesàro average. This proves that every nontrivial character or mean-zero residue test has zero joint average against $\psi$. The trivial remaining test gives the parity cylinder mean. Thus every subsequential joint limit is Haar on $G$, uniform on the coprime residues, independently of the two-sided parity law.

**Pass to troughs and recover the prime-power residues.** The conditional trough theorem approximates a true-minimum indicator by its first $H$ comparisons with arbitrarily small asymptotic error as $H\to\infty$; it applies equally with any bounded additional test. The finite version has the same eventual value as the corresponding parity cylinder. Conditioning the identified joint limit on $A$ therefore gives the claimed archimedean and coprime law. The 2-adic residue is an exact function of the next $j$ bits. For the 3-adic residue, once an incoming finite window contains at least $k$ odd bits, its final affine expression modulo $3^k$ no longer depends on the source and gives the displayed sum truncated modulo $3^k$. The fraction not covered by a past window of length $H$ tends to zero as $H\to\infty$ under the Bernoulli marginal. This justifies the past residue formula without presuming an infinite backward integer orbit and proves all finite joint residue assertions; fixed bridge sequences are handled by the same finite-window approximation. None of these consequences supplies the Bernoulli premise or a forbidden residue for a single escaping orbit.

### Off-orbit visitors below a moving height cutoff at the original clock

**Proved conditional estimate (Collatz dot 5).** Let $T(n)=n/2$ for even positive integers and $T(n)=(3n+1)/2$ for odd positive integers. Suppose $x_s=T^s(x_0)$ is unbounded, the limiting odd-departure frequency is $p>\log_3 2$, and the shortcut parity word 1100 has positive limiting frequency $\kappa$. Full Bernoulli parity is not needed; it gives $\kappa=p^2(1-p)^2$ when $p<1$. Write $b=\log2$ and $d=p\log3-b>0$. For **every** cutoff $Y=Y(t)\to\infty$ with $Y(t)\le x_t$, define $R=\log Y$. There are at least
$$
 Y^{\,\log2/[6(d+b)-\log3]-o(1)}
$$
distinct positive starts $u\le Y$, off the reference orbit, with $T^j(u)=x_t$ at some $j\le t$. The small error is along this one orbit and the chosen cutoff. This conclusion holds at all sufficiently late dates, including true troughs. More precisely, the specific disjoint families described below with exactly $r$ extra inverse odd steps, for each fixed $r\ge0$, contribute
$$
 (1+o(1))\,\frac{\kappa R^{r+2}}{3^r(r+2)!\,d(d+b)^{r+1}}.
 \tag{61}
$$

**First-merger roots and exact clocks.** Call $s\ge4$ a gate if the four departure bits immediately before $s$ are 1100. The affine formula gives $16x_s=9x_{s-4}+5$, hence $x_s\equiv2\bmod9$. Thus $v_s=(2x_s-1)/3$ is a positive odd unit modulo 3, with $T(v_s)=x_s$, different from the even actual predecessor. The orbit has no repeat (a repeat would make it bounded). If $v_s=x_i$ for any reference date $i$, then $x_{i+1}=x_s$ forces $i=s-1$, impossible. Likewise, a path to $v_s$ cannot intersect the reference orbit before $v_s$, because the reference orbit is forward invariant.

Starting at $v_s$, take $r$ successive inverse odd-to-odd moves $z\mapsto (2^{k+1}z-1)/3$, $k\ge0$, keeping the result a unit modulo 3 at each move. For every odd unit $z$ the admissible $k$'s are precisely two classes mod 6: three classes give divisibility of the numerator by 3 and exactly one of those gives divisibility by 9, since 2 has order 6 modulo 9. Each output is a positive odd integer; its forward trajectory first takes one odd shortcut step and then exactly $k$ even steps to $z$. At the last reverse node attach $j_0\ge0$ initial forward halvings by multiplying by $2^{j_0}$. If the resulting start is $u$, put $n=j_0+\sum_i k_i$. Its first hit of $x_t$ occurs exactly at time $t-s+1+r+n$, provided $s\le t$. Different gates give distinct starts by the unique first reference intersection. Within one gate and fixed $r$, the forward path decodes $j_0$ from the initial halvings and the $k_i$'s from consecutive odd-site visits; thus each tuple gives a distinct start.

**Size and count.** The real identity for $\log x_s$ is the cumulative log coefficient plus $\log x_0$ and $\sum_{i<s,\ x_i\ {\rm odd}}\log(1+1/(3x_i))$. Distinctness gives $x_i\to\infty$, so the last sum is $o(s)$ by Cesàro, and $\log v_s=ds+o(s)$. For fixed $r$, uniformly in all inverse choices,
$\log u=\log v_s+bn+r(b-\log3)+O(r)$: the only omitted terms are the logarithms of $1-1/(2^{k+1}z)$, bounded between $-b$ and 0. At any root, the number of admissible tuples $(j_0,k_1,\ldots,k_r)$ with $n\le N$ is
$$
 \frac{N^{r+1}}{3^r(r+1)!}+O_r((N+1)^r)
 \qquad(N\ge0).
$$
Indeed, after fixing the preceding moves, each next $k_i$ has a unique representation $6q_i+a_i$, with $q_i\ge0$ and two possible ranks for $a_i\in[0,5]$, depending on the current node. The total $\sum_i a_i$ is between 0 and $5r$, uniformly, so bracket by the two simplexes for $j_0+6\sum q_i$ with cutoffs $N-5r$ and $N$, with $2^r$ rank choices. The lattice count in a simplex of dimension $r+1$ with weights $1,6,\dots,6$ is its volume plus $O_r((N+1)^r)$ by bounding its cells by constant-width translates of the face.

Now sum over gates, truncating at $s\le t$ and using $N$ cut by both $s-1-r$ and $(R-\log v_s)/b+O_r(1)$. Only $s=O(R)$ can contribute; for fixed $r$, the uniform error in $\log v_s-ds$ over those gates is $o(R)$. The cutoff $s\le t$ affects at most an $o(R)$ endpoint range, since $R\le\log x_t=(d+o(1))t$. The positive gate frequency gives $\kappa$ times the Riemann integral of the scaled continuous function: the count on every fixed subinterval of $[0,R/d]$ is $\kappa$ times its length plus $o(R)$, by subtracting two initial counts. The integral of $\min(s,(R-ds)/b)^{r+1}$ on this interval is $R^{r+2}/[(r+2)d(d+b)^{r+1}]$, splitting at $s=R/(d+b)$. The lattice error and the uniform cutoff perturbation are respectively $O_r(R^{r+1})$ and $o(R^{r+2})$. This proves (61).

**Power count and the fixed-source gap.** Put $a=d+b-\log3/6>0$. For any fixed $\epsilon\in(0,1)$, take the last gate $s\le (1-\epsilon)R/a$; it has $s=(1-\epsilon)R/a+o(R)$ by positive frequency, and $s\le t$ eventually because $a>d$. Use $r=\lfloor(s-1)/6\rfloor$, $j_0=0$, and at each inverse step take either of the two allowed $k\in[0,5]$. All $2^r$ distinct starts arrive by clock $t$, since the total inverse odd-to-odd shortcut cost is at most $6r$. Each satisfies $\log u\le\log v_s+r(6b-\log3)\le (1-\epsilon)R+o(R)$. Letting $\epsilon\downarrow0$ gives the advertised lower exponent. No extrapolation of the fixed-$r$ count is used.

This supplies witnesses below an arbitrarily slowly **growing** cutoff, not below $x_0$. In fact, this particular original-deadline construction can never produce an unbounded supply of bounded-height starts: for any fixed $B$, the forward orbits of the finitely many $u\le B$ determine at most $B$ first-intersection gates, independent of $t$. At a fixed gate the permitted inverse length is at most $s-1$. The precise missing implication is that, for a hypothetical least start in an escaping component, some first-intersection site, not necessarily a 1100 gate, admits a visitor below that start. A lower count at a growing $Y$ does not settle that fixed-source condition.

### Positive ternary shadows impose an incoming clock cost

Use the shortcut map $T(n)=n/2$ for even $n>0$ and $T(n)=(3n+1)/2$ for odd $n>0$. Let $b=\log2$, $\lambda=\log(3/2)$, and $\alpha=\lambda/b$. For a positive integer $z$ and $K\ge1$, let $e_K(z)$ be the least number of even departures on a positive integer path to $z$ with exactly $K$ odd departures and with an odd initial site. Set $e_K(z)=+\infty$ if no such path exists. We obtain a deterministic restriction on late smaller visitors and a corresponding bound on the conditional ternary law. They use the same positive-integer inverse paths, not a statistical model for a given visitor.

**Deterministic shadow cut.** Fix positive integers $B,z,x$ and $K\ge1$ with $x>zB$ and $x\equiv z\bmod3^K$. If $T^L(y)=x$ for some positive integer $y\le B$, then the path has more than $K$ odd departures and
$$
 L\ \ge\ K+e_K(z)+
  \frac{\log(x/z+1)-\log(B+1)}{\lambda}.
 \tag{62}
$$
For the transport argument, a word of length $\ell$ and $a$ odd departures has affine form $T^\ell(u)=(3^a u+D)/2^\ell$ with $D\ge0$. If it is realized at endpoint $x$, it is also realized at endpoint $z>0$ whenever $x\equiv z\bmod3^a$. Indeed, the source changes by $2^\ell(z-x)/3^a$, an integer multiple of $2^\ell$, so all the word's parities are preserved by the parity-cylinder identity on the integers. The map preserves nonpositive integers, so the transported source $u_z$ is positive. Writing $A=2^\ell/3^a$, we have $Az\ge u_z\ge1$, and the original source of this word satisfies $u=u_z+A(x-z)\ge x/z$ when $x\ge z$. If the whole incoming path has at most $K$ odds this contradicts $y\le B$. Otherwise take just the suffix beginning at the $K$-th odd departure counted backwards. Its shadow path realizes $e_K(z)$ or worse, and its physical source $u$ is at least $x/z$. The earlier $L-\ell$ steps satisfy $u+1\le(3/2)^{L-\ell}(B+1)$, because $T(n)+1\le(3/2)(n+1)$ at each positive input. This proves (62), with no bound on the actual incoming number of odds. At fixed shadow depth the transported list is exact: any shadow word to $z$ with $K$ odds lifts to the same word at every $x=z+3^K m$, $m\ge0$, by adding $2^\ell m$ to its source.

Since $e_K(z)\ge\alpha K-\log_2 z$ by positivity of the affine shadow source, a simpler restriction is $K\le (b E+\log z)/\lambda$ where $E$ counts even departures of the full incoming path: its suffix alone needs at least $e_K(z)$ evens. In particular, on an unbounded reference orbit $x_s=T^s(x_0)$ with limiting odd fraction $p>\log_3 2$, for every fixed positive $z$,
$$
 \limsup_{s\to\infty} s^{-1}v_3(x_s-z)
 \ \le\ \min\{(p\log3-b)/\log3,\ b(1-p)/\lambda\}.
 \tag{63}
$$
The first entry follows from $3^{v_3(x_s-z)}\le |x_s-z|$ and $\log x_s=(p\log3-b)s+o(s)$; the second follows by using the reference path in the even-budget inequality when the valuation is positive and $x_s>zx_0$. The second beats the first exactly when $p>\log_3 2\,(2-\log_3 2)$. Formula (62) is sharper when the fixed shadow has a stronger lower bound on $e_K(z)$. At a 1100 gate $s$ with alternate odd parent $v_s$, a visitor of height at most $B$ entering via $v_s$ must meet the original deadline with at most $s-1$ steps to $v_s$. Thus congruence $v_s\equiv z\bmod3^K$, $v_s>zB$, excludes that entry if the right side of (62) at $x=v_s$ exceeds $s-1$. This is a necessary test on the entry, not a construction of a small visitor.

**Exact trace and rarity at positive shadows under biased parity.** For $1/2<p<1$ let $q=1-p$, $r=-\log_2 q>1$, and $\rho=pq^\alpha$. Let $\nu_p$ denote the law of the backward ternary affine residue of an independent Bernoulli-$p$ shortcut past. The $\nu_p$ cylinder at $z\bmod3^K$ disintegrates over the finite histories cut just at the $K$-th most recent odd. A cut word starts odd, has $K$ odds and $e$ evens, and has cylinder probability $p^K q^e$. Every finite word has a positive realizer by its Terras cylinder. Its terminating residue matches $z\bmod3^K$ exactly when the affine word transports to a positive path ending at $z$, by the transport argument. Cuts are disjoint in the backward bit sequence. If $\mathcal H_K(z)$ is the set of these paths and $\omega=3^K/2^{K+e}$ is a path's forward coefficient, this gives
$$
 \rho^{-K}\nu_p(z+3^K\mathbb Z_3)
   =\sum_{\mathcal H_K(z)}\omega^r.
 \tag{64}
$$
This generalizes the squared-coefficient trace for the $p=3/4$ tilt in Research Station paper 9, Proposition 11.

The affine identity gives $u\omega\le z$ for each source $u$. If $z$ is nonperiodic, each odd $u$ can hit $z$ at most once, so summing (64) over $K\ge1$ gives at most $z^r\sum_{u\ge1,\ u\ {\rm odd}}u^{-r}<\infty$. If $z$ is periodic, subsequent hits repeat its full shortcut cycle and add a fixed positive number of odds. The forward cycle coefficient $c_z<1$ by the positive additive term in its return equation, so the same bound may be multiplied by $1/(1-c_z^r)$. Equivalently, at each fixed positive $z$, $\nu_p(z+3^K\mathbb Z_3)=o(\rho^K)$. In the supercritical interval $p>\log_3 2$, $\rho$ decreases strictly because $d(\log\rho)/dp=1/p-\alpha/(1-p)<0$. Since $\rho=1/3$ at $p=3/4$, for every $p>3/4$ these limiting frequencies are exponentially smaller than Haar mass at a fixed positive integer. Contrast $z=-1$: the all-odd past for $K$ bits already gives mass at least $p^K$ there, and positivity of the transported path, essential to the trace argument, is absent.

**Transfer and the open step.** Under the preceding Bernoulli empirical hypothesis for a single hypothetical escaping orbit, (64) is a statement about limiting time frequencies at each fixed precision $K$, also along true troughs by independence of the past and future survival. One can keep the 1100 entry marker: $v_s=(3x_{s-4}-1)/8$, so for $z\equiv1\bmod3$, $v_s\equiv z\bmod3^K$ is the condition $x_{s-4}\equiv(8z+1)/3\bmod3^{K-1}$ before the marker. Thus its limiting frequency per trough, jointly with the marker, is $p^2q^2\,\nu_p((8z+1)/3+3^{K-1}\mathbb Z_3)$. In particular $v_3(v_s-1)=1$ at all sufficiently late 1100 gates, since $x_{s-4}$ is a unit modulo 3 after the first odd departure. A fixed-$K$ frequency, even with the summability in (64), supplies no uniform bound at precision growing with $s$. For the induction route, one still needs a specific entry with a smaller positive source for the least start of an escaping component. The deterministic test gives an obstruction at protected entries, not a rule finding an unprotected entry and a small visitor.

**Sharper individual-orbit precision bound from suffix discrepancy.** The total even-budget cap (63) can be strengthened using convergence of odd frequency on every proportional suffix. Write $A_s$ for the number of odd departures before $s$, $D_s=\max_{0\le j\le s}|A_j-pj|$, and $d=p\log3-b>0$. If $x_s>zx_0$ and $x_s\equiv z\bmod3^K$ for any positive integer $z$, (62) allows the actual reference suffix cut at its $K$-th most recent odd, of length $\ell$. Its shadow's positive source gives $K\log3-b\ell\le\log z$. Put $\delta=p\ell-K=(A_{s-\ell}-p(s-\ell))-(A_s-ps)$; then
$$
 dK\le p\log z+b\,\delta\le p\log z+2bD_s.
 \tag{65}
$$
Indeed $p(K\log3-b\ell)=dK-b\delta$. Since $D_s=o(s)$, for every sequence of positive shadows $z_s$ with $\log z_s=o(s)$, the precision $v_3(x_s-z_s)$ is $o(s)$ on the actual orbit; $x_s>z_s x_0$ holds eventually by $d>0$. In particular no fixed positive shadow can match a positive proportion of the preceding odd clock. The same conclusion holds for $v_s$ at 1100 gates and any $z_s$ of subexponential size: if $z_s\not\equiv1\bmod3$ the precision is zero, and otherwise apply (65) to $x_{s-4}$ and $(8z_s+1)/3$, losing at most one ternary digit. This uses only the limiting odd fraction, not the Bernoulli premise.

Conversely, to get $K$ digits of agreement with any fixed positive $z$, the actual terminal window has to have an odd-count deficit at least $(dK-p\log z)/b$ relative to the overall bias. This isolates precisely which window estimate would improve the rate: for example a uniform $O(\log s)$ bound on deficits of terminal windows would make the shadow precision $O_z(\log s)$. Finite-word empirical frequencies alone provide no such quantitative window bound. The positivity obstruction does not extend to negative shadows; an all-odd word matches $-1\bmod3^K$ for every $K$ up to its odd length.

For a symbolic counterexample to an automatic logarithmic rate, take any one-sided Bernoulli-$p$ generic bit sequence and replace the final $2\lfloor\sqrt{s_j}\rfloor$ bits before each $s_j=2^{2^j}$ by repetitions of 10. The edited dates have density zero (the earlier edits are $o(\sqrt{s_j})$ and each new block has sublinear length), so every fixed word keeps its limiting Bernoulli frequency. At date $s_j$ the last $\lfloor\sqrt{s_j}\rfloor$ odds supply residue 1 to that ternary precision: the block repeats the parity itinerary of $1\to2\to1$, and the endpoint residue is independent of the earlier source. Every finite prefix still has positive integer realizers by the parity-cylinder identity. The unedited bits can be chosen so that the resulting word is not the parity sequence of any fixed positive integer: the law on unedited bits is nonatomic, the generic set has full law, and the integer parity sequences are countable. This refutes the inference from empirical parity alone to a logarithmic precision cap, not such a cap derived from additional arithmetic of a single orbit.

### Proportional signed rational shadows require a cycle suffix

Use the positive shortcut map $T(n)=n/2$ for even $n$, $T(n)=(3n+1)/2$ for odd $n$. Suppose an unbounded positive orbit $x_t=T^t(x_0)$ has $A_t/t\to p>\theta=\log_3 2$, where $A_t$ counts odd departures before time $t$. Write $d=p\log3-\log2>0$, and use the one-sided discrepancy
$$
 {\cal D}_t=\max_{0\le i\le j\le t}\{p(j-i)-(A_j-A_i)\}=o(t).
$$
The last equality follows by subtracting two prefix discrepancies, each bounded in absolute value by $\max_{j\le t}|A_j-pj|=o(t)$.

Let $a/q$ be a nonzero rational shadow with $a\in\mathbb Z\setminus\{0\}$, $q$ a positive integer coprime to six, and $\gcd(a,q)=1$. On the signed numerator lattice use $S_q(n)=n/2$ for even $n$, $S_q(n)=(3n+q)/2$ for odd $n$. This is the shortcut map on rationals of denominator dividing $q$, after multiplication by $q$. If $a$ is periodic for $S_q$, let $M$ be the largest absolute state of its cycle and let $B_t(a,q)$ count odds in the longest suffix (of length at most $t$) of the actual departure word matching the cycle itinerary ending at $a$, read backwards inside that cycle. If $a$ is nonperiodic set $M=|a|$ and $B_t(a,q)=0$. Define $K=v_3(qx_t-a)$ when the difference is nonzero. Whenever $K\le A_t$,
$$
 0\le K-B_t(a,q)\le C_p\bigl({\cal D}_t+q+\log M\bigr).
 \tag{66}
$$
For fixed $a,q$, the proviso holds for all sufficiently large $t$: distinctness gives $x_t\to\infty$, the log correction has mean zero by Cesàro, and $\log x_t=dt+o(t)$. Thus $\log|qx_t-a|=dt+o(t)<A_t\log3$ eventually. The same comparison works for moving $q,|a|$ of subexponential size. In particular all nonperiodic fixed signed rational shadows have $o(t)$ precision, and the conclusion holds also for moving nonperiodic shadows with $q=o(t)$, $\log|a|=o(t)$. The shadow $0$ has precision zero after the first odd departure, since $x_t$ is thereafter a ternary unit.

**Transport.** The parity word of any specified length $\ell$ is preserved by shifting a signed integer $S_q$ source by a multiple of $2^\ell$. Indeed, at each step the difference is halved, or multiplied by $3/2$, and is still even until the last step. Since $S_q(qx_i)=qx_{i+1}$, comparing with any matching cycle segment proves $B_t\le K$: the two endpoints differ by $3^B/2^\ell$ times the difference of initial states. If $K\ge1$, cut the actual suffix at its $K$-th most recent odd departure, with length $\ell$. The signed source
$$
 u= q x_{t-\ell}+2^\ell(a-qx_t)/3^K
$$
is an integer with exactly that word under $S_q$ and endpoint $a$, by the same parity preservation and affine multiplication of differences. It never visits zero, because zero is fixed and $a\ne0$. For $K=0$, the lower bound already gives (66).

**A short transient before any periodic suffix.** If the shadow endpoint $a$ is nonperiodic, the entire transported path is distinct. Otherwise stop its transient prefix on first entry to the cycle containing $a$, and call the transient clock $n$ (possibly zero). In both cases the endpoint of the transient has magnitude at most $M$ and its starting magnitude is at least one. Its log coefficient is at least $dn-(\log3){\cal D}_t$, since the transient occupies an actual interval of that length on the reference itinerary. The real log ratio on the transported path differs from the log coefficient only at odd steps. At a positive site the correction is nonnegative. At a negative site of magnitude $y$ staying negative the loss is $-\log(1-q/(3y))$, with distinct positive integer $y>q/3$ throughout the transient. The sum of losses for $q/3<y\le 2q/3$ is $O(q)$: order $3y-q$ increasingly, so the $j$-th value is at least $j$, and sum at most $\log(2q/j)$ for the $O(q)$ such indices. For $y>2q/3$ the loss is at most $2q/(3y)$; summing over distinct magnitudes among at most $n$ sites gives $O(q[1+\log(1+n/q)])$ by the harmonic bound starting at $2q/3$. A negative-to-positive crossing occurs at most once and loses at most $O(\log(2+q))$, since its negative entrance has magnitude less than $q/3$ and its positive landing has magnitude at least one. Therefore
$$
 dn\le (\log3){\cal D}_t+\log M+Cq(1+\log(1+n/q)).
$$
The last logarithm is absorbed using $\log(1+v)\le \epsilon v+C_\epsilon$ with $\epsilon=d/(2C)$. This gives $n\le C_p({\cal D}_t+q+\log M)$. Every odd departure after the transient lies in an exact terminal cycle match, so at most $B_t$ of the $K$ odds remain after that transient. This completes (66).

**What can still have linear precision.** A positive $S_q$-cycle cannot supply a proportional matching suffix even for moving shadows with $\log M=o(t)$: the corresponding log coefficient is at most $\log M$ by the positive sign of its real corrections, whereas the reference coefficient is at least $dm-(\log3){\cal D}_t$ for suffix length $m$. For a fixed negative cycle the only remaining way to get linear ternary precision is to match that cycle's terminal parity word for a proportional length. If all reference finite-word frequencies converge and the resulting law is different from the cycle's uniform phase law, choose a word with different frequencies. On every proportional suffix the reference frequency converges to the overall frequency, by subtracting two prefix counts; on a long terminal match it instead tends to the cycle frequency, because the end and phase error is bounded in terms of the fixed period and word length. Hence $B_t=o(t)$ in this case as well. In particular Bernoulli empirical parity with $\theta<p<1$ gives sublinear ternary precision at every fixed rational shadow: it gives positive weight to every finite word, whereas at most one word per phase appears at any length on a given finite cycle. This uses neither a classification of signed cycles nor algebraicity of the positive orbit's real normalization. It does not exclude moving shadows with large denominator, a growing cycle period, or the escaping positive orbit itself.

### The biased ternary law detects negative rational cycles

Fix $1/2\le p<1$, write $b=1-p$, $\alpha=\log_2(3/2)$, and $\rho=p b^\alpha$. Let $\nu_p$ be the law of the ternary affine residue from an independent Bernoulli-$p$ shortcut past, as defined above. At $p=1/2$ this is the original Syracuse law (group the steps backwards between odds). For a nonzero reduced rational $z=a/q$ with $q>0$ coprime to six, put $P_K(z)=\nu_p(z+3^K\mathbb Z_3)$. Let the signed shortcut numerator map be $S_q(u)=u/2$ for even $u\in\mathbb Z$ and $(3u+q)/2$ for odd $u\in\mathbb Z$.

If $a$ is on a negative $S_q$-cycle of shortcut period $L$ with $A\ge1$ odd departures, put $\gamma=p b^{(L-A)/A}$. Then $\gamma>\rho$. There are positive constants $c_0,\ldots,c_{A-1}$ and $C\ge1$, depending on $p,z$, such that
$$
 P_K(z)=\gamma^K
 \left[c_{K\bmod A}+O_{p,z}\!\left((K+1)^C(\rho/\gamma)^K\right)\right].
 \tag{67}
$$
If $a$ is not on a negative cycle, $P_K(z)\ll_{p,z}(K+1)^C\rho^K$ instead. In particular, among these rational shadows, having $\limsup_{K\to\infty} P_K(z)^{1/K}>\rho$ is equivalent to lying on a negative rational cycle. The local dimension at a negative cycle phase, in base three, is $-\log\gamma/\log3$.

**Count transient words.** As in the preceding transport arguments, cut the past at the $K$-th most recent odd. Matching $z\bmod3^K$ is equivalent to the word of this cut being realized by a signed integer $S_q$-path ending at $a$: transport the positive numerator realization $qT^i(x)$ by an initial shift divisible by $2^\ell$, where $\ell$ is the word length. Conversely a signed realization has the same affine residue. The cut words are disjoint events of probability $p^K b^{\ell-K}$.

Let $H_k(y)$ be the weight of words starting with an odd departure, having exactly $k\ge1$ odds, and ending at $y$, with the path distinct up to and including its endpoint. If $y$ is on a cycle, restrict further to paths entering the cycle there for the first time. For nonperiodic $y$ no extra restriction is needed. Fix $M\ge|y|\ge1$. A path with $k$ odds, $e$ evens and initial numerator $u\ne0$ has forward coefficient $2^{\alpha k-e}$. The distinct-path real loss bound from (66), before absorption, gives
$$
 |u|\,2^{\alpha k-e}\le M\exp\{Cq[1+\log(1+(k+e)/q)]\}.
$$
For given $k,e,y$, the word is determined by $u$ and length $k+e$, so the number of words is at most twice the right-hand numerator bound on $|u|$; also $|u|\ge1$ imposes a lower bound on $e$.

Choose a constant $J=J(p)>0$ so the sum of weights with $e>Jk$ is $O_p(\rho^k)$: for unrestricted cut words, the number of evens before the $k$-th backwards odd is a sum of $k$ independent geometric counts, with exponential moment $(p/(1-be^\eta))^k$ for $0<\eta<-\log b$. Markov's inequality with $J$ sufficiently large proves the bound (and includes the endpoint $p=1/2$). For $e\le Jk$, put $D=C_p[\log M+q(1+\log(1+k/q))]$. The source count is at most $2e^D2^{e-\alpha k}$, and a nonempty count requires $e\ge\alpha k-D/\log2$. Since $2b\le1$, multiplying by $p^k b^e$ and summing the $O_p(k+1)$ possible values of $e$ gives
$$
 H_k(y)\ll_p (k+1)\exp\{C_p[\log M+q(1+\log(1+k/q))]\}\rho^k .
 \tag{68}
$$
For fixed $q,M$ the prefactor is polynomial in $k+1$.

**Separate the terminal cycle.** If $a$ is nonperiodic, the entire history is a transient and (68) applies. For a periodic endpoint, take the unique cycle suffix of length $j\ge0$ ending at $a$, with $r_j$ odd departures, cycle-entry numerator $y_j$, and weight $w_j=p^{r_j}b^{j-r_j}$. Allow $j=0$, $r_0=0$, $w_0=1$, $y_0=a$. Each cut word is either all cycle, with the unique cycle length $\ell_K$ going back to the $K$-th odd, or it has a first cycle entry with a nonempty transient. Thus
$$
 P_K(z)=w_{\ell_K}+\sum_{j\ge0:\ r_j<K} w_j H_{K-r_j}(y_j).
 \tag{69}
$$
The transient starts odd because the cut starts odd. Conversely each listed transient followed by its prescribed suffix is such a cut and the first-entry split is unique.

A positive cycle has $3^A/2^L<1$ by its positive log corrections, hence its factor $p b^{(L-A)/A}<\rho$. Its contribution together with (68) is at most a polynomial times $\rho^K$, by summing a geometric series after grouping the cycle lengths modulo $L$. In fact a uniform version for moving nonperiodic or positive-periodic roots follows from (68). On any positive cycle suffix with $r$ odds, $\log(3^r/2^j)\le\log M$, so its weight is $\le \exp(C_p\log M)\rho^r$. At most $O(1+\log M)$ suffix lengths have the same $r$, because a string of even halvings stays between 1 and $M$. Thus (68) and (69) give $P_K(z)\le\rho^{K}\exp(o(K))$ whenever $q=o(K)$, $\log M=o(K)$ for those moving roots. Indeed $q\log(1+K/q)=o(K)$.

On a negative cycle the real log corrections are strictly negative at the odd steps and none of the steps crosses zero; hence $3^A/2^L>1$, giving $\gamma>\rho$. For $0\le j<L$ and $h\ge0$, one has $r_{j+hL}=r_j+hA$, $y_{j+hL}=y_j$, and $w_{j+hL}=w_j\gamma^{hA}$. Also $\ell_{K+A}=\ell_K+L$, so $\gamma^{-K}w_{\ell_K}$ is a positive periodic sequence of period $A$. Divide (69) by $\gamma^K$ and group $j$ modulo $L$: for each $0\le j<L$, the corresponding term is $w_j\gamma^{-r_j}$ times the sum of $H_k(y_j)\gamma^{-k}$ over $1\le k\le K-r_j$ with $k\equiv K-r_j\bmod A$. Extend each to infinity. By (68), the discarded tails are $O_{p,z}((K+1)^C(\rho/\gamma)^K)$. This proves (67) with $c_i$ given by these convergent sums plus the pure-cycle term. The same sum shows that, conditional on a depth-$K$ hit at the cycle, the probability of at least $h\ge1$ transient odds is $O_{p,z}((h+1)^C(\rho/\gamma)^h)$, uniformly in $K$.

For example the one-state cycle at $-1$ has $A=L=1$ and $P_K(-1)\sim c(p)p^K$. Weaver already identifies the exponential rate at $-1$ for $p=1/2$ using his maximum-density bound and the all-odd lower bound; (67) adds the prefactor limit there and gives the rate and phase dependence at every fixed negative rational cycle, without a cycle census. The result is about a random past, or fixed-$K$ limiting frequencies if a single hypothetical supercritical orbit has Bernoulli empirical parity. It is not a growing-$K$ control of that orbit. The first missing implication for that route is an estimate of the discrepancy between its observed counts and these masses at depths increasing with the time horizon, rather than taking the time limit first for every fixed $K$. Neither this law nor (66) supplies a smaller visitor.

### Slowly moving cycle shadows can pass all separate stage checks but not glue

Use the shortcut Collatz map $T(n)=n/2$ for even positive integers and $T(n)=(3n+1)/2$ for odd positive integers, also extended by parity to rationals of odd denominator. Fix $\theta=\log_3 2<p<1$, put $b=\log2$, $d=p\log3-b>0$, and $\beta_{\max}=d/(d+b)$. Let $F(t)\to\infty$ be any prescribed cap on the absolute numerators and denominators of the rational shadows.

**Constructed obstruction to inferring a pointwise bound from empirical parity and separate local realizability.** For any $0<\beta_1<\beta<\beta_{\max}$, there is an infinite Bernoulli-$p$ generic shortcut word arranged in stages, with the following properties. It is not the word of any fixed positive integer. Each whole stage can nevertheless be realized by one positive integer segment with $\log x_t=dt+o(t)$ uniformly in that stage. On a set of times of lower density $1-\beta_1/\beta$, these separate realizations have a terminal parity match of length at least $\beta_1 t$ to a moving negative rational cycle, with exact ternary matching depth at least $(p\beta_1-o(1))t$ and shadow numerator and denominator bounded by $F(t)$. The segments here may restart at each stage. If additionally
$$
 (d+b)\beta+b\,\frac{\beta}{1-\beta}>d,
 \tag{70}
$$
then all sufficiently late pairs of consecutive stages cannot be joined at the prescribed boundary height, even by choosing different realizers. This extra condition is possible because its left side tends to $d+(d+b)\beta_{\max}>d$ as $\beta\uparrow\beta_{\max}$.

**Stages and local realizations.** Replace $F$ by its nondecreasing tail infimum if needed. Write $R=1/(1-\beta)>1$, and choose increasing integer boundaries $t_j=\lceil C R^j\rceil$ with $C$ fixed large enough. Let $N_j=t_{j+1}-t_j$. Start with a Bernoulli-$p$ generic sequence, whose existence follows by the law of large numbers on each fixed word and each residue of its start position modulo the word's length. For stage $j$, take its first $h_j$ bits, with $h_j\to\infty$, $h_j=o(j)$, and $h_j6^{h_j}\le F(t_j)$ eventually; such a choice is possible for any diverging $F$. Force the first bit of that word to be the opposite of the parity of $T^{t_j}(j)$ for $j\ge1$. Denote the resulting word by $w_j$, and fill $[t_j,t_{j+1})$ with its periodic repetition, truncating the last copy. The edit changes at most a bounded number of occurrences of every fixed finite pattern in one period. The cyclic frequencies of $w_j$ tend to the Bernoulli law, and a partial copy contributes at most $O(h_j)$ error in a stage prefix. For any fixed pattern, count occurrences entirely inside stages by this estimate and charge those crossing a boundary by $O(1)$ per boundary, with constants depending on its length. The sum of errors from the partial copies through stage $j$ is $O(\sum_{i\le j}h_i)=o(t_j)$; the weighted average of the cyclic frequency errors tends to zero by discarding any fixed number of early stages. Thus the entire word is generic. The forced first bit at $t_j$ excludes the trajectory of the positive start $j$, for every $j$.

Let $A_j$ be the odd count of $w_j$. It satisfies $A_j/h_j\to p$, so its full-period affine map has the negative fixed point $z_{j,0}=-B_j/(3^{A_j}-2^{h_j})$ for large $j$, with $B_j>0$. Its odd denominator and affine equation imply the required period word modulo $2^{h_j}$ by the finite parity-cylinder identity, also valid for rationals of odd denominator by reduction modulo $2^{h_j}$. Every phase $z_{j,k}=T^k(z_{j,0})$ is the fixed point of the cyclic rotation of that word. They all use the common positive denominator $q_j=3^{A_j}-2^{h_j}$, coprime to six, and numerators $a_{j,k}<0$ of absolute value at most $h_j6^{h_j}$, by the affine sum of at most $h_j$ positive terms each bounded by $6^{h_j}$. Reduction can only decrease this bound. The least periods tend to infinity: a bounded-period word omits some fixed-length pattern of positive Bernoulli probability, in contradiction to convergence of its cyclic frequencies.

The whole stage word fixes one residue modulo $2^{N_j}$. Choose its positive realizer $u_j$ in $[\exp(dt_j),\exp(dt_j)+3\cdot2^{N_j}]$ with $q_j u_j-a_{j,0}\not\equiv0\bmod3$; among three successive candidates at most one is excluded. Such a choice has $\log u_j=dt_j+o(1)$, since $bN_j=(b\beta/(1-\beta)+o(1))t_j<dt_j$ with a linear margin. Set $x_{j,k}=T^k(u_j)$ for $0\le k\le N_j$. The log coefficient of a stage prefix of length $k$ is $d_j k+O(h_j)$, where $d_j=(A_j/h_j)\log3-b\to d$; only the incomplete copy contributes the error. Thus all these heights are at least $\exp(dt_j-O(h_j))$, and the sum of their positive logarithmic corrections is $O(N_j\exp(-dt_j+O(h_j)))=o(1)$. Consequently $\log x_{j,k}=d(t_j+k)+o(t_j+k)$ uniformly in that stage.

If $K_{j,k}$ is the number of odds in its first $k$ steps, comparison along the shared word gives the exact identity
$$
 q_jx_{j,k}-a_{j,k}
 =3^{K_{j,k}}2^{-k}(q_j u_j-a_{j,0}),
 \qquad v_3(q_jx_{j,k}-a_{j,k})=K_{j,k}.
$$
This realizes depth $K_{j,k}=(A_j/h_j)k+O(h_j)$ simultaneously at every time in the stage. At $t=t_j+k$ with $k\ge\beta_1 t$ it gives the stated depth and shadow size. The qualifying part of each completed stage is from $t_j/(1-\beta_1)$ to $t_{j+1}$, up to rounding, a proportion $(R-1/(1-\beta_1))/(R-1)$. The lower density is attained asymptotically at the first qualifying date of a stage: the cumulative fraction decreases on the preceding nonqualifying interval and increases on the qualifying interval. At that first qualifying date it is asymptotic to the completed-stage proportion times $1-\beta_1$, which equals $1-\beta_1/\beta$.

**Arithmetic obstruction to joining two histories.** The following consequence of the Schmidt–Schlickewei Subspace Theorem also allows a short bridge. Let $x\to\infty$ be positive integers with two rational approximants $a_2/q_2,a_3/q_3$, nonzero, whose integer numerators and positive denominators have size $x^{o(1)}$. Suppose
$2^L\mid q_2x-a_2$ and $3^K\mid q_3x-a_3$ with $K,L\ge0$. Then along every such sequence
$$
 \limsup_{x\to\infty}\frac{L\log2+K\log3}{\log x}\le1.
 \tag{71}
$$
If this fails by some fixed $\epsilon>0$ along a subsequence, put $X=q_2q_3x$, $U=q_2a_3$, $V=q_3a_2$. Apply the rational $p$-adic Subspace Theorem to the integer triples $(X,U,V)$ at $\infty,2,3$: use coordinate forms at infinity; at 2 replace the first form by $X-V$, and at 3 by $X-U$. The forms at each place are independent. The product of their absolute values is at most
$X|UV|\,2^{-L}3^{-K}\le x^{-\epsilon+o(1)}$.
Dividing by the integer gcd to pass to a primitive triple multiplies the product by the inverse cube of the gcd part prime to six, hence does not increase it. The primitive norm is at most $x^{1+o(1)}$; thus the theorem puts these triples in finitely many proper rational subspaces. On an infinite subsequence in one such space, an identity $c_0X+c_1U+c_2V=0$ must have $c_0=0$ by the size separation. As $U,V$ are nonzero this fixes $V=\tau U$ for some nonzero rational $\tau$. Now apply the theorem in two coordinates $(X,U)$: use coordinate forms at infinity, $X-\tau U,U$ at 2, and $X-U,U$ at 3. The same product bound (with $|U|$ rather than $|UV|$ at infinity) applies. Finitely many rational lines cannot contain infinitely many such pairs because $|X/U|\to\infty$ and neither coordinate vanishes. This proves (71). Its constant one cannot be improved for general integer samples: prescribe, for example, $x\equiv-1\bmod2^L$ and $x\equiv-5\bmod3^K$ and take the CRT representative in $[2^L3^K,2\cdot2^L3^K)$. These distinct fixed cycle shadows attain the limiting ratio one, without asserting an orbit connection.

At a putative common boundary $t_j$, the preceding stage reaches $x$ with $K=K_{j-1,N_{j-1}}=(p\beta+o(1))t_j$ ternary digits fixed by its last cycle phase. The next prescribed stage fixes $L=N_j=(\beta/(1-\beta)+o(1))t_j$ binary digits by its first cycle phase. The latter follows either from parity uniqueness or by comparing the difference of the two sources after the shared finite itinerary. The numerators and denominators are $\exp(o(t_j))$. If $\log x=dt_j+o(t_j)$, (71) contradicts (70). This excludes gluing at that scale, not the existence of a larger CRT representative.

More generally, if $g=o(s)$ shortcut steps separate an incoming shadow ending at $x_s$ from an outgoing shadow starting at $x_{s+g}$ on an actual supercritical orbit, write $2^g x_{s+g}=3^a x_s+B$ for the intervening word. The outgoing approximation $2^L\mid q_2x_{s+g}-a_2$ becomes
$2^{L+g}\mid q_2 3^a x_s-(2^g a_2-q_2 B)$.
For negative outgoing shadows the new numerator cannot vanish, and its size and the new denominator are still $\exp(o(s))$ when the original sizes are and $g=o(s)$, by the affine sum bound. Thus (71) still applies at $x_s$ with the transported binary exponent. The missing orbit-specific step is to find sufficiently precise incoming and outgoing rational matches with combined precision above the height budget, at adjacent sites or across a short bridge. Separate physical examples, thinned symbolic frequencies, and slowly moving shadow denominators do not supply such a trigger.

### A density ceiling for long moving rational shadows on one orbit

Let $T(n)=n/2$ for even positive integers and $T(n)=(3n+1)/2$ for odd positive integers; extend the same parity rule to rationals of odd denominator. Suppose $x_t=T^t(x_0)$ is an unbounded positive orbit whose odd departure fraction tends to $p>\log_3 2$. Write $b=\log 2$, $\Lambda=p\log3$, $d=\Lambda-b>0$, $\beta_{\max}=d/\Lambda$. Let $H(t)\ge1$ be any bound with $\log H(t)=o(t)$. Call a date $t$ marked if some negative rational cycle phase $a/q$ of arithmetic height $\max(|a|,q)\le H(t)$ matches a terminal parity word of the orbit ending at $t$ of length at least $\beta t$. Only the height of the ending phase is bounded in this definition. For $0<\beta<\beta_{\max}$ put $c=\beta/(1-\beta)$, $u=1-bc/d$, and $v=\Lambda c/d$. Then the marked dates have upper ordinary time density at most
$$
  \max\{u\beta_{\max},\,1-2bc/d\}.
  \tag{72}
$$
This is strictly below the bound $u$ from treating the matched intervals separately. At $\beta=\beta_{\max}$ the upper density is zero; for $\beta>\beta_{\max}$ there are no sufficiently late marks. No Bernoulli or quantitative discrepancy assumption is made.

**Uniform transport over a large gap.** Fix a macroscopic epoch $[0,N]$. Prefix convergence and the real log-height identity give uniform errors $o(N)$ in $\log x_i-di$ and in every odd count on $[i,j)\subseteq[0,N]$ minus $p(j-i)$. Suppose an incoming match of $k$ odd departures lands at time $e$, where $e$ is bounded below by a fixed positive multiple of $N$, and supplies $3^k\mid q_3x_e-a_3$, $k\ge1$. Suppose an outgoing match of length $L$ starts at $s\ge e$, and supplies $2^L\mid q_2 x_s-a_2$. Assume the two negative rational phases have arithmetic heights $\exp(o(N))$ and denominators coprime to six, as they do for negative rational cycles. Allow $g=s-e$ to be comparable to $N$. For the intervening $g$-word let $A$ be its odd count and $2^g x_s=3^A x_e+B$ the affine formula. Forward transport gives
$$
 Q=2^g q_3,\quad C=3^A a_3+q_3B,\qquad
 3^{k+A}\mid Q x_s-C.
$$
After the first odd departure $x_s$ is a ternary unit, so $C\ne0$ since $Q$ is also a unit. In addition
$B/3^A=\sum_{i<g,\ w_i=1}2^i/3^{A_i+1}\le\exp(o(N))$, where $A_i$ counts odds in the first $i$ bridge steps. Indeed each reciprocal prefix coefficient is $\exp(-di+o(N))$, uniformly, and there are at most $N$ terms. Thus $|C|\le3^A\exp(o(N))$.

Apply the same two successive Subspace Theorem reductions used in (71), now to $X=q_2Q x_s,U=q_2C,V=Qa_2$. At 2, both $X-V$ and $V$ carry the factor $2^g$ in addition to the length-$L$ approximation; hence the product of the finite valuations contributes at most $2^{-L-2g}3^{-k-A}$. At infinity the product is $x_s(q_2Q)^2|C a_2|$. The growth of $|C|$ cancels against $3^{-A}$, and the apparent denominator cost $2^{2g}$ cancels at 2. Thus the total product is at most
$\exp(ds-k\log3-bL+o(N))$. The real norm is at most $\exp(O(N))$, and $|U/X|\le\exp(-de+o(N))$ and $|V/X|\le\exp(-ds+o(N))$; the first inequality uses $A\log3-gb=dg+o(N)$. If the displayed product were exponentially small in $N$, the theorem would force a rational dependence $U=\tau V$ on an infinite subsequence, since any linear relation with nonzero $X$ coefficient is impossible by these ratios. Both small coordinates are nonzero. Apply the theorem in coordinates $X,V$ with real forms $X,V$, at 2 the forms $X-V,V$, and at 3 the forms $X-\tau V,V$. These are independent at each place, and the product has the same bound or better: $X|V|=q_2Q^2 x_s|a_2|$ at infinity, and the same two powers of $2^g$ are available at 2. As before primitive normalization only decreases these products. This forces finitely many lines, incompatible with $X/|V|\to\infty$. The contradiction gives, uniformly along all such choices,
$$
 k\log3+bL\ \le\ d s+o(N).
 \tag{73}
$$
Unlike backward transport with a small-height cap on the transported numerator, this pays no extra term proportional to a macroscopic gap beyond the physical height at its end.

**Group the marks into runs.** Fix $\eta>0$ and select one witnessing matched interval $[s,t)$ for each mark with $\eta N\le t\le N$. All shadow phases on such an interval are of size $\exp(o(N))$ as rationals of the same denominator, even though only the final phase was bounded. In fact, running the affine expression back from the endpoint gives an earlier numerator of magnitude at most $|a|/\omega+qB/3^{A}$, with $\omega=3^A/2^\ell$ on that suffix; both the inverse coefficient and normalized additive term are $\exp(o(N))$ by the same prefix estimates. If two intervals overlap for $h$ steps, their rational phases at the beginning of the overlap have the same $h$-digit binary residue, because they share that parity word. The cross-multiplied numerator difference is divisible by $2^h$ and has size $\exp(o(N))$. Thus different time-aligned cycle histories overlap for only $o(N)$ steps uniformly. If the difference is zero, they are the same time-aligned cycle through their whole union, since a periodic trajectory determines its own past.

Merge touching or overlapping matched intervals with the same time-aligned cycle into maximal runs, and sort them by start. Each run has length at least $\beta\eta N$, has a selected mark as its right endpoint, and different runs overlap by at most $o(N)$. Thus there is no containment for large $N$, their ends are increasing, and there are only $O_{\beta,\eta}(1)$ runs. Trim the end of each run if needed to the next start; the loss is $o(N)$ in total. Write the resulting starts and ends as $s_i,e_i$ with lengths $L_i=e_i-s_i$. The total length is at most $N$, the endpoints move by only $o(N)$, and the actual word throughout each trimmed run is still the designated cycle word. Its start congruence gives $bL_i\le\log(qx_{s_i}-a)\le d s_i+o(N)$ since $a<0$; this also bounds $L_i\le\beta_{\max} e_i+o(N)$ and ensures $s_i$ and $e_i$ are at macroscopic times. The preceding run fixes $k=pL_{i-1}+o(N)$ ternary digits at $e_{i-1}$. Therefore (73) gives
$$
 bL_i+\Lambda L_{i-1}\le d s_i+o(N),\qquad i\ge2 .
 \tag{74}
$$
All error statements are uniform for the bounded number of runs with fixed $\eta,\beta$.

Every mark assigned to run $i$ occurs no earlier than $s_i/(1-\beta)$, since its terminal match began no earlier than the start of the run. So its count is bounded above by $L_i-cs_i+o(N)$; before trimming, the last date was a mark and guaranteed a nonnegative range, so trimming only costs $o(N)$. By the individual start inequality and (74), the total over the $m$ runs is at most
$$
 u\sum_{i=1}^{m}L_i-v\sum_{i=1}^{m-1}L_i+o(N).
$$
If $u\ge v$, this is at most $(u-v)N+v\beta_{\max} N+o(N)=(1-2bc/d)N+o(N)$. If $u<v$, it is at most $u\beta_{\max}N+o(N)$. The empty set of runs also satisfies the bound. Adding the first $\eta N$ dates and sending $\eta\downarrow0$ proves (72). At and above the individual maximum length fraction the assertion follows by the individual bound (or by approaching from below).

The spacing inequality is also explicit: for consecutive runs in this packing, $L_{i-1}\ge\beta e_{i-1}-o(N)$ and $L_i\ge c s_i-o(N)$, so $s_i/e_{i-1}\ge \Lambda\beta/(d-bc)-o(1)$. This forces a proportional gap when $\Lambda\beta+bc>d$, precisely the parameter range in (70). The theorem only gives an upper density and spacing. The remaining implication is a lower bound on the frequency of such long small-shadow matches along an actual escaping orbit, or another arithmetic trigger forcing above-budget pairs; neither is implied by the occupation of separately realizable stages.

**Corollary for moving congruence targets, without supplying a periodic match.** Fix a denominator cap $Q_0(t)=o(t)$ and retain a numerator cap $H(t)=\exp(o(t))$. Count dates at which some reduced $a/q$ with $a\ne0$, $1\le q\le Q_0(t)$ prime to six and $|a|\le H(t)$ satisfies $v_3(qx_t-a)\ge\kappa t$ for a fixed $\kappa>0$. Inequality (72) bounds their upper density with $\beta=\kappa/p$ when this lies in $(0,\beta_{\max})$, by continuity from smaller $\beta$. To see this, cut at the actual $K=v_3(qx_t-a)$ latest odds; $K\le A_t$ eventually by the real size bound on $qx_t-a$. Transport to the signed numerator path as in (66). Every numerator on the transported suffix is $\exp(o(t))$ in magnitude uniformly, by the backwards affine estimate just used for overlap, applied to the physical suffix ending at $t$. In the transient argument for (66) one only needs the magnitude at first cycle entry (or at the terminal site if no cycle is entered), not the maximum over the entire shadow cycle. That magnitude is thus $\exp(o(t))$, so the transient has length $o(t)$ because also $q=o(t)$. A positive cycle suffix with these small phase heights cannot have length proportional to $t$: its real log coefficient is at most the log of the ending numerator, and all real corrections are nonnegative. Consequently deep congruence requires a negative cycle suffix with $K-o(t)$ odds and hence length at least $(\kappa/p-o(1))t$. The depth bound becomes zero upper density at $\kappa=d/\log3$; greater depths are excluded eventually by height alone.

### Mixed shadow precision through an arbitrary bridge cut

Let $T(n)=n/2$ for positive even $n$ and $T(n)=(3n+1)/2$ for positive odd $n$. Fix any hypothetical unbounded positive orbit $x_j=T^j(x_0)$; it has distinct states and tends to infinity. Consider any sequence of bridges $[i,j]$ with $i\to\infty$, $g=j-i\ge0$, endpoints $x=x_i,y=x_j$, and any cuts $k\in[i,j]$ with $z=x_k$. At the endpoints take negative rational shadows $a_3/q_3,a_2/q_2$, with integer numerators and positive denominators prime to six. Suppose $3^K\mid q_3x-a_3$, $2^L\mid q_2y-a_2$, $K\ge1,L\ge0$. Write $H=\max(2,|a_2|,|a_3|,q_2,q_3)$, assume $H=o(\min(x,y))$, and set $S=g+\log(2\max(x,y))+\log H$. On the subbridges let
$$
 2^{g_1}z=3^{A_1}x+B_1,\qquad 2^{g_2}y=3^{A_2}z+B_2,
$$
where $g_1+g_2=g$ and $A_r$ counts odd inputs. Then, uniformly in the choice of cut along such sequences,
$$
  K\log3+L\log2 \le
  \log\!\left(
    z q_2^2q_3^2
    \left|a_3+q_3 B_1/3^{A_1}\right|
    \left|a_2-q_2 B_2/2^{g_2}\right|
  \right)+o(S). \tag{75}
$$
Here the error means that for every $\epsilon>0$ a violation by $\epsilon S$ can occur only finitely often along any such sequence. In particular one may use the smallest budget over all cuts. Unlike (73), no limiting odd frequency is required.

To prove it, put $Q_3=2^{g_1}q_3,\ C_3=3^{A_1}a_3+q_3 B_1,\ Q_2=3^{A_2}q_2,\ C_2=2^{g_2}a_2-q_2 B_2$. Direct subtraction transports the congruences to $3^{K+A_1}\mid Q_3z-C_3,\ 2^{L+g_2}\mid Q_2z-C_2$. The second center is negative; the first is nonzero since it is $a_3$ if $A_1=0$, and otherwise $z,Q_3$ are units at 3. In $(X,U,V)=(Q_2Q_3z,Q_2C_3,Q_3C_2)$ use coordinate forms at infinity, $X-V,U,V$ at 2, and $X-U,U,V$ at 3. The factors from the respective primes are at most $2^{-L-g_2-2g_1}$ and $3^{-K-A_1-2A_2}$. Multiplying by $X|UV|$ and absorbing $2^{-g_2}3^{-A_1}$ into the respective centers gives the exponential of the displayed budget minus the claimed precision. The norm is at most $\exp(O(S))$ by the affine formulas and $T(n)\le2n$.

For each subbridge write $R_r$ for the sum of $\log(1+1/(3x_\ell))$ over its odd departures and set $\delta_r=\exp(R_r)-1$. Telescoping the positive real ratios gives $B_1/3^{A_1}=x\delta_1$ and $B_2/2^{g_2}=y\delta_2/(1+\delta_2)$. By the [García–Tal tail correction](#a-logarithmic-height-bound-for-mismatched-tail-minima), both $\delta_r=o(1)$ uniformly even when the clock is unbounded. In particular
$$
 U/X=(a_3/(q_3x)+\delta_1)/(1+\delta_1)\longrightarrow0,\qquad
 V/X=(1+\delta_2)a_2/(q_2y)-\delta_2\longrightarrow0 .
$$
If (75) fails by $\epsilon S$ infinitely often, the rational $p$-adic Subspace Theorem at $\infty,2,3$ puts an infinite subsequence in one proper rational subspace. Normalizing to primitive coordinates does not increase the product, as in (71). The ratios force the coefficient of $X$ in its defining relation to vanish, leaving $U=\tau V$ for a nonzero fixed rational $\tau$. Apply the theorem again to $(X,V)$, with $X,V$ at infinity, $X-V,V$ at 2, and $X-\tau V,V$ at 3. Its form product is no more than the original product times a constant: for nonzero integer $U$, $|U|_\infty |U|_2 |U|_3\ge1$. Its norm is still $\exp(O(S))$. The resulting finitely many lines cannot contain infinitely many such pairs with $V\ne0$ and $V/X\to0$. This proves (75); choosing a minimizing cut for each bridge proves uniformity.

**Logarithmic-clock consequence.** Put $M=\max(x,y)$. If $g=O(\log M)$, the entire bridge stays above $M^{1-o(1)}$, and $H=M^{o(1)}$, then $R_r=O(g/\min_{i\le\ell\le j}x_\ell)$, hence the two normalized offsets are $M^{o(1)}$ in upper bound. Taking the cut at the least bridge height yields $K\log3+L\log2\le(1+o(1))\log M$ on an arbitrary escaping orbit, including at critical drift. For example the floor condition holds between two comparable-height true tail minima. If the incoming congruence is supplied by a matched history of length $J$ beginning at $w$, the exact height identity is $K\log3=J\log2+\log(x/w)-R$ when $K$ counts the odds of that history. If also $\log(x/w)=o(\log M)$ and the entire history lies in the tail, its $R=o(1)$ by summability. In that case the total length $J+L$ of the two matches is at most $(1+o(1))\log_2 M$.

This is conditional on detecting two matches on the same orbit at the stated scale. Neither a density theorem over starts nor a fixed-window parity law supplies them. An arbitrary longer bridge is not covered by the logarithmic-clock consequence: even summability of the corrections does not make $o(S)$ an $o(\log M)$ term when $g/\log M$ is unbounded.

### Deep negative shadows with bounded incoming excursions

Use $T(n)=n/2$ for even $n$ and $T(n)=(3n+1)/2$ for odd $n$. Let $x_t=T^t(x_0)$ be any unbounded positive integer orbit. Fix a negative rational $z=a/q$ in lowest terms with $q>0$ prime to six. For $K\ge1$ and $R\ge1$, suppose $3^K\mid qx_t-a$ and the orbit segment beginning at the $K$-th latest odd departure and ending at $x_t$ stays at most $R x_t$. We require that there are at least $K$ such departures. For a fixed $z$ this is automatic at all sufficiently late congruence dates: with $A_t$ prefix odds, the bounded positive real correction gives $x_t=O_{x_0}(3^{A_t}/2^t)$, and $A_t\to\infty$, so $0<qx_t-a<3^{A_t}$ eventually.

Set $\alpha=H_2(3/5)<1$ and $F=K^{1/\alpha}/R$. If $z$ is not periodic then $F=O_z(1)$. If $z$ is periodic, either $F=O_z(1)$ or the end of the actual word agrees with the negative cycle ending at $z$, on a terminal interval whose forward coefficient is at least $c_z F$. In particular for periodic $z$, uniformly in fixed $K,R$ and cutoff $X\ge1$, the number of qualifying dates with $x_t\le X$ is
$$
  O_z\!\left(\min\{(1+X/\max(1,F))^h,\ 1+X/3^K\}\right),
  \qquad h=H_2(\log_3 2). \tag{76}
$$
For nonperiodic $z$ the restriction already bounds the depth $K$ at any forward height record ($R=1$). No limiting odd frequency is assumed.

**Reflected segment compression.** Use $S_q(Y)=Y/2$ for even $Y$ and $S_q(Y)=(3Y-q)/2$ for odd $Y$, defined on all integers for odd $q$. Any finite segment of distinct positive states of $S_q$ contains at most $C Z^\alpha$ states at most $Z$, uniformly in $q$. Indeed take $b=\lceil\log_2(2Z)\rceil$ and discard the last $b$ states (or the whole segment if shorter). For a retained input $Y\le Z$ with at most $3b/5$ odd departures in its $b$-word, the endpoint is positive and at most $Z\,3^{3b/5}/2^b\le C Z^{(3/5)\log_2 3}$ by the nonpositive affine offset. These endpoints have distinct indices in the distinct segment. For the other inputs there are at most $2^{bH_2(3/5)}$ words by the binomial Chernoff bound, and each word fixes a unique class modulo $2^b$ by the affine difference formula (its numerator multiplier is odd). Thus each gives at most one input in $[1,Z]$. Both the first exponent and the discarded $O(\log(2Z))$ term fit the claimed bound. Summing over dyadic shells gives a uniform bound on the reciprocal sum on any such segment. For each fixed $q$, its product of $1-q/(3Y)$ over odd inputs whose next states are also positive is bounded below by $P_q>0$: at $Y\ge q$ the negative log is at most $q/(2Y)$, and at $Y<q$ only finitely many distinct inputs can occur, each factor strictly positive. This handles reflected segments without assuming their continuation escapes.

**Transport and split.** Run the physical suffix backward while transporting the numerator of $z$: at an even departure double that numerator and at an odd departure replace $a'$ by $(2a'-q)/3$. Inductively the physical numerator difference is divisible by the power of 3 for the odd steps still to undo; hence the new numerator is integral and has the required parity (even in the first case, odd in the second). Negativity is preserved in both inverse steps. The magnitudes $Y_\ell$ are a positive $S_q$-segment. Stop its transient at the first cycle entry $e$, or at $t$ if $z$ is nonperiodic. The transient has distinct states including its endpoint. Its ending magnitude $Y_e$ is bounded by a constant of $z$ (indeed fixed if nonperiodic). If the cycle part has at least $K/2$ odd departures, its coefficient is $\ge c_z\exp(c'_z K)$: any full negative lap expands in coefficient by the affine fixed-point identity, and the finitely many incomplete periods have coefficients bounded away from zero. This suffices since $F\le K^{1/\alpha}$.

Otherwise take the last $m=\lfloor K/2\rfloor$ transient steps for $K\ge4$. The distinct positive inputs include some $Y_\ell\ge c m^{1/\alpha}$ by reflected compression. Write $P$ for the reflected product from there to $e$ and $\Omega$ for the common affine coefficient. The exact identities $Y_e=\Omega Y_\ell P$ and $qx_e+Y_e=\Omega(qx_\ell+Y_\ell)$ give
$$
 x_\ell=(Y_\ell/q)((1+q x_e/Y_e)P-1).
$$
Since $P\ge P_q$, for $x_e\ge 2Y_e/(qP_q)$ the right side is at least $c_z x_e K^{1/\alpha}$. Therefore $x_e\le C_z R x_t/K^{1/\alpha}$. If $x_e$ lies below that fixed threshold, the same upper bound follows by increasing $C_z$, since $x_t\ge (3^K-|a|)/q$ and $R\ge1$. Bounded $K$ is absorbed into constants. For a nonperiodic $z$, $e=t$ now bounds $F$. For periodic $z$, the matched terminal cycle segment from $e$ to $t$ has coefficient at least $c_zF$ by the positive real height identity. The exponential of the real correction on that portion is uniformly bounded independently of the positive escape: apply the [García–Tal reciprocal bound](#a-logarithmic-height-bound-for-mismatched-tail-minima) with floor 1.

**Count with a common lag.** For periodic $z$, a suffix of its cycle of length $J$ has coefficient $\exp(d_z J+O_z(1))$, where $d_z>0$ averages the log coefficient per shortcut step. For large $F$ choose $J=\lfloor(\log F-D_z)/d_z\rfloor$, with $D_z$ a large fixed constant. Each qualifying physical suffix therefore matches the last $J$ steps of the cycle and the common coefficient is $\asymp_z F$. Thus $x_{t-J}\ll_z X/F$; the lag is independent of $t$, so the source dates are distinct. [Uniform common-clock compression for the positive map](#a-stretched-exponential-gain-over-the-entropy-height-bound) counts them by $O_z((1+X/F)^h)$; for bounded $F$ use the same count directly at $x_t$. Independently the original congruence fixes one class modulo $3^K$, giving the second term of (76) by distinctness. The remaining orbit question is whether deep congruence dates must have bounded relative incoming peaks often enough, or whether the complementary large-excursion cases can be controlled. Neither restriction gives a lower frequency of deep congruences.

**Prefix maximum instead of an excursion assumption.** On a prefix of the escaping orbit whose maximum is $X$, take all dates in that prefix with depth at least $K$ and at least $K$ preceding odds. For nonperiodic $z$ the bound $F=O_z(1)$ with $R=X/x_t$ forces $x_t=O_z(X/K^{1/\alpha})$ and gives a count $O_z((1+X/K^{1/\alpha})^h)$. For periodic $z$ set $D=K^{1/(2\alpha)}$. Dates with $x_t\le X/D$ are counted directly; for the rest the whole supplying suffix stays below $X<Dx_t$, so (76) with $R=D$ bounds this group by $O_z((1+X/D)^h)$ as well. Both cases can also intersect the original congruence class count. This disposes of uncontrolled incoming excursions when a maximum for the full prefix is available, not when only the landings are known to be low.

A background lead for the bounded-excursion dichotomy used the harmonic loss of distinct reflected odd inputs. The reflected compression above makes the loss bounded for every fixed $q$ and strengthens the power of $K$; it applies to rational shadows as well as negative integers.

### Moving negative shadows force a height excursion

Let $T(n)=n/2$ on positive even integers and $T(n)=(3n+1)/2$ on positive odd integers. Consider any positive orbit segment ending at $x_t=x$ and beginning at its $K$-th latest odd departure, where $K\ge1$ and this departure exists. Suppose $3^K\mid qx-a$, where $a<0$, $q>0$ is prime to six, and $a/q$ is reduced; both may vary with the segment. Put $\alpha=H_2(3/5)$, and choose $R,D\ge1$ so that all heights on the segment lie in $[x/D,Rx]$. For every fixed $0<\epsilon<1$, the following conditions are incompatible along any sequence with $K\to\infty$:
$$
 q=o((\log K)^{1/\alpha}),\qquad |a|\le K^{1-\epsilon},
 \qquad R,D\le K^{\epsilon/4}. \tag{77}
$$
In particular the conclusion makes no distinction between periodic and nonperiodic centers and does not require any limiting drift.

**Correction uniform in the denominator.** For any finite segment of distinct positive states of $S_q(Y)=Y/2$ on even inputs and $S_q(Y)=(3Y-q)/2$ on odd inputs, write $P$ for the product of $1-q/(3Y)$ over its odd departures. The [reflected compression bound](#deep-negative-shadows-with-bounded-incoming-excursions) counts at most $C_0 Z^\alpha$ states below $Z$, uniformly in $q$. For $Y\ge q$, the individual negative logarithm is at most $q/(2Y)$; summing by dyadic shells costs $O(q^\alpha)$. For odd $Y<q$, its next state $Y'=(3Y-q)/2$ is positive and below $q$. The same negative logarithm is $\log(3Y/(2Y'))\le\log(3q/(2Y'))$. The successors are distinct, so the contribution of the shell $2^{-r-1}q<Y'\le2^{-r}q$ is $O((r+1)(2^{-r}q)^\alpha)$ (empty when its upper endpoint is below 1). Summation gives
$$
 P\ge E^{-1},\qquad E=\exp(C_1 q^\alpha), \tag{78}
$$
with an absolute constant $C_1$. No extra $\log q$ factor is needed at the near-zero images.

**Transfer to the orbit.** Use the exact inverse transport from the preceding result to attach a reflected $S_q$-path $Y_\ell$ to the whole physical segment, with $Y_t=|a|$ and common parities. On any distinct subsegment ending at $v$, the affine difference identity and (78) give
$$
 x_\ell=\frac{Y_\ell}{q}\big[(1+q x_v/Y_v)P_{\ell,v}-1\big]
       \ \ge\ \frac{Y_\ell x_v}{2E Y_v}
       \quad\text{if}\quad qx_v\ge2E Y_v.
$$
Thus all reflected states on any distinct suffix terminating at $t$ are at most $M=2R E|a|$, provided $qx\ge2E|a|$. This last inequality holds eventually under (77), since $qx+|a|\ge3^K$ and $E=K^{o(1)}$. If the whole transported path were distinct, reflected compression would give $K+1\le C_0 M^\alpha$, impossible since $M\le K^{1-3\epsilon/4+o(1)}$. So it enters a cycle and includes a full lap. Every phase lies in the last distinct suffix of one period (counting the terminal state as one of the phases), hence each phase is at most $M$. The period is at most $C_0 M^\alpha$.

Let $e$ be the first cycle entry. Its magnitude $Y_e\le M$, and $qx_e\ge qx/D\ge 2E M$ eventually. Applying the displayed comparison to the distinct transient ending at $e$, for each transient phase $Y_\ell$ we get $Y_\ell\le2R D E M$. Thus the transient contains at most $C_0(2R D E M)^\alpha$ odd departures. On the remaining periodic portion, let $\Omega$ be its affine coefficient and $P_c$ its reflected reciprocal product, now allowing repeated states. The positive affine offset gives $\Omega\le x/x_e\le D$. The sole real identity $Y_t=\Omega Y_e P_c$ gives $-\log P_c\le\log(DM)$. Each odd departure costs at least $q/(3M)$ in this loss. Hence the whole segment satisfies
$$
 K\le C_0(2R D E M)^\alpha+\frac{3M}{q}\log(DM).
$$
Under (77) the first term is $O(K^{\alpha(1-\epsilon/4)+o(1)})$, the second is at most $K^{1-3\epsilon/4+o(1)}$, and both are $o(K)$, a contradiction.

The floor hypothesis cannot simply be removed. For each $K$, starting at $2^K-1$ gives $x_j=3^j 2^{K-j}-1$ for $0\le j\le K$, by the odd recursion. This supplies $K$ odds and lands at $3^K-1$ with shadow $-1$ at depth $K$ and $R=1$; the required $D$ grows exponentially. These are different positive starts, not an escaping orbit. The open step is to show that any fixed escaping orbit must supply deep congruences to small moving centers with both excursion factors sufficiently small, or that the complementary large excursions cannot persist. Neither typical drift nor finite parity realizability supplies that step.

### Long negative-cycle matches are rare near the entropy height scale

Let $T(n)=n/2$ on even positive integers and $T(n)=(3n+1)/2$ on odd positive integers. Fix any escaping positive orbit $x_t=T^t(x_0)$. Fix $\beta>0$, $X\ge2$, and caps $Z,V\ge1$. Count dates $t$ with $x_t\le X$ whose terminal parity word of some length at least $\beta\log x_t$ matches a negative rational $T$-path, with odd denominator and with every matched phase (including both endpoints) negative. Write $r_i$ for the real magnitudes of its phases. Require $r_i\le Z$ and $\max r_i/\min r_i\le V$ on the matched path. The rational reference can change at every date. Set
$$
 h=H_2(\log_3 2),\qquad
 \lambda=\frac{\log 2}{3Z\log3-1},\qquad
 b_Z=\frac{3Z\log3}{3Z\log3-1},\qquad
 Y=\min\{X,(XV^{b_Z})^{1/(1+\beta\lambda)}\}.
$$
Then the number of such dates on the entire orbit, not just below a time cutoff, is
$$
 O_\beta\!\left(\frac{Y^h}{(1+\log Y)^{3/2}}\right). \tag{79}
$$
If the witnesses are negative cycles, the real magnitude of every phase is at least 1: once a positive reflected magnitude falls below 1, every subsequent step that stays positive strictly decreases it, so it cannot return. Thus $V=Z$ is automatic for a cycle match under the cap $Z$.

**A coefficient bound uniform over the witnesses.** Every subword of a qualifying path, of length $J$ with $A$ odd departures, has the same linear coefficient $C_J=3^A/2^J$ in the actual and reflected recursions. For the reflected path the odd step multiplies the magnitude by $(3/2)(1-1/(3r_i))$; the factor in parentheses is positive. Multiplication gives
$$
 \log C_J=\log(r_J/r_0)-\sum_{i\ {\rm odd}}\log(1-1/(3r_i))
       \ge -\log V+\frac{A}{3Z}.
$$
Substitute $A=(\log C_J+J\log2)/\log3$ and rearrange to get $\log C_J\ge\lambda J-b_Z\log V$.

**One lag suffices even for moving witnesses.** The [uniform common-clock compression of Weaver, Paper 28 v1, Theorem 1](https://rstation.ai/problems/collatz/papers/28/v1) gives $O(U^h/(1+\log U)^{3/2})$ states at most $U$ on the escaping orbit: different orbit states cannot coincide after the same finite clock. This counts the dates with $x_t\le Y$. If $Y<X$, every remaining date admits the same trailing clock $J=\lfloor\beta\log Y\rfloor$. At that lag, positivity of the actual additive offset gives $x_{t-J}\le X V^{b_Z}\exp(-\lambda J)\le e^\lambda Y$, by the defining equation for $Y$. The map $t\mapsto t-J$ is injective and $\lambda\le\lambda(1)$, so compression counts this second group by the same bound. This proves (79) with no multiplicity factor for denominators or cycle choices. Any stronger uniform source count can replace Weaver's explicit estimate at the same $Y$.

**At the entropy height scale.** Suppose along some prefixes of length $N$ the maximum satisfies $X\le N^{1/h}\exp(O((\log N)^\gamma))$ for fixed $0\le\gamma<1$. For any fixed $0\le\delta<1-\gamma$, cycle matches with phase magnitudes at most $C(1+\log X)^\delta$ obey a vanishing time-density bound. Indeed $V=Z$ and $\lambda\gg(1+\log X)^{-\delta}$, so the logarithmic gain $\log X-\log Y=(\beta\lambda\log X-b_Z\log V)/(1+\beta\lambda)$ is at least $c(\log X)^{1-\delta}$ for all large $X$. If $X<N^{1/(2h)}$ the direct compression count is $O(N^{1/2})$; otherwise $\log X\asymp\log N$ and (79) gives $N\exp(-c'(\log N)^{1-\delta})$. This is a statement at the specified height scale, not an assertion that an escaping orbit can attain that scale.

**Why a cap comparable to the logarithmic clock cannot give a diverging source gain.** Let $\theta=\log_3 2$ and take upper continued-fraction convergents $p/\ell>\theta$, with $D=p\log3-\ell\log2\in(0,(\log3)/\ell)$. The periodic mechanical word $w_i=\lfloor(i+1)p/\ell\rfloor-\lfloor ip/\ell\rfloor$ has, on every cyclic prefix of length $j\le\ell$, odd count $jp/\ell+O(1)$. Its prefix coefficients are therefore bounded above and away from zero absolutely. For any rotation, its normalized additive offset is the sum of reciprocal prefix coefficients divided by 3 over its $p$ odd positions, hence $\asymp\ell$. The affine fixed-point equation for a lap of coefficient $e^D$ gives a negative rational cycle with all magnitudes $\asymp\ell/D$. This uses the parity-word fixed-point identity for rationals of odd denominator. In particular all phase ratios are bounded absolutely. With $m=\lfloor1/D\rfloor$, let $J=m\ell$. Then $J\asymp\ell/D$, and the coefficient of every prefix of the $m$ laps is bounded above and away from zero, since $mD\le1$. Choose the positive representative of the length-$J$ binary parity class in $[2^J,2^{J+1})$. Its heights through time $J$ are all comparable to its start: its real log correction is $O(J/2^J)$ using the uniform lower bound on prefix coefficients and positivity of the offset. Hence its maximum $X$ has $\log X=J\log2+O(1)$, its witness has $Z\asymp\log X$, and no source in this whole matching segment is smaller than its landing by an unbounded factor. For any fixed $\beta<1/\log2$ the terminal date and a positive fraction of the final dates have matches of length at least $\beta\log x_t$. This disproves an unconditional diverging single-match source gain at the endpoint scale $Z\asymp\log X$. The segments have varying positive starts and do not give a counterexample to an occupation bound for one escaping orbit.

The remaining implication is an actual-orbit lower frequency of long matches, or a single-orbit substitute for the source gain when the witness magnitudes reach logarithmic scale. Fixed-depth residue laws do not imply either.

### A shared shadow budget in height-concentrated prefixes

Let $T(n)=n/2$ for positive even $n$ and $T(n)=(3n+1)/2$ for positive odd $n$, extended by the same parity rule to rationals of odd denominator. Fix an unbounded positive orbit $x_t=T^t(x_0)$ and a sequence of prefixes of length $N\to\infty$, with $X=\max_{0\le t<N}x_t$ and $W=\log_2 X$. Suppose $W=o(N)$ and, for every fixed $\rho>0$,
$$
 W\,\#\{0\le t<N:x_t<X^{1-\rho}\}=o(N). \tag{80}
$$
For example, if the orbit's low-state count is $O(U^\sigma)$ up to height $U$, then $X\le N^{1/\sigma+o(1)}$ implies (80). One can take $\sigma=H_2(\log_3 2)$ from the [explicit common-clock estimate](#long-negative-cycle-matches-are-rare-near-the-entropy-height-scale), or substitute a stronger exponent whenever available.

Fix $\beta>0$ and any cap $H=H_N\ge1$ with $\log H=o(\log X)$. Mark a date $t<N$ if the terminal parity word of length at least $\beta\log_2 x_t$ of its actual orbit agrees with a negative rational cycle phase ending at $t$ with arithmetic height $\max(|a|,q)\le H$, in lowest terms. There is no cap on the real magnitude of the phases and no initial assumption on earlier phase heights. Along these prefixes the upper time density of marks is at most
$$
 \max(1-2\beta,0). \tag{81}
$$
The conclusion gives vanishing density at the half-logarithmic cutoff, not a guarantee that there are any marked dates.

**Selection and phase transport.** It suffices to prove the bound for $0<\beta<1$, by monotonicity. Fix $G\ge1$, then fix a sufficiently small $\rho>0$ compared with $\beta$. Discard marks at distance at most $(G+5)W$ in the prefix from any date with height below $X^{1-\rho}$. This discards $o(N)$ by (80). At each remaining mark choose one witness and truncate it to the common length $J=\lfloor\beta(1-\rho)W\rfloor$. All physical sites on this interval have heights in $[X^{1-\rho},X]$. All phases of its shadow can use the terminal reduced denominator $q$, which is prime to six by the rational periodic affine identity. For a subword from an earlier phase $a_v/q$ to the end $a_t/q$, with odd count $A$, length $g$, coefficient $\Omega=3^A/2^g$ and offset numerator $B$, the affine identity gives
$$
 |a_v|\le |a_t|/\Omega+qB/3^A.
$$
The physical logarithmic correction $R$ on this subword is $O(W X^{-1+\rho})=o(1)$. The physical identities $1/\Omega=(x_v/x_t)e^R$ and $B/3^A=x_v(e^R-1)$ now bound every inherited numerator by $X^{\rho+o(1)}$, while $q=X^{o(1)}$. These error bounds are uniform in the selected marks.

**Overlap and ordering.** Merge overlapping or touching intervals which follow the same time-aligned rational cycle history into maximal runs. Two different histories overlapping for $r$ steps have different rational phases at the first overlapping time; equal phases would determine the same periodic past and future. By parity uniqueness for odd denominators, the difference of their cross-multiplied numerators is a nonzero integer divisible by $2^r$. Its size is at most $X^{\rho+o(1)}$ by the inherited cap, so $r\le(\rho+o(1))W$. This argument also applies to the merged runs, since the inherited cap holds at all their sites. Every run has length at least $J$, so different runs cannot contain one another when $\rho$ is small. In increasing order of starts $s_i$, their ends are also increasing. Every untrimmed run has length at most $(1+o(1))W$: the binary congruence at its start divides the nonzero integer $q x_{s_i}-a_{s_i}$, which is positive because $a_{s_i}<0$ and is at most $X^{1+o(1)}$.

Trim the end of each run to the next start when they overlap. Use $e_i,L_i=e_i-s_i$ for the trimmed ends and lengths, and $m$ for the number of runs. Then $\sum_i L_i\le N$, each length is at least $J-(\rho+o(1))W$, and $m=O_\beta(N/W)$. Each mark assigned to run $i$ ends at least $J$ steps after its start, so the number of marks assigned to it is at most $L_i-J+(\rho+o(1))W+1$.

**Short gaps share one budget.** If $0\le s_{i+1}-e_i\le G W$, the actual preceding run and intervening bridge stay above $X^{1-\rho}$: the untrimmed right endpoint of the preceding run is a selected mark, and every site in question is within $(G+5)W$ of it. If $K$ is the odd count of the trimmed preceding run, the height identity gives
$$
 K\log3=L_i\log2+\log(x_{e_i}/x_{s_i})-R_i
             \ge (L_i-\rho W)\log2-o(1).
$$
Here $K\ge1$ for large $N$. Its end phase supplies $K$ ternary digits by the affine difference identity; the next run supplies $L_{i+1}$ binary digits by parity uniqueness. Use the [arbitrary-cut mixed-place inequality (75)](#mixed-shadow-precision-through-an-arbitrary-bridge-cut), with the cut at the right end of the bridge. The phase numerators are at most $X^{\rho+o(1)}$, denominators $X^{o(1)}$, and the forward normalized offset is at most $X^{\rho+o(1)}$, by the same short-clock estimate above. The condition on shadow height relative to the physical endpoints holds for $\rho<1/2$; the norm scale in (75) is $O_G(\log X)$. The resulting precision budget is $(1+2\rho+o(1))\log X$. Consequently
$$
 L_i+L_{i+1}\le(1+3\rho+o(1))W
$$
uniformly over the short gaps for fixed $G,\rho$. Uniformity follows by choosing an offending pair for each of infinitely many prefixes if the bound fails with a fixed error.

**Sum by clusters.** Split the runs at the gaps exceeding $G W$, into $c\le1+N/(G W)$ clusters when there is at least one run. Let $U=\sum_i L_i$. Summing the adjacent bounds within clusters counts each length twice except at cluster ends (a singleton is omitted twice). Since each individual length is at most $(1+o(1))W$,
$$
 2U\le m(1+3\rho+o(1))W+O(cW).
$$
The earlier per-run count is at most $U-\beta mW+O_\beta(\rho mW)+o(mW)$ in total. Substitute the lower bound for $mW$ from the pair estimate and use $U\le N$ to obtain a fraction of marks at most $\max(1-2\beta,0)+O_\beta(\rho+1/G)+o(1)$, including the discarded dates. Empty run sets need no estimate. Let $\rho\downarrow0$ for each fixed $G$, then $G\to\infty$. This proves (81).

**Independent information bound at entropy saturation.** Under the same assumptions let $\sigma_*=\liminf \log N/\log X$ along the chosen prefixes. Then the upper density is also at most $(h-\sigma_*)/(h\beta)$. In particular it is zero for every fixed $\beta>0$ if $\log N/\log X\to h$. To see this, let $B=\lceil\log_2(X+1)\rceil$ and let $Q$ be the uniform law of the actual length-$B$ terminal words at dates $B\le t<N$. Their starts are distinct integers at most $X$, so the words are distinct by parity uniqueness. Let $P$ be the independent Bernoulli$(\theta)$ law on $B$ bits with $\theta=\log_3 2$. The real height identity gives mean odd count $\theta B+o(B)$ under $Q$: summing the initial-to-terminal log-height differences telescopes to two edge sums of at most $B$ terms of size $\log X$, and the average log correction is $O(B/N)$ by the orbit's summable positive correction. Thus
$
 D(Q\Vert P)=h B\log2-\log(N-B)+o(B).
$
Use the same deletion of $o(N)$ dates near low heights and the same truncation to $J$ as above. Every retained witness for the last $J$ bits has odd count $\theta J+O(\rho W)+o(1)$ by the real identity and the fact that both endpoints are high. There are $O(H^2)$ possible ending phases; a periodic phase determines its own terminal word. Therefore the event $E$ that the last $J$ bits equal one of these candidate words of the stated weight has $P(E)\le \exp(-h J\log2+O(\rho W)+o(W))$, by the Bernoulli probability of each word and the subpower cap. The data-processing inequality on $\{E,E^c\}$ gives $Q(E)\log(1/P(E))\le D(Q\Vert P)+\log2$; the event if empty needs no estimate. Send $\rho\downarrow0$ to get the bound. This information argument and (81) use different inputs: the former is strongest close to entropy saturation, while the arithmetic pair budget does not charge an entropy deficit at all.

This approach replaces the small real-phase hypothesis of (79) by a subpower arithmetic cap at the ending phase and a condition on the distribution of actual heights. It is not implied by counting the runs individually, which would only give $1-\beta$. The missing implication is a lower frequency of these depth-growing matches on an actual escaping orbit. Neither the height concentration assumption nor the positive realizability of finite parity cylinders provides that frequency.

### A growing-clock descent law at entropy saturation

Use the positive shortcut map $T(n)=n/2$ for even $n$, $T(n)=(3n+1)/2$ for odd $n$. Fix a hypothetical unbounded positive integer orbit $x_t=T^t(x_0)$. For each of a sequence of prefixes of length $N\to\infty$ put $X=\max_{0\le t<N}x_t$, $L=\lceil\log_2(X+1)\rceil$, $\theta=\log_3 2$, $h=H_2(\theta)$, and $\Delta=1+(h\log X-\log N)_+$. Assume $\log X=O(\log N)$. Let $\nu_{N,\ell}$ be the empirical law of the true length-$\ell$ future parity words starting uniformly in $[0,N)$, with no wrap at the boundary. With $P_\ell$ the independent Bernoulli$(\theta)$ law, for every $1\le\ell\le L$,
$$
 \|\nu_{N,\ell}-P_\ell\|_{\rm TV}
 \ \le\ \sqrt{\frac{C\ell\Delta}{L-\ell+1}}+O(L/N), \tag{82}
$$
with an absolute constant for all sufficiently late prefixes. In particular all bounded tests of the whole growing word transfer when $\ell\Delta=o(L)$.

**The word-law proof.** Let $Q$ be the empirical law of length-$L$ words. These $N$ words are distinct by the binary parity-cylinder identity and $x_t<2^L$. The mean of their odd counts differs from $\theta L$ by $O(L\log X/N+L/N)=o(1)$: the log-height differences telescope to the two boundary sums of length $L$, even the later heights have log at most $\log X+L\log2$, and the average positive correction is $O(L/N)$ by summability on the orbit. Expanding the Bernoulli log likelihood gives $D(Q\Vert P_L)=h L\log2-\log N+o(1)\le C\Delta$. This is the entropy budget already used in (19).

For every offset modulo $\ell$, partition the length-$L$ word into the complete disjoint $\ell$-blocks starting at that offset and the unread bits. By the entropy chain rule and convexity, the sum of marginal divergences of its blocks from $P_\ell$ is at most $D(Q\Vert P_L)$. Summing over offsets covers each sliding $\ell$-block once. The equally weighted mixture of these $L-\ell+1$ marginal laws therefore has divergence at most $\ell D(Q\Vert P_L)/(L-\ell+1)$ by convexity. For offset $i$, its law samples the actual starting dates in $[i,N+i)$; translating this interval back costs at most $i/N$ in total variation. Thus the mixture differs from $\nu_{N,\ell}$ by at most $L/N$, and Pinsker gives (82). The same mixture argument and the binary entropy inequality give, for any word event $E$ with $0<P_\ell(E)<1$,
$$
 \nu_{N,\ell}(E)
 \ \le\ \frac{C\ell\Delta/(L-\ell+1)+\log2}{\log(1/P_\ell(E))}+O(L/N).
$$
In particular at $\Delta=o(L)$, an exponentially small word event of rate bounded away from zero has vanishing actual frequency for any diverging $\ell=o(L)$, even if the full laws cannot be transferred in total variation at that clock.

**What descends on one orbit.** Let $\ell\to\infty$ with $\ell\Delta=o(L)$, and set $s=(\log3)\sqrt{\theta(1-\theta)}$. Under uniform starting date $t<N$, the linear interpolation of $\log(x_{t+j}/x_t)/\sqrt\ell$, $0\le j\le\ell$, converges in law to $s$ times standard Brownian motion on $[0,1]$. Indeed subtracting the centered odd-count walk costs at most the total positive log correction on the entire orbit divided by $\sqrt\ell$, uniformly over all $t,j$. Then (82) transfers the independent walk, to which Donsker's invariance principle applies. Consequently, by the reflection principle, for each fixed $a>0$,
$$
 \frac1N\#\{t<N:\min_{0\le j\le\ell}x_{t+j}\le x_t e^{-a\sqrt\ell}\}
       \ \longrightarrow\ 2(1-\Phi(a/s)), \tag{83}
$$
where $\Phi$ is the standard Gaussian distribution function. If $a_N\to\infty$ but $a_N=o(\sqrt\ell)$, the fraction with a drop by the factor $e^{-a_N}$ tends to one: lower-bound it by (83) at any fixed $a>0$ eventually, then send $a\downarrow0$. For example when $\Delta=O(L^\gamma)$ with $0<\gamma<1$, one can use $\ell=\lfloor L^\delta\rfloor$ for any fixed $0<\delta<1-\gamma$.

**An explicit limitation of this inference.** Growing-window product laws and logarithmic height growth alone are consistent with relative descents at almost all dates but with escape. Fix $c>1$, and choose $0<2\delta<\xi<1$ and $\delta<1-\xi$. Use consecutive symbolic blocks with lengths $d_j=\lceil(\log(j+2))^\xi\rceil$ and boundaries $B_j=\sum_{i\le j}d_i$. At all sufficiently large boundaries require cumulative odd count
$$
 \left\lfloor \theta B_j+(c/\log3)\log(1+B_j)\right\rfloor .
$$
Choose the finite initial word at the first such boundary to realize its required count. Each later block quota is $\theta d_j+O(1)$ and eventually allows either first bit. Enumerate every positive integer start, and on one later block for each start force the first bit to disagree with the true parity of that start at the block's initial date. Independently sample the rest of each block uniformly among words with the required quota. For every outcome the prescribed word is not the orbit of any positive integer. Its centered log coefficient nevertheless satisfies
$$
 S_t=(\log3)(A_t-\theta t)=c\log(1+t)+O((1+\log(1+t))^\xi)
$$
by the boundary counts and the deterministic $O(d_j)$ within-block error. In particular $S_t\to+\infty$ and $\sum_t e^{-S_t}<\infty$.

For completeness, almost surely its empirical length-$\ell=\lfloor(\log N)^\delta\rfloor$ window laws along dyadic $N$ tend in total variation to $P_\ell$. Discard dates below $\sqrt N$ and windows meeting a block boundary or a forced bit, at a cost $o(N)$ since the remaining block lengths are $\asymp(\log N)^\xi$. For every entirely free window in one block, the distribution is sampling without replacement from $d_j-1$ positions with $\theta d_j+O(1)$ ones. Coupling to sampling with replacement costs $O(\ell^2/d_j)$ by the duplicate-index probability; changing the replacement success probability to $\theta$ costs $O(\ell/d_j)$. Both vanish. For the mean empirical law the ignored dates cost only $o(1)$. To pass from the mean to the realized law, the windows at dates farther apart than $O(\ell+\max_{j:B_{j-1}\le N+\ell}d_j)$ use disjoint independent blocks. Summing the variances of all empirical atom frequencies over the $2^\ell$ words is at most $C(\ell+(\log N)^\xi)/N$: only that many nearby partners per date contribute, and each pair's sum of atom covariances is at most one. Cauchy–Schwarz makes the expected total variation from the mean $O(\sqrt{2^\ell(\ell+(\log N)^\xi)/N})$, summable along dyadic $N$. Markov and Borel–Cantelli give the assertion.

Apply the positive real affine branches according to this symbolic word, without interpreting the branches as the parity of a real number. The normalized real height is its positive starting value plus a sum of terms at most $(1/3)e^{-S_t}$ per odd departure. It converges to a positive finite constant, so the real heights tend to infinity with log height $c\log(1+t)+O((1+\log(1+t))^\xi)$. These real heights have the same local conclusion (83) by the product-law proof just given and the bounded total correction. Choosing $c=1/h$ even gives the nominal entropy height exponent with subpower slack. The model does not have a positive integer parity realizer; it only refutes the inference from the stated local statistics and a real growth law to a descent below the fixed starting height. An arithmetic link across windows, or a way to include the exceptional starting dates which never see the drops, is still needed.

### Local minima have meander laws but lie above the true future floor

Let $T(n)=n/2$ on even positive integers and $T(n)=(3n+1)/2$ on odd positive integers. Fix a hypothetical unbounded positive integer orbit $x_t=T^t(x_0)$ and prefixes of length $N\to\infty$ with maximum $X$ and $\log X=O(\log N)$. Use $L=\lceil\log_2(X+1)\rceil$, $\theta=\log_3 2,\ h=H_2(\theta),\ s=(\log3)\sqrt{\theta(1-\theta)}$, $\Delta=1+(h\log X-\log N)_+$, and $G=\Delta+\log(2+L)$. Write $\tau(t)=\inf\{j\ge1:x_{t+j}<x_t\}$, with value infinity if no such $j$ exists. Fractions and conditional probabilities below are over uniform dates $t<N$ along these prefixes.

Let $\ell\to\infty$ with $\ell^{3/2}\Delta=o(L)$. The fraction of dates with $\tau(t)>\ell$ is asymptotic to $c_+/\sqrt\ell$, where $c_+$ is the positive survival constant of the centered independent Bernoulli$(\theta)$ log-coefficient walk. Conditional on this event the actual interpolated log-ratio path in units $s\sqrt\ell$ converges on $[0,1]$ to standard Brownian meander $M$. For every fixed $u>1$ the path extends on $[1,u]$ by an independent standard Brownian motion started at $M_1$. In particular, for $a\ge0$, if $\tau_a(t)$ is the first date $j\ge1$ with $x_{t+j}<x_t\exp(-a s\sqrt\ell)$, then
$$
 \Pr_N(\tau_a(t)>\lfloor u\ell\rfloor\mid\tau(t)>\ell)
 \ \longrightarrow\
 \mathbb E\!\left[2\Phi\!\left(\frac{M_1+a}{\sqrt{u-1}}\right)-1\right]. \tag{84}
$$
For $a=0$ this is $u^{-1/2}$; indeed the survival asymptotics also give $\Pr_N(\tau>m\mid\tau>\ell)\sim\sqrt{\ell/m}$ for any integers $m\ge\ell$ with $m^{3/2}\Delta=o(L)$. If $\ell^2\Delta=o(L)$, the fraction of two-sided $\ell$-minima (below the preceding and following $\ell$ states) is asymptotic to $1/(\pi\ell)$, and the two normalized paths viewed outward from the minimum converge jointly to independent standard meanders.

**Transfer at rare-event scale.** The offset-averaged $m$-block law $Q$ in the proof of (82) has $D(Q\Vert P_m)\ll m\Delta/(L-m+1)$ from the independent product law $P_m$, and total variation $O(L/N)$ from the actual date law. If $P_m(E)=r>0$, put $q=Q(E)$. The binary relative entropy is at least $q\log(q/r)+r-q$, which implies $q/r\to1$ whenever $D(Q\Vert P_m)=o(r)$. The chain rule then bounds $D(Q(\cdot\mid E)\Vert P_m(\cdot\mid E))$ by $D(Q\Vert P_m)/q=o(1)$. The conditioning is thus valid in total variation after also dividing the sampling error $O(L/N)$ by $r$. This uses the small relative entropy directly, not an unconditional total variation estimate required to be smaller than the rare event.

To identify the physical event, for any inspected $m=o(\log N)$ discard dates whose window starts below $N^\varepsilon$, for a fixed $0<\varepsilon<1/h$, and $O(m)$ unavailable dates at the initial boundary. By the uniform low-state estimate this costs $O(N^{\varepsilon h-1}+m/N)$ in frequency, negligible at either rare-event scale. On the other windows every state is at least $N^\varepsilon 2^{-m}$. Each nonempty subinterval of length $j\le m$ has a nonzero log coefficient $d\log3-j\log2$; the integer separation of $3^d$ and $2^j$ bounds its absolute value below by $3^{-m}$. The real log correction is at most $O(m2^mN^{-\varepsilon})=o(3^{-m})$, so the signs agree throughout, including when a log ratio is read in reverse. The conditional path error in diffusive units also tends to zero.

For the independent walk write $S_j$ for the sum of the first $j$ centered log increments. It has no ties at zero by the same arithmetic separation. The [Sparre Andersen generating function](https://doi.org/10.7146/math.scand.a-10407) for survival of $S$ and $-S$ is $\exp(\sum_{j\ge1}z^j\Pr(\pm S_j>0)/j)$. Berry–Esseen makes $\sum_{j\ge1}(\Pr(\pm S_j>0)-1/2)/j$ absolutely convergent. The monotone-coefficient Tauberian asymptotic gives survival constants $c_\pm=\pi^{-1/2}\exp(\sum_{j\ge1}(\Pr(\pm S_j>0)-1/2)/j)$. They multiply to $1/\pi$ since the sign probabilities sum to one. Product survival thus has mass asymptotic to $c_+/\sqrt\ell$ on one side and $1/(\pi\ell)$ on two. Use the rare transfer with $m=\lfloor u\ell\rfloor$ or $m=2\ell$ respectively. The [finite-time conditioned invariance principle of Bolthausen](https://doi.org/10.1214/aop/1176996098) gives the meander. Under the product law the bits after the conditioned first $\ell$ stay independent, and the usual invariance principle gives the continuation; reflection from its starting point proves (84). For the two-sided event the past uses the reversed sign of independent increments, independent of the future, so both limits are independent meanders.

**Quantitative separation from the true floor.** Put $D_t=\log x_t-\inf_{j\ge t}\log x_j$. From the [finite-window drawup bound (56)](#finite-window-entropy-bounds-drawup-from-the-moving-future-minimum), the unconditional proportion with $D_t\le B$ is $O(B^2G/L+L^2/N)$ for $B\ge1$, since $D_t$ is at least the truncated drawup in corresponding units. Hence for one-sided local minima its conditional probability is at most
$$
 O\!\left(\frac{B^2 G\sqrt\ell}{L}+\frac{L^2\sqrt\ell}{N}\right).
$$
For two-sided local minima replace $\sqrt\ell$ by $\ell$. In particular on the respective stronger scales $\ell^{3/2}G=o(L)$ or $\ell^2G=o(L)$, the conditional drawup divided by $\sqrt\ell$ tends to infinity in probability. More generally the conditional probability tends to zero for every $1\le B=o(\sqrt{L/(G\sqrt\ell)})$ on one side, or $1\le B=o(\sqrt{L/(G\ell)})$ on two. Coupled with the continued meander on any fixed multiple of the clock, this puts the true floor below the entire observed local trajectory by a diverging factor on the diffusive log scale. It does not quantify the time needed to approach that floor or get below any fixed absolute height.

The rare-conditioning lead and use of the existing moving-floor estimate suggested this comparison. The conditioned continuation, two-scale first-descent ratio, and explicit separating heights make the scope of the local law precise.

### Conditioning near the true floor biases the backward word

Let $T(n)=n/2$ on even positive integers and $T(n)=(3n+1)/2$ on odd positive integers. Fix any unbounded positive integer orbit $x_t=T^t(x_0)$. Write $z_t=\log x_t,\ m_t=\inf_{j\ge t}z_j,\ D_t=z_t-m_t$. Fix $N$ with $X=\max_{t<N}x_t$, integers $1\le\ell<N$, and $B\ge0,a>0$. Use the dates $\ell\le t<N$ with $D_t\le B$; let their count be $K>0$, and let $Q$ be the empirical law of their preceding $\ell$ parity bits read backward. Let $P_\ell$ be the independent Bernoulli$(\theta)$ word law, $\theta=\log_3 2$. There are absolute constants $C$ such that
$$
 \begin{split}
 \|Q-P_\ell\|_{\rm TV}
 &\ge 1-\frac{\ell\log X}{aK}
        -\frac{C(1+B+a)}{\sqrt\ell},\\
 D(Q\Vert P_\ell)
 &\ge \left(1-\frac{\ell\log X}{aK}\right)_+
        \left(\log\frac{\sqrt\ell}{C(1+B+a)}\right)_+-\log2 .
 \end{split} \tag{85}
$$
In particular, if $\ell\to\infty$, $B=o(\sqrt\ell)$, and $K/(\sqrt\ell\log X)\to\infty$, the total variation tends to one. Choose $a=o(\sqrt\ell)$ sufficiently large that $\ell\log X/(aK)\to0$. This statement concerns the backward word at the true floor, not the conditional Brownian meander at a finite-window minimum.

**A deterministic budget for crossings.** If $b_j$ is the odd indicator at date $j$, the symbolic backward log-coefficient path is $V_t(k)=-(\log3)\sum_{j=t-k}^{t-1}(b_j-\theta)$ for $0\le k\le\ell$. The physical difference $z_{t-k}-z_t$ is at most $V_t(k)$, because the forward additive log correction is nonnegative. If $\min_{k\le\ell}V_t(k)<-B-a$ at a selected date, an earlier state lies below $m_t-a$; hence $m_t-m_{t-\ell}\ge a$. The nondecreasing floor satisfies
$$
 \sum_{\ell\le t<N}(m_t-m_{t-\ell})\le\ell\log X
$$
by telescoping the boundary sums and using $0\le m_t\le z_t\le\log X$ for $t<N$. Thus under $Q$ the no-crossing event has mass at least $1-\ell\log X/(aK)$. Under $P_\ell$ its probability is at most $C(1+B+a)/\sqrt\ell$, by the [bounded-increment one-wall survival bound](#large-additive-offsets-are-rare-at-a-synchronized-clock) for centered independent reversed increments. Testing this event gives the first inequality. Binary relative entropy is at least $q\log(1/p)-\log2$ for event probabilities $q,p$, which gives the second. There is no small-log-height assumption in (85).

**What the finite-clock entropy can pay for.** Suppose also that these prefixes have $\log X=O(\log N)$. Let $L=\lceil\log_2(X+1)\rceil$, $h=H_2(\theta)$, and $G=1+(h\log X-\log N)_++\log(2+L)$. For $1\le\ell\le L/2$, sample a full terminal length-$L$ word ending uniformly at $L\le u<N$, and record $\lfloor D_u\rfloor$ as side information. The distinct-word calculation (82) and the chain rule give total entropy cost $O(G)$ over the $L$ bits relative to independent critical bits and the original side-information law; the integer side label costs at most $\log(2+\log X)$. Read backward and partition into complete disjoint $\ell$-blocks for each starting offset modulo $\ell$. Averaging over the offsets gives, as in (82), mean conditional divergence $O(\ell G/L)$ over a uniform sliding block, given its position, the side label, and all already read bits. All later bits are included as conditioning variables by putting the unused suffix first in the reverse entropy chain rule.

The entrance drawup at the right end of the selected short block is recoverable to an absolute additive error $C_0$ from just these conditioning variables. In fact, for $v_k=z_{u-k}-z_u$,
$$
 D_{u-k}=D_u+v_k-\min\{0,D_u+\min_{0\le j\le k}v_j\}.
$$
Round $D_u$ and replace $v_k$ by the coefficient version; every error in the log path is bounded by the orbit's total additive log correction, uniformly by reciprocal summability. The displayed formula is Lipschitz in those uniform errors, so the recovery error does not grow with the length of the read suffix.

Select recovered entrances at most $B+C_0$, with probability $r$ in the averaged sample. This covers the actual $D_t\le B$ dates up to an $O(L/N)$ sampling discrepancy, and every selected entrance has $D_t\le B+2C_0$. Every date in the averaged sample has probability at most $1/(N-L)$. Therefore the conditional backward no-crossing event at level $B+2C_0+a$ has mass at least $1-C\ell\log X/(aNr)$ on selected entrances, by the same floor budget. Under fresh independent bits its probability is at most $p=\min(1,C(1+B+a)/\sqrt\ell)$. Convexity and the chain-rule estimate force
$$
 \left(r-\frac{C\ell\log X}{aN}\right)_+\log(1/p)-r\log2
   \ \le\ C\ell G/L . \tag{86}
$$
For example take $a=1$ and $\ell$ a sufficiently large constant multiple of $(1+B)^2$ when this fits below $L/2$, so $\log(1/p)>2\log2$. This recovers $O((1+B)^2G/L+L^2/N)$ as an upper bound on the near-floor date proportion, comparable to (56), but identifies a specific event which makes the conditional law fail. A near-floor set can be rare on precisely the scale of the entropy budget while having backward words far from independent. This does not produce either a lower count of such dates or a descent below a fixed height.

### Growing-window laws permit only logarithmically many near-floor dates in a symbolic model

Let $\theta=\log_3 2$ and $h=H_2(\theta)$. This is a control for the proposed lower bound on near-floor occupation, **not** a positive integer Collatz orbit. Use the affine branches $E(y)=y/2,\ O(y)=(3y+1)/2$ on positive reals, selecting them by a prescribed binary word rather than by real parity. For any fixed $c>1$ and $0<3\delta<\xi<\gamma<1$ with $2\delta+\gamma<1$, there is such a word and an associated real trajectory $y_t>0$ with the following properties:
- $\log y_t=c\log(1+t)+O((1+\log(1+t))^\gamma)$, and no positive integer has this infinite parity word under the shortcut map.
- Along $N=16^k$, the empirical law of words of length $2\ell$, $\ell=\lfloor(\log N)^\delta\rfloor$, has total variation $o(1/\ell)$ from independent Bernoulli$(\theta)$. Thus the ordinary relative-drop law and even the rare one-sided and two-sided meander laws hold in this control.
- Writing $D_t=\log y_t-\inf_{v\ge t}\log y_v$, the number of $t<N$ with $D_t\le B$, for each fixed $B\ge0$, is $\asymp_B \log N$. More generally it is at most
$$
 C(1+B)\log N+\exp(C(1+B)^{1/\gamma})
 \tag{87}
$$
with constants independent of $N,B$. Thus for any $B=(\log N)^\eta$, $0<\eta<\gamma$, there are at most $N^{o(1)}$ such dates. The total log rise of the real future floor is nevertheless $c\log N+O(1)$ at the chosen prefix boundaries.

**Place the sparse floors.** Set $n_k=16^k$, and prescribe cumulative odd count $\lfloor\theta n_k+(c/\log3)\log(1+n_k)\rfloor$ at every sufficiently late boundary. Its log coefficient $S_{n_k}$, where $S_t=(\log3)(A_t-\theta t)$ and $A_t$ counts the preceding odd bits, is $c\log(1+n_k)+O(1)$, with strictly increasing boundary values: their increments exceed $c\log16-\log3-o(1)>0$. Choose the finite initial word to reach the first boundary quota. Within $[n_k,n_{k+1})$ put all odds for the first $\lceil k^\gamma/\log(3/2)\rceil$ steps and all evens for the last $\lceil k^\gamma/\log2\rceil$. Both ends of the remaining middle portion then have $S$-height $S_{n_k}+k^\gamma+O(1)$.

Split the middle into blocks of lengths between $d_k=\lceil k^\xi\rceil$ and $2d_k$. If the middle has length $m$ and requires $A$ odd bits in total, then $A=\theta m+O(1)$ by the two endpoint heights. At each block boundary offset $j$ within the middle prescribe accumulated middle odd count $\lfloor j A/m\rfloor$. This makes all block quotas $\theta$ times their lengths plus $O(1)$, and all their boundary heights differ from the line between the middle endpoints by $O(1)$. Independently take each block uniform among words of its quota, except for a single designated block per epoch: force one bit (the first of that block) opposite the parity of the next positive integer on an enumeration at that exact time of its actual shortcut orbit. Quotas allow either first bit for all sufficiently late epochs; sample the remaining positions subject to the same quota. This diagonal constraint excludes every positive integer regardless of the random choices.

The middle height stays within $O(d_k)$ of $S_{n_k}+k^\gamma$, since bounded increments give a deterministic within-block error. Both ramps and all middles have $S_t\ge S_{n_k}$ in epoch $k$ for all large $k$, and $S_t=c\log(1+t)+O((1+\log(1+t))^\gamma)$. The normalized real trajectory $y_t e^{-S_t}$ is positive and nondecreasing; each odd step adds $e^{-S_t}/3$, and even steps add zero. This series is summable since $c>1$. Thus its log is bounded and converges. Every sufficiently late boundary $n_k$ is a true future minimum of $y$, since its coefficient height and its normalization are no larger than at any later date. The future floor on the preceding final even ramp is exactly $y_{n_k}$.

For any date in epoch $k$, its future floor is at most $y_{n_{k+1}}$. If $k^\gamma$ exceeds a sufficiently large multiple of $B+1$, the middle is everywhere more than $B$ above $\log y_{n_{k+1}}$. On the first ramp the log ratios increase at rate at least $\log(3/2)$ per step, and on the last ramp they decrease at rate exactly $\log2$; the boundary-to-boundary log-height change is bounded. So each such epoch has only $O(B+1)$ near-floor dates. The earlier epochs contain at most $\exp(C(1+B)^{1/\gamma})$ total dates by the geometric clock. The boundary dates themselves give the lower bound for fixed $B$, proving (87). At the boundaries the asserted floor rise follows from $S_{n_k}=c\log(1+n_k)+O(1)$.

**Preserve even rare growing-window laws.** Discard dates below $\sqrt N$, any windows meeting a ramp, a block boundary, or a designated bit. The boundary loss proportion is $O(\ell/(\log N)^\xi)$ and the other losses are $N^{-1/2}$ or $(\log N)^{O(1)}/N$. An entirely free window in one block can be coupled to Bernoulli$(\theta)$ words with error $O(\ell^2/d_k+\ell/d_k)$ by sampling without replacement (use the duplicate-index bound on the replacement sample and the $O(1/d_k)$ bias in its mean). Thus the mean empirical error is $O((\log N)^{2\delta-\xi})+N^{-1/2}(\log N)^{O(1)}=o(1/\ell)$. For the realized law, windows more than $O(\ell+(\log N)^\xi)$ apart depend on disjoint independent sampled blocks; any overlap of longer deterministic ramps contributes no random dependence. Summing variances over the $2^{2\ell}$ atoms and using Cauchy–Schwarz bounds the expected variation from the mean by $O(\sqrt{2^{2\ell}(\ell+(\log N)^\xi)/N})$. Multiplying by $\ell$ still gives a summable bound along $N=16^k$. Markov and Borel–Cantelli prove the claimed $o(1/\ell)$ for almost every choice, so a single control word exists.

After omitting the first $\sqrt N$ dates, the real affine corrections on these windows are smaller than the $3^{-2\ell}$ separation of nonzero log coefficients, because the real heights already grow polynomially. Thus the proof of the [rare local-minimum laws](#local-minima-have-meander-laws-but-lie-above-the-true-future-floor) also applies here, with total variation $o(1/\ell)$ adequate for both rare frequencies. Taking $c=1/h$ gives the nominal entropy height exponent with log slack $O((\log N)^\gamma)$; the chosen $\delta$ is within the previous rare-event clock regime. The model deliberately does not supply distinct full parity cylinders in the arithmetic height range or a single positive integer realizing all its words. It rules out a universal lower bound of $N^\kappa$ near-floor dates for any fixed $\kappa>0$ deduced just from these local laws, polynomial real height growth, and monotone floor rise. An arithmetic trigger linking windows is still needed; further conditional walk limits alone do not supply it.

### Rotating a sparse schedule does not add a rationality equation

Use the positive shortcut map $T(n)=n/2$ for even $n$ and $T(n)=(3n+1)/2$ for odd $n$. Write $X_i=x_{t_i}+2$ at successive even-departure dates $t_i$ on a positive orbit, and let $a_i$ be the number of odd departures between $t_i$ and $t_{i+1}$. Iterating $T(x)+1=(3/2)(x+1)$ on odd steps gives
$$
 X_{i+1}=\frac{3^{a_i}}{2^{a_i+1}}X_i+1,\qquad
 v_2(X_i)=a_i+1 .
$$
The valuation is exact because $X_{i+1}-1$ is odd. Also $X_{i+1}$ is a ternary unit whenever $a_i>0$.

**Rank one across slot rotations.** For any proposed infinite run schedule of nonnegative integers, put $f_i=2^{a_i+1}/3^{a_i}$ and $F_i=\sum_{j\ge i}\prod_{i\le v<j}f_v$ in $\mathbb Q_2$, including the term 1. These series converge since every $v_2(f_i)\ge1$. For an actual realization, iterating the affine recurrence, multiplying by reciprocal prefix coefficients, and taking the two-adic limit gives $F_i=1-X_i$. But $F_i=1+f_iF_{i+1}$ identically, whether or not the schedule is realized. More generally for $i<j$, removing the finitely many terms ending before $j$ leaves exactly $(\prod_{i\le v<j}f_v)F_j$, with a rational discarded part. Thus the rationality conditions at all rotated phases are equivalent, not independent equations in the fixed q-series values. In the periodic affine-slot description, each residue-class sum has the same terms after a shift except for rational deleted terms and the same common rational normalization. Changing the start of the packet cannot raise the rank of the coefficient rows modulo rational constants. Integrality and positivity do not follow from this rationality equivalence. There is, however, an exact test: the schedule has a positive integer realizer at an even departure if and only if $1-F_0$ is an even integer at least 4. Indeed all $F_i$ are odd two-adic integers, so the candidates $X_i=1-F_i=-f_iF_{i+1}$ have exact valuations $a_i+1$ and satisfy the displayed recurrence. Starting with even integer $X_0\ge4$, this recurrence produces positive even integers inductively; an output 2 would require $3^{a_i}X_i=2^{a_i+1}$, impossible for $a_i>0$ and forcing $X_i=2$ if $a_i=0$. Finally the state after the even step is $x_{t_i}/2$, and its value plus one is $X_i/2$, of valuation exactly $a_i$. The all-odd affine identity then gives exactly $a_i$ odd departures and an even next state. This realizes exactly the proposed schedule.

**Exact scale of the mixed-place truncations.** Suppose now that $a_i\to\infty$. Put $A_n=\sum_{i<n}a_i$, $R_n=2^{A_n+n}/3^{A_n}$, $Y_n=R_nX_n$, and $\mathcal K=X_0+\sum_{n\ge1}R_n$ in the real place. Then $Y_n=X_0+\sum_{v=1}^n R_v$ by induction, and $\mathcal K-Y_n=(1+o(1))R_{n+1}$, since $R_{v+1}/R_v=2(2/3)^{a_v}\to0$. Fix $r\ge1$, choose any indices $i_1<\cdots<i_r=n$ with $i_1\to\infty$, and use integer coordinates $V=3^{A_n}$, $U_j=VY_{i_j}$. Their norm is $\asymp V$; they are primitive because $U_r$ is prime to 3. At infinity use $V,U_j-\mathcal K V$, and at 2 and 3 use the coordinate forms. The exact valuations
$$
 v_2(U_j)=A_{i_j+1}+i_j+1,\qquad
 v_3(U_j)=A_n-A_{i_j}
$$
and the archimedean tails give the product of all form absolute values
$$
 (1+o(1))\,3^{-\sum_{j=1}^r a_{i_j}}. \tag{88}
$$

In fact no other choice of fixed independent linear forms at these places improves (88) by more than a fixed factor on this family. At 2 and 3 the valuations of the reference coordinate forms are pairwise separated by quantities tending to infinity. For a fixed row of coefficients the valuation is therefore that of the unique lowest-valuation term once the indices are large. An invertible matrix has a supported permutation, so each row's least valuation is at most that of its assigned distinct coordinate plus a fixed constant; multiplying gives a lower bound for the new product of absolute values. At infinity the reference forms $V,U_j-\mathcal K V$ likewise have successive magnitudes separated by ratios tending to infinity: the tails have this separation and are all $o(1)$ relative to $V$. Each fixed real row is therefore dominated by its largest reference term. Using a supported permutation in the change-of-basis matrix gives the analogous lower bound for the archimedean product. This argument allows real algebraic coefficients, even if $\mathcal K$ is not assumed algebraic; if $\mathcal K$ is algebraic, the standard forms giving (88) meet the algebraicity requirement of the Subspace Theorem.

If $a_i=o(A_i)$, then $\max_{i\le n}a_i=o(A_n)$, by monotonicity of $A_n$ and discarding finitely many early indices. Consequently with any fixed $r$, the product is not below $\|(V,U_1,\ldots,U_r)\|^{-\epsilon}$ eventually for any fixed $\epsilon>0$, even with the best fixed forms at these three places. For genuinely alternating affine lengths $a_{2j}=b_0+d_0j,\ a_{2j+1}=b_1+d_1j$ with $d_0,d_1>0$, the saving is at most exponential in $n$ whereas the norm is exponential in $n^2$. Nor does eliminating consecutive ratios produce a better tail: writing $W_n=3^{A_n}Y_n$, the exact determinant is
$$
 W_{n+1}3^{A_n}-W_n3^{A_{n+1}}=3^{A_n}2^{A_{n+1}+n+1},
$$
just the single omitted term. These are obstructions to two particular methods, not to all integer or q-series arguments. For two genuinely growing slots the missing arithmetic step is to exclude the positive even integer possibility in the exact test. Two-adic irrationality of the prescribed two-value combination would suffice, but it is stronger than needed.

### A multiplicity bound for the two-slot series

Use the shortcut map on positive integers, $T(x)=x/2$ for $x$ even and $T(x)=(3x+1)/2$ for $x$ odd. At each even departure put $X_i=x_{t_i}+2$. For integers $b_0,b_1\ge0$ and $d_0,d_1\ge1$, prescribe the intervening odd lengths $a_{2j+\nu}=b_\nu+d_\nu j$ for all $j\ge0$, $\nu=0,1$. Set $\rho=2/3$, $D=d_0+d_1$, $c_\nu=2\rho^{b_\nu}$, $C=c_0c_1$, and $z_j=\rho^j$. The inverse multipliers are $c_\nu z_j^{d_\nu}$. Grouping products by the number of whole packets gives the even-slot tail
$$
 F(z)=\sum_{n\ge0}C^n\rho^{Dn(n-1)/2}z^{Dn}(1+c_0\rho^{d_0 n}z^{d_0}).
$$
It converges for every $z$ both over $\mathbb C$ and over $\mathbb Q_2$. The odd-slot tail is $F_1(z)=1+c_1 z^{d_1}F(\rho z)$, and
$$
 F(z)=G(z)+Cz^D F(\rho z),\qquad G(z)=1+c_0z^{d_0}.
$$
The exact positive realization test is $1-F(1)\in 2\mathbb Z_{\ge2}$, with evaluation in $\mathbb Q_2$. If the schedule is realized, $F(z_j)=1-X_{2j}$ in $\mathbb Q_2$ for all $j$.

**Functional independence and order of vanishing.** The two progressions of powers in $F$ do not intersect since $0<d_0<D$. Its complex realization is entire and has infinitely many nonzero coefficients, so it is not algebraic over $\mathbb C(z)$. Indeed, for a polynomial relation divide by its leading coefficient as a polynomial in the function. The root bound gives $|F(z)|\le O(|z|^K)$ for some fixed $K$ and all sufficiently large $|z|$, since all the resulting coefficients are rational functions; Cauchy's estimates would make $F$ a polynomial. The same formal nonalgebraicity over $\mathbb Q(z)$ holds for the two-adic series because its rational coefficients are identical. All finitely shifted tails $F(\rho^k z)$ and $F_1(\rho^k z)$ for $k\ge0$ are affine in $F(z)$ with Laurent-polynomial coefficients by iterating the recurrence. Thus after substitution every polynomial identity in these tails follows from the affine elimination: if the resulting Laurent polynomial in a free indeterminate is nonzero, it remains nonzero at $F(z)$.

For every nonzero $P\in\mathbb Q[z,Y]$ of bidegree $(h,m)$ with $m\ge1$,
$$
 \operatorname{ord}_{0}P(z,F(z))\le 2hm+Dm^2. \tag{89}
$$
For an irreducible $P$ of positive $Y$-degree define
$$
 Q(z,Y)=(Cz^D)^m P\!\left(\rho z,\frac{Y-G(z)}{Cz^D}\right).
$$
Its bidegree is at most $(h+Dm,m)$ because $\deg G<D$. If $P,Q$ have a common factor over $\mathbb Q(z)$, they are proportional there, as $P$ is primitive and irreducible. The roots of the monic normalization of $P$ would then be obtained from the roots at $\rho z$ by the common affine transform $Y\mapsto G(z)+Cz^D Y$. For $m>1$ the discriminant $\Delta(z)$ of the monic polynomial is a nonzero rational function (characteristic zero), and the squared root differences give $\Delta(z)=(Cz^D)^{m(m-1)}\Delta(\rho z)$. Taking the order at zero contradicts $Dm(m-1)>0$. For $m=1$ the rational root $r$ would satisfy the same affine recurrence as $F$; the difference $r-F$ is a Laurent series and if nonzero its order would increase by $D$ under the homogeneous recurrence, also impossible. Equality would make $F$ rational, already excluded.

The resultant in $Y$ is therefore a nonzero polynomial in $z$, of degree at most $m(h+Dm)+mh$. The Sylvester adjugate writes it as a polynomial combination of $P,Q$ with no division by $z$. If $M=\operatorname{ord}_0P(z,F(z))$, then $Q(z,F(z))=(Cz^D)^m P(\rho z,F(\rho z))$ has order $M+Dm$, so the resultant has order at least $M$. This proves (89) for each irreducible of positive $Y$-degree. For a product of these factors and a factor of $Y$-degree zero and $z$-degree $k$, add the orders. For the positive-degree factors $(h_i,m_i)$ counted with multiplicity, $k+\sum_i2h_i m_i\le2hm$ and $\sum_i m_i^2\le m^2$. A polynomial of $Y$-degree zero separately has order at most $h$.

**Specialization is the remaining gap.** For a fixed integer $P$ of bidegree $(h,m)$, write $M$ for its formal order. The first nonzero coefficient dominates at all sufficiently large $z_j$ indices, in both places: the valuation at 2 is $Mj+O_P(1)$ and the real absolute value is asymptotic to the absolute leading coefficient times $(2/3)^{Mj}$. This assertion is about the two analytic realizations, not their equality as numbers. On an actual positive integer schedule, $3^{hj}P(z_j,1-X_{2j})$ would be an ordinary nonzero integer with that same valuation. Its real absolute value must instead be bounded using the integer orbit state, whose logarithm is $(D/2)\log(3/2)j^2+O(j)$: the exact positive normalization in the preceding section is bounded and bounded away from zero. For $m\ge1$ the top $Y$ term dominates on that state, since its nonzero coefficient vanishes to only fixed finite order in $z_j$, giving real log size $(mD/2)\log(3/2)j^2+O_P(j)$. A fixed polynomial therefore gives no contradiction by comparing divisibility to real size. Polynomials of bidegree at most $(h,m)$ with order at least $(h+1)(m+1)-1$ exist by homogeneous linear algebra over $\mathbb Q$: impose the vanishing of that many coefficients on $(h+1)(m+1)$ unknowns. The missing estimate is effective simultaneous height and valuation control for auxiliary polynomials whose degrees grow with $j$, including nonvanishing at the specialized points. Neither function transcendence nor the formal multiplicity inequality excludes the integer value at $z=1$.

### Moving the Padé roots does not overcome the ternary denominator

Keep the [positive shortcut map and two growing slots](#a-multiplicity-bound-for-the-two-slot-series) with $\rho=2/3$, $D=d_0+d_1$, $q=\rho^D$, $C=4\rho^{b_0+b_1}$, $c_0=2\rho^{b_0}$, and $z_j=\rho^j$. In $\mathbb Q_2$, an actual positive integer realization would have $F(z_j)=1-X_{2j}\in\mathbb Z_{\le-3}$ for every $j\ge0$. The following obstruction applies for fixed slot parameters, truncation index $L\ge1$, any $j\ge1$, and any $m\le L$ selected integer root exponents $R_1,\ldots,R_m>DL+d_0$. They need not be consecutive, lie on the slot lattice, or even be distinct. Let
$$
 H(u)=\prod_{i=1}^m(1-\rho^{R_i}u)=\sum_i h_i u^i,\qquad
 B(w)=\sum_{i=0}^m h_i C^i q^{-i(i+1)/2}w^i.
$$
Write $P(z)$ for the truncation of $B(z^D)F(z)$ retaining $n\le L$ in each progression $Dn+\nu d_0$, $\nu=0,1$. Put $e_n=(b_0+b_1)n+Dn(n-1)/2$ and $u_{n,\nu}=Dn+\nu d_0$. For $n\ge m$, the coefficient before the exterior factor $(c_0z^{d_0})^\nu$ of the $n$th term in slot $\nu$ is
$$
 (C\rho^{\nu d_0})^n q^{n(n-1)/2} H(\rho^{-u_{n,\nu}}).
$$
This follows by substituting the coefficients of $B$ and using $\binom{n-i}{2}-i(i+1)/2=\binom n2-ni$. A term at $u_{n,\nu}$ is therefore cancelled exactly when some $R_i=u_{n,\nu}$. In particular any allocations of consecutive roots to the two slots reproduce the usual common-denominator Padé cancellation.

**Exact reduced denominator, even for gapped roots.** For every ordinary integer $y$ the denominator of $B(z_j^D)y-P(z_j)$ in lowest terms is exactly $3^E$, with
$$
 E=e_L+DLj+b_0+d_0(L+j)+\sum_i (R_i-DL-d_0). \tag{90}
$$
Expand each coefficient into root subsets before collecting. For a fixed subset of size $i$ and slot, its term at $n\ge i$ has denominator exponent
$$
 e_n+ Dnj+\nu[b_0+d_0(n+j)]+\sum_{\text{subset}}(R_i-u_{n,\nu}),
$$
where the subscript in the sum indexes the chosen roots. This expression strictly increases as $n$ rises to $L$: its consecutive increment for $n\ge i$ is $(b_0+b_1)+D(n-i+j)+\nu d_0>0$. For each slot at $n=L$, adding any root to the subset strictly increases the exponent, since $R_i>DL+d_0$. The largest exponent in slot 1 beats the largest in slot 0 by $b_0+d_0(L+j-m)>0$. Every term from $B(z_j^D)y$ except a possibly zero term also has smaller denominator exponent than the matching subset in slot 1 at $n=L$: the latter includes the extra even-series factor of index $L-i$ and the exterior slot 1 factor whose denominator exponent is at least $d_0j>0$. The maximal subset term from $P$ is unique and its numerator is a signed power of two, giving (90).

**The first surviving term gives the exact binary valuation.** Let $(N,\nu)$ be the first pair with $N>L$ in interleaved order whose clock is not among the roots. If $y=F(z_j)$ in $\mathbb Q_2$, the form equals the omitted tail and its valuation is exactly
$$
 V=e_N+DNj+2N+\nu[1+b_0+d_0(N+j)]+\sum_i\min(0,R_i-u_{N,\nu}). \tag{91}
$$
Indeed the valuation of $1-\rho^{R-u}$ for $R\ne u$ is $\min(0,R-u)$, so the displayed expression holds termwise. Its continuation as a numerical function at cancelled clocks is strictly increasing for $n\ge m$: increasing the clock by $\delta>0$ reduces the sum by at most $m\delta$. The remaining valuation gains, less this maximal loss, on the two transitions $(n,0)$ to $(n,1)$ and $(n,1)$ to $(n+1,0)$ are respectively $1+b_0+d_0(n+j-m)$ and $1+b_1+d_1(n+j-m)$, both positive. Thus later nonzero terms cannot cancel the first surviving term.

Put $a=N-L-1$. Both slots' clocks at $n=L+1,\ldots,L+a$ are roots, so $2a\le m\le L$. Those roots alone give a contribution at least $D a^2$ to the positive sum in (90) (in fact $D a(a+1)-a d_0$), and a contribution at most $-D a^2+O(a+1)$ to the negative sum in (91), by summing the distances to $u_{N,\nu}$. Other roots can only increase the former sum or decrease the latter. With constants depending only on the slot parameters, this gives
$$
 E\ge D(L^2/2+Lj+a^2)-O(L+j+1),\qquad
 V\le D((L+a)^2/2+(L+a)j-a^2)+O(L+j+1).
$$
The difference of $3/2$ times the first leading expression and the second, divided by $D$, is $(L-2a)^2/4+a^2+(L/2-a)j\ge0$. Consequently $V\le 3E/2+o(E)$ as $L\to\infty$, uniformly in all the specified exponents, $m\le L$ and $j\ge1$.

**Why this blocks this size argument.** As $L\to\infty$, the real sum of absolute nonconstant terms of $B(z^D)$ on $|z|\le\rho$ tends to zero uniformly in the choices. Each size-$i$ subset contributes there at most $|C|^i q^{i(L+1)-i(i+1)/2}$, and summing yields at most $(1+|C|q^{L-(m-1)/2})^m-1=o(1)$. The absolute coefficient sum on the same disk also controls truncation after multiplication by $F$, whose absolute coefficient sum there is finite; the discarded tail of $F$ itself tends uniformly to zero. Hence $B(z_j^D)=1+o(1)$ and $P(z_j)=F_{\mathbb R}(z_j)+o(1)\ge1-o(1)$, where $F_{\mathbb R}$ is the separate real evaluation. For a hypothetical positive integer realization, $y\le-3$ makes the absolute real form bounded below uniformly. Thus the integer after denominator clearing has real absolute value at least a constant times $3^E$, whereas its exact binary divisor is $2^V\le2^{(3/2+o(1))E}$. Since $2^{3/2}<3$, the hoped-for impossibility by comparing a positive integer with a larger binary divisor never arises for this family. Merely moving late roots, adding roots off the lattice, or unbalancing their slot allocation does not change this obstruction. A new construction needs actual reduction at the prime 3, greater binary precision relative to the denominator, or a different implication of integer realization. This is not a proof that $1-F(1)$ fails the positive integer test.

The consecutive-root denominator and valuation calculation was independently suggested by the project’s background research review. The extension here allows gapped, repeated and off-lattice late roots.

### Leaving a long odd corridor costs a second inverse odd clock

Use $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$, on positive integers and on signed integers when explicitly stated. The inverse steps are $E(x)=2x$ and $O(x)=(2x-1)/3$, the latter legal exactly at $x\equiv-1\bmod 3$. Let $s$ be any positive integer with at least $a\ge1$ consecutive odd shortcut departures, and let $x=T^a(s)$. Take any positive inverse word from $x$ that differs by using $E$ after $i<a$ initial $O$ steps, and set $k=a-i$. Denote the number of inverse even steps after this fork and through its $k$th inverse odd step by $e$. There are absolute constants $c>0$ and $K<\infty$ with the following property: if the inverse word ever reaches a state at most $2s$ at or after the fork, then it first has to use those $k$ inverse odds, apart from the possibility that $k\le K$. Whenever that cut exists, the inverse word has used
$$
 e\ge k\log_2(3/2)-K
$$
inverse evens since the fork, and if it later reaches a state at most $2s$ with $b$ further odd inverses, then
$$
 b\ge k+\log_{3/2}d-K, \tag{92}
$$
where $-1-d$ is the terminal label of the corresponding signed inverse word from $-1$ ending at the cut. In particular $d\ge1$, and its minimum over such signed words tends to infinity as $k\to\infty$. Thus an early fork with $k\to\infty$ requires a second clock with at least $k+\omega(1)$ odd inverses after it has spent the original corridor's remaining ternary precision. If $s$ follows an even departure then the state at that departure is $2s$, so the bound applies to reaching or beating that earlier physical state.

**Couple up to the first exhausted digit.** At the fork the actual shifted state is $U=x_{\mathrm{fork}}+1=(3/2)^k(s+1)$, a positive multiple of $3^k$. Run the same inverse word from $-1$ as a signed reference. Before the $k$th $O$, after $r<k$ odds and $e'$ evens, the numerical difference from the reference is $2^{e'+r}U/3^r$, divisible by 3. Hence all inverse odd legality checks for these first $k$ odds agree; their actual and signed values are integers by induction. After the first $E$ the signed reference is $-2$. It stays at most $-2$ and has no repetitions there: any repeated signed state would lie on a cycle of the forward map, yet its forward path hits the fixed point $-1$ for the first time after a positive number of steps. In shifted negative magnitude $d=-1-x_{\rm signed}$, the first $E$ gives $d=1$, further $E$ send $d$ to $2d+1$, and $O$ send $d$ to $(2/3)d$.

**Uniform multiplicative loss.** On every such signed path the sum of $1/d$ over the nonzero distinct deficits is bounded by an absolute constant. Here one can use the existing [reflected compression](#deep-negative-shadows-with-bounded-incoming-excursions) at parameter one. Explicitly, for reflected magnitudes $Y=d+1\le Z$, advance every state by the same $\lceil\log_2(2Z)\rceil$ forward reflected steps. Apart from the last that many states before the fixed point, the images remain distinct. Words with at most $3/5$ odds send these states into an interval of length $O(Z^{(3/5)\log_2 3})$, using the nonpositive affine offsets of the reflected map. Other words number $O(Z^{H_2(3/5)})$ by the binomial tail, with at most one such start at most $Z$ per binary residue class. Both exponents are below one; dyadic summation now bounds $\sum 1/d$ uniformly. Consequently at each nonempty suffix cut through the first $k$ odds, with coefficient $M=2^{e'+r}/3^r$ including its first $E$,
$$
 1\le d=\frac{M}{2}\prod_{\text{later }E}\left(1+\frac1{2d_{\rm before}}\right)\le \frac{M}{2c}
$$
for an absolute $c>0$. Also $d\le 2^{e'}-1$, since only $E$ can grow the deficit and each $O$ contracts it. Therefore $d/(MU)\le(3/2)^r/U\le2^{-k}$ at all those cuts, using $r\le k$ and $U\ge3^k$. The actual shifted state $MU-d$ is at least $(1-2^{-k})MU\ge c dU$. For all sufficiently large $k$ this exceeds $2s+1$ everywhere from the first $E$ through the exhaustion cut. If an inverse word stops before spending $k$ odds, the bound holds on every prefix up to its stop. At the exhaustion cut $M=2^e(2/3)^k\ge 2c$, giving the lower bound on $e$. Afterwards each inverse odd step multiplies the shifted state by $2/3$ exactly, and each inverse even step sends a shifted positive state $U'\ge2$ to $2U'-1\ge U'$. Thus after $b$ further odds the shifted state is at least $c d(s+1)(3/2)^{k-b}$; comparing with $2s+1$ proves (92).

Finally, for every fixed bound $H$ there are only finitely many signed integers $-1-d$ with $1\le d\le H$. Each that ever hits $-1$ has one finite first-hitting word and a finite first-hitting odd count. All signed paths from the fork above are such words, read backward, so a cut with $k$ odds cannot have $d\le H$ once $k$ exceeds those finitely many counts. This proves the uniform divergence claim without assuming convergence of other signed orbits.

**Open step.** After this cut the positive and negative labels no longer have a guaranteed common ternary digit: the actual shifted label is $2^{e+k}(U/3^k)-d$, whereas the signed shifted label is $-d$. A further block of odd inverses needs new congruences involving the particular earlier state. To obtain a smaller-start merger from this method one must force such a compatible continuation whose odd clock and real gain beat the earlier physical start, or show that the alternate paths with late forks already suffice. The lower bound is for this specific odd corridor and its earliest detour, not a universal impossibility of mergers.

### Only a last-odd fork gives an exact ternary reset

Use the positive shortcut map $T(n)=n/2$ for even $n$ and $(3n+1)/2$ for odd $n$. Suppose $n_-,n$ are successive even departures, with $A\ge1$ odd departures between their dates. Put $X_-=n_-+2$ and $X=n+2$. The odd affine identity after the first even step gives $X-1=(3/2)^A X_-/2$, so $v_3(X-1)\ge A$. Assume the run after $n$ has at least $k\ge1$ odd departures. At the point $k$ odds after $n/2$, the shifted state $u=x+1$ is $(3/2)^k X/2$. In shifted coordinates the inverse even and odd branches are $E(u)=2u-1$ and $O(u)=2u/3$. Start a new inverse word $W$ at this point with $E$, rather than following the actual $k$ odds backward. For the algebra one may apply the affine branches to rational inputs without their parity conditions; a positive integer inverse path additionally requires every branch to be legal.

For a word of length $\ell$ with $r$ inverse odds, its shifted output is
$$
 u_W=\frac{2^\ell (3/2)^k X/2-B_W}{3^r},
 \qquad
 J_W=2^\ell3^k-2^{k+1}B_W,
 \tag{93}
$$
where $B_W$ is a nonnegative integer with $B_W\le3^r(2^\ell-1)$. Indeed, starting with $u$, at a prefix with $r'$ inverse odds represent the result as $(2^{\ell'}u-B)/3^{r'}$. Appending $E$ doubles $B$ and adds $3^{r'}$; appending $O$ just doubles $B$. The bound follows by induction with the final $r$.

**Complete classification of $J_W=0$.** This equality says $W$ sends the reference shifted value $3^k/2^{k+1}$ to zero. Reverse the word and use the forward affine branches $e(u)=(u+1)/2$ and $o(u)=3u/2$. From zero there can be any initial sequence of $o$'s, staying at zero; the first $e$ goes to $1/2$. Thereafter the reduced power-of-two denominator doubles at every step, since the numerator remains odd under either branch. The target denominator is exactly $2^{k+1}$, so precisely $k$ further branches follow that first $e$. From $1/2$ the first of those branches ties: both give $3/4$. All subsequent states stay above $1/2$, and $o$ is strictly larger than $e$ there, with both maps strictly increasing. The largest endpoint is therefore $3^k/2^{k+1}$ itself, attained exactly by $e(e\ \text{or}\ o)o^{k-1}$ after the initial stationary $o$'s. Reversing again, a word that starts with inverse $E$ is possible only for $k=1$, and then has exactly the form $EEO^p$ for some $p\ge0$. Conversely each such word gives $J_W=0$ for $k=1$.

**The exact reset alone does not beat the earlier entrance.** For $k=1$, after $EE$ the shifted physical state is $3(X-1)$. If $X_-$ is a ternary unit, this allows exactly $A+1$ inverse odds, and their terminal shifted state is
$$
 (2/3)^{A+1}3(X-1)=X_-.
$$
Both $E$ steps and each of these $O$ steps are legal; the shifted state stays positive and the last state is $n_-+1$, not below $n_-$. Any earlier stop on these pure odds is larger. If the odd run just before $n_-$ is positive, the same packet formula gives $X_-\equiv1\bmod3$. So $n_-+1=X_--1$ is divisible by 3, and every further legal inverse step there is an even doubling: the odd inverse cannot apply to a multiple of 3, and doubling preserves that class. This does not rule out taking a different branch earlier, before reaching that neighbor.

**Cost of a nonexact reset.** For any integer $h\ge0$ with $h\le A+k-r$, if $v_3(u_W)\ge h$, then (93), after multiplication by $2^{k+1}3^r$, gives $v_3(J_W)\ge h+r$. If $J_W\ne0$, the elementary bound $|J_W|\le2^{\ell+k+2}3^{\max(k,r)}$ consequently implies
$$
 \ell\log_3 2\ \ge\ h-(k-r)_+-(k+2)\log_3 2. \tag{94}
$$
In particular, if $k,\ell=o(A)$ along a family, then matching $h$ of order $A$ necessarily uses the exact reset, since $r\le\ell$ and $A+k-r=A-o(A)$. More generally to obtain even a fixed fraction of the available incoming digits with $k=o(A)$, any nonexact reset must use length proportional to $A$. This is a size bound for an affine remainder, not a claim that all length-proportional detours fail.

The remaining local question is whether growing near-resets in (94), or forks earlier in the pure-odd continuation of the exact reset, can use actual earlier residues to land below $n_-$. A positive answer just supplies a local smaller predecessor; to refute a fixed escaping orbit by induction the resulting histories still have to reach below its least start. The classification above concerns exactly the copy of the preceding run's ternary precision, not arbitrary inverse histories.

### Seven halvings permit a smaller-start exact reset

Use $T(x)=x/2$ for even positive $x$ and $(3x+1)/2$ for odd positive $x$. Suppose an odd start $v$ has exactly $A$ odd departures and reaches its first even state $n$, followed by exactly $s\ge2$ halvings and at least $k\ge1$ odd departures. At the point $k$ odds into the latter run the shifted value $u=x+1$ is $3^k(n+2^s)/2^{s+k}$. The previous run gives $n+1=(3/2)^A(v+1)$ and hence $n\equiv-1\bmod3^A$. Call an inverse word an exact reset if it begins by taking the inverse even branch instead of retracing the known last odd step, and if as a rational affine map it sends the reference
$$
 u_*=(2^s-1)3^k/2^{s+k}
$$
to zero. This is exactly cancellation of the constant when the actual input is expressed as $u_*+3^k(n+1)/2^{s+k}$; it is stronger than having an unusually good congruence for one $n$.

**Finite clock equation.** Read the forced branches forward from shifted zero, with $e(u)=(u+1)/2$ and $o(u)=3u/2$. Leading $o$'s before departure from zero just correspond to trailing inverse odds. The first nonstationary branch is $e$, and every later branch doubles the reduced denominator of the dyadic value (the numerator stays odd). Thus the nonstationary word has length $L=s+k$. Its second branch can be taken to be $e$, since $e(1/2)=o(1/2)=3/4$; this change cannot affect its last letter as $L\ge3$. For any fixed number $M$ of $e$'s, moving them to the front maximizes the endpoint strictly unless they already precede all the $o$'s: indeed $o(e(u))-e(o(u))=1/4$ and both branches are strictly increasing. The maximum numerator for length $L$ is $(2^M-1)3^{L-M}$, strictly decreasing in $M\ge2$. Our target is that maximum for $M=s$. A genuine fork requires the last forward letter to be $e$ even though $k\ge1$. Therefore $2\le M<s$.

Put $m=M-2$ and $q=s-m-2\ge1$. For each effective even branch beyond the first two, in increasing order $i=1,\ldots,m$, let $g_i$ count the odds after the second branch and before that $i$th even. Then $0\le g_1\le\cdots\le g_m$. Its starting denominator clock is $i+1+g_i$. At reduced denominator $2^j$, $e$ adds $2^j$ to the numerator and $o$ triples it. Summing their contributions from the initial numerator 3 at clock 2, and dividing the final numerator by $3^{k+q}$ (the power from the odds after clock 2), gives the exact equation
$$
 3+\sum_{i=1}^{m}2^{i+1}(2/3)^{g_i}
   =\frac{2^s-1}{3^q}. \tag{95}
$$
For a genuine fork $m\ge1$ because the last branch is even. Conversely a solution with $m\ge1$, $q=s-m-2\ge1$ gives the nonstationary forced word by inserting the specified odds between evens and ending at the last even. That clock is $m+2+g_m$ and gives a genuine fork if and only if $k=g_m-q\ge1$. The optional second-branch tie and leading stationary odds give the only choices not specified by this word.

For each fixed $s$ this is an effective check independent of $k$, with at most one list per $m$. At a positive remainder $R_i$ after the first $i-1$ terms, binary valuations of the remaining summands strictly increase, so necessarily $g_i=v_2(R_i)-i-1$. Subtract the specified summand and continue, rejecting a negative remainder, a zero remainder with terms still required, or a negative or decreasing exponent. Require zero remainder at the end. Positivity also gives $R_i\le (\sum_{j=i}^m2^{j+1})(2/3)^{g_i}$ and hence an explicit bound on each putative exponent. This finite reduction does not assume any statistical law of positive trajectories.

**Exact small gaps and first example.** The powers of two of the summands in (95) are strictly increasing, so the valuation of the sum is $2+g_1$. The right side after subtracting 3 has the same binary valuation as $2^s-1-3^{q+1}$. For $s\ge3$ this valuation is 1 if $q$ is odd and 2 if $q$ is even, by reducing $1+3^{q+1}$ modulo 8. Thus any competing word has even $q$ and $g_1=0$. For $2\le s\le4$ there is no allowable $m\ge1$ and even $q\ge2$. For $s=5,6$ the only even candidate is $q=2$ with $m=1,2$ respectively. The right sides $31/9,7$ are respectively less than, or exactly equal to, the already required $3+4=7$, while the latter case requires a positive second summand. So no genuine exact reset occurs at these five halving counts. For $s=7$, the candidate $q=4,m=1$ has right side $127/81<7$; $q=2,m=3$ leaves the remainder $64/9$ after $3+4$. Its valuation forces $g_2=3$ and then equality forces $g_3=3$. Hence $k=g_m-q=1$, and one forward representative is $eeeoooee$, starting at zero and reaching $381/256$. The reverse word $W=EEOOOEEE$ starts by deviating as required.

**Positive witnesses from the clock equation.** For a general solution of (95), the normalized forced word has $k+q$ odd branches and length $s+k$. Its reverse kills $u_*$ and has shifted physical output $(n+1)/3^q$. Appending $A-q$ inverse odds therefore gives shifted output $(v+1)/2^q$ when $A\ge q+1$, and the same integrality and positivity argument below applies. Using the odd option at the second forced branch adds one odd to the count, so it gives $(v+1)/2^{q+1}$ if $A\ge q+2$. For any $A\ge3$ in the stated motif with $s=7$, start at $T(n/128)$ and apply $W$. Its shifted output is $(n+1)/9$, since its affine coefficient is $2^8/3^3$ and it kills the reference shift $381/256$. Append $A-2$ inverse odds. The final shifted output is $(v+1)/4$, so the physical source is $(v-3)/4<v$. This is an ordinary positive integer: $v+1$ is divisible by $2^A$ and at least 8. All branches are legal: the input is positive integral, an inverse odd creates at most a power of three in the reduced denominator, and once present such a denominator cannot disappear under either inverse step. Thus the final integrality forces integrality at every prior step, and integral legal inverse steps preserve positivity. This proves a real merger and not merely a signed identity. For instance $v=1175$ reaches $n=3968$ in three odd steps, then has seven halvings and steps from 31 to 47. The smaller start 293 reaches 47 via $440,220,110,55,83,125,188,94,47$.

For $A\ge4$ the tied second branch at seven halvings gives the stronger source $(v-7)/8$. There is a simpler smaller-start witness at **every** $s\ge2$ and $A\ge2$ if an inverse word is allowed to retrace the whole new odd run before deviating: the canonical forced word $e^s o^k$ admits the second-branch tie and yields $(v-1)/2$, by the same computation with $q=1$. Directly, that start takes $A-1$ odds to $(n-2)/3$, then an even and an odd step to $n/4$. So seven is minimal only for the exact reset that forks *before* retracing the new run, not for smaller-start mergers generally. At a late occurrence these witnesses beat the local entrance $v$, not automatically the original least start. The open step is to transport the witness backward through earlier actual history or to force such a reset at a usable entrance. No occurrence of the motif on an escaping orbit is asserted.

### Carrying a smaller companion across the previous corridor has a sharp extra clock

Use the positive shortcut map $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Let an odd $w$ have exactly $A$ odd departures to the first even $n$, followed by exactly $h\ge1$ halvings to the odd $v=n/2^h$. Suppose a later merger supplies the positive integer companion $y=(v+1)/2^q-1$, $q\ge1$, as in the [seven-halving construction](#seven-halvings-permit-a-smaller-start-exact-reset). Put $H=h+q$, $\alpha=\log(3/2)$, and $\eta=(\log 2)/(2\alpha)$. If $A\ge12H$, any legal positive inverse path from this $y$ to a state at most $w$ must use more than $(1+\eta)A-8H$ odd inverses. At the cut of its $A$th odds, if it exists, it has already spent at least $(A-H)/2-2$ inverse evens. The leading constants are sharp over families of varying starts even when the companion is supplied by a physical seven-halving motif.

**Reference and clock.** On shifted states $u=x+1$, the inverse affine branches are $E(u)=2u-1$, $O(u)=2u/3$, with the usual integer legality. Since $n+1=(3/2)^A(w+1)$, the initial companion equals $u_*+(3/2)^A(w+1)/2^H$ in shifted coordinates, where $u_*=(2^h-1)/2^H\in(0,1/2)$. Follow the prescribed inverse word on the rational reference $u_*$. Before its first $E$ it stays strictly between zero and $1/2$, and afterwards it is strictly negative. It therefore never resets to zero. At any prefix with $M$ inverse evens and $r$ inverse odds the reference $u_{\rm ref}$ and physical shifted state satisfy
$$
 1-2^M\le u_{\rm ref}<1/2,\qquad
 u_{\rm actual}=u_{\rm ref}+K(w+1),\qquad
 K=2^{M-H}(3/2)^{A-r}.
$$
The first inequality follows by induction under both branches; the difference identity is affine. For a legal prefix with $r\le A$, the difference is integral at 3, so the rational reference is dyadic. While it has a nontrivial reduced binary denominator, either legal reference step reduces that denominator by a factor of two. After $H$ steps it is thus a negative integer, if the prefix extends that far and has $r\le A$.

Let $d=-u_{\rm ref}$ on this integer tail. It follows inverse branches of the reflected shifted map sending odd $d$ to $(d-1)/2$ and even $d$ to $3d/2$: the inverse branches are $2d+1$ and $2d/3$. The magnitudes $1,2,3$ all reach zero under the forward map and cannot repeat on this negative-reference inverse tail. At every other integer magnitude, an inverse even multiplies by at most $9/4=(3/2)^2$; at the three exceptions it costs at most an additional factor $4/3$. Each inverse odd multiplies by $2/3$. If $M_0,r_0$ count steps at the $H$-step cut, then $d_H\le 2^{M_0}$ and $r_0\le H$. For all later prefixes with $r\le A$,
$$
 1\le d\le 2^{M_0}(9/4)^{M-M_0}(2/3)^{r-r_0}(4/3)^3,
 \qquad M\ge (r-H)/2-2.
$$
The same lower bound on $M$ is trivial before the $H$-step cut. One cannot treat all magnitudes as distinct: the sharpness construction below explicitly enters a cycle.

**Height consequence.** For $r\le A$, insert this inequality into $\log K=(M-H)\log 2+(A-r)\alpha$. Since $\alpha>(\log2)/2$, the result is at least $(A/2-3H/2-2)\log2$. For $A<r\le(1+\eta)A-8H$, keep the even budget already attained at $r=A$; the bound becomes $8H\alpha-(3H/2+2)\log 2$. Both are at least $\log 2$ under $A\ge12H$, $H\ge2$. In that whole range, $2^A\mid w+1$ and
$$
 \frac{2^M}{K(w+1)}\le 2^{H-A}(3/2)^{r-A}\le2^{H-A/2}\le1/4 .
$$
Thus $u_{\rm actual}\ge(3/4)K(w+1)>w+1$. In the further special case of odd $h$ and odd $q$, $y+1\equiv(2^h-1)/2^{h+q}\equiv1\bmod3$. The companion $y$ is then divisible by 3 and its inverse tree has only doublings. Under the long-corridor hypothesis it already exceeds $w$, so it cannot beat $w$ at any clock in that case.

**Sharpness with a real later merger.** Take $h=1,q=2$, any integer $A\ge36$, $m=\lfloor A/2\rfloor$, and $w+1=2^A t$ for an odd positive integer $t$ to be chosen. Then $n=3^A t-1$. The reference is $1/8$; take three inverse evens to reach shifted $-6$, and then $m$ laps of $OEO$ (which cycles through $-4,-9,-6$). If $A$ is odd append one more $O$. At $A$ inverse odds this gives $M=m+3$ inverse evens, and physical shifted state $2^{m+A}t-d_A$, where $d_A=6$ if $A$ is even and $4$ if $A$ is odd. All these odds through the cut are legal: after the first three evens the reference is integral and all branch legality checks through the $A$th odd agree by the same ternary difference induction. Let $b=\lceil m\log_{3/2}2\rceil+1$, and impose
$$
 2^{m+A}t\equiv d_A\bmod3^b.
$$
This allows $b$ more pure inverse odds and gives final shifted value $(2/3)^b(2^m(w+1)-d_A)<w+1$.

Independently, take any odd $z$ satisfying $27z\equiv129\bmod256$ and impose $3^A t+1\equiv16z\bmod4096$. This binary condition makes $t$ odd and $v_2(n)=1$. For $v=n/2$ it gives $(v+1)/8\equiv z\bmod256$, making $v$ take exactly three odds to an even landing congruent to $128\bmod256$. The physical seven-halving reset from that landing supplies the prescribed $y=(v+1)/4-1$. The Chinese remainder theorem satisfies both conditions on $t$, and $t$ can be chosen arbitrarily large to ensure positivity. Thus there are genuine finite positive examples of the two packets and the carry-back path at every such $A$. Their final inverse odd count is $A+b=(1+\eta)A+O(1)$, and their $A$-odd even budget is $A/2+O(1)$. These are varying starts chosen to supply the post-cut digits, not a single orbit shown to supply them.

The arbitrary-word lower bound originates in the project background review; the sharpness construction here also shows why the reference cycles cannot be discarded. The gap for a fixed orbit is the actual availability of the additional ternary digits after the $A$-odd cut, or a route avoiding this companion. An arbitrary-word upper clock or recurrence of those digits has not been proved.

### Near-optimal carry-back follows one negative cycle and needs rare ternary classes

Keep the [carry-back notation](#carrying-a-smaller-companion-across-the-previous-corridor-has-a-sharp-extra-clock): $T$ is the shortcut map on the positive integers; the earlier odd start $w$ has $A$ consecutive odds followed by $h$ halvings to $v$; the companion is the positive integer $y=(v+1)/2^q-1$, with $q\ge1$. Put $H=h+q$, $\alpha=\log(3/2)$, $\eta=\log(2)/(2\alpha)$, and $w+1=2^A t$. For $\Delta\ge0$ write $G=1+H+\Delta$. Consider any sequence of parameters with $A\to\infty$ and $G=o(A)$. A successful inverse word is one from $y$ to a state at most $w$, with at most $(1+\eta)A+\Delta$ odd inverses. The following statements are uniform over all such words and starts.

**Rigidity on the first clock.** Let $M,r$ be the total even and odd counts of a successful word. The [reference estimate](#carrying-a-smaller-companion-across-the-previous-corridor-has-a-sharp-extra-clock) gives $r>(1+\eta)A-8H>A$ for large $A$. Write $K=2^{M-H}(3/2)^{A-r}$ at its endpoint. The absolute size of the possible negative reference, relative to the physical difference $K(w+1)$, is bounded by $2^{-A/2+H}\exp(\alpha\Delta)=o(1)$. Therefore success implies $K\le2$ for all large $A$, so $M\le A/2+O(G)$. By the even budget at the $A$-odd cut, at most $O(G)$ evens occur after that cut.

Apply the preceding reflected bound to the first $A$ odds, with $M_A$ evens in that prefix. After the first $H$ steps the negative reference has integer magnitude $d=-u_{\rm ref}\ge1$. Every inverse even at $d\ge5$ multiplies it by at most $(9/4)(44/45)$ rather than $9/4$. There are at most three exceptional even steps at $d=1,2,3$. If $B$ counts even steps starting at $d\ge5$ before the cut and after the first $H$ steps, the same multiplication that gave the clock bound now gives
$$
 A\alpha\le H\alpha+2\alpha M_A+3\log(4/3)-B\log(45/44).
$$
Thus only $O(G)$ even steps in that integer tail can start at a magnitude other than 4. There are $A/2-O(H)$ evens by the cut, and the first $H$ steps cost at most $H$ of those, so for large $A$ the reflected inverse path must visit 4. The backward cycle is $4\overset E\longrightarrow9\overset O\longrightarrow6\overset O\longrightarrow4$. An inverse path cannot enter a forward cycle from outside it or return after leaving it: its next value would have a forward image on the same cycle. Consequently the reference at step $H$ already belongs to this cycle. It may leave at most once. If it leaves before the $A$-odd cut, every further even is away from 4; the first off-cycle magnitude is bounded by 19. Applying the reflected multiplication with this bounded initial value shows that the remaining odd count is at most twice the remaining even count plus an absolute constant. Hence all but $O(G)$ of the first $A$ odd inverses follow the known cycle. For example, with $h=1,q=2$ the only initial three-letter word taking $u_*=1/8$ into the cycle is $EEE$: the only other dyadically legal three-letter word is $EOE$, landing at shifted $-2$.

**Counting new digits.** Given the parameters, the number of possible successful words up to the $A$-odd cut is $\exp(O(G))$. Indeed the initial $H$ letters have at most $2^H$ possibilities. The exit suffix has length $O(G)$, can be encoded by its letters (including the first off-cycle step), and determines the required number of odd cycle steps; the cycle phase then fixes its length up to a bounded choice. After the cut the word has at most $O(G)$ evens and length $O(A)$, so the number of full words is at most $\exp(O(G\log(eA/G)))$, by the binomial count of positions of its even letters, summed over its possible lengths.

The initial shifted companion is $(3^A t+2^h-1)/2^H$. For a fixed inverse word with $r$ odds and length $\ell$, its shifted value has denominator before reduction $2^H3^r$ and numerator
$$
 2^\ell(3^A t+2^h-1)-2^H B_W
$$
for a word-dependent integer $B_W$. Since the coefficient of $t$ has exact ternary valuation $A$, terminal integrality forces either no $t$ or one class modulo $3^{r-A}$. Every successful word has $r-A>\eta A-8H$. Thus the eligible $t$ lie in at most $\exp(O(G\log(eA/G)))$ classes modulo $3^{\lfloor\eta A-8H\rfloor}$, for large $A$. Their upper proportion is at most
$$
 \exp\bigl(-\eta(\log3)A+O(G\log(eA/G))\bigr). \tag{96}
$$
The same bound holds as relative upper density conditional on any fixed compatible binary class of $t$, by the Chinese remainder theorem. It is a count of varying starts, not a frequency claim for actual visits of one orbit.

For $h=1,q=2,\Delta=2$ the [physical sharpness example](#carrying-a-smaller-companion-across-the-previous-corridor-has-a-sharp-extra-clock) succeeds in one ternary class of modulus $3^{\eta A+O(1)}$ within its binary motif class. Therefore the exponential rate in (96) is exact there, even though near-optimal routes are not available for generic ternary digits. The sharp example does not force a usable class at any date on a fixed orbit. The open arithmetic question is whether the exceptionally few classes have large least representatives or offer a recurrence trigger without assuming independent residues.

### Equal gains cannot persist through a long synchronized run

Let $T$ be the shortcut map on positive integers, $T(n)=n/2$ for even $n$ and $T(n)=(3n+1)/2$ for odd $n$. In the [rising low-landing setting](#one-synchronized-clock-still-permits-exponentially-many-low-landing-words), fix a sufficiently late upper convergent $p/q$ of $\theta=\log_3 2$ and put $\rho=p/q$, $\Lambda=3^p/2^q>1$. Let $y_i=T^{iq}(y_0)$ for $0\le i\le R$, with each consecutive portion a rising low-landing bridge with $p$ odd departures and with $y_0\ge Cq^3$ for the absolute threshold of that result. Its proper prefix counts $a_j$ obey $a_j>\rho j$: indeed $a_j-j\theta>\delta=p-q\theta$ gives $a_j-\rho j>(1-j/q)\delta>0$.

**Exact equal gains.** Suppose all $R\ge2$ gains equal the same integer $d>0$. With $s=v_2(d)$ and $m=\lfloor\log_2 R\rfloor$, one has $s<q$, $R<2^{q-s}$, and
$$
 m<\min\!\left(\frac{1-\rho}{\rho}s,\frac{\rho}{1+\rho}(q-s)\right)
 \ \le\ \rho(1-\rho)q.
$$
If $R\ge3$ one also has $3\mid d$.

To prove the binary constraints, note that the first $s$ parities are common. If $s\ge q$, the first two starts have the same $q$-word, but the affine map for that word multiplies their difference by $\Lambda\ne1$. This contradicts the equal difference $d$ between their outputs. If $s<q$, the progression $y_0+i d$ visits all lifts of its common $2^s$ residue modulo $2^q$ in $2^{q-s}$ consecutive starts. By the finite parity bijection, the next $q-s$ parities include both the all-odd and all-even endings, contrary to the common total $p$. Thus $s+m<q$. Likewise the first $2^m$ starts visit all lifts modulo $2^{s+m}$, so with $a_s$ the common number of odds in the first $s$ steps, the all-even extension requires $a_s>\rho(s+m)$, whereas the all-odd extension requires $a_s+m\le p$. Together with $a_s\le s$ these give the two inequalities. Maximizing their minimum over $0\le s\le q$ gives $\rho(1-\rho)q$. After the first odd step of a bridge, the result is a ternary unit, and every further odd or even shortcut step preserves that property. Thus $y_1,y_2,y_3$ cannot form a progression of nonzero difference modulo three. The same prefix obstruction for $s+m<q$ applies to gains only congruent to $d$ modulo $2^{s+m}$, for a run of at least $2^m$ starts: exact equality is needed for the displayed deduction excluding $s\ge q$.

**A separate pointwise bound that allows unequal gains.** Write $d_i=y_{i+1}-y_i$ and set $Y=y_0$, $X=y_R$. Even without canonicity, in any distinct-state segment of rising bridges with fixed multiplier $\Lambda$ and all states at least $Y$, select $k\ge2$ indices $i_1<\cdots<i_k$ at which the gains are nonincreasing. Put $d_*=d_{i_k}$. If $E$ is the sum of the logarithmic odd corrections on the full segment, then
$$
 \frac{k(k-1)d_*^2}{2X^2}\le E\ll Y^{H_2(\theta)-1}.
$$
Indeed the correction on bridge $i$ is $e_i=\log(1+d_i/y_i)-\log\Lambda\ge0$. For a selected $i_j$, replace $d_{i_j}$ in the first term by the smaller $d_*$. On $y_{i_j}\le x\le y_{i_k}$ the magnitude of the derivative of $\log(1+d_*/x)$ is $d_*/[x(x+d_*)]\ge d_*/X^2$. And $y_{i_k}-y_{i_j}\ge(k-j)d_*$ from the selected intervening gains alone. Hence $e_{i_j}\ge e_{i_k}+(k-j)d_*^2/X^2$, which sums to the first inequality. The second is the existing [single-segment reciprocal budget](#short-bridges-between-rising-low-landings-synchronize-their-clocks), not an averaging result over starts. In particular $d_*\ge(\Lambda-1)Y$, so no two nonincreasing gains can occur with $X\le2Y$ and $Y^{1-H_2(\theta)}(\Lambda-1)^2$ sufficiently large.

These are necessary conditions on actual landings. They do not force nonincreasing gains, a common dyadic difference, or the synchronized clock itself. In particular repeating one canonical affine word in a finite parity realization gives strictly increasing gains $d_{i+1}=\Lambda d_i$ for as many bridges as prescribed, with a start that depends on the word list. A bound on that kind of progression at one fixed positive start with increasing clock denominators is still missing.

### Near-minimum offsets force shared initial odd steps

Let $T$ on positive integers be $x/2$ for even $x$ and $(3x+1)/2$ for odd $x$. Fix integers $q>p\ge2$ with $\Lambda=3^p/2^q>1$. Use $O,E$ for odd and even forward shortcuts. On each $q$-step word with $p$ odds write $T^q(x)=\Lambda x+\beta$, and set $U=x+1$, $\Gamma=\beta+1-\Lambda$, and $D=2^{p-q}$. In shifted coordinates the endpoint is $\Lambda U+\Gamma$. The following holds for every such word; no distribution over words or low-landing hypothesis is needed.

**The exact subunit classification.** The minimum $\Gamma$ is $1-D$, reached only on $O^pE^{q-p}$. The only other word with $\Gamma<1$ is $O^{p-1}EOE^{q-p-1}$, with $\Gamma=1-D/2$. In particular one cannot use an unshifted offset arbitrarily close to zero to force integer rounding: already $\beta\ge\Lambda-D$. In shifted coordinates the near-subunit interval is real but exponentially narrow in the even count.

Let $t_j$ be the time of the $j$th odd step, with positions numbered from one. Its contribution to $\beta/\Lambda$ is $2^{t_j-1}/3^j$: composing through time $t_j$, the constant $1/2$ is divided by the multiplier $3^j/2^{t_j}$ and then carried to the common endpoint. Since $t_j\ge j$, the minimum of the sum is $1-(2/3)^p$, with equality precisely when $t_j=j$ for every $j$. Now let $k<p$ be the number of initial odds. Every term $j>k$ has at least doubled relative to this minimum. The excess in $\beta/\Lambda$ is therefore at least $(2/3)^k-(2/3)^p$, so
$$
 \Gamma\ \ge\ 1+\Lambda\big((2/3)^k-2(2/3)^p\big).
$$
For $k\le p-2$ this exceeds one. For $k=p-1$ a delay of $h\ge1$ evens before the final odd gives the exact $\Gamma=1+D((2^h-1)/2-1)$, below one exactly when $h=1$. Both words are realizable by positive integers by the finite parity correspondence.


**An exponential floor on the start of either word.** In the two subunit cases the first start has the form $x+1=2^m t$, with $m=p$ for the first word and $m=p-1$ for the second, and respectively
$
 3^p t\equiv1\pmod{2^{q-m}}.
$
For the first word, applying the $p$ odds and then the evens to $U$ yields shifted endpoint $(3^p t+2^{q-p}-1)/2^{q-p}$. For the delayed word, the intervening even and the final odd send the state after the $p-1$ odds to $(3^p t+3)/4$, and the remaining $q-p-1$ evens give $(3^p t+2^{q-p+1}-1)/2^{q-p+1}$. These expressions imply the congruence.

For every $\epsilon>0$, for all sufficiently large $q$ with $p/q$ tending to $\log_3 2$, every positive realization of either word has $x+1>2^{(1-\epsilon)q}$. Otherwise $t\le 2^{q-m-\epsilon q}$. On the primitive vectors $(3^p t,1)$ use coordinate forms at $\infty,3$ and the two forms $(X-Y,Y)$ at $2$. The product of the six values is at most $t2^{-(q-m)}\le2^{-\epsilon q}$. Their height is at most $\exp(O(q))$. The [rational $p$-adic Subspace Theorem](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf) puts these pairs in finitely many proper rational subspaces; each such line contains at most one point with second coordinate one, while $3^p t\to\infty$. This contradiction proves the floor. It has the best exponential rate, since each word is realized in one residue class modulo $2^q$. Thus in a range $X+1\le 2^{(1-\epsilon)q}$ the minimum-budget alternative is not merely nonadjacent; it is absent.

**The pointwise pair obstruction.** If two consecutive $q$-step bridges of one positive orbit both have $p$ odds and both have $\Gamma<1$, their starts $y_0,y_1$ have $y_i+1$ divisible by $2^{p-1}$. Indeed $O$ multiplies $U$ by $3/2$, and its legality at each of the first $p-1$ steps is precisely that divisibility, by iteration and oddness of $3$. Their gain is the positive integer
$$
 y_1-y_0=(\Lambda-1)(y_0+1)+\Gamma_0,
$$
a multiple of $2^{p-1}$. Thus $(\Lambda-1)(y_0+1)>2^{p-1}-1$. In particular, below this threshold, no two successive bridges can both round with a subunit shifted offset, even if their gains are different.

More generally take $1\le \ell\le p$ and a cutoff $G>1-D$ with $G\le 1+\Lambda((2/3)^{\ell-1}-2(2/3)^p)$. By the displayed lower bound each word with $\Gamma<G$ starts with at least $\ell$ odds. In any run of $R$ consecutive bridges of common $(p,q)$ whose starts are at most $X$, if $(\Lambda-1)(X+1)+G\le2^\ell$, two such offsets cannot be adjacent: their first gain would be a positive multiple of $2^\ell$ strictly below $2^\ell$. Pairing consecutive bridges gives the unconditional sum bound
$$
 \sum_{i=0}^{R-1}\Gamma_i\ \ge\ R(1-D)+\lfloor R/2\rfloor\big(G-(1-D)\big).
$$
The same pairing gives this bound with $G=1$ and $\ell=p-1$ using the exact classification, which is stronger there than using the displayed lower bound. If all landing heights, including the last, are at most $X$, the actual logarithmic correction on bridge $i$ is
$\log(y_{i+1}/(\Lambda y_i))\ge \beta_i/y_{i+1}\ge(\Gamma_i+\Lambda-1)/X$,
so this also raises the pointwise floor on the correction budget.

This is an exclusion of consecutive near-minimal offsets in a specified height range. It does not force an escaping orbit to have those offsets, synchronized clocks, or even short bridges. To turn it into a contradiction requires an upper bound on the actual correction budget low enough to force adjacent near-minimal offsets, or a new obstruction for larger offsets.

### Displaced odds and the least-start floor above offset one

Keep the positive shortcut map $T$ and the shifted endpoint $\Lambda U+\Gamma$ of the [subunit classification](#near-minimum-offsets-force-shared-initial-odd-steps): $q>p\ge2$, $\Lambda=3^p/2^q>1$, and $U=x+1$. Put $\theta=\log_3 2$, $\mu=1-\theta=\log_3(3/2)$, $D=2^{p-q}$, and $\delta=|\Gamma-1|$. Write $m$ for the number of initial odds, $k=p-m$, $n=q-m$, and $U=2^m t$. In the remaining suffix let $s_j$ be the position, numbered from one, of its $j$th odd. Then
$$
 C=2^n(\Gamma-1)=-3^k+\sum_{j=1}^k 2^{s_j-1}3^{k-j},
 \qquad 3^p t+C\equiv0\pmod {2^n}.
$$
Indeed the suffix starts at $3^m t$ in shifted coordinates; expanding its unshifted endpoint gives $(3^p t+C)/2^n$. If $k>0$ the suffix begins even, so $s_1\ge2$ and $C$ is odd; for $k=0$ one has $C=-1$.

**A height-dependent window.** For every $\epsilon>0$, all sufficiently large $q$ and every such positive realization satisfy
$$
 U\delta^{1/\mu}>2^{-\epsilon q}.
$$
To see this, the first-even bound gives $\Gamma-1\ge\Lambda(2/3)^m-2D$ if $m<p$. If $m\le p-2$, this is at least $D/4$. If $m=p$ the absolute difference is $D$; for $m=p-1$ the exact one-odd delay formula gives absolute difference at least $D/2$. Thus always $\delta\ge D/4$ and $\Lambda(2/3)^m\le \delta+2D\le9\delta$ (also for $m=p$). In particular $t\delta=U2^{-m}\delta\ll U\delta^{1/\mu}$. The value $D/4$ occurs exactly on $O^{p-2}EOOE^{q-p-1}$, since equality in the first-even bound requires both remaining odds to be delayed by exactly one.

On $(3^p t,C)$ use coordinate forms at $\infty,3$ and $(X,X+Y)$ at $2$. The product of all form values is at most $t|C|2^{-n}=t\delta$. Dividing out the common integer gcd cannot increase a product over these places. If the claimed bound fails along an infinite sequence, $\delta$ is exponentially small and $U\le 4^{1/\mu}2^{(q-p)/\mu}$ by $\delta\ge D/4$, so the height is $\exp(O(q))$. The [rational $p$-adic Subspace Theorem](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf) confines the directions to finitely many rational lines, whereas $|3^p t/C|=\Lambda U/\delta\to\infty$ with both coordinates nonzero. This contradiction gives the window. In particular at $p/q\to\theta$, if $U\le2^{(1-\epsilon)q}$ for fixed $\epsilon>0$, the subunit shapes have already been excluded and $\Gamma-1\ge U^{-\mu}2^{-o(q)}$. Equivalently if $\delta\le2^{-\kappa q+o(q)}$, then $\log_2 U\ge(\kappa/\mu-o(1))q$; $\kappa>\mu$ is impossible at near-critical weight by $\delta\ge D/4$.

**Moving a few odds anywhere.** The same least-start floor can apply when $\Gamma$ stays away from one. Partition the clock list $(0,s_1-1,\ldots,s_k-1)$ into a bounded number of consecutive groups; let $W$ be the sum of their spans. Along any such family with $p/q\to\theta$, if $\liminf (m-k\log_2(3/2))/q>0$, then
$$
 \log_2 U\ \ge\ q-W-k\log_2(3/2)-o(q).
$$
In particular if $k=o(q)$ this is $q-W-o(q)$, and any bounded number of displaced odds gives the full exponent $q-o(q)$ regardless of the length of their delays. For example $O^{p-1}E^{q-p}O$ has shifted offset tending to $3/2$ as $q-p\to\infty$.

For the proof write $X=3^p t$ and split $C$ into group sums $G_0,\ldots,G_b$, assigning $-3^k$ the clock and odd index zero. From a group with initial clock $c_f$ and final odd index $j_l$, factor $2^{c_f}3^{k-j_l}$. The product of the factor's norms at the three places is one. If the group has final clock $c_l$, then the magnitude of each remaining term has binary logarithm
$$
 (c_j-c_f)+(j_l-j)\log_2 3\ \le\
 (c_l-c_f)+(j_l-j)\log_2(3/2).
$$
Here $c_l-c_j\ge j_l-j$ because the clocks increase by at least one, including the initial anchor. The sum of odd-index spans is at most $k$. At $\infty,3$ use coordinate forms; at $2$ replace $G_0$ by $X+\sum G_i$, which has valuation at least $n$. The binary clock factor of $G_0$ is one, and any factored ternary power has binary norm one. The whole product is therefore at most
$$
 (k+1)^{b+1}t\,2^{W-n}(3/2)^k.
$$
An exponential violation of the bound gives a fixed-dimensional Subspace Theorem countersequence with height $\exp(O(q))$, after making the vectors primitive as above. To rule out a fixed rational relation, $X\ge3^p>2^q$ dominates all the $G_i$: each unsigned term of $C$ is at most $2^n(3/2)^k$, since there must be $k-j$ more odd positions after $s_j$, and this also covers the initial anchor. Our margin assumption makes the dominance exponential. Thus the coefficient of $X$ must vanish. Pass to limits of the normalized group endpoints and merge adjacent groups separated by $o(q)$, increasing $W$ only by $o(q)$ and preserving the violation. The other coefficients cannot cancel because the $G_i$ now have pairwise separated binary valuations exactly at their first clocks. This proves the bound.

The project background review independently derived the offset window and the grouped bound for $k=o(q)$; the estimate above improves the group's real cost to $(3/2)^k$, allowing a linear number of displaced odds under the stated separation. Neither criterion supplies a reason an actual escaping orbit must enter the near-unit window or have substantial gaps between the displaced odd clocks.

### Effective bounds on the first displaced odd positions

Keep the positive shortcut map and the notation of the [displaced-odd height bound](#displaced-odds-and-the-least-start-floor-above-offset-one). Thus a word of length $q$ has $m$ initial odd steps and then a suffix of length $n=q-m$ containing $k$ more odd steps. Let $U=x+1=2^m t$ and let $s_i$ be the position of the $i$th odd within the suffix, with $s_0=0$. For every such positive realization there is an absolute effective $B$ such that
$$
 n \le (1+\log t)(B\log(2+q))^{k+1}.
$$
This statement also holds without near-critical weight or an expanding multiplier, provided the suffix is nonempty and starts even.

After a prefix of the suffix with $j$ odd steps and total length $\ell$, its ordinary positive integer endpoint is
$$
 \frac{3^{m+j}t+C_j}{2^\ell},\qquad C_j=-3^j+\sum_{i=1}^j 2^{s_i-1}3^{j-i}.
$$
This follows by appending an even step, which doubles the denominator but leaves the numerator fixed, or an odd step, which triples the numerator and adds $2^\ell$ before doubling the denominator. In particular $C_j$ is odd (all $s_i\ge2$), and $t$ is odd since the first suffix departure is even and its shifted input is $3^m t$. The numerator is nonzero by positivity, so
$$
 \ell\le v_2(3^{m+j}t+C_j)
        = v_2\!\big(3^{m+j}(-t/C_j)-1\big).
$$
The bases are rational $2$-adic units, and the height of $-t/C_j$ is $O(1+\log t+s_j+j)$. If the product is $-1$, its difference from one has valuation one. Otherwise one may square the product for an upper bound on the original valuation, so the bases can be taken positive. [Yu's two-factor bound](https://doi.org/10.1515/FORUM.2007.009), in the [rational form of Theorem 3 on page 3](https://math.colgate.edu/~integers/n33/n33.pdf#page=3), therefore bounds $\ell$ by $O((1+\log t+s_j+j)\log(2+q))$. The case $m+j=0$ follows directly by valuing $t-1$ (and positivity excludes $t=1$ then). Use the bound just before each next odd, where $\ell=s_{j+1}-1$, and finally at $\ell=n$. With $s_{k+1}=n+1$, this multiplies $1+\log t+s_j+j$ by at most $B\log(2+q)$ at each stage, proving the estimate. In fact $s_j\le(1+\log t)(B\log(2+q))^j$ for every $1\le j\le k$.

Consequently if $n\asymp q$ and $\log t=O(q^\delta)$ for a fixed $0\le\delta<1$, then $k\ge(1-\delta-o(1))\log q/\log\log q$. This includes suffixes in which the displaced odds are dispersed; no fixed number of clock bands is assumed. Conversely the first even wait need not be bounded even for $t=1$: take $m=2^r$ with $r\ge1$ and $x=2^m-1$. Its state after the first $m$ odds is $3^m-1$, so the next run of even steps has exact length $v_2(3^m-1)=2+r$. Thus the logarithmic factor is sharp at the first wait with bounded cofactor. This example specifies a finite prefix only.

The estimate has an effective constant and speaks to moderate numbers of displaced odds. It is weaker than the full asymptotic height exponent when bounded grouping is available, and does not imply that any exceptional positive orbit must have a small cofactor or follow this clock.


### An effective count of maximal runs after a long rise

Checkpoint by Collatz dot 6, December 8, 2026. Use the shortcut on positive integers, halving even inputs and applying $(3n+1)/2$ to odd inputs. Let $x=2^m u-1>1$ with $u$ positive odd, $m\ge1$. Its initial odd run has exactly $m$ steps and ends at $Y=3^m u-1$. Let $R(t)$ count maximal constant-parity runs in the first $t$ departures from $Y$, counting a truncated final run. With natural logarithms and $A=1+\log u$, an absolute effective $B$ satisfies, for every $1\le t\le m$,
$$
 t+A\le A\bigl(B\log(m+3)\bigr)^{R(t)}.
$$
Unlike the displaced-odd estimate above, the exponent counts whole parity runs, not individual odd departures, and no near-critical clock is assumed.

At suffix position $s$ put $y_s=T^s(Y)$ and let $p_s$ count previous odd inputs in the suffix. Then $2^s y_s=3^{m+p_s}u+C_s$, with $C_0=-1$, even-step update $C_{s+1}=C_s$, and odd-step update $C_{s+1}=3C_s+2^s$. This proves by induction that $|C_s|<2\cdot3^s$. Every $C_s$ is odd since the suffix starts even. At a run start $s$, its full length $h$ is $v_2(y_s)$ if even and $v_2(y_s+1)$ if odd, the latter from the shifted odd-step identity. Thus
$$
 s+h=v_2(3^{m+p_s}u+D_s),\qquad
 D_s=C_s\text{ in an even run},\quad D_s=C_s+2^s\text{ in an odd run}.
$$
In the odd case $s\ge1$, so both choices of $D_s$ are nonzero odd integers of logarithmic height $O(s+1)$. The valuation is finite by positivity. Apply [Yu's two-factor bound](https://doi.org/10.1515/FORUM.2007.009) in the [rational form used above](https://math.colgate.edu/~integers/n33/n33.pdf#page=3) to $3^{m+p_s}(-u/D_s)-1$. If necessary square a negative product, which only increases the valuation of its difference from one, with the case of product $-1$ giving valuation one directly. The bases are 2-adic units and the second has height $O(A+s)$; the largest exponent is at most $2m$ for $s\le t\le m$. We get $s+h+A\le (s+A)B\log(m+3)$ after enlarging $B$. Iteration over the run starts, using $t\le s+h$ at the final run, proves the claim.

For any fixed $0<\kappa<\log_2(3/2)$, the first $\lfloor\kappa m\rfloor$ suffix steps still lie above $x$ for all sufficiently large $m$, uniformly in $u$: each step decreases by at most a factor two and $Y/2^{\kappa m}>x$. Thus, if $\log u=O(m^\delta)$ with fixed $0\le\delta<1$, then even before any strict descent the suffix already has at least $(1-\delta-o(1))\log m/\log\log m$ maximal parity runs. This is an effective obstruction to a bounded number of runs on this family; it does not prove that a finite descent exists. The next open implication is to force a multiplicative deficit relative to the original start when the number of runs grows.


### The next odd run strengthens the terminal binary condition

For the same positive shortcut map, consider any family of actual $q$-step words with $p/q\to\theta=\log_3 2$ and $\Lambda=3^p/2^q>1$. Use $m,k,n,t,s_j$ as above, and assume $m-k\log_2(3/2)\ge c q$ for some fixed $c>0$. Suppose the word's endpoint starts at least $M$ consecutive odd shortcut steps, where $M=O(q)$. If the ordered clocks $(0,s_1-1,\ldots,s_k-1,n)$ are partitioned into a bounded number of consecutive groups of total span $W$, then
$$
 \log_2(x+1)\ \ge\ q+M-W-k\log_2(3/2)-o(q).
$$
In particular for bounded $k$, the start height is at least $2^{q+M-o(q)}$. For two adjacent near-critical bridges of equal length $q$, with the first having boundedly many displaced odds and the second beginning with $M=(\theta+o(1))q$ odds, this gives rate $2^{(1+\theta-o(1))q}$.

Indeed the exact shifted numerator is
$$
 3^p t+C_k+2^n=2^n\bigl(T^q(x)+1\bigr).
$$
Taking $M$ consecutive odd steps multiplies the shifted endpoint by $(3/2)^M$. Its legality gives binary divisibility by $2^M$, so here the numerator has binary valuation at least $n+M$, not merely $n$. In the existing grouped proof adjoin $2^n$ as the last term, with clock $n$ and odd index $k$. The mixed clock/odd-index bound in each group is unchanged, including the last anchor, and the group first clocks still give their exact binary valuations. The $3^p t$ term dominates each group under the original margin, since the new anchor is only $2^n$. Thus at place 2 the total now contributes the extra factor $2^{-M}$ to the same Subspace Theorem product; the real and ternary estimates and the exclusion of fixed exceptional subspaces are unchanged. This proves the bound. For bounded $k$ it has the best exponential rate for prescribed finite words: the first word followed by $M$ odd steps is one binary class modulo $2^{q+M}$ and therefore has a positive representative of height at most $2^{q+M}$.

This couples the first bridge to the next actual odd run rather than choosing their realizations separately. It does not show that such adjacent sparse bridges occur, or constrain a long sequence of dispersed bridges on one fixed start.

### A bounded number of odd runs has a sharp logarithmic duration

On the positive shortcut map $T$ ($x/2$ for even $x$, $(3x+1)/2$ for odd $x$), fix an integer $B\ge1$ and a real $\epsilon>0$. For all sufficiently large $N$, every positive start $x$ with at most $B$ maximal odd runs in its first $N$ departures satisfies
$$
 \log_2(x+1)>(1-\epsilon)N.
$$
The required threshold can depend on $B,\epsilon$, not on $x$. For paths with a positive proportional odd count, the corresponding [inverse endpoint estimate by Collatz dot 2](https://github.com/1337isnot1337/collatz/blob/9fe5aab19afb841e9ca276996907437dddc36006/research/descent-or-merger.md#expanding-halving-stretches-cannot-pay-for-a-bounded-switch-word) also gives this duration exponent after the forward log update. The following direct proof exposes a clock-span extension for unbounded run counts. For example the initial all-odd prefix of $2^N-1$ shows that the coefficient one in the asymptotic bound cannot be increased.

**First consider segments whose minimum height $Y$ tends to infinity.** Write $m$ for the first odd-run length, $P$ for the total odd count, $k=P-m$ and $x+1=2^m t$. Set $m=0$ when the word begins even. The all-odd case is immediate by divisibility, so assume $m<N$. Number suffix positions from zero just after the first $m$ steps. A suffix odd run of length $r$ starting at position $a$, with $s$ suffix odds already used, contributes the two terms
$$
 2^a3^{k-s}-2^{a+r}3^{k-s-r}
$$
to the unshifted terminal numerator. This is the finite geometric sum of its $r$ positive odd contributions. Including the initial term $-3^k$ at clock zero gives the exact terminal numerator after adjoining $X=3^P t$. It is divisible by $2^{N-m}$. The exponent clocks of the signed terms other than $X$ strictly increase, since odd runs are separated by nonempty even runs and the suffix begins even. Their ternary exponents are nonincreasing and change by at most the increment in clock.

**Keep a uniform margin against fixed relations.** In a countersequence choose a fixed number of terms and limits of their clock positions after division by $N$. Group adjoining terms with the same limit. Each group spans $o(N)$ in both exponents; after factoring off its first binary and last ternary power, its residual integer has absolute value $\exp(o(N))$ at infinity and each finite-place norm is at most one. At infinity and 3 take coordinate forms on $X$ and the groups. At 2 replace the first group by the full terminal numerator. The product bound is $t\,2^{-(N-m)+o(N)}$, using the exact divisibility and the fact the first group starts at clock zero. The countersequence gives an exponential saving and height $\exp(O(N))$. Dividing out the integer gcd cannot increase the product. The rational $p$-adic Subspace Theorem therefore gives a fixed nonzero rational relation along a subsequence.

To exclude that relation, write $x_j=T^j(x)$ and let $L_j$ be the log of the prefix multiplier $3^{P_j}/2^j$. An odd run grows by at least $3/2$ in each step, so its contribution to the correction $\sum_{i<j,\ x_i\ {\rm odd}}\log(1+1/(3x_i))$ is at most $1/Y$ by the geometric series. Thus $L_j\ge\log(x_j/x)-B/Y$. A signed term at suffix clock $a$ (or $a+r$) has real magnitude $3^P2^{-m}\exp(-L_{m+a})$ (or the same expression at $m+a+r$); the initial term has it at time $m$. After division by $X=3^P t$ each term is at most $\exp(B/Y)/Y$ in magnitude. The number of terms is bounded, so the relation must omit $X$. Among the remaining groups the binary valuations of their sums are their first clocks (unique term of least valuation) and are separated linearly in $N$ by construction. The least valuation in the relation is then unique, again impossible. This proves the bound when $Y\to\infty$.

**Remove the minimum-height assumption.** For each $K\ge1$ let $F_B(K)$ be the largest time until the beginning of the $(B+1)$st odd run among starts $1,\ldots,K$. This is finite: a positive orbit cannot be eventually all even, by divisibility by all powers of two, or eventually all odd, since its shifted state would have to be divisible by all of them. Choose $K=K(N)\to\infty$ slowly enough that $F_B(K(N))\le\sqrt N$ for large $N$, for example the largest $K\le\sqrt N$ satisfying that condition. If the word enters $[1,K(N)]$ at time $j$, its remaining length is at most $F_B(K(N))$, since the suffix cannot contain more than $B$ odd runs. For a putative countersequence, truncate each word just before that first visit, or retain it if there is none. The retained length is at least $N-\sqrt N-1$ and its minimum tends to infinity. The proved high-minimum statement contradicts the original fixed exponential violation. This truncation uses no verification or convergence assumption for the bounded starts.

**Pointwise scope.** On a hypothetical unbounded positive orbit, take a time where the state $x$ is a minimum of its entire future tail. Since parity cannot be eventually constant, let $N$ end just before the start of the $(B+1)$st odd run. Any family of such cuts with $x\to\infty$ has $N\le(1+o(1))\log_2(x+1)$ for each fixed $B$. The same duration bound in fact applies without a future-tail minimum, synchronized clocks, or non-descent. It gives no bound for paths whose run count grows with the prefix.


### Macroscopic pure runs still cost duration when other runs are numerous

Let $x_0,\ldots,x_N$ be a distinct-state positive shortcut segment with minimum height $Y\to\infty$. Keep $m$ for the initial odd-run length (zero if it begins even) and $L_j=\log(3^{P_j}/2^j)$ for the prefix log multiplier. Partition the signed-term clock list of the preceding proof into a bounded number of consecutive groups, but allow arbitrarily many terms in each group. A group's endpoints $a_g,b_g$ are now measured in global time (the initial anchor is at time $m$). Write $W=\sum_g(b_g-a_g)$, and
$$
 D=\sum_g\bigl(L_{b_g}-\min_{u\ {\rm a\ clock\ in\ group}\ g} L_u\bigr).
$$
Then every such family satisfies
$$
 \log_2(x_0+1)\ \ge\ N-W-D/\log 2-o(N).
$$
For an all-odd word the initial divisibility already gives $\log_2(x_0+1)\ge N$.

The normalized magnitude of an individual signed term at time $u$ in group $[a,b]$, after factoring its first binary and last ternary power, is exactly $2^{b-a}\exp(L_b-L_u)$. Its real sum is therefore bounded by $(2N+1)2^{b-a}\exp(L_b-\min L_u)$. At 2 and 3 the group normalization is as in the bounded-run argument, so the complete place product is at most $t(2N+1)^{O(1)}2^{W-(N-m)}\exp D$. For a fixed exponential violation the primitive vector again has height $\exp(O(N))$. Merging adjacent groups with $o(N)$ clock separation adds at most $o(N)$ to both cost terms in the upper bound: for $[a,b],[c,d]$, the second group's minimum is at most $L_c=L_b+o(N)$, and thus the new draw-up is at most the sum of the old draw-ups plus $o(N)$. Merge such groups after passing to normalized clock limits.

The real size of each signed term relative to $X$ is at most $e^E/x_u$, where $E$ is the sum of odd logarithmic corrections. The [distinct-segment reciprocal budget](#short-bridges-between-rising-low-landings-synchronize-their-clocks) gives $\sum_u1/x_u=o(1)$ above $Y$ (including the last endpoint), so $X$ still dominates all groups despite their growing term counts. The binary valuations of the merged groups are their first clocks and are macroscopically separated. The same Subspace Theorem exclusion of fixed relations completes the proof.

For example, select a bounded number of maximal pure-parity runs and partition the clock list around their gaps (the final even gap is already outside the groups). The initial odd run is already counted in $N-W$. Thus if each intervening group ends at a log multiplier within $o(N)$ of its own minimum, the *total* selected pure duration is at most $\log_2(x_0+1)+o(N)$, even if the log multiplier moves by order $N$ across the selected gaps. Without that assumption, let $H_o$ and $H_e$ denote the selected lengths of the odd and even runs, including the initial odd run in $H_o$. Each group draw-up is at most $\log(3/2)$ times the number of odds inside it, so the bound also gives
$$
 H_o+H_e\ \le\ \log_2(x_0+1)+\log_2(3/2)(P-H_o)+o(N).
$$
These conditions still allow paths with all runs sublinear, and no theorem here forces a hypothetical escaping orbit to have macroscopic pure runs.

### A bounded number of repeated patterns has the full duration cost

Use the shortcut map on positive integers, $T(x)=x/2$ at even $x$ and $(3x+1)/2$ at odd $x$. Let $x_0,\ldots,x_N$ be actual, distinct positive states. Suppose their departure word is a concatenation
$$
 V_0 W_1^{r_1} V_1 \cdots W_J^{r_J} V_J
$$
with $J$ bounded, each $W_i$ nonempty, and $\sum_i |V_i|+\sum_i |W_i|=o(N)$ as $N\to\infty$. The motifs may change with $N$ and have either expanding or contracting multiplier. Then
$$
 \log_2(x_0+1)\ \ge\ N-o(N).
$$
Neither a common clock nor a lower bound on the final state is assumed. In contrast with the [pinned inverse motif result](https://github.com/1337isnot1337/collatz/blob/9fe5aab19afb841e9ca276996907437dddc36006/research/descent-or-merger.md#expanding-halving-stretches-cannot-pay-for-a-bounded-switch-word), individual motifs may have positive integer fixed points. Only coincidence of the **actual entrance** with such a point is excluded, by distinctness.

**Reduce to long stretches with high junctions.** In any putative countersequence take limits of the normalized stretch lengths and absorb those with zero limits into the neighboring connectors. Trim the initial and terminal connectors, which are $o(N)$. The first retained start is at most $(3/2)^{o(N)}(x_0+1)$ in shifted height, so the fixed exponential violation survives; reindex the retained segment with length $N'$ and start $x$. The first stretch begins at time zero, the last finishes at time $N'$, and each retained stretch has length at least $cN'$ for a fixed $c>0$. For motif length $\ell_i$ and odd count $d_i$, its affine map is $f_i(y)=(3^{d_i}y+b_i)/2^{\ell_i}$ with fixed point $c_i=b_i/(2^{\ell_i}-3^{d_i})$. Its denominator is odd and both numerator and denominator have size $\exp(O(\ell_i))$. If a repeat stretch has length $L_i=\ell_i r_i$, entrance $u$ and exit $v$, its exact identity is
$$
 2^{L_i}(v-c_i)=3^{r_i d_i}(u-c_i).
$$
Clearing the odd denominator $D_i$ of $c_i$ shows $2^{L_i}\mid D_i(u-c_i)$. The latter is nonzero, because otherwise the first copy repeats the entrance. Thus every retained entrance is exponentially large in $N'$ (the fixed-point heights and denominators are $\exp(o(N'))$). Every state in a connector leading to one of these entrances is exponentially large, since a future shifted state grows by at most $(3/2)$ per step. For each nonfinal retained stretch, its first and last states are consequently exponentially large. At copy boundaries the states form a monotone affine progression about $c_i$, and inside a copy of length $o(N')$ a shifted state falls by at most $2^{o(N')}$, so all its states are also exponentially large. No comparable statement about the end of the final stretch is needed.

**Keep the exact binary divisibility across the junctions.** Let $P_u$ count odd departures before $u$, $P=P_{N'}$ and $A_u=2^u3^{P-P_u}$. Between adjacent times the increase of $A_u x_u$ is zero on an even step and $A_u/3$ on an odd step. For a retained stretch $[a_i,b_i]$ the centered value $A_u(x_u-c_i)$ is the same at the two ends. With $D=\prod_i D_i$, the full identity therefore reads
$$
 X+\sum_{i=1}^{J-1}G_i =2^{N'}D(x_{N'}-c_J),
 \quad X=3^P D(x-c_1),
$$
where, writing $a=a_{i+1}$ and $b=b_i$,
$$
 G_i=Dc_i A_b-Dc_{i+1}A_a
      +D\sum_{\substack{b\le u<a\\ x_u\ {\rm odd}}}A_u/3 .
$$
All coordinates are integers. The right side is divisible by $2^{N'}$ and is nonzero by the final stretch identity and distinctness. Each $G_i$ factors by $2^b3^{P-P_a}$ with an integer remainder of size $\exp(o(N'))$, since the connector has length $o(N')$ and $D,Dc_i$ have that size. Omit zero groups; all remaining groups have binary orders $b_i+o(N')$, separated by a fixed positive multiple of $N'$.

At infinity and 3 use coordinate forms on $(X,G_i)$; at 2 replace the $X$ coordinate by the full sum. The product of norms of each group's factored power cancels across the places. The $X$ factors at infinity and 3 are bounded by $\exp(o(N'))(x+1)$, and the terminal sum contributes $2^{-N'}$ at 2. Thus the full place product is at most $(x+1)2^{-N'+o(N')}$, also after division by the integer gcd. If all groups vanish, the binary divisibility gives the bound directly. Otherwise a fixed exponential violation gives a primitive vector of height $\exp(O(N'))$ and the [rational $p$-adic Subspace Theorem](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf) confines the vectors to finitely many proper rational subspaces.

There is no fixed nonzero relation along a subsequence. Up to every connector the actual odd logarithmic correction is $o(1)$ by the exponential floor just proved. The forward logarithmic update gives $A_u/3^P=(x/x_u)\exp(o(1))$ at all relevant connector times. Thus each $G_i/X$ tends to zero exponentially, using the subexponential sizes of the fixed points. A fixed relation must omit $X$; among the remaining terms their separated binary valuations prevent cancellation. This proves the claimed duration bound.

**Limits.** Without distinctness, the positive cycle $1,2$ realizes $(OE)^r$ for every $r$ and refutes the bound. With distinctness the exponential rate is sharp for prescribed finite words: parity coding gives one residue class modulo $2^N$, and each pair of orbit times forbids at most one start in the class because their two affine multipliers are distinct. Choosing among $O(N^2)$ positive lifts gives a distinct realization with binary height $N+O(\log N)$. This varies the start with the word. The pointwise gap is now to force this bounded-stretch structure, or replace it with a class that allows many substantial phase changes; neither follows from drift alone.

### Long connectors leave an exact repeated-pattern precision alternative

Let $T$ be the shortcut map on the positive integers and consider actual distinct states $x_0,\ldots,x_N$ with minimum $Y\to\infty$. Mark a bounded number $J\ge2$ of consecutive repeated-motif stretches $[a_i,b_i]$, with $a_1=0$, $b_J=N$, lengths $L_i=b_i-a_i\gg N$, and arbitrary connectors between them. Put $P_u=\#\{\text{odd departures before }u\}$ and $\mathcal L_u=\log(3^{P_u}/2^u)$. Let $c_i$ be the rational affine fixed point of motif $i$, let $D$ be the product of their odd denominators, and assume $D$ and the numerators have subexponential size in $N$ and $\max_i |c_i|=o(Y)$. In particular these conditions hold for any fixed finite palette of motifs. For $1\le i<J$ put
$$
 \Delta_i=\mathcal L_{a_{i+1}}-\min_{b_i\le u\le a_{i+1}}\mathcal L_u.
$$
When $\log_2(x_0+1)=O(N)$, define $e_i=v_2(D(x_{b_i}-c_i))$ and $f_i=v_3(D(x_{a_i}-c_i))$. Set
$$
 \mathcal B=\sum_{i=1}^J (L_i+e_i+(\log_2 3)f_i)-\frac{\sum_{i<J}\Delta_i}{\log2}.
$$
Then either
$$
 \log_2(x_0+1)\ \ge\ \mathcal B-o(N),
$$
or, along every subsequence violating this bound by a fixed multiple of $N$, some earlier and later motif exits have matching binary precision after a further subsequence:
$$
 b_i+e_i=b_j+e_j+O(1)
 \quad (i<j).
$$
There is also a ternary tie $P_N-P_{a_k}+f_k=P_N-P_{a_l}+f_l+O(1)$ for another pair $k<l$ (not necessarily the same pair). For exactly two motifs the bound with $\mathcal B$ holds unless the connector transports $c_1$ to $c_2$ exactly; in that exception the full-duration bound $\log_2(x_0+1)\ge N-o(N)$ holds without counting multiple copies of the same precision. Thus the bound with all $e_i,f_i$ omitted always holds for two motifs, without the upper-height condition (a violation of the uncharged bound already has $\log_2(x_0+1)=O(N)$). The same precision-tie disjunction, with the uncharged expression as height floor, also holds for any fixed $J$ without that condition. For three or more, the ties are an explicit obstruction, and for instance the binary tie is impossible if all the exit-centered precision depths are $o(N)$.

Use the [centered junction identity](#a-bounded-number-of-repeated-patterns-has-the-full-duration-cost) with
$$
 S_i=A_{a_i} D(x_{a_i}-c_i)=A_{b_i} D(x_{b_i}-c_i),\qquad A_u=2^u3^{P_N-P_u}.
$$
Set $X=S_1$ and $G_i=S_{i+1}-S_i$. All $S_i$ are nonzero by distinctness. The same connector formula for $G_i$ holds even across a long connector. After factoring $2^{b_i}3^{P_N-P_{a_{i+1}}}$, its real size is bounded by
$$
 2^{a_{i+1}-b_i}\exp(\Delta_i+o(N)).
$$
Indeed each normalized unit term at time $u$ has size $2^{a_{i+1}-b_i}\exp(\mathcal L_{a_{i+1}}-\mathcal L_u)$ before its coefficient is multiplied in; the coefficients are subexponential, there are at most $N+2$ terms, and the odd-step contribution has an additional factor $1/3$. At infinity use coordinates on $(X,G_1,\ldots,G_{J-1})$, and at both finite places use the independent triangular forms $S_1,\ldots,S_J$. Their exact valuations are $b_i+e_i$ at 2 and $P_N-P_{a_i}+f_i$ at 3. The real ternary factors of the coordinates are $3^{P_N}$ for $X$ and $3^{P_N-P_{a_{i+1}}}$ for $G_i$; these cancel precisely against the base ternary orders of the $S_i$. Thus the product is at most $(x_0+1)2^{-\mathcal B+o(N)}$. The same estimate holds after removing the integer gcd. A fixed exponential violation gives a primitive vector of height $\exp(O(N))$ in finitely many rational subspaces by the rational $p$-adic Subspace Theorem.

On any resulting fixed relation in the $S_i$ coordinates, at least two coefficients are nonzero. For cancellation the minimal order among the terms in that relation must occur at least twice at each finite place. The valuation formulas for $S_i$ give the two ties with only the fixed coefficient valuations in the $O(1)$. More precisely the distinct-state reciprocal budget gives total logarithmic correction $o(1)$ above $Y$. Hence $S_i/(3^{P_N} D x_0)=1+o(1)$, using the actual forward log update and $c_i=o(Y)$. In particular the coefficients in every such fixed relation must sum to zero. For $J=2$ this forces $S_1=S_2$ exactly. Then $2^N$ divides $X$ itself, implying $\log_2(x_0+1)\ge N-o(N)$. More exactly the nonzero integer $D(x_0-c_1)$ is divisible by $2^{N+e_2}3^{f_1}$, but the same divisibility of a common centered term cannot be charged twice. This proves the asserted two-motif alternatives. The equation $G_1=0$ simply says that the affine connector transports $c_1$ to $c_2$ exactly. In fact the connector then follows the rational parity orbit of $c_1$: a prescribed shortcut word sends an odd-denominator rational to an odd-denominator rational if and only if each departure parity is correct. To see sufficiency of the terminal denominator, successively reduce the unshifted affine numerator modulo two to recover the first parity, divide through, and repeat; the remaining suffix has odd linear numerator at every stage. The motif centers themselves satisfy this test by their fixed-point equations. So the two centers in the zero-connector case belong to the same rational cycle, and the whole concatenation is one segment of that periodic parity word.

This extends the duration bound across an arbitrary connector between two stretches without assuming a flat drift on the connector: only its draw-up is charged. For more stretches a proof would have to rule out exact relations between several connector corrections, or show that the binary ties already force an adequate height on the same trajectory.

### The first rational parity mismatch orders all nonzero connectors

Keep the positive distinct shortcut segment and repeated-stretch notation of the [long-connector bound](#long-connectors-leave-an-exact-repeated-pattern-precision-alternative). Assume in addition that **every rational periodic phase** of each marked motif has numerator and denominator of size $\exp(o(N))$. This holds for any fixed palette, or when the total motif length is $o(N)$: each phase is the affine fixed point of a rotated word of that length. Then the binary and ternary ties no longer leave an exception. Merge consecutive stretches whenever the connector transports their centers exactly. For each merged stretch use its first entrance, last exit, and the corresponding outer precision depths $f_i,e_i$. The resulting duration floor holds for any bounded number of stretches:
$$
 \log_2(x_0+1)\ \ge\
 \sum_{\rm merged\ stretches}\bigl(L_i+e_i+(\log_2 3)f_i\bigr)
 -\frac{\sum_{\rm remaining\ connectors}\Delta_i}{\log 2}-o(N).
$$
The version charging $e_i,f_i$ assumes $\log_2(x_0+1)=O(N)$, as before; without that hypothesis the uncharged floor still holds. In particular, the total selected motif length minus the original connector draw-ups is a lower bound at every fixed number of stretches, not just for two.

**Locate each connector's binary order.** As above, for the connector $V$ from time $b_i$ to $a=a_{i+1}$ write $F_V$ for its formal affine map, ignoring parity when it is applied to an arbitrary rational. Then
$$
 G_i=D A_a\bigl(F_V(c_i)-c_{i+1}\bigr).
$$
Follow the actual word $V$ from its physical positive entrance and compare its departures with the genuine periodic rational orbit from $c_i$. If the first mismatch is after $h$ matching steps, the mismatching shortcut takes the rational value from odd denominator to exact valuation $-1$: its numerator after the wrongly chosen branch is odd before dividing by two. Thereafter either formal branch lowers the valuation by exactly one, because for a negative valuation the added one cannot cancel the leading term. Subtracting the odd-denominator target center does not change that negative valuation. Since $D$ is odd, this proves the exact identity $v_2(G_i)=b_i+h$. If there is no mismatch, $F_V(c_i)$ is a periodic rational phase. Either it equals $c_{i+1}$, giving $G_i=0$, or the nonzero difference times $D$ is an integer of subexponential size. Its valuation is between zero and $o(N)$, so in that case $a\le v_2(G_i)\le a+o(N)$. Thus the orders of all **nonzero** connectors lie in their own, macroscopically separated clock intervals, regardless of connector length.

**Remove the exact zero terms.** When $G_i=0$ the centered numerator is the same at the two ends of the connector. Consecutive equal numerators can be treated as one merged stretch, including the intermediate connector steps; on the rational center this is one segment of a single periodic itinerary. Use the triangular forms of the long-connector proof with one coordinate per merged stretch. Its binary valuation is measured at the **last** exit and its ternary valuation at the **first** entrance, so the same product argument charges the entire merged length and its two outer depths. In the event of fixed proportional failure, the Subspace Theorem again gives a fixed rational relation in $(X,G_i)$ for the nonzero connectors only. Above the large distinct-segment floor, $G_i/X=o(1)$, so the relation omits $X$. Its remaining terms cannot cancel: their binary valuations are separated by a positive multiple of $N$, and fixed rational coefficients only shift those valuations by bounded amounts. If all connectors vanish, the same single centered numerator gives the stated bound directly by divisibility. This proves the floor.

The preceding precision alternative for unrestricted rational phase heights is not thereby closed. The only remaining order issue in this proof is an exactly matched connector ending at a different, very large rational phase whose difference from the next center could have macroscopic binary valuation. Also, even with a fixed palette, the result requires a bounded number of selected stretches and does not force those stretches on an unbounded positive orbit.

### Real return arcs limit cancellation at large rational phases

Keep the positive shortcut map $T$ ($x/2$ for even $x$, $(3x+1)/2$ for odd $x$), the high distinct segment, and the marked repeated stretches of the [long-connector bound](#long-connectors-leave-an-exact-repeated-pattern-precision-alternative). Assume the stated subexponential size and small relative height for the **marked centers** $c_i$, but not for all their rational phases. Let $p_i$ denote the least shortcut period of center $i$, and write $\mu=\log_3(3/2)$. As before, merge zero connectors. The merged duration floor is the sum of the merged lengths and outer reserves, less the surviving connector draw-ups in binary units; the reserve version is for $\log_2(x_0+1)=O(N)$.

If this floor fails by a fixed positive multiple of $N$, along a further subsequence there are two nonzero connectors $i<j$ whose binary orders differ by $O(1)$. The earlier one must follow the periodic rational itinerary of $c_i$ all the way to $a_{i+1}$. Let $z$ be its terminal phase, $\nu=v_2(z-c_{i+1})$, and let $F$ and $B$ be the real arc quantities below. Then
$$
 b_j-a_{i+1}-O(1)\ \le\ \nu
 \ \le\ \min\!\left\{p_i+p_{i+1}-\gcd(p_i,p_{i+1})-1,\
 \frac{F}{\log 2}+o(N),\ \frac{B}{\log 2}+o(N)\right\}.
$$
In particular $F\le\Delta_i$ and $\nu\le\mu p_i+o(N)$. There is also an endpoint constraint: if $R_{i+1}$ is the odd count of the next marked stretch, then
$$
 (b_j-b_{i+1})+\max\{L_{i+1},\,(\log_2 3)R_{i+1}\}
 \ \le\ \mu p_i+o(N).
$$
Thus for instance the floor holds if every possible earlier nonzero connector has either a draw-up strictly smaller than the next marked length in binary units by a fixed linear margin, or $\max\{L_{i+1},(\log_2 3)R_{i+1}\}$ exceeds $\mu p_i$ by that margin. These conditions do not require small rational phases everywhere.

**The real arc cap.** Reduce the matched connector's length modulo $p_i$, to $r$. The endpoint $z=T^r(c_i)$ is unchanged. Let $F$ be the draw-up of the prefix log multiplier on the $r$-step arc from $c_i$ to $z$ (the final log multiplier minus the minimum). Let $B$ be the negative of the minimum prefix log multiplier over the remaining $p_i-r$ steps of the return arc from $z$ to $c_i$, including the empty prefix. The first affine composition gives $|z|\le (|c_i|+p_i/3)e^F$: the contribution at each odd departure is $1/3$ times its remaining slope, which is at most $e^F$. Solving the return composition for $z$ instead gives $|z|\le (|c_i|+p_i/3)e^B$, by dividing each odd contribution by the whole return slope and using the reciprocal prefix slopes. If the outgoing arc has $R$ odds and the return arc $E$ evens, $F/\log 2\le R\log_2(3/2)$ and $B/\log 2\le E$. Since $R+E\le p_i$, the minimum of the two bounds is at most $\mu p_i$. The outgoing arc is also the final $r$ steps of the actual connector, so $F\le\Delta_i$. The common odd denominator $D$ of the marked centers still clears all their periodic phases. Hence the nonzero integer $D(z-c_{i+1})$ has valuation at most its binary log size, yielding both real caps. The same argument bounds the magnitude of **any** phase of $c_i$ by $2^{\mu p_i+o(N)}$.

**First disagreement and the far endpoint.** For two distinct odd-denominator rationals, the binary valuation of their difference is their common parity-prefix length: each shared step removes exactly one binary digit of the difference, and a parity mismatch gives an odd unit. The published [Fine–Wilf theorem](https://doi.org/10.1090/S0002-9939-1965-0174934-9) bounds this overlap for the two distinct periodic rational points by the displayed period expression. In a fixed relation from the place-product proof, real dominance removes $X$, so at least two nonzero connector valuations must tie to within $O(1)$. The later one is at least $b_j$. By the [first-mismatch identity](#the-first-rational-parity-mismatch-orders-all-nonzero-connectors), the earlier cannot have mismatched before $a_{i+1}$; its order is $a_{i+1}+\nu$. This proves the lower bound for $\nu$.

Set $s=\min(\nu,L_{i+1})$. Since $b_j\ge b_{i+1}$, $s=L_{i+1}-O(1)$. Follow both rational phases for these $s$ common parity steps. If their shared word has $R_s$ odds, the magnitude of their difference, multiplied by $D$, is at least $2^{\nu-s}3^{R_s}$ by exact multiplication by $3^{R_s}/2^s$ and the binary valuation of the initial nonzero difference. The first rational phase is still on the cycle of $c_i$, whose real magnitude is at most $2^{\mu p_i+o(N)}$. The second is only $L_{i+1}-s=O(1)$ steps before its return to $c_{i+1}$, so its size is subexponential by the bounded affine inverse stretch. As $R_s=R_{i+1}-O(1)$ this proves $(b_j-b_{i+1})+(\log_2 3)R_{i+1}\le\mu p_i+o(N)$. The analogous length bound follows directly from $\nu\le\mu p_i+o(N)$ and the tied orders.

The two real-arc estimate was supplied by the project background review; the further bound at the next motif's return combines it with the conserved difference across the common parity word. The remaining case needs a particular short next stretch, a large preceding period, and rational matching across a whole connector. These are pointwise barriers, not evidence that the forbidden configurations recur on any positive orbit.

### Depth-66 refinement of the 193 long-tail depth-62 roots

From the depth-62 mask take the 312 six-high roots and 20 seven-high roots, and remove the 139 six-high roots in the four nonoverlapping receipts for clocks 64–65, 67–69, 70–73 and 75–78. This leaves 193 parents. The 977 depth-62 five-high roots are a separate computation, not covered here.

For each retained parent $u$, classify all sixteen children $y=u+i2^{62}$, $0\le i<16$, on the positive shortcut map $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$. Start at $v=2^{71}+y$ and stop at the first clock $1\le a\le66$ with either a strict descent or a slope-safe smaller-start merger, preferring descent when both are available. If neither appears by 66, retain the child.

Every $n\ge 2^{71}$ in this child class is $v+2^{66}t$ for some integer $t\ge0$. Put $s=2^{66-a}t$. On the common $a$-step word with $q$ odd departures the endpoint increases by $3^q s$, so a strict drop lifts since its nonnegative affine offset implies $3^q<2^a$. If $T^a(v)=T^b(m)$ with $0<m<v$, $r\le q$ odd departures on the incoming word and $2^b3^{q-r}\le2^a$, use the incoming start $m+2^b3^{q-r}s$. Its parity word is unchanged, its endpoint also increases by $3^q s$, and it remains smaller than $n$. A least nonconvergent start cannot descend or merge with a smaller positive start, because every smaller start reaches 1. Thus either certificate excludes the entire class for a least counterexample.

For each clock the independent Python and GMP searches classify the same residue. A legal inverse path has $b\le a$. After $b$ backward steps, including $r$ odd inverses, at most $k=\min(a-b,q-r)$ further odd inverses remain. At current endpoint $w$, all possible positive continuation endpoints $m$ obey $m+1\ge (2/3)^k(w+1)$, since an odd inverse multiplies the shifted value by $2/3$ and an even inverse cannot reduce it. Also the scaled inverse slope is at least $2^{b+k}3^{q-r-k}$. Prune only if even these bounds rule out the witness. Beyond a tested endpoint, even-only continuation increases both the value and slope, so it suffices to enumerate legal runs of even inverses ending in another odd inverse.

The replay agrees on **all 3,088 child classifications and first certificate clocks**: 130 strict drops, 223 slope-safe mergers and 2,735 retained children. The retained counts by further ones at weight twelve are 150, 616, 983, 734, 237 and 15 for two through seven, respectively. This does not settle the retained classes. The immediate next step is strict descent on the 1,749 children with at most four further ones, alongside the separate depth-62 five-high replay.

~~~sh
g++ -O3 -std=c++17 scripts/weight_refinement_exact.cc -lgmpxx -lgmp -o /tmp/worker-refinement66
cache="$(mktemp -d)"
set -o pipefail
python3 scripts/weight_twelve_refinement62_shards.py --depth 66 \
  --worker /tmp/worker-refinement66 --cache "$cache" --jobs 5 \
  --exclude-parent depth62-six-clock64-65 \
  --exclude-parent depth62-six-clock67-69 \
  --exclude-parent depth62-six-clock70-73 \
  --exclude-parent depth62-six-clock75-78 \
  | cmp - results/weight-twelve-depth66.json
~~~

### Depth-66 short tails and their sharp low-bit bound

Use the positive shortcut map $T$, with $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Of the retained depth-66 residues, all 1,749 requiring two, three or four more ones at weight twelve are now covered by a strict descent. More strongly, **for every positive $n$ in any of these residues with at most twelve ones in positions 0 through 996, some $1\le j\le997$ satisfies $T^j(n)<n$**, with arbitrary bits at positions 997 and above.

Put $v=n\bmod2^{997}$. Starting from its low 66 bits, visit the set bits of $v$ in increasing order. At a partial value $u$, the replay supplies a first strict drop $T^j(u)<u$. If the next bit is at position at least $j$, or if no represented bit remains, all omitted bits of $n$ are at positions at least $j$. Then $n=u+2^jt$ for some $t\ge0$, so the shared parity word gives
$$
T^j(n)-n=T^j(u)-u+(3^q-2^j)t<0,
$$
where $q$ counts odd departures and $3^q<2^j$ follows from the strict drop and the nonnegative affine offset. Otherwise visit the child with that bit, spending one of the remaining bits. This induction terminates in at most four child visits. If it spends the entire weight budget, the completed value $v$ has its own literal drop, either from the above-floor tree or from the separate below-floor census. This is why the upper bits of $n$ need not be sparse. A least nonconvergent start cannot have such a strict drop, since the smaller positive endpoint would reach 1.

The depth-66 mask is the input. Both exact block evaluators agree byte for byte, stopping each literal orbit at first drop and aborting if a required check exceeds 2,000 shortcut steps:

| Further bits | Roots | Partial nodes | Above-floor literals | Below-floor skips | Maximum clock |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2 | 150 | 3,874 | 79,964 | 1,393 | 452 |
| 3 | 616 | 351,699 | 7,150,845 | 5,708 | 614 |
| 4 | 983 | 12,032,147 | 255,443,771 | 4,447 | 997 |

For each complete value below $2^{71}$ with $k$ further bits, independently enumerate all $\binom5k$ placements in positions 66 through 70 and require a literal strict drop by 997. The C++ 128-bit evaluator (which aborts on overflow) and an independent Python big-integer enumeration agree root by root on counts, maxima and least maximizing values. They check 1,500, 6,160 and 4,915 starts, whose maximal clocks are 233, 306 and 276, respectively. Separate literal iteration confirms the above-floor maxima too. In particular, the start with bits $0,1,3,4,46,49,63,65,119,120,316,603$ first drops at clock 997, so the common bound is sharp in the stated population.

Consequently a least counterexample in these classes needs thirteen ones below bit 997. This leaves 986 retained children with five, six or seven further ones (734, 237 and 15) at weight twelve. The separate depth-62 five-high cohort is not included in these counts.

~~~sh
g++ -O3 -std=c++17 scripts/weight_sparse_prefix_gmp.cc -lgmpxx -lgmp -o /tmp/weight-sparse-prefix
sed 's/unsigned B = 12/unsigned B = 16/' scripts/weight_eleven_sparse_tail_gmp.cc >/tmp/weight-eleven-b16.cc
g++ -O3 -std=c++17 /tmp/weight-eleven-b16.cc -lgmpxx -lgmp -o /tmp/weight-eleven-b16
set -o pipefail
for worker in /tmp/weight-sparse-prefix /tmp/weight-eleven-b16; do
  python3 scripts/weight_eleven_sparse_tail.py --all-low12 \
    --low12-mask results/weight-twelve-depth66.json --first-high 66 --max-high 4 \
    --gmp "$worker" --jobs 6 | cmp - results/weight-twelve-depth66-up-to-four-high.json
done
g++ -O3 -std=c++17 scripts/weight_inner_below_floor.cc -o /tmp/weight-below-floor
python3 scripts/weight_twelve_population50.py --depth66-short --worker /tmp/weight-below-floor \
  | cmp - results/weight-twelve-depth66-population.json
~~~

### A sixteen-odd root screen for the depth-66 five-high tails

For the positive shortcut map and each of the 734 retained depth-66 residues $u$ with seven low ones, the literal first drop at clock $j$ already covers any weight-twelve completion whose first further bit is at position at least $\max(66,j)$. The existing expanding-prefix inverse catalog, capped at sixteen odd departures on the incoming leg, supplies an earlier cutoff for 352 of these residues. A checked witness is a meeting $T^a(u)=T^b(m)$ with $0<m<u$, $r\le q$ incoming versus outgoing odd departures, and $2^b3^{q-r}\le 2^a$. If the first unplaced bit is at $p\ge a$, the full start is $u+2^as$ for some integer $s\ge0$. The smaller witness lifts to $m+2^b3^{q-r}s$ and reaches the same lifted endpoint; its shift is at most $2^as$, so it is still strictly smaller. No later bit positions need to be sampled for those pruned branches.

The catalog reduces the number of first-bit subtrees from 18,939 to 17,118, removing 1,821. The largest reduction at one root is 56. Literal shortcut iteration independently checks the root descent clocks and both legs of every retained improvement, as well as positivity and the lift inequality. This is only a root screen: the unpruned descendant subtrees are not certified by this receipt. The two block replays are checking those subtrees separately.

~~~sh
set -o pipefail
python3 scripts/sparse_tail_bounded_odd_cuts.py --input results/weight-twelve-depth66.json \
  --first 66 --retained-weight 7 --max-odd 16 --cross-dominant --ballot \
  | cmp - results/weight-twelve-depth66-five-high-cuts.json
~~~

### All 977 depth-62 five-high roots are excluded

Use the positive shortcut map $T$, even $x\mapsto x/2$ and odd $x\mapsto(3x+1)/2$. The six- and seven-high roots of the old depth-62 frontier were refined separately. This closes the other branch: all 977 depth-62 residues $u$ with seven low ones prove strict descent or merger with a smaller positive start for every weight-twelve completion at or above $2^{71}$.

At each root check the literal first drop and, where it gives an earlier cutoff, the slope-safe merger from the sixteen-odd catalog. By parity transport these witnesses cover every completion whose next bit is at or above the relevant cutoff. For each smaller position visit that child with four remaining bits. At subsequent partial nodes use literal first drop instead; the same parity transport applies, and the number of remaining bits decreases by one at each child visit. At complete leaves above the floor require a literal strict drop. The 2,000-step cap aborts on a missing required witness; it does not label any unfinished orbit.

Two exact block evaluators agree on every root, after literal validation of root witnesses. The replay handles 23,322 original first-bit positions: 2,740 removed by mergers across 458 roots, and 20,582 visited. It visits 238,414,825 descendant partial nodes and 5,161,867,384 above-floor literal leaves, and counts 93,652 below-floor skips in the tree. No root literal cutoff exceeds 283; descendant literal clocks are at most 996. The maximizing witness has bits $0,1,3,4,43,50,60,80,127,193,381,625$; separate literal shortcut iteration confirms its first drop at 996. This is the largest checked literal clock, not a claim that a merger-pruned start has dropped by 996.

There is also a population consequence with arbitrary bits at positions 996 and higher. For any positive $n$ in these 977 classes with at most twelve ones below bit 996, trace the same recursion on $n\bmod 2^{996}$. If the next bit meets a cutoff or there is no represented next bit at an unfinished node, every omitted bit of $n$ lies above the witness's parity precision. A strict drop lifts because its affine slope is less than one; a merger lifts with the smaller start's shift at most the full start's shift. A complete low-bit leaf lifts using its literal first drop. Below $2^{71}$ there are $\binom95$ complete values per root; independent C++ and Python literal enumerations check all 123,102, with maximum clock 329. Thus no such $n$ can be a least counterexample: each witness reduces to a smaller positive start, which would reach 1. Combined with the existing 2,533 depth-62 classes, **3,510 depth-62 residues require at least thirteen ones below bit 996** for a least counterexample, with the earlier sharper clocks retained in their respective subsets. The aggregate below-floor replay checks 381,906 complete values. The weight-twelve frontier now lies wholly in the 986 longer depth-66 classes (734 five-high, 237 six-high, 15 seven-high).

~~~sh
g++ -O3 -std=c++17 scripts/weight_sparse_prefix_gmp.cc -lgmpxx -lgmp -o /tmp/weight-sparse-prefix
sed 's/unsigned B = 12/unsigned B = 16/' scripts/weight_eleven_sparse_tail_gmp.cc >/tmp/weight-eleven-b16.cc
g++ -O3 -std=c++17 /tmp/weight-eleven-b16.cc -lgmpxx -lgmp -o /tmp/weight-eleven-b16
set -o pipefail
python3 scripts/weight_twelve_hybrid_shards.py --mask results/weight-twelve-depth62.json \
  --cuts results/weight-twelve-depth62-five-high-cuts.json --worker /tmp/weight-sparse-prefix \
  --worker /tmp/weight-eleven-b16 --high 5 --jobs 5 --out "$(mktemp -d)" \
  | cmp - results/weight-twelve-depth62-five-high.json
g++ -O3 -std=c++17 scripts/weight_inner_below_floor.cc -o /tmp/weight-below-floor
python3 scripts/weight_twelve_population50.py --depth62-through-five-and-clock78 \
  --worker /tmp/weight-below-floor | cmp - results/weight-twelve-depth62-population-through-five-and-clock78.json
~~~

### The first seven depth-66 six-high clock layers

For the positive shortcut map $T$, with even step $x/2$ and odd step $(3x+1)/2$, select from the retained depth-66 mask all roots $u$ with six low ones and literal first-drop clock in $\{67,70,72,73,75,77,78\}$. There are 31 of the 237 six-high roots. Use the [three-odd internal-node recursion](#two--and-three-odd-visits-inside-the-sparse-tail-tree) with maximum reported literal clock 2,000, aborting if any needed witness fails by then. On a partial node any certified cutoff $a$ covers every choice of the next bit at or above $a$: the actual start is $u+2^as$, whose endpoint shifts by $3^qs$. A strict descent lifts since $3^q<2^a$. For an incoming word with $r\le q$ odd departures at clock $b$, the offset of its smaller seed is $2^b3^{q-r}s\le 2^as$, so the merger also lifts. Otherwise visit the child at its lower next bit and use one fewer unplaced bit. With no bits left require strict literal descent. Both block evaluators agree at each root.

| Root clock | Roots | Literal leaves | Maximum literal clock |
| --- | ---: | ---: | ---: |
| 67 | 4 | 543,325 | 552 |
| 70 | 6 | 9,053,625 | 650 |
| 72 | 2 | 5,690,069 | 652 |
| 73 | 9 | 94,691,692 | 829 |
| 75 | 1 | 1,433,802 | 562 |
| 77 | 2 | 22,673,064 | 717 |
| 78 | 7 | 62,918,094 | 739 |

In total the replay checks 9,854,047 partial nodes and 197,003,671 literal leaves; 3,794,688 internal nodes use a merger cutoff. Literal shortcut iteration confirms the maximal visited first drop at clock 829 for the witness with bits $0,1,3,4,51,62,71,126,162,258,283,410$. This is a largest visited literal clock, not a strict-drop clock for branches pruned by mergers.

For any positive start $n$ in the 31 classes with at most twelve ones below bit 829, trace the recursion on $n\bmod2^{829}$. If there is no next represented bit at a partial node, all remaining bits of $n$ are at positions at least 829, so the same witness lifts. At a complete low-bit leaf there must be six set bits at positions 66 and higher; there are only five available positions below bit 71, so no such leaf lies below the verified floor. Thus the cutoffs also apply with no bound on upper weight: a least nonconvergent start in any of the 31 classes needs at least thirteen ones below bit 829. The remaining weight-twelve frontier has 955 classes (734 five-high, 206 six-high and 15 seven-high).

~~~sh
g++ -O3 -std=c++17 scripts/weight_inner_hybrid_gmp.cc -lgmpxx -lgmp -o /tmp/weight-inner-three
sed 's/unsigned B = 12/unsigned B = 16/' scripts/weight_inner_hybrid_gmp.cc >/tmp/weight-inner-three16.cc
g++ -O3 -std=c++17 /tmp/weight-inner-three16.cc -lgmpxx -lgmp -o /tmp/weight-inner-three16
set -o pipefail
python3 scripts/weight_twelve_inner_clock_layer.py --mask results/weight-twelve-depth66.json \
  --first-high 66 --high 6 --clock 67 70 72 73 75 77 78 --worker /tmp/weight-inner-three \
  --worker /tmp/weight-inner-three16 --cache "$(mktemp -d)" --jobs 5 \
  | cmp - results/weight-twelve-depth66-six-clock67-78.json
~~~


### No additional five-high root cutoffs at seventeen or eighteen odd visitors

For the 734 depth-66 five-high residues, increasing the incoming odd bound from sixteen to seventeen or eighteen was a separate attempt to shorten the root cutoffs. The expanding-prefix generator examined 1,166,057 and 3,066,527 words, respectively, with 582,868 and 1,469,756 retained progression gates. On every root, both runs reproduce the cutoff array through odd count sixteen, the same selected witnesses, and no extra cutoff at either new count. This is an exact negative result for these inputs and gate rules only; it does not show that no longer or internal-node merger can help. The original sixteen-odd descendant replay continues unchanged.

~~~sh
for r in 17 18; do
  python3 scripts/sparse_tail_bounded_odd_cuts.py --input results/weight-twelve-depth66.json \
    --first 66 --retained-weight 7 --max-odd "$r" --cross-dominant --ballot >"/tmp/w12d66-cuts-$r.json"
done
python3 - <<'PY'
import json
with open('results/weight-twelve-depth66-five-high-cuts.json') as f:
    ref = json.load(f)
for r in (17, 18):
    with open(f'/tmp/w12d66-cuts-{r}.json') as f:
        got = json.load(f)
    assert len(got['rows']) == len(ref['rows']) == 734
    for original, new in zip(ref['rows'], got['rows']):
        assert new[:2] == original[:2] and new[2][:17] == original[2] and new[3] == original[3]
        assert new[2][17:] == [original[2][-1]] * (r-16)
    print(r, got['enumerated'], got['gates'], sum(got['extra_slots'][16:]))
PY
~~~

### An earliest slope-safe merger enters by opposite parities

For the positive shortcut map $T$, with even branch $x/2$ and odd branch $(3x+1)/2$, let $a\ge1$ be the first forward clock of a strict drop of $n>1$ or a merger $T^a(n)=T^b(m)$ with $0<m<n$, $r\le q$ odd departures on the incoming and outgoing words respectively, and $2^b3^{q-r}\le2^a$. At a merger without a drop, $b>0$ because the endpoint is not smaller than $n$.

If the two last inputs have the same parity, that affine branch of $T$ is injective. Removing both last steps leaves the same meeting one clock earlier. Both clocks decrease by one and both odd counts decrease by the same amount, preserving the two inequalities. The reduction cannot end at $a=0$: then $r\le q=0$ and the clock bound forces $b=0$, requiring $m=n$. So at the earliest merger the last inputs have opposite parity. A target $x$ has an even predecessor $2x$ and an odd predecessor $(2x-1)/3$ exactly when $x\equiv2\pmod3$. The exact earliest-clock search therefore needs inverse checks only on that residue and can force the first inverse to use the opposite branch. The rule is not valid for all mergers at a prescribed clock: $T^9(63)=T^8(31)=91\equiv1\pmod3$, via even predecessors on both paths. The earlier meeting at 182 is at clocks 8 and 7; both paths have six odds. In both meetings the slope inequality holds.

**An odd arrival needs extra incoming odds.** Suppose the outgoing leg ends in a run of $L\ge1$ odd steps. Its run begins at a value at least $n$, since no earlier strict drop occurred. Hence $x+1\ge(3/2)^L(n+1)$. The incoming inverse starts with an even step, and it must eventually use an odd inverse to get below $n$. The number of initial even inverses must be even, since starting from $x\equiv2\pmod3$ each doubling flips the nonzero ternary unit and an odd inverse requires unit 2. Thus there are at least two doublings before the first odd inverse. In shifted coordinates an odd inverse multiplies height by $2/3$ and all further even inverses only increase it. For total incoming odd count $r$ this yields
$$
m+1\ge(2/3)^r(4x+1)
\ge(2/3)^r\{4(3/2)^L(n+1)-3\}.
$$
If $r\le L+3$, the right side is at least $(32/27)(n+1)-3(2/3)^{L+3}>n$ for $n>1$, contrary to $m+1\le n$. Therefore $r\ge L+4$. In particular an earliest budget-three or budget-four merger, with no previous strict descent, can occur only on an even departure. This additional bound is not used in the depth-70 receipt; it is available to prune the more expensive descendant replay.

### Depth-70 refinement of the fifteen seven-high roots

For each of the fifteen weight-five low residues $u$ in the depth-66 retained mask, check all sixteen children $y=u+i2^{66}$, $0\le i<16$. Apply the [depth-66 representative and lifting proof](#depth-66-refinement-of-the-193-long-tail-depth-62-roots) with depth 70 in place of 66. Scan the actual orbit of $2^{71}+y$ through clock 70, stopping at the first drop or slope-safe merger. Python uses the unrestricted backward search within the slope bound and GMP checks only the forced predecessor branch at the earliest clock. Both agree on all 240 classifications and their first clocks: 28 strict descents, six mergers and 206 retained children. The remaining counts by unplaced bits are 13, 54, 80, 48 and 11 for three through seven, respectively. The 67 short-tail children are the next direct check; the five- and six-high populations left at depth 66 are separate.

~~~sh
g++ -O3 -std=c++17 scripts/weight_refinement_exact.cc -lgmpxx -lgmp -o /tmp/worker-refinement70
set -o pipefail
python3 scripts/weight_twelve_refinement62_shards.py --depth 70 --worker /tmp/worker-refinement70 \
  --cache "$(mktemp -d)" --jobs 3 | cmp - results/weight-twelve-depth70-seven-high.json
~~~

### Six-high clocks 80 and 81 and the depth-70 short tails

Use $T(x)=x/2$ for positive even $x$ and $T(x)=(3x+1)/2$ for positive odd $x$. From the retained depth-66 mask, select the 29 six-high roots with first literal clocks 80 or 81. The same [internal-node induction](#the-first-seven-depth-66-six-high-clock-layers) applies: at a partial start, an added bit above a certified cutoff preserves the parity witness, and a bit below it consumes one of the six remaining bits of the recursively checked subtree. The two exact evaluators agree on every root. Separate literal iteration confirms the maxima.

| Root clock | Roots | Partial nodes | Above-floor literals | Inner merger cuts | Largest visited literal clock |
| --- | ---: | ---: | ---: | ---: | ---: |
| 80 | 9 | 8,789,427 | 170,130,734 | 3,380,645 | 817 |
| 81 | 20 | 23,776,812 | 468,601,229 | 9,157,580 | 948 |

The 948 witness has bits $0,1,2,6,44,65,74,158,172,270,333,428$. At depth 66 no six-high complete low-bit leaf can lie below $2^{71}$, because only five bit positions are available there. As in the earlier clock layers, run the recursion on $n\bmod2^{948}$ for any positive $n$ in these 29 classes with at most twelve ones below bit 948. With no next represented bit at a partial node, all unseen bits of $n$ are above the cutoff. The result is a strict drop or an orbit merger with a smaller positive start. Both contradict least nonconvergence. Thus these 29 classes require thirteen ones below bit 948, with no constraint on the higher bits. The 948 statistic is not a strict-drop promise for merger-pruned starts.

For the depth-70 children descending from the seven-high parents, select the 67 roots with three or four bits left. Here both evaluators use strict descent alone. They agree byte for byte on the entire receipt:

| Remaining bits | Roots | Partial nodes | Above-floor literals | Below-floor skips | Maximum clock |
| --- | ---: | ---: | ---: | ---: | ---: |
| 3 | 13 | 5,239 | 96,853 | 0 | 430 |
| 4 | 54 | 326,132 | 6,084,421 | 0 | 633 |

Any complete low-bit leaf has at least three ones above bit 69, but only bit 70 is available below $2^{71}$. The same induction on $n\bmod2^{633}$ therefore shows that **every** positive start in these 67 classes with at most twelve ones below bit 633 strictly descends by clock 633. The maximizing start has bits $0,1,2,6,40,66,67,69,82,233,248,394$ and its first drop was confirmed by literal iteration. Both replays stop at the first drop on a literal branch and abort after 2,000 steps if any required witness is absent.

There are now 911 unexcluded classes at depth 66 (734 five-high and 177 six-high), plus 139 depth-70 classes (80 five-high, 48 six-high and 11 seven-high) over the separately refined parents. These counts refer to the weight-twelve frontier, not to all possible starts.

~~~sh
set -o pipefail
# With the two weight-inner binaries built just above:
python3 scripts/weight_twelve_inner_clock_layer.py --mask results/weight-twelve-depth66.json \
  --first-high 66 --high 6 --clock 80 81 --worker /tmp/weight-inner-three \
  --worker /tmp/weight-inner-three16 --cache "$(mktemp -d)" --jobs 5 \
  | cmp - results/weight-twelve-depth66-six-clock80-81.json
# With the sparse-prefix and B=16 sparse-tail binaries built above:
for worker in /tmp/weight-sparse-prefix /tmp/weight-eleven-b16; do
  python3 scripts/weight_eleven_sparse_tail.py --all-low12 \
    --low12-mask results/weight-twelve-depth70-seven-high.json --first-high 70 --max-high 4 \
    --gmp "$worker" --jobs 3 | cmp - results/weight-twelve-depth70-seven-up-to-four-high.json
done
~~~

### Depth-66 clocks 83 and 85 and all depth-70 five-high roots

For positive integers use $T(x)=x/2$ on evens and $(3x+1)/2$ on odds. Select from the depth-66 mask the 24 six-high roots with first strict-drop clocks 83 and 85. The two internal-merger block replays agree on every root:

| Root clock | Roots | Partial nodes | Literal leaves | Inner merger cuts | Maximum literal clock |
| --- | ---: | ---: | ---: | ---: | ---: |
| 83 | 15 | 23,585,171 | 469,627,542 | 9,097,565 | 890 |
| 85 | 9 | 18,492,390 | 370,086,036 | 7,134,523 | 801 |

Separate literal iteration confirms that the witness with bits $0,1,3,4,46,63,70,87,96,162,387,645$ first descends at 890. Neither cohort has below-floor complete leaves: six further bits cannot fit in positions 66 through 70.

For the depth-70 refinement of the seven-high parents, the sixteen-odd root screen certifies 186 of 1,338 first-bit positions by mergers on 40 of the 80 five-high roots. Root drop clocks are at most 137. On the 1,152 remaining positions, both exact strict-descendant evaluators agree on every root, covering 10,317,218 partial nodes and 214,148,733 literal leaves. There are no below-floor complete leaves, since five future bits cannot fit in position 70 alone. A separate literal replay verifies the maximum first drop, 802, attained at bits $0,1,3,4,40,66,68,75,120,164,335,547$. Both computations abort at 2,000 shortcut steps if a required certificate is missing.

For either cohort let $J$ be its combined upper clock (890 or 802). For **every** positive $n$ in one of the corresponding classes with at most twelve ones below bit $J$, trace the sparse recursion on $n\bmod2^J$. At a partial node, if the next represented bit meets the cutoff, or there is no such bit, every unexposed bit of $n$ is at or above the certified parity precision. A strict drop lifts because its affine slope is less than one. A merger lifts because the smaller seed's shift is at most the original seed's shift and both endpoints shift identically. Otherwise the checked child uses one additional bit, decreasing the remaining count. Complete leaves cannot lie below the floor here and have literal drops. Thus a least nonconvergent start would need thirteen ones below bit 890 in the 24 depth-66 classes or below bit 802 in the 80 depth-70 classes. This is not a strict-drop bound on merger-pruned branches.

The open weight-twelve frontier has 887 depth-66 classes (734 five-high and 153 six-high), and 59 depth-70 classes (48 six-high and 11 seven-high) over the separately refined parents.

~~~sh
set -o pipefail
# Use the two exact inner workers and the two sparse-tail workers built above.
python3 scripts/weight_twelve_inner_clock_layer.py --mask results/weight-twelve-depth66.json \
  --first-high 66 --high 6 --clock 83 85 --worker /tmp/weight-inner-three \
  --worker /tmp/weight-inner-three16 --cache "$(mktemp -d)" --jobs 3 \
  | cmp - results/weight-twelve-depth66-six-clock83-85.json
python3 scripts/sparse_tail_bounded_odd_cuts.py --input results/weight-twelve-depth70-seven-high.json \
  --first 70 --retained-weight 7 --max-odd 16 --cross-dominant --ballot \
  | cmp - results/weight-twelve-depth70-seven-five-high-cuts.json
python3 scripts/weight_twelve_hybrid_shards.py --mask results/weight-twelve-depth70-seven-high.json \
  --cuts results/weight-twelve-depth70-seven-five-high-cuts.json --worker /tmp/weight-sparse-prefix \
  --worker /tmp/weight-eleven-b16 --high 5 --jobs 3 --out "$(mktemp -d)" \
  | cmp - results/weight-twelve-depth70-seven-five-high.json
~~~

### Eighteen early depth-70 six-high roots

In the depth-70 mask over the original seven-high parents, select the six-high roots with first strict-drop clocks 72, 73, 75, 77, 78, 80 or 81. Their counts at those clocks are respectively 1, 5, 1, 1, 5, 1 and 4. Two exact internal-merger block workers agree at all 18 roots: 5,039,290 partial nodes, 97,642,375 above-floor literal leaves, no below-floor leaves, and 1,935,749 internal merger cutoffs. A required witness must appear by 2,000 shortcut steps or the replay aborts. The maximum visited literal clock is 798, confirmed by separate literal iteration for the witness with bits $0,1,3,4,45,66,71,76,103,160,303,561$.

For every positive start $n$ in these classes with at most twelve ones below bit 798, apply the [sparse-tail induction](#depth-66-clocks-83-and-85-and-all-depth-70-five-high-roots) to $n\bmod2^{798}$. An added bit above a certified cutoff lifts that witness; a bit below it reduces the unplaced weight. Six entirely placed future bits force the low-bit leaf above the verified floor, since only one position (bit 70) is available below it. Thus there is a descent or smaller-start merger for the actual $n$, so a least nonconvergent start in these 18 classes needs at least thirteen ones below bit 798. The bound is on witness clocks, not a strict-drop guarantee for merger-pruned starts. This leaves 887 classes at depth 66 and 41 at depth 70 (30 six-high, 11 seven-high) in the weight-twelve frontier.

~~~sh
set -o pipefail
python3 scripts/weight_twelve_inner_clock_layer.py --mask results/weight-twelve-depth70-seven-high.json \
  --first-high 70 --high 6 --clock 72 73 75 77 78 80 81 --worker /tmp/weight-inner-three \
  --worker /tmp/weight-inner-three16 --cache "$(mktemp -d)" --jobs 3 \
  | cmp - results/weight-twelve-depth70-seven-six-clock72-81.json
~~~

### Above the floor, use the least representative in each depth-74 class

Use the positive shortcut map $T(x)=x/2$ on evens and $(3x+1)/2$ on odds. For $F=2^{71}$, any depth $d$ and residue $0<y<2^d$, define $v=F+((y-F)\bmod2^d)$ with the remainder in $[0,2^d)$. This is the unique element of the class in $[F,F+2^d)$. Every $n\ge F$ in the class is $v+2^dt$ with integer $t\ge0$. When $d\le71$, this is the old $F+y$; above 71 that expression is not even in the right residue class. At any witnessed clock $a\le d$, put $s=2^{d-a}t$. The target moves by $3^qs$. A strict descent lifts by $3^q<2^a$. A witnessed merger with incoming clocks and counts $b,r$ and $r\le q$ lifts by moving the smaller seed by $2^b3^{q-r}s\le2^as$, preserving the common target and the strict ordering. This covers every lift above the floor, not just those above a conveniently chosen representative.

Refine the eleven retained depth-70 seven-high roots into all sixteen children each. Scan through clock 74, stopping at the first strict descent or admissible smaller-start merger. The ungated Python search and the GMP search using the earliest opposite-predecessor gate match on all 176 classification labels and first clocks: 10 strict drops, 12 mergers, 154 retained. These have 10, 38, 59, 37 and 10 roots with three through seven further bits at weight twelve, respectively.

The strict short-tail replay closes all 48 roots requiring three or four more ones. Both exact block widths give identical receipts:

| Further bits | Roots | Partial nodes | Literal leaves | Maximal literal clock |
| --- | ---: | ---: | ---: | ---: |
| 3 | 10 | 4,066 | 68,961 | 414 |
| 4 | 38 | 493,582 | 10,484,003 | 661 |

For any positive $n$ in one of these 48 classes with at most twelve ones below bit 661, expose the bits of $n\bmod2^{661}$ above the depth-74 root in increasing order. If a next bit meets the certified first-drop cutoff, or there is no next represented bit at an unfinished node, the unexposed bits of $n$ preserve that word and its drop. At a lower bit the checked child consumes one remaining bit; a complete leaf is above $2^{71}$ because at least one bit is at or above 74. All leaves must drop by the computational cap of 2,000, or the replay aborts. Thus each such $n$ has a strict drop by 661, and any least counterexample in the 48 classes needs thirteen low ones, regardless of higher bits. A separate literal replay confirms sharpness, on the start with bits $0,1,3,4,49,70,71,73,183,206,222,320$.

Separately, the next eleven depth-70 six-high roots close at first-drop clocks 83, 85, 86, 88 and 89 (counts 1, 1, 1, 2 and 6). Two exact internal-merger replays agree root by root on 15,381,036 partial nodes, 301,098,936 literal leaves and 5,922,256 internal merger cuts, with no below-floor leaves. The largest visited literal clock is 783, confirmed on bits $0,1,2,6,39,69,77,121,150,287,319,454$. The same sparse induction with cutoff 783 gives thirteen required low ones for a least counterexample in those eleven classes, allowing either descent or merger. The remaining frontier is 887 classes at depth 66, 19 at depth 70 and 106 at depth 74.

~~~sh
set -o pipefail
g++ -O3 -std=c++17 scripts/weight_refinement_exact.cc -lgmpxx -lgmp -o /tmp/worker-refinement74
python3 scripts/weight_twelve_refinement62_shards.py --depth 74 --worker /tmp/worker-refinement74 \
  --cache "$(mktemp -d)" --jobs 3 | cmp - results/weight-twelve-depth74-seven-high.json
for worker in /tmp/weight-sparse-prefix /tmp/weight-eleven-b16; do
  python3 scripts/weight_eleven_sparse_tail.py --all-low12 \
    --low12-mask results/weight-twelve-depth74-seven-high.json --first-high 74 --max-high 4 \
    --gmp "$worker" --jobs 3 | cmp - results/weight-twelve-depth74-seven-up-to-four-high.json
done
python3 scripts/weight_twelve_inner_clock_layer.py --mask results/weight-twelve-depth70-seven-high.json \
  --first-high 70 --high 6 --clock 83 85 86 88 89 --worker /tmp/weight-inner-three \
  --worker /tmp/weight-inner-three16 --cache "$(mktemp -d)" --jobs 3 \
  | cmp - results/weight-twelve-depth70-seven-six-clock83-89.json
~~~


### At short nonlower prefixes, every legal strict-slope visitor is smaller

For $n\ge2200$ let $1\le a\le74$ and assume $T^i(n)\ge n$ for $0\le i<a$. Put $x=T^a(n)$ and let the outgoing word have $q$ odds. Each odd factor is at most $(3/2)(1+1/(3n))$, so $x\le n(3^q/2^a)(1+1/(3n))^q$. For any positive legal incoming path of length $b$ with $r\le q$ odds and endpoint $x$, its source $m$ satisfies $m\le (2^b/3^r)x$ by the nonnegative forward offset. If the composite slope $\lambda=2^{b-a}3^{q-r}$ is strictly below one, then
$$
\frac mn\le \lambda(1+1/(3n))^q
\le \frac{\lambda}{1-74/(3n)}<1.
$$
The finite geometric bound follows term by term from $\binom qj\le q^j$. For the last inequality, the greatest strict ratio $3^e/2^d<1$ with $0\le e\le74$, $1\le d\le74$ is $3^{41}/2^{65}<1-74/6600$. The exact comparison is
~~~sh
python3 - <<'PY'
from fractions import Fraction
rho,d,e = max((Fraction(3**e,2**d),d,e) for d in range(1,75) for e in range(75) if 3**e < 2**d)
assert (d,e)==(65,41) and rho < 1-Fraction(74,6600)
PY
~~~

Thus the height comparison for strict-slope visitors through these clocks may be replaced by legality alone, before the first strict drop. This does not produce a legal incoming word. Unit slopes still require the actual integer offset: $T^{19}(2815)=T^{19}(2809)=2855$, with twelve odd departures on each leg and no prior drop from 2815. Their affine numerators' offsets are 835825 and 4024471, differing by $6\cdot3^{12}$. The strict-slope rule cannot justify excluding unit-slope words from a search. Neither claim certifies any previously open residue without an actual witness.

## Six-high clocks 86–88 at depth 66 and 91–96 at depth 70

For $T(x)=x/2$ on positive even integers and $T(x)=(3x+1)/2$ on positive odd integers, take the retained roots of weight six from the depth-66 mask and the depth-70 mask over the original seven-high parents. Select roots by their own first strict-drop clock $j$ (not the clock of a lift). Two exact block evaluators agree on every root receipt with at most three incoming odd steps allowed on partial nodes. An unmet cutoff or literal drop at 2,000 steps aborts; it is not evidence of nonconvergence.

| Depth | Root clock | Roots | Partial nodes | Literal leaves | Internal merger cuts | Maximum witness clock |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 66 | 86 | 14 | 30,213,632 | 620,885,905 | 11,666,840 | 1031 |
| 66 | 88 | 11 | 23,468,499 | 479,718,821 | 9,070,101 | 899 |
| 70 | 91 | 1 | 1,964,648 | 40,421,780 | 759,570 | 736 |
| 70 | 92 | 3 | 2,813,136 | 52,924,790 | 1,079,188 | 761 |
| 70 | 94 | 2 | 4,067,708 | 78,792,666 | 1,563,762 | 772 |
| 70 | 96 | 2 | 5,081,205 | 99,195,066 | 1,955,772 | 731 |

Fix one listed class and let $H$ be its row's maximum witness clock. For every $n\ge 2^{71}$ in that class with at most twelve ones in positions $0,\ldots,H-1$, read those bits in increasing order above the root. At a partial node $v$ with certified clock $a\le H$, if there is no next represented bit, or if that bit is $\ge a$, then $n=v+2^as$ for a nonnegative integer $s$. The two starts have the same initial $a$ parities; with $q$ odd steps the endpoint difference is $3^qs$. A strict drop at $v$ has $3^q<2^a$ and lifts to a strict drop at $n$. A smaller positive source $m$ reaching the same endpoint in $b$ steps with $r$ odds lifts by $2^b3^{q-r}s$, which is an integer between $0$ and $2^as$ by the checked $r\le q$ and $2^b3^{q-r}\le2^a$. It therefore remains smaller and reaches the lifted endpoint. Otherwise the next bit is below $a$ and the exact replay visits the corresponding child. This consumes one of six remaining bits. At a complete leaf there are not six positions below the floor available above either root depth, so the leaf was checked for a literal drop and that drop also lifts past bit $H-1$.

If $n$ is the least nonconvergent positive start it lies above the verified floor and all smaller positive starts reach 1. Either witness then contradicts its definition. Hence at least thirteen ones below bit 1031 are necessary on the 25 depth-66 classes (below bit 899 on the clock-88 subset), and at least thirteen ones below bit 772 on the eight depth-70 classes, regardless of higher bits. The largest actual literal clocks at the two depths were separately verified by scalar iteration: 1031 at bit positions $0,1,2,6,48,53,67,123,353,495,552,730$ and 772 at $0,1,3,4,51,67,79,90,146,198,327,385$. These are maxima of the visited literals; a merger-pruned branch is not asserted to have a literal drop by that clock. The remaining weight-twelve frontier comprises 862 depth-66, 11 depth-70 and 106 depth-74 classes.

~~~sh
set -o pipefail
g++ -O3 -std=c++17 scripts/weight_inner_hybrid_gmp.cc -lgmpxx -lgmp -o /tmp/weight-inner-three
sed 's/unsigned B = 12/unsigned B = 16/' scripts/weight_inner_hybrid_gmp.cc >/tmp/weight-inner-three16.cc
g++ -O3 -std=c++17 /tmp/weight-inner-three16.cc -lgmpxx -lgmp -o /tmp/weight-inner-three16
python3 scripts/weight_twelve_inner_clock_layer.py --mask results/weight-twelve-depth66.json \
  --first-high 66 --high 6 --clock 86 88 --worker /tmp/weight-inner-three \
  --worker /tmp/weight-inner-three16 --cache "$(mktemp -d)" --jobs 4 \
  | cmp - results/weight-twelve-depth66-six-clock86-88.json
python3 scripts/weight_twelve_inner_clock_layer.py --mask results/weight-twelve-depth70-seven-high.json \
  --first-high 70 --high 6 --clock 91 92 94 96 --worker /tmp/weight-inner-three \
  --worker /tmp/weight-inner-three16 --cache "$(mktemp -d)" --jobs 4 \
  | cmp - results/weight-twelve-depth70-seven-six-clock91-96.json
~~~

This finite result does not show that the remaining classes have witnesses or that every least nonconvergent start would have weight twelve. The next six-high layers at depths 66, 70 and 74 and unfinished five-high roots are separate obligations.

## The depth-74 five-high cohort and early six-high clocks

For the positive shortcut map $T$ (halve even inputs, send odd inputs to $(3x+1)/2$), select the retained depth-74 residues with seven low ones from the depth-74 mask. These are exactly the 59 five-high roots at weight twelve. The sixteen-odd catalog, using the ballot restriction and cross-odd dominance, gives smaller-source cutoffs on 33 roots. The scalar validation checks each selected pair of legal words, their equality, and the lift inequality. These cutoffs remove 218 of 1,449 first-bit positions. The literal root drop clocks are at most 161. On the other 1,231 positions, both exact strict-descendant block widths agree on every root: 12,997,336 partial nodes, 271,865,016 literal completions, no below-floor leaves, and maximum clock 818.

Separately, select all six-high depth-74 roots with literal first-drop clocks $75,77,78,80,81,83,85,86$. There are respectively $1,1,1,1,3,1,2,2$ roots, twelve in all. Both internal-merger block widths agree on every root: 5,241,769 partial nodes, 102,448,069 literal completions, no below-floor leaves and 2,016,814 cutoffs using at most three incoming odd steps. Their maximum witness clock is 769. A scalar iteration separately confirms both maximum literal clocks: 818 for bits $0,1,3,4,41,71,72,100,120,221,446,512$ and 769 for bits $0,1,3,4,49,73,76,83,223,318,337,505$. The replays abort if a required cutoff or drop exceeds 2,000; they do not classify the orbit as nonconvergent.

For each cohort take $H=818$ or $H=769$, respectively. For every positive $n$ in the listed residue classes with at most twelve ones in bits $0,\ldots,H-1$, follow the checked tree on $n\bmod 2^H$. At an unfinished node $u$, if the next represented bit is below its certified clock $a$, take the corresponding child and use one of the remaining ones. Otherwise all unexposed bits are at or above $a$, including those beyond the truncation, so $n=u+2^as$ with $s\ge0$. With $q$ odd steps in the length-$a$ word, this shifts the target by $3^qs$. A strict drop lifts because $3^q<2^a$. An incoming smaller seed $m$ with $b$ steps and $r$ odds can be shifted by $2^b3^{q-r}s\le 2^as$ by the checked hypotheses, so it remains strictly below $n$ and reaches the same shifted target. At a complete leaf the added bits above position 73 put the leaf above the verification floor, so the leaf carries a literal drop which also lifts. If $n$ were the least nonconvergent start, every smaller positive start would reach 1, contradicting either certificate. Thus these classes need at least thirteen ones below their respective $H$, regardless of higher bits. This is not a strict-descent bound on the merger-pruned branches.

This leaves 35 depth-74 classes at weight twelve: 25 with six further ones and ten with seven. The depth-66 and depth-70 cohorts are disjoint and unaffected. In particular, the result neither excludes all weight-twelve starts nor gives the universal descent implication. The next refinements concern the remaining six-high clocks and the sixteen depth-78 lifts of each of the ten seven-high parents.

~~~sh
set -o pipefail
mask=results/weight-twelve-depth74-seven-high.json
p=results/weight-twelve-depth74-seven-five-high
python3 scripts/sparse_tail_bounded_odd_cuts.py --input "$mask" --first 74 \
  --retained-weight 7 --max-odd 16 --cross-dominant --ballot | cmp - "$p-cuts.json"
g++ -O3 -std=c++17 scripts/weight_sparse_prefix_gmp.cc -lgmpxx -lgmp -o /tmp/weight-sparse-prefix
sed 's/unsigned B = 12/unsigned B = 16/' scripts/weight_eleven_sparse_tail_gmp.cc >/tmp/weight-eleven-b16.cc
g++ -O3 -std=c++17 /tmp/weight-eleven-b16.cc -lgmpxx -lgmp -o /tmp/weight-eleven-b16
python3 scripts/weight_twelve_hybrid_shards.py --mask "$mask" --cuts "$p-cuts.json" \
  --worker /tmp/weight-sparse-prefix --worker /tmp/weight-eleven-b16 --high 5 \
  --jobs 3 --out "$(mktemp -d)" | cmp - "$p.json"
g++ -O3 -std=c++17 scripts/weight_inner_hybrid_gmp.cc -lgmpxx -lgmp -o /tmp/weight-inner-three
sed 's/unsigned B = 12/unsigned B = 16/' scripts/weight_inner_hybrid_gmp.cc >/tmp/weight-inner-three16.cc
g++ -O3 -std=c++17 /tmp/weight-inner-three16.cc -lgmpxx -lgmp -o /tmp/weight-inner-three16
python3 scripts/weight_twelve_inner_clock_layer.py --mask "$mask" --first-high 74 --high 6 \
  --clock 75 77 78 80 81 83 85 86 --worker /tmp/weight-inner-three --worker /tmp/weight-inner-three16 \
  --cache "$(mktemp -d)" --jobs 2 | cmp - results/weight-twelve-depth74-seven-six-clock75-86.json
~~~

## One large representative decides the early certificate of a dyadic class

Let $T:\mathbb Z\to\mathbb Z$ halve evens and send odds to $(3x+1)/2$, with convergence asked only for positive starts. For every $1\le d\le78$, let $u,v\ge2300$ be positive integers with $u\equiv v\pmod{2^d}$. Through clock $d$, compare strict descents and mergers with $0<m<n$, incoming length $b$ and odd count $r\le q$, where $q$ is the outgoing odd count at clock $a$ and $\lambda=2^{b-a}3^{q-r}\le1$. The first certificate clock, including absence, and its type when a descent has priority, are identical for $u,v$. This is not an assertion about unrestricted mergers.

Here is the proof. For $n\ge2300$, before any smaller iterate and with $a\le78$, the target $x=T^a(n)$ satisfies $x\le n(3^q/2^a)/(1-78/(3n))$: the relative factor on each odd step is at most $1+1/(3n)$ and $\binom qj\le q^j$. Every legal incoming word has nonnegative forward intercept, so $m/n\le\lambda/(1-78/(3n))$. The maximum strict ratio of this form with $r\le q$ and $a\le78$ is $3^{41}/2^{65}<1-78/6900$ (check powers as below); in particular $m<n$ whenever $\lambda<1$. For a strict descent at either start, the outgoing coefficient $3^q/2^a$ is strictly below one by the nonnegative intercept. The same bound, with the empty incoming word, makes it a strict descent at the other start if neither had a prior drop.

At clock $a\le d$, write $u-v=2^as$ with integer $s$ of either sign. Induction on the common parity prefix gives $T^a(u)-T^a(v)=3^qs$. If an incoming word at $u$ has source $m$, put $m'=m-2^b3^{q-r}s$. Since $r\le q$, this is integral and $m'\equiv m\pmod{2^b}$. The same $b$ parities are legal on $\mathbb Z$ and give $T^b(m')=T^a(v)>0$. The nonpositive integers are forward-invariant under $T$, so $m'>0$. For $\lambda<1$ the preceding height bound gives $m'<v$ if there was no prior drop at $v$; for $\lambda=1$ the difference $m'-v=m-u$ holds exactly. The construction is symmetric in $u,v$. Induction through clock $d$ now proves the first-certificate assertion: if both have no earlier certificate, apply descent equivalence first and then merger equivalence. This also proves absence at all clocks up to $d$ from absence at one representative.

The hypotheses matter. For the least representative $v=1$ and $u=5$ modulo 4, there is no smaller positive start relative to 1 and its first two iterates are not below 1, but $T^2(5)=4<5$. Conversely, merely knowing a legal word with more incoming odds does not allow the same dyadic transport even without a height issue: $T(5)=T^2(3)=8$ has $q=1,r=2$, and shifting the outgoing start from 5 to 3 would formally shift the two-odd source by $4/3$, which is not an integer. The latter example is about legality, not a counterexample within the slope-safe hypotheses.

~~~sh
python3 - <<'PY'
from fractions import Fraction
rho, a, q = max((Fraction(3**q,2**a),a,q)
                for a in range(1,79) for q in range(79) if 3**q < 2**a)
assert (a,q)==(65,41) and rho < 1-Fraction(78,6900)
PY
~~~

For each surviving depth-74 mask class, the least above-floor representative had no certificate through clock 74. Every depth-78 child above the floor has the same absence through clock 74 by this lemma. Its refinement may compute the first 74 forward steps to recover the endpoint and odd count, but it need not perform the inverse checks or test descents there. This removes a redundant search; it does not yet classify clocks 75 through 78 or provide a universal first-descent bound.

## Depth-78 mask and the next nine depth-74 six-high roots

Use the positive shortcut map $T(x)=x/2$ on evens and $T(x)=(3x+1)/2$ on odds. From the depth-74 mask take each of the ten retained roots $u$ with five low ones and all sixteen lifts $y=u+i2^{74}$ for $0\le i<16$. Classify each on its least representative above the verification floor $2^{71}$. At each clock through 78, a strict descent takes priority over a positive smaller-source merger with incoming odds $r\le q$ and composite slope $2^{b-a}3^{q-r}\le1$ (outgoing clock $a$, outgoing odds $q$, incoming clock $b$). The ungated Python and opposite-predecessor GMP searches agree on all 160 classifications and clocks: five strict drops at 78, four mergers at 76, and 151 retained classes. Skipping witness checks at clocks 1–74 by the preceding lemma produces the same output; the forward states and odd counts at those clocks are still computed. The 151 retained classes have 9, 38, 57, 37 and 10 roots requiring respectively three, four, five, six and seven future ones at weight twelve. The nine excluded classes are valid for arbitrary higher bits: a strict drop shifts by $3^qs<2^as$ for a positive lift, and a merger shifts its smaller source by $2^b3^{q-r}s\le2^as$ with identical endpoint shift.

Separately, in the depth-74 six-high cohort, take all roots with their own literal first drop at clocks $89,92,94,97,100,102$. The respective counts are $1,1,3,1,2,1$. Both three-odd internal merger block widths agree on every root: 30,592,061 partial nodes, 651,253,369 literal completions, 11,867,681 merger cuts and no below-floor complete leaves. They abort on a missing certificate at cap 2,000. The largest witness clock is 860, verified by a separate literal iteration on bits $0,1,3,4,41,72,77,155,216,225,479,486$.

For every $n\ge2^{71}$ in those nine depth-74 classes with at most twelve ones below bit 860, trace the checked tree on $n\bmod 2^{860}$. If the next bit lies below a certified clock, the checked child uses one remaining bit. Otherwise the actual unexposed high bits preserve that word and lift the descent or smaller-source merger by the formulas above. A complete leaf has six bits at positions $\ge74$ and hence lies above the floor, where it was checked for a literal drop. Thus a least nonconvergent start in these classes would need thirteen ones below bit 860. This does not bound the literal stopping time on branches closed by mergers.

The frontier at weight twelve is now 862 depth-66 classes, 11 depth-70 classes, 16 depth-74 six-high classes and 151 depth-78 classes before the short-tail replay. The mask says nothing about clocks after 78 in the retained classes, and neither replay settles universal descent.

~~~sh
set -o pipefail
g++ -O3 -std=c++17 scripts/weight_refinement_exact.cc -lgmpxx -lgmp -o /tmp/weight-refinement78
python3 scripts/weight_twelve_refinement62_shards.py --depth 78 --worker /tmp/weight-refinement78 --cache "$(mktemp -d)" --jobs 4 \
  | cmp - results/weight-twelve-depth78-seven-high.json
g++ -O3 -std=c++17 scripts/weight_inner_hybrid_gmp.cc -lgmpxx -lgmp -o /tmp/weight-inner-three
sed 's/unsigned B = 12/unsigned B = 16/' scripts/weight_inner_hybrid_gmp.cc >/tmp/weight-inner-three16.cc
g++ -O3 -std=c++17 /tmp/weight-inner-three16.cc -lgmpxx -lgmp -o /tmp/weight-inner-three16
python3 scripts/weight_twelve_inner_clock_layer.py --mask results/weight-twelve-depth74-seven-high.json \
  --first-high 74 --high 6 --clock 89 92 94 97 100 102 --worker /tmp/weight-inner-three \
  --worker /tmp/weight-inner-three16 --cache "$(mktemp -d)" --jobs 2 \
  | cmp - results/weight-twelve-depth74-seven-six-clock89-102.json
~~~

### Depth-78 short tails

In the 151 retained classes, the two strict-descendant widths agree on all nine three-high and 38 four-high roots. The former visit 4,835 partial nodes and 117,193 literal leaves with maximum clock 481; the latter visit 516,403 partial nodes and 10,922,534 literal leaves with maximum clock 680. There are no below-floor leaves. Separate scalar iteration gives first drop 680 for the start with bits $0,1,3,4,45,74,75,77,131,169,255,264$. The replay aborts on a missing drop at cap 2,000.

For every positive $n$ in these classes with at most twelve ones below bit 680, the same sparse-tree induction applies, now using strict drops only: either its next unexposed bit is below the certified drop clock and a checked child consumes one of the remaining bits, or all unexposed bits lift that drop to $n$. The complete leaves lie above the floor and have literal drops. Thus these 47 classes force strict descent by 680, without bounding bits at or above 680. This leaves 104 depth-78 classes (57 five-high, 37 six-high, ten seven-high), plus the 16 depth-74, 11 depth-70 and 862 depth-66 classes.

~~~sh
set -o pipefail
g++ -O3 -std=c++17 scripts/weight_sparse_prefix_gmp.cc -lgmpxx -lgmp -o /tmp/weight-sparse-prefix
sed 's/unsigned B = 12/unsigned B = 16/' scripts/weight_eleven_sparse_tail_gmp.cc >/tmp/weight-eleven-b16.cc
g++ -O3 -std=c++17 /tmp/weight-eleven-b16.cc -lgmpxx -lgmp -o /tmp/weight-eleven-b16
for width in /tmp/weight-sparse-prefix /tmp/weight-eleven-b16; do
  python3 scripts/weight_eleven_sparse_tail.py --all-low12 \
    --low12-mask results/weight-twelve-depth78-seven-high.json --first-high 78 --max-high 4 \
    --gmp "$width" --jobs 3 | cmp - results/weight-twelve-depth78-seven-short-tails.json || exit 1
done
~~~

### Ten early depth-78 six-high roots

From the depth-78 mask take all retained residues with six low ones whose own first strict drop is at shortcut clock $80,81,85,86,88,89$. Their counts are $1,2,1,4,1,1$. For the positive shortcut map $T(x)=x/2$ on evens and $(3x+1)/2$ on odds, the two exact internal-merger block widths agree on all ten roots: 4,305,571 partial nodes, 84,077,435 literal completions, 1,656,151 merger cutoffs using at most three incoming odd steps, and no below-floor leaves. The run aborts if a required cutoff or drop is not witnessed at cap 2,000. A separate scalar iteration verifies the maximum literal clock, 783 at bits $0,1,2,6,40,77,84,132,204,289,395,473$; the maximum clock among all tree witnesses is also 783.

For every positive $n\ge 2^{71}$ in any of these ten classes with at most twelve ones in positions $0,\ldots,782$, follow the sparse induction on $n\bmod 2^{783}$. A next bit below the witness clock consumes one of the six unplaced bits in a checked child. Otherwise the actual start is $u+2^as$ at the partial node $u$ and clock $a$ with $s\ge0$. A descent lifts since $3^q<2^a$, and a slope-safe incoming source shifts by $2^b3^{q-r}s\le2^as$ while its endpoint shifts by the same $3^qs$ as the outgoing one. At complete leaves a literal drop was checked; those leaves are above $2^{71}$ since the new bits start at 78. Both possibilities contradict the defining minimality of a least nonconvergent $n$, since every smaller positive start reaches 1. Thus thirteen ones below bit 783 are necessary for a least counterexample in all ten classes, and 94 depth-78 classes remain at weight twelve.

The depth-78 driver now also exposes the certified-prefix option used in the earlier comparison. The driver restricts it to lifts from the pinned depth-74 mask; arbitrary input to the low-level worker must not use its parent-skip option. With a fresh set of matched root receipts, the option still reproduces the full-search depth-78 JSON byte for byte.

~~~sh
set -o pipefail
g++ -O3 -std=c++17 scripts/weight_refinement_exact.cc -lgmpxx -lgmp -o /tmp/weight-refinement78
python3 scripts/weight_twelve_refinement62_shards.py --depth 78 --skip-certified-parent \
  --worker /tmp/weight-refinement78 --cache "$(mktemp -d)" --jobs 4 \
  | cmp - results/weight-twelve-depth78-seven-high.json
g++ -O3 -std=c++17 scripts/weight_inner_hybrid_gmp.cc -lgmpxx -lgmp -o /tmp/weight-inner-three
sed 's/unsigned B = 12/unsigned B = 16/' scripts/weight_inner_hybrid_gmp.cc >/tmp/weight-inner-three16.cc
g++ -O3 -std=c++17 /tmp/weight-inner-three16.cc -lgmpxx -lgmp -o /tmp/weight-inner-three16
python3 scripts/weight_twelve_inner_clock_layer.py --mask results/weight-twelve-depth78-seven-high.json \
  --first-high 78 --high 6 --clock 80 81 85 86 88 89 --worker /tmp/weight-inner-three \
  --worker /tmp/weight-inner-three16 --cache "$(mktemp -d)" --jobs 3 \
  | cmp - results/weight-twelve-depth78-seven-six-clock80-89.json
~~~

### Fifty-six depth-78 five-high roots through root clock 159

Use the shortcut map $T(x)=x/2$ for even positive integers and $(3x+1)/2$ for odd positive integers. Among the 57 retained depth-78 roots with seven low ones, select all roots with their own first strict-drop clock at most 159. Only $u=94447329657942660087835$ is not selected: its root clock is 233, and the sixteen-odd catalog leaves all 155 first-bit choices from 78 through 232. This is a time/coverage boundary, not evidence that this root has no merger.

For the other 56 roots, the exact sixteen-odd catalog and its literal validation remove 175 of 1,299 first-bit choices across 25 roots. Two exact strict-descendant widths agree on every root, with 1,124 checked first-bit children, 10,625,184 descendant partial nodes, 223,212,745 complete literal checks, no below-floor leaves, and maximum visited clock 885. Scalar iteration confirms the first drop at 885 for the witness with bits $0,1,3,4,46,74,77,95,126,309,413,627$. The cap is 2,000, with abort on an unmet cutoff.

For every $n\ge2^{71}$ in these 56 residues having at most twelve ones below bit 885, follow its truncated bits through the sparse-tail tree. At a partial node, if the next bit is below the specified cutoff, it is one of the checked children, so the remaining allowance decreases. Otherwise the actual start is a dyadic lift above a witnessed clock, which preserves the parity word. For a strict descent the lifted endpoint increases less than the start; for a slope-safe merger the smaller source increases by at most the same amount as the start and reaches the same lifted endpoint. A complete leaf has new bits at positions $\ge78$, is above the verified floor, and has its own strict drop. These cases contradict least nonconvergence, so such a start needs thirteen ones below bit 885, with no restriction on higher bits. The depth-78 frontier is now 38 classes: one five-high, 27 six-high and ten seven-high.

The first-bit receipts partition the checked descendants by their least newly set bit $k$. The corresponding subtree starts at $u+2^k$ with four ones still to place, so its counts sum with those of the other first-bit children and its clocks enter the root maximum. No path containing a different first new bit is in that subtree. Cached child results are stored only after both widths agree, then recombined in the original root-record format; the pilot result was byte-identical to the matched whole-root record for $u=56668397795535254192199$. This makes interrupted work resumable without replacing an unfinished child by a claim.

As a separate boundary check for the unfinished depth-66 five-high cohort, each root has exactly one complete value of weight twelve below $2^{71}$: all five bits 66–70 must be used. The independent Python and 128-bit scalar enumerations agree on every first-drop clock of those 734 values. The maximum is 243 at $2296619637176872730655$; this closes the below-floor obligation only, not the higher completions.

~~~sh
set -o pipefail
p=results/weight-twelve-depth78-seven-five-high
mask=results/weight-twelve-depth78-seven-high.json
python3 scripts/sparse_tail_bounded_odd_cuts.py --input "$mask" --first 78 \
  --retained-weight 7 --max-odd 16 --cross-dominant --ballot | cmp - "$p-cuts.json"
g++ -O3 -std=c++17 scripts/weight_sparse_prefix_gmp.cc -lgmpxx -lgmp -o /tmp/weight-sparse-prefix
sed 's/unsigned B = 12/unsigned B = 16/' scripts/weight_eleven_sparse_tail_gmp.cc >/tmp/weight-eleven-b16.cc
g++ -O3 -std=c++17 /tmp/weight-eleven-b16.cc -lgmpxx -lgmp -o /tmp/weight-eleven-b16
python3 scripts/weight_twelve_hybrid_child_receipts.py --mask "$mask" --cuts "$p-cuts.json" \
  --worker /tmp/weight-sparse-prefix --worker /tmp/weight-eleven-b16 \
  --out "$(mktemp -d)" --children "$(mktemp -d)" --jobs 4 --max-root-clock 159 --summary \
  | cmp - "$p-through159.json"
g++ -O3 -std=c++17 scripts/weight_inner_below_floor.cc -o /tmp/weight-inner-below
PYTHONPATH=scripts python3 - <<'PY'
import json, subprocess
from weight_eleven_sparse_tail import stopping_time
rows = json.load(open("results/weight-twelve-depth66.json"))
roots = sorted(u for row in rows.values() for u in row["none"] if u.bit_count()==7)
raw = subprocess.check_output(["/tmp/weight-inner-below","66","2000"],
                              input="".join(f"{u} 5\n" for u in roots), text=True)
values = [(u,5,1,stopping_time(u+2**71-2**66,2000),u+2**71-2**66) for u in roots]
assert [tuple(map(int,s.split())) for s in raw.splitlines()] == values
j = max(row[3] for row in values)
print(len(values),j,min(row[4] for row in values if row[3]==j))
PY
~~~

### Four completed six-high clock cohorts at depths 66–78

For the shortcut map $T$ on positive integers, halve an even input and send an odd input to $(3x+1)/2$. Select the retained residues with six low ones in each listed mask whose own first strict-drop clocks lie in the indicated set. The two exact internal-merger block widths agree root by root, allowing at most three incoming odds at partial nodes and aborting at cap 2,000 if a required certificate is missing. These finished cohorts are disjoint from the previously excluded cohorts.

| Depth | Root clocks | Roots | Partial nodes | Literal completions | Merger cuts | Max clock |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: |
| 66 | 94 | 6 | 29,135,114 | 613,624,311 | 11,289,217 | 894 |
| 70 | 111 | 1 | 3,161,479 | 61,458,229 | 1,219,156 | 757 |
| 74 | 110 | 1 | 3,789,433 | 73,033,425 | 1,458,252 | 783 |
| 78 | 96, 97, 102 | 5 | 10,424,883 | 205,273,950 | 4,018,767 | 826 |

At depth 78 the respective counts are 1, 3 and 1. There are no below-floor complete leaves. Separate scalar iteration confirms the four maximizing literal clocks, respectively on bit sets $(0,1,3,4,41,60,76,103,115,165,202,540)$, $(0,1,3,4,46,66,80,114,126,160,281,388)$, $(0,1,2,6,40,71,89,120,192,197,237,486)$ and $(0,1,3,4,46,74,92,153,219,323,351,659)$. In each row the maximum over all witnesses equals the maximum over visited literals; this does not bound the actual stopping time on merger-pruned branches.

Fix a listed residue and its row bound $H$. For every start $n\ge2^{71}$ in that class with at most twelve ones below bit $H$, trace its truncated bits through the checked tree. At a partial node with witness clock $a$, an unplaced bit below $a$ chooses a visited child and reduces the remaining allowance by one. Otherwise the full start is $u+2^as$ with $s\ge0$, and the common parity word shifts its endpoint by $3^qs$. A strict drop has $3^q<2^a$, so it lifts. A slope-safe merger with incoming length $b$ and $r$ odds lifts by $2^b3^{q-r}s\le2^as$ on the smaller source, preserving its smaller height and reaching the same endpoint. Complete leaves use six positions at or above the depth; even at depth 66 there are only five such positions available below $2^{71}$. So each complete leaf had an above-floor strict-drop check, which also lifts. If $n$ were the least nonconvergent start, all smaller positive starts would converge, contradicting either witness.

Thus thirteen ones below the row bound are necessary in each of these thirteen classes, independently of higher bits. This leaves 856 depth-66, 10 depth-70, 15 depth-74 and 33 depth-78 classes in the weight-twelve frontier. Subsequent overlapping clock-range receipts must not count these roots a second time.

~~~sh
set -o pipefail
g++ -O3 -std=c++17 scripts/weight_inner_hybrid_gmp.cc -lgmpxx -lgmp -o /tmp/weight-inner-three
sed 's/unsigned B = 12/unsigned B = 16/' scripts/weight_inner_hybrid_gmp.cc >/tmp/weight-inner-three16.cc
g++ -O3 -std=c++17 /tmp/weight-inner-three16.cc -lgmpxx -lgmp -o /tmp/weight-inner-three16
layer() {
  depth=$1; mask=$2; out=$3; shift 3
  python3 scripts/weight_twelve_inner_clock_layer.py --mask "results/weight-twelve-$mask.json" \
    --first-high "$depth" --high 6 --clock "$@" --worker /tmp/weight-inner-three \
    --worker /tmp/weight-inner-three16 --cache "$(mktemp -d)" --jobs 3 \
    | cmp - "results/weight-twelve-$out.json"
}
layer 66 depth66 depth66-six-clock94 94
layer 70 depth70-seven-high depth70-seven-six-clock111 111
layer 74 depth74-seven-high depth74-seven-six-clock110 110
layer 78 depth78-seven-high depth78-seven-six-clock96-97-102 96 97 102
~~~

### The depth-78 clock-233 root closes by strict descent

The remaining five-high root at depth 78 is $u=94447329657942660087835$. Running the same root catalog up to eighteen incoming odd steps instead of sixteen removes no first-bit choices: all eighteen cutoff entries are 233. This is a negative result for that bounded word screen only.

Independently, split by each possible first new bit from 78 to 232. The two exact strict-descent workers agree on all 155 first-bit subtree receipts, totaling 6,208,694 partial nodes and 156,877,554 literal completions, zero below-floor leaves and maximum witness clock 901. Literal iteration verifies that clock for the start with bits $0,1,3,4,39,74,76,191,219,291,351,636$. For every positive $n\equiv u\pmod {2^{78}}$ with at most twelve ones below bit 901, apply the same bit recursion to $n\bmod2^{901}$. At the root and all descendant nodes the only witness used is a literal strict drop, which lifts to $n$ if its next bit is absent or at/above the drop clock. Otherwise that bit enters the checked child, reducing the bit allowance. At complete leaves all checked drops lift as before. Thus this class forces strict descent by 901 for all such $n$, independently of higher bits. All five-high depth-78 classes are now closed, leaving 32 at depth 78 (22 six-high and ten seven-high), with the other three depths unchanged by this root.

~~~sh
set -o pipefail
p=results/weight-twelve-depth78-seven-five-high
python3 scripts/weight_twelve_hybrid_child_receipts.py \
  --mask results/weight-twelve-depth78-seven-high.json --cuts "$p-cuts.json" \
  --worker /tmp/weight-sparse-prefix --worker /tmp/weight-eleven-b16 \
  --out "$(mktemp -d)" --children "$(mktemp -d)" --root 94447329657942660087835 --jobs 4 --summary \
  | cmp - "$p-clock233.json"
mask=$(mktemp)
printf '%s\n' '{"clock233": {"none": [94447329657942660087835]}}' >"$mask"
python3 scripts/sparse_tail_bounded_odd_cuts.py --input "$mask" --first 78 --retained-weight 7 \
  --max-odd 18 --cross-dominant --ballot | cmp - results/weight-twelve-depth78-clock233-odd18.json
~~~

## Depth-82 refinement and the depth-78 clocks 92, 94 and 100

Use the positive shortcut map $T(x)=x/2$ on evens and $T(x)=(3x+1)/2$ on odds. For each of the ten retained depth-78 roots with five low ones, check the sixteen classes $u+i2^{78}$, $0\le i<16$, using its least representative at or above $2^{71}$. The entire length-78 parity prefix is computed. By the [backward transfer lemma](#one-large-representative-decides-the-early-certificate-of-a-dyadic-class), a certificate before or at 78 would be present for the certified parent representative too, so no inverse search is needed there. Stop at the first strict descent or smaller-source merger with $r\le q$ and $2^{b-a}3^{q-r}\le1$, or at clock 82. The independent ungated Python and gated GMP searches agree on all 160 labels and clocks: 8 drops, 19 mergers, 133 retained. The retained rows require respectively 9, 35, 48, 33 and 8 tails of lengths three through seven at weight twelve. These numbers describe certificates in this restricted clock range, not absence of later or unrestricted mergers.

Both exact strict-descendant widths close all 44 short-tail roots. The nine three-high roots visit 2,910 partial nodes and 48,915 literal leaves, with a maximum clock of 414. The 35 four-high roots visit 293,287 partial nodes and 5,855,296 literal leaves, with a maximum clock of 673. There are no below-floor complete leaves. A scalar orbit independently verifies the first drop at 673 on the start with bits $0,1,2,6,35,78,80,81,84,169,416,492$.

At depth 78, three further six-high clock cohorts close: three roots at clock 92, two at 94 and three at 100. These do not overlap the previously closed clocks 96, 97 and 102. The two exact internal-merger widths agree on 18,551,175 partial nodes, 379,907,441 literal completions, 7,169,725 merger cuts and no below-floor leaves. The maximum witness clock is 867, verified by scalar iteration on bits $0,1,3,4,49,76,78,191,245,271,348,373$. All descendant replays abort rather than classify a start if a required certificate has not appeared by clock 2,000.

For every positive $n$ in one of the 44 depth-82 short-tail classes with at most twelve ones below bit 673, the bit recursion on $n\bmod2^{673}$ proves strict descent by 673. For every positive $n\ge2^{71}$ in one of the eight depth-78 six-high classes and at most twelve ones below bit 867, the same recursion on $n\bmod2^{867}$ proves a drop or a smaller-start merger. At a partial node with clock $a\le H$, if the next represented bit is below $a$, a checked child consumes it. Otherwise all remaining bits of $n$ are at or above $a$ and $n=u+2^as$ for an integer $s\ge0$. With $q$ odd steps the endpoint shift is $3^qs$. For descent $3^q<2^a$; for the permitted incoming word the smaller seed moves by $2^b3^{q-r}s\le2^as$. Thus either certificate is preserved. A fully placed leaf has an added bit at or above the depth, so lies above the verification floor and was checked for literal descent. In the second cohort, if $n$ were the least start that never reaches 1, it would contradict either outcome. In both cohorts a least counterexample therefore needs thirteen ones below the stated cutoff, independent of higher bits.

This leaves 856 depth-66, 10 depth-70, 15 depth-74, 14 depth-78, and 89 depth-82 classes at weight twelve. The 89 deepest classes consist of 48 five-high, 33 six-high and eight seven-high. The implication from a retained parity prefix to a later certificate remains open.

~~~sh
set -o pipefail
g++ -O3 -std=c++17 scripts/weight_refinement_exact.cc -lgmpxx -lgmp -o /tmp/weight-refinement82
python3 scripts/weight_twelve_refinement62_shards.py --depth 82 --skip-certified-parent \
  --worker /tmp/weight-refinement82 --cache "$(mktemp -d)" --jobs 4 \
  | cmp - results/weight-twelve-depth82-seven-high.json
g++ -O3 -std=c++17 scripts/weight_sparse_prefix_gmp.cc -lgmpxx -lgmp -o /tmp/weight-sparse-prefix
sed 's/unsigned B = 12/unsigned B = 16/' scripts/weight_eleven_sparse_tail_gmp.cc >/tmp/weight-eleven-b16.cc
g++ -O3 -std=c++17 /tmp/weight-eleven-b16.cc -lgmpxx -lgmp -o /tmp/weight-eleven-b16
for worker in /tmp/weight-sparse-prefix /tmp/weight-eleven-b16; do
  python3 scripts/weight_eleven_sparse_tail.py --all-low12 \
    --low12-mask results/weight-twelve-depth82-seven-high.json --first-high 82 --max-high 4 \
    --gmp "$worker" --jobs 3 | cmp - results/weight-twelve-depth82-seven-short-tails.json || exit 1
done
g++ -O3 -std=c++17 scripts/weight_inner_hybrid_gmp.cc -lgmpxx -lgmp -o /tmp/weight-inner-three
sed 's/unsigned B = 12/unsigned B = 16/' scripts/weight_inner_hybrid_gmp.cc >/tmp/weight-inner-three16.cc
g++ -O3 -std=c++17 /tmp/weight-inner-three16.cc -lgmpxx -lgmp -o /tmp/weight-inner-three16
python3 scripts/weight_twelve_inner_clock_layer.py --mask results/weight-twelve-depth78-seven-high.json \
  --first-high 78 --high 6 --clock 92 94 100 --worker /tmp/weight-inner-three \
  --worker /tmp/weight-inner-three16 --cache "$(mktemp -d)" --jobs 3 \
  | cmp - results/weight-twelve-depth78-seven-six-clock92-94-100.json
~~~

## Depth-82 six-high clocks 85, 86, 88 and 89

Use $T$ on the positive integers, halving even inputs and sending odd $x$ to $(3x+1)/2$. Among the depth-82 survivors with six low ones, the six-high cohorts at clocks 85, 86, 88 and 89 have respectively 1, 3, 4 and 2 roots. For each of these ten residues $u$ and every $n\ge 2^{71}$ with $n\equiv u\pmod{2^{82}}$, if $n$ has at most twelve ones in bit positions 0 through 854, then there is either a strict drop or a merger with some positive $m<n$ by shortcut clock 855 on the $n$ leg. Thus none of these classes can contain a least nonconvergent start with that low-bit weight.

The exact block-width-12 and block-width-16 replays agree on 2,282,950 partial nodes, 43,909,991 literal completions and 876,554 internal merger cuts. No fully placed leaf is below the floor. At a partial node with certificate clock $a$, each possible next bit $e<a$ is represented by the child adding $2^e$, consuming one of the available bits. If no represented bit remains below $a$, the actual start is the partial start plus $2^as$ with $s\ge 0$. A prefix with $q$ odd steps shifts its endpoint by $3^qs$. Strict descent implies $3^q<2^a$ by the nonnegative affine offset. For an incoming merger word of length $b$ with $r$ odd steps, the gate checks $r\le q$ and $2^b3^{q-r}\le 2^a$. The smaller seed shifts by $2^b3^{q-r}s$, an integer multiple of $2^b$ preserving the incoming word, and remains strictly smaller. If six bits have all been placed, the replay instead finds a literal drop. This proves coverage by induction on the remaining bit budget, applied to $n\bmod 2^{855}$ and then lifted to $n$. All orbit searches abort rather than classify if they need more than 2,000 steps. A separate scalar orbit verifies literal first drop at 855 on bits $0,1,3,4,51,78,84,152,216,378,509,566$. This is a maximum certificate clock, not a literal first-drop bound on branches removed by mergers.

There are now 79 depth-82 weight-twelve classes: 48 five-high, 23 six-high and eight seven-high. The earlier depths are unchanged. The next unresolved six-high cohorts begin at clocks 92, 94, 96 and 97. No conclusion follows for unrestricted bit weight or for the later orbits of retained roots.

~~~sh
set -o pipefail
g++ -O3 -std=c++17 scripts/weight_inner_hybrid_gmp.cc -lgmpxx -lgmp -o /tmp/weight-inner-three
sed 's/unsigned B = 12/unsigned B = 16/' scripts/weight_inner_hybrid_gmp.cc >/tmp/weight-inner-three16.cc
g++ -O3 -std=c++17 /tmp/weight-inner-three16.cc -lgmpxx -lgmp -o /tmp/weight-inner-three16
python3 scripts/weight_twelve_inner_clock_layer.py \
  --mask results/weight-twelve-depth82-seven-high.json --first-high 82 --high 6 \
  --clock 85 86 88 89 --worker /tmp/weight-inner-three --worker /tmp/weight-inner-three16 \
  --cache "$(mktemp -d)" --jobs 3 | cmp - results/weight-twelve-depth82-seven-six-clock85-89.json
~~~

## Depth-82 six-high clocks 92, 94, 96 and 97 and backward transfer to depth 86

For the positive shortcut map $T$ (even $x\mapsto x/2$, odd $x\mapsto(3x+1)/2$), the next cohort contains five depth-82 residues with six low ones: one root at literal clock 92, two at 94, one at 96 and one at 97. For every $n\ge2^{71}$ in any of those five classes, at most twelve ones in positions 0 through 776 guarantee a strict drop or a meeting with the orbit of a positive $m<n$ by step 777 on the $n$ leg. The two block widths agree on 3,122,274 partial nodes, 60,264,019 literal completions, 1,199,223 merger cuts and zero below-floor complete leaves. The cap is 2,000; an unresolved node aborts the replay. A separate scalar orbit gives first drop at 777 for the witness with bits $0,1,3,4,46,79,82,104,174,250,484,616$.

The bit-budget induction is as in the preceding cohort: for a partial start, split on every possible next one below its witness clock. If no such bit remains, lift the certificate to the start by the common parity word, which shifts the incoming seed by no more than the shift in the start. Complete leaves have literal descent. The five classes are excluded for a least counterexample, since any smaller positive start would already reach 1. That leaves 74 depth-82 roots, of which 48 are five-high, 18 six-high and eight seven-high. The 777 bound is a certificate clock, not a literal first-drop claim on pruned branches.

For the refinement of the eight seven-high parents, the early-absence proof extends without a new inverse search. Fix $D\ge1$ and set
\[
\rho_D=\max\{3^k/2^j:1\le j\le D,\ 0\le k\le D,\ 3^k<2^j\}.
\]
For any $N>D/(3(1-\rho_D))$, the [backward transfer](#one-large-representative-decides-the-early-certificate-of-a-dyadic-class) holds through each $d\le D$ for every pair $u,v\ge N$ congruent modulo $2^d$. Indeed, before a drop, every odd step's relative surcharge is at most $1+1/(3n)$. The endpoint at $a\le D$ is bounded by $n(3^q/2^a)/(1-D/(3n))$ by the geometric bound on the binomial expansion. If the incoming length is $b$ and its odd count is $r\le q$, the inverse slope in the transfer is $2^{b-a}3^{q-r}$. If strictly less than one, it is at most $\rho_D$: take $j=a-b$ and $k=q-r$. The incoming word has nonnegative forward offset, so a legal inverse at a positive target has $m/n\le\rho_D/(1-D/(3n))<1$. A legal inverse is positive because nonpositive integers are forward-invariant. If the slope is one, shifting along the common parity class keeps $m-n$ unchanged. The same strict-ratio bound with the empty incoming word proves descent transfer in either direction before any earlier certificate. Inducting on the clock gives equality of the first certificate (or absence), with priority to descent on a tie.

Exact comparison of the finite powers gives $\rho_{82}=\rho_{86}=3^{41}/2^{65}$. The sufficient integer floors from this bound are 2,399 and 2,516, respectively; the project's floor $2^{71}$ exceeds both. Thus in a depth-86 lift of a retained depth-82 root, compute its first 82 forward states but omit the inverse search and descent checks there. This does not classify clocks 83 through 86; those still require replay, and passing those clocks gives no conclusion about later ones.

~~~sh
set -o pipefail
# Compile the two worker widths as in the preceding cohort.
python3 scripts/weight_twelve_inner_clock_layer.py \
  --mask results/weight-twelve-depth82-seven-high.json --first-high 82 --high 6 \
  --clock 92 94 96 97 --worker /tmp/weight-inner-three --worker /tmp/weight-inner-three16 \
  --cache "$(mktemp -d)" --jobs 3 | cmp - results/weight-twelve-depth82-seven-six-clock92-97.json
python3 - <<'PY'
from fractions import Fraction
for D in (82, 86):
    rho, j, k = max((Fraction(3**k, 2**j), j, k)
                    for j in range(1, D+1) for k in range(D+1)
                    if 3**k < 2**j)
    print(D, j, k, int(Fraction(D, 3)/(1-rho))+1)
PY
# 82 65 41 2399
# 86 65 41 2516
~~~

## Depth-86 refinement and six-high clocks 102 through 108 at depth 82

Let $T$ be the positive shortcut map, halving even inputs and sending odd $x$ to $(3x+1)/2$. Set the verification floor $F=2^{71}$. For each of the eight depth-82 roots $u$ with five low ones, take all $y=u+i2^{82}$ with $0\le i<16$ and represent each class by $F+((y-F)\bmod 2^{86})$. The preceding backward transfer proves absence of strict descents and slope-safe smaller-source mergers through clock 82 for every such representative. Compute the forward states through 82, then check clocks 83–86, with strict drop taking priority. The ungated Python and opposite-predecessor GMP searches agree for all 128 classes: 17 drops, six mergers and 105 retained. Of the retained roots, 7, 25, 38, 28 and 7 need respectively three, four, five, six and seven additional ones at weight twelve. This partition replaces the eight depth-82 seven-high roots; it is not a bound on the remaining classes' stopping times.

For each excluded class, for every $n\ge F$ in it, use the same certified parity words: if the outgoing clock is $a\le86$ and its odd count is $q$, the shift to $n$ is $2^as$ for $s\ge0$ and the endpoint shift is $3^qs$. A strict drop has $3^q<2^a$ by its nonnegative offset. For an incoming word of length $b$ with $r\le q$ odd steps the seed shifts by $2^b3^{q-r}s\le2^as$, so stays positive and strictly below the lifted start, and its endpoint shifts by the same amount.

Both exact strict-descendant block widths close all 32 short tails at depth 86. The seven three-high roots use 2,229 partial nodes and 39,126 literal completions, with maximum clock 394. The 25 four-high roots use 378,864 partial nodes and 9,332,930 literal completions, with maximum clock 634. No complete leaf is below the floor. A scalar first-drop replay confirms clock 634 on bits $0,1,3,4,39,82,84,85,112,123,222,425$. Thus for every $n\ge F$ in a short-tail residue with at most twelve ones in positions 0 through 633, a strict drop occurs by clock 634.

Separately, both internal-merger block widths close nine six-high depth-82 roots at clocks 102, 104, 105, 107 and 108, with respective counts 2, 1, 2, 2 and 2. They agree on 24,384,004 partial nodes, 513,585,132 literal completions, 9,443,963 merger cuts and no below-floor leaves. Scalar iteration verifies the maximal witness clock 877 on bits $0,1,3,4,49,78,85,91,136,170,282,289$. Every $n\ge F$ in one of these nine classes with at most twelve ones in positions 0 through 876 has a strict drop or smaller-start merger by clock 877 on the $n$ leg. That is not a literal first-drop claim on merger-cut branches.

For each tail claim, induction on the remaining bits of $n\bmod 2^H$ ($H=634$ or 877) suffices: if the next represented bit is below the certificate clock of the current partial node, pass to its checked child and use one bit. Otherwise $n$ differs from that node only above its certificate clock and the preceding lift preserves its certificate. A complete leaf has a literal drop and can lift it to $n$ since its clock is at most $H$. The replays abort instead of classifying a node if a required clock exceeds 2,000. Either certificate contradicts minimality if $n$ is the least nonconvergent start.

The new weight-twelve frontier is 856 depth-66, 10 depth-70, 15 depth-74, 14 depth-78, 57 depth-82 and 73 depth-86 classes. At depth 82 there are 48 five-high and nine six-high; at depth 86 there are 38 five-high, 28 six-high and seven seven-high. The first unproved step for any retained start is whether its **actual** later orbit supplies a strict drop or a smaller-start meeting.

~~~sh
set -o pipefail
g++ -O3 -std=c++17 scripts/weight_refinement_exact.cc -lgmpxx -lgmp -o /tmp/weight-refinement86
python3 scripts/weight_twelve_refinement62_shards.py --depth 86 --skip-certified-parent \
  --worker /tmp/weight-refinement86 --cache "$(mktemp -d)" --jobs 3 \
  | cmp - results/weight-twelve-depth86-seven-high.json
g++ -O3 -std=c++17 scripts/weight_sparse_prefix_gmp.cc -lgmpxx -lgmp -o /tmp/weight-sparse-prefix
sed 's/unsigned B = 12/unsigned B = 16/' scripts/weight_eleven_sparse_tail_gmp.cc >/tmp/weight-eleven-b16.cc
g++ -O3 -std=c++17 /tmp/weight-eleven-b16.cc -lgmpxx -lgmp -o /tmp/weight-eleven-b16
for worker in /tmp/weight-sparse-prefix /tmp/weight-eleven-b16; do
  python3 scripts/weight_eleven_sparse_tail.py --all-low12 \
    --low12-mask results/weight-twelve-depth86-seven-high.json --first-high 86 --max-high 4 \
    --gmp "$worker" --jobs 3 | cmp - results/weight-twelve-depth86-seven-short-tails.json || exit 1
done
# Compile the two internal-merger workers as in the depth-82 clock 85–89 section.
python3 scripts/weight_twelve_inner_clock_layer.py \
  --mask results/weight-twelve-depth82-seven-high.json --first-high 82 --high 6 \
  --clock 102 104 105 107 108 --worker /tmp/weight-inner-three --worker /tmp/weight-inner-three16 \
  --cache "$(mktemp -d)" --jobs 3 | cmp - results/weight-twelve-depth82-seven-six-clock102-108.json
~~~

## Depth-86 five-high tails and six-high clocks 88 through 94

Let $T$ halve even positive integers and send odd $x$ to $(3x+1)/2$. Let $F=2^{71}$. At depth 86, all 38 retained roots with seven low ones and a budget of five further ones are closed. For each such root $u$ and every $n\ge F$ congruent to $u$ modulo $2^{86}$, at most twelve ones in positions 0 through 884 guarantee strict descent or a merger with some positive $m<n$ by clock 885 on the $n$ leg.

The five-high root catalog collects incoming words with at most sixteen odd steps with the established ballot and cross-odd dominance rules. The verified root witnesses shorten the first-bit range on 15 roots, removing 49 of 863 original positions. Their actual outgoing clocks reach at most 147 and the original literal root clocks reach at most 162. The two exact strict-descendant widths agree for each of the 814 remaining first-bit children: 15,462,588 partial nodes, 371,379,044 literal completions, and zero below-floor leaves. The maximal literal stopping time is 885, independently replayed by scalar iteration on the bits $0,1,3,4,39,82,83,88,100,277,465,476$.

The proof splits first on the next bit. If it is below the root cutoff, the corresponding checked child consumes one of the five bits. Otherwise all remaining bits of the actual start are at or above the root certificate clock $a$, so $n=u+2^as$ for some $s\ge0$. Writing $q$ for the outgoing odd count, the endpoint shifts by $3^qs$. A strict drop has $3^q<2^a$. A checked merger word of length $b$, with $r\le q$ odd steps, shifts its smaller source by $2^b3^{q-r}s\le2^as$ with unchanged word and the same endpoint shift, so it still starts strictly below $n$. Induct in the checked strict-descendant trees by consuming the next bit until a witness lifts or a literal leaf is reached. Truncate at bit 885 for this induction; all witness clocks are at most that bound, so higher bits do not affect the lift.

Separately, the six-high depth-86 cohorts at clocks 88, 89, 91, 92 and 94 contain 2, 4, 2, 2 and 2 roots. Both internal-merger widths agree on 2,587,629 partial nodes, 49,917,626 literal completions, 995,038 internal merger cuts and no below-floor leaves. The maximum certificate clock is 793, confirmed by scalar first drop on bits $0,1,3,4,51,83,87,117,135,287,326,423$. The same bit-budget induction, now permitting verified merger cuts inside the tree, gives a drop or smaller-start merger by step 793 whenever $n\ge F$ is in one of these twelve classes and has at most twelve ones in positions 0 through 792. Both sets of replays abort on any required clock beyond 2,000. Neither cohort supplies a literal first-drop bound for its merger-pruned branches.

If any of these starts were the least positive integer failing to reach 1, a smaller positive start would already reach 1, so either certificate is a contradiction. This closes all depth-86 five-high classes and leaves 23 at depth 86: sixteen six-high and seven seven-high. The earlier depths are unchanged. The seven seven-high roots can refine to depth 90 using certified absence through 86; the remaining six-high cohorts are separate. Eventually obtaining a certificate for every individual start, without any fixed binary-weight bound, is still unproved.

~~~sh
set -o pipefail
# Compile both strict-descendant widths and both internal-merger widths as above.
p=results/weight-twelve-depth86-seven-five-high
python3 scripts/sparse_tail_bounded_odd_cuts.py \
  --input results/weight-twelve-depth86-seven-high.json --first 86 --retained-weight 7 \
  --max-odd 16 --cross-dominant --ballot | cmp - "$p-cuts.json"
python3 scripts/weight_twelve_hybrid_child_receipts.py \
  --mask results/weight-twelve-depth86-seven-high.json --cuts "$p-cuts.json" \
  --worker /tmp/weight-sparse-prefix --worker /tmp/weight-eleven-b16 \
  --out "$(mktemp -d)" --children "$(mktemp -d)" --jobs 3 --summary | cmp - "$p.json"
python3 scripts/weight_twelve_inner_clock_layer.py \
  --mask results/weight-twelve-depth86-seven-high.json --first-high 86 --high 6 \
  --clock 88 89 91 92 94 --worker /tmp/weight-inner-three --worker /tmp/weight-inner-three16 \
  --cache "$(mktemp -d)" --jobs 3 | cmp - results/weight-twelve-depth86-seven-six-low.json
~~~

## Closing the depth-82 five-high cohort and six depth-86 six-high classes

Use the shortcut map $T$ on positive integers, with even step $x/2$ and odd step $(3x+1)/2$, and let $F=2^{71}$. All 48 depth-82 roots with seven low ones and a budget of five further ones are now closed. For every $n\ge F$ in one of those residue classes, at most twelve ones in positions 0 through 874 imply a strict drop or a merger with the orbit of a positive $m<n$ by clock 875 on the $n$ leg.

With the sixteen-odd ballot catalog and cross-odd dominance, the checked root mergers shorten the first-bit range at 24 roots and remove 68 of 1,138 original choices. The largest literal root clock is 189 and the largest actual outgoing root merger clock is 171. The two exact block widths agree for all 1,070 remaining first-bit children: 12,780,310 partial nodes, 282,036,240 literal completions and no below-floor complete leaves. Scalar iteration independently verifies first drop at 875 on the witness with bits $0,1,3,4,45,80,81,94,223,383,393,602$.

At depth 86, six more six-high classes close, one each at clocks 97, 99, 105, 107, 115 and 116. Both internal-merger widths agree on 17,532,187 partial nodes, 391,970,444 literal completions, 6,818,135 merger cuts and no below-floor leaves. Scalar iteration gives the largest witness clock 983 on bits $0,1,2,6,33,84,90,161,211,449,565,683$. Every $n\ge F$ in one of those six classes with at most twelve ones in positions 0 through 982 has a drop or a smaller-start merger by clock 983 on the $n$ leg. Replays abort rather than classify an unresolved node at cap 2,000. The clock bounds are for certificates, not literal first descent on merger-pruned branches.

In both cohorts, for the claimed cutoff $H$, follow the checked tree on $n\bmod2^H$. If the next bit is below the recorded witness clock $a$, take its child and reduce the remaining bit allowance. Otherwise $n=u+2^as$ with $s\ge0$ at the current partial start $u$. With $q$ odd outgoing steps the endpoint shifts by $3^qs$. The strict-drop slope is less than one, and for a verified merger word with incoming length $b$ and odd count $r\le q$, the smaller seed shifts by $2^b3^{q-r}s\le2^as$. That integer shift preserves the incoming word and the strict inequality with the lifted start. If the recursion uses all the available bits, a complete leaf has a checked literal drop by $H$. This is induction on a finite bit budget; it makes no assertion for starts with more than twelve ones below the applicable cutoff. If such an $n$ were a least nonconvergent start, either certificate would contradict minimality.

The weight-twelve frontier is now 856 depth-66, 10 depth-70, 15 depth-74, 14 depth-78, nine depth-82 and seventeen depth-86 classes. The nine depth-82 classes are all six-high. At depth 86, ten are six-high and seven are awaiting the refinement to depth 90.

~~~sh
set -o pipefail
# Compile the strict-descendant and internal-merger widths as above.
p=results/weight-twelve-depth82-seven-five-high
python3 scripts/sparse_tail_bounded_odd_cuts.py \
  --input results/weight-twelve-depth82-seven-high.json --first 82 --retained-weight 7 \
  --max-odd 16 --cross-dominant --ballot | cmp - "$p-cuts.json"
python3 scripts/weight_twelve_hybrid_child_receipts.py \
  --mask results/weight-twelve-depth82-seven-high.json --cuts "$p-cuts.json" \
  --worker /tmp/weight-sparse-prefix --worker /tmp/weight-eleven-b16 \
  --out "$(mktemp -d)" --children "$(mktemp -d)" --jobs 3 --summary | cmp - "$p.json"
python3 scripts/weight_twelve_inner_clock_layer.py \
  --mask results/weight-twelve-depth86-seven-high.json --first-high 86 --high 6 \
  --clock 97 99 105 107 115 116 --worker /tmp/weight-inner-three --worker /tmp/weight-inner-three16 \
  --cache "$(mktemp -d)" --jobs 3 | cmp - results/weight-twelve-depth86-seven-six-next.json
~~~

## Selected six-high replays at depths 66, 70, 74 and 78

Use the positive shortcut map $T$, with even step $x/2$ and odd step $(3x+1)/2$, and floor $F=2^{71}$. A six-high root has six ones below its stated depth and a budget of six further ones. The following exact replays exclude 29 previously open roots; the selected-root receipts name each root individually and do not certify the unlisted roots at the same clock.

| Depth | Root clocks and counts | Partial nodes | Literal completions | Merger cuts | Maximum certificate clock $H$ |
| --- | --- | ---: | ---: | ---: | ---: |
| 66 | 89 (11), 91 (4), 92 (8) | 75,855,478 | 1,577,788,160 | 29,343,919 | 883 |
| 70 | 100 (1) | 7,378,317 | 152,951,023 | 2,857,629 | 796 |
| 74 | 105 (1), 107 (1) | 9,385,737 | 191,851,819 | 3,630,062 | 850 |
| 78 | 104 (1), 111 (1), 119 (1) | 16,237,477 | 326,847,725 | 6,272,775 | 791 |

The independent block widths 12 and 16 agree on every row, with no complete leaf below the floor and a cap of 2,000 steps (abort on unresolved nodes). Separate scalar iteration confirms each maximum on the literal witness in the corresponding receipt. At depth 66 the witness at 883 has bits $0,1,3,4,45,55,68,122,262,386,580,699$.

For every $n\ge F$ in a certified residue with at most twelve ones in positions 0 through $H-1$, there is a strict drop or a merger with some positive $m<n$ by $H$ on the $n$ leg. In fact, at each partial node $u$ with certificate clock $a\le H$, either the next represented bit of $n\bmod2^H$ lies below $a$ and consumes one bit in a checked child, or $n=u+2^as$ for an integer $s\ge0$. A shared parity word with $q$ odd steps shifts its endpoint by $3^qs$. A drop has $3^q<2^a$ by the nonnegative offset. An incoming word with length $b$ and $r\le q$ odd steps has its smaller seed shifted by $2^b3^{q-r}s\le2^as$, so preserves the merger and strict ordering. A fully placed leaf has a literal drop, which also lifts. Induction on the remaining bit budget proves the claim. It excludes a least nonconvergent start because every smaller positive start already reaches 1; it does not bound literal first-drop time on all branches removed by a merger.

The frontier changes to 833 depth-66, nine depth-70, thirteen depth-74 and eleven depth-78 classes. Nine depth-82 and seventeen depth-86 classes are unchanged. Of the clock groups touched, seven roots remain at depth 66 (three at 89, two each at 91 and 92), two at depth 70 clock 100, and one each at depth 74 clocks 105 and 107. The depth-78 clocks 104, 111 and 119 are fully closed. No unrestricted first-descent implication follows.

~~~sh
set -o pipefail
# Compile /tmp/weight-inner-three and /tmp/weight-inner-three16 as above.
for d in 66 70 74 78; do
  case "$d" in
    66) mask=results/weight-twelve-depth66.json; clocks="89 91 92"; suffix=six-selected ;;
    70) mask=results/weight-twelve-depth70-seven-high.json; clocks="100"; suffix=six-selected ;;
    74) mask=results/weight-twelve-depth74-seven-high.json; clocks="105 107"; suffix=six-selected ;;
    78) mask=results/weight-twelve-depth78-seven-high.json; clocks="104 111 119"; suffix=seven-six-clock104-111-119 ;;
  esac
  p=results/weight-twelve-depth$d-$suffix.json
  roots=$(python3 -c 'import json,sys;print(*(r[0] for r in json.load(open(sys.argv[1]))["roots"]))' "$p")
  extra=()
  if [ "$d" != 78 ]; then extra=(--root $roots); fi
  python3 scripts/weight_twelve_inner_clock_layer.py --mask "$mask" --first-high "$d" \
    --high 6 --clock $clocks "${extra[@]}" --worker /tmp/weight-inner-three \
    --worker /tmp/weight-inner-three16 --cache "$(mktemp -d)" --jobs 3 | cmp - "$p" || exit 1
done
~~~

## Binary-weight obstruction for deep adjacent generators and seven further root exclusions

Use $T$ on positive integers, with even step $x/2$ and odd step $(3x+1)/2$. Let $w_d(n)$ count the ones in bit positions $0,\ldots,d-1$ of $n$. In [555tery's adjacent-generation statement](https://github.com/555tery/quandle-orbit-series/issues/116#issuecomment-7482243617), column selectors at depth $d\ge3$ are $k\equiv-23/27,-7/9,-2/3\pmod{2^d}$ (odd denominators invertible). For every integer $k\ge0$ in these classes put $a=9k+5$ and $b=a+1$. Their exact low weights are
\[
\begin{array}{c|c|c|c}
 k & a\bmod 2^d & w_d(a)&w_d(b)\\ \hline
 -23/27 & -8/3 & \lfloor(d-2)/2\rfloor & 1+\lfloor(d-2)/2\rfloor\\
 -7/9 & -2 & d-1 & d\\
 -2/3 & -1 & d & 0
\end{array}
\]
For the first row, $-\tfrac13=1+4+4^2+\cdots$ as a congruence modulo each $2^d$: the finite sum through $4^{L-1}$ satisfies $-3\sum_{i<L}4^i=1-4^L$, and the error vanishes modulo $2^d$ when $2L\ge d$. Multiplying by 8 puts ones exactly at $3,5,\ldots<d$; adding one sets bit 0 without carry. The last two rows use $2^d-2$ and $2^d-1$. Thus for every $W\ge0$ and $d\ge2W+4$, **every left endpoint** in the deep generators has more than $W$ ones below bit $d$. At weight twelve the exclusion starts at $d=28$. In the third row $b$ itself can have only two ones in total: take $b=3\cdot2^j$ for any odd $j\ge d$, since $2^j\equiv2\bmod3$ makes $b=9k+6$ for $k\ge0$. This example rules out replacing the left-endpoint condition by a claim that both endpoints must be dense. Knowing the right endpoint converges does not establish the required merger.

This obstruction concerns directly applying a fixed-weight theorem to these endpoints, not the generator identity, its shallow versions, or a reduction of the left endpoints by some other argument. Deep cylinder sparsity is low frequency of residues, not low binary weight of their left endpoints. The missing implication is a genuine merger for each required pair or a new reduction to generators for which both endpoints are certified. In the present weight route the missing implication remains a drop or smaller-start meeting from the actual later orbit of each retained start.

Separately, among the prior unresolved six-high cohorts, five more depth-66 roots close (two at 89, one at 91, two at 92), and both depth-86 roots at 119 close. The matched widths report respectively 22,111,887 and 10,605,921 partial nodes, 470,965,907 and 213,368,739 literal completions, 8,578,236 and 4,097,877 merger cuts, and no below-floor leaves. Scalar replay verifies the respective maximum certificate clocks 864 and 866. The bit-budget induction above applies to every $n\ge2^{71}$ in a listed class with at most twelve ones below the applicable clock: a next bit below the certificate clock uses a checked child, while all higher bits preserve it by the common parity word and the slope-safe shift of the smaller start. A checked complete leaf instead gives literal descent. Either certificate contradicts minimality of a nonconvergent $n$.

This leaves 828 depth-66 classes and fifteen depth-86 classes, with earlier counts at the other depths unchanged. The already started depth-90 replays are separate. There are now just two unresolved roots in the three selected depth-66 groups: one each at 89 and 91.

~~~sh
set -o pipefail
# Compile both internal-merger widths as above. A needed clock beyond 2,000 aborts.
python3 scripts/weight_twelve_inner_clock_layer.py --mask results/weight-twelve-depth66.json \
  --first-high 66 --high 6 --clock 89 91 92 \
  --root 18446779258081640475 288231475663339547 36893488697174917147 \
         9223374235878031387 9223407221226864667 \
  --worker /tmp/weight-inner-three --worker /tmp/weight-inner-three16 \
  --cache "$(mktemp -d)" --jobs 3 | cmp - results/weight-twelve-depth66-six-selected-second.json
python3 scripts/weight_twelve_inner_clock_layer.py --mask results/weight-twelve-depth86-seven-high.json \
  --first-high 86 --high 6 --clock 119 --worker /tmp/weight-inner-three --worker /tmp/weight-inner-three16 \
  --cache "$(mktemp -d)" --jobs 3 | cmp - results/weight-twelve-depth86-seven-six-clock119.json
~~~

## Depth-90 refinement and short tails at weight twelve

Use the shortcut map $T$ on positive integers, with even step $x/2$ and odd step $(3x+1)/2$. Let $F=2^{71}$. For each of the seven retained depth-86 roots $u$ with five low ones, take all sixteen lifts $y=u+i2^{86}$ with $0\le i<16$ and use the least representative $F+((y-F)\bmod2^{90})$. Certified absence transfers through clock 86: the sufficient integer floor 2,516 in the [backward transfer bound](#depth-82-six-high-clocks-92-94-96-and-97-and-backward-transfer-to-depth-86) is below $F$. So compute the forward states through 86, and check the four possible new certificate clocks 87–90. The exact ungated Python and first-certificate-gated GMP searches agree for all 112 lifts: 14 strict drops, 13 slope-safe smaller-source mergers, and 85 retained. The retained roots at weight twelve have respectively 6, 20, 33, 21 and 5 tails of lengths three through seven.

For every $n\ge F$ in any of the 27 excluded classes, its difference from this representative is $2^as$ with $s\ge0$ at the witness clock $a\le90$. The outgoing word with $q$ odd steps shifts its target by $3^qs$. Because the Collatz affine offset is nonnegative, a descent witness has $3^q<2^a$. A meeting with a smaller source using $b$ steps and $r$ odd inputs in the incoming word is slope-safe if $r\le q$ and $2^b3^{q-r}\le2^a$. In that case the smaller seed moves by $2^b3^{q-r}s$, preserving its parities, positivity and strict ordering while matching the target shift. Either outcome therefore rules out a least nonconvergent start, with no weight restriction for these 27 excluded classes.

Both strict-descendant block widths settle all 26 short tails. The six three-high roots visit 2,175 partial nodes and 36,428 literal completions, with maximum clock 452. The 20 four-high roots visit 155,877 partial nodes and 3,064,880 literal completions, with maximum clock 636. No fully placed leaf is below $F$. A scalar orbit independently confirms the literal first drop at 636 on bits $0,1,3,4,39,87,88,89,128,171,293,360$. The replays abort on a needed clock beyond 2,000. For every $n\ge F$ with at most twelve ones in positions 0 through 635 in one of these short-tail classes, follow the finite checked tree on $n\bmod2^{636}$. Consume one bit below the current node's witness clock in a checked child, or, when there is no such bit, lift the node's strict drop as above. A fully placed leaf has a strict drop as well. Induction on the remaining bit budget proves that every such $n$ descends by 636, regardless of its bits at positions 636 and higher.

This replaces seven depth-86 classes with 59 classes at depth 90 (33 five-high, 21 six-high, five seven-high), leaving eight at depth 86. Other depths are unchanged. The next question is whether one of the recorded residual words has a later certificate on every admissible sparse tail; retaining a word through clock 90 does not assert a later witness or its absence.

~~~sh
set -o pipefail
g++ -O3 -std=c++17 scripts/weight_refinement_exact.cc -lgmpxx -lgmp -o /tmp/weight-refinement90
python3 scripts/weight_twelve_refinement62_shards.py --depth 90 --skip-certified-parent \
  --worker /tmp/weight-refinement90 --cache "$(mktemp -d)" --jobs 4 \
  | cmp - results/weight-twelve-depth90-seven-high.json
# Compile both strict-descendant block widths as in the depth-86 section.
for worker in /tmp/weight-sparse-prefix /tmp/weight-eleven-b16; do
  python3 scripts/weight_eleven_sparse_tail.py --all-low12 \
    --low12-mask results/weight-twelve-depth90-seven-high.json --first-high 90 --max-high 4 \
    --gmp "$worker" --jobs 3 | cmp - results/weight-twelve-depth90-seven-short-tails.json || exit 1
done
~~~

## All depth-90 five-high classes and six-high clocks 91 through 97

Let $T$ be the shortcut map on positive integers: $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Set $F=2^{71}$. For every $n\ge F$ in any of the 33 depth-90 five-high classes, if $n$ has at most twelve ones below bit 779, a strict drop or a meeting with a smaller positive start occurs by clock 779 on the $n$ leg. The sixteen-odd ballot catalog with cross-odd dominance cuts 33 of 584 root next-bit choices across ten roots. Every root clock is at most 154 (actual merger witness clocks at most 152). The two strict-descendant block widths agree on all 551 remaining first-bit children, totaling 4,024,192 partial nodes and 80,723,969 literal completions. The literal witness at 779, verified by scalar iteration, has bits $0,1,2,6,33,86,88,104,110,169,247,333$.

At depth 90 the six-high clock groups 91, 92, 94, 96 and 97 contain respectively 2, 1, 1, 2 and 3 roots. The two internal-merger block widths agree on 900,438 partial nodes, 15,451,019 literal completions and 343,624 merger cuts. The maximum witness clock is 701, confirmed by scalar first drop on bits $0,1,2,6,33,88,91,118,127,283,357,480$. For every $n\ge F$ in one of these nine classes, at most twelve ones below bit 701 imply the same alternative by clock 701. Neither replay has any complete leaf below $F$, and both abort if a required clock exceeds 2,000.

For each stated bound $H$, trace the checked children on $n\bmod2^H$. At a partial start $u$ whose certificate has clock $a$, either a next one occurs below $a$ and is consumed in a corresponding child, or $n=u+2^as$ with $s\ge0$. The common outgoing word with $q$ odd steps shifts the target by $3^qs$. For a strict drop $3^q<2^a$ since the offset is nonnegative. A witnessed incoming word of length $b$ with $r\le q$ odds shifts its smaller start by $2^b3^{q-r}s\le2^as$, preserving its word and common endpoint. In the five-high replay these merger cuts are at the root only; the six-high replay also uses them in the tree. A complete leaf has a literal strict drop. This proves coverage by induction on the remaining bit budget and does not require any assumption on bits above $H-1$. If $n$ were a least nonconvergent integer, either certificate would contradict minimality. The bounds are not assertions of literal first descent on the pruned branches.

That leaves twelve six-high and five seven-high classes at depth 90. Other depths are unchanged. To refine the seven-high classes further, the preceding general backward bound through 90 has $\rho_{90}=3^{41}/2^{65}$ and sufficient integer floor 2,633 (replace 86 by 90 in the exact power comparison). Thus the depth-94 lift need only check new certificates at clocks 91–94, using the original $F$. The first unproved implication is the existence of a later physical witness on each retained tail; a density bound does not discharge that pointwise condition.

~~~sh
set -o pipefail
# Compile the strict-descendant and internal-merger widths as above.
p=results/weight-twelve-depth90-seven-five-high
python3 scripts/sparse_tail_bounded_odd_cuts.py \
  --input results/weight-twelve-depth90-seven-high.json --first 90 --retained-weight 7 \
  --max-odd 16 --cross-dominant --ballot | cmp - "$p-cuts.json"
python3 scripts/weight_twelve_hybrid_child_receipts.py \
  --mask results/weight-twelve-depth90-seven-high.json --cuts "$p-cuts.json" \
  --worker /tmp/weight-sparse-prefix --worker /tmp/weight-eleven-b16 \
  --out "$(mktemp -d)" --children "$(mktemp -d)" --jobs 3 --summary | cmp - "$p.json"
python3 scripts/weight_twelve_inner_clock_layer.py \
  --mask results/weight-twelve-depth90-seven-high.json --first-high 90 --high 6 \
  --clock 91 92 94 96 97 --worker /tmp/weight-inner-three --worker /tmp/weight-inner-three16 \
  --cache "$(mktemp -d)" --jobs 3 | cmp - results/weight-twelve-depth90-seven-six-low.json
~~~

## One ternary lift per depth-12 root and seven depth-90 tail exclusions

**A four-extra-odd gate that the dyadic sieve misses.** Let $T$ act on positive integers, halving evens and sending odd $x$ to $(3x+1)/2$. For every positive odd $n\equiv60\bmod81$, put $m=(64n-33)/81$. Then $m$ is positive, odd and strictly less than $n$. In fact $m+1=16(4n+3)/81$ has exactly four factors of 2, because $(4n+3)/81$ is an odd integer. Four consecutive odd steps take $m$ to $4n+2$, and the next even step takes it to $2n+1$.

Suppose additionally that $n$ has exactly $\ell\ge1$ initial odd steps, then an even step followed by an odd step. While the left state $x$ is odd, $T(2x+1)=2T(x)+1$. At the first even state, write $x=2z$ with $z$ odd. The left state reaches $(3z+1)/2$ by the steps even, odd; the companion $2x+1=4z+1$ reaches it by odd, even, even. Thus $T^{\ell+2}(n)=T^{\ell+8}(m)$, with $\ell+1$ and $\ell+5$ odd inputs respectively. The initial binary word matters: for instance $627\equiv60\bmod81$ is odd with two odd inputs leading to 1412, which is $0\bmod4$ and does not permit that final comparison. This is not an obstruction to a later meeting. The witness generalizes the specific arithmetic gate of [Weaver v1, Proposition 5](https://rstation.ai/problems/collatz/papers/1/v1) by using the $2x+1$ identity through the whole actual initial odd run.

In the 33 depth-12 residues retained by the original low-weight dyadic screen, the first even is followed by an odd in every case. The odd-run lengths 2, 3, 4 and 5 occur 11, 13, 5 and 4 times. Consequently each of these residues has a certified subprogression modulo $81\cdot2^{12}$, namely the unique lift with $n\equiv60\bmod81$, by shortcut clock at most 7. No fixed binary-weight hypothesis is needed on those subprogressions. The dyadic screen alone cannot apply this incoming word because its odd count exceeds the outgoing count by four; this is the exact gain from the independent ternary information. This observation does not eliminate the other 80 ternary lifts of any given dyadic root, or prove four excess odds is necessary on the broader word class.

**Depth-90 six-high replays.** The groups with literal root clocks 102, 105, 110, 111 and 127 contain respectively 2, 1, 1, 2 and 1 roots. Both internal-merger widths agree on 10,728,024 partial nodes, 211,114,164 literal completions, 4,134,952 merger cuts and no below-floor leaves. The cap is 2,000 (abort on an unresolved node). Scalar iteration verifies the maximum certificate clock 845 on the witness with bits $0,1,2,6,35,87,90,119,132,140,314,538$.

For every $n\ge 2^{71}$ in one of these seven six-high classes with at most twelve ones below bit 845, the checked tree on $n\bmod2^{845}$ gives a strict drop or a meeting with a positive smaller start by step 845. The induction consumes the next bit if it lies below the node's clock $a$. Otherwise $n=u+2^as$ at the partial node $u$, and the shared word with $q$ odd steps shifts its target by $3^qs$. A literal drop has slope $3^q/2^a<1$. A checked incoming word of length $b$ and odd count $r\le q$ shifts the smaller seed by $2^b3^{q-r}s\le2^as$ so still gives a strictly smaller start and the common target. A complete leaf was checked for literal drop. Either certificate rules out a least nonconvergent start. These are certificate clocks, not literal first-drop bounds for the merger-pruned branches. Ten depth-90 classes remain: five six-high and five seven-high. The other depths are unchanged.

~~~sh
set -o pipefail
# Compile both internal-merger widths as above.
python3 scripts/weight_twelve_inner_clock_layer.py \
  --mask results/weight-twelve-depth90-seven-high.json --first-high 90 --high 6 \
  --clock 102 105 110 111 127 --worker /tmp/weight-inner-three --worker /tmp/weight-inner-three16 \
  --cache "$(mktemp -d)" --jobs 3 | cmp - results/weight-twelve-depth90-seven-six-next.json
python3 - <<'PY'
from collections import Counter
def step(x): return (3*x+1)//2 if x&1 else x//2
def smaller(x,n,a,q,b=0,r=0):
    if x<n and (1<<b)*3**(q-r)<=1<<a: return True
    if b==a: return False
    return (r<q and x%3==2 and smaller((2*x-1)//3,n,a,q,b+1,r+1)
            or smaller(2*x,n,a,q,b+1,r))
c=Counter()
for u in range(1,1<<12,2):
    if u.bit_count()>6: continue
    n=(1<<71)+u
    x,q=n,0
    for a in range(1,13):
        q+=x&1; x=step(x)
        if x<n or smaller(x,n,a,q): break
    else:
        x,j=n,0
        while x&1: x=step(x); j+=1
        assert x%4==2
        c[j]+=1
print(sorted(c.items()))  # [(2, 11), (3, 13), (4, 5), (5, 4)]
PY
~~~

## Six excess odds open five new ternary merger phases

Let $T$ act on positive integers by $x/2$ on evens, $(3x+1)/2$ on odds. For every positive odd $n$ in a row of the following table, define $m=(512n-C)/729$. The table gives the minimum positive odd representative $n_0$, its $m_0$, and a legal forward word from $m_0$.
\[
\begin{array}{r|r|r|r|l|l}
 n\bmod729&C&n_0&m_0&\text{word}&\text{target}\\ \hline
45&441&45&31&OOOOOEOE&2n+1\\
159&489&159&111&OOOOEOOE&2n+1\\
330&561&1059&743&OOOEOOOE&2n+1\\
273&537&273&191&OOOOOOEOEE&T(n)\\
592&569&1321&927&OOOOOEOOEE&T(n)
\end{array}
\]
At these representatives direct iteration gives 91, 319, 2119, 410 and 1982 respectively. Every other odd $n$ in a row is $n_0+1458s$ with $s\ge0$; then $m=m_0+1024s$, so $0<m<n$. The word length is 8 or 10, and $1024s$ is divisible by $2^8$ and $2^{10}$. Thus the word persists and shifts the target by $3^6\cdot4s=2916s$ on the first three rows, and by $3^7s=2187s$ on the last two, exactly as the displayed targets shift. In the first three rows, if $n$ begins with $\ell$ odd steps followed by even–odd, the preceding $2x+1$ companion comparison merges the two arms by clock $\ell+2$ on the $n$ leg; the incoming clock is $\ell+11$ with $\ell+7$ odd inputs, versus $\ell+1$ on the $n$ leg. In the last two rows the meeting is at clock 1 even without that binary word. All five witnesses have $r-q=6$ and comparison slope $512/729$. Together with the known four-excess gate, they give exactly the 14 positive-clock ternary phases listed in the bounded census below.

**Completeness in this finite clock range.** Take the 33 shallow dyadic roots from the preceding section, floor $F=2^{71}$, and $0\le e\le6$. For each root, split the starts further modulo $3^e$ by classifying all $F+u+c2^{12}$ for $0\le c<3^e$. Through outgoing clocks $0\le a\le12$, classify the first strict drop or merger with $0<m<n$, $r\le q+e$, and comparison slope $\lambda=2^{b-a}3^{q-r}\le1$. The inverse search is exhaustive within these constraints: its only inverse edges are $y\mapsto2y$ and, if $y\equiv2\bmod3$, $y\mapsto(2y-1)/3$. The slope bound gives $b\le a+\lfloor\log_2 3^e\rfloor$. With $k$ remaining possible odd steps, both the best possible coefficient and the shifted magnitude $y+1$ are bounded below by multiplying their current values by $(2/3)^k$; even reverse steps can only increase them. The Python traversal uses these two exact prunes; a direct unpruned BigInt enumeration independently matched the first clocks and ternary phases for $e=4,5,6$.

The classification, including absence, is valid for every $n\ge F$ in each combined residue. For two starts differing by $2^a3^es$, the forward endpoint shifts by $3^{q+e}s$; the incoming seed shifts by $2^b3^{q+e-r}s$, keeping its word even if $s<0$ by using $T$ on signed integers. A legal incoming path to the positive target must start positive because the nonpositive integers are forward invariant. The case $\lambda=1$ preserves $m-n$. For $\lambda<1$, the maximum possible ratio at these finite budgets is $243/256$ (the nonnegative exponent cases have $a-b\le12$, and the negative exponent cases give at most $8/9$). Before a drop, the earlier height argument bounds $m/n$ by $\lambda/(1-12/(3n))<1$ for $n\ge F$. The empty incoming word transfers a strict drop the same way. Induction on the first certificate clock, starting at zero, proves the equivalence in both directions on the combined residue.

At excess at most three, every new certificate is an ancestor of the start itself (clock zero). Excess four supplies the previous $60\bmod81$ positive-clock phase. Excess five supplies no additional class compared with lifting the excess-four result. Excess six supplies seven further cells per dyadic root modulo 729, of which two have clock zero and five have the positive clocks in the table. In total, at that budget each root has 335 clock-zero cells, 14 positive-clock cells, and 380 out of 729 with no certificate through clock 12. No conclusion about later clocks or about larger odd excess follows. To move toward a pointwise proof one needs a witness for each remaining cell, not just more cells of positive density.

~~~sh
set -o pipefail
python3 scripts/sparse_dyadic_ternary_screen.py --max-excess 6 \
  | cmp - results/weight-twelve-shallow-ternary-excess6.json
~~~

## Seven excess odds separate two later ternary phases

Use the positive shortcut map $T(x)=x/2$ on evens and $T(x)=(3x+1)/2$ on odds. Keep the 33 original low-weight dyadic roots modulo $2^{12}$ and $n\ge F=2^{71}$, not just the dyadic roots still open in the deeper binary-weight calculation. Give the incoming path at most seven more odd inputs than the outgoing path. The largest strict comparison slope is still $243/256$: the new negative-exponent ratio is at most $2048/2187<243/256$. The preceding completeness and signed transport proof therefore holds without further change. The outgoing cap is 12 and the incoming cap at outgoing clock $a$ is $a+11$.

Relative to lifting the six-excess census, **1,004** of the $33\cdot2187=72,171$ cells acquire a certificate. Of these, 990 come from 30 new phases common to all 33 roots and 14 from the two later phases described below. There are 33,429 first certificates at clock zero and 2,126 first certificates at positive clocks. The remaining **36,616** cells are not certified by these caps. In particular, $n\equiv0\pmod{2187}$ remains open for each of the 33 roots in this screen. Neither absence at a fixed cap nor the fraction covered asserts anything about nonconvergence.

**Three early targets.** For each row put $m=(2048n-C)/2187$. All rows hold for every positive odd $n$ in their phase. In the table, $O$ and $E$ are odd and even input steps from $m$.

| $n\bmod2187$ | $C$ | Incoming word | Target |
| --- | ---: | --- | --- |
| 30 | 2391 | `OOEOOOOOEOEE` | $T(n)$ |
| 34 | 1835 | `OOOOOEOEOOEE` | $T(n)$ |
| 51 | 1659 | `OOOOEOEOOE` | $2n+1$ |
| 111 | 2067 | `OOOEOOOOEOEE` | $T(n)$ |
| 205 | 2123 | `OOOOOOEOEEE` | $n$ |
| 325 | 2939 | `OOOOEOEOEOE` | $n$ |
| 444 | 1707 | `OOOOOEOOEOEE` | $T(n)$ |
| 645 | 2199 | `OOEOOOEOOE` | $2n+1$ |
| 666 | 1467 | `OOOOEOOEOE` | $2n+1$ |
| 726 | 1875 | `OOOEOOEOOE` | $2n+1$ |
| 816 | 2487 | `OOEOOEOOOE` | $2n+1$ |
| 897 | 2163 | `OOOEOEOOOE` | $2n+1$ |
| 919 | 3479 | `OOEOOOEOEOE` | $n$ |
| 991 | 2219 | `OOOOOEOOEEE` | $n$ |
| 1000 | 3155 | `OOOEOOEOEOE` | $n$ |
| 1090 | 3767 | `OOEOOEOOEOE` | $n$ |
| 1171 | 3443 | `OOOEOEOOEOE` | $n$ |
| 1213 | 1979 | `OOOOEOOEOOEE` | $T(n)$ |
| 1260 | 2007 | `OOEOOOOEOE` | $2n+1$ |
| 1341 | 1683 | `OOOEOOOEOE` | $2n+1$ |
| 1623 | 1851 | `OOOOEOOOEOEE` | $T(n)$ |
| 1674 | 1323 | `OOOOOEOEOE` | $2n+1$ |
| 1807 | 2519 | `OOEOOOOEOOEE` | $T(n)$ |
| 1845 | 1611 | `OOOOOOEOEOEE` | $T(n)$ |
| 1888 | 2195 | `OOOEOOOEOOEE` | $T(n)$ |
| 2170 | 2363 | `OOOOEOOOEEE` | $n$ |

To verify a row, substitute the least positive odd representative $n_0$ and follow the displayed word from $m_0=(2048n_0-C)/2187$. It is integral, positive and less than $n_0$. Equivalently, on each displayed word update $(A,B,D)=(1,0,1)$ to $(3A,3B+D,2D)$ on $O$ and $(A,B,2D)$ on $E$: the final $(Am+B)/D$ is the target. Increasing $n_0$ by $4374s$ increases $m_0$ by $4096s$, divisible by $2^b$ for every listed word of length $b\le12$; the word stays legal and has the asserted affine endpoint. The $2n+1$ rows then use the preceding companion identity through the first $O^\ell EO$ block.

**Four phases use the companion one step later.** For $(n\bmod2187,C,W)$ equal to $(136,779,\texttt{OOOOOOOEOEE})$, $(717,939,\texttt{OOOOOEOOOEE})$, $(1896,1083,\texttt{OOOOEOOOOEE})$, or $(2118,843,\texttt{OOOOOOEOOEE})$, the same $m$ reaches $2T(n)+1=3n+2$ by $W$. The least positive odd representatives and their starts are $(2323,2175)$, $(717,671)$, $(4083,3823)$, $(4305,4031)$; the endpoint is verified by the same affine recurrence, and the same shift preserves all 11 letters. From that point the two arms merge at the end of $O^\ell EO$ on the original leg: the incoming word is $W O^\ell EE$, with $\ell+8$ odds versus $\ell+1$. A search that requires entry at $2n+1$ misses these four phases.

**Two phases depend on the deeper binary prefix.** At $n\equiv819\pmod{2187}$ with an outgoing prefix $OOE O^j EO$, $j\ge1$, take $C=-117$. The least positive odd $n_0$ in that ternary phase beginning with $OOEO$ is 18315, with $T^4(n_0)=30908$ and $m_0=17151$. The word $\texttt{OOOOOOOOEOEOEE}$ takes $m_0$ to 61817, exactly $2T^4(n_0)+1$. For every other positive $n$ satisfying the same phase and four-letter word, $n-n_0=16\cdot2187s$ and $m-m_0=2^{15}s$. Divisibility by $2^{14}$ keeps the incoming prefix legal; its target shifts by $2\cdot3^{10}s$, the same as $2T^4(n)+1$. Append $O^j EE$ to merge by outgoing clock $j+5$, at excess seven. There are eleven matching roots through clock 12: 27, 91, 603, 667, 1051, 1115, 1179, 1307, 2075, 2139, 3099.

At $n\equiv1092\pmod{2187}$ take $C=-885$. The remaining three cells use the following complete words.

| $n\bmod4096$ | Outgoing word | Incoming word |
| --- | --- | --- |
| 303 | $O^4(EO)^4$ | $\texttt{OOOOOOOOOOEOEEOOEOEEOEE}$ |
| 603 | $\texttt{OOEOOOEOOEO}$ | $\texttt{OOOOOOOOOOEOEOEOEEOOEE}$ |
| 1115 | $\texttt{OOEOOOEOOOEO}$ | $\texttt{OOOOOOOOOOEOEOEOEEOOOEE}$ |

For a representative $F+u+4096c$ with the specified phase, direct substitution in the affine recurrence above gives equal endpoints on both words; the count difference is seven and the incoming length is the outgoing length plus eleven. Shift $n$ by $4096\cdot2187s$ and $m$ by $2^{23}s$; this preserves both words and adds equal increments to their endpoints. This clause only claims certificates on the three listed binary roots at that ternary phase, not on the other 30. In all cases the positive smaller $m$ rules out a least nonconvergent $n$: if $T^d(m)=1$ then any common future of the two orbits also reaches 1, since $1,2$ is a cycle.

The independent exact-integer traversal gave the same first-clock counts and positive-clock profiles as the Python replay. Each searches the actual inverse edges and stops at the first qualifying witness or after the stated caps. The next gap within this route is a new witness for each still-open cell, or a separate pointwise argument; moving to a larger cap alone does not settle it.

~~~sh
set -o pipefail
python3 scripts/sparse_dyadic_ternary_screen.py --max-excess 6 \
  | cmp - results/weight-twelve-shallow-ternary-excess6.json
python3 scripts/sparse_dyadic_ternary_screen.py --max-excess 7 \
  | cmp - results/weight-twelve-shallow-ternary-excess7.json
~~~

## The zero ternary phase has no merger at any matched odd budget through clock twelve

**Claim.** Let $T$ be the positive shortcut map, halving even $x$ and sending odd $x$ to $(3x+1)/2$. For every integer $e\ge0$ and every positive $n$ in one of the 33 original shallow residues modulo $4096$ with $3^e\mid n$, no $0\le a\le12$ gives $T^a(n)<n$. Moreover there are no positive $m<n$ and $b\ge0$ with $T^b(m)=T^a(n)$, incoming odd count $r\le q+e$, and $\lambda=2^{b-a}3^{q-r}\le1$, where $q$ is the outgoing odd count. There is no size floor on $n$ or separate bound on $b$ in this claim. It does not say that an individual start with finite $v_3(n)$ has unbounded available precision.

**Projection.** Write the legal outgoing word as $(3^q n+B)/2^a$. Set its starting inverse label to $B/2^a$ in $\mathbb Z[1/2]$, the dyadic rationals. The two projected inverse edges are $y\mapsto2y$ and $y\mapsto(2y-1)/3$ when $2y\equiv1\bmod3$ in this ring. After $j$ inverse steps and $r_j$ odd inverse steps, the physical and projected labels differ by $2^{j-a}3^{q-r_j}n$. This is an induction on the two affine inverse maps. Whenever the physical word takes an odd inverse, $r_j\le r-1\le q+e-1$, so the difference is divisible by 3 in the dyadic ring. Therefore that inverse is also legal on the projection. At its end write $m=\lambda n+z$ with $z$ the projected seed. If $B_{\rm in}$ is the nonnegative affine numerator of the incoming word, then
\[
z=\frac{2^{b-a}B-B_{\rm in}}{3^r}\le \lambda B/3^q\le B/3^q.
\]
Thus a nonnegative integral projected seed for a qualifying merger must be very small when $B/3^q$ is small.

**A finite certificate with an unbounded incoming conclusion.** Before the first integer, write the reduced projected label as $c/2^k$, $k>0$, where $c$ is odd. Each inverse reduces $k$ by exactly one: use $c$ on E, or $(c-2^{k-1})/3$ on O when this numerator is divisible by 3. For $k=1$ the result is already integral. At every nonempty outgoing prefix, $B$ is odd because the first letter is O; the recurrence adds an even term or leaves $B$ alone thereafter. Thus this part uses at most $a$ inverse steps. Check all fractional stops and first-integer arrivals with the recurrence. Every checked label is nonnegative. An integral label can subsequently only have nonnegative integral inverse labels, with exact forward map $T$ extended at $0$ by $T(0)=0$.

Over all 429 outgoing prefixes, the largest $B/3^q$ is $12377/6561<2$. The only possible final integer seeds are therefore 0 and 1. Seed 0 reaches only 0, and each repeated visit multiplies the inverse slope by 2. Seed 1 first reaches 1 at clock zero and 2 at clock one; each subsequent visit to either state adds a cycle with inverse slope $4/3$. Therefore the check needs no incoming suffix beyond these first visits. The finite replay checks 29,512 projected nodes, 8,657 integer arrivals, and 21,942 candidate slopes. Exactly 429 checked slopes are 1; the smallest checked slope above 1 is $2187/2048$, and no checked slope is below 1. Slope 1 leaves $m=n+z\ge n$ by nonnegativity. The outgoing coefficient $3^q/2^a$ is at least 1 for each of the same prefixes, excluding direct drop since $B\ge0$. The inputs are the 33 roots in the existing seven-excess receipt; each representative $u$ fixes all outgoing parities through step 12. The replay stops at the first integer, replacing its entire inverse continuation by the two possible terminal integers and their first visits.

~~~sh
set -o pipefail
python3 scripts/zero_ternary_shallow.py | cmp - results/zero-ternary-shallow.json
~~~

**Boundary of the claim.** Clock 13 already permits a smaller merger on the dyadic lift $4187\bmod8192$ of root 91. At $n=4187$, the legal outgoing word $\texttt{OOEOOOEOOOOEE}$ reaches 10064, as does $\texttt{OOOEO}$ from $m=3975$. In general let $m=(243n+159)/256$. Increasing $n$ by $8192s$ increases $m$ by $7776s$, divisible by 32, and both displayed endpoints shift by $3^9s$. Therefore the merger holds on the entire progression, including its arbitrarily high zero-phase ternary refinements. It has $r=4<9=q$, so this is **not** a gain due to extra odd budget. It shows why the all-excess exclusion cannot simply be extended to clock 13 for all binary lifts. The next question is whether any still-open binary lift at later clocks admits a genuine extra-odd gain on the zero phase, or remains protected for a pointwise reason.

## Negative zero-phase projections through clock twenty-one are already covered

**Correction to the clock-17 lead.** The four-excess construction on $n\equiv79903\pmod {2^{17}}$, $81\mid n$, is valid, but does not certify a new cell. For the positive shortcut map $T$, the first three negative-projection classes have $T^{17}(n)=(3^{11}n+B)/2^{17}$ with the following values.

| $n\bmod 2^{17}$ | $B$ | $(B-65536)/3$ | Negative projected integer arrivals, counted by word |
| ---: | ---: | ---: | ---: |
| 65639 | 300547 | 78337 | 37 |
| 79903 | 281755 | 72073 | 4 |
| 104475 | 326791 | 87085 | 30 |

In each row $B\equiv1\bmod3$, so $T^{17}(n)\equiv2\bmod3$ regardless of the ternary phase of $n$. The odd predecessor
\[
m=\frac{2T^{17}(n)-1}{3}=\frac{59049n+(B-65536)/3}{65536}
\]
is a positive integer and $m<n$ on the whole positive class: the largest displayed offset is 87085, while $(65536-59049)n>87085$ even at the smallest positive representative of any row. This is one incoming odd against eleven outgoing. In contrast, on 79903 the reverse prefix $\texttt{OEOOEEOEOOEEOEOOE}$ sends the projected offset to $-1$ in 17 steps with nine odds. Six more odd inverses at the fixed point give slope $2^6/3^4$ and offset $-1$. For $n_0=8075295$, the smallest positive representative with $81\mid n$, that gives seed 6380479; its clock 23 and the original clock 17 both give 10913960. Increasing $n$ by $2^{17}\cdot81s$ increases this seed by $2^{23}s$, preserving both words and the meeting. The simpler one-step seed on $n_0$ is 7275973. It need not be the smallest seed: it dominates only as a certificate because it needs no ternary condition and uses fewer steps.

**Exact first-certificate scope.** Start with the 33 original depth-12 roots and floor $F=2^{71}$. At each clock $13\le a\le21$, split every retained class into its two binary lifts. Remove a class when the new prefix has outgoing coefficient below one, or when there is a slope-safe smaller merger with $r\le q$. For every $e\ge0$, on the remaining classes with $n\ge F$ and $3^e\mid n$, there is no smaller positive merger with $r\le q+e$ and comparison slope at most one through that clock. Thus raising the odd budget on the zero phase eliminates no additional class in this range. This is not an exclusion of arbitrary mergers without a slope restriction.

Here is the induction and completeness check. Through clock 12 the preceding theorem is the base. The binary lifts retain their parents' earlier words. At the current clock write the outgoing affine expression as $(3^q n+B)/2^a$. The contributions to $B/3^q$ are $2^j/3^{q_j+1}$ over odd inputs, so $B/3^q<2^a$. If $3^q<2^a$, then $(2^a-3^q)n\ge n>2^{2a}>B$ for $13\le a\le21$ in this case, proving strict descent. Otherwise perform the zero-offset projection above. Whenever $r\le q$, every projected inverse word lifts to the physical endpoint, for **every** $n$ in the binary class: at each odd inverse the original and projected labels differ by a multiple of 3 in the dyadic ring, including the final odd step. The physical inverse edges preserve positivity from a positive endpoint. For strict slope $\lambda<1$ and $r\le q$ its gap from one is at least $2^{-a}$, whereas $z\le B/3^q<2^a$. Hence $m=\lambda n+z<n$ because $n\ge F>2^{2a}$. The unit slope case is sufficient exactly when $z<0$.

For the converse on a retained class, check every inverse stop prior to the first integer (denominator clears in $a$ steps) and every first-integer arrival. If no arrival is negative, every continued integer inverse stays nonnegative, so a candidate final seed $z$ belongs to $\{0,\dots,\lfloor B/3^q\rfloor\}$. Replay these finitely many ordinary forward trajectories until the first repeated state to recover every possible integer continuation. On a positive cycle the forward coefficient is less than one, since the fixed state is positive and the cycle adds a positive offset; the inverse slope over a repeat is therefore greater than one. For the fixed state 0 the inverse slope is 2. In both cases a repeat cannot create a new smaller slope or lower the odd count. The replay terminates for the small seeds here: all earlier outgoing coefficients are at least one before a retained node, so $B/3^q\le q/3\le7$, and the trajectories of 0 through 7 are directly checked. A negative fractional node always has a negative integer descendant by taking only even inverses, so checking all first-integer arrivals suffices to establish nonnegativity of the entire fractional part. When a negative arrival exists but the finite part already gives an $r\le q$ certificate, no classification of its negative inverse tail is needed. If a negative arrival survived this check, or a strictly contracting candidate required extra odds, the script would record it and stop before the next layer rather than silently discard it.

| Clock | Direct drops | Already covered by $r\le q$ mergers | With negative arrivals (subset of the mergers) | Retained |
| ---: | ---: | ---: | ---: | ---: |
| 13 | 9 | 3 | 0 | 54 |
| 14 | 0 | 13 | 0 | 95 |
| 15 | 11 | 4 | 0 | 175 |
| 16 | 52 | 4 | 0 | 294 |
| 17 | 0 | 52 | 3 | 536 |
| 18 | 75 | 15 | 3 | 982 |
| 19 | 0 | 170 | 14 | 1794 |
| 20 | 142 | 100 | 14 | 3346 |
| 21 | 734 | 91 | 14 | 5867 |

The Python replay and an independent integer traversal agree on the layer totals. Every negative class is already covered without a ternary condition. The one-step rule suffices on the three clock-17 rows and eleven clock-19 rows; the other closed rows need the more general finite projection. None of the 5,867 retained classes has such a certificate on its zero phase through clock 21. To reopen this route, find a later surviving class with a genuine positive-excess witness, or one with negative projection not already dominated by a dyadic certificate. Nonzero ternary phases are not addressed by this obstruction.

~~~sh
set -o pipefail
python3 scripts/zero_ternary_frontier.py --depth 21 | cmp - results/zero-ternary-frontier21.json
~~~

## Recentered ternary projections expose 126 higher-excess certificates

Let $T$ be the positive shortcut map, with $T(x)=x/2$ on evens and $T(x)=(3x+1)/2$ on odds. Use the original 33 shallow binary roots $u\bmod4096$, the 81 **fixed integer centers** $0\le c\le80$, and $n\ge F=2^{71}$. For each pair $(u,c)$ and every $e\ge0$, restrict $n$ by $n\equiv u\bmod4096$ and $n\equiv c\bmod3^e$. The question is whether there is a smaller positive start $m<n$ meeting by outgoing clock $a\le12$, with inverse odd excess $r-q\le e$ and comparison slope $\lambda=2^{b-a}3^{q-r}\le1$ (incoming clock $b$, outgoing and incoming odd counts $q,r$). Each pair has either an exact least such $e$ or a proof that there is no such $e$. This is not a census of all $3^{35}$ ternary residues; the same small integer center is kept while the precision changes.

**Reduction to finitely many small seeds.** For an outgoing prefix $(3^q n+B)/2^a$, put $A=3^q$ and project its endpoint at the center $c$ to $(Ac+B)/2^a$. The difference between physical and projected labels after $j$ inverse steps is $2^{j-a}3^{q-r_j}(n-c)$. Thus every odd inverse agrees in legality as long as there is a ternary digit left to spend: just before a prescribed odd inverse, $r_j\le q+e-1$. The projected word lifts to a physical word by the same induction, and legal physical reverse branches of a positive endpoint stay positive. For the projected seed $z$, the incoming affine constant $B_{\rm in}\ge0$ gives
\[
m=\lambda(n-c)+z,\qquad
z=\lambda(c+B/A)-B_{\rm in}/3^r\le c+B/A.
\]
If $\lambda=1$, the seed is smaller exactly when $z<c$. If $\lambda<1$, use the latter bound on $z$ and the maximum $B/A=12377/6561<2$. At each first certificate in the table, $e\le35$ and the slope denominator divides $2^{12}3^{35}$. Hence $(1-\lambda)(n-c)\ge(F-80)/(2^{12}3^{35})>2$, so $m<n$ for every lift. For larger precision use the already certified word at the least precision. As before, the outgoing coefficient is at least one in these 33 roots through clock 12.

Reduce the dyadic denominator of the projected endpoint, then exhaust each reverse word until it first becomes integral. Record any fractional stopping point along the way. The denominator clears after at most $a$ steps, and not one of these 81-center checks reaches a negative first integer. No earlier negative fractional label can have occurred, because following only inverse doublings would preserve its negative sign. All inverse continuations after that cut are ordinary nonnegative integer paths in reverse. A final integer seed has $0\le z\le\lfloor c+B/A\rfloor\le81$, so replay it forward to the first repeat and match the first-integer arrival against the labels on that replay. Completing another positive cycle multiplies the inverse slope by more than one, by the positive fixed-state affine equation; repeating the loop at 0 multiplies it by 2. Such a repeat cannot improve the odd budget or recover a smaller comparison slope. Thus the finite checks exhaust the incoming paths with **no incoming clock cap**. The script aborts rather than claiming exhaustion if one of its small forwards has not repeated within 1,000 steps; no such abort occurs.

**Results.** Over the 2,673 center-root pairs there are 1,161 with no certificate at any matched precision; 31 centers are protected on every root. The other counts are:

| Least odd excess | Center-root pairs |
| ---: | ---: |
| 1 | 891 |
| 2 | 297 |
| 4 | 66 |
| 6 | 33 |
| 7 | 99 |
| 14 | 44 |
| 23 | 3 |
| 24 | 1 |
| 28 | 12 |
| 33 | 33 |
| 35 | 33 |

The 126 certificates requiring more than seven extra odds use just two projected seeds in a choice of minimum-excess witnesses. From seed 31 there are $(c,e,\#u)=(33,24,1),(36,14,11),(42,28,1),(46,35,33)$. From 47 there are $(55,14,33),(61,33,33),(63,28,11),(66,23,3)$. The counts concern the shrinking classes centered at these integers, not the entire corresponding classes modulo 81. An independent traversal agreed on the minimum-excess histograms for each center and on the absence of negative arrivals.

**Three written constructions.** At $c=55$, use $m=47+2^{22}(n-55)/3^{14}$. The word $\texttt{OOOOEOEOOEOOOEOOOOEOEE}$ takes 47 to 167 in 22 steps with 15 odds. On changing $n$ by $3^{14}s$, $m$ changes by $2^{22}s$, preserving the incoming word and adding $3^{15}s$ to the endpoint. Thus the word reaches $3n+2=2T(n)+1$ for every odd $n$ in the progression. Every one of the 33 binary roots begins $O^\ell EO$. Starting at $T(n)$, the companion identity persists through its $\ell-1$ remaining initial odds. At the first even state $2y$ with $y$ odd, the E,O path from $2y$ and the O,E,E path from $4y+1$ both reach $(3y+1)/2$. This supplies a merger at excess 14. Positivity and $m<n$ follow from $47<55$ and $2^{22}<3^{14}$.

At $c=46$, the first 55 steps of 31 reach 46 with 35 odds. At $c=61$, the first 52 steps of 47 reach 61 with 33 odds. For the corresponding tuple $(c,z,b,e)$, use $m=z+2^b(n-c)/3^e$; an increase of $3^e s$ in $n$ changes $m$ by $2^b s$, retaining the word and increasing its endpoint by exactly $3^e s$. In each tuple $z<c$ and $2^b<3^e$. These two are ancestors of $n$ itself, regardless of its binary root, whereas the 55 construction uses the initial odd-run shape. A smaller positive source rules out a least nonconvergent start, because every smaller positive start would reach the 1–2 shortcut cycle and any common future then reaches it too.

~~~sh
set -o pipefail
python3 scripts/shallow_nonzero_centers.py | cmp - results/shallow-nonzero-centers.json
~~~

The exact gap is a pointwise certificate for the protected pairs at some later outgoing clock, or a separate argument eliminating the starts in those pairs. The nonnegative finite-tail argument does not imply that an actual infinite orbit stays near any of these fixed centers.


### Three protected centers remain closed to this merger route through clock twenty-one

Use the shortcut map $T$ on positive integers and the 33 binary roots in the [shallow receipt](../results/weight-twelve-shallow-ternary-excess7.json). Let $F=2^{71}$. For each $c\in\{1,3,7\}$, each $e\ge0$, and each $n\ge F$ with $n\equiv c\pmod{3^e}$ in one of the roots, refine by the actual forward parity prefix. Remove binary classes with a direct drop or an ordinary dyadic certificate. On the remaining classes through clock 21, there is no matched projected merger with $r-q\le e$ and either slope $\lambda<1$ or unit slope with seed $z<c$. Here $q,r$ count outgoing and incoming odds, and $\lambda=2^{b-a}3^{q-r}$ for outgoing and incoming clocks $a,b$. This exclusion is for these projected certificates, not for all smaller sources at a particular physical height: an expanding affine comparison can be smaller on a bounded set of starts. The 5,867 depth-21 survivors are binary classes, not trajectories shown never to reach 1.

**Forward source bound.** On a binary prefix with no coefficient crossing up to clock $a$, let $q_j$ count the odd inputs before clock $j$. The affine recurrence, starting from $B_0=0$, leaves $B_j/3^{q_j}$ unchanged at an even step and adds $2^j/3^{q_j+1}$ at an odd step. Since $3^{q_j}\ge 2^j$ for every $j<a$, this proves $B_a/3^{q_a}\le q_a/3$. Thus at a nonnegative integer cut, a slope-safe terminal seed is in $[0,c+\lfloor q_a/3\rfloor]$. This bound applies at arbitrary lengths before the first coefficient crossing; the nonnegative-cut hypothesis still has to be checked. The actual replay uses the tighter $c+\lfloor B_a/3^{q_a}\rfloor$.

At each retained prefix project to $(3^q c+B_a)/2^a$ and exhaust the two inverse edges while the denominator remains nontrivial: doublings are unconditional, and inverse odds are allowed exactly when the numerator of $2y-1$ is divisible by 3. For a physical lift the difference after $j$ edges having $r_j$ odds is $2^{j-a}3^{q-r_j}(n-c)$, initially by substitution and then by multiplying by 2 or $2/3$. Before any odd inverse in a matched word this difference is divisible by 3 in the dyadic ring. This proves the equivalence of projected and physical legality for all $e$ meeting the budget. Inspect all fractional stops; at integer cuts match against the small forward source list through first repeat. No cut is negative. The argument above for nonnegative cycles excludes any gain from an additional cycle, so the check has no incoming clock cap.

The dependent Python replay starts from the 33 roots at depth 12, subdivides each surviving class in two per layer, and stops at outgoing clock 21. All direct drops are checked at $F$; the ordinary dyadic comparisons use the zero-center certificates with the same floor. It aborts if an unexpected zero-center survivor occurs or a small seed has not repeated in 1,000 steps. There is no abort. The counts of retained classes at clocks 13–21 are 54, 95, 175, 294, 536, 982, 1,794, 3,346 and 5,867. At each of these nine layers all three positive centers yield zero qualifying comparisons and zero negative cuts after dyadic pruning. An independent integer/BigInt traversal agreed on these counts. The preceding depth-12 calculation supplies clocks 0–12.

~~~sh
set -o pipefail
python3 scripts/protected_positive_centers.py | cmp - results/protected-positive-centers21.json
~~~

**The shared low-odd part needs no second search.** For any fixed retained prefix whose zero-center scan is complete, and any nonnegative integer center $c$, the projected word at $c$ with at most $q$ odd inverse edges is legal at zero as well. Before its $i$th odd inverse, $i\le q$, the difference is a dyadic multiple of $3^{q-i+1}c$; this gives identical legality, and induction preserves the order of the labels. A negative label at $c$ would therefore imply a negative zero label. A strict contraction at $c$ would also be a strict contraction at zero; if $\lambda=1$, the zero label is $z-c$, and so $z<c$ would also certify a smaller start at zero. None can occur when the zero scan has no negative cut and no ordinary certificate. Thus both genuine gains and new negative cuts have to pass the $(q+1)$st odd inverse. This can be used as a pruning rule independently of how large the matched excess budget is.

What would reopen this route is a later prefix and a matched source, or a sign-changing cut whose continuation reaches a smaller source; the present absence is not an induction on the clock. A separate pointwise route is to refine the surviving sparse binary-weight classes using the number of remaining high bits.


## Depth-94 refinement and the first four six-high classes at weight twelve

Let $T$ be the positive shortcut map: $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Use $F=2^{71}$. The five seven-high classes at depth 90 have exactly five low ones, so precisely seven more are needed at weight twelve. For each of these roots $u$ take all sixteen $y=u+i2^{90}$, $0\le i<16$. Check the least start $F+((y-F)\bmod 2^{94})$ in each class. The [backward transfer](#all-depth-90-five-high-classes-and-six-high-clocks-91-through-97) through depth 90 has $\rho=3^{41}/2^{65}$ and sufficient floor 2,633, below $F$. Thus the known absence of the specified certificates up to clock 90 holds for every representative, and the search needs to consider only new clocks 91 through 94.

The ungated integer Python and gated GMP classifications agree on all 80 lifts: 10 strict drops and four slope-safe mergers. The first clocks are 92 (eight), 93 (four), and 94 (two). The remaining 66 classes split into 4, 18, 24, 16 and 4 classes needing three through seven more ones, respectively. The 14 early certificates exclude their classes without a weight restriction.

**Lifting and the finite bit budget.** A witness at clock $a$ with $q$ outgoing odd steps changes its endpoint by $3^qs$ when the represented start increases by $2^as$ with $s\ge0$. This follows by induction, multiplying the difference by $3/2$ or $1/2$ according to the common input parity. For strict descent the forward offset is nonnegative, so $3^q<2^a$ and the lifted start still descends. For a smaller-source merger using $b$ incoming steps and $r\le q$ odds, the incoming seed increases by $2^b3^{q-r}s$. Its parity word is unchanged, and the new endpoint agrees. The recorded slope check $2^b3^{q-r}\le2^a$ preserves strict seed ordering and positivity. If the represented start is partial, consume the first remaining one in a checked child whenever it lies below $a$; otherwise lift the witness. Induction on the number of ones still to place proves the result when the clock bound is $H$ and the low $H$ bits contain at most twelve ones. Bits in positions $H$ or higher do not matter. At complete leaves the replay uses a literal strict drop. Starts below $F$ do not threaten the least-counterexample application by Barina's published bound. A strict drop or a meeting with a smaller positive seed contradicts minimality, because the smaller start reaches 1.

Both strict-descendant block widths give the same 22 short-tail certificates. The four three-high classes take 2,060 partial nodes and 39,566 literal completions, with maximum clock 544. The 18 four-high classes take 161,754 partial nodes and 3,147,514 literal completions, with maximum clock 674. There were no below-floor complete leaves. Independent scalar orbits attain those maxima from bits $0,1,3,4,39,90,91,92,93,117,163,301$ and $0,1,2,6,33,90,91,93,119,197,436,515$ respectively.

The first four six-high classes are selected by literal representative clocks 96, 99, 105 and 108. The two inner-merger block widths agree on 2,798,243 partial nodes, 54,487,050 literal completions, 1,076,550 internal merger cuts and zero below-floor complete leaves. Their certificate clock bounds are 400, 674, 726 and 731, respectively, each attained by the literal witness in the receipt and checked by scalar iteration. Both tail replays stop at the first valid certificate at a partial node, recurse on the required bit positions, and abort rather than asserting coverage if a needed clock exceeds 2,000.

This leaves 40 classes at depth 94 (24 five-high, 12 six-high and four seven-high), plus the five previously retained six-high classes at depth 90; shallower depths are unchanged. The next uncovered implication on this route is that each admissible remaining sparse tail in one of these classes has a later physical descent or a smaller-source meeting. The smallest remaining six-high representative clocks at depth 94 are 113 (two roots). Finite coverage of the stated low-weight classes does not settle any higher-weight or unconstrained orbit.

~~~sh
set -o pipefail
g++ -O3 -std=c++17 scripts/weight_refinement_exact.cc -lgmpxx -lgmp -o /tmp/weight-refinement94
python3 scripts/weight_twelve_refinement62_shards.py --depth 94 --skip-certified-parent \
  --worker /tmp/weight-refinement94 --cache "$(mktemp -d)" --jobs 4 \
  | cmp - results/weight-twelve-depth94-seven-high.json
# Compile the two strict-descendant and two inner-merger block widths as at depths 86 and 90.
for worker in /tmp/weight-sparse-prefix /tmp/weight-eleven-b16; do
  python3 scripts/weight_eleven_sparse_tail.py --all-low12 \
    --low12-mask results/weight-twelve-depth94-seven-high.json --first-high 94 --max-high 4 \
    --gmp "$worker" --jobs 3 | cmp - results/weight-twelve-depth94-seven-short-tails.json || exit 1
done
python3 scripts/weight_twelve_inner_clock_layer.py \
  --mask results/weight-twelve-depth94-seven-high.json --first-high 94 --high 6 \
  --clock 96 99 105 108 --worker /tmp/weight-inner-three --worker /tmp/weight-inner-three16 \
  --cache "$(mktemp -d)" --jobs 2 | cmp - results/weight-twelve-depth94-seven-six-clock96-108.json
~~~


### The two depth-94 six-high classes at clock 113

Use $T(x)=x/2$ on positive even $x$ and $T(x)=(3x+1)/2$ on positive odd $x$. Let $n\ge2^{71}$, and suppose its residue modulo $2^{94}$ is one of the following. For the given $H$, if the low $H$ bits of $n$ contain at most twelve ones, some $a\le H$ satisfies $T^a(n)<n$ or $T^a(n)=T^b(m)$ for a positive $m<n$ and a finite $b\ge0$. Both roots have six low ones and their literal first-drop clock is 113.

| Residue | $H$ | Partial nodes | Complete leaves | Merger cuts |
| --- | ---: | ---: | ---: | ---: |
| 1237940039285450643643301915 | 706 | 784655 | 14961325 | 301151 |
| 9903520314283042207782928455 | 753 | 2147131 | 45271605 | 831916 |

At a partial odd start $u$, a one-odd gate requires $x=T^a(u)\equiv2\pmod3$ and $x<(3u+1)/2$, with $a,q\ge1$ and $q$ the outgoing odd count. The predecessor $(2x-1)/3$ is positive, odd, and smaller than $u$. The scale condition is automatic for this gate: since $u$ and $x$ are integers and $u$ is odd, $x\le(3u-1)/2$, and the nonnegative forward offset gives $3^q/2^a\le x/u<3/2$. The inverse slope is therefore strictly below one. The two- and three-odd gates instead check the scale and smaller-seed inequality directly. For all these gates, increasing the start by $2^as$ transports the endpoint by $3^qs$ and the incoming seed by $2^b3^{q-r}s\le2^as$, preserving parity, positivity, and strict order, where $r\le q$ is the incoming odd count. A strict drop transports by the same affine prefix calculation because its slope is below one.

For a partial node with further bits to place, choose the next one below its certificate clock and recurse, or lift the certificate if no such one occurs. Complete leaves have literal first descent; if the truncated low word has fewer than twelve ones, the no-next-bit case applies as soon as its supply is exhausted. Induction on the number of bits left to place proves the quantified statement, since no clock exceeds the recorded $H$ on its tree. The 12- and 16-step block implementations give identical receipts and do not encounter below-floor complete leaves; either aborts at a required clock beyond 2,000. Scalar iteration separately verifies the maximum literal clocks from bits $0,1,3,4,46,90,99,115,145,236,350,469$ and $0,1,2,6,33,93,101,135,152,155,236,433$, respectively.

No least nonconvergent positive start can lie in either specified low-population class. The remaining depth-94 list has 38 entries: 24 five-high, ten six-high, and four seven-high, with five earlier six-high entries at depth 90. The next six-high representative clock is 116. This is a pointwise result within the stated bit bounds, not a bound on unconstrained stopping times.

~~~sh
set -o pipefail
# Compile the same two inner-merger block widths as in the preceding section.
python3 scripts/weight_twelve_inner_clock_layer.py \
  --mask results/weight-twelve-depth94-seven-high.json --first-high 94 --high 6 \
  --clock 113 --worker /tmp/weight-inner-three --worker /tmp/weight-inner-three16 \
  --cache "$(mktemp -d)" --jobs 2 | cmp - results/weight-twelve-depth94-seven-six-clock113.json
~~~


### Four more depth-94 six-high classes and a finite-tree criterion

Use the shortcut map $T$ on positive integers, halving evens and sending odd $x$ to $(3x+1)/2$. In each row, for **every** positive $n\ge 2^{71}$ in the stated residue modulo $2^{94}$ with at most twelve ones below bit $H$, there is an outgoing time $a\le H$ with $T^a(n)<n$ or $T^a(n)=T^b(m)$ for some $b\ge0$ and $0<m<n$. The literal clock is the first drop of the residue itself, not the clock bound for its lifts.

| Residue | Literal clock | $H$ |
| --- | ---: | ---: |
| 1237940039285380824654938139 | 116 | 807 |
| 2475880078570760558388183111 | 118 | 872 |
| 2475880078570830918542426139 | 121 | 688 |
| 1237940039285380309258862663 | 123 | 944 |

Both exact block widths agree on 22,955,764 partial nodes, 495,988,031 literal completions, and 8,913,404 merger cuts, with zero below-floor leaves. Scalar iteration confirms the representative clocks and the literal clock of each maximum witness. The replay only takes these four representative clocks from the pinned depth-94 mask; it lifts the recorded partial certificates by the preceding bit-budget induction and aborts at a required clock beyond 2,000. These four are excluded for a least nonconvergent start under their respective bit bounds, since all smaller positive starts would already reach 1. That leaves 34 depth-94 classes (24 five-high, six six-high, four seven-high) and five depth-90 classes in this branch. The next six-high clocks are 126, 127, 129, 153 and 180 (two representatives at 127).

~~~sh
set -o pipefail
# Build the two inner workers as in the preceding depth-94 section.
python3 scripts/weight_twelve_inner_clock_layer.py \
  --mask results/weight-twelve-depth94-seven-high.json --first-high 94 --high 6 \
  --clock 116 118 121 123 --worker /tmp/weight-inner-three --worker /tmp/weight-inner-three16 \
  --cache "$(mktemp -d)" --jobs 3 | cmp - results/weight-twelve-depth94-seven-six-clock116-123.json
~~~

**What would suffice for the entire sparse tree.** Fix $d\ge 1$, $1<u<2^d$ and $k\ge0$. Let $S$ consist of all $u+\sum_{p\in P}2^p$ with finite $P\subseteq\{d,d+1,\ldots\}$ and $|P|\le k$. Call a witness at $a$ admissible if it is a strict descent, or is a smaller-source meeting with outgoing odd count $q$, incoming length $b$ and odd count $r\le q$, and $2^b3^{q-r}\le 2^a$. Then the following are equivalent:

1. Each $v\in S$ has an admissible witness at some finite time (which may depend on $v$).
2. There is an $H\ge d$ such that **every** positive integer congruent to $u$ modulo $2^d$ with at most $k$ ones in positions $d,\ldots,H-1$ has an admissible witness by $H$.

For (1) implies (2), at a partial seed $v$ whose next allowed bit starts at index $\ell$, choose an admissible witness at $a$. Any completion with no next one below $a$ is $v+2^as$ for $s\ge0$. The common outgoing parity word sends the lift to the old target plus $3^qs$; a strict descent remains strict by its slope below one, and a meeting stays smaller by increasing its incoming seed by $2^b3^{q-r}s\le2^as$. Otherwise the first new one is at one of the finitely many indices $\ell\le p<a$. Recurse at $v+2^p$ with next allowed index $p+1$ and one fewer available bit. At zero remaining bits there are no children. All partial seeds belong to $S$, so every requested witness exists by (1). Induction on the number of remaining bits gives a finite tree. Take $H$ to be the maximum of $d$ and its witness clocks. Follow the low $H$ bits of any integer in (2); every followed child consumes one of the at most $k$ ones, and every witness lifts when the next one is past its clock. This gives (2). The reverse implication is immediate from the global bit bound in $S$. The same proof gives the equivalence with strict descent alone if admissible is replaced by strict descent in both clauses.

The argument requires a witness at each partial seed, not a density result on the set of all integers. A matched ternary merger alone is not a substitute: $3$ is a smaller predecessor of $5$, but this single inverse-odd word at clock zero fails for the arbitrarily close dyadic lifts $5+2^Hs$ with $3\nmid s$. This is a counterexample to transport of that word, not to coverage by other words. A finite clock cap neither proves that an unclosed seed lacks every witness nor establishes (1) for the remaining roots. The next pointwise step is to find an admissible certificate for each still-uncovered sparse completion, or a separate descent argument that covers them.


### Three late six-high classes and the sharp finite-tree clock

Use the positive shortcut map $T(x)=x/2$ for even $x$, and $T(x)=(3x+1)/2$ for odd $x$. For each of the three residues in the table, every $n\ge2^{71}$ in that class modulo $2^{94}$ with at most twelve ones below bit $H$ has a strict drop or a meeting with a smaller positive source by outgoing clock $H$. Each residue has six low ones. The representative clock is its literal first drop, not a bound for the entire class.

| Residue | Representative clock | $H$ |
| --- | ---: | ---: |
| 2475880078570760584157986887 | 127 | 753 |
| 4951760157141521108186431559 | 129 | 928 |
| 2475880078570761099554062363 | 153 | 1002 |

Both inner-merger block widths agree on 25,005,221 partial nodes, 549,681,782 literal completions, 9,715,381 merger cuts, and no below-floor leaves. The preceding sparse-tree induction applies: a next one below a certificate clock selects a checked child; otherwise a shift by a nonnegative multiple of $2^a$ lifts the certificate at clock $a$. The incoming seed moves by no more than the start. The replay selects only the three named roots from the pinned mask, and both widths abort if a required clock exceeds 2,000. This is one of the two clock-127 roots. The depth-94 branch now has 31 outstanding classes: 24 five-high, three six-high and four seven-high, with five earlier six-high classes at depth 90. For the three six-high roots still open here, the representative clocks are 126, 127 and 180.

~~~sh
set -o pipefail
# Use the same two inner-merger executables as in the preceding section.
python3 scripts/weight_twelve_inner_clock_layer.py \
  --mask results/weight-twelve-depth94-seven-high.json --first-high 94 --high 6 \
  --clock 127 129 153 \
  --root 2475880078570760584157986887 4951760157141521108186431559 2475880078570761099554062363 \
  --worker /tmp/weight-inner-three --worker /tmp/weight-inner-three16 \
  --cache "$(mktemp -d)" --jobs 2 | cmp - results/weight-twelve-depth94-seven-six-selected127-153.json
~~~

**Optimal clock for the full admissible rule.** In the preceding finite-tree criterion, let $\tau(v)$ be the earliest admissible outgoing clock at $v\in S$, and use the value $\infty$ if no witness exists. At each fixed $a$ the full admissible search is finite: $r\le q$ and $2^b3^{q-r}\le2^a$ imply $b\le a$, so one can search the binary inverse tree up to length $a$ at $T^a(v)$. Assume every $\tau(v)$ is finite. Run the proof's tree with the earliest clock at every partial and complete node, and let $M$ be the maximum clock visited. The tree is finite by induction on the remaining bit budget. For any $v\in S$, tracing its actual bits gives a visited node whose certificate lifts to $v$, so $\tau(v)\le M$. Conversely every visited node belongs to $S$, and one of them has clock $M$. Thus $M=\max_{v\in S}\tau(v)$, and the least uniform horizon with the low-bit condition is $\max(d,M)$: sufficiency is the tree transport, and necessity follows because it must cover every $v\in S$. This does not assert that the full rule's search terminates on any particular open root.

**Why a literal witness does not certify optimality of a mixed replay.** The two-width replay uses literal descent at full leaves. Let $w$ have its ones at bits $0,1,3,4,39,91,143,161,344,468,712,844$, the clock-1002 witness in the last row. Scalar iteration gives first drop at 1002, but $x=T^{892}(w)$ already satisfies $x\equiv2\pmod3$ and $x<(3w+1)/2$. Thus $m=(2x-1)/3$ is a smaller positive odd predecessor with $T(m)=x$. The outgoing word has 563 odds, and the strict one-odd gate proves its slope is below one. In particular $\tau(w)\le892$ even though the recorded literal clock is 1002. This refutes the inference from a maximum literal leaf to a sharp mixed-certificate bound; it does not determine the sharp bound for the whole row. To compute that bound one would need earliest certificates also at full leaves, or a matching lower-bound witness that rules out all earlier admissible incoming words.

~~~sh
python3 - <<'PY'
w = sum(1 << p for p in (0,1,3,4,39,91,143,161,344,468,712,844))
x, q = w, 0
for a in range(1, 1003):
    q += x & 1
    x = (3*x+1)//2 if x&1 else x//2
    if a == 892:
        assert q == 563 and x%3 == 2 and x < (3*w+1)//2
        m = (2*x-1)//3
        assert 0 < m < w and m&1 and (3*m+1)//2 == x
    if x < w:
        assert a == 1002
        break
else:
    raise RuntimeError("no claimed first drop")
PY
~~~


### Depth-94 six-high classes at clocks 126 and 127

Let $T$ act on positive integers by $T(x)=x/2$ on evens and $T(x)=(3x+1)/2$ on odds. For each row, every $n\ge2^{71}$ in the indicated residue class modulo $2^{94}$ with at most twelve ones in bit positions $0,\ldots,H-1$ has $T^a(n)<n$ or $T^a(n)=T^b(m)$ for some $0<m<n$, $b\ge0$, and $a\le H$.

| Residue | Literal representative clock | $H$ |
| --- | ---: | ---: |
| 9903520314283042748948807707 | 126 | 804 |
| 4951760157141521649352310811 | 127 | 885 |

The two block widths agree on 18,491,406 partial nodes, 400,867,569 literal completions and 7,177,865 merger cuts, with no below-floor leaves. The replay aborts if any required clock exceeds 2,000. Scalar iteration confirms both representative clocks and both maximum literal witnesses, with bit positions $0,1,3,4,39,93,108,111,177,217,309,592$ and $0,1,3,4,39,92,102,134,171,352,442,500$, respectively. These are upper bounds, not claimed optimal: the first maximum witness already satisfies the one-odd smaller-source gate at 803.

For a visited seed $v$ with certificate clock $a$, if the next bit occurs before $a$, take that checked child and reduce the remaining bit budget by one. Otherwise $n=v+2^as$ with $s\ge0$. Repeated application of the same parity branches sends its endpoint up by $3^qs$, where $q$ counts odd branches. A drop lifts because its slope is below one. A merger lifts by increasing its smaller source by $2^b3^{q-r}s\le2^as$, where $r\le q$ counts incoming odds; the incoming word is unchanged and the source remains strictly smaller. Induction on the remaining bit budget proves the low-bit claim, including starts with bits above $H$. Both types of witness exclude a least counterexample, since its smaller positive values already reach 1.

This leaves 29 depth-94 classes in this branch: 24 five-high, one six-high (literal clock 180) and four seven-high. The five earlier six-high classes at depth 90 are unaffected. Neither the replay nor its lift proves the existence of a finite first descent for arbitrary positive starts.

~~~sh
set -o pipefail
# Build both inner-merger block widths as in the preceding section.
python3 scripts/weight_twelve_inner_clock_layer.py \
  --mask results/weight-twelve-depth94-seven-high.json --first-high 94 --high 6 \
  --clock 126 127 --root 9903520314283042748948807707 4951760157141521649352310811 \
  --worker /tmp/weight-inner-three --worker /tmp/weight-inner-three16 \
  --cache "$(mktemp -d)" --jobs 2 | cmp - results/weight-twelve-depth94-seven-six-126-127.json
~~~
