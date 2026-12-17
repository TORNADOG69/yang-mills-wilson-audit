# Exact leading Taylor order of one finite Wilson shear

## Result and definition

On the periodic SU(2) Wilson torus 16 × 4³ with action weight exp(β Σ Re U_p), the shear defined below satisfies B(β) = c24 β²⁴ + O(β²⁶), with c24 ≥ 1/(9·2⁷²) > 0. This establishes the leading order, not the full coefficient. It is not the registered #64 observable, a continuum decay estimate, or a mass-gap proof.

For plane i,j take its eight signed ordered bases (u,v). At each base use the six offsets 0,u,v,2u,2v,u+v and weights 35,−17,−17,4,4,3. Transport each oriented plaquette back to the source site along the listed offset steps and take its imaginary quaternion part. Multiply by the orientation sign relative to (i,j), sum and divide by 96, to get F_ij. Let Q be the spatial mean of F_10·F_20 + F_13·F_23 on a single time slice. B is the expectation of Q(0)Q(8).

## Reflected half and vanishing orders

Freeze spatial guard links at t=4 and 12. The two arcs factor, and t↦8−t fixes the guards and exchanges Q(0) and Q(8), which are time-even. Thus B=Eβ μβ² for the fixed-guard half-mean μβ. Purely spatial guard action cancels in the conditional expectation. The guard law tends uniformly to product Haar at β=0. The even-period central link map U_i(x)↦(−1)^(Σ_{j<i} x_j) U_i(x) flips all plaquettes and preserves quadratic Q, so B is even.

Expand the conditional mean by connected Haar cumulants. A participating source-free temporal layer needs at least four distinct plaquettes: a degree-one spatial vertex makes the associated temporal link private, so the repeated plaquette family is independent after Haar integration. The layer occurrence count is even by a checkerboard center flip at temporal links. Source center parity requires at least two further occurrences outside guard layers. For half orders ≤11, guard schedules are 4, 6, 8, or 4+4. Guard-independent terms vanish by shear parity.

* A four-edge contour is a square or a straight winding on side 4. Terms depending solely on one such loop are gauge-invariant class functions. A spatial reflection followed by translation preserves the contour up to reversal and negates Q. Group all attachments at fixed contour before reflecting. Six occurrences on a four-cycle have multiplicities 3,1,1,1 and remain in this class. At eight occurrences with empty or four-edge odd contour, the no-leaf rule, absence of square chords, and absence of a third common neighbor for opposite square vertices force support on that same four-cycle.
* With eight guard occurrences at most three other plaquettes remain. Magnetic source parity needs two central inserts; one remaining plaquette cannot cancel a six-edge distant face. Electric source parity requires exactly two temporal inserts and at most one spatial insert. The temporal inserts either duplicate the sources or leave the same contour of at most four edges on adjacent slices. This cannot clear a six-edge guard face or two separated contours (the 4+4 case).
* Six distinct guard faces leave at most five source-side inserts. Magnetic terms require crossing internal source-free layers as well as neutralizing their central links, exceeding this budget. Four electric temporal inserts leave at most one spatial insert, unable to turn the empty contour of the opposite guard into six edges. Two electric temporal inserts either duplicate the source faces, or form a (1,2) square on both sides of one layer. In the duplicate case, if a source reaches the inner guard face then a private temporal link outside both rooting paths gives ∫Im(P) Re(P)=0; otherwise the term disconnects. In the nonduplicate case the square must be on the nearest layer and have one rear cap and at most two front attachments. With attachments fixed, the four source corners have the same Haar factor and signs +,−,−,+. The shared root conjugation cancels. All four walls must lie in one cumulant block by temporal-link parity, and common-link integration turns the imaginary dot into three times the product of real traces. Thus this cancellation applies even for a reflection-odd guard contour.

These exclusions give μβ=O(β¹²) on the finite guard space, and c24=||μ12||² under product Haar, where μ12 denotes the Taylor coefficient, not the derivative.

## Nonzero projection

At t=4 choose C=∂(P13+P23) for the two positive unit squares at a common origin sharing their direction-3 edge, and W=ReHol(C). Compute the order-12 connected covariance of Q(0) and W. The guard marginal correction cannot contribute at this order. Independent center flips on guard links force exactly the six-edge odd chain C on the selected guard and an empty odd chain on the other. Occupying the other guard would cost at least eight, on top of six on the selected guard.

Ten selected-guard occurrences leave no spatial caps. Eight leave at most two caps, uniquely P13,P23 if present. There is not enough temporal budget for a six-wall layer or a split-cap square containing both electric source axes. If both caps sit on the inner face, the sources must duplicate and vanish by private-link integration or disconnectedness. For six selected-guard occurrences, magnetic terms cannot reach the guard. Electric terms with no spatial insertions cannot grow a contour; those with two temporal insertions vanish by the private-edge or fixed-attachment four-corner argument. The remaining case has four Wilson temporal inserts and two spatial caps. A split pair must leave a square in plane 13 or 23 on the nearest layer, with the other electric source duplicated; a private temporal link kills that source, including when it lies on an earlier layer. Both caps on the inner face leave an even-multiplicity forest (at most three edges) in the nearest layer: an action-only leaf factors into an independent family, a source leaf integrates Im(P)Re(P)^j to zero, and an empty layer disconnects. Both caps before the inner face require six walls in the nearest layer including the two source faces, forcing both caps at t=2.

The surviving disk has 14 faces: two rear caps at t=2, six walls on each of t=2→3 and t=3→4, including the two chosen source faces. It is connected through mutable links, each of which lies on two faces. Every proper block of a cumulant partition has an odd mutable link. There are two admissible source corners, both with outgoing +1,+2. Each uses the nearest slot with coefficient 2·4/96=1/12 per face, and the spatial mean is 1/64. The common-link Haar factor is +3 relative to the real trace pair. Integrating the disk along a dual spanning tree gives 4^(−13)W (each shared-edge integration contributes 1/4); one can choose the tree to include the common source edge and leave the prescribed guard links fixed. The 12 distinct Wilson faces cancel the Taylor factorial. As ||W||²=1/4, the projection is 2·(1/64)·(1/12)²·3·4^(−13)·(1/4)=1/(3·2³⁷). Therefore c24≥4 times this projection squared.

## Exact geometry replay (Python 3, standard library)

The script checks the finite geometry, signs and rational normalization. It takes the analytic Haar factors from the proof; it does not test the analytic exclusions by numerical sampling.

```python
from fractions import Fraction as F
from collections import Counter
from itertools import combinations, product
D=(16,4,4,4)
def shift(x,d):
    return tuple((v+(i==d))%D[i] for i,v in enumerate(x))
def face(x,i,j):
    return frozenset(((x,i),(x,j),(shift(x,i),j),(shift(x,j),i)))
a=(2,0,0,0)
caps=[face(a,1,3),face(a,2,3)]
C=caps[0]^caps[1]
P=[face((2,*x),i,j) for x in product(range(4),repeat=3)
   for i,j in combinations((1,2,3),2)]
assert len(P)==192 and [set((p,q)) for p,q in combinations(P,2) if p^q==C]==[set(caps)]
disk=caps+[face((t,*x[1:]),0,i) for t in (2,3) for x,i in sorted(C)]
assert len(disk)==len(set(disk))==14
g={((4,*x[1:]),i) for x,i in C}
inc=Counter(e for p in disk for e in p)
assert {e for e,m in inc.items() if m==1}==g
assert Counter(inc.values())=={1:6,2:25}
reach={0}
for _ in disk:
    reach|={i for i,p in enumerate(disk) if any((p&disk[j])-g for j in reach)}
assert len(reach)==14
dirs={}
for x,i in C:
    dirs.setdefault(x,{})[i]=1
    dirs.setdefault(shift(x,i),{})[i]=-1
sign={x:d[1]*d[2] for x,d in dirs.items() if set(d)=={1,2}}
assert sign=={(2,0,0,0):1,(2,0,0,1):1}
projection=sum(sign.values())*F(1,64)*F(1,12)**2*3*F(1,4**14)
assert projection==F(1,3*2**37)
assert 4*projection**2==F(1,9*2**72)
print('geometry and normalization checks passed')
```

The next separate question is a cutoff- and volume-uniform estimate for the normalized registered shear at fixed physical separation. This note does not assert it.
