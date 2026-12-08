"""Algebraic check of rate-optimal binary tilts; not a Wilson simulation."""
from math import e, log, log1p, sqrt
for beta in (10**6, 10**8, 10**10, 10**12):
    for d in (sqrt(beta), beta):
        # p=exp(-d), underflows harmlessly; log(p) stays exact.
        h = .1
        q = h / (2*d)
        kl = q*(log(q)+d)+(1-q)*log1p(-q)
        assert 0 < kl < h
        observed = q if d < beta else beta*q
        predicted = h/sqrt(beta) if d < beta else h
        assert abs(observed/predicted - .5)<1e-12
    q=log(beta)/beta
    lw=log(q)+sqrt(beta)
    assert q*lw < .02
    print(f'beta={beta:g}   KL<={q*lw:.5g}   log^1.5={q*lw**1.5:.5g}   log²={q*lw**2:.5g}   beta*q={beta*q:.5g}')
for i in range(10001):
    x=i/100
    assert x*x*e**(-x/2) <= 16/e**2 + 1e-13
