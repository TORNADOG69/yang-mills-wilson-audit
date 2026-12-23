#!/usr/bin/env python3
"""Review checks for sf_flow.py.  Usage: python3 -I rev1.py BETA L SWEEPS SEED NSMEAR"""
import sys, os, numpy as np, time
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
src = open(os.path.join(here, 'sf_flow.py')).read()
head = src.split('t0 = time.time(); therm')[0]
__file__ = os.path.join(here, 'sf_flow.py')
exec(head)
t0 = time.time()
for _ in range(300): sweep()
# ---------- (a) stout sign and fixed links
def meanplaq(V):
    global U
    keep = U; U = V; s = 0.0; n = 0
    for mu in range(1, 4):
        A = staple(mu); P = qmul(V[mu], A)[0]
        s += P[1:T].sum(); n += P[1:T].size
    U = keep; return s/n
W = stout(U)
print('stout: mean bulk spatial link*staple  before %.5f after %.5f' % (meanplaq(U), meanplaq(W)))
print('stout: max change on fixed links', max(np.abs(W[mu] - U[mu])[:, fixed[mu]].max() for mu in range(4)))
print('stout: max change on bulk links ', max(np.abs(W[mu] - U[mu])[:, ~fixed[mu]].max() for mu in range(4)))
# ---------- (b) divhut on frames with known divergence
Yflow_orig = Yflow
def Ytest1(V):            # Y(l) = Im U_1(l) on bulk, exact div = 3 sum_bulk Re U_1
    Y = np.zeros((4,) + shape); Y[1:, 1:T] = V[1][1:, 1:T]; Y[3, T] = 1.0/L; return Y
def Ytest2(V):            # Y(x) = Im U_1(x+2) : depends on other x1 links only -> div 0
    Y = np.zeros((4,) + shape); Y[1:, 1:T] = sh(V[1], 2, 1)[1:, 1:T]; Y[3, T] = 1.0/L; return Y
def Ytest3(V):            # Y(x) = Im( U_1(x) U_2(x+1) ) : exact div = 3 sum Re(U_1 U_2(x+1))  (left mult commutes)
    Y = np.zeros((4,) + shape); Q = qmul(V[1], sh(V[2], 1, 1)); Y[1:, 1:T] = Q[1:, 1:T]; Y[3, T] = 1.0/L; return Y
for name, fY, exact in (('ImU1', Ytest1, lambda V: 3*V[1][0][1:T].sum()),
                        ('ImU1(x+2)', Ytest2, lambda V: 0.0),
                        ('Im(U1 U2(x+1))', Ytest3, lambda V: 3*qmul(V[1], sh(V[2], 1, 1))[0][1:T].sum())):
    Yflow = fY
    est = [divhut(U, rng.normal(size=(3,) + shape)) for _ in range(200)]
    est2 = [divhut(U, rng.normal(size=(3,) + shape), hh=2e-3) for _ in range(20)]
    print(f'divhut test {name:16s}: exact {exact(U):10.4f}  hutch mean {np.mean(est):10.4f} +- {np.std(est)/np.sqrt(200):.4f}'
          f'   (hh=2e-3 mean of 20: {np.mean(est2):.4f})')
Yflow = Yflow_orig
# exact trace of the real flow frame by basis probes (L=4 only), vs Hutchinson
if L == 4:
    idx = np.argwhere(bulk); tr = 0.0
    for (t, a1, a2, a3) in idx:
        for a in range(3):
            z = np.zeros((3,) + shape); z[a, t, a1, a2, a3] = 1.0
            tr += divhut(U, z)
    hut = [divhut(U, rng.normal(size=(3,) + shape)) for _ in range(100)]
    print(f'flow frame n={nsm}: exact trace div X = {tr:.5f}; hutchinson {np.mean(hut):.5f} +- {np.std(hut)/10:.5f}; '
          f'hh=1e-3 vs 3e-3 single probe: {divhut(U, z*0 + np.where(bulk[None], 1.0, 0.0)):.6f} {divhut(U, np.where(bulk[None], 1.0, 0.0)*np.ones((3,)+shape), hh=3e-3):.6f}')
print('time', time.time() - t0, flush=True)
