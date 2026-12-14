# Exact all-momentum floor for the identity Wilson fiber

14 December 2026. This uses the same factor-two comb tree and normalized SU(2) coarse map as [#68](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/68) and [#80](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/80). It addresses the numerical-floor input noted in [#95](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/95)–[#97](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/97), not their other estimates.

**Exact result.** In the convention of #80, the one-color identity fiber Hessian on 45 non-tree, nonpivot tangent coordinates per cell satisfies H ≥ (2/121) I for every real coarse momentum. This improves the earlier conservative path constant in #68 in this setting. The observed floor near 0.11154 is not certified here. The three colors are identical at the identity, and a diagonal of the inverse is at most 121/2. For a Gaussian with precision beta H, the corresponding coordinate variance is at most 121/(2 beta). This is not a continuum estimate, and the proof does not use nontrivial background holonomy.

## Local inverse

Let D send a fiber tangent to the usual oriented fine plaquette curls, counted once for mu < nu. H = D*D since the action per plaquette is 1−Re U_p. The following local reconstruction gives B D = I.

1. An internal tangent is the circulation of its sorted comb prefix followed by the edge, relative to the sorted path to the endpoint. Sorting the added axis past the higher axes writes this as a sum of oriented internal curls; the tree terms vanish.
2. For a crossing tangent indexed by transverse parity r, write it as the transverse-zero pivot plus a difference delta_r. Move from zero transverse parity to r in increasing axis order. Across one straddling plaquette this difference increases by the head internal edge minus the tail internal edge minus the curl oriented with the crossing axis first.
3. The zero coarse tangent is equivalent to the sum over the 16 transported two-link path tangents being zero. Each of the eight crossings occurs exactly twice. Let I denote the sum of internal contributions (after the tree terms vanish). Then 16 times the crossing tangent is 16 delta_r − 2 sum_s delta_s − I. This defines the integer stencil C = 16 B on crossings; multiply step 1 by 16 on internals.

Counting absolute stencil coefficients *after combining repeated terms* gives max absolute row sum 88 and max absolute column sum 176. For the column bound, group all appearances by oriented plaquette parity, since different coarse shifts correspond to translations of the same row template. On a finite periodic quotient collisions can only reduce the bound, by the triangle inequality. Thus ||B||² ≤ 88·176/256 = 121/2 by the row/column norm inequality. Since a = B D a, the stated lower bound follows. The argument also applies directly to the symbol by evaluating each shift at a unit complex phase. No momentum grid or approximation is involved.

## Exact replay

Save the following as check.py beside the [pinned #80 integer extractor](https://github.com/TORNADOG69/yang-mills-wilson-audit/blob/5b484e51a329ccbf5ddd2618466371caa5e0f0fb/check_wilson_integer_flat_kernel_20261213.py), renamed source.py. Run python3 check.py. It compares the Laurent coefficients of C(2D) to 32 I, not just their values on a finite periodic lattice. The expected output is 45 88 176.

~~~python
from collections import Counter
from itertools import product
from source import ZERO, LABELS, plus, comb, coarse_stencil, plaquette2

def add(out, row, coeff=1):
    for k,v in row.items(): out[k] += coeff*v

def curl(out,x,mu,nu,coeff=1):
    out[x,min(mu,nu),max(mu,nu)] += coeff if mu<nu else -coeff

def internal(x,mu):
    root=tuple(2*(v//2) for v in x)
    r=tuple(v%2 for v in x)
    assert not r[mu]
    w=[j for _,j in comb(root,r)]+[mu]
    out=Counter()
    for i in range(len(w)-1,0,-1):
        if w[i-1]<w[i]: break
        a=root
        for k in w[:i-1]: a=plus(a,k)
        curl(out,a,w[i-1],w[i])
        w[i-1],w[i]=w[i],w[i-1]
    assert w==sorted(set(w))
    return out

def delta(r,mu):
    x=plus(ZERO,mu)
    out=Counter()
    for nu in range(4):
        if nu==mu or not r[nu]: continue
        add(out,internal(plus(x,mu),nu))
        add(out,internal(x,nu),-1)
        curl(out,x,mu,nu,-1)
        x=plus(x,nu)
    assert x==r
    return out

def row16(r,mu):
    out=Counter()
    if not r[mu]:
        add(out,internal(r,mu),16)
    else:
        add(out,delta(r,mu),16)
        for s in product(range(2),repeat=4):
            if s[mu]: add(out,delta(s,mu),-2)
        for (x,j),m in coarse_stencil(mu).items():
            if x[j]%2==0: add(out,internal(x,j),-m)
    return {k:v for k,v in out.items() if v}

cols=Counter()
maxrow=0
for idx,(r,mu) in enumerate(LABELS):
    c=row16(r,mu)
    maxrow=max(maxrow,sum(map(abs,c.values())))
    replay=Counter()
    for (x,j,k),v in c.items():
        cols[tuple(t%2 for t in x),j,k]+=abs(v)
        for off,i,w in plaquette2(x,j,k):
            replay[off,i]+=v*w
    assert {k:v for k,v in replay.items() if v}=={(ZERO,idx):32}
maxcol=max(cols.values())
assert (len(LABELS),maxrow,maxcol)==(45,88,176)
assert 2*maxrow*maxcol==121*256
print(len(LABELS),maxrow,maxcol)
~~~

**Remaining estimate.** Recompute the good/bad normalization constants with the certified inverse-variance bound, then control their variation in a twisted background. This does not control large-field twist derivatives, any repeated blocking, or an infrared physical-unit decay estimate; in particular it does not prove a mass gap.
