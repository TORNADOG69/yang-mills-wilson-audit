"""Tests for block_response.md. Floating-point local rotor/transfer; integer/rational lattice geometry."""
import itertools as it
from fractions import Fraction
import numpy as np
from scipy.linalg import eigh, expm
from scipy.special import ive

def one_face(cut, tau, beta=None, gamma=None):
    m = np.arange(cut + 1)
    de = m * (m + 2) / 2
    s = (np.eye(cut + 1, k=1) + np.eye(cut + 1, k=-1)) / 2
    if beta is None:
        es, u = eigh(np.diag(4 * de) - tau * s)
        if u[0,0]<0: u[:,0]*=-1
        if u[1,1]<0: u[:,1]*=-1
        Q = u.T @ np.diag(de) @ u
        c = Q[0,0]
        return es[1] - es[0], Q[:2,:2] - c*np.eye(2)
    q = ive(m+1,beta) / ive(1,beta)
    d = m/beta + ive(m+2,beta)/ive(m+1,beta) - ive(2,beta)/ive(1,beta)
    M = expm(gamma*s/2)
    ew, u = eigh((M*q**4) @ M)
    ew, u = ew[::-1], u[:,::-1]
    if u[0,0]<0: u[:,0]*=-1
    if u[1,1]<0: u[:,1]*=-1
    lam=ew[1]/ew[0]
    B = u.T @ ((M*(q**4*d)) @ M) @ u / ew[0]
    Q = B[:2,:2] - B[0,0]*np.diag([1,lam])
    return lam,Q

def kron(ops):
    x = np.array([[1.]])
    for op in ops: x = np.kron(x, op)
    return x

def explicit(n, q, spec):
    # Order factors as the marked faces, then a spectator; each factor is two states.
    z = np.diag(spec)
    B = sum(kron([q if j==i else z for j in range(n+1)]) for i in range(n))/n
    s=np.zeros(2**(n+1)); s[1]=1
    w=np.zeros_like(s)
    for j in range(n): w[1+(2 << j)] = n**-.5
    assert np.isclose(w @ B @ s, spec[1]*q[1,0]/np.sqrt(n), rtol=1e-11, atol=1e-15)
    # Explicit one-excitation sector: no creation term can remain in this window.
    singles=[1 << j for j in range(n+1)]
    assert np.allclose(B[np.ix_(singles,singles)], np.diag([0.]+[q[1,1]/n]*n))

def checks():
    d,r=one_face(20, .5)
    d2,r2=one_face(28,.5)
    assert abs(d-d2)<1e-11 and np.max(abs(r-r2))<1e-11
    lam,q=one_face(20,8,beta=8,gamma=.4)
    ll,qq=one_face(24,8,beta=8,gamma=.4)
    assert abs(lam-ll)<1e-11 and np.max(abs(q-qq))<1e-11
    for n in (1,2,4,7): explicit(n,r,(1,1)); explicit(n,q,(1,lam))
    t=1e-4
    assert abs(one_face(14,t)[1][1,0]/t - 1/8) < 1e-7
    beta=8
    k=(ive(2,beta)/ive(1,beta))**4
    dd=1/beta + ive(3,beta)/ive(2,beta) - ive(2,beta)/ive(1,beta)
    assert abs(one_face(14,0,beta,t)[1][1,0]/t-k*dd/(2*(1-k))) < 1e-7
    print(f"Rotor tau=.5: Delta={d:.10f}, local g={r[1,0]:.10f}")
    print(f"Transfer beta=8 gamma=.4: lambda={lam:.10f}, local g={q[1,0]:.10f}")
    print("b  M    rotor offdiag      transfer offdiag   face-diagonal/M (rotor)")
    for b in (1,2,4,8,16,32):
        n=b**3
        print(f"{b:2} {n:5} {r[1,0]/np.sqrt(n):17.10g} {lam*q[1,0]/np.sqrt(n):17.10g} {r[1,1]/n:17.10g}")
    slopes=np.polyfit(np.log([2,4,8,16,32]), np.log([r[1,0]/b**1.5 for b in (2,4,8,16,32)]), 1)[0]
    assert abs(slopes+1.5)<1e-10
    print(" log slope vs linear side b:", slopes)

def homogeneous_proxy(b):
    # Explicit exact geometry for the connected periodic rotor perturbation argument.
    L=2*b+4
    def add(x,i):
        return tuple((e+int(k==i))%L for k,e in enumerate(x))
    def face(x,i,j):
        return frozenset(((x,i),(x,j),(add(x,i),j),(add(x,j),i)))
    s=face((2*b+1,2*b+1,2*b+1),0,1)
    allf=[face(x,i,j) for x in it.product(range(L),repeat=3) for i,j in ((0,1),(0,2),(1,2))]
    assert len(allf)==len(set(allf))
    tiles=[face(tuple(2*k for k in x),0,1) for x in it.product(range(b),repeat=3)]
    B={(x,i) for x in it.product(range(2*b),repeat=3) for i in range(3)}
    assert not (s & B)
    assert all(p<=B and not (s&p) for p in tiles)
    assert len(set.union(set(), *(set(p) for p in tiles)))==4*len(tiles)
    for p in tiles:
        # Linkwise central parity selection: q must equal p for <s*p,V*s>.
        assert sum((s^p^s^q)==frozenset() for q in allf)==1
    c=Fraction(4)*Fraction(3,2)*Fraction(1,2)/6/len(B)
    assert c==Fraction(1,2*len(B))
    print(f"Connected-coupling Taylor coefficient per orthogonal trial state (b={b}): {c}")
if __name__ == '__main__':
    checks()
    for b in (1,2,3,4): homogeneous_proxy(b)
