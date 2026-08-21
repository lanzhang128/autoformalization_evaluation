theory isabelle_2
imports Main Rat
begin

lemma
  fixes x y z :: rat
  assumes "x > 0" "y > 0" "z > 0"
    and "x * y * z = 1"
    and "x + 1/z = 5"
    and "y + 1/x = 29"
  shows "let S = z + 1/y in S = 5/1 \<and> gcd 5 1 = 1"
    and "5 + 1 = 6"
  sorry

end