"""Directed interval constants for the elementary 9-coordinate singlet gap proof.
Requires python-flint. The proof itself is in the accompanying Markdown.
"""
from flint import arb, ctx
ctx.prec=128
a1=-arb.airy_ai_zero(1)
a2=-arb.airy_ai_zero(2)
assert arb("2.338") < a1 < arb("2.339")
assert arb("4.087") < a2 < arb("4.089")
# Barta l>=1 bound and optimized Gaussian upper bound, no floating approximations
# k=(2187/64)^(1/3)>3.245; E_var=(27/8)*2^(1/3)<4.253.
from fractions import Fraction as F
assert F(2187,64) > F(3245,1000)**3
assert 2 < (F(4253,1000)*F(8,27))**3
L_radial= (2*arb("2.338")+arb("4.087"))/2
L_angular=(2*arb("3.245")+arb("2.338"))/2
assert L_radial > arb("4.381")
assert L_angular > L_radial
assert L_radial-arb("4.253") > arb("0.12")
print(a1,a2)
print("ALL PASS: reduced singlet gap > 0.12 (not full Yang-Mills)")
