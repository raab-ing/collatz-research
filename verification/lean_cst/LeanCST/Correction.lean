/-
Exact correction arithmetic for finite accelerated-Collatz parity words.

The correction recurrence is the same finite recurrence used throughout the
inverse-renewal calculations.  All statements here are proved from the
recurrence itself; no Collatz hypothesis or bridge axiom is introduced.
-/

namespace Cst

structure Acc where
  length : Nat
  weight : Nat
  correction : Nat
deriving Repr

def Acc.empty : Acc := ⟨0, 0, 0⟩

/-- Append one parity bit.  A one bit triples earlier correction contributions
and adds the positional term `2^length`; a zero bit only advances length. -/
def Acc.append (s : Acc) (bit : Bool) : Acc :=
  if bit then
    ⟨s.length + 1, s.weight + 1, 3 * s.correction + 2 ^ s.length⟩
  else
    ⟨s.length + 1, s.weight, s.correction⟩

def runFrom : Acc → List Bool → Acc
  | s, [] => s
  | s, bit :: rest => runFrom (Acc.append s bit) rest

def run (bits : List Bool) : Acc := runFrom Acc.empty bits

def weight : List Bool → Nat
  | [] => 0
  | bit :: rest => (if bit then 1 else 0) + weight rest

theorem runFrom_append (st : Acc) (left right : List Bool) :
    runFrom st (left ++ right) = runFrom (runFrom st left) right := by
  induction left generalizing st with
  | nil => rfl
  | cons bit rest ih =>
      rw [List.cons_append, runFrom, runFrom, ih]

theorem run_append (left right : List Bool) :
    run (left ++ right) = runFrom (run left) right := by
  change runFrom Acc.empty (left ++ right) = runFrom (run left) right
  rw [runFrom_append]
  rfl

theorem length_runFrom (st : Acc) (bits : List Bool) :
    (runFrom st bits).length = st.length + bits.length := by
  induction bits generalizing st with
  | nil => rfl
  | cons bit rest ih =>
      rw [runFrom, ih]
      cases bit <;> simp [Acc.append] <;> grind

theorem weight_runFrom (st : Acc) (bits : List Bool) :
    (runFrom st bits).weight = st.weight + weight bits := by
  induction bits generalizing st with
  | nil => rfl
  | cons bit rest ih =>
      rw [runFrom, ih]
      cases bit <;> simp [Acc.append, weight] <;> grind

/-- Exact correction evolution under an arbitrary initial affine state.

The first term is the multiplication of all previous correction contributions
by `3` for every future one bit.  The second is the suffix correction shifted
by the existing length. -/
theorem correction_runFrom (st : Acc) (bits : List Bool) :
    (runFrom st bits).correction =
      3 ^ weight bits * st.correction + 2 ^ st.length * (run bits).correction := by
  induction bits generalizing st with
  | nil => simp [run, weight, runFrom, Acc.empty]
  | cons bit rest ih =>
      rw [runFrom, ih]
      have hc : (run (bit :: rest)).correction =
          3 ^ weight rest * (Acc.append Acc.empty bit).correction +
            2 ^ (Acc.append Acc.empty bit).length * (run rest).correction := by
        rw [run, runFrom]
        exact ih (Acc.append Acc.empty bit)
      rw [hc]
      cases bit <;> simp [Acc.append, weight, Acc.empty] <;> grind

/-- Exact concatenation law for parity-word corrections. -/
theorem correction_concat (pref suffix : List Bool) :
    (run (pref ++ suffix)).correction =
      3 ^ weight suffix * (run pref).correction +
        2 ^ (run pref).length * (run suffix).correction := by
  rw [run_append]
  exact correction_runFrom (run pref) suffix

end Cst
