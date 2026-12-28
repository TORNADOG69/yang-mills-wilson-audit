"""X78/a: large-P scan (isotropic: ell = P, cuts at 0 and P/2) at fixed a, nearly massless."""
import sys, importlib.util
spec = importlib.util.spec_from_file_location('free2d', 'lc/x78/rev/free2d.py')
F = importlib.util.module_from_spec(spec); spec.loader.exec_module(F)
m = float(sys.argv[1]); a = float(sys.argv[2])
print('m', m, 'a', a)
for P in [12.0, 16.0, 24.0, 32.0]:
    r = F.run(a, P=P, ell=P, m=m, H=P/2, x0=P/2)
    print(f"P={P:5.1f} Es2={r['Es2']:.4g} Dp={r['Dp']:.4g} Kcut={r['Kcut']:.4f} ES0={r['ES0']:.4g} R4S0={r['R4S0']:.4f} kappaS0={r['kappaS0']:.4g} JensenS0={r['JensenS0']:.4g}")
