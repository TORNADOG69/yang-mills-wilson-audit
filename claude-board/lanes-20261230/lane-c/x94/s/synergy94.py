# Near alone and far alone reveal nothing about a signed (Z2-odd) source; jointly they do. Does it survive P -> infinity?
import sys; sys.path.insert(0,"<home>")
import numpy as np
from seq94b import softchain
mp=np.linalg.matrix_power
n=6; T,Om,sp=softchain(n,0.15); J=np.eye(n)[::-1]; perm=np.arange(n)[::-1]
rng=np.random.default_rng(3); f0=rng.normal(size=(n,n)); f0=f0-f0[np.ix_(perm,perm)]   # odd: f(Ja,Jb)=-f(a,b)
s,t1,t2=1,2,3
def joint(P,H):  # p[x,a,b,y] for x at s, a at t1, b at t2, y at H ; also y' at H+s
    Z=np.trace(mp(T,P))
    p=np.einsum('xa,ab,by,yx->xaby',mp(T,t1-s),mp(T,t2-t1),mp(T,H-t2),mp(T,P-H+s))/Z
    p2=np.einsum('xa,ab,by,yx->xaby',mp(T,t1-s),mp(T,t2-t1),mp(T,H+s-t2),mp(T,P-H))/Z  # far cut at H+s
    return p,p2
def stats(p,p2,f):
    px=p.sum((1,2,3)); py=p.sum((0,1,2)); pxy=p.sum((1,2)); pxy2=p2.sum((1,2)); py2=p2.sum((0,1,2))
    Ex=np.einsum('xaby,ab->x',p,f)/px; Ey=np.einsum('xaby,ab->y',p,f)/py; Exy=np.einsum('xaby,ab->xy',p,f)/pxy
    Exy2=np.einsum('xaby,ab->xy',p2,f)/pxy2; Ey2=np.einsum('xaby,ab->y',p2,f)/py2
    F=np.einsum('xaby,ab->',p,f*f)
    GI=(pxy*Exy**2).sum(); GC=(pxy2*Exy2**2).sum()
    return dict(F=F,Gx=(px*Ex**2).sum(),Gy=(py*Ey**2).sum(),Gy2=(py2*Ey2**2).sum(),GI=GI,GCp=GC,E=GI-GC)
def project(P,H):
    p,p2=joint(P,H)
    rows=[]
    for x in range(n): rows.append(p[x].sum(2).ravel())       # E[B 1{x_s=x}]
    for y in range(n): rows.append(p[:,:,:,y].sum(0).ravel()) # E[B 1{x_H=y}]
    for y in range(n): rows.append(p2[:,:,:,y].sum(0).ravel())# E[B 1{x_{H+s}=y}]
    A=np.array(rows); Q,_=np.linalg.qr(A.T,mode='reduced'); r=np.linalg.matrix_rank(A)
    U,S,Vt=np.linalg.svd(A); Nul=Vt[r:].T
    f=Nul@(Nul.T@f0.ravel()); f=f.reshape(n,n); f=(f-f[np.ix_(perm,perm)])/2   # keep odd
    return p,p2,f
print(' H   P   F       G_near  G_far   G_far2  G_joint/F  E_N/F    (f re-projected at each P)')
for H in [5,8,12,20,32,50,80]:
    P=2*(H-s); p,p2,f=project(P,H); st=stats(p,p2,f)
    print(f"{H:3d} {P:3d} {st['F']:.3e} {st['Gx']:.1e} {st['Gy']:.1e} {st['Gy2']:.1e} {st['GI']/st['F']:.3e} {st['E']/st['F']:.3e}")
# fixed f from H=5 kept, H grows: marginal info returns?
p,p2,fA=project(8,5)
print('fixed source from (P=8,H=5); H grows:')
for H in [5,8,12,20,32,50]:
    P=2*(H-s); p,p2=joint(P,H); st=stats(p,p2,fA)
    print(f"{H:3d} {P:3d} G_near/F={st['Gx']/st['F']:.2e} G_far/F={st['Gy']/st['F']:.2e} G_joint/F={st['GI']/st['F']:.3e} E_N/F={st['E']/st['F']:.3e}")
print('lambda_1',sp[1])
