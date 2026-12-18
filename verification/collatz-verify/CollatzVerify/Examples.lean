import Mathlib
import CollatzVerify.Basic
import CollatzVerify.Compute

/-!
# Examples: verified finite cases

Demonstrates the two ways finite evidence enters the system.
These examples double as a test suite: if this file compiles,
the computational pipeline works end to end.
-/

namespace Collatz

/-- 1 reaches 1 trivially (zero steps). -/
example : ReachesOne 1 := ⟨0, rfl⟩

/-- 2 reaches 1 in one step: `2 → 1`.  Kernel-verified by `decide`. -/
example : ReachesOne 2 := ⟨1, by decide⟩

/-- 6 reaches 1 in 8 steps: `6 → 3 → 10 → 5 → 16 → 8 → 4 → 2 → 1`. -/
example : ReachesOne 6 := ⟨8, by decide⟩

/-- 27 reaches 1 in 111 steps — the classic hard small case.
    Uses `native_decide` (fast compiled evaluation) because kernel
    reduction of 111 steps is slow. -/
example : ReachesOne 27 := ⟨111, by native_decide⟩

/-- Verified batch check: every `n` with `1 ≤ n < 101` reaches 1
    (within 1000 steps each).  This is a theorem, not just a test. -/
theorem reachesOne_of_lt_101 {n : ℕ} (h1 : 1 ≤ n) (h2 : n < 101) : ReachesOne n :=
  checkRange_sound (lo := 1) (len := 100) (fuel := 1000) (by native_decide) h1 (by omega)

end Collatz
