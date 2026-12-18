import CollatzVerify.Basic

/-!
# Batch runner (empirical testing tool)

This executable is **not part of the proof**.  It is a fast computational
harness for exploring trajectories and testing conjecture-related claims
on finite ranges before you formalize them.  Results printed here are
empirical evidence only; the theorems in `CollatzVerify/Compute.lean` are
what turn such computations into verified mathematics.

Usage:

    lake exe collatzverify [bound]

With no argument, checks all `n` in `[1, 10000)`.
-/
namespace Collatz

/-- Count steps to reach 1, with a fuel cap.  Returns `(steps?, remaining value)`. -/
def countSteps (fuel : ℕ) (n : ℕ) : Option ℕ × ℕ :=
  match fuel with
  | 0 => (none, n)
  | fuel + 1 =>
    if n = 1 then (some 0, 1)
    else
      let (r, v) := countSteps fuel (collatz n)
      (r.map (· + 1), v)

/-- Peak value seen in a trajectory, with a fuel cap. -/
def peakValue (fuel : ℕ) (n : ℕ) : ℕ :=
  match fuel with
  | 0 => n
  | fuel + 1 =>
    if n = 1 then n else max n (peakValue fuel (collatz n))

end Collatz

open Collatz

def main (args : List String) : IO Unit := do
  let bound : ℕ :=
    match args with
    | a :: _ => a.toNat?.getD 10000
    | [] => 10000
  let fuel := 100000
  IO.println s!"Collatz batch check: n in [1, {bound}), fuel cap {fuel} steps each"
  let mut failures : List ℕ := []
  let mut maxSteps := 0
  let mut maxStepsAt := 0
  let mut maxPeak := 0
  let mut maxPeakAt := 0
  for n in [1:bound] do
    let (steps, final) := countSteps fuel n
    match steps with
    | none => failures := n :: failures
    | some s =>
      if s > maxSteps then
        maxSteps := s
        maxStepsAt := n
      let pk := peakValue fuel n
      if pk > maxPeak then
        maxPeak := pk
        maxPeakAt := n
    if final ≠ 1 ∧ steps.isSome then
      failures := n :: failures
  if failures.isEmpty then
    IO.println s!"OK: every starting value in [1, {bound}) reached 1"
    IO.println s!"longest trajectory: {maxSteps} steps (at n = {maxStepsAt})"
    IO.println s!"highest peak:       {maxPeak} (at n = {maxPeakAt})"
  else
    IO.println s!"FAILURES (did not reach 1 within fuel): {failures.reverse}"
    IO.Process.exit 1
