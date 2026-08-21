theory isabelle_242
imports Main
begin
theorem sum_k_times_binomial:
  fixes n :: nat
  assumes "n > 0"
  shows "(\<Sum>k=1..n. k * (n choose k)) = n * 2^(n - 1)"
  sorry

end