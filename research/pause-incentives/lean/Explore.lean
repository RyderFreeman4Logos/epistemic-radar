import PauseIncentives

/-!
Editable cases for the research note. Run with `lake env lean Explore.lean`
after `lake build`. The #eval commands are illustrations. The named theorems
in the main module carry the proofs.
-/

open Pause

/-- Change the counterfactual while holding all-race risk and own odds fixed. -/
def illustration (r : Rat) : Rat × Rat × Rat × Rat :=
  let team : Team := ⟨100, -100, -110, r, 0⟩
  let d : Rat := 9/10
  let p : Rat := 1/100
  (exitEU team, race team d p, gain team d p, required (ten r) d)

-- Each row contains (exit value, race value, net gain from racing, total required).
#eval illustration (6/10)
#eval illustration (7/10)
#eval illustration (8/10)
#eval illustration (89/100)

-- Enforcement and activation. The signedGain arguments are q, e, B, H, c.
#eval signedGain 1 (3/5) 5 8 (1/5)
#eval signedGain 1 (4/5) 5 8 (1/5)

-- These proof checks are additional to the 73 public theorems.
example : gain (ten (6/10) 0) (9/10) (1/100) = -1 ∧
    gain (ten (7/10) 0) (9/10) (1/100) = 0 ∧
    gain (ten (8/10) 0) (9/10) (1/100) = 1 := by decide +kernel

example : signedGain 1 (3/5) 5 8 (1/5) = -2/5 ∧
    signedGain 1 (4/5) 5 8 (1/5) = 11/5 := by decide +kernel

#check Pause.strict_feasibility
#check Quorum.implementation_iff
#check Mixed.mixed_failure
