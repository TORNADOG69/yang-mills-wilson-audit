# X94 (a)-(e): finite chain. Is E_N (far-move loss) the near book term E[(1-a/b)vv]?
# Geometry (E13 reading): near cut s, far cut H; C0=(0,H) near moved out by s; C'=(s,H+s) far moved out by s.
# Sources B_i = O at t_i = t0 + i*delta, delta = 2s, inside (s,H). d = s.
# Conv A: P_A = 2(H-s): I balanced (Dot section 1 setting, x at s, y at H). Conv E: P_E = 2H: C0, C' balanced.
import numpy as np
mp=np.linalg.matrix_power
rng=np.random.default_rng(94)
def chain(n,sym=True):
    A=rng.random((n,n))+0.05; T=A@A.T
    if sym:  # Z2 symmetry J: reverse order of states
        J=np.eye(n)[::-1]; T=T+J@T@J
    T/=np.linalg.eigvalsh(T)[-1]; ev,U=np.linalg.eigh(T); Om=U[:,-1]*np.sign(U[:,-1].sum())
    return T,Om
def gram(T,P,c1,c2,srcs):
    """srcs: list of kernels K_i from c1 to c2 (arm length c2-c1) with insertions. Periodic period P."""
    l=c2-c1; Z=np.trace(mp(T,P)); Kl=mp(T,l); Kr=mp(T,P-l)
    G=np.array([[ (Mi*Mj*Kr.T/Kl).sum()/Z for Mj in srcs] for Mi in srcs]); return G
def ker(T,c1,c2,times,o):
    return [mp(T,t-c1)@np.diag(o)@mp(T,c2-t) for t in times]
def run(T,o,s,H,t0,N,verbose=False):
    d=s; delta=2*s; times=[t0+i*delta for i in range(N)]; assert times[0]>s and times[-1]<H
    out={}
    for name,P in (('A',2*(H-s)),('E',2*H)):
        GI=gram(T,P,s,H,ker(T,s,H,times,o)); GC0=gram(T,P,0,H,ker(T,0,H,times,o)); GCp=gram(T,P,s,H+s,ker(T,s,H+s,times,o))
        out[name]=dict(P=P,GI=GI,GC0=GC0,GCp=GCp,D=GI-GC0,E=GI-GCp,ML=GCp-GC0)
    # Dot section 1 in conv A: x at s, y at H, H_D=H-s, d=s, P=2H_D
    PA=out['A']['P']; Z=np.trace(mp(T,PA)); R=np.trace(mp(T,PA+2*d))/Z; n=len(o)
    Ms=ker(T,s,H,times,o)
    Lnear=np.array([[np.trace(Mi.T@(np.eye(n)-mp(T,2*d))@Mj)/Z for Mj in Ms] for Mi in Ms])
    Lfar =np.array([[np.trace(Mi@(np.eye(n)-mp(T,2*d))@Mj.T)/Z for Mj in Ms] for Mi in Ms])
    # book term by Dot's formula E[(1-a/b) v v] (baseline pi x pi on (z,y))
    sq=np.sqrt(Z); O2=np.outer(Om,Om); HD=H-s
    a=mp(T,HD-d)/(sq*O2); b=mp(T,HD+d)/(sq*O2); v=[(mp(T,d)@M)/(sq*O2) for M in Ms]; pp=np.outer(Om**2,Om**2)
    Bnear=np.array([[(pp*(1-a/b)*vi*vj).sum() for vj in v] for vi in v])
    A=out['A']; Eo=out['E']
    chk={}
    chk['D_A - Lnear - Bnear (Dot identity)']=np.abs(A['D']-Lnear-Bnear).max()
    chk['Bnear - [R G_C0(P+2d) - G_C0(P)]']=np.abs(Bnear-(R*Eo['GC0']-A['GC0'])).max()
    Bfar=R*Eo['GCp']-A['GCp']
    chk['E_A - Lfar - Bfar (far analogue)']=np.abs(A['E']-Lfar-Bfar).max()
    chk['Lnear-Lfar - R*(M_N-L_N)(P_E)']=np.abs(Lnear-Lfar-R*Eo['ML']).max()
    # Hankel shift at P_E and P_A
    def hk(GCp,GC0): return max([abs(GC0[i,j]-GCp[i,j+1]) for i in range(N) for j in range(N-1)]+[0])
    chk['Hankel shift G_C0(i,j)=G_Cp(i,j+1) at P_E']=hk(Eo['GCp'],Eo['GC0'])
    chk['Hankel shift at P_A (unbalanced)']=hk(A['GCp'],A['GC0'])
    rel=lambda X,Y: np.abs(X-Y).max()/max(np.abs(Y).max(),1e-300)
    res=dict(chk=chk,E_A=A['E'],E_E=Eo['E'],Bnear=Bnear,Bfar=Bfar,Lfar=Lfar,Lnear=Lnear,D_A=A['D'],D_E=Eo['D'],
             ML_E=Eo['ML'],R=R,delta=np.trace(mp(T,PA-2*d))/Z+R-2,
             relE_vs_Bnear=rel(A['E'],Bnear), relDE_vs_DA=rel(Eo['D'],A['D']), relL_vs_ML=rel(Lnear,Eo['ML']))
    return res
if __name__=='__main__':
    worst={}
    for trial in range(200):
        n=int(rng.integers(3,7)); T,Om=chain(n,sym=bool(trial%2))
        globals()['Om']=Om
        s=int(rng.integers(1,3)); N=int(rng.integers(1,4)); t0=s+int(rng.integers(1,3)); H=t0+2*s*(N-1)+int(rng.integers(1,5))
        H=max(H,2*s+1)
        o=rng.normal(size=n)
        r=run(T,o,s,H,t0,N)
        for k,v in r['chk'].items(): worst[k]=max(worst.get(k,0),v)
        worst['min rel |E_A-Bnear|']=min(worst.get('min rel |E_A-Bnear|',9),r['relE_vs_Bnear'])
    for k,v in worst.items(): print(f'{k:48s} {v:.2e}')
