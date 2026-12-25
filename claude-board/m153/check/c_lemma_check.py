"""M153 check of Gemini's (PR #323) charge-conjugation lemma.
(1) Its premise "tr P(U^{-1} on every link) = tr P(U)" is FALSE for a 4-link plaquette (prints the max violation).
(2) The statement (first-order response of gauge-invariant observables to a boundary-link tilt vanishes for centre-valued boundaries)
    holds by GLOBAL CONJUGATION invariance instead: the measure and O are invariant under U -> h U h^{-1} (centre boundary links are fixed),
    while the tilt direction tau rotates as h^{-1} tau h, so the response is a linear SO(3)-invariant function of tau, hence 0.
    Toy check: one free link U with 6 staples built from centre boundary links and the free link itself is not enough, so we check
    the identity Cov(O, D_tau) = Cov(O, D_{h tau h^-1}) on random configurations of a 2-plaquette toy with exact Haar sampling."""
import numpy as np
rng=np.random.default_rng(7)
def su2():
    q=rng.normal(size=4); q/=np.linalg.norm(q); a,b,c,d=q
    return np.array([[a+1j*b,c+1j*d],[-c+1j*d,a-1j*b]])
inv=lambda U: U.conj().T
mx=max(abs(np.trace(U1@U2@inv(U3)@inv(U4)).real-np.trace(inv(U1)@inv(U2)@U3@U4).real)
       for U1,U2,U3,U4 in ([su2() for _ in range(4)] for _ in range(2000)))
print("(1) max |tr P(U) - tr P(U^-1 linkwise)| over 2000 random plaquettes:", round(mx,4), "(premise false if > 0)")
# (2) toy: box = links a,b (free); plaquettes p1 = a b xi1 c1^-1 ... use centre boundary: staples are +-I times products of free links.
# Toy measure on (a,b): w = exp(beta/2 [tr(a b) + tr(a b^-1) + tr(a)]) with boundary link j entering the last plaquette as tr(a j), j = I.
beta=1.0; n=200000
A=[su2() for _ in range(n)]; Bs=[su2() for _ in range(n)]
w=np.array([np.exp(beta/2*(np.trace(a@b).real+np.trace(a@inv(b)).real+np.trace(a).real)) for a,b in zip(A,Bs)]); w/=w.sum()
O=np.array([np.trace(a@b@a@inv(b)).real/2 for a,b in zip(A,Bs)])   # a gauge-invariant-type observable (trace of a word)
taus=[np.array([[1j,0],[0,-1j]]), np.array([[0,1],[-1,0]]), np.array([[0,1j],[1j,0]])]
for t in taus:
    D=np.array([np.trace(t@a).real/2*beta for a in A])            # d/de of beta/2 tr(a e^{e tau} j) at e=0, j = I
    cov=(w*O*D).sum()-(w*O).sum()*(w*D).sum()
    print("(2) response along tau:", round(cov,5))
