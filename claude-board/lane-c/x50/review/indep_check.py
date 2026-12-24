# Independent check of X50 §1 chain with thick D (duration d=b+tau via padding X->P_e X P_e), random models.
import numpy as np
rng=np.random.default_rng(7)
def run(trials=3000):
    worst=0;bad=0
    for _ in range(trials):
        n=rng.integers(3,9); E=np.concatenate([[0.],np.sort(rng.uniform(0.3,3,n-1))]); m=E[1]
        Xr=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); X=(Xr+Xr.conj().T)/2
        Pt=lambda t: np.diag(np.exp(-t*E))
        b=rng.uniform(.2,1.5); e=rng.uniform(0,.5)   # padding e each side: tau=2e
        Xp=Pt(e)@X@Pt(e); D=Pt(b)@Xp-Xp@Pt(b); d=b+2*e
        s=rng.uniform(.1,2); r=rng.uniform(.1,2); P=2*(s+b)+4*d+r+rng.uniform(0,12)
        l=P-s-2*d; sp,lp=s+b,l-b; delta=P/2-sp-2*d
        if 2*delta<r: continue
        tr=lambda M: np.trace(M).real
        F=tr(Pt(l)@D@Pt(s)@D.conj().T); Num=tr(Pt(lp)@D@Pt(sp)@D.conj().T)
        Z=tr(Pt(P)); nu=np.exp(-P*E[1:]).sum()
        A=D@Pt(sp)@D.conj().T; Cc=tr(Pt(2*delta-r)@A@Pt(r)@A)
        bound=np.exp(-b*m)+np.sqrt(Cc*nu)/F
        # total time check of Ccluster geometry: (2delta-r)+r+2*(sp+2d) == P
        assert abs((2*delta-r)+r+2*(sp+2*d)-P)<1e-9
        rat=Num/F/bound; worst=max(worst,rat); bad+= rat>1+1e-10
    return worst,bad
print(run())
