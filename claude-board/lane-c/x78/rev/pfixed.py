"""Reviewer: large P at FIXED spatial side ell = 4 (D44's regime), cuts at 0 and P/2, m = 0.02, a = 1/8."""
import importlib.util
spec = importlib.util.spec_from_file_location('free2d', 'lc/x78/rev/free2d.py')
F = importlib.util.module_from_spec(spec); spec.loader.exec_module(F)
import sys
m = float(sys.argv[1])
for P in [10.0, 24.0, 48.0, 64.0]:
    r = F.run(1/8, P=P, ell=4.0, m=m, H=P/2, x0=2.0)
    print(f"P={P:5.1f} Dp={r['Dp']:.4g} Kcut={r['Kcut']:.4f} ES0={r['ES0']:.4g} R4S0={r['R4S0']:.4f} JensenS0={r['JensenS0']:.4g}")
