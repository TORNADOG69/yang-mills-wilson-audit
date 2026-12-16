import cmath
import itertools
import math
import random

rng = random.Random(162026)
cap = (math.pi / 2) ** 12
largest = 0.0
count = 0
for depth in range(13):
    L = 2 ** depth
    cases = list(itertools.product((0, math.pi, -math.pi), repeat=4))
    cases += [[rng.uniform(-math.pi, math.pi) for _ in range(4)] for _ in range(256)]
    for k in cases:
        p = [v/L for v in k]
        g = [cmath.exp(1j*(L-1)*q/2)*math.sin(v/2)/(L*math.sin(q/2))
             if v else 1 for v, q in zip(k,p)]
        if L <= 32:
            for q,h in zip(p,g):
                assert abs(sum(cmath.exp(1j*q*s) for s in range(L))/L-h) < 1e-13
        assert min(map(abs,g)) >= 2/math.pi - 1e-14
        G = math.prod(g)
        x = [complex(rng.random(), rng.random()) for _ in k]
        a = [v/(L*G*h) for v,h in zip(x,g)]
        assert max(abs(L*G*h*b-v) for h,b,v in zip(g,a,x)) < 1e-13
        df = [cmath.exp(1j*q)-1 for q in p]
        dc = [cmath.exp(1j*q)-1 for q in k]
        A = W = 0.0
        for i,j in itertools.combinations(range(4),2):
            c = dc[i]*x[j]-dc[j]*x[i]
            f = L**2*(df[i]*a[j]-df[j]*a[i])
            assert abs(f-c/(G*g[i]*g[j])) < 5e-11
            A += abs(f)**2
            W += abs(c)**2
        assert A <= (cap + 1e-8)*W
        if W: largest = max(largest, A/W)
        count += 1
print(f"{count} modes passed, depths 0–12, largest trial ratio {largest:.9f}, cap {cap:.9f}")
