# Independent audit of the Collatz proof tree

Audit date: 2026-12-16  
Audited source tree: `F:\.dev\math` (read-only)  
Working artifacts: `F:\.dev\mathSUB3`
> **Layout update (2026-12-16).** `mathSUB` and `mathSUB2` were merged into the
> read-only source tree as `F:\.dev\math\mathSUB\` (the irrational-bridge engine
> documents + `collatz-verify` Lean scaffold) and `F:\.dev\math\mathSUB2\`
> (`SL-E.md`, `verify_sl_e.py`). The standalone directories no longer exist;
> `mathSUB3` remains the external re-verification mirror. Path references below
> have been updated accordingly.


## Executive verdict

**The repository does not contain a valid proof of the Collatz conjecture.** This is not merely because one analytic lemma remains conditional. There are several independent fatal defects:

1. **No proved logical bridge exists from nonvanishing/positivity of the resonance assembly to the pointwise descent inequality needed for Collatz.** The documents assert or assume this reduction but never prove it. In general, nonvanishing of a low-frequency Fourier/characteristic coefficient is neither necessary nor sufficient for the required pointwise exclusion of small inverse residues.
2. **The divergence half of Collatz is untreated.** The repository itself correctly observes that equality of ordinary and coefficient stopping times would rule out cycles but would not rule out divergent orbits.
3. **Even the certificate internal to the project is not closed.** The needed rate bound is either nonconstructive or, in its sharp effective form, unproved. A nonconstructive `O(k^{-\gamma})` or unspecified big-O constant cannot certify a nonzero numerical limit.
4. **The increment-tail arithmetic used by `reproduce_certificate.py` is contradicted by the repository's own extended data.** The actual increment across the first continued-fraction branch jump is about 22.45 times larger than the arithmetic-continuation upper bound used in the certificate.
5. **The deep numerical reference is not currently trustworthy as claimed.** `dd_irr_scan.py` agrees with the certified scan in the characteristic columns on the overlap, but its `exact_weight_probability` column disagrees by up to `0.0420785535` at `k=24727`; an independent long-double calculation agrees with the certified scan, not with the deep scan. Since both columns arise from the same dynamic recursion, this undermines the claim that the deep scan has been validated merely because the characteristic columns match.

The repository is best described as an interesting conditional research program with reproducible finite numerics, not as a proof. Indeed, `PAPER.md` itself ultimately says: “This is not a proof of the Collatz conjecture” (`PAPER.md` lines 241-246).

---

## 1. What appears correct or reproducible

The audit is not entirely negative. Several pieces are sound as mathematics or engineering:

1. **The elementary descent reduction is correct.** Collatz is equivalent to the statement that every `n notin {1,2}` eventually has `T^k(n)<n` (`PAPER.md` lines 50-55).
2. **The affine parity-word encoding is standard and correct.** The coefficient stopping time `tau` and ordinary stopping time `chi` satisfy `tau(x)<=chi(x)` (`COLLATZ_PROOF_PROGRAM.md` lines 301-320).
3. **The exact descent algebra is correct.** With `M=S/3^d`, `rho_k=2^k/3^d`, canonical realizer `x`, and image `y=(3^d x+S)/2^k`, one has
   `y=(x+M)/rho_k` and descent is equivalent to `x(rho_k-1)>M`, equivalently `x>S/D` (`archive/RESIDUE_REPULSION.md` lines 45-72 and 90-98).
4. **The resonance/Fourier algebra is internally coherent.** The exact factorization into endpoint residues and memory terms is algebraically consistent, and the repository correctly identifies their joint distribution as unresolved (`archive/POWER_THREE_RESONANCE.md` lines 265-267).
5. **The computational pipeline to `k=24727` is reproducible.** Running the copied `reproduce_certificate.py` in `mathSUB3/verify` regenerated the scan and assembly and printed:
   - increments strictly decreasing through 23 intervals;
   - exponent floor `2.0620`, final exponent `2.6742`;
   - last increment `1.0818e-05`;
   - cross-check max deviations about `1.388e-15` real, `2.331e-15` imaginary, `5.829e-16` probability;
   - emitted verdict margin `193.1x` under the script's own assumptions.
6. **An independent long-double count-DP check agrees with the certified scan.** At the overlap rows through `k=24727`, the certified scanner's `exact_weight_probability` agrees with an independently written long-double implementation to at most about `5.3e-16`.

These facts establish reproducibility of the finite numerical pipeline, not correctness of the claimed proof reduction.

---

## 2. Fatal gap A: no proved implication from resonance positivity to descent

### 2.1 The object being certified is the wrong logical type

The Collatz-side requirement is a **pointwise** inequality for every admissible inverse class:

```
x(rho_k-1) > M       equivalently       x > S/D.
```

This is explicit in `archive/RESIDUE_REPULSION.md` lines 45-72. The resonance assembly, by contrast, is an **averaged Fourier/characteristic quantity**,

```
A(k) = sum_{s=3}^{15} w_s Phi_{k,s},
```

as stated in `PAPER.md` lines 72-84 and `C8_FINAL_PROOF.md` lines 19-33.

Those are fundamentally different kinds of statements. A nonzero Fourier coefficient can coexist with some points in the forbidden interval. Conversely, a set may avoid the forbidden interval and still have a cancelling Fourier coefficient. Therefore assembly nonvanishing is **neither sufficient nor necessary** for the pointwise descent inequality without a substantial additional structure theorem.

### 2.2 The paper never supplies that theorem

`PAPER.md` claims in the abstract that it can “reduce that descent to the positivity of a certain assembly” (lines 12-15), but Section 1 only recalls the affine framework and correctly names the correction-term and infinite-parity-path problems (lines 57-68). Section 2 then simply defines the assembly and Conjecture C8 (lines 70-93). At no point is a theorem stated or proved of the form:

```
A(k) nonzero / positive for all relevant k
    =>  x_c > S_c/D for every admissible class c.
```

No such implication was found anywhere else in the current proof chain. The older requirements documents also treat the resonance certificate itself as the target rather than proving its Collatz relevance.

This is already fatal. Even if every subsequent random-walk estimate were correct, the object estimated has not been logically connected to Collatz.

### 2.3 The direction of the Fourier evidence is not even intuitively one-sided

For a low frequency of size roughly `a/2^k`, small realizers `x` have small phases `2pi i a x/2^k` and therefore tend to align. Thus strong low-frequency coherence can, in general, arise from clustering near zero — the dangerous side — rather than exclusion from it. The exact endpoint/memory factorization complicates this simple picture but does not remove the logical problem: no theorem in the repository controls the initial interval distribution from these low modes.

---

## 3. Fatal gap B: divergence is not ruled out

The repository itself gives the correct decomposition. If `tau=chi`, nontrivial cycles are impossible, but “divergence would still remain possible, however, since both stopping times could be infinite together” (`COLLATZ_PROOF_PROGRAM.md` lines 313-321). It then correctly isolates the second missing statement:

```
every orbit eventually reaches a contracting coefficient
```

(lines 322-334).

No proof of that statement was found.

Moreover, enumeration of positive lattice words cannot by itself settle this issue. For example, the mechanical/Sturmian word with weight sequence

```
w_t = ceil(rho t),   rho = log_3 2,
```

has increments in `{0,1}` and satisfies `alpha w_t > t` for every positive integer `t`. Thus infinite coefficient-positive binary words exist abstractly. The real question is whether such a word can be realized as the parity word of one integer orbit. The certificate machinery does not address that realization problem.

---

## 4. Fatal gap C: the certificate is not closed even on its own terms

### 4.1 A nonconstructive big-O cannot certify a nonzero numerical limit

The direct rate certificate uses

```
|A(k)-A_inf| <= C/k
```

with `C = sum_s |w_s|K_s = 843.6518` and `K_s=2000` (`PAPER.md` lines 209-224; `C8_FINAL_PROOF.md` lines 44-67).

But `scratch/rate_bounds.json` line 18 states only:

> empirical sup `|Phi-Ls|*k ~36-62` over `k<=24727`; `K_s=2000` is a conservative proof-structure bound ... refinement ... is mechanical.

No proof of the uniform bound `K_s<=2000` is supplied. “Conservative” here means numerically plausible, not certified. `PAPER.md` lines 262-265 likewise says only that effective constants remain to be traced.

Even the softer Grama-Xiao route is explicitly nonconstructive. A statement of the form “there exists an unknown `C` with `|A(k)-A_inf| <= C k^{-gamma}`” cannot be combined with a finite computation to bound `|A_inf|`, because the unknown `C` may be arbitrarily large. A sequence can remain constant at a positive value for millions of terms and still converge to zero.

### 4.2 The sharp analytic input is admitted to be unproved

`PAPER.md` lines 137-164 describe the integer-power/square-root-edge argument but then state that for the irrational-step walk it is “expected” and “not yet proved.” `PAPER.md` lines 235-243 classify the key Lemma M/P-LLT as “argued + numerically confirmed,” and lines 252-261 list it as the first remaining piece.

`C8_FINAL_PROOF.md` is internally inconsistent on this point: it calls the certificate a “PASS” (lines 44-67 and 187-210) while also saying the effective constant is open (lines 159-170). If the effective constant is open, the theorem and certificate are not established.

### 4.3 The square-root-edge argument is not directly applicable to the moving irrational lattice

The project's own moving-pin analysis warns that fixed-displacement reasoning does not transfer to the irrational rotating lattice. `F:\.dev\math\mathSUB\irrational-bridge-ratio.md` lines 400-423 explain that the ordinary generating function for a moving pin has a natural-boundary obstruction, with rotation singularities dense on the unit circle. This does not disprove all subsequential asymptotics, but it does invalidate the simple fixed-endpoint isolated-square-root-singularity intuition used in `PAPER.md` lines 137-149 unless a much more delicate moving-boundary proof is supplied.

### 4.4 The smooth-mark route is also incomplete

`PAPER.md` lines 177-186 says the direct smooth-mark route has an open Gronwall/bootstrap step: “the error recursion as written is not contractive; a defective FK-return-kernel repair is plausible but not yet written.” `F:\.dev\math\mathSUB\irrational-bridge-smooth.md` lines 244-252 presents a repeated-bootstrap argument, but the top-level paper still acknowledges that the needed contraction/repair is absent. In any event, this route is not a completed proof.

### 4.5 The published citations do not directly cover the moving irrational pinned problem

The internal derivation `F:\.dev\math\mathSUB\irrational-bridge-U.md` correctly warns at lines 3-5 that it is not a claim that a published theorem covers the model. Denisov-Tarasov-Wachtel and Tarasov are integer/fixed-lattice results in the forms cited; the rotating `(1,1-rho)` cosets and moving record endpoints are exactly the hard feature of this problem. Applying them per rational approximant and then transferring to the irrational walk would require uniform control in triangular arrays with growing denominators; no such uniformity theorem is supplied.

Grama-Xiao is the closest relevant cited theorem because it treats affine `(h,a)`-lattices, but its error constant is nonconstructive for present purposes and therefore cannot close the numerical certificate.

### 4.6 Nonvanishing of the limit itself is not independently proved

The terminal-edge work proves only a terminal-edge factor nonzero. `archive/TERMINAL_EDGE_POSITIVITY.md` lines 72-84 explicitly says it does **not** include pre-terminal memory and is **not yet** a proof that the full power-of-three resonance coefficient is nonzero.

Thus the certificate is circular in structure unless both of the following are rigorously supplied:

1. a certified finite dominance/nonvanishing inequality at `k_last`; and
2. an effective tail bound with explicit constants.

Neither is presently complete.

---

## 5. Fatal flaw in the conditional increment-tail certificate

`CONDITIONAL_CERTIFICATE.md` lines 56-64 models the tail by continuing the arithmetic progression `k0+1054m`, claiming this is conservative because the true records are sparser “so increments decay faster.” That inference is false. A power-law pointwise bound becomes smaller at larger arguments, but an increment across a much longer gap can be larger; sparsity does not by itself imply faster increment decay.

This is not just a theoretical objection. The repository's own extended assembly data contradict the model immediately:

- `A(24727)` is recorded in `data/cst-assembly-track-ext2.json` lines 140-145;
- `A(75235)` in lines 146-151;
- the actual increment is approximately `2.234514e-4`.

The certificate's last arithmetic-run increment is `d0=1.0817750027e-5`. Its model predicts that the next increment, if the spacing continued by 1054, would be at most

```
d0*(24727/(24727+1054))^2 = 9.95131e-6.
```

The actual jump to the next CF record is approximately **22.45 times** that model bound and **20.66 times** the last arithmetic-run increment.

Therefore the emitted statement

```
CONDITIONAL CERTIFICATE VALID — conditional on Conjecture C8 only
```

from `reproduce_certificate.py` is not justified even conditionally, unless C8 is redefined as a much stronger uniform rate theorem across CF jumps. But if that stronger theorem is the assumption, the arithmetic-continuation calculation is unnecessary and the direct effective-constant problem returns.

---

## 6. Numerical audit findings

### 6.1 Reproduction to `k=24727` succeeds

The copied one-command pipeline completed successfully in `mathSUB3/verify`. The regenerated scan was byte-identical to the source scan in the overlap, the numpy cross-check passed, and the assembly track matched exactly. This is genuine reproducibility.

However, reproducibility only means the same finite algorithm gives the same result. It does not certify the proof logic.

### 6.2 The cross-check is not fully independent in the phase calculation

Both the C++ scanner and the numpy checker compute the twist increment as approximately

```
exp(pos*log(2) - weight*log(3))
```

with ordinary double-precision logarithms. Thus they are independent implementations of the same approximate phase formula, not independent computations of the mathematically exact phase. This is probably not the main problem at `k<=24727`, but the certified error analysis should account explicitly for cancellation in large arguments and for nonlinear propagation through the normalized killed recursion.

### 6.3 Deep-scan validation has a concrete integrity failure

On the overlap rows, the deep double-double scan `data/cst-memory-family-scan-ext2.csv` matches the certified scan in `char_real` and `char_imag` to about `2e-15`, but not in `exact_weight_probability`.

At `(k,s)=(24727,3)`:

```
certified scan: 0.183202395195412
deep dd scan:   0.141123841686674
difference:     0.042078553508738
```

The same row has the same prefix length and prefix weight. An independently written long-double count DP agrees with the certified scan, not with the deep scan. The discrepancy decreases with larger `s` / shorter prefix lengths but reaches over four percentage points in the key low-`s` rows.

This does not automatically prove the deep characteristic values are wrong, because characteristics are ratios in which some errors can cancel. It does prove that the deep scan's count state is not validated by the quoted characteristic-only comparison. Since the same recursion produces both count and Fourier data, the deep `k>=75235` assembly values cannot currently be treated as trusted certificate input.

This problem is compounded by `AGENTS.md`'s own scanner postmortem: double-precision implementations become unstable beyond roughly length 30,000, and the deep track relies on `dd_irr_scan.py` rather than a second independent long-length implementation.

### 6.4 The harmonic ratios and omitted channels are not fully rigorous inputs

The harmonic ratio “certification” is based on convergence experiments, not a complete tail proof. The assembly also truncates the exact terminal-gap sum at `s<=15`; crude numerical tail estimates are not proofs. These are smaller issues than the logical gaps above, but they would matter in any serious computer-assisted proof.

---

## 7. Slack/margin bookkeeping defect

The certificate often uses slack `0.049`. That number traces to an older marginal characteristic comparison, not the actual dominance margin. Direct dominance arithmetic gives approximately `0.032`.

At `k=301994`, for example:

```
|A|              ~ 0.1184300865
|s=3 term|       ~ 0.1118136864
remaining terms  ~ 0.0798585324
margin           ~ 0.031955154
```

Using `0.032` rather than `0.049`, the nominal direct-rate margin with `K_s=2000` would be about `11.45x`, not `17.5x`. This does not rescue or sink the certificate by itself, but it demonstrates inconsistent bookkeeping and confirms that the quoted margins are not yet reliable theorem-level quantities.

---

## 8. What would be required for a real proof

At minimum, all of the following independent pieces are required:

1. **A precise reduction theorem.** Prove that the relevant resonance-assembly positivity/nonvanishing implies the pointwise descent inequality `x_c>S_c/D` for every admissible inverse class, or replace the resonance object with one that actually controls that inequality.
2. **A divergence theorem.** Prove that every integer orbit eventually reaches a contracting coefficient, equivalently rule out infinite realizable parity paths with `3^{a_k}>=2^k` for all `k`.
3. **A proof that the limiting assembly is nonzero**, not merely numerical evidence plus a conditional tail.
4. **An effective rate theorem** with explicit constants and explicit onset. Nonconstructive big-O convergence is insufficient.
5. **A rigorous treatment of the moving irrational lattice**, including the twisted/marked kernel. Fixed integer-lattice LLTs do not directly apply.
6. **Independent validation of the deep scan**, preferably by two genuinely different high-precision methods, including count probabilities as well as characteristic ratios.
7. **Rigorous finite interval certification** of the dominance margin and all harmonic-ratio/truncation tails.

Until items 1 and 2 are addressed, even perfect analytic and numerical work on the resonance assembly cannot constitute a Collatz proof.

---

## Final assessment

The project contains real mathematical structure, careful numerical engineering, and several useful exact identities. But as a proof of Collatz it fails at the first logical level: the certified analytic object has not been shown to encode the required pointwise descent fact, and divergence is untreated. In addition, the internal certificate is overclaimed, its arithmetic tail model is falsified by the project's own extended data, the effective constants are unproved, and the deep numerical evidence has a concrete validation defect.

**Verdict: not a proof; not yet a valid conditional certificate in the strict sense claimed.**
