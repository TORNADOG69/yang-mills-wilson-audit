# Actual star relative-tree worst-boundary obstruction at fixed beta in [1,1.3]

23 December 2026. This is a rigorous lower bound on the **sufficient star cotree Hamming certificate**, not on every possible quotient coupling and not a Wilson gap obstruction. The adverse boundary is existential by actual Haar-averaged exterior comparison; no artificial orientation model. All paths in the star are genuine independent exterior link paths as established in the gauge-orbit star note.

## 1. Actual exterior Bayesian experiment

Star directions i,j on distinct axes; one changed exterior path V_ij=+I versus −I (implemented by changing one actual exterior link, all other path links fixed). Other 23 paths V_ab range independently over Haar. Take all eight raw outward star spins U_a∈SU(2) with product Haar; raw gauge at central vertex is redundant but harmless. Define joint probability P_± on U and the other V's proportional to
 exp(±β X) ∏_{ab≠ij} exp(β Re tr(U_a V_ab U_b^-1)/2),
 X=Re tr(U_i U_j^-1)/2.
For every U, each other V integral gives same scalar Z(β)=E_Haar exp(β u_0)=2I_1(β)/β. Thus joint normalizers equal Z(β)^24. Marginal U law has density exp(±βX)/Z against product Haar; conditional V|U same under both. Hence
 TV(P_+,P_-)=T(β):=E_Haar |sinh(β u_0)|/Z(β).
Let p_± be V marginals and q_±(U|V) the actual Wilson star conditionals with fixed exterior pair. Triangle via p_+(V)q_-(U|V) gives
 sup_V TV(q_+(·|V),q_-(·|V)) ≥ T(β)−TV(p_+,p_-).
No assumption p_+=p_-; indeed their difference is the term estimated next. At least one deterministic V pair achieves the lower bound in supremum; compact continuity even makes maximum attained. Fix actual two-link paths by taking one factor of each path identity and other V; changed path only one exterior link changes.

## 2. Upper bound on distinguishability from noisy exterior paths

To upper bound TV(p_+,p_-), give the observer all six latent U_a for a≠i,j; marginalizing data cannot increase TV. These six spins have same independent Haar law under P±. All exterior paths joining revealed vertices become irrelevant independent noise given them. Each endpoint i,j has exactly five remaining incident V paths (four-partite graph degree six, omit ij); after multiplying by revealed neighbors and possibly inverses, these are five independent vMF noisy observations Y_{i,k} of U_i, density exp(β〈U_i,Y〉)/Z (unit quaternions, Haar observations). Same for j. Use a base experiment P0 with the ij interaction omitted: two spins independent Haar, other noise channels unchanged. Augmented exterior observations Y_i,Y_j independent under P0, and likelihood ratio difference after posterior averaging is E_0[(exp(βX)−exp(−βX))/Z | Y_i,Y_j]. The revealed six U only give independent/common factors and frame transforms.

Let r_n(β)=I_{n+1}(β)/I_1(β), dimension n+1 SU(2) character χ_n. Central heat kernel expansion exp(βu_0)/Z=Σ_{n≥0}(n+1)r_n χ_n, absolute at fixed β by factorial Bessel coefficients. χ_n parity (−1)^n, χ_1=2X. The density difference fundamental part is 8r_1 X. Put m(Y)=E_0[U_i|Y] in quaternion coordinates R^4. Isotropy and independence give E|m_i·m_j|≤(E(m_i·m_j)^2)^1/2=(1/2)E|m|². Thus the fundamental exterior TV contribution ≤2r_1 E|m|². Higher odd character n≥3 contribution ≤(n+1)r_n since E_0|E[χ_n(U_i U_j^-1)|Y_i,Y_j]|≤(E χ_n²)^1/2=1 (relative Haar, character orthonormality, conditional Jensen). Consequently
 TV(p_+,p_-) ≤ 2 r_1 E|m|² + Σ_{odd n≥3}(n+1)r_n.

For each posterior probability ρ of a Haar S³ spin, entropy variational bound implies D(ρ||Haar)≥2|Eρ U|², since log E_Haar exp(t·U)≤|t|²/8. The last mgf follows directly from Z(s)=Σ(s²/4)^k/[k!(k+1)!]≤exp(s²/8), using (k+1)!≥2^k. Hence E|m|²≤I(U;Y_1,...,Y_5)/2. The five noisy observations are conditionally independent given U, each uniform Haar marginal, so chain rule yields total information ≤Σ I(U;Y_k)=5(βr_1−log Z). (Difference is nonnegative mutual information among outputs; also direct entropy subadditivity for continuous densities wrt product Haar.) We may cap by 1 but do not need it below.

Final lower bound:
 **D_star^rel ≥ T(β) − 5 r_1(β)[βr_1(β)−log Z(β)] − Σ_{odd n≥3}(n+1) r_n(β).**
Indeed cotree Hamming transportation ≥TV of conditional laws. Raw U law splits one independent Haar central gauge coordinate and the seven relative cotree variables, so raw conditional TV equals cotree TV. Choosing a common exterior gauge transformation and any common root/relative tree for both laws acts by a bijection on these seven variables; TV is unchanged. Thus this obstruction survives minimization over common gauge/root choices in that certificate. It does NOT bound quotient transportation that permits independently optimizing gauge representatives of the two configurations or sacrificing exterior agreement; such projection can reduce TV. It is a no-go for our sufficient D_star^rel<1/6 common-gauge star-only path-coupling test, not for arbitrary gauge-orbit coupling or larger blocks.

## 3. Elementary rigorous beta=1 margin

At β=1, Z≤exp(1/8)≤8/7, Z≥9/8. Therefore T≥E|u_0|/Z ≥7/(6π)>49/132. r_1≤1/4 by termwise ratio I_2/I_1. log Z≥1/9. Fundamental bound ≤5(1/4)(1/4−1/9)=25/144. Termwise Bessel ratio r_n≤(1/2)^n/(n+1)!, so odd tail ≤(1/48)/(1−1/80)=5/237. D_star^rel >49/132−25/144−5/237>1/6 (strict rational inequality). No numerical approximation needed.

## 4. Certified interval [1,1.3]

The same bound exceeds 1/6 for every β∈[1,1.3]. I executed exact rational arithmetic on 300 intervals of width 1/1000, checking the following equivalent standalone Python certificate (all rational expressions, no numerical library). Smallest lower bound in last interval [1.299,1.300], strict above 1/6; not claimed above 0.17. Proof supporting code: I_n series positive, first 13 terms k=0..12 and decreasing next-term ratio give upper via geometric tail. T(β)=2P_{qβ}(X>0)−1 is increasing (derivative twice Cov(1_{X>0},X)≥0). Its lower at left endpoint uses positive sinh expansion moments E|X|^{2k+1}, first lower M0=14/33 from π<22/7, recurrence M_{k+1}/M_k=2(k+1)/(2k+5); k=0..5. r_1=E_{qβ} X is increasing by variance; I_channel=βr_1−log Z increasing derivative β Var≥0. Thus fundamental loss upper at right endpoint b; log lower uses positive atanh series applied to lower Z(b). Higher reps 3,5,7,9 numerator I_{n+1}(b) upper (series positive increasing), denominator I_1(a) lower; n≥11 odd tail d_n r_n≤(b/2)^n/n!, ratio ≤(b/2)^2/(12·13).

```python
from fractions import Fraction as F
from math import factorial
def I(x,n):
    t=(x/2)**n / factorial(n); s=t
    for k in range(1,13):
        t *= (x/2)**2 / (k*(n+k)); s+=t
    r=(x/2)**2 / (13*(n+13))
    return s, s+t*r/(1-r)
def Z(x,k): return 2*I(x,1)[k]/x
def Tlower(x):
    m=F(14,33); s=F(0)
    for k in range(6):
        s += m*x**(2*k+1)/factorial(2*k+1)
        m *= F(2*(k+1),2*k+5)
    return s/Z(x,1)
def fundamental_upper(x):
    r=I(x,2)[1]/I(x,1)[0]
    z=Z(x,0); u=(z-1)/(z+1)
    loglower=2*sum(u**(2*k+1)/(2*k+1) for k in range(10))
    return 5*r*(x*r-loglower)
def tail_upper(a,b):
    s=sum((n+1)*I(b,n+1)[1]/I(a,1)[0] for n in (3,5,7,9))
    return s+(b/2)**11/factorial(11)/(1-(b/2)**2/(12*13))
low=[]
for j in range(1000,1300):
    a,b=F(j,1000),F(j+1,1000)
    L=Tlower(a)-fundamental_upper(b)-tail_upper(a,b)
    assert L>F(1,6), (j,L)
    low.append(L)
assert min(range(len(low)),key=lambda j:low[j])==299
```

Beyond β=1.3 this entropy upper becomes too weak; it is not a positive star certificate nor a failure proof for β=1.4–2.5. A sharper bound on true exterior correlation can avoid revealing all other spins, or explicitly optimize deterministic exterior V. Such tests, and quotient metric improvements beyond common cotree Hamming, remain distinct.

No conclusion on spectral gap, weak-coupling RG continuation, or continuum mass gap.

## 5. Sharper radial posterior bound: certified entire interval [1,2.5]

The preceding entropy estimate can be replaced by a sharper exact posterior radial analysis. Under the independent endpoint base experiment, five noisy observations have posterior for U exactly vMF with concentration s=β|Σ_{k=1}^5 Y_k| and direction W=(ΣY)/|ΣY| (null s set harmless). For every fixed s the direction W is Haar, by isotropy; radii and directions independent. The conditional representation mean of D_n(U) is r_n(s)D_n(W), by central convolution and Schur. Consequently for two independent endpoint posterior data, conditional expected χ_n(U_i U_j^-1)= r_n(s_i)r_n(s_j)χ_n(W_i W_j^-1), and its absolute mean is exactly (E r_n(s))² E_Haar|χ_n|, bounded by E r_n(s)² E_Haar|χ_n|. This is more precise than unconditional Jensen ≤1. In particular fundamental exterior TV term ≤ (16/(3π)) r_1(β) E r_1(s)² because E|χ_1|=8/(3π). (Coefficient d_1 r_1=2r_1, density difference doubled then TV divides by two.)

Conditional on the latent U, the five Y's are independent with mean r_1(β) U. Thus exact
 t_β := E s² = β²(5+20 r_1(β)²),     0≤s≤5β.
Let A(s)=r_1(s). Integration by parts in Haar S³ radial density (or modified Bessel differentiation) yields A'=1−3A/s−A², A(0)=0. Two explicit upper barriers for s≥0 are
 B_1(s)=s/[1+sqrt(s²+9)],  B_2(s)=s/[3/2+sqrt(s²+15/4)].
For B=s/(a+r), r=sqrt(s²+b²), its derivative is (a+b²/r)/(a+r)² and Riccati RHS is [a²−3a+b²+(2a−3)r]/(a+r)². For (a,b²)=(1,9), derivative minus RHS has numerator r+9/r−6≥0; for (3/2,15/4), numerator (15/4)/r>0. Thus both supersolutions with B(0)=A(0)=0; subtract equations and integrate first-order difference with factor s³ exp ∫(A+B) to conclude B−A≥0. The square f_j(t)=B_j(sqrt t)² is increasing concave in t: using r=sqrt(t+b²), f=1−2a/(a+r)+(a²−b²)/(a+r)², increasing concave in r (a²−b²<0 in both cases), and r increasing concave. Jensen gives
 E r_1(s)² ≤ min[f_1(t_β),f_2(t_β)].
For d=n+1 even ≥4, Haar character L1 exactly
 E|χ_n|=(2/π)∫_0^π |sin(dθ)| sin θ dθ = [4d/(π(d²−1))] cot(π/(2d)).
Identity from piecewise antiderivative sin(dθ)sinθ and sum of interior sin(kπ/d). For 0<x≤π/2, cot x≤1/x−x/3: multiply by x sin x and differentiate (1−x²/3)sin x−x cos x, derivative x(sin x−x cos x)/3≥0. Hence E|χ_n|≤8d²/[π²(d²−1)]−2/[3(d²−1)]≤0.822 using π>3.14 and d≥4. Also 16/(3π)≤800/471.

Finally, exact rational verification below gives
 r_n(s)²≤c_n s² for 0≤s≤12.5,  n∈{3,5,7,9},
 c_3=235/100000, c_5=39/100000, c_7=45/1000000, c_9=3/1000000.
For s<1/20 use termwise r_n(s)≤(s/2)^n/(n+1)!; for each other interval [j/20,(j+1)/20] use monotonic r_n(b)²/a². Monotonicity follows because r_n(s)=∏_{k=1}^n I_{k+1}/I_k, each quotient mean x under positive tilt exp(sx)(1−x²)^{k−1/2}, derivative variance. Bessel series upper/lower exact as above with 25 terms. Therefore E r_n(s)²≤min(1,c_n t_β) in entire requested β range. Odd n≥11 higher tail use simple factorial series. The resulting rigorous bound is
 D_star^rel ≥ T(β) − (800/471) r_1(β) min_j f_j(t_β)
 −(822/1000)[Σ_{n=3,5,7,9}(n+1)r_n(β)min(1,c_n t_β) + Σ_{odd n≥11}(β/2)^n/n!].
All upper-budget components increasing β; T increasing. Exact rational verification on β intervals width .01, [1,2.5], gives lower >1/6 on ALL 150 bins, smallest in [2.49,2.50] and even >17/100. This supersedes the limited interval of §4. I executed exact BigInt rational arithmetic corresponding to the following reusable Python checker, including all 996 point-ratio interval checks and 150 β bins.

```python
from fractions import Fraction as F
from math import factorial, isqrt
cs={3:F(235,100000),5:F(39,100000),7:F(45,1000000),9:F(3,1000000)}
def I(x,n):
    t=(x/2)**n / factorial(n); s=t
    for k in range(1,25):
        t *= (x/2)**2 / (k*(n+k)); s+=t
    r=(x/2)**2 / (25*(n+25))
    return s, s+t*r/(1-r)
def R(x,n): return I(x,n+1)[1]/I(x,1)[0]
def Z(x,k): return 2*I(x,1)[k]/x
def Tlower(x):
    m=F(14,33); s=F(0)
    for k in range(8):
        s += m*x**(2*k+1)/factorial(2*k+1)
        m *= F(2*(k+1),2*k+5)
    return s/Z(x,1)
for n,c in cs.items():
    h=F(1,20)
    assert h**(2*n-2)/(2**(2*n)*factorial(n+1)**2) <= c
    for j in range(1,250):
        a,b=F(j,20),F(j+1,20)
        assert (R(b,n)/a)**2 <= c
def rootlower(t):
    z=t*100000000
    return F(isqrt(z.numerator//z.denominator),10000)
def upper(b):
    r=R(b,1)
    t=b*b*(5+20*r*r)
    m=min(t/(1+rootlower(t+9))**2,
          t/(F(3,2)+rootlower(t+F(15,4)))**2)
    lead=F(800,471)*r*m
    tail=sum((n+1)*R(b,n)*min(1,c*t) for n,c in cs.items())
    tail+=(b/2)**11/factorial(11)/(1-(b/2)**2/(12*13))
    return lead+F(822,1000)*tail
low=[]
for j in range(100,250):
    a,b=F(j,100),F(j+1,100)
    L=Tlower(a)-upper(b)
    assert L>F(17,100)>F(1,6), (j,L)
    low.append(L)
assert min(range(len(low)),key=lambda j:low[j])==149
```

Scope unchanged: this disproves the sufficient common-frame relative-tree star Hamming threshold everywhere in the stated fixed-beta window, even after shared gauge/tree/root minimization. It cannot disprove a full orbit-aware transportation that chooses independent gauge alignments, a larger overlapping block family, a source-relative/annealed coupling, or any physical mass-gap assertion.

## 6. Two rate/metric variants ruled out by the same obstruction

With uniform link-count cost but arbitrary nonnegative star update rates r_x (not identically zero), summing the sufficient drift constants over all links gives Σ_e c_e = Σ_x r_x[8−Σ_{48 exterior boundary e of star x} D_star^rel(e)]. Every boundary role has the identical lower >0.17 by graph/axis symmetry and the above proof. Thus the sum is strictly negative (8−48·0.17<0), so at least one link fails strict drift contraction. Equal rates but arbitrary strictly positive fixed per-link Hamming weights also cannot rescue this sufficient star-only certificate on a finite periodic lattice: choose e of global minimal weight w_min. Removal by its two endpoint stars contributes at most 2w_min; each of twelve affected neighbor-star transport bounds costs at least w_min TV>0.17w_min, whatever common gauge/tree selection. Hence c_e<0. These are separate variants; arbitrary simultaneous weights+rates or non-Hamming quotient metrics are not ruled out.
