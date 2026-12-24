import numpy as np, sys
exec(open('/home/claude/laned/mc/glan.py').read().split('for fn in sys.argv')[0])
for fn in sys.argv[1:]:
    for tag in ('G','R'):
        G=load(fn,tag); CG=corr_cfg(G); c,ce=jack(CG,lambda c: c/c[0])
        print(f"{fn} {tag} Gamma(tau)/Gamma(0) "+" ".join(f"{a:.4f}({b:.4f})" for a,b in zip(c[:5],ce[:5])))
