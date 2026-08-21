import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Data.Nat.Basic
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Topology.Instances.Real
import Mathlib.Analysis.SpecificLimits.Normed

open Real

theorem sum_one_div_k_logk_p_diverges {p : ℝ} (hp : p ≤ 1) :
  ¬ Summable (λ k : ℕ, if k ≥ 2 then 1 / (k * (log k) ^ p) else 0) :=
sorry
