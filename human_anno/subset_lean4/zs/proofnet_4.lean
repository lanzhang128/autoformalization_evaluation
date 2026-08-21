import Mathlib.Analysis.Complex.CauchyIntegral
import Mathlib.Analysis.Complex.Function

open Complex Set

variable {Ω : Set ℂ} (φ : Ω → ℂ)

theorem holomorphic_linear_of_fixed_point_deriv_one
  (hΩ₁ : IsOpen Ω) (hΩ₂ : Bounded Ω)
  (hφ : HolomorphicOn ℂ φ Ω)
  (z₀ : ℂ) (hz₀ : z₀ ∈ Ω)
  (hfix : φ z₀ = z₀)
  (hderiv : deriv φ z₀ = 1) :
  ∃ (a b : ℂ), φ = (fun z ↦ a * z + b) :=
sorry
