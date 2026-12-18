/-
Positive-completion growth arithmetic.

The repeated block `110` preserves coefficient positivity.  The reason is the
strict supercritical ratio of one block: two one bits contribute `3^2=9`,
while three digits contribute `2^3=8`.
-/

namespace Cst

def PositiveState (length weight : Nat) : Prop :=
  (2 : Nat) ^ length ≤ (3 : Nat) ^ weight

theorem positive_state_append_one
    {r w : Nat} (h : PositiveState r w) : PositiveState (r + 1) (w + 1) := by
  unfold PositiveState at h ⊢
  grind

theorem positive_state_append_zero
    {r w : Nat} (hmargin : (2 : Nat) ^ (r + 1) ≤ (3 : Nat) ^ w) :
    PositiveState (r + 1) w := by
  exact hmargin

/-- The first position inside a `110` block is positive. -/
theorem positive_110_position_one
    {r w : Nat} (h : PositiveState r w) : PositiveState (r + 1) (w + 1) := by
  exact positive_state_append_one h

/-- The second position inside a `110` block is positive. -/
theorem positive_110_position_two
    {r w : Nat} (h : PositiveState r w) : PositiveState (r + 2) (w + 2) := by
  unfold PositiveState at h ⊢
  grind

/-- The end of a `110` block is positive even when its third bit is zero. -/
theorem positive_110_block_end_zero
    {r w : Nat} (h : PositiveState r w) : PositiveState (r + 3) (w + 2) := by
  unfold PositiveState at h ⊢
  grind

/-- If the third bit is one instead, positivity is only stronger. -/
theorem positive_110_block_end_one
    {r w : Nat} (h : PositiveState r w) : PositiveState (r + 3) (w + 3) := by
  unfold PositiveState at h ⊢
  grind

theorem positive_110_block_end
    {r w : Nat} (h : PositiveState r w) (z : Bool) :
    PositiveState (r + 3) (w + 2 + (if z then 1 else 0)) := by
  cases z
  · simpa using positive_110_block_end_zero h
  · simpa using positive_110_block_end_one h

end Cst
