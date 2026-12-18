import Mathlib
import CollatzVerify.Basic

/-!
# Formal statements

The canonical statement of the Collatz conjecture, plus the stopping-time
infrastructure your proof will automatically unlock.
-/

namespace Collatz

/-- **The Collatz conjecture**, formalized:
    every positive integer reaches 1 under iteration of the Collatz function.

This is the proposition a finished proof must establish.
Use this definition to state auxiliary results; the final theorem itself
lives in `CollatzVerify/Proof.lean`. -/
def CollatzConjecture : Prop :=
  ∀ n : ℕ, 0 < n → ReachesOne n

/-- The total stopping time of `n`, given evidence that it reaches 1:
    the least number of steps after which the iterate equals 1. -/
noncomputable def stoppingTime {n : ℕ} (h : ReachesOne n) : ℕ :=
  Nat.find h

/-- The stopping time does what its name says. -/
theorem stoppingTime_spec {n : ℕ} (h : ReachesOne n) :
    collatz^[stoppingTime h] n = 1 :=
  Nat.find_spec h

/-- The stopping time is the *least* number of steps to 1. -/
theorem stoppingTime_min {n : ℕ} (h : ReachesOne n) {k : ℕ}
    (hk : collatz^[k] n = 1) : stoppingTime h ≤ k :=
  Nat.find_min' h hk

/-- The trajectory of `n`: the sequence `n, collatz n, collatz^[2] n, …`. -/
def trajectory (n : ℕ) (k : ℕ) : ℕ := collatz^[k] n

/-- One step of the cycle: `collatz 1 = 4`. -/
theorem collatz_one : collatz 1 = 4 := rfl

/-- `1 → 4 → 2 → 1` in three steps, so 1 is a fixed point of `collatz^[3]`. -/
theorem iterate_three_one : collatz^[3] 1 = 1 := by decide

end Collatz
