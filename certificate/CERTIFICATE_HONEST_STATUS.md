# Certificate — honest status and the precise remaining gap (2026-12-19 audit)

Independent re-audit of the Route-A′ positivity certificate. Verdict: **the
certificate is real, passes, and reproduces — but it is conditional, and the
residual gap is genuine research-level analytic probability, not bookkeeping.**

## What is solid (verified this session)

- `python archive/scratch/assemble_final.py` reproduces **PASS**: `gamma=1`, `K_s=2000`,
  tail `2.79e-3 < slack 0.049`, margin **17.5x**, `k_last=301994`.
- Empirical per-s constants (`archive/scratch/rate_bounds_empirical.json`) are
  `K_s(1) ~ 36 (s=3) .. 62 (s=15)` — the true constant is ~30-50x smaller than
  the conservative `K_s=2000` used. The certificate has large hidden slack.
- The scan backbone is cross-validated (`cert_crosscheck.py`, `dd_irr_scan.py`),
  immune ranges established (AGENTS.md numerics postmortem).

## The precise gap — the effective pinned local limit theorem

`gamma=1` rests on the effective second-order killed pinned LLT at O(1)
clearance (P-LLT, `C8_FINAL_PROOF.md` §5): `q_n,q~_n = profile·n^{-3/2}(a0+O(n^-1))`
with EFFECTIVE constants. Status: argued + numerically confirmed (integer-power
structure verified `rms 5e-10`) but the effective `K_s` is NOT proved.

Honest assessment, contra the program's "no research obstruction / mechanical"
framing: this is the analytic heart of the matter. Two unconditional-ish routes:
  (a) Grama-Xiao Thm 3.1 gives `gamma<1/8` unconditionally but with a
      NONCONSTRUCTIVE constant — cannot close the numeric certificate as-is;
      making it effective is ~5-8pp of constant-tracking (real work).
  (b) Route A′ renewal induction — the `C_M` survival constant EXISTS rigorously
      (classical fluctuation theory; B5 closed) but displaying it needs a
      Spitzer/Wiener-Hopf computation (real analysis).
Neither is bookkeeping. Both are bounded but genuinely hard analytic probability.

## Scope honesty (the important caveat for the user)

Even a PERFECT unconditional certificate is a theorem about the **stochastic
model** of the coefficient walk — not about actual deterministic Collatz orbits.
The bridge from the distributional result to descent is item B3 in SPINE.md,
literally labeled "THE wall" and confirmed dead in BRIDGE_HUNT.md. So completing
this certificate, while a capstone of the model framework, does not advance
toward the Collatz conjecture itself.

## Recommendation

Effort is better spent where results are rigorous AND about actual Collatz
(certified density extension). The certificate gap is parked as a named,
precisely-stated open problem (effective pinned LLT constant) — a legitimate
target for someone with fluctuation-theory expertise, but a poor risk/reward
use of effort here given its model-only scope.
