# Summarize frust output files: python3 -I summarize.py data/fr2_b*.dat data/fr12_b*.dat
import sys, math
for fn in sys.argv[1:]:
    F=[list(map(float,l.split()[1:])) for l in open(fn) if l.startswith('F ')]
    G=[list(map(float,l.split()[1:])) for l in open(fn) if l.startswith('G ')]
    n=len(F); m=lambda i: sum(r[i] for r in F)/n
    se=lambda i: math.sqrt(sum((r[i]-m(i))**2 for r in F)/(n*(n-1))) if n>1 else 0
    g=lambda i: sum(r[i] for r in G)/len(G)
    print(f"{fn}: n={n} delta={m(0):.4f}+-{se(0):.4f} Uact={m(1):.5f}+-{se(1):.5f} Umin<={m(2):.5f} "
          f"(1-t)={m(3):.4f} (1-t^2)={m(4):.4f} (1-|t|)={m(5):.4f} chi={m(7):.1f} maxC={max(r[8] for r in F):.0f} "
          f"cone/Ne={m(9):.3f} greedy/Ne={g(0):.4f} identity_err={m(3)-(m(5)+2*m(1)):.1e}")
