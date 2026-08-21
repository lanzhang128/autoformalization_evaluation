theory isabelle_147
imports
  Complex_Main
begin

theorem mathd_algebra_405:
  fixes x :: nat
  assumes h0 : "0 < x"
    and h1 : "x ^ 2 + 4 * x + 4 < 20"
  shows "x = 1 \<or> x = 2"
sorry

end