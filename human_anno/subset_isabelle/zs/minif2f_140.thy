theory isabelle_140
imports Complex_Main
begin

definition f :: "real ⇒ real" where
  "f x = (if Rats x then abs (floor x) else (ceiling x)^2)"

lemma eval_sum:
  "f (root 3 (-8)) + f (-pi) + f (sqrt 50) + f (9/2) = 79"
  sorry

end