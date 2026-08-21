theory isabelle_209
imports Main "HOL-Number_Theory.Number_Theory"
begin

lemma sum_of_factors_sqrt196: 
  let ?n = nat (sqrt 196) in
  let ?factors = {d. d dvd ?n \<and> d > 0} in
  sum id ?factors = 24
  sorry

end