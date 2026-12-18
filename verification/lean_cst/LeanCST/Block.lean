/-
Exact affine evaluation of finite accelerated-Collatz parity blocks over the
rationals.  No integrality or convergence hypothesis is assumed.
-/

import LeanCST.Correction

namespace Cst

/-- Evaluate the accelerated affine map prescribed by a finite parity word.
`true` means the odd branch `(3x+1)/2`; `false` means `x/2`. -/
def evalFrom : Rat → List Bool → Rat
  | x, [] => x
  | x, bit :: rest => evalFrom ((if bit then 3 * x + 1 else x) / 2) rest

def evalBlock (bits : List Bool) (x : Rat) : Rat :=
  evalFrom x bits

/-- The finite affine block formula, proved directly from the correction
recurrence. -/
theorem evalBlock_eq_affine (bits : List Bool) (x : Rat) :
    evalBlock bits x =
      ((3 : Rat) ^ weight bits * x + ((run bits).correction : Rat)) /
        (2 : Rat) ^ bits.length := by
  induction bits generalizing x with
  | nil =>
      simp [evalBlock, evalFrom, weight, run, runFrom, Acc.empty]
      grind
  | cons bit rest ih =>
      change evalBlock rest ((if bit then 3 * x + 1 else x) / 2) = _
      rw [ih]
      have hc : (run (bit :: rest)).correction =
          3 ^ weight rest * (Acc.append Acc.empty bit).correction +
            2 ^ (Acc.append Acc.empty bit).length * (run rest).correction := by
        rw [run, runFrom]
        exact correction_runFrom (Acc.append Acc.empty bit) rest
      rw [hc]
      cases bit <;> simp [weight, Acc.append, Acc.empty] <;> grind

end Cst
