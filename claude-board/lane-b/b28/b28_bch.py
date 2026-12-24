#!/usr/bin/env python3
"""B28: analytic SU(2) BCH bound (Lemma BCH2) and M48's closing inequality redone with it, in Arb (python-flint).
Lemma BCH2: for x, y in R^3 (rotation vectors, E(v) = exp(i v.sigma/2)) with |x|+|y| <= 2, E(x)E(y) = E(z) and
  |z - x - y| <= (1/2)|x||y| F(t),           F(t) = g(t/2) + 1.351 (t/2)   with t = |x|+|y|, g(s) = s/sin s,
  |z - x - y - (1/2) x cross y| <= (1/2)|x||y| (1.351 (t/2) + 0.189 (t/2)^2)   [cubic form]
where 1.351 >= 2*0.4254 + 1/2 and 0.4254 >= g'(1)."""
from flint import arb
import numpy as np
one=arb(1)
g=lambda s: s/s.sin()
gp1=(arb(1).sin()-arb(1).cos())/arb(1).sin()**2          # g'(1)
print("g'(1) =",gp1, " <= 0.4254:", gp1 < arb('0.4254'))
print("g(1) - 1 =",g(arb(1))-1, " <= 0.189:", g(arb(1))-1 < arb('0.189'))
def F(t):  # t = |x|+|y| <= 2 ;  g(s) <= 1 + 0.189 s^2 for s <= 1 (positive Taylor coefficients)
    s=t/2; return 1+arb('0.189')*s**2+arb('1.351')*s
# sanity: sample the lemma
rng=np.random.default_rng(3)
def E(v):
    a=np.linalg.norm(v,axis=-1,keepdims=True)/2; return np.concatenate([np.cos(a), np.sinc(a/np.pi)*v/2],axis=-1)
def qm(p,q):
    p0,pv=p[...,:1],p[...,1:]; q0,qv=q[...,:1],q[...,1:]
    return np.concatenate([p0*q0-(pv*qv).sum(-1,keepdims=True), p0*qv+q0*pv+np.cross(pv,qv)],axis=-1)
def Lg(q):
    s=np.clip(q[...,:1],-1,1); vn=np.linalg.norm(q[...,1:],axis=-1,keepdims=True); return 2*np.arctan2(vn,s)*q[...,1:]/np.maximum(vn,1e-300)
worst=0; worstc=0
for r in [0.05,0.2,0.5,1.0]:
    x=rng.standard_normal((300000,3)); y=rng.standard_normal((300000,3))
    x*=(r*rng.random((300000,1)))/np.linalg.norm(x,axis=1,keepdims=True); y*=(r*rng.random((300000,1)))/np.linalg.norm(y,axis=1,keepdims=True)
    z=Lg(qm(E(x),E(y))); nx=np.linalg.norm(x,axis=1); ny=np.linalg.norm(y,axis=1); t=nx+ny; s=t/2
    Ff=1+0.189*s**2+1.351*s
    ratio=np.linalg.norm(z-x-y,axis=1)/(0.5*nx*ny*Ff); worst=max(worst,ratio.max())
    rc=np.linalg.norm(z-x-y-0.5*np.cross(x,y),axis=1)/(0.5*nx*ny*(1.351*s+0.189*s**2)); worstc=max(worstc,rc.max())
print(f"sampled max of |z-x-y| / bound = {worst:.4f} (must be <= 1);  cubic form: {worstc:.4f}")
# M48 closing inequality: C = 12*Ftot, uniqueness needs  s*r < lam/C - r  (s = Stab factor), i.e. r < lam/((1+s) C)
def closes(r,s,lam):
    r=arb(r); s=arb(s); lam=arb(lam)
    F1=F((1+s)*r)                 # first factor pair (p, a): |p|+|a| <= (s+1) r
    F2=F((1+2*s)*r + s*r*r*F1/2)  # second pair (z1, q): |z1|+|q| <= |p|+|a|+|q| + (1/2)|p||a|F1 <= (1+2s) r + (s/2) r^2 F1
    Ftot=F2*(1+s*r*F1/2)
    C=12*Ftot
    return Ftot, lam/((1+s)*C), r < lam/((1+s)*C)
lam_tw=8*(arb.pi()/8).sin()**2; lam_un=min(arb(1),4*(arb.pi()/8).sin()**2)
for name,r,s,lam in [("twisted (main's chart), K=4",'0.022','2.7',lam_tw),("twisted at M48's 0.0244",'0.0244','2.7',lam_tw),
                     ("untwisted (B20), K=4",'0.009','3.88',lam_un),("untwisted at B20's old 0.0100",'0.0100','3.88',lam_un)]:
    Ft,b,ok=closes(r,s,lam)
    print(f"{name}: r={r}, Ftot={float(Ft.mid()):.5f}, needs r < {float(b.mid()):.5f}  ->  {'CLOSES' if ok else 'FAILS'}")
