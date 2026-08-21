import LinearAlgebra.Basic

variable {F : Type*} [Field F]
variable {V : Type*} [AddCommGroup V] [Module F V]
variable (S T : Module.End F V)

theorem nullspace_invariant_under_commuting
  (h_comm : S ∘ T = T ∘ S) (λ : F) :
  ∀ v ∈ LinearMap.ker (T - λ • LinearMap.id), S v ∈ LinearMap.ker (T - λ • LinearMap.id) :=
sorry
