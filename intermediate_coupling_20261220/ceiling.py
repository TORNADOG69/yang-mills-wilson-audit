#!/usr/bin/env python3
"""GUESS-level ceilings for this route (IC.md §6). Uses h-only optimum loss c and the exact u(beta)."""
import mpmath as mp
def u(b): return mp.besseli(2,b)/mp.besseli(1,b)
def solve(f, lo, hi):
    for _ in range(100):
        m=(lo+hi)/2
        if f(m)>0: lo=m
        else: hi=m
    return lo
for name,c in (('this note (time-weighted, proved count)',3.1871),('hypothetical perfect count c=log(mu_Gamma), mu=6',mp.log(6)),('mu=10',mp.log(10))):
    for g in (3,4):
        # rate ceiling with the true signal rate m_true ~ 4 log(1/u):  2 g (log(1/u) - c) > 4 log(1/u)
        b=solve(lambda b: 2*g*(mp.log(1/u(b))-c)-4*mp.log(1/u(b)), mp.mpf('1e-12'), mp.mpf(10))
        print(f"{name}: g={g}: rate ceiling beta={mp.nstr(b,4)}")
    # expansion with no decay at all converges iff x=u e^0 ... i.e. u <= e^{-c}
    b=solve(lambda b: mp.e**(-c)-u(b), mp.mpf('1e-6'), mp.mpf(20))
    print(f"{name}: plain polymer expansion (tau=0) certified only for u(beta) <= e^-c: beta <= {mp.nstr(b,4)}")
print("u(2.2)=",mp.nstr(u(2.2),4)," u(2.6)=",mp.nstr(u(2.6),4))
