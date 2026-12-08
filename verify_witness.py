from fractions import Fraction as Q
from math import prod, log

# The transfer-matrix nodes are x=exp(-E*r), with r=1 in these units.
N = 6
xs = [Q(i+1, 2*(N+1)) for i in range(N+1)]
soft = Q(99, 100)
weights = [Q(1, N+1)] * (N+1)
coeff = [prod((soft-y)/(x-y) for y in xs if y != x) for x in xs]
eps = min(w/(2*c) for w,c in zip(weights,coeff) if c > 0)
base = list(zip(xs, weights))
alt = [(x, w-eps*c) for x,w,c in zip(xs,weights,coeff)] + [(soft,eps)]
def moment(law, n):
    return sum(w*x**n for x,w in law)

assert all(w>0 for _,w in base+alt)
assert moment(base,0) == moment(alt,0) == 1
assert all(moment(base,k)==moment(alt,k) for k in range(N+1))
assert moment(base,N+1) != moment(alt,N+1)
print("Identical exact moments at t = 0,...,6.")
print("First difference at t = 7:",float(moment(alt,7)-moment(base,7)))
print("Weight of the soft state:",float(eps))
print("Gap energies:", -log(float(max(x for x,_ in base))), -log(float(soft)))
