import PauseIncentives

/-!
# Public support versus silence

An actor assigns probabilities a, p, f to three cases. The proposal passes
anyway, passes only with this actor's support, or fails anyway. This assumes
support cannot turn passage into failure. These are beliefs about outcomes
under two actions, not a prediction of equilibrium selection.

The actor receives policy benefit B on passage even if silent. Public support
costs C and adds political credit S on passage or F on failure. Credits are
net of any outcome-specific backlash. All values use the actor's utility units.
-/

namespace PoliticalSupport

def Valid (a p f : Rat) : Prop :=
  Pause.Prob a ∧ Pause.Prob p ∧ Pause.Prob f ∧ a + p + f = 1

def support (a p f B C S F : Rat) := (a + p) * (B + S) + f * F - C

def silence (a B : Rat) := a * B

def gain (a p f B C S F : Rat) := support a p f B C S F - silence a B

/-- Only pivotality multiplies the common policy benefit. -/
theorem gain_identity (a p f B C S F : Rat) :
    gain a p f B C S F = p * B + (a + p) * S + f * F - C := by
  unfold gain support silence
  grind

/-- With neither kind of credit, the baseline pivotality model is recovered. -/
theorem no_credit (a p f B C : Rat) :
    gain a p f B C 0 0 = Pause.supportGain p B C := by
  rw [gain_identity]
  unfold Pause.supportGain Pause.mix
  grind

/-- Strict preference under every valid forecast is equivalent to a positive
margin in each of the three pure cases. This is a best-response test. -/
theorem robust_support_iff (B C S F : Rat) :
    (∀ a p f, Valid a p f → 0 < gain a p f B C S F) ↔
      C < S ∧ C < B + S ∧ C < F := by
  constructor
  · intro h
    have ha := h 1 0 0 (by unfold Valid Pause.Prob; decide +kernel)
    have hp := h 0 1 0 (by unfold Valid Pause.Prob; decide +kernel)
    have hf := h 0 0 1 (by unfold Valid Pause.Prob; decide +kernel)
    rw [gain_identity] at ha hp hf
    grind
  · rintro ⟨hs,hb,ht⟩ a p f ⟨⟨ha,_⟩,⟨hp,_⟩,⟨hf,_⟩,hn⟩
    have eq : C = a*C + p*C + f*C := by
      calc
        C = (a+p+f)*C := by rw [hn]; grind
        _ = _ := by grind
    have wa := Rat.mul_le_mul_of_nonneg_left (Rat.le_of_lt hs) ha
    have wp := Rat.mul_le_mul_of_nonneg_left (Rat.le_of_lt hb) hp
    have wf := Rat.mul_le_mul_of_nonneg_left (Rat.le_of_lt ht) hf
    rw [gain_identity]
    have pos : 0 < a ∨ 0 < p ∨ 0 < f := by grind
    rcases pos with h|h|h
    · have := Rat.mul_lt_mul_of_pos_left hs h
      grind
    · have := Rat.mul_lt_mul_of_pos_left hb h
      grind
    · have := Rat.mul_lt_mul_of_pos_left ht h
      grind

/-- Passage given support rises from 50% to 90%, while pivotality falls
from 30% to 5%. A success credit of one unit reverses the latter decision.
No change in the second forecast is needed for that reversal. -/
theorem passage_example :
    Valid (1/5) (3/10) (1/2) ∧ Valid (17/20) (1/20) (1/10) ∧
    (1/5 + 3/10 : Rat) = 1/2 ∧ (17/20 + 1/20 : Rat) = 9/10 ∧
    gain (1/5) (3/10) (1/2) 10 1 0 0 = 2 ∧
    gain (17/20) (1/20) (1/10) 10 1 0 0 = -1/2 ∧
    gain (17/20) (1/20) (1/10) 10 1 1 0 = 2/5 := by
  unfold Valid Pause.Prob
  decide +kernel

/-! We now endogenize passage using the threshold rule in Quorum. Each
action is a visible binary choice. Successful supporters alone get S.
The original fallback term already covers unsuccessful support. -/

open Quorum
variable {n : Nat}

def withCredit (g : Rule n) (S : Fin n → Rat) (a : Profile n) (i : Fin n) :=
  Quorum.payoff g a i + if a i = true ∧ g.k ≤ tally a then S i else 0

def CreditNash (g : Rule n) (S : Fin n → Rat) (a : Profile n) :=
  ∀ i, withCredit g S (flip a i) i ≤ withCredit g S a i

/-- At zero support a lone deviation cannot pass a threshold of two or more.
Neither the policy benefit nor success credit can by itself remove this equilibrium. -/
theorem silence_nash_iff (g : Rule n) (S : Fin n → Rat) (hk : 2 ≤ g.k) :
    CreditNash g S (fun _ => false) ↔ ∀ i, g.fallback i ≤ g.cost i := by
  unfold CreditNash
  apply forall_congr'
  intro i
  have ht := tally_flip (fun _ : Fin n => false) i
  simp [empty_count] at ht
  have h0 : ¬g.k ≤ 0 := by omega
  have h1 : ¬g.k ≤ tally (flip (fun _ => false) i) := by omega
  simp [withCredit, Quorum.payoff, h0, h1, empty_count]
  grind

def PositiveMargins (g : Rule n) (S : Fin n → Rat) : Prop :=
  ∀ i, g.cost i < S i ∧ g.cost i < g.benefit i + S i ∧ g.cost i < g.fallback i

/-- The three margins from robust_support_iff suffice for strict support
at every profile of others' actions, including profiles that never pass. -/
theorem yes_strict {g : Rule n} {S : Fin n → Rat} (h : PositiveMargins g S)
    (a : Profile n) (i : Fin n) (hi : a i = true) :
    withCredit g S (flip a i) i < withCredit g S a i := by
  obtain ⟨hs,hp,hf⟩ := h i
  have ht := tally_flip a i
  simp [hi] at ht
  by_cases hpass : g.k ≤ tally (flip a i)
  · have hp' : g.k ≤ tally a := by omega
    simp [withCredit, Quorum.payoff, hi, hpass, hp']
    grind
  by_cases hyes : g.k ≤ tally a
  · simp [withCredit, Quorum.payoff, hi, hpass, hyes]
    grind
  · simp [withCredit, Quorum.payoff, hi, hpass, hyes]
    grind

/-- Existence and uniqueness among pure equilibria. The unanimous profile
passes if the threshold is attainable. Positive margins are sufficient here. -/
theorem unique_support {g : Rule n} {S : Fin n → Rat} (h : PositiveMargins g S)
    (a : Profile n) : CreditNash g S a ↔ a = (fun _ => true) := by
  constructor
  · intro hn
    funext i
    cases hi : a i
    · have hy : flip a i i = true := by simp [hi]
      have hb : flip (flip a i) i = a := by
        funext j
        by_cases hj : j = i <;> simp [Quorum.flip, hj]
      have hu := yes_strict h (flip a i) i hy
      rw [hb] at hu
      exact False.elim (Rat.not_le.mpr hu (hn i))
    · rfl
  · rintro rfl i
    exact Rat.le_of_lt (yes_strict h _ i rfl)

end PoliticalSupport
