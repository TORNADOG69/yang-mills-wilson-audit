"""Aggregate all out_*.txt / big_*.txt rows: per file max om(0), max om(b), max r_late, max r_sup, x_sup values."""
import glob, re, sys
rows = {}
for f in sorted(glob.glob('out_[A-D]*.txt') + glob.glob('big_*.txt')):
    for line in open(f):
        if line.startswith('#') or '|' not in line: continue
        a = line.split('|')
        L, n, P = map(int, a[0].split()); m, eps, dl = map(float, a[1].split())
        om0, omb, rl, rs, xs = a[2].split(); pr0, prb, th, vs = a[3].split()
        rows.setdefault(f, []).append((L, n, P, float(om0), float(omb), float(rl), float(rs), int(xs), float(pr0), float(th)))
allx = set(); gmax = [0, 0, 0, 0]
print('file  nrows  max_om0  max_omb  max_rlate  max_rsup  x_sup_set  max_pair0')
for f, R in rows.items():
    mo0 = max(r[3] for r in R); mob = max(r[4] for r in R); ml = max(r[5] for r in R); ms = max(r[6] for r in R)
    xs = sorted(set(r[7] for r in R)); mp = max(r[8] for r in R)
    allx |= set(xs)
    print(f'{f:28s} {len(R):4d} {mo0:.3e} {mob:.3e} {ml:.4f} {ms:.4f} {xs} {mp:.2e}')
print('total rows', sum(len(R) for R in rows.values()), 'x_sup values seen', sorted(allx))
