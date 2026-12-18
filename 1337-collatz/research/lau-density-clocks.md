# Step clocks in Lau's explicit positive-density theorem

This note sharpens the two step clocks of Kenny Lau's Theorem 1.3 (*Explicit positive lower density for the Collatz Conjecture*, [`hexagon:2610.00249v2`](https://hexagonmath.org/2610.00249v2), formalized in [`AxiomMath/CollatzPositiveDensity`](https://github.com/AxiomMath/CollatzPositiveDensity) at `c2e1f71`). It uses the map conventions and the baseline statement of [the constants note](lau-density-constants.md).

**Status (2026-12-08).** Every result below is a written proof with the exact certificate [`scripts/explicit_density_clocks.py`](../scripts/explicit_density_clocks.py) (58 checks). An independent second audit re-derived every step and recomputed the constants with different logarithm enclosures. It also simulated the Collatz and Syracuse maps on 480 trajectories to confirm the step counting, and found no gap. The statement in §7 is a heuristic argument, not a theorem. The Collatz conjecture remains open.

Two things are already in the [constants note](lau-density-constants.md) (§3), found first by the Gemini track and confirmed here: the $\sqrt{\delta\log\delta}$ terminal mask, and the sublinear clocks with constants $257$ and $663$. This note adds:
- an exact identity for both step counts;
- linear clocks within $2^{180}3^{-d_0}$ of the heuristic floors, at Lau's $D_A$ and density;
- the exact floor clocks for every $N$ up to $t\exp(9^{d_0}/(2^{14}d_0))$;
- the floor clocks for every $N$ at a density smaller by a sub-polynomial factor;
- an explicit $D_A(c)$ for every rate above the floor;
- the clocks $3.4865$ and $10.4552$ with no change to Lau's construction.

## Summary

All statements are for every $t \ge 1$ with $3 \nmid t$ and every $N$, with Lau's $D_A = 2^{2^{2^{163}}}$ and Lau's density $c(t) = t^{-25/11}D_A^{-1}$ unless a row says otherwise. Here $u = \log(n/t)$ for a counted start $n$.

| Ordinary clock | Accelerated clock | Range of $N$ | Construction change |
| --- | --- | --- | --- |
| $\lfloor 3u/\log(4/3) + 663\sqrt{u\log u}\rfloor$ | $\lfloor u/\log(4/3) + 257\sqrt{u\log u}\rfloor$ | all | mask |
| $\lfloor (3/\log(4/3) + 2^{180}3^{-d_0})\,u\rfloor$ | $\lfloor (1/\log(4/3) + 2^{180}3^{-d_0})\,u\rfloor$ | all | mask and seed window |
| $\lfloor 3u/\log(4/3)\rfloor$ | $\lfloor u/\log(4/3)\rfloor$ | $N \le t\exp(9^{d_0}/(2^{14}d_0))$ | mask and seed window |
| $\lfloor 3u/\log(4/3)\rfloor$ | $\lfloor u/\log(4/3)\rfloor$ | all; count $\lfloor N t^{-25/11}D_A^{-1}2^{-10}e^{-169\sqrt{L\log L}}\rfloor$ with $L = \log(N/t)$ | mask and a seed window growing with $N$ |
| $\lfloor c_o u\rfloor$, any $c_o > 3/\log(4/3)$ | $\lfloor c_s u\rfloor$, any $c_s > 1/\log(4/3)$ | all, with $D_A(c)$ explicit (Corollary E) | mask |
| $\lfloor 10.4552\,u\rfloor$ | $\lfloor 3.4865\,u\rfloor$ | all | none |

Here $d_0 = 5\cdot 2^{160}$ is Lau's period from (6.6). The floors $3/\log(4/3) \approx 10.4281783$ and $1/\log(4/3) \approx 3.4760595$ are the heuristic rates. Lau has $10.46$ and $3.4881$.

## Notation and the two changes

Fix a counted source $s \in \mathrm{Src}_{j,X}(t_1)$ with $j \ge J_c = 23000$ (Lau §6–§8). It is reached backwards from the seed $t_1$ by a word $wv$. Put:
- $L = |wv|$ and $D = \deg(wv)$, so $\Delta = 2L - D$;
- $x_0 = t_1, x_1, \dots, x_L = s$ for the odd values along the word, with $3x_k + 1 = 2^{a_k}x_{k-1}$;
- $E = \sum_{k=1}^{L}\log(1 + 1/(3x_k))$ and $E_s = \log(1 + 1/(3t_1))$;
- $a$ for the seed exponent: $3t_1 + 1 = 2^a t$ (Lau Prop 7.3);
- $\delta_\Sigma = \sum_{i \le j}\delta_i$ and $\ell^c_\Sigma = \sum_{i<j}\ell^c_{\delta_i}$, as in Lau §8;
- $S_j = \sqrt{\delta_j\lceil\log_2\delta_j\rceil}$.

**Change 1 (mask).** In (5.9), replace the terminal mask $2|v| \le H_{\delta_j,u_w}(|v|) + \lfloor\delta_j/8\rfloor$ by $2|v| \le H_{\delta_j,u_w}(|v|) + M(\delta_j)$, where $M(\delta) = \lceil\sqrt{27\delta\lceil\log_2\delta\rceil}\rceil$.

**Change 2 (seed window).** In Prop 7.3, apply Lemma 7.2 on the index windows $[3^{d_0}, 2\cdot 3^{d_0})$ and $[2\cdot 3^{d_0}, 3\cdot 3^{d_0})$ instead of $[0, 3^{d_0})$ and $[3^{d_0}, 2\cdot 3^{d_0})$. The two candidates then have $2\cdot 3^{d_0} + 66178 \le a \le 66177 + 6\cdot 3^{d_0}$, hence $t_1 < 2^{7\cdot 3^{d_0}}t$. Corollary F uses windows starting at an index $I(N)$ instead.

Nothing else in Lau's construction changes.

## 1. Exact step identity

Lau's proof of Prop 8.4 counts the steps from $s$ to the target as follows (Lean: `OrdinaryTime/Time.lean`; `Challenge/Basic.lean` for the statement):
- $N_{\mathrm{acc}} = L + 1$ accelerated steps reach $t_{\mathrm{odd}}$, since $S(t_1) = t_{\mathrm{odd}}$;
- $N_{\mathrm{ord}} = L + D + 1 + a$ ordinary steps reach $t$, since $3t_1 + 1 = 2^a t$ and $a$ halvings land on $t$ even when $t$ is even.

**Proposition 1.** With $u = \log(s/t)$,
$$N_{\mathrm{acc}}\log\tfrac43 = u + (\Delta + 2 - a)\log 2 + E + E_s,$$
$$N_{\mathrm{ord}}\log\tfrac43 = 3u + (\Delta + 2 - a)\log 6 + 3(E + E_s).$$

*Proof.* Taking logarithms in $3x_k + 1 = 2^{a_k}x_{k-1}$ and summing gives $D\log 2 = \log s - \log t_1 + L\log 3 + E$. The seed gives $a\log 2 = \log t_1 - \log t + \log 3 + E_s$. Adding, $u = (D + a)\log 2 - (L + 1)\log 3 - E - E_s$. Substitute into $N_{\mathrm{acc}}\log(4/3) = 2(L+1)\log 2 - (L+1)\log 3$, and for the ordinary count use $\log 6 + \log(4/3) = 3\log 2$. $\square$

Equivalently, with $P = \prod_{k=1}^{L}(1 + 1/(3x_k))\cdot(1 + 1/(3t_1)) = 2^{D+a}t/(3^{L+1}s) > 1$,
$$(4/3)^{N_{\mathrm{acc}}} = (s/t)\,2^{\Delta+2-a}P \quad\text{and}\quad (4/3)^{N_{\mathrm{ord}}} = (s/t)^3\,6^{\Delta+2-a}P^3.$$

So the excess over the floor is exactly linear in $\Delta - (a - 2)$. The seed's $a$ halvings are a buffer, not a cost. Lau's proof of Lemma 8.2(1) shows every $x_k$ in block $i$ is at least $2^{12\delta_i/5}$, so $0 < E < 2^{-39690}$ and $E_s < 2^{-66177}$. Hence:

**Corollary 1.** If $\Delta \le a - 3$, then $N_{\mathrm{acc}} \le \lfloor u/\log(4/3)\rfloor$ and $N_{\mathrm{ord}} \le \lfloor 3u/\log(4/3)\rfloor$.

## 2. Deviation bound

**Lemma 2.** $\Delta \le (2 - \log_2 3)\,\ell^c_\Sigma + M(\delta_j)$.

*Proof.* The first-crossing line of Lau §5.1 is $H_{\delta,r_\delta}(d) = 2\delta + B_0((d-\delta)_+) - B_0((\delta-d)_+)$, with $B_0(m) = \lceil m\log_2 3\rceil$. Bound each block:
- **Block $i < j$ with $d = |v_i| \ge \delta_i$.** $B_0(m) \ge m\log_2 3$ gives $2d - \deg(v_i) \le (2 - \log_2 3)(d - \delta_i)$, and the length restriction caps $d - \delta_i$ at $\ell^c_{\delta_i}$. No $-1$ is lost here.
- **Block $i < j$ with $d < \delta_i$.** $B_0(m) \le 2m$ because $3^m < 4^m$, so $H \ge 2d$ and $2d - \deg(v_i) \le 0$.
- **Terminal block.** The first crossing gives $\deg(v) \ge H_{\delta_j,u_w}(|v|)$, and the new mask gives $2|v| \le H + M(\delta_j)$. $\square$

## 3. The mask change

**Lemma 3 (lower-tail maximal inequality).** For a uniformly random letter sequence with partial degrees $\deg_i$, and every $x > 0$,
$$\Pr\bigl(\min_{i \le d}(\deg_i - 2i) \le -x\bigr) \le e^{-x^2/(4d)}.$$

*Proof.* Take $y = e^{-\sigma} < 1$. Then $\mathbb E\,y^{a-2} = 1/(y(2-y)) \ge 1$, so $y^{\deg_i - 2i}$ is a nonnegative submartingale. Doob's inequality gives the bound $\exp(-\sigma x + d\log M_{\mathrm{geo}}(-\sigma))$. Lau's proof of Lemma 4.2 shows the second derivative of $\log M_{\mathrm{geo}}$ is $2e^{\tau}/(2 - e^{\tau})^2 \le 2$ for $\tau \le 0$, so $\log M_{\mathrm{geo}}(-\sigma) \le \sigma^2$. Take $\sigma = x/(2d)$. $\square$

**Lemma 4 (mask failure).** For integers $\delta \ge 256$, $R \ge 0$ and $u$, the words $w \in \mathrm{FC}_u(\delta, R)$ with $2|w| > H_{\delta,u}(|w|) + M(\delta)$ have total mass less than $\delta^{-6}$.

*Proof.* The failing set is prefix-disjoint (Lemma 15.2). Let a failing word have length $d > d^{\mathrm{lo}}_\delta$.
1. Its $(d-1)$-prefix lies strictly below the nondecreasing line, so $\deg_{d-1} \le H(d) - 1$.
2. Failure means $H(d) \le 2d - M - 1$, so $\deg_{d-1} - 2(d-1) \le -M$.
3. With $D = d^{\mathrm{hi}}_\delta - 1 < 8\delta/5$, Lemma 3 bounds the mass by $\exp(-M^2/(4D)) < \exp(-(135/32)\lceil\log_2\delta\rceil) \le \delta^{-135/(32\log 2)}$.
4. The exponent $135/(32\log 2) > 6$. $\square$

**What else is affected.**
- **Prop 6.11.** The terminal correction $\tilde D^{\mathrm{term}}_u$ has mean equal to the failure mass, now below $\delta_j^{-6}$ instead of $2^{113}\delta_j^{-6}$. So $T_j$, (6.9) and (6.10) hold as written. The mask-free part of Lemma 15.7 is unchanged.
- **Census.** The map $v \mapsto v'$ before (6.12) keeps $|v|$, $\delta_j$ and $u_w$, so it preserves the new mask. (6.12), (6.13), (5.10) and Prop 7.1 are unchanged.
- **Elsewhere.** Lemma 6.10, Prop 6.9, Lemma 6.8 and Section 16 do not use the mask. In the Lean formalization the mask predicate `LengthOk` is used only by the terminal mass bounds, the census unfolding, which preserves length, and Lemma 8.2(3).

## 4. Size bounds

- **Scale sums (Lemma 8.1 sharpened).** $\delta_i \le 100(\delta_{i+1} - \delta_i) \le \delta_i + 99$ gives $101\delta_j - 100\delta_0 - 99j \le \delta_\Sigma \le 101\delta_j - 100\delta_0$.
- **Large scales.** $\delta_j \ge \delta_{23000} > 2^{344}$ for $j \ge J_c$.
- **Width sum.** $\ell^c_{\delta_i} < \sqrt{32\delta_i\lceil\log_2\delta_i\rceil} + 1$. With $\delta_i \le g^{-(j-i)}\delta_j$ (Lemma 15.1(1)) and $1/(\sqrt g - 1) < 401/2$, this gives $\ell^c_\Sigma < (401/2)\sqrt{32}\,S_j + j$. At $j = 23000$ the actual value is $0.995$ of this bound.
- **Lower bound on $u$ (Lemma 8.3 sharpened).** Apply (5.4) blockwise and drop $\log(t_1/t) \ge 0$. With $r_\delta \le 23\delta/100$ (Lemma 5.1), $u \ge \rho\,\delta_j$ with $\rho > 28.896$.

## 5. Master inequality

**Theorem 5.** Under Change 1, for every counted source $s$ and every admissible seed,
$$N_{\mathrm{acc}} < \frac{u}{\log(4/3)} + 257\sqrt{u\log u} - \frac{\log 2}{\log(4/3)}(a - 3),$$
$$N_{\mathrm{ord}} < \frac{3u}{\log(4/3)} + 663\sqrt{u\log u} - \frac{\log 6}{\log(4/3)}(a - 3).$$

*Proof.*
1. Proposition 1 with Lemma 2 gives $N_{\mathrm{acc}}\log(4/3) < u + (\Delta^* - (a - 3))\log 2$, where $\Delta^* = (2 - \log_2 3)\ell^c_\Sigma + M(\delta_j)$. Similarly for $N_{\mathrm{ord}}$ with $\log 6$.
2. Note $(2 - \log_2 3)\log 2/\log(4/3) = 1$ and $(2 - \log_2 3)\log 6/\log(4/3) = 1 + \log_2 3$.
3. With $M < \sqrt{27}\,S_j + 1$, $j/S_j < 2^{-161}$ and $1/S_j < 2^{-176}$, both $\Delta^*$-terms are at most a constant times $S_j$.
4. Since $\delta_j \le u/\rho$ and $\lceil\log_2\delta_j\rceil < \log u/\log 2$, we get $S_j < \sqrt{u\log u}/\sqrt{\rho\log 2}$.
5. Exact interval arithmetic gives constants $C_s < 256.2253$ and $C_o < 662.3327$. $\square$

## 6. Corollaries

As in Prop 7.4, counted starts lie in $[X/32, X)$ with $X \ge D_A t$, so $u \ge (2^{2^{163}} - 5)\log 2$.

**A (sublinear clocks, Change 1).** Theorem 5 with $a \ge 66178$.

**B (linear clocks at the floor plus $2^{-2^{161}}$, Change 1).** For $u > 2^{2^{163}-1}$, $663\sqrt{\log u/u} < 2^{-2^{161}}$. In particular the decimals $10.4281785$ and $3.4760595$ hold.

**C (linear clocks at the floor plus $2^{180}3^{-d_0}$, Changes 1 and 2).**
1. With $a \ge 2\cdot 3^{d_0}$, the seed terms in Theorem 5 exceed $4\cdot 3^{d_0}$ and $12\cdot 3^{d_0}$.
2. Put $u_1 = 9^{d_0}/(2^{14}d_0)$. For $u \le u_1$, $u\log u \le 9^{d_0}\log 9/2^{14}$. Since $257^2\log 9 \le 16\cdot 2^{14}$ and $663^2\log 9 \le 144\cdot 2^{14}$, both excesses are at most $0$.
3. For $u \ge u_1$, $663\sqrt{\log u/u} < 2^{180}3^{-d_0}$, because $663\cdot 2^7\cdot 5\sqrt{\log 9} < 2^{20}$.
4. **Seed budget.** Change 2 keeps every requirement of Props 7.3 and 7.4:
   - the seed is odd, and Lemma 3.2(1) makes at most one of the two candidates $S$-periodic;
   - $Z_{j_0}(t_1) = Z_{j_0}(y_0)$ by Lemma 6.4, and $t_1 > 2^{66176}t$;
   - $X/32 \ge 2^{2^{352}}t_1$, since $5 + 2^{352} + 7\cdot 3^{d_0} < 16\cdot 3^{d_0} < \log_2 D_A$ (7.2);
   - the density cost satisfies $212 + (175/11)3^{d_0} < 16\cdot 3^{d_0}$.

**D (exact floor in a huge range, Changes 1 and 2).** By step 2 of C, the floor clocks hold for every $N$ with $\log(N/t) \le u_1$. This range is far beyond $D_A t$, since $\log_2 u_1 > 9\cdot 2^{160} - 177 > 2^{163} + 1$.

**E (any rate above the floor, Change 1).** Let $\varepsilon_o = c_o - 3/\log(4/3) > 0$ and $\varepsilon_s = c_s - 1/\log(4/3) > 0$. Put $A = \max(2, (663/\varepsilon_o)^2, (257/\varepsilon_s)^2)$ and $D_A(c) = \max(D_A, 32\exp(2A\log 2A))$.
- For $u \ge 2A\log 2A$, $\log u/u < 1/A$, so $663\sqrt{u\log u} \le \varepsilon_o u$; likewise for the accelerated clock.
- For $N \ge D_A(c)t$, Prop 7.4 gives at least $N/(t^{25/11}D_A) \ge N/(t^{25/11}D_A(c))$ counted starts. Below $D_A(c)t$ the count is $0$.
- With Change 2, $D_A(c) = D_A$ already for $\varepsilon \ge 2^{180}3^{-d_0}$.

**F (exact floor for all $N$, Change 1 and a growing seed window).** Take $N \ge D_A t$ and $L = \log(N/t)$.
1. Choose the seed by Lemma 7.2 on the windows starting at $I = \lceil A(N)/2\rceil$ and $I + 3^{d_0}$, where $A(N) = \lceil 107\sqrt{L\log L}\rceil + 3$. Then $A(N) \le a < A(N) + 5\cdot 3^{d_0}$.
2. For $n < N$, $u < L$. Since $257 < 107\log 2/\log(4/3)$ and $663 < 107\log 6/\log(4/3)$, Theorem 5 makes both excesses negative.
3. Prop 7.1 still applies at $X/32$: $\log_2(N/t) - 107\sqrt{L\log L} - 9 - 5\cdot 3^{d_0} > 2^{352}$.
4. The count exceeds $2^{-212}t_1^{-25/11}N \ge N t^{-25/11}D_A^{-1}2^{-10}e^{-169\sqrt{L\log L}}$, using $(25/11)\cdot 107\log 2 < 169$.

For $N < D_A t$ the stated count is $0$.

**G (no change to the construction).** Keep $\lfloor\delta_j/8\rfloor$ and apply only Proposition 1 and Lemma 2 in place of Lau's Lemma 8.2: there is no $-j$ loss, and $E$ replaces $c_{\mathrm{step}}$. The excess per unit $u$ is at most $(\log 2/\log(4/3))/(8\rho)$ plus terms below $2^{-160}$. This gives $c_s < 3.4864822$ and $c_o < 10.4551207$.

## 7. Why this method does not give the floor at fixed density for all $N$ (heuristic)

This section is an argument, not a proof.
- By Corollary 1, a counted start meets the floor exactly when $\Delta \le a - 3$.
- Lau's argument certifies the step bound for every word of $L_j(t_1) \times \mathrm{FC}^{\mathrm{term}}$. The only control of sums over subsets of $L_j$ is the histogram estimate (5.8). Its proof (Lemma 16.3) gives every (length, degree) class the same bound $(97/128)3^{-q}$, however unlikely the class.
- Discarding words with large $\Delta$ would therefore cost a constant fraction of the propagation budget. The guaranteed excess stays of order $\sqrt{u\log u} - (a - 2)$.
- The seed buffer is limited by the density: keeping density $t^{-25/11}D_A^{-1}$ forces $a \le (11/25)(\log_2 D_A - 212) + O(1)$. A fixed $D_A$ therefore gives the floor only up to $u \approx (\log D_A)^2/\log\log D_A$ (Corollary D). A seed growing with $N$ gives the floor at density $e^{-O(\sqrt{L\log L})}$ (Corollary F).
- Heuristically about half of the counted mass has $\Delta \le 0$. Reaching it would need a joint residue–degree propagation that tracks $Z_j(t;\Delta_w \le x)$.

## Replay and credit

```
python3 scripts/explicit_density_clocks.py | cmp - results/explicit-density-clocks.json
```

The script uses only integers and `fractions.Fraction`; logarithms are atanh-series enclosures with a geometric tail bound (Lau Lemma A.1(2)). Its 58 checks cover every numerical inequality above. The examples include $\delta_{23000} \in (2^{344}, 2^{345})$ from the exact scale recurrence, $\rho > 28.896$, $C_s < 257$ and $C_o < 663$, and the seed budgets.

Derivation and audit were done by separate Claude agents on 2026-12-08. The mask and the constants $257$ and $663$ were found first by the Gemini track ([constants note](lau-density-constants.md) §3). The underlying construction is Lau's.
