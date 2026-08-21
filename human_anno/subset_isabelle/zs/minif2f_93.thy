theory isabelle_93
imports Main
begin
theorem
  fixes n :: int
  assumes "n ≥ 2"
    and "∀k. 0 ≤ k ∧ k ≤ sqrt (n / 3) ⟶ prime (k^2 + k + n)"
  shows "∀k. 0 ≤ k ∧ k ≤ n - 2 ⟶ prime (k^2 + k + n)"
  sorry

end