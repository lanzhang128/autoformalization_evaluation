import Mathlib.GroupTheory.Sylow

variable {G : Type*} [Group G] {p : ℕ} [Fact p.Prime]

theorem sylow_subgroup_of_supergroup {P H : Subgroup G}
  (hP : P ∈ Sylow p G) (hH : P ≤ H) :
  P ∈ Sylow p H :=
sorry
