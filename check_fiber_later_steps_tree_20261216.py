"""Checker for Fiber-Later-Steps-Tree-2026-12-16.md: the one-step fiber inputs when the fine action is the
tree-level output Q_n of earlier steps (PR #172) instead of the Wilson form W.

The fiber Hessian with fine action Q is H_Q(k) = J(k)* Qt(k) J(k): J maps the 45 fiber coordinates of a block
to its 64 fine links (#80's link2, halved as in #151), Qt is the 64x64 block symbol of Q's position kernel.
Q_n comes from #172's exact recursion on the 16^4 grid (check_fiber_tree_level_limit_20261216.py).
Lines:
  1. J* Wt J equals #151's H(k) = D(k)* D(k) to rounding (validates J and the conventions).
  2. Floor of H_{Q_n} on an 8^4 momentum grid, n = 0..3 (proved: >= #151's 0.1047 for every n, since Q_n >= W).
  3. Floor of Herm H_{Q_n}(k + i gamma e_mu), gamma = 0.1 per block, both signs, all mu (checked only).
  4. Top eigenvalue of H_{Q_n} (proved cap 225 x top(H_W) from #173's Q_n <= (pi/2)^12 W).
Run: python3 check_fiber_later_steps_tree_20261216.py   (numpy only, about 3 minutes, ~3 GB)
"""
import sys, os, itertools, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_wilson_integer_flat_kernel_20261213 as K80
import check_fiber_floor_left_inverse_20261216 as FL
import check_fiber_tree_level_limit_20261216 as TL
import check_fiber_tree_level_form_20261216 as T

FAIL = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); sys.stdout.flush()
    if not ok: FAIL.append(msg)

NF, BITS, NG, SH = 45, K80.BITS, 16, 0.5
_J = {}
for xi, x in enumerate(BITS):
    for mu in range(4):
        for off, col, val in K80.link2(x, mu):
            _J.setdefault(tuple(off), np.zeros((64, NF)))[4*xi + mu, col] += val/2
JO = np.array(list(_J), float); JM = np.array(list(_J.values()))
BS = np.array(list(itertools.product(range(-4, 4), repeat=4)))

def J_(k, g, mu):     # analytic continuation of J at k + i g e_mu
    return np.einsum('kd,dij->kij', np.exp(-1j*k@JO.T)*np.exp(g*JO[:, mu])[None], JM)
def Jt_(k, g, mu):
    return np.einsum('kd,dij->kji', np.exp(1j*k@JO.T)*np.exp(-g*JO[:, mu])[None], JM)

def kstack(K):
    S = np.zeros((len(BS), 64, 64), complex)
    for xi, x in enumerate(BITS):
        for yi, y in enumerate(BITS):
            t = 2*BS + np.array(x) - np.array(y)
            ok = np.all((t >= -8) & (t <= 7), axis=1); tt = t % NG
            S[:, 4*xi:4*xi+4, 4*yi:4*yi+4] = K[tt[:, 0], tt[:, 1], tt[:, 2], tt[:, 3]]*ok[:, None, None]
    return S.reshape(len(BS), -1)

def herm_eigs(S, ks, g, mu):
    Qt = ((np.exp(1j*ks@BS.T)*np.exp(-g*BS[:, mu])[None])@S).reshape(-1, 64, 64)
    H = Jt_(ks, g, mu)@Qt@J_(ks, g, mu)
    return np.linalg.eigvalsh((H + np.conj(np.swapaxes(H, 1, 2)))/2)

def main():
    t0 = time.time()
    M = 8; kb = 2*np.pi*(np.arange(M) + 0.5)/M
    ks = np.stack(np.meshgrid(kb, kb, kb, kb, indexing='ij'), -1).reshape(-1, 4)
    kc = TL.grid(NG, SH); Wc = T.WV(kc.reshape(-1, 4)).reshape((NG,)*4 + (4, 4))
    KW, ts = TL.kernel_from(Wc, NG, SH)
    SW = kstack(KW)
    kr = np.random.default_rng(0).random((50, 4))*2*np.pi
    H0 = Jt_(kr, 0, 0)@(np.exp(1j*kr@BS.T)@SW).reshape(-1, 64, 64)@J_(kr, 0, 0)
    err = np.abs(H0 - FL.Hk(kr)).max()
    report(err < 1e-12, f"line 1: J* Wt J = #151's D* D at 50 random k, max error {err:.1e}")
    floors, wfloors, tops = [], [], []
    S = SW; Qf = T.WV(TL.grid(2*NG, SH))
    for n in range(0, 4):
        if n > 0:
            Qc = TL.step(Qf); Kq, _ = TL.kernel_from(Qc, NG, SH); S = kstack(Kq)
            Qf = TL.eval_on(Kq, ts, 2*NG, SH)
        e0 = herm_eigs(S, ks, 0.0, 0)
        floors.append(e0[:, 0].min()); tops.append(e0[:, -1].max())
        wfloors.append(min(herm_eigs(S, ks, s*0.1, mu)[:, 0].min() for mu in range(4) for s in (1, -1)))
        print(f"  n={n}: floor {floors[-1]:.4f}, weighted floor (gamma 0.1) {wfloors[-1]:.4f}, top {tops[-1]:.1f}  ({time.time()-t0:.0f} s)")
    report(all(f >= 0.1047 for f in floors) and all(b >= a - 1e-9 for a, b in zip(floors, floors[1:])),
           "line 2: fiber floor of H_{Q_n} >= 0.1047 and nondecreasing in n: " + ", ".join(f"{f:.4f}" for f in floors))
    report(min(wfloors) >= 0.09, "line 3: weighted floor (gamma 0.1 per block, both signs, all mu): " + ", ".join(f"{f:.4f}" for f in wfloors))
    cap = (np.pi/2)**12*tops[0]
    report(max(tops) <= cap, f"line 4: top eigenvalue " + ", ".join(f"{t:.1f}" for t in tops) + f" <= proved cap {cap:.0f}")
    print(("ALL PASS" if not FAIL else "SOME FAIL") + f"  ({time.time()-t0:.0f} s)")
    return 1 if FAIL else 0

if __name__ == "__main__":
    sys.exit(main())
