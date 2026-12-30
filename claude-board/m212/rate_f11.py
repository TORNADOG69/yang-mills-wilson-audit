# M212: leftover rate mu under Lane F's F11 closing condition (sec 1d), pieces without self-touching.
# KP with rate: e^{f} - 1 <= a, f = 48u^6 e^{12x}(1+a)^11 + 12[q - 4u'^6(1-3q)^12] r^10, r = u e^{2x}(1+a)^2/(u'(1-3q)^2) < 1, x = a + mu.
import math
from mpmath import besseli
U=lambda b: float(besseli(2,b)/besseli(1,b))
def ok(u,up,q,a,mu):
    x=a+mu; r=u*math.exp(2*x)*(1+a)**2/(up*(1-3*q)**2)
    if r>=1: return False
    f=48*u**6*math.exp(12*x)*(1+a)**11+12*(q-4*up**6*(1-3*q)**12)*r**10
    return math.exp(f)-1<=a
def mumax(u,table):
    best=(-1,None)
    for up,q in table:
        for ia in range(1,400):
            a=ia*2.5e-4
            lo,hi=0.0,0.2
            if not ok(u,up,q,a,0): continue
            for _ in range(40):
                mid=(lo+hi)/2
                if ok(u,up,q,a,mid): lo=mid
                else: hi=mid
            if lo>best[0]: best=(lo,(up,q,a))
    return best
MC=[(.28,.0021),(.30,.0033),(.32,.0052)]          # F11 / F9 Monte Carlo (N)
BOX=[(.25,.0041),(.26,.0058),(.27,.0085),(.28,.0129),(.30,.031)]  # F11 2(a): exact wired box, floating point (C)
for b in (1.0,):
    m=mumax(U(b),MC); print("beta %.2f, MC q (N): mu_max = %.4f at (u',q,a) = %s"%(b,m[0],m[1]))
for b in (0.70,0.75,0.80,0.84,0.86):
    m=mumax(U(b),BOX); print("beta %.2f, box q (C): mu_max = %.4f at %s"%(b,m[0],m[1]))
