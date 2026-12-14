# The exact Wilson fiber floor with arbitrary coarse links

14 December 2026. This strengthens the local Hessian input of [#68](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/68), by transporting the identity-background stencil in [#98](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/98) rather than assuming the background can be flattened. It does not require commuting coarse links.

**Proved.** In the factor-two comb gauge, at zero fiber coordinate over any coarse configuration V, let D_V use only fine plaquettes internal to a block or crossing a single coarse edge. Use left logarithmic link tangents and the independent 45 three-color variables per cell. Then D_V*D_V ≥ (2/121) I in the chart's coordinate norm. For flat V this gives the same lower bound on the full conditional Wilson Hessian, including nontrivial holonomy. For general V the full Hessian at zero is bounded below by (2/121 − C max|V_p−1|) I for a finite geometric C independent of volume. This does not bound coarse modes or the continuum spectrum.

## Covariant reconstruction and norm

In the zero section, internal fine links are identity and each crossing in a bundle Y→Y+e_mu equals the coarse link V_e. Internal curls are therefore the scalar comb formulas applied componentwise. For a straddling face based at x in Y, oriented crossing-first, its left differential is a_cross(x) + Ad(V_e) a_head − a_cross(x+e_nu) − a_tail. Reversing the ordering of the two axes negates the differential in the same base frame: the loops are inverse and have value 1 at zero. The crossing difference along a transverse step is thus the head internal tangent transported by Ad(V_e), minus the tail internal tangent, minus the crossing-first curl.

The derivative of each path product in the 16-path coarse mean is the sum of its constituent left tangents, with a head internal tangent transported once by Ad(V_e). The normalization derivative at 16 V_e projects to the tangent plane and divides by 16; the path derivatives are already tangent. Each crossing occurs twice. The zero-coarse-tangent equation consequently gives 16 a_cross(r) = 16 delta_r − 2 sum_s delta_s − I_V, with I_V the internal path contributions. The internal comb reconstruction and that identity give the same scalar coefficients as #98, now with matrices on the head internal curls. A crossing row uses only Y's internal curls, same-bundle straddling curls based in Y, and internal curls in Y+e_mu. Crucially, every occurrence of any given head curl in that row uses the **same** Ad(V_e); there is no two-edge transport to choose between. Hence combining repeated coefficients before taking absolute values is still valid. No assumption involving products of distinct V_e entered this reconstruction.

Let C_V/16 be this left inverse. Each combined block of C_V is an integer coefficient times either I or a norm-preserving three-color rotation. The exact #98 Laurent replay gives the scalar block-norm row/column bounds 88 and 176. The finite periodic quotient cannot increase those sums when displacements collide: use the triangle inequality on block norms, even if transports differ. Cauchy–Schwarz applied to the block norms gives ||C_V||² ≤ 88·176, and the left inverse identity gives D_V*D_V ≥ 256/(88·176) I = (2/121) I. At zero all selected plaquette products equal identity, so they contribute exactly D_V*D_V to the second derivative of the Wilson action sum_p |U_p−1|²/2. For the omitted plaquettes, the second derivative has a nonnegative squared-differential term plus the pairing with U_p−1 of its second differential. Their background products are the corresponding coarse plaquettes. The positive-sheet chart is uniformly smooth locally by #68 and each such term depends on a bounded stencil; summing absolute block rows bounds the remainder by C max|V_p−1|. If V is flat the remainder vanishes.

## Exact control case

Run the #98 replay with the pinned #80 extractor first. For a separate three-color test, use the Python below with that extractor as source.py and the #98 replay as original.py. It constructs full link tangents satisfying the coarse constraints, computes selected curls directly, and compares the covariant reconstruction on 720 exact rows. The rotations contain noncommuting pairs. This is a finite check of conventions, not a substitute for the norm argument.

~~~python
from itertools import product
from source import LABELS, ZERO, coarse_stencil, plus, tree
from original import row16

rot = ((2,-1,3),(1,3,-2),(3,2,-1))
def R(g,v):
    return tuple((1 if j>0 else -1)*v[abs(j)-1] for j in g)
def block(x): return tuple(t//2 for t in x)
def parity(x): return tuple(t%2 for t in x)
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def scale(m,x): return tuple(m*a for a in x)
def sub(x,y): return add(x,scale(-1,y))
def shift(x,b): return add(x,scale(2,b))
def g(b,j): return rot[(sum((i+1)*v for i,v in enumerate(b))+j)%3]

a={}
for b in product(range(-1,3),repeat=4):
    for k,(r,j) in enumerate(LABELS):
        a[shift(r,b),j]=tuple(2*((11*k*k+17*d*k+sum((i+3)*(d+1)*v*v for i,v in enumerate(b)))%127)-126 for d in range(3))
def q(x,j): return ZERO[:3] if tree(parity(x),j) else a[x,j]

for b in product(range(-1,2),repeat=4):
    for j in range(4):
        p=shift(plus(ZERO,j),b)
        v=(0,0,0)
        for (off,k),m in coarse_stencil(j).items():
            x=shift(off,b)
            if (x,k)==(p,j): continue
            w=q(x,k)
            if block(x)!=b:
                assert block(x)==plus(b,j) and not parity(x)[k]
                w=R(g(b,j),w)
            v=add(v,scale(m,w))
        assert all(t%2==0 for t in v)
        a[p,j]=tuple(-t//2 for t in v)

def curl(x,j,k):
    b=block(x)
    q0,q1,q2,q3=q(x,j),q(plus(x,j),k),q(plus(x,k),j),q(x,k)
    r=parity(x)
    assert not (r[j] and r[k])
    if r[j]: q1=R(g(b,j),q1)
    if r[k]: q2=R(g(b,k),q2)
    return sub(add(q0,q1),add(q2,q3))

assert R(rot[0],R(rot[1],(1,0,0))) != R(rot[1],R(rot[0],(1,0,0)))
for b in product(range(-1,1),repeat=4):
    for r,j in LABELS:
        v=(0,0,0)
        for (x,k,l),w in row16(r,j).items():
            h=block(x)
            z=curl(shift(x,b),k,l)
            if h!=ZERO:
                assert h==plus(ZERO,j) and not (parity(x)[k] or parity(x)[l])
                z=R(g(b,j),z)
            v=add(v,scale(w,z))
        assert v==scale(16,q(shift(r,b),j))
print("720 exact three-color row checks on noncommuting links")
~~~

**Next unresolved estimate.** This removes the sampled Hessian floor as an input to the zero-section Gaussian estimates even with flat twists. It does not prove that the bad-set normalization is uniform under twists: the conditional boundary density may have a linear term in the invariant color direction and that shift, plus the pivot-weight and large-field derivative estimates, still need to be controlled. No repeated blocking or positive physical spectral edge follows.
