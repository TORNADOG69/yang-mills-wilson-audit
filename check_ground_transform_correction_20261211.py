"""Exact order-two SU(2) group-polynomial check. Requires SymPy."""
from itertools import product
import sympy as s

Q = s.Rational
f = s.symbols("f0:4")
a = s.symbols("a0:4")
b = s.symbols("b0:4")
all_vars = f + a + b
sphere = s.groebner([sum(x*x for x in t)-1 for t in (f,a,b)], *all_vars, domain=s.QQ)

def red(p):
    return sphere.reduce(s.expand(p))[1]

def cas(p, group):
    # For homogeneous degree d on S^3: D = (d(d+2) - r² Δ_R4)/2.
    out = 0
    for exps, value in s.Poly(p, *group).terms():
        degree = sum(exps)
        monomial = value * s.prod(x**n for x, n in zip(group, exps))
        laplace = sum(s.diff(monomial, x, 2) for x in group)
        out += (degree*(degree+2)*monomial - sum(x*x for x in group)*laplace)/2
    return red(out)

def h0(p):
    return cas(p,f)+3*cas(p,a)+3*cas(p,b)

# Fundamental traces tr(f a) and tr(f^-1 b) in quaternion coordinates.
P = 2*(f[0]*a[0]-sum(f[j]*a[j] for j in range(1,4)))
Qp = 2*sum(f[j]*b[j] for j in range(4))
PQ = s.expand(P*Qp)
assert all(h0(chi) == 6*chi for chi in (P,Qp))

# Extract the shared-edge constant by exact sphere second moments.
C0 = sum(s.diff(PQ,x,2) for x in f)/8
C1 = red(PQ-C0)
assert C0 == a[0]*b[0]-sum(a[j]*b[j] for j in range(1,4))
assert cas(C0,f) == 0
assert red(cas(C1,f)-4*C1) == 0

# Solve DΩ_pq = P Qp / 12 by an independent linear solve.
u,v=s.symbols("u v")
coeffs = s.Poly(s.expand(u*h0(C0)+v*h0(C1)-red(PQ)/12), *all_vars).coeffs()
ans=s.solve(coeffs,(u,v))
assert ans == {u:s.Rational(1,108), v:s.Rational(1,156)}
omega_pq=ans[u]*C0+ans[v]*C1
qa,qb,qf = cas(omega_pq,a),cas(omega_pq,b),cas(omega_pq,f)
# Derivatives on the three independent nonshared links of each face
# all act as the Casimir in its path-product variable (bi-invariance).
for wf, sa, sb in product((0,1,3), (0,1,3), (0,2,3)):
    S = 2*wf+sa+sb
    direct = wf*qf+sa*qa+sb*qb-S*PQ/96
    perimeter=2*C0
    prediction=(8*wf-S)*(PQ/1248-perimeter/468)
    assert red(direct-prediction)==0

# Repeated face: one loop product a, with four link Casimirs.
loop=2*a[0]
adjoint=loop**2-1
omega_pp=adjoint/(24*16)
assert red(4*cas(omega_pp,a)-(loop**2-1)/24)==0
for S in range(9):
    B2=S*cas(omega_pp,a)-S*loop**2/96
    assert red(B2+Q(S,96))==0

print("PASS: shared-edge spin projections, vacuum equation, 27 weights, repeated-face channel")
