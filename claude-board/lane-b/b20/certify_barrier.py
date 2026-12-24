#!/usr/bin/env python3
"""Certify B(c) = 2 c_max + c_2nd + W(c) >= kappa * c_max on the Cartan chart |c_mu| <= pi (abelian valley), with
W(c) = sum_{q=+-1} sum_{k!=0} [omega(k+qc/K) - omega(k)], omega = K f(p), f = sqrt(sum 4 sin^2(p/2)).
Per-mode Hessian bound ||grad^2_p f|| <= 2/f (V), so ||grad^2_c W|| <= H := sum_{q,k} 2/(K f_min(k)), f_min over the chart (exact interval min).
Small |c|: W >= -H|c|^2/2 (W(0)=0, grad W(0)=0 by c -> -c). Boxes: second-order Taylor bound. Floating point (double), not interval arithmetic."""
import numpy as np, itertools, sys
K=int(sys.argv[1]); kappa=float(sys.argv[2]); w=float(sys.argv[3])
ks=2*np.pi*np.arange(K)/K; k=np.stack(np.meshgrid(ks,ks,ks,indexing='ij')).reshape(3,-1)[:,1:]
def comp_min(kmu,q):  # min over c in [-pi,pi] of 4 sin^2((kmu+q c/K)/2): p ranges over [kmu-pi/K, kmu+pi/K]
    lo=kmu-np.pi/K; hi=kmu+np.pi/K
    # nearest multiple of 2pi inside -> 0
    m=np.round(kmu/(2*np.pi))*2*np.pi
    inside=(lo<=m)&(m<=hi)
    return np.where(inside,0.0,np.minimum(4*np.sin(lo/2)**2,4*np.sin(hi/2)**2))
H=0.0
for q in (1,-1):
    fmin=np.sqrt(sum(comp_min(k[mu],q) for mu in range(3)))
    assert fmin.min()>0, "mode can vanish on chart"
    H+=(2/(K*fmin)).sum()
def Wg(c):
    c=np.asarray(c,float)[:,None]/K; Wv=0; g=np.zeros(3)
    for q in (1,-1):
        p=k+q*c; f=np.sqrt((4*np.sin(p/2)**2).sum(0)); f0=np.sqrt((4*np.sin(k/2)**2).sum(0))
        Wv+=K*(f-f0).sum(); g+=q*(np.sin(p)/f).sum(1)   # d/dc of K f(k+qc/K) = q * sin(p)/f
    return Wv,g
r0=1/(1.5*H)*(2-kappa)   # for c_max <= r0: B >= 2c_max - 1.5 H c_max^2 >= kappa c_max
print(f"K={K}: Hessian bound H = {H:.3f}; small-c region c_max <= {r0:.4f} certified analytically",flush=True)
n=int(np.ceil(np.pi/w)); centers=(np.arange(n)+0.5)*(np.pi/n); hw=np.pi/(2*n)
def check(lo,hi,depth=0):
    if not (hi[0]>=lo[1] and hi[1]>=lo[2]): return 0,1e9,0
    if hi.max()<=r0: return 0,1e9,0
    c0=(lo+hi)/2; hw=(hi-lo).max()/2
    Wv,g=Wg(c0); Wlo=Wv-np.abs(g).sum()*hw-0.5*H*3*hw*hw
    a=np.sort(np.abs(lo))[::-1]; m=2*a[0]+a[1]+Wlo-kappa*hi.max()
    if m>=0: return 0,m,1
    if depth>=8: return 1,m,1
    F=0;Wst=1e9;N=0
    for s in itertools.product((0,1),repeat=3):
        l2=lo+np.array(s)*(hi-lo)/2; h2=l2+(hi-lo)/2
        f,ww,nn=check(l2,h2,depth+1); F+=f; Wst=min(Wst,ww); N+=nn
    return F,Wst,N
fails=0; worst=1e9; nbox=0
for i,j,l in itertools.product(range(n),repeat=3):
    lo=np.array([i,j,l])*(np.pi/n); hi=lo+np.pi/n
    f,ww,nn=check(lo,hi); fails+=f; worst=min(worst,ww); nbox+=nn
print(f"  leaf boxes {nbox}: failures {fails}, worst certified margin {worst:+.4f}  -> {'CERTIFIED (double precision)' if fails==0 else 'NOT certified'}")
