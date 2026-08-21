import Mathlib.LinearAlgebra.Submodule.Basic

variable {K : Type*} [Field K]
variable {V : Type*} [AddCommGroup V] [Module K V]
variable (𝒮 : Set (Submodule K V))

theorem intersection_of_subspaces_is_subspace :
  Submodule K V :=
  ⋂₀ 𝒮
