theory isabelle_82
imports Main
begin
theorem
  fixes x :: real
  assumes "0 ≤ x" "x ≤ 2 * pi"
  shows "2 * cos x ≤ abs (sqrt (1 + sin (2 * x)) - sqrt (1 - sin (2 * x))) ∧
         abs (sqrt (1 + sin (2 * x)) - sqrt (1 - sin (2 * x))) ≤ sqrt 2"

end