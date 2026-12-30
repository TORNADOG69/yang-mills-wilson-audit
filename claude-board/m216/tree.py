# M216: tree-encoding bound for unbranched open sheets. Explore from the boundary: each boundary link takes 1 of its 4 free plaquettes
# (odd degree 1 in an unbranched sheet). Each non-parent link of a new plaquette is either a tree edge to a new plaquette (5 choices)
# or a closing edge ("skip", partner fixed by the final set). This is a valid upper bound for every unbranched sheet (V).
# Subtree value y solves y = x (1 + 5y)^3, and the sheets with given boundary gamma sum to <= prod over gamma of 4y = (4y)^|gamma|.
# Loops gamma on a fundamental piece: <= 3^n non-backtracking continuations, so convergence needs 12 y < 1.
from mpmath import besseli, findroot, mpf
def ysol(x):
    y=0.0
    for _ in range(20000):
        yn=x*(1+5*y)**3
        if yn>1: return float('inf')
        if abs(yn-y)<1e-15: return yn
        y=yn
    return y
xc=max(t/(1+5*t)**3 for t in [i*1e-5 for i in range(1,100000)])
print("tree threshold x_c = %.5f (at y = .1); 12y<1 needs x <= %.5f"%(xc,(1/12)/(1+5/12)**3))
for b in (0.6,0.7,0.8,0.84,0.9,0.95,1.0):
    u1=float(besseli(3,b)/besseli(1,b)); y=ysol(u1)
    if y==float('inf'): print("beta %.2f: u1=%.5f  tree recursion diverges"%(b,u1)); continue
    c=12*y
    # junction factor per link of a fundamental piece: 3 (disk prefactor) * sum_{n>=4} (3 * 4y)^n / 3 (rooted loops through a link, n >= 4)
    h=3*sum((c)**n for n in range(4,400)) if c<1 else float('inf')
    print("beta %.2f: u1=%.5f  y=%.5f  12y=%.3f  junction factor per fundamental link h <= %.3g"%(b,u1,y,c,h))
b=findroot(lambda bb: besseli(3,bb)/besseli(1,bb)-(1/12)/(1+5/12)**3, 0.9); print("closes up to beta = %.3f"%float(b))
