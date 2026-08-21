theory isabelle_64
imports Main "HOL-Number_Theory.Number_Theory"
begin

lemma four_primes_sum_prime:
  fixes A B :: nat
  assumes "prime A" "prime B" "prime (A - B)" "prime (A + B)"
    and "A > 0" "B > 0"
  shows "prime (A + B + (A - B) + A + B)"
sorry

end