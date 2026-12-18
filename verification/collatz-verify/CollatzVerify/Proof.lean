import Mathlib
import CollatzVerify.Basic
import CollatzVerify.Descent
import CollatzVerify.Statements

/-!
# ═══════════════════════════════════════════════════════════════════
#  YOUR PROOF GOES IN THIS FILE
# ═══════════════════════════════════════════════════════════════════

This file is the integration point.  It currently contains a `sorry`
placeholder — the marker for the mathematical content you supply.
**While any `sorry` remains, the conjecture is not proved** and the
build output will say so explicitly (`warning: declaration uses 'sorry'`).

## What you need to prove

Exactly one of the following — the rest is already done for you:

* **Option A (least work):** `collatz_odd_descent` below —
  every odd `n > 1` eventually iterates to a smaller value.
  Even numbers are already handled (they halve in one step).

* **Option B:** `collatz_descent` — the same statement for all `n > 1`
  (then delete the Option-A chain and use your theorem in its place).

* **Option C:** ignore the skeleton and prove `collatz_conjecture`
  directly with your own definitions and lemma structure.  You can add
  files to the `CollatzVerify/` directory and import them here.

## How to check that the proof is valid

1.  Build:  `lake build`  (from the project root).
2.  Inspect the axioms of the final theorem — the last line of this file
    does it for you, and the build log will show the result:

        #print axioms collatz_conjecture

    * If the output contains `sorryAx`  → the proof is INCOMPLETE.
    * If it lists only `propext`, `Classical.choice`, `Quot.sound`
      (the standard logical axioms of Lean+Mathlib) → the proof is
      VALID and complete.
    * `Lean.ofReduceBool` appears only if you use `native_decide`;
      that is fine for finite checks but means trusting the compiler
      in addition to the kernel.
3.  For independent auditing, you can additionally export the proof and
    run it through Lean's external type checker `leanchecker`
    (see README.md).
-/

namespace Collatz

/-- ═══════ OPTION A: your core lemma (odd numbers only) ═══════

    For every odd `n > 1`, some positive number of Collatz steps
    reaches a value strictly smaller than `n`.

    Replace the `sorry` with your proof. -/
theorem collatz_odd_descent :
    ∀ n : ℕ, n % 2 = 1 → 1 < n → ∃ k : ℕ, 0 < k ∧ collatz^[k] n < n := by
  intro n hn_odd hn_gt
  sorry -- ═══ YOUR PROOF HERE ═══

/-- ═══════ OPTION B: descent for all n > 1 ═══════

    Already proved — this is the machine that discharges the even case
    and delegates the odd case to your lemma above.  No work needed. -/
theorem collatz_descent :
    ∀ n : ℕ, 1 < n → ∃ k : ℕ, 0 < k ∧ collatz^[k] n < n :=
  descent_of_odd_descent collatz_odd_descent

/-- ═══════ THE COLLATZ CONJECTURE ═══════

    Assembled from your lemma by the verified reduction machinery.
    If you chose Option C instead, replace this entire theorem with
    your own — but keep the name `collatz_conjecture` so the axiom
    check below audits the right declaration. -/
theorem collatz_conjecture : CollatzConjecture :=
  collatz_conjecture_of_descent collatz_descent

/-- Convenience: the same theorem in unfolded form. -/
theorem collatz_conjecture' : ∀ n : ℕ, 0 < n → ReachesOne n :=
  collatz_conjecture

end Collatz

-- ═══════ THE AUDIT ═══════
-- When this file compiles, the build log prints the axioms the proof
-- depends on.  `sorryAx` in the output means the proof is incomplete.
#print axioms Collatz.collatz_conjecture
