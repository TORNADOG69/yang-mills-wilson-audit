"""Numerical cross-checks for the 10 December one-link notes.

Covers, with numpy only:
  * Wilson-Isotropic-Conditional-Covariance-2026-12-10.md
  * Wilson-Temporal-Pair-Conditional-Obstruction-2026-12-10.md
  * Wilson-Temporal-Pair-State-Weighted-2026-12-10.md
  * the Haar block bound in Wilson-Rotor-Parity-Deletion-2026-12-10.md

The one-link conditional law is Haar on unit quaternions tilted by exp(h u.a).
With t = 1 - u.a and y = h t, its density in y is proportional to
y^(1/2) (2 - y/h)^(1/2) exp(-y) on [0, 2h]. All moments below come from that
density by quadrature, and independently from weighted Monte Carlo on S^3.
These are checks of algebra and constants, not Wilson simulations or proofs.
"""
import numpy as np

rng = np.random.default_rng(20261210)
# np.trapz was removed in numpy 2; np.trapezoid is missing before numpy 2.
trapezoid = getattr(np, "trapezoid", None) or np.trapz


def y_moments(h, kmax=2, n=400_001):
    """E[(h t)^k], k=0..kmax, under the tilted one-link law (s = sqrt(y))."""
    smax = np.sqrt(min(2.0 * h, 400.0))
    s = np.linspace(0.0, smax, n)
    y = s * s
    w = 2.0 * s * s * np.sqrt(np.clip(2.0 - y / h, 0.0, None)) * np.exp(-y)
    z = trapezoid(w, s)
    return np.array([trapezoid(w * y**k, s) / z for k in range(kmax + 1)])


def A_and_Aprime(h):
    m = y_moments(h)
    A = 1.0 - m[1] / h
    Ap = (m[2] - m[1] ** 2) / h**2  # A'(h) = Var(u.a)
    return A, Ap, m


def unit_quats(n):
    x = rng.normal(size=(n, 4))
    return x / np.linalg.norm(x, axis=1, keepdims=True)


def qmul(p, q):
    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    return np.array([a1*a2 - b1*b2 - c1*c2 - d1*d2,
                     a1*b2 + b1*a2 + c1*d2 - d1*c2,
                     a1*c2 - b1*d2 + c1*a2 + d1*b2,
                     a1*d2 + b1*c2 - c1*b2 + d1*a2])


fails = []


def check(cond, msg):
    if not cond:
        fails.append(msg)


# 1. Exact covariance formula vs weighted Monte Carlo on S^3 (moderate h).
U = unit_quats(2_000_000)
for _ in range(6):
    S = unit_quats(6).sum(axis=0)
    r = np.linalg.norm(S)
    a = S / r
    for beta in (0.7, 2.0, 4.0):
        h = beta * r
        v = rng.normal(size=4)
        wt = np.exp(h * (U @ a - 1.0))
        wt /= wt.sum()
        x = U @ v
        mc = wt @ x**2 - (wt @ x) ** 2
        A, Ap, _ = A_and_Aprime(h)
        vpar = v @ a
        vperp2 = v @ v - vpar**2
        formula = Ap * vpar**2 + (A / h) * vperp2
        check(abs(mc - formula) < 0.02 * formula + 2e-4,
              f"covariance formula h={h:.3f}: MC {mc:.5f} vs {formula:.5f}")

# 2. Identities and Gamma-comparison bounds on a wide h grid.
for h in np.geomspace(0.05, 1e5, 60):
    A, Ap, m = A_and_Aprime(h)
    check(abs(Ap - (1 - A**2 - 3 * A / h)) < 1e-6 + 1e-6 / h**2,
          f"A' identity fails at h={h:.4g}")
    check(m[1] <= 1.5 + 1e-9 and m[2] <= 3.75 + 1e-9,
          f"Gamma comparison fails at h={h:.4g}: {m[1]:.6f}, {m[2]:.6f}")
    check(Ap * h**2 <= 3.75 + 1e-9, f"h^2 A' > 15/4 at h={h:.4g}")
    check(A <= 1.0 and (h < 3 or A >= 0.5), f"A bounds fail at h={h:.4g}")

# 3. Transverse envelope for the temporal pair (2 temporal + 4 spatial staples).
def envelope(r):
    return 4.0 if r <= np.sqrt(12) else (36 - r*r) * (r*r - 4) / (4 * r * r)

worst_ratio = 0.0
for trial in range(200_000):
    if trial % 2:
        # near-aligned configurations probe r close to 6
        base = unit_quats(1)[0]
        st = base + rng.normal(scale=rng.uniform(0.01, 1.0), size=(6, 4))
        st /= np.linalg.norm(st, axis=1, keepdims=True)
    else:
        st = unit_quats(6)
    V, S = st[:2].sum(0), st.sum(0)
    r = np.linalg.norm(S)
    if r < 1e-9:
        continue
    a = S / r
    vperp2 = V @ V - (V @ a) ** 2
    check(vperp2 <= envelope(r) + 1e-9, f"envelope exceeded at r={r:.4f}")
    check(vperp2 <= (8 / 3) * (6 - r) + 1e-9, f"(8/3)(6-r) exceeded at r={r:.4f}")
    if 6 - r > 1e-6:
        worst_ratio = max(worst_ratio, vperp2 / (6 - r))

# Explicit example: both temporal staples i, spatial staples 1.
i = np.array([0., 1., 0., 0.]); one = np.array([1., 0., 0., 0.])
V, S = 2 * i, 2 * i + 4 * one
r = np.linalg.norm(S); a = S / r
vpar2, vperp2 = (V @ a) ** 2, V @ V - (V @ a) ** 2
check(abs(r - np.sqrt(20)) < 1e-12 and abs(vpar2 - 0.8) < 1e-12
      and abs(vperp2 - 3.2) < 1e-12 and abs(vperp2 - envelope(r)) < 1e-12,
      "temporal-pair example values")
ratios = []
for beta in (1e3, 1e4, 1e5):
    A, Ap, _ = A_and_Aprime(beta * r)
    ratios.append((beta**2 * Ap * vpar2 + (beta / r) * A * vperp2) / beta)
check(abs(ratios[-1] - 8 / (5 * np.sqrt(5))) < 1e-4, "8/(5 sqrt 5) limit")

# Single-face witness: staples +i, -i, 1,1,1,1 -> r = 4, a = 1, v = i transverse.
A4, _, _ = A_and_Aprime(4 * 1e4)
check(abs(1e4 * A4 / 4 / 1e4 - 0.25) < 1e-4, "single-face beta/4 asymptotic")

# 4. State-weighted note: conditional moment bound and aligned-case limits.
for _ in range(400):
    st = unit_quats(6)
    if rng.random() < 0.5:
        base = unit_quats(1)[0]
        st = base + rng.normal(scale=rng.uniform(0.005, 0.5), size=(6, 4))
        st /= np.linalg.norm(st, axis=1, keepdims=True)
    S = st.sum(0); r = np.linalg.norm(S); D = 6 - r
    beta = 10 ** rng.uniform(0, 4)
    m = y_moments(beta * r)
    EB2 = (beta * D) ** 2 + 2 * beta * D * m[1] + m[2]
    check(EB2 <= (beta * D) ** 2 + 3 * beta * D + 3.75 + 1e-9,
          "E_mu B^2 bound fails")
m = y_moments(6 * 1e4)
var_aligned = (m[2] - m[1] ** 2) / 9
second_aligned = m[2] / 9
check(abs(var_aligned - 1 / 6) < 1e-4 and abs(second_aligned - 5 / 12) < 1e-4,
      f"aligned limits {var_aligned:.8f}, {second_aligned:.8f}")

# 5. Rotor parity note: Haar second moment of a linear functional is |c|^2/4.
for _ in range(5):
    c = rng.normal(size=4) * 3
    est = np.mean((U @ c) ** 2)
    check(abs(est - c @ c / 4) < 0.01 * (c @ c), "Haar second moment |c|^2/4")

# Quaternion product sanity for the half-trace convention ReTr(UV)/2 = (U V).1
p, q = unit_quats(2)
M = lambda x: np.array([[x[0] + 1j * x[3], x[2] + 1j * x[1]],
                        [-x[2] + 1j * x[1], x[0] - 1j * x[3]]])
check(abs(np.trace(M(p) @ M(q)).real / 2 - qmul(p, q)[0]) < 1e-12,
      "half-trace convention")

if fails:
    print(f"{len(fails)} FAILED checks; first: {fails[0]}")
    raise SystemExit(1)
print("one-link checks passed: covariance formula (18 MC cases), "
      "60-point h grid, 200,000 staple configurations "
      f"(max |V_perp|^2/(6-r) = {worst_ratio:.4f} <= 8/3), "
      f"pair example ratio {ratios[-1]:.6f} -> 8/(5 sqrt 5) = {8/(5*np.sqrt(5)):.6f}, "
      f"aligned limits {var_aligned:.6f} and {second_aligned:.6f}.")
