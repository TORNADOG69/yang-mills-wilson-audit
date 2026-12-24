"""M113: seed defect d = 2 log Z(t) - log Z(2t) (axis 'time' of length t, the other three axes of lengths L1, L2, L3), for free lattice
Gaussian gauge fields, vacuum energy cancelling. Each mode (spatial momentum p in the slice, lattice dispersion sinh^2(w/2) = sum sin^2(p/2))
contributes, per polarization, -log(1 - s e^{-t w}) to log Z(t)/Z_vac(t), with s = +1 if the field is periodic along the time axis and
s = -1 if antiperiodic (Tr((-1)^N e^{-tH})).
Models:
  maxwell : 4D Maxwell, 2 polarizations, all axes periodic, spatial zero momentum deleted (as M112; zero modes / flux sectors omitted).
  cmax    : one C-periodic Maxwell field (antiperiodic along axes 1,2,3, periodic along axis 4): the abelian model with no zero mode.
  twist   : g = 0 limit of SU(2) with 't Hooft twist n12 = n13 = n23 = 1 (spatial axes 1,2,3; axis 4 periodic): colour component a = 1,2,3 is
            periodic along axes a and 4, antiperiodic along the other two spatial axes (adjoint action of i sigma_j). 3 x 2 polarizations,
            no zero mode in any slice.
Axis 4 is the physical time. d_T for T in {1,2,3} uses axis T as 'time' (then twisted fields antiperiodic along T carry s = -1: the
twisted transfer in that direction is Tr(Omega T^t), not a positive-trace form; d is still computed, for the record).
Run: python3 free_seed_k.py"""
import math, itertools
def bc(model, comp, axis):
    if model == "maxwell": return +1
    if model == "cmax": return -1 if axis in (0, 1, 2) else +1
    if model == "twist":
        if axis == 3: return +1
        return +1 if axis == comp else -1
def comps(model): return [0] if model in ("maxwell", "cmax") else [0, 1, 2]
def logZ(model, T, t, sides):
    """sides: dict axis->length for the 3 slice axes; T: time axis; t: time length."""
    tot = 0.0
    for c in comps(model):
        s_time = bc(model, c, T)
        ax = sorted(sides)
        grids = []
        for a in ax:
            L = sides[a]; sh = 0.0 if bc(model, c, a) == +1 else 0.5
            grids.append([2 * math.pi * (m + sh) / L for m in range(L)])
        for ps in itertools.product(*grids):
            q = sum(math.sin(p / 2) ** 2 for p in ps)
            if q < 1e-14: continue  # zero momentum deleted (only happens for 'maxwell')
            w = 2 * math.asinh(math.sqrt(q))
            tot += -2 * math.log1p(-s_time * math.exp(-t * w))
    return tot
def defect(model, T, t, sides):
    return 2 * logZ(model, T, t, sides) - logZ(model, T, 2 * t, sides)
def seed(model, n, k):
    """z^(k)(n): max over the 4 axes of d at shape (axis = n, others k n). Returns (max, list)."""
    ds = []
    for T in range(4):
        sides = {a: k * n for a in range(4) if a != T}
        ds.append(defect(model, T, n, sides))
    return max(ds), ds
if __name__ == "__main__":
    for model in ("maxwell", "cmax", "twist"):
        for k in (1, 2, 4):
            ns = (2, 3, 4, 6, 8) if k < 4 else (2, 3, 4, 6)
            row = []
            for n in ns:
                z, ds = seed(model, n, k)
                row.append(f"n={n}: z={z:.4f} (d_time={ds[3]:.4f}, d_space={ds[0]:.4f})")
            print(f"{model:7s} k={k}: " + "; ".join(row))
