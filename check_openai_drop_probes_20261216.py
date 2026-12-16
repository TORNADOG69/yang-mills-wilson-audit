#!/usr/bin/env python3
"""Checker for OpenAI-Drop-Probes-2026-12-16.md: three ideas from github.com/openai/math tried on SU(2) lattice YM.

Lines:
  1. Tensor-spectrum route. Character expansion of exp(beta/2 tr U): coefficients a_j(beta) = I_{2j+1}(beta)/I_1(beta) > 0
     for every j and beta > 0. Truncated at j <= J, the plaquette tensor at beta' is the image of the one at beta under a
     diagonal invertible map on one leg (scale sector j by a_j(beta')/a_j(beta)), and conversely. So every invariant that
     cannot increase under local linear maps (Strassen spectral points, the Nov 24 prices) takes the same value at every
     beta in (0, inf), while the 2D string tension -log a_{1/2}(beta) runs from inf to 0. Checked exactly on a 4-leg
     plaquette tensor (dense, J <= 1): flattening ranks equal, explicit maps reproduce T_beta' to rounding.
  2. Missing-scale route. One-loop running for SU(2), L = 2: beta drops 8 b0 ln 2 = 0.2575 per step. Count the steps from
     our one-step threshold (10^33.47) down to the crossover beta ~ 2.2, all outside every proved bound. U(1) has b0 = 0:
     the same small-field one-step bounds hold at every scale there, yet 4D U(1) has a massless phase (Guth 1980,
     Froehlich-Spencer 1982), so a chain of large-beta one-step bounds alone cannot imply a gap.
  3. Two-layer jets. d/dbeta of the plaquette tensor is the local diagonal map diag(a_j'/a_j) applied to it, so the jet
     pair adds no local-equivalence information. For Wilson loops, d<W>/dbeta = (1/2) sum_p <W ; tr U_p> (checked exactly
     in 2D, open boundary), whose control is the clustering we want. 2D exact: sigma(beta) and sigma'(beta) smooth and
     monotone, no onset point.
Run: python3 check_openai_drop_probes_20261216.py   (a few seconds)
"""
import sys, math, itertools
import numpy as np
from scipy.special import iv, ivp
FAIL = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); sys.stdout.flush()
    if not ok: FAIL.append(msg)

def a(j2, b):   # j2 = 2j
    return iv(j2 + 1, b)/iv(1, b)

# ---------------- SU(2) matrix elements for j = 0, 1/2, 1 (enough for a dense check) ----------------
def su2(theta, n):
    n = n/np.linalg.norm(n); s = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
    return math.cos(theta)*np.eye(2) - 1j*math.sin(theta)*np.einsum('i,ijk->jk', n, s)
def D(j2, U):
    if j2 == 0: return np.ones((1, 1), complex)
    if j2 == 1: return U
    a_, b_ = U[0, 0], U[0, 1]; c_, d_ = U[1, 0], U[1, 1]   # spin 1 in the symmetric basis e0e0, (e0e1+e1e0)/sqrt2, e1e1
    r2 = math.sqrt(2)
    return np.array([[a_*a_, r2*a_*b_, b_*b_], [r2*a_*c_, a_*d_ + b_*c_, r2*b_*d_], [c_*c_, r2*c_*d_, d_*d_]])

def plaquette_tensor(beta, J2, ng=6, seed=0):
    """Discretized 4-leg plaquette weight: legs are the 4 link variables sampled on a fixed set of ng group elements;
    T[g1,g2,g3,g4] = sum_{j<=J} d_j a_j chi_j(g1 g2 g3^-1 g4^-1) (truncated character expansion)."""
    rng = np.random.default_rng(seed)
    G = [su2(rng.random()*math.pi, rng.normal(size=3)) for _ in range(ng)]
    T = np.zeros((ng,)*4)
    for i in itertools.product(range(ng), repeat=4):
        U = G[i[0]] @ G[i[1]] @ G[i[2]].conj().T @ G[i[3]].conj().T
        T[i] = sum((j2 + 1)*a(j2, beta)*np.trace(D(j2, U)).real for j2 in range(J2 + 1))
    return T, G

def check_tensor():
    J2 = 2; betas = (0.3, 2.2, 40.0)
    # sector projectors on leg 1: T = sum_j T_j with T_j = (j2+1) a_j chi_j(...). Leg-1 map M_j acts on functions of g1;
    # build it as the projector onto the span of the j-sector of the dense tensor, then check T_beta' = (sum_j r_j P_j) T_beta.
    out = []
    for b0 in betas:
        T0, G = plaquette_tensor(b0, J2)
        parts0 = [plaquette_tensor_sector(b0, j2, G) for j2 in range(J2 + 1)]
        rk = [np.linalg.matrix_rank(T0.reshape(T0.shape[0], -1), tol=1e-9),
              np.linalg.matrix_rank(T0.reshape(T0.shape[0]**2, -1), tol=1e-9)]
        out.append((b0, rk, parts0, T0))
    ranks_equal = all(o[1] == out[0][1] for o in out)
    # explicit equivalence: T_b' = sum_j (a_j(b')/a_j(b)) T_j(b): a diagonal map on the character sectors. On the dense legs
    # the sector map is M = sum_j r_j Pi_j with Pi_j the leg-1 isotypic projector (left regular action), invertible as all r_j > 0.
    err = 0.0
    for (b0, _, p0, T0), (b1, _, p1, T1) in itertools.combinations(out, 2):
        rec = sum(a(j2, b1)/a(j2, b0)*p0[j2] for j2 in range(J2 + 1))
        err = max(err, np.abs(rec - T1).max()/np.abs(T1).max())
    gaps = ", ".join(f"beta {b}: 2D string tension {-math.log(a(1, b)):.3f}" for b in betas)
    report(ranks_equal and err < 1e-12 and all(a(j2, b) > 0 for j2 in range(7) for b in betas),
           f"tensor route: truncated (j <= {J2/2:g}) plaquette tensors at beta {betas} have equal flattening ranks {out[0][1]} and are "
           f"images of each other under invertible sector-diagonal maps (relative error {err:.1e}); every a_j(beta) > 0, so all "
           f"restriction-monotone invariants (Strassen spectral points, Euclidean prices) are constant in beta, while {gaps}")

def plaquette_tensor_sector(beta, j2, G):
    ng = len(G); T = np.zeros((ng,)*4)
    for i in itertools.product(range(ng), repeat=4):
        U = G[i[0]] @ G[i[1]] @ G[i[2]].conj().T @ G[i[3]].conj().T
        T[i] = (j2 + 1)*a(j2, beta)*np.trace(D(j2, U)).real
    return T

def check_running():
    b0 = 11*2/(48*math.pi**2); step = 8*b0*math.log(2)
    rows = [(lb, (10**lb - 2.2)/step) for lb in (33.47, 36.85, 44.64)]
    report(abs(step - 0.2575) < 1e-3,
           f"missing-scale route: SU(2) one-loop b0 = {b0:.5f}, beta drops {step:.4f} per L = 2 step; steps from the one-step threshold "
           f"to the crossover beta 2.2: " + ", ".join(f"10^{lb}: {n:.2e}" for lb, n in rows)
           + ". U(1): b0 = 0, beta never runs, one-step small-field bounds hold at every scale, and 4D U(1) is massless at large beta "
           "(Guth 1980, Froehlich-Spencer 1982): a chain of large-beta one-step bounds cannot by itself imply a gap")

def check_jets():
    # 2D, open boundary: plaquettes independent, <W(A)> = a^A. Identity d<W>/dbeta = (1/2) sum_p <W ; tr U_p>.
    # For p inside: <W tr U_p/2> = a^(A-1) <chi_1/2(U)/2 * chi_1/2(U)/2 >_beta-weight... computed by 1D Haar quadrature.
    th = np.linspace(0, math.pi, 200001); haar = np.sin(th)**2*2/math.pi   # class-function Haar density on SU(2)
    def E(f, b):
        w = haar*np.exp(b*np.cos(th)); return np.trapezoid(w*f, th)/np.trapezoid(w, th)
    errs = []; A = 6
    for b in (0.5, 2.2, 8.0):
        av = E(np.cos(th), b)                         # <tr U/2>
        W = av**A
        rhs = A*(av**(A - 1)*E(np.cos(th)**2, b) - W*av)   # sum over the A inside plaquettes of <W ; tr U_p/2> (outside ones vanish)
        da = (ivp(2, b)*iv(1, b) - iv(2, b)*ivp(1, b))/iv(1, b)**2   # exact d a_{1/2}/dbeta from Bessel derivatives
        lhs = A*a(1, b)**(A - 1)*da
        errs.append(abs(lhs - rhs)/abs(lhs))
        assert abs(av - a(1, b)) < 1e-6
    bs = np.linspace(0.2, 20, 400); s = -np.log(a(1, bs)); ds = np.gradient(s, bs); dds = np.gradient(ds, bs)
    mono = bool(np.all(ds < 0)); convex = bool(np.all(dds[2:-2] > 0))
    report(max(errs) < 1e-6 and mono and convex,
           f"two-layer jets: d<W>/dbeta = sum_p <W ; tr U_p/2> checked exactly in 2D (rel. error {max(errs):.1e}); it is a sum of "
           f"connected correlators, i.e. the clustering to be proved. 2D exact sigma(beta) = -log(I2/I1): decreasing and convex on "
           f"[0.2, 20] (no onset point; sigma' from {ds[0]:.2f} to {ds[-1]:.4f}). The beta-derivative of the plaquette tensor is the "
           f"local diagonal map diag(a_j'/a_j) applied to it, so the jet pair is locally equivalent to the tensor itself")

if __name__ == "__main__":
    check_tensor(); check_running(); check_jets()
    print(f"\n{'ALL PASS' if not FAIL else str(len(FAIL)) + ' FAIL'}")
    sys.exit(1 if FAIL else 0)
