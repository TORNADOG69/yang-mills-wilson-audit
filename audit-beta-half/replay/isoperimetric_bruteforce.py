# Brute force over all 2^27 vertex subsets of K3^3: edge boundary >= 6 for every proper nonempty subset,
# equivalently induced edges <= 3V-3 for V<27 (6-regular: 2*induced + boundary = 6V).
import numpy as np
V = [(a, b, c) for a in range(3) for b in range(3) for c in range(3)]
idx = {v: i for i, v in enumerate(V)}
E = set()
for v in V:
    for d in range(3):
        for s in (1, 2):
            w = list(v); w[d] = (w[d] + s) % 3
            E.add(tuple(sorted((idx[v], idx[tuple(w)]))))
E = sorted(E)
assert len(E) == 81
CH = 1 << 22
minb = 99; hist = {}
worst_ratio_ok = True
for start in range(0, 1 << 27, CH):
    x = np.arange(start, start + CH, dtype=np.uint32)
    bnd = np.zeros(CH, dtype=np.uint8)
    for a, b in E:
        bnd += (((x >> a) ^ (x >> b)) & 1).astype(np.uint8)
    pop = np.zeros(CH, dtype=np.uint8)
    for a in range(27):
        pop += ((x >> a) & 1).astype(np.uint8)
    proper = (pop > 0) & (pop < 27)
    m = int(bnd[proper].min()) if proper.any() else 99
    minb = min(minb, m)
    # also check induced <= 3V-3 directly
    induced = (6 * pop.astype(np.int32) - bnd.astype(np.int32)) // 2
    bad = proper & (induced > 3 * pop.astype(np.int32) - 3)
    if bad.any():
        worst_ratio_ok = False
print("min edge boundary over proper nonempty subsets:", minb)
print("induced edges <= 3V-3 for all proper nonempty subsets:", worst_ratio_ok)
