# M216: M212's box-q rate with the unbranched spin-1 junction factor h(beta) added (x -> x + h on every link of a fundamental piece).
import math, sys
sys.path.insert(0,'../m212'); 
from mpmath import besseli
U=lambda b: float(besseli(2,b)/besseli(1,b)); U1=lambda b: float(besseli(3,b)/besseli(1,b))
def ysol(x):
    y=0.0
    for _ in range(20000):
        yn=x*(1+5*y)**3
        if yn>1: return float('inf')
        if abs(yn-y)<1e-15: return yn
        y=yn
    return y
def h(b):
    y=ysol(U1(b)); c=12*y
    return 3*c**4/(1-c) if c<1 else float('inf')
def ok(u,up,q,a,x):
    r=u*math.exp(2*x)*(1+a)**2/(up*(1-3*q)**2)
    if r>=1: return False
    f=48*u**6*math.exp(12*x)*(1+a)**11+12*(q-4*up**6*(1-3*q)**12)*r**10
    return math.exp(f)-1<=a
BOX=[(.25,.0041),(.26,.0058),(.27,.0085),(.28,.0129)]
for b in (0.55,0.6,0.65,0.7,0.75,0.8):
    hb=h(b); best=-1
    for up,q in BOX:
        for ia in range(1,400):
            a=ia*2.5e-4; lo,hi=0.0,0.3
            if not ok(U(b),up,q,a,a+hb): continue
            for _ in range(40):
                mid=(lo+hi)/2
                if ok(U(b),up,q,a,a+hb+mid): lo=mid
                else: hi=mid
            best=max(best,lo)
    print("beta %.2f: junction h = %.4g, rate with box q and junctions = %s"%(b,hb,"%.4f"%best if best>=0 else "does not close"))
