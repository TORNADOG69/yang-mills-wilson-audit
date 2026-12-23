# R7 exact global near-cut reflection sign coupling and marked odd/even row criterion

23 December 2026. Actual same-period Wilson bridge with exact Markov separator A for selected filtered S (full signed-covariant P_q, spatial reflection odd). This simplifies partial-reflection interface criterion: in complete source slab h is exactly odd under reflecting both near cuts, so no source interface covariance needed. Outer posterior at fixed O need not reflection invariant and inner likelihood need not insensitive. Conditions below are explicit actual marked transfer rows, not proved uniform.

## 1. Exact h parity and likelihood row ratios

Spatial coordinate1 reflection R on raw cut states Haar involution, commutes Wilson T. Because S spatial-reflection odd by #64 and its full filtered stencil inside source slab, reflect entire interior source slab to get h(RA)=−h(A) exactly for h(A)=E[S|A]. This uses exact separator and signed local section; no arbitrary Taylor-sound substitution. Both near cuts reflected simultaneously. Outer O is NOT reflected in posterior p_o(A); fixed O may break parity. Inner observation I similarly compared without reflection, though k_{RA}(I)=k_A(RI) under global reflection of both. Complete Markov slab required (hybrid with bypass factors not covered).

Write A=(x,y), inner I=(u,v), k_A=T^b(x,u)T^{M−2b}(u,v)T^b(v,y)/T^M(x,y). Outer posterior conditional far O analogous two side arms from fixed far caps to x,y, times inner factor T^M(x,y) (reflection-invariant under both x,y). For any arm kernel define even/odd row T_±^b(x,u)=(T^b(x,u)±T^b(Rx,u))/2, T_+>0, r=T_-/T_+∈(-1,1). Since T commutes R and selfadjoint, reflecting other endpoint flips same r, so all arms treated with reflected near state as first argument. For pair arms r1,r2,
 k_A=q0(I)(1+r1)(1+r2), k_RA=q0(I)(1−r1)(1−r2),
 q0 includes T_+ products, central kernel and same denominator. Similarly outer p=p0(A)(1+o1)(1+o2), p_R(A)=p(RA)=p0(A)(1−o1)(1−o2) with p0 invariant under simultaneous R (depends fixed O but even rows). Here q0 and p0 auxiliary positive factors not probability; use symmetrized actual densities to avoid their potentially large normalizers.

## 2. Pointwise parity likelihood inequalities, normalized

Outer
 |p−p_R|/(p+p_R)=|o1+o2|/(1+o1 o2) ≤ |o1|+|o2|.
If signs opposite with a≥b≥0, ratio (a−b)/(1−ab)≤a; if same signs denominator≥1. Thus bound exact at all endpoints, no denominator loss. h odd, h² invariant under R. Let m_o=E_p h, f=h−m_o, V_o=Var_p h, F_o=E_p h². Then m_o=½∫h(p−p_R), and signed reflection defect R_o=||p f+p_R f(RA)||₁ ≤2∫|h||p−p_R|. Put B_o=E_p[h²(o1²+o2²)]. Since p_R reflection and o_i absolute invariant, |m_o|≤E_p |h|Σ|o_i|≤√(2B_o), R_o≤4√(2B_o). Thus if actual source-marked outer odd ratio B_o/F_o small, conditional mean/antisymmetry defect small relative near h norm. Source excess mass m_excess=E f_+ may require tail/moment comparison; use clipping as prior note §7.

Inner define symmetrized kbar=(k_A+k_RA)/2=q0(1+r1r2) true probability. Pointwise squared Hellinger integrand relative kbar equals
 2[1−√((1−r1²)(1−r2²))/(1+r1r2)] ≤4(r1²+r2²).
Proof if s=r1²+r2²≥1/2 trivial ≤2≤4s. If s<1/2, denominator≥1−s/2≥3/4 and numerator difference 1+r1r2−√(...)≤s/2+s=1.5s, yielding ≤4s. Thus
 H²(k_A,k_RA)≤4 E_kbar(r1²+r2²).
No unnormalized even-row product mass appears.

Couple conditional positive/negative source excess by reflection as previous: w(A)=min(p f_+, p_R f(RA)_−), mass m_excess−R_o/4, unmatched fraction η=R_o/(4m_excess). Since w(A)+w(RA)≤p(A)|f(A)|, and r_i² invariant under reflecting A, change variables in kbar second term gives
 ∫w(A) H²(k_A,k_RA)dA ≤2 E_p[ |f(A)| E_{k_A}(r1²+r2²) ]=:2 I_o.
Hence pair coupling mean H²≤2I_o/m_excess+2η. With M_o=||f||∞, prior source-sign transport yields explained inner variance
 **E Var_explained(f|I,o) ≤8 M_o I_o+2 M_o R_o.**
If normalized source moments (or clipping tails) and B_o/F_o, I_o/√V_o sufficiently small uniformly or on suitable marked average, then actual D_ext≥δ D_far. This is an actual Wilson-specific marked odd-row criterion: outer and inner arm reflection distinguishability, no arbitrary endpoint coupling assumption. h sign EXACT, no partial action defect. Yet no proof ratios small physically, and global reflection can distinguish spectators.

## 3. Spectral and volume caveats

Odd/even unweighted row L² contrast exact from T selfadjoint/R symmetry:
 ||T_-^b(x,·)||²=[T^{2b}(x,x)−T^{2b}(x,Rx)]/2, even norm plus sign. Integrating x gives odd/even trace sectors of T^{2b}. This links marked parity likelihood to reflection-twisted time trace; actual ratios r require denominators even rows and actual thermal downstream weights, not unweighted norm. No trace-to-marked comparison assumed.

Global R acts on entire transverse cut. Even if independent components each weakly distinguish reflection after collar, product conditional laws may distinguish global reflected pattern nearly perfectly as component count grows. Thus global fixed-O reflection pairing can fail due independent spectators even for gapped factorized model, and tiny unweighted odd trace fraction at fixed width large time doesn't directly give period/cutoff-uniform marked row ratio. Local source-sector reflection with exact sign may work in tensorized geometry where h supported that sector; interacting full Wilson requires source-conditioned pairing or locality estimate. Hybrid without complete separator only approximate h parity conditional O; then partial reflection/interface leakage analysis needed. No continuum proof. Precise next test: source-marked odd/even arm ratio B_o and I_o under actual #210 forecasts, or localized parity coupling controlling spectators while retaining signed response.
