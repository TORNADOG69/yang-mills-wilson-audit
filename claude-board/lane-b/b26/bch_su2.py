# SU(2) BCH in rotation-vector units E(v) = exp(i v.sigma/2): E(x)E(y) = E(z). Numerical sup of the cubic remainder ratio.
import numpy as np
rng=np.random.default_rng(1)
def E(v):
    a=np.linalg.norm(v,axis=-1,keepdims=True)/2
    return np.concatenate([np.cos(a), np.sinc(a/np.pi)*v/2],axis=-1)   # quaternion (scalar, vector) with vector = sin(a) vhat
def qm(p,q):
    p0,pv=p[...,:1],p[...,1:]; q0,qv=q[...,:1],q[...,1:]
    return np.concatenate([p0*q0-(pv*qv).sum(-1,keepdims=True), p0*qv+q0*pv+np.cross(pv,qv)],axis=-1)
def L(q):
    s=np.clip(q[...,:1],-1,1); vn=np.linalg.norm(q[...,1:],axis=-1,keepdims=True)
    ang=2*np.arctan2(vn,s); return np.where(vn>0, ang*q[...,1:]/np.maximum(vn,1e-300), 0*q[...,1:])
for r in [0.05,0.1,0.2,0.5]:
    n=400000
    x=rng.standard_normal((n,3)); y=rng.standard_normal((n,3))
    x*= (r*rng.random((n,1))**0.5)/np.linalg.norm(x,axis=1,keepdims=True); y*=(r*rng.random((n,1))**0.5)/np.linalg.norm(y,axis=1,keepdims=True)
    z=L(qm(E(x),E(y)))
    for sgn in (+1,-1):
        R=z-x-y+sgn*0.5*np.cross(x,y)
        nx=np.linalg.norm(x,axis=1); ny=np.linalg.norm(y,axis=1)
        ratio=np.linalg.norm(R,axis=1)/(nx*ny*(nx+ny))
        print(f"r={r} sign {sgn:+d}: sup |z-x-y{'+' if sgn>0 else '-'}x*y/2|/(|x||y|(|x|+|y|)) = {ratio.max():.4f};  sup |z-x-y|/(|x||y|) = {(np.linalg.norm(z-x-y,axis=1)/(nx*ny)).max():.4f}")
