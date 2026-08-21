import Mathlib.Analysis.Calculus.Deriv
import Mathlib.Topology.Basic
import Mathlib.Data.Real.Basic

open Set

theorem MVT_inequality
  (a : ℝ)
  (f : ℝ → ℝ)
  (h_diff : ∀ x ∈ Ioi a, DifferentiableAt ℝ f x)
  (h_diff2 : ∀ x ∈ Ioi a, DifferentiableAt ℝ (deriv f) x)
  (M0 M1 M2 : ℝ)
  (hM0 : ∀ x ∈ Ioi a, |f x| ≤ M0)
  (hM1 : ∀ x ∈ Ioi a, |deriv f x| ≤ M1)
  (hM2 : ∀ x ∈ Ioi a, |deriv (deriv f) x| ≤ M2)
  (hM0_sup : ∀ ε > 0, ∃ x ∈ Ioi a, M0 - ε < |f x|)
  (hM1_sup : ∀ ε > 0, ∃ x ∈ Ioi a, M1 - ε < |deriv f x|)
  (hM2_sup : ∀ ε > 0, ∃ x ∈ Ioi a, M2 - ε < |deriv (deriv f) x|) :
  M1^2 ≤ 4 * M0 * M2 :=
sorry
