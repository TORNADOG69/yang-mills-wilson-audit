# Toy showing that "conditional p per good step" times "unconditional z on bad sets"
# is not a valid product bound when the bad set is revealed after the good step.
# A = good step happens (P(A | past) = p). B = a later path site is bad, with P(B) = z exactly,
# but B is forced by A. Claimed bound P(A and B) <= p*z fails.
from fractions import Fraction as Fr
p, z = Fr(1, 10), Fr(1, 5)
q = (z - p) / (1 - p)            # P(B | not A), chosen so that P(B) = z
PB = p * 1 + (1 - p) * q
PAB = p * 1
print("P(B) =", PB, " P(A and B) =", PAB, " claimed bound p*z =", p * z)
print("valid fallback sqrt(P(A) P(B)) =", float((p * PB) ** 0.5))
