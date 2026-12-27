# M160 checker: Dot's swap-affinity identities and tail/Jensen sufficient conditions (STATUS-DOT, Dec 26 06:41 UTC).
import numpy as np, math
rng=np.random.default_rng(7)
worst=0
for trial in range(300):
    n=rng.integers(2,7)
    M=rng.random((n,n))+0.05; G=(M+M.T)/2          # symmetric, entrywise positive kernel
    B=np.trace(G@G); R=B**2/np.trace(G@G@G@G)
    # P on pairs ((x,y),(x2,y2)) with density G(x,y)^2 G(x2,y2)^2 / B^2 ; Q swaps y,y2
    P=np.einsum('ab,cd->abcd',G**2,G**2)/B**2
    T=np.einsum('ad,cb->abcd',G,G)/np.einsum('ab,cd->abcd',G,G)
    EPT=(P*T).sum(); EPT2=(P*T**2).sum()
    worst=max(worst,abs(EPT-1/R),abs(EPT2-1),abs(P.sum()-1))
    assert R>=1-1e-12
print("identities E_P T = 1/R, E_P T^2 = 1, R >= 1: max error", worst)
r=1.026101513275; H2=1-1/r
print("Hellinger defect 1-1/R at R=",r,":",round(H2,12),"(Dot .025437554605)")
c,p=0.15,0.0144
print("tail bound 1-(1-p)/cosh c =",round(1-(1-p)/math.cosh(c),12),"(Dot .025384992545)")
print("needed -log(1/R)=log R =",round(math.log(r),12),"(Dot's Jeffreys threshold .025766682668)")
print(" so with A >= exp(-KL(P|Q)/2): sufficient KL(P|Q) <=",round(2*math.log(r),9),"; symmetric Jeffreys J=2KL <=",round(4*math.log(r),9))
# tail-bound inequality A >= (1-p)/cosh c on random swap-symmetric examples
bad=0
for trial in range(300):
    n=rng.integers(2,6); M=rng.random((n,n))+0.01; G=(M+M.T)/2
    B=np.trace(G@G); P=np.einsum('ab,cd->abcd',G**2,G**2)/B**2
    T=np.einsum('ad,cb->abcd',G,G)/np.einsum('ab,cd->abcd',G,G); A=(P*T).sum()
    for c in [0.05,0.15,0.5,1.0]:
        p=P[np.abs(np.log(T))>c].sum()
        if A < (1-p)/math.cosh(c)-1e-12: bad+=1
    if A < math.exp(-0.5*(P*(-2*np.log(T))).sum())-1e-12: bad+=1   # Jensen: A >= exp(E_P log T), E_P log T = -KL/2
print("tail/Jensen bound violations:", bad)
# purity reading: log R = 2 log(1+nu(2)) - log(1+nu(4)), and M124 (i) flux floor with r = 2
e=math.log(r); cc=math.exp(e)-1
print("purity form: e = log R =",round(e,9)," M124 c(2,e)=e^e-1 =",round(cc,9)," flux floor 2*E1 >= log(3/c) =",round(math.log(3/cc),6))
