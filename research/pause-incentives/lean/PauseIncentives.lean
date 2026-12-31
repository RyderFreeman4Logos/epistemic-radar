import Std

/-!
# Why race when everyone prefers a pause?

A study in expected utility, common forecasts, externalities and costly
collective action. Lean 4.37.1, standard library only.

Read the signatures before the proofs. The statements constrain decisions
under specified preferences, actions, beliefs and institutional rules.
They assign no motives, risk probabilities or ethical weights to real people.

Entry points
* Pause.any_chance_iff            When a tiny chance is enough
* Pause.gain_identity             How much safety a unilateral exit buys
* Pause.strict_feasibility        The shared constraint on victory probabilities
* Assurance.pact_unique_iff       Two parties and a binding fallback
* Quorum.implementation_iff       All pure equilibria under a threshold rule
* Mixed.mixed_failure             A sharp limit of the pure-strategy result
* Pause.recruitment_insufficient  Signatures versus enforcement
* Pause.ten_story                 One coherent ten-team example
* Externality.conflict_iff        Private choice and an explicit social benchmark

All numerical examples are hypothetical. The arithmetic is rational.
Run with    lean -DwarningAsError=true PauseIncentives.lean
-/

/-!
# Racing, unilateral exit and a reciprocal agreement

This file uses exact rationals. Algebraic identities hold even outside the
probability domain. The substantive feasibility results below require valid
probabilities, and the examples use them. No empirical payoffs are inferred.
-/

namespace Pause

def Prob (p : Rat) : Prop := 0 ≤ p ∧ p ≤ 1

/-- Probability p on x, with the remaining mass on y. -/
def mix (p x y : Rat) := p * x + (1 - p) * y

/-- A sure loss L versus a binary lottery. Equality gives a tie. -/
theorem binary_cutoff (p W L D : Rat) (h : D < W) :
    L < mix p W D ↔ (L - D) / (W - D) < p := by
  rw [Rat.div_lt_iff ((Rat.lt_iff_sub_pos _ _).mp h)]
  unfold mix
  grind

/-- The statement needs cardinal indifference between the bad outcomes. -/
theorem flat_floor (p W D : Rat) (h : D < W) :
    D < mix p W D ↔ 0 < p := by
  have hm : mix p W D = D + p * (W - D) := by unfold mix; grind
  rw [hm, ← Rat.mul_pos_iff_of_pos_right ((Rat.lt_iff_sub_pos _ _).mp h)]
  grind

/-- With a strict gap, some *positive* win probability is too small.
This refutes the inference from "both below my floor" to "any chance suffices". -/
theorem positive_chance_can_lose (W L D : Rat) (h₁ : D < L) (h₂ : L < W) :
    ∃ p : Rat, Prob p ∧ 0 < p ∧ mix p W D < L := by
  have hw : 0 < W - D := by grind
  let p := ((L - D) / 2) / (W - D)
  have hp : 0 < p := (Rat.lt_div_iff hw).mpr (by
    rw [Rat.lt_div_iff (by decide : (0 : Rat) < 2)]
    grind)
  have h1 : p < 1 := (Rat.div_lt_iff hw).mpr (by
    rw [Rat.div_lt_iff (by decide : (0 : Rat) < 2)]
    grind)
  refine ⟨p, ⟨Rat.le_of_lt hp, Rat.le_of_lt h1⟩, hp, ?_⟩
  have he : p * (W - D) = (L - D) / 2 := Rat.div_mul_cancel (Rat.ne_of_gt hw)
  have hh : (L - D) / 2 < L - D := by
    rw [Rat.div_lt_iff (by decide : (0 : Rat) < 2)]
    grind
  unfold mix
  grind

/-- Exact behavioral meaning of a flat floor under the conventional ordering. -/
theorem any_chance_iff (W L D : Rat) (h₁ : D ≤ L) (h₂ : L < W) :
    (∀ p, Prob p → 0 < p → L < mix p W D) ↔ L = D := by
  constructor
  · intro h
    rcases Rat.le_iff_lt_or_eq.mp h₁ with hlt | heq
    · obtain ⟨p,hp,hs,hlose⟩ := positive_chance_can_lose W L D hlt h₂
      have hwin := h p hp hs
      exact False.elim (Rat.not_le.mpr hwin (Rat.le_of_lt hlose))
    · exact heq.symm
  · intro he p _ hp
    subst L
    exact (flat_floor p W D h₂).mpr hp

/-- Reversing the conventional ordering matters. If defeat is worse than
death, a chance of death can itself make the lottery preferable to defeat.
This is a preference comparison, not a claim about anyone's actual values. -/
theorem loss_worse_than_disaster (W L D : Rat) (h : L < D) :
    L < mix 0 W D := by
  unfold mix
  grind

/-- If every other option earns at most the bad payoff, a strictly positive
chance of a better outcome makes one action uniquely best among them.
The comparison works for any action set, not necessarily a binary choice. -/
theorem only_acceptable_route {A : Type} (u : A → Rat) (a : A)
    (p W D : Rat) (hp : 0 < p) (hw : D < W) (ha : u a = mix p W D)
    (hothers : ∀ b, b ≠ a → u b ≤ D) :
    ∀ b, b ≠ a → u b < u a := by
  intro b hb
  have h1 := hothers b hb
  have h2 := (flat_floor p W D hw).mpr hp
  grind

/-- More general than the binary lottery. A team can survive and lose.
cost is the net fixed cost of racing relative to exit, in utility units.
exitRisk is the counterfactual catastrophe probability if this team exits alone. -/
structure Team where
  win : Rat
  lose : Rat
  doom : Rat
  exitRisk : Rat
  cost : Rat

def race (t : Team) (d p : Rat) : Rat :=
  p * t.win + (1 - d - p) * t.lose + d * t.doom - t.cost

def exitEU (t : Team) : Rat := mix t.exitRisk t.doom t.lose

def gain (t : Team) (d p : Rat) := race t d p - exitEU t

/-- The unilateral risk difference is signed. An exit might increase risk. -/
theorem gain_identity (t : Team) (d p : Rat) :
    gain t d p =
      p * (t.win - t.lose) - (d - t.exitRisk) * (t.lose - t.doom) - t.cost := by
  unfold gain race exitEU mix
  grind

/-- The point at which a team is indifferent. It can be negative or above one. -/
def cutoff (t : Team) (d : Rat) :=
  ((d - t.exitRisk) * (t.lose - t.doom) + t.cost) / (t.win - t.lose)

theorem race_iff (t : Team) (d p : Rat) (hw : t.lose < t.win) :
    exitEU t < race t d p ↔ cutoff t d < p := by
  rw [Rat.lt_iff_sub_pos, ← gain, gain_identity]
  unfold cutoff
  rw [Rat.div_lt_iff ((Rat.lt_iff_sub_pos _ _).mp hw)]
  grind

theorem weak_race_iff (t : Team) (d p : Rat) (hw : t.lose < t.win) :
    exitEU t ≤ race t d p ↔ cutoff t d ≤ p := by
  have he : cutoff t d * (t.win - t.lose) =
      (d - t.exitRisk) * (t.lose - t.doom) + t.cost :=
    Rat.div_mul_cancel (Rat.ne_of_gt ((Rat.lt_iff_sub_pos _ _).mp hw))
  rw [Rat.le_iff_sub_nonneg, ← gain, gain_identity, ← Rat.not_lt (a := p) (b := cutoff t d),
    ← Rat.mul_lt_mul_right ((Rat.lt_iff_sub_pos _ _).mp hw), he]
  grind

/-- Shifting forecast mass from rival victory to disaster in both branches
changes neither the expected-utility difference nor the action it favors. -/
theorem common_shift (t : Team) (d p s : Rat) :
    gain { t with exitRisk := t.exitRisk + s } (d + s) p = gain t d p := by
  rw [gain_identity, gain_identity]
  dsimp
  grind

/-- The direction reverses when revised forecasts increase the risk of
standing down more than the risk of continuing. Own win probability is fixed. -/
theorem exit_risk_rises_more (t : Team) (d p a b : Rat)
    (hl : t.doom < t.lose) (h : a < b) :
    gain t d p < gain { t with exitRisk := t.exitRisk + b } (d + a) p := by
  have hm := Rat.mul_lt_mul_of_pos_right h ((Rat.lt_iff_sub_pos _ _).mp hl)
  rw [gain_identity, gain_identity]
  dsimp
  grind

/-- With no cost and no marginal safety effect, even arbitrarily severe
disaster disutility does not imply an incentive to exit. -/
theorem no_marginal_effect (t : Team) (p : Rat)
    (hp : 0 < p) (h : t.lose < t.win) (hc : t.cost = 0) :
    exitEU t < race t t.exitRisk p := by
  rw [Rat.lt_iff_sub_pos, ← gain, gain_identity, hc]
  have hpos := Rat.mul_pos hp ((Rat.lt_iff_sub_pos _ _).mp h)
  grind

/-- Same observable choice under a flat floor and a steep one.
Both worlds have the same all-race risk and own victory probability. -/
theorem observational_equivalence :
    let flat : Team := ⟨1, 0, 0, 0, 0⟩
    let steep : Team := ⟨1, 0, -100, 89999/100000, 0⟩
    flat.lose = flat.doom ∧ steep.lose - steep.doom = 100 ∧
    exitEU flat < race flat (9/10) (1/100) ∧
    exitEU steep < race steep (9/10) (1/100) ∧
    race {steep with exitRisk := 0} (9/10) (1/100) < exitEU {steep with exitRisk := 0} := by
  decide +kernel

theorem binary_example :
    mix (1/10) 100 (-110) = -89 ∧
    (-100 : Rat) < mix (1/10) 100 (-110) ∧
    mix (1/100) 100 (-110) < -100 := by
  decide +kernel

end Pause

/-!
# Can every team simultaneously prefer to race?

Counterfactual exit risks are separate inputs. The all-race outcome is shared.
Every surviving world has exactly one winner. This model addresses best
responses at one profile, not a distribution of winners at every profile.
-/

namespace Pause
variable {n : Nat}

/-- Finite sum over the actual roster, including repeated *values*. -/
def total (f : Fin n → Rat) : Rat := (List.ofFn f).sum

private theorem split_total (f : Fin (n+1) → Rat) :
    total f = f 0 + total (fun i : Fin n => f i.succ) := by
  simp [total, List.ofFn_succ]

theorem total_const (n : Nat) (x : Rat) :
    total (fun _ : Fin n => x) = (n : Rat) * x := by
  induction n with
  | zero => simp [total]
  | succ n ih =>
    rw [split_total, ih]
    grind

private theorem add_uniform (f : Fin n → Rat) (x : Rat) :
    total (fun i => f i + x) = total f + (n : Rat) * x := by
  induction n with
  | zero => simp [total, Rat.add_zero]
  | succ n ih =>
    rw [split_total, split_total f, ih (fun i : Fin n => f i.succ)]
    grind

theorem total_mono {f g : Fin n → Rat} (h : ∀ i, f i ≤ g i) :
    total f ≤ total g := by
  induction n with
  | zero => simp [total]
  | succ n ih =>
    rw [split_total, split_total g]
    have h' := ih (f := fun i => f i.succ) (g := fun i => g i.succ) (fun i => h i.succ)
    have h0 := h 0
    grind

private theorem equal_terms {f g : Fin n → Rat} (h : ∀ i, f i ≤ g i)
    (he : total f = total g) : ∀ i, f i = g i := by
  induction n with
  | zero => exact fun i => Fin.elim0 i
  | succ n ih =>
    rw [split_total, split_total g] at he
    have h' : ∀ i : Fin n, f i.succ ≤ g i.succ := fun i => h i.succ
    have ht := total_mono (f := fun i => f i.succ) (g := fun i => g i.succ) h'
    have h0 := h 0
    rw [Fin.forall_fin_succ]
    exact ⟨by grind, ih (f := fun i => f i.succ) (g := fun i => g i.succ) h' (by grind)⟩

private theorem each_le_total {f : Fin n → Rat} (hf : ∀ i, 0 ≤ f i) :
    ∀ i, f i ≤ total f := by
  induction n with
  | zero => exact fun i => Fin.elim0 i
  | succ n ih =>
    rw [Fin.forall_fin_succ, split_total]
    have h' : ∀ i : Fin n, 0 ≤ f i.succ := fun i => hf i.succ
    have ht := total_mono (f := fun _ => 0) (g := fun i => f i.succ) h'
    rw [total_const, Rat.mul_zero] at ht
    have h0 := hf 0
    constructor
    · grind
    · intro i
      have hi := ih (f := fun j => f j.succ) h' i
      grind

/-- The nonnegative part of the individual threshold. -/
def need (t : Team) (d : Rat) := if cutoff t d < 0 then 0 else cutoff t d

def required (T : Fin n → Team) (d : Rat) := total (fun i => need (T i) d)

theorem need_bounds (t : Team) (d : Rat) :
    0 ≤ need t d ∧ cutoff t d ≤ need t d := by
  unfold need
  split <;> grind

/-- Only probabilities, never utilities, are summed across players. -/
def Allocation (d : Rat) (p : Fin n → Rat) : Prop :=
  Prob d ∧ (∀ i, 0 ≤ p i) ∧ total p = 1 - d

theorem valid_marginals {p : Fin n → Rat} {d : Rat} (h : Allocation d p) (i : Fin n) :
    Prob (p i) ∧ Prob (1 - d - p i) := by
  obtain ⟨⟨h0,h1⟩, hp, hsum⟩ := h
  have hm := each_le_total hp i
  have hi := hp i
  unfold Prob
  grind

structure Assumptions (T : Fin n → Team) (d : Rat) : Prop where
  roster : 0 < n
  risk : Prob d
  counterfactual : ∀ i, Prob (T i).exitRisk
  prize : ∀ i, (T i).lose < (T i).win

def StrictPossible (T : Fin n → Team) (d : Rat) :=
  ∃ p, Allocation d p ∧ ∀ i, exitEU (T i) < race (T i) d (p i)

def WeakPossible (T : Fin n → Team) (d : Rat) :=
  ∃ p, Allocation d p ∧ ∀ i, exitEU (T i) ≤ race (T i) d (p i)

/-- A constructive witness divides the remaining probability mass equally. -/
def slackShare (T : Fin n → Team) (d : Rat) := (1 - d - required T d) / (n : Rat)

def witness (T : Fin n → Team) (d : Rat) (i : Fin n) := need (T i) d + slackShare T d

variable {T : Fin n → Team} {d : Rat}

theorem witness_valid (h : Assumptions T d) (hb : required T d ≤ 1 - d) :
    Allocation d (witness T d) := by
  have hn := Rat.natCast_pos.mpr h.roster
  have he : slackShare T d * (n : Rat) = 1 - d - required T d :=
    Rat.div_mul_cancel (Rat.ne_of_gt hn)
  have hx : 0 ≤ slackShare T d := by
    rw [← Rat.not_lt, ← Rat.mul_lt_mul_right hn, he]
    grind
  refine ⟨h.risk, fun i => Rat.add_nonneg (need_bounds (T i) d).1 hx, ?_⟩
  unfold witness
  rw [add_uniform, Rat.mul_comm (n : Rat), he]
  unfold required
  grind

private theorem mandatory {p : Fin n → Rat} (h : Assumptions T d)
    (hp : Allocation d p) (hu : ∀ i, exitEU (T i) ≤ race (T i) d (p i)) :
    ∀ i, need (T i) d ≤ p i := by
  intro i
  have hi := (weak_race_iff _ _ _ (h.prize i)).mp (hu i)
  unfold need
  split
  · exact hp.2.1 i
  · exact hi

theorem weak_feasibility (h : Assumptions T d) :
    WeakPossible T d ↔ required T d ≤ 1 - d := by
  constructor
  · rintro ⟨p,hp,hu⟩
    rw [← hp.2.2]
    exact total_mono (mandatory h hp hu)
  · intro hb
    have hw := witness_valid h hb
    refine ⟨_, hw, fun i => (weak_race_iff _ _ _ (h.prize i)).mpr ?_⟩
    have hn := Rat.natCast_pos.mpr h.roster
    have hx : 0 ≤ slackShare T d := by
      unfold slackShare
      rw [← Rat.not_lt, Rat.div_lt_iff hn]
      grind
    have hi := (need_bounds (T i) d).2
    unfold witness
    grind

/-- At equality, any weakly rationalizing allocation is pinned down. -/
theorem boundary_unique (h : Assumptions T d) (hb : required T d = 1 - d)
    {p : Fin n → Rat} (hp : Allocation d p)
    (hu : ∀ i, exitEU (T i) ≤ race (T i) d (p i)) :
    ∀ i, need (T i) d = p i :=
  equal_terms (mandatory h hp hu) (hb.trans hp.2.2.symm)

/-- Exact test, including negative private thresholds. Positive survival
mass rules out allocating zero victory probability to every team. -/
theorem strict_feasibility (h : Assumptions T d) (hs : d < 1) :
    StrictPossible T d ↔ required T d < 1 - d := by
  constructor
  · rintro ⟨p,hp,hu⟩
    have hw := fun i => Rat.le_of_lt (hu i)
    have hb := (weak_feasibility h).mp ⟨p,hp,hw⟩
    apply Rat.lt_of_le_of_ne hb
    intro he
    have hz : p = (fun _ => 0) := by
      funext i
      have hi := (race_iff _ _ _ (h.prize i)).mp (hu i)
      have heq := boundary_unique h he hp hw i
      unfold need at heq
      split at heq <;> grind
    have hsum := hp.2.2
    rw [hz, total_const, Rat.mul_zero] at hsum
    grind
  · intro hb
    have hn := Rat.natCast_pos.mpr h.roster
    have hx : 0 < slackShare T d := by
      unfold slackShare
      rw [Rat.lt_div_iff hn]
      grind
    refine ⟨_, witness_valid h (Rat.le_of_lt hb), fun i =>
      (race_iff _ _ _ (h.prize i)).mpr ?_⟩
    have hi := (need_bounds (T i) d).2
    unfold witness
    grind

theorem zero_survival (h : Assumptions T 1) :
    StrictPossible T 1 ↔ ∀ i, cutoff (T i) 1 < 0 := by
  constructor
  · rintro ⟨p,hp,hu⟩ i
    have hi := (race_iff _ _ _ (h.prize i)).mp (hu i)
    have hm := each_le_total hp.2.1 i
    have he := hp.2.2
    grind
  · intro hc
    refine ⟨fun _ => 0, ⟨h.risk, fun _ => Rat.le_refl, ?_⟩,
      fun i => (race_iff _ _ _ (h.prize i)).mpr (hc i)⟩
    rw [total_const, Rat.mul_zero, Rat.sub_self]

/-- The example varies only the residual danger after one team exits. -/
def ten (r : Rat) : Fin 10 → Team := fun _ => ⟨100, -100, -110, r, 0⟩

private theorem ten_ok (r : Rat) (h : Prob r) : Assumptions (ten r) (9/10) :=
  ⟨by decide, by unfold Prob; decide +kernel, fun _ => h, fun _ => by change (-100 : Rat) < 100; decide +kernel⟩

theorem ten_required (r : Rat) :
    required (ten r) (9/10) = 10 * need ⟨100, -100, -110, r, 0⟩ (9/10) := by
  unfold required ten
  rw [total_const]
  rfl

theorem ten_cases :
    ¬ WeakPossible (ten 0) (9/10) ∧
    WeakPossible (ten (7/10)) (9/10) ∧ ¬ StrictPossible (ten (7/10)) (9/10) ∧
    StrictPossible (ten (89/100)) (9/10) := by
  have hs : (9/10 : Rat) < 1 := by decide +kernel
  rw [weak_feasibility (ten_ok 0 (by unfold Prob; decide +kernel)),
    weak_feasibility (ten_ok (7/10) (by unfold Prob; decide +kernel)),
    strict_feasibility (ten_ok (7/10) (by unfold Prob; decide +kernel)) hs,
    strict_feasibility (ten_ok (89/100) (by unfold Prob; decide +kernel)) hs,
    ten_required, ten_required, ten_required]
  decide +kernel

end Pause

/-!
# Two independent decisions to pause

Each side has its own rational utilities. In the direct game, joining means pausing
unilaterally. In the pact game, joining means signing a binding offer that activates
only with both signatures. The difference between these two actions is substantive.

Only pure, simultaneous choices are modeled. Enforcement, funding and effects on
outsiders are separate questions. All numerical inputs below are illustrative.
-/

namespace Assurance

inductive Move where
  | race
  | join
  deriving DecidableEq, Repr

open Move

def other : Move → Move
  | race => join
  | join => race

/-- The first argument is always the actor's own move. -/
abbrev Payoff := Move → Move → Rat

/-- With two moves there is exactly one unilateral alternative per side. -/
def Nash (a b : Payoff) (x y : Move) : Prop :=
  a (other x) y ≤ a x y ∧ b (other y) x ≤ b y x

def StrictNash (a b : Payoff) (x y : Move) : Prop :=
  a (other x) y < a x y ∧ b (other y) x < b y x

def StrictlyDominant (u : Payoff) (x : Move) : Prop :=
  ∀ y, u (other x) y < u x y

def WeaklyDominant (u : Payoff) (x : Move) : Prop :=
  (∀ y, u (other x) y ≤ u x y) ∧ (∃ y, u (other x) y < u x y)

def UniqueStrict (a b : Payoff) (x y : Move) : Prop :=
  StrictNash a b x y ∧ (∀ s t, Nash a b s t → s = x ∧ t = y)

theorem strict_implies_nash {a b : Payoff} {x y : Move} (h : StrictNash a b x y) :
    Nash a b x y :=
  ⟨Rat.le_of_lt h.1, Rat.le_of_lt h.2⟩

private theorem play_dominant {u : Payoff} {best x y : Move}
    (h : StrictlyDominant u best) (hn : u (other x) y ≤ u x y) : x = best := by
  have hb := h y
  cases x <;> cases best <;> first | rfl | exact False.elim (Rat.not_le.mpr hb hn)

theorem dominant_unique {a b : Payoff} {x y : Move}
    (ha : StrictlyDominant a x) (hb : StrictlyDominant b y) :
    UniqueStrict a b x y := by
  exact ⟨⟨ha y, hb x⟩, fun _ _ h => ⟨play_dominant ha h.1, play_dominant hb h.2⟩⟩

/-- One side's valuations, before any transfer. -/
structure Values where
  mutualPause : Rat
  mutualRace : Rat
  pauseAlone : Rat
  raceAlone : Rat

def direct (v : Values) : Payoff
  | join, join => v.mutualPause
  | join, race => v.pauseAlone
  | race, join => v.raceAlone
  | race, race => v.mutualRace

/-- Both strictly prefer mutual pause to mutual race. -/
def PreferPause (a b : Values) : Prop :=
  a.mutualRace < a.mutualPause ∧ b.mutualRace < b.mutualPause

/-- A lone pause is costly. A unilateral defection is unattractive. -/
def Coordination (v : Values) : Prop :=
  v.pauseAlone < v.mutualRace ∧ v.raceAlone < v.mutualPause

/-- Even under unanimous preference, both outcomes can be strict equilibria. -/
theorem direct_coordination {a b : Values} (h : PreferPause a b)
    (ha : Coordination a) (hb : Coordination b) :
    (direct a race race < direct a join join ∧ direct b race race < direct b join join) ∧
    StrictNash (direct a) (direct b) race race ∧ StrictNash (direct a) (direct b) join join :=
  ⟨h, ⟨ha.1, hb.1⟩, ⟨ha.2, hb.2⟩⟩

/-- If defecting against a cooperator pays, expectations alone cannot fix this game. -/
theorem direct_race_dominates {v : Values} (hv : v.pauseAlone < v.mutualRace)
    (ht : v.mutualPause < v.raceAlone) :
    StrictlyDominant (direct v) race := by
  intro y
  cases y
  · exact hv
  · exact ht

theorem direct_dilemma {a b : Values} (h : PreferPause a b)
    (ha : a.pauseAlone < a.mutualRace) (ta : a.mutualPause < a.raceAlone)
    (hb : b.pauseAlone < b.mutualRace) (tb : b.mutualPause < b.raceAlone) :
    (direct a race race < direct a join join ∧ direct b race race < direct b join join) ∧
    UniqueStrict (direct a) (direct b) race race :=
  ⟨h, dominant_unique (direct_race_dominates ha ta) (direct_race_dominates hb tb)⟩

/--
A binding conditional pact. Without two signatures, the parties both race.
A signer receives net utility `net` even when the pact fails to activate.
This may represent a cost (negative) or an externally funded benefit (positive).
-/
def pact (v : Values) (net : Rat) : Payoff
  | join, join => v.mutualPause + net
  | join, race => v.mutualRace + net
  | race, _ => v.mutualRace

theorem free_signature {v : Values} (h : v.mutualRace < v.mutualPause) :
    WeaklyDominant (pact v 0) join := by
  constructor
  · intro y
    cases y
    · simpa only [pact, other, Rat.add_zero] using (Rat.le_refl (a := v.mutualRace))
    · simpa only [pact, other, Rat.add_zero] using Rat.le_of_lt h
  · exact ⟨join, by simpa only [pact, other, Rat.add_zero] using h⟩

/-- The refusal equilibrium survives exactly when neither side gains by signing alone. -/
theorem pact_refusal_iff (a b : Values) (s t : Rat) :
    Nash (pact a s) (pact b t) race race ↔ s ≤ 0 ∧ t ≤ 0 := by
  simp only [Nash, other, pact]
  grind

/-- With free signatures, mutual refusal is weak and mutual signing is strict. -/
theorem free_pact {a b : Values} (h : PreferPause a b) :
    Nash (pact a 0) (pact b 0) race race ∧
    ¬ StrictNash (pact a 0) (pact b 0) race race ∧
    StrictNash (pact a 0) (pact b 0) join join := by
  obtain ⟨ha, hb⟩ := h
  simp only [Nash, StrictNash, other, pact, Rat.add_zero]
  grind

/-- Even a small signing cost can restore *strict* mutual refusal. -/
theorem costly_pact {a b : Values} {s t : Rat} (hs : s < 0) (ht : t < 0)
    (ha : a.mutualRace < a.mutualPause + s) (hb : b.mutualRace < b.mutualPause + t) :
    StrictNash (pact a s) (pact b t) race race ∧
    StrictNash (pact a s) (pact b t) join join := by
  simp only [StrictNash, other, pact]
  grind

theorem paid_signature {v : Values} {s : Rat} (h : v.mutualRace < v.mutualPause)
    (hs : 0 < s) : StrictlyDominant (pact v s) join := by
  intro y
  cases y <;> simp only [pact, other] <;> grind

/-- A positive net return to signing on both sides selects a single pure equilibrium. -/
theorem paid_pact {a b : Values} {s t : Rat} (h : PreferPause a b)
    (hs : 0 < s) (ht : 0 < t) :
    UniqueStrict (pact a s) (pact b t) join join :=
  dominant_unique (paid_signature h.1 hs) (paid_signature h.2 ht)

/--
Exact implementation test. Both must strictly gain when the other signs.
Only one needs to strictly gain from signing alone. The other can even pay a fee.
This characterizes uniqueness among pure equilibria with strict mutual signing.
-/
theorem pact_unique_iff (a b : Values) (s t : Rat) :
    UniqueStrict (pact a s) (pact b t) join join ↔
      (a.mutualRace < a.mutualPause + s ∧ b.mutualRace < b.mutualPause + t) ∧
      (0 < s ∨ 0 < t) := by
  constructor
  · intro h
    refine ⟨h.1, ?_⟩
    have hn : ¬ Nash (pact a s) (pact b t) race race := by
      intro hr
      have impossible := (h.2 race race hr).1
      cases impossible
    rw [pact_refusal_iff] at hn
    grind
  · rintro ⟨h, hx⟩
    refine ⟨h, ?_⟩
    intro x y hn
    cases x <;> cases y
    · rw [pact_refusal_iff] at hn
      grind
    · exact False.elim (Rat.not_le.mpr h.1 hn.1)
    · exact False.elim (Rat.not_le.mpr h.2 hn.2)
    · exact ⟨rfl, rfl⟩

section Examples

/-- Tuple order is (mutual pause, mutual race, pause alone, race alone). -/
def cautious : Values := ⟨8, 3, -5, 7⟩
def tempted : Values := ⟨8, 3, -5, 12⟩

theorem example_coordination :
    StrictNash (direct cautious) (direct cautious) race race ∧
    StrictNash (direct cautious) (direct cautious) join join :=
  (direct_coordination (a := cautious) (b := cautious)
    (by constructor <;> decide +kernel) (by constructor <;> decide +kernel)
    (by constructor <;> decide +kernel)).2

/-- Same two actors under direct choice and three treatments of signing costs. -/
theorem example_treatments :
    PreferPause tempted tempted ∧
    UniqueStrict (direct tempted) (direct tempted) race race ∧
    Nash (pact tempted 0) (pact tempted 0) race race ∧
    StrictNash (pact tempted (-1/1000)) (pact tempted (-1/1000)) race race ∧
    UniqueStrict (pact tempted (1/1000)) (pact tempted (1/1000)) join join := by
  have h : PreferPause tempted tempted := by constructor <;> decide +kernel
  refine ⟨h, (direct_dilemma h ?_ ?_ ?_ ?_).2, (free_pact h).1,
    (costly_pact (a := tempted) (b := tempted) (s := -1/1000) (t := -1/1000)
      ?_ ?_ ?_ ?_).1, paid_pact h ?_ ?_⟩
  all_goals decide +kernel

/-- The net benefits can even sum to zero in these common units. -/
theorem example_one_sided :
    UniqueStrict (pact tempted (1/1000)) (pact cautious (-1/1000)) join join := by
  rw [pact_unique_iff]
  decide +kernel

end Examples

end Assurance

/-!
# A threshold public good with costly support

A yes vote stands for any costly, observable act of support. Everyone gets B
if the threshold is met. Supporters pay C regardless of the result. Each
supporter receives F only on failure. These are utility differences, not a
proposal for payments to public officials. No institution is presumed to
have this voting rule. Players can differ in all three parameters.
-/

namespace Quorum

abbrev Profile (n : Nat) := Fin n → Bool
variable {n : Nat}

def tally (a : Profile n) : Nat := (List.ofFn a).countP id

def flip (a : Profile n) (i : Fin n) : Profile n :=
  fun j => if j = i then !(a j) else a j

@[simp] theorem flip_self (a : Profile n) (i : Fin n) : flip a i i = !(a i) := by
  simp [flip]

theorem tally_cons (a : Profile (n+1)) :
    tally a = tally (fun i : Fin n => a i.succ) + (a 0).toNat := by
  simp only [tally, List.ofFn_succ, List.countP_cons, id_eq]
  cases a 0 <;> simp

theorem tally_flip (a : Profile n) (i : Fin n) :
    tally (flip a i) + (a i).toNat = tally a + (!a i).toNat := by
  induction n with
  | zero => exact Fin.elim0 i
  | succ n ih =>
    cases i using Fin.cases with
    | zero =>
      rw [tally_cons, tally_cons a, flip_self]
      simp [flip, Fin.succ_ne_zero, Nat.add_comm, Nat.add_left_comm]
    | succ i =>
      have ht := ih (fun j : Fin n => a j.succ) i
      have he : (fun j : Fin n => flip a i.succ j.succ) =
          flip (fun j : Fin n => a j.succ) i := by
        funext j
        simp [flip]
      have hh : flip a i.succ 0 = a 0 := by simp [flip, Ne.symm (Fin.succ_ne_zero i)]
      rw [tally_cons, tally_cons a, he, hh]
      omega

theorem tally_mono {a b : Profile n} (h : ∀ i, a i = true → b i = true) :
    tally a ≤ tally b := by
  induction n with
  | zero => simp [tally]
  | succ n ih =>
    rw [tally_cons, tally_cons b]
    have ht := ih (a := fun j => a j.succ) (b := fun j => b j.succ) (fun j => h j.succ)
    have h0 := h 0
    cases ha : a 0 <;> cases hb : b 0 <;> simp [ha, hb] at h0 ⊢ <;> omega

theorem empty_count : tally (fun _ : Fin n => false) = 0 := by
  induction n with
  | zero => simp [tally]
  | succ n ih => rw [tally_cons, ih]; rfl

theorem full_count : tally (fun _ : Fin n => true) = n := by
  induction n with
  | zero => simp [tally]
  | succ n ih => rw [tally_cons, ih]; rfl

theorem some_yes {a : Profile n} (h : 0 < tally a) : ∃ i, a i = true := by
  apply Classical.byContradiction
  intro hc
  have he : a = fun _ => false := by
    funext i
    cases ha : a i
    · rfl
    · exact False.elim (hc ⟨i,ha⟩)
  rw [he, empty_count] at h
  omega

theorem some_no {a : Profile n} (h : tally a < n) : ∃ i, a i = false := by
  apply Classical.byContradiction
  intro hc
  have he : a = fun _ => true := by
    funext i
    cases ha : a i
    · exact False.elim (hc ⟨i,ha⟩)
    · rfl
  rw [he, full_count] at h
  omega

theorem feasible_count {k : Nat} (h : k ≤ n) : ∃ a : Profile n, tally a = k := by
  induction k with
  | zero => exact ⟨_,empty_count⟩
  | succ k ih =>
    obtain ⟨a,ha⟩ := ih (by omega)
    obtain ⟨i,hi⟩ := some_no (a := a) (by omega)
    refine ⟨flip a i, ?_⟩
    have hf := tally_flip a i
    simp [hi] at hf
    omega

structure Rule (n : Nat) where
  k : Nat
  benefit : Fin n → Rat
  cost : Fin n → Rat
  fallback : Fin n → Rat

structure Regular (g : Rule n) : Prop where
  quorum : 2 ≤ g.k
  attainable : g.k ≤ n
  costly : ∀ i, 0 < g.cost i
  worthwhile : ∀ i, g.cost i < g.benefit i

def payoff (g : Rule n) (a : Profile n) (i : Fin n) : Rat :=
  if g.k ≤ tally a then
    if a i then g.benefit i - g.cost i else g.benefit i
  else
    if a i then g.fallback i - g.cost i else 0

def Nash (g : Rule n) (a : Profile n) :=
  ∀ i, payoff g (flip a i) i ≤ payoff g a i

def Strict (g : Rule n) (a : Profile n) :=
  ∀ i, payoff g (flip a i) i < payoff g a i

def seed (g : Rule n) : Profile n := fun i => decide (g.cost i < g.fallback i)

variable {g : Rule n} {a : Profile n}

theorem exactly_enough (h : Regular g) (ha : tally a = g.k) : Strict g a := by
  intro i
  have hf := tally_flip a i
  have hc := h.costly i
  have hb := h.worthwhile i
  cases hi : a i <;> simp [hi, ha] at hf
  · have hp : g.k ≤ tally (flip a i) := by omega
    simp [payoff, hp, ha, hi]
    grind
  · have hp : ¬ g.k ≤ tally (flip a i) := by omega
    simp [payoff, hp, ha, hi]
    grind

theorem success_exists (h : Regular g) :
    ∃ a, Strict g a ∧ tally a = g.k ∧
      ∀ i, payoff g (fun _ => false) i < payoff g a i := by
  obtain ⟨a,ha⟩ := feasible_count h.attainable
  refine ⟨a, exactly_enough h ha, ha, ?_⟩
  intro i
  have hk : ¬g.k ≤ 0 := by have := h.quorum; omega
  have hc := h.costly i
  have hb := h.worthwhile i
  cases hi : a i <;> simp [payoff, empty_count, ha, hk, hi] <;> grind

/-- Excess supporters prefer to free ride. With exactly k-1 supporters
there is an outsider who can profitably complete the quorum. -/
theorem nash_counts (h : Regular g) (ha : Nash g a) :
    tally a = g.k ∨ tally a + 1 < g.k := by
  by_cases hHigh : g.k < tally a
  · obtain ⟨i,hi⟩ := some_yes (a := a) (by omega)
    have hf := tally_flip a i
    simp [hi] at hf
    have hp : g.k ≤ tally (flip a i) := by omega
    have hs : g.k ≤ tally a := by omega
    have hn := ha i
    have hc := h.costly i
    simp [payoff, hi, hp, hs] at hn
    grind
  by_cases hNear : tally a + 1 = g.k
  · obtain ⟨i,hi⟩ := some_no (a := a) (by have := h.attainable; omega)
    have hf := tally_flip a i
    simp [hi] at hf
    have hp : g.k ≤ tally (flip a i) := by omega
    have hs : ¬g.k ≤ tally a := by omega
    have hn := ha i
    have hb := h.worthwhile i
    simp [payoff, hi, hp, hs] at hn
    grind
  omega

theorem failure_requires_seeds (h : Regular g) (ha : Nash g a) (hf : tally a < g.k) :
    tally (seed g) ≤ tally a := by
  have hd : tally a + 1 < g.k := (nash_counts h ha).resolve_left (by omega)
  apply tally_mono
  intro i hi
  simp [seed] at hi
  cases hx : a i
  · have ht := tally_flip a i
    simp [hx] at ht
    have hp : ¬g.k ≤ tally (flip a i) := by omega
    have hs : ¬g.k ≤ tally a := by omega
    have hn := ha i
    simp [payoff, hx, hp, hs] at hn
    grind
  · rfl

theorem failure_witness (g : Rule n) (hs : tally (seed g) + 1 < g.k) :
    Nash g (seed g) := by
  intro i
  have ht := tally_flip (seed g) i
  have hf : ¬g.k ≤ tally (seed g) := by omega
  cases hi : seed g i <;> simp [hi] at ht
  · have hp : ¬g.k ≤ tally (flip (seed g) i) := by omega
    simp [payoff, hi, hp, hf]
    simp [seed] at hi
    grind
  · have hp : ¬g.k ≤ tally (flip (seed g) i) := by omega
    simp [payoff, hi, hp, hf]
    simp [seed] at hi
    grind

/-- An exact minimum. A seed strictly benefits from support even on failure.
Ties do not count. The result concerns all pure Nash equilibria. -/
theorem implementation_iff (h : Regular g) :
    (∀ a, Nash g a → g.k ≤ tally a) ↔ g.k ≤ tally (seed g) + 1 := by
  constructor
  · intro impl
    by_cases hs : tally (seed g) + 1 < g.k
    · have := impl _ (failure_witness g hs)
      omega
    · omega
  · intro enough a ha
    by_cases hf : tally a < g.k
    · have h1 := failure_requires_seeds h ha hf
      have h2 := nash_counts h ha
      omega
    · omega

theorem refusal_strict (h : Regular g) (hF : ∀ i, g.fallback i < g.cost i) :
    Strict g (fun _ => false) := by
  intro i
  have ht := tally_flip (fun _ : Fin n => false) i
  simp [empty_count] at ht
  have hk := h.quorum
  have hi := hF i
  have hf : ¬g.k ≤ 0 := by omega
  have hp : ¬g.k ≤ tally (flip (fun _ => false) i) := by omega
  simp [payoff, hp, hf, empty_count]
  grind

end Quorum

/-!
# A boundary that matters for institution design

Three voters, two votes required. Every pure equilibrium passes. In an
independent fair-coin Nash equilibrium the policy fails half the time.
The calculation uses the actual profile payoff, not an assumed gain table.
-/

namespace Mixed

open Quorum

def exampleRule : Rule 3 := ⟨2, fun _ => 7, fun _ => 5, fun _ => 6⟩

theorem pure_passes : ∀ a, Nash exampleRule a → exampleRule.k ≤ tally a := by
  have h : Regular exampleRule := by
    constructor
    · exact Nat.le_refl _
    · exact (by decide : 2 ≤ 3)
    · exact fun _ => (by decide : (0 : Rat) < 5)
    · exact fun _ => (by decide : (5 : Rat) < 7)
  have hs : seed exampleRule = fun _ => true := by
    funext i
    change decide ((5 : Rat) < 6) = true
    decide +kernel
  rw [implementation_iff h, hs, full_count]
  exact (by decide : 2 ≤ 3 + 1)

/-- Iterated equal-weight averages. The nested order models three
independent fair coins. Each of the eight labeled profiles has weight 1/8. -/
def coin (f : Bool → Rat) := (f false + f true) / 2

def profile (x y z : Bool) : Profile 3 :=
  fun i => if i.val = 0 then x else if i.val = 1 then y else z

def average (f : Profile 3 → Rat) :=
  coin fun x => coin fun y => coin fun z => f (profile x y z)

def force (a : Profile 3) (i : Fin 3) (b : Bool) : Profile 3 :=
  fun j => if j = i then b else a j

def follow (g : Rule 3) (i : Fin 3) := average fun a => payoff g a i

def commit (g : Rule 3) (i : Fin 3) (b : Bool) :=
  average fun a => payoff g (force a i b) i

/-- A unilateral independent deviation can randomize with any rational q.
The other two players continue using fair coins. -/
def FairNash (g : Rule 3) : Prop :=
  ∀ i q, Pause.Prob q →
    Pause.mix q (commit g i true) (commit g i false) ≤ follow g i

def failureProbability (g : Rule 3) :=
  average fun a => if tally a < g.k then 1 else 0

set_option maxRecDepth 4096 in
theorem indifferent : ∀ i : Fin 3,
    follow exampleRule i = 7/4 ∧
    commit exampleRule i true = 7/4 ∧ commit exampleRule i false = 7/4 := by
  simp only [Fin.forall_fin_succ, Fin.forall_fin_zero, and_true]
  decide +kernel

theorem mixed_failure :
    (∀ a, Nash exampleRule a → exampleRule.k ≤ tally a) ∧
    FairNash exampleRule ∧ failureProbability exampleRule = 1/2 := by
  refine ⟨pure_passes, ?_, ?_⟩
  · intro i q _
    obtain ⟨hf,ht,hn⟩ := indifferent i
    rw [hf,ht,hn]
    unfold Pause.mix
    grind
  · decide +kernel

end Mixed

/-!
# Connecting expected payoffs to the strategic games

Models in this section use expected utility within each actor. No interpersonal
comparison follows from this. When q denotes a probability of being pivotal,
it is not the unconditional probability of the policy passing.
-/

namespace Pause

/-- A pivotal outcome improves utility by B. Otherwise the policy is
unchanged. The act of supporting it costs c even when it fails. -/
def supportGain (q B c : Rat) := mix q B 0 - c

theorem pivotal_iff (q B c : Rat) (hB : 0 < B) :
    0 < supportGain q B c ↔ c / B < q := by
  rw [Rat.div_lt_iff hB]
  unfold supportGain mix
  grind

/-- A large policy benefit and low pivotality can rationalize costly inaction.
Units normalize the harm of the catastrophe to one. -/
theorem legislator_example :
    let B : Rat := 3/10 - 1/10
    let c : Rat := 1/5 * (1/100)
    B > c ∧ supportGain (1/200) B c = -1/1000 ∧ c / B = 1/100 := by
  decide +kernel

/-- If a reciprocal deal activates, it is honored with conditional probability e.
B is the gain over the race if honored, H the loss below it if breached.
q is the probability the other required signatures arrive. Nonactivation
restores the race payoff, apart from the cost c of having signed. -/
def signedGain (q e B H c : Rat) := mix q (mix e B (-H)) 0 - c

theorem signing_iff (q e B H c : Rat) :
    0 < signedGain q e B H c ↔ c < q * (e * (B + H) - H) := by
  unfold signedGain mix
  grind

/-- Even certain activation may be unattractive. This threshold concerns
enforcement conditional on activation, not the probability of others signing. -/
theorem enforcement_cutoff (e B H c : Rat) (h : 0 < B + H) :
    0 < signedGain 1 e B H c ↔ (H + c) / (B + H) < e := by
  rw [signing_iff, Rat.div_lt_iff h]
  grind

/-- A failure of the enforcement test cannot be fixed by recruiting
more signers when signing itself is costly or free. -/
theorem recruitment_insufficient (q e B H c : Rat) (hq : Prob q)
    (hc : 0 ≤ c) (h : 0 < B + H) (he : e ≤ (H + c) / (B + H)) :
    signedGain q e B H c ≤ 0 := by
  have h1 : ¬ 0 < signedGain 1 e B H c := by
    rw [enforcement_cutoff e B H c h]
    exact Rat.not_lt.mpr he
  rw [signing_iff] at h1
  have hu : e * (B + H) - H ≤ c := by grind
  have h2 := Rat.mul_le_mul_of_nonneg_left hu hq.1
  have h3 := Rat.mul_le_mul_of_nonneg_right hq.2 hc
  rw [← Rat.not_lt, signing_iff]
  grind

/-- Relate the expected-payoff calculation to the two-sided pact table.
The signer's fee is paid even when the other party does not sign. -/
theorem pact_gain (v : Assurance.Values) (q c : Rat) :
    let u := Assurance.pact v (-c)
    mix q (u .join .join) (u .join .race) - mix q (u .race .join) (u .race .race) =
    signedGain q 1 (v.mutualPause - v.mutualRace) 0 c := by
  simp only [Assurance.pact, signedGain, mix]
  grind

/-- The policy comparison is a separate normative input. Values are
expressed in a common unit chosen by the evaluator. The harms must be
additively separable. No probability independence is required. -/
def welfareGain (avoidedDoom addedTyranny doomLoss tyrannyLoss otherCost : Rat) :=
  avoidedDoom * doomLoss - addedTyranny * tyrannyLoss - otherCost

theorem welfare_iff (x y D T C : Rat) (ht : 0 < T) :
    0 < welfareGain x y D T C ↔ y < (x * D - C) / T := by
  rw [Rat.lt_div_iff ht]
  unfold welfareGain
  grind

theorem welfare_reversal :
    0 < welfareGain (1/10) (1/200) 1 10 0 ∧
    welfareGain (1/10) (1/50) 1 10 0 < 0 := by
  decide +kernel

/-- An integrated ten-team case. Team utility for an honored joint pause
is -90. The gross gain relative to the all-race outcome is 17 for each team.
A failure benefit of 2 goes to precisely the designated early supporters,
and only if the collective threshold is missed. -/
def tenRule (early : Fin 10 → Bool) : Quorum.Rule 10 where
  k := 10
  benefit i := -90 - race (ten (89/100) i) (9/10) (1/100)
  cost _ := 1
  fallback i := if early i then 2 else 0

private theorem ten_regular (early : Fin 10 → Bool) : Quorum.Regular (tenRule early) := by
  constructor
  · exact (by decide : 2 ≤ 10)
  · exact Nat.le_refl _
  · exact fun _ => (by decide : (0 : Rat) < 1)
  · intro i
    change (1 : Rat) < -90 - race ⟨100,-100,-110,89/100,0⟩ (9/10) (1/100)
    decide +kernel

theorem ten_mechanism (early : Fin 10 → Bool) :
    (∀ a, Quorum.Nash (tenRule early) a → 10 ≤ Quorum.tally a) ↔
      9 ≤ Quorum.tally early := by
  have he : Quorum.seed (tenRule early) = early := by
    funext i
    change decide ((1 : Rat) < if early i then 2 else 0) = early i
    cases early i <;> decide +kernel
  have hm := Quorum.implementation_iff (ten_regular early)
  rw [he] at hm
  change (∀ a, Quorum.Nash (tenRule early) a → 10 ≤ Quorum.tally a) ↔
      10 ≤ Quorum.tally early + 1 at hm
  rw [hm]
  omega

/-- One coherent lottery, three distinct decisions. Each prefers racing to
unilateral exit. Costly support has a strict all-refusal equilibrium, and
unanimous participation strictly improves every team’s payoff. -/
theorem ten_story :
    let t : Team := ⟨100,-100,-110,89/100,0⟩
    let g := tenRule (fun _ => false)
    Allocation (9/10) (fun _ : Fin 10 => 1/100) ∧
    exitEU t = -1089/10 ∧ race t (9/10) (1/100) = -107 ∧
    exitEU t < race t (9/10) (1/100) ∧
    Quorum.Strict g (fun _ => false) ∧ Quorum.Strict g (fun _ => true) ∧
    ∀ i, Quorum.payoff g (fun _ => false) i < Quorum.payoff g (fun _ => true) i := by
  dsimp only
  refine ⟨⟨?_, fun _ => ?_, ?_⟩, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · unfold Prob; decide +kernel
  · exact (by decide +kernel : (0 : Rat) ≤ 1/100)
  · rw [total_const]; decide +kernel
  · decide +kernel
  · decide +kernel
  · decide +kernel
  · apply Quorum.refusal_strict (ten_regular _)
    intro i
    exact (by decide : (0 : Rat) < 1)
  · exact Quorum.exactly_enough (ten_regular _) Quorum.full_count
  · intro i
    rw [Quorum.payoff, Quorum.payoff, Quorum.empty_count, Quorum.full_count]
    change (0 : Rat) < -90 - race ⟨100,-100,-110,89/100,0⟩ (9/10) (1/100) - 1
    decide +kernel

end Pause

/-!
# A common test for the different constituencies

Compare two feasible actions. Label either of them the focal action. G is
the actor's own expected gain, H is the *additional* expected harm imposed
on others. Both use a stipulated common scale. The actor gives the latter
weight w. A benchmark evaluator gives it unit weight. This specification
must be defended empirically and ethically for each proposed application.
-/
namespace Externality

def margin (G H w : Rat) := G - w * H

theorem conflict_iff (G H w : Rat) (h : 0 < H) :
    (0 < margin G H w ∧ margin G H 1 < 0) ↔ w < G / H ∧ G < H := by
  rw [Rat.lt_div_iff h]
  unfold margin
  grind

/-- Every fractional weight leaves some private gain that creates a wedge.
The existence proof uses the midpoint between the two thresholds. -/
theorem possible_conflict (w H : Rat) (hw : w < 1) (hh : 0 < H) :
    ∃ G, 0 < margin G H w ∧ margin G H 1 < 0 := by
  have h := Rat.mul_lt_mul_of_pos_right hw hh
  refine ⟨(w * H + H) / 2, ?_⟩
  rw [conflict_iff _ _ _ hh, Rat.lt_div_iff hh,
    Rat.lt_div_iff (by decide : (0 : Rat) < 2), Rat.div_lt_iff (by decide : (0 : Rat) < 2)]
  grind

/-- When the action has no external effect, this mechanism cannot explain
a divergence. Mere asset ownership provides no causal estimate of H. -/
theorem no_spillover (G w : Rat) : margin G 0 w = margin G 0 1 := by
  unfold margin
  grind

/-- Specialization to a frontier team. H excludes any loss already counted
in the private payoff, avoiding a second charge for the same harm. -/
theorem race_conflict (t : Pause.Team) (d p H w : Rat) :
    (0 < margin (Pause.gain t d p) H w ∧ margin (Pause.gain t d p) H 1 < 0) ↔
      let g := p * (t.win - t.lose) - (d - t.exitRisk) * (t.lose - t.doom) - t.cost
      w * H < g ∧ g < H := by
  rw [Pause.gain_identity]
  unfold margin
  grind

end Externality
