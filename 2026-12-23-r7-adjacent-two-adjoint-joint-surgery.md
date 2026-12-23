# Exact adjacent-adjoint joint surgery via conditioned outside path classes

## 1. Setup and ratio
For the direct squared local spin-network norm J(H)=∫∏ chi_n(g_i g_j^-1), take an unrestricted even fundamental **multigraph** H. Consider inserting two adjoint corner edges e=uv,f=uw sharing node u, distinct leaves v,w. In the unrestricted old graph assume total fundamental degrees of u,v,w are (4,4,4), (4,4,6), or (4,6,6), up to swapping leaves. Define D_e=chi2²=1+chi3, A_e=chi3, and similarly for f. We prove universal bounds for the actual signed-adjoint ratio
  J(H+A_e+A_f)/J_H ≤ Λ(d_u,d_v,d_w)
  Λ(4,4,4)=7/4, Λ(4,4,6)=15/8, Λ(4,6,6)=31/15.
Notation H+A_e+A_f means multiply both adjoint character factors, not additive measure. All quantities are fixed local tensor norms. This covers the former dense pentagon LP obstructions when other selected adjoint edges are first unrestricted doubles.

## 2. Exact outside conditioning
Use S³ moments for fundamental characters as in prior notes, with loop weight4, degree2m denominator 4·6···(2m+2). Hold all perfect matchings outside u,v,w fixed. Cutting all pairing connections at these three nodes leaves disjoint paths pairing the distinct exterior stubs into a matching R, plus unaffected closed circuits. Paths may include direct internal edges between selected nodes, or begin and end at the same selected node; no assumptions on exterior connectivity or independent surrounding cap are made. Unaffected loops cancel in numerator and denominator.

Up to independent permutations of each node's stubs, R is specified by cross counts a=b_uv, b=b_uw, c=b_vw, with remaining stubs at each node paired within that node. Conditions: a+b≤d_u, a+c≤d_v, b+c≤d_w and each remaining count even. For each triple create a list of **distinct stub positions** carrying matched path labels. For inside pairings at the three selected nodes, union matched path labels; the number of union-find components equals the number of resulting closed circuits. Thus Z00=Σ 4^L. For Z10 add two distinct parallel background paths u↔v (the D_e strands), for Z01 add two u↔w, for Z11 add both pairs. The same outside matchings apply, because all new edges connect selected nodes only. This is exact even when the old multigraph already has parallel edges between those nodes.

With d0=d_u,d1=d_v,d2=d_w, normalized sphere moment factors give exact conditional ratio of J(H+D_e+D_f)−J(H+D_e)−J(H+D_f)+J_H to J_H:
  θ(R) = [16 Z11 −4(d0+6)(d2+4)Z10 −4(d0+6)(d1+4)Z01 + d Z00]/(d Z00),
  d=(d0+4)(d0+6)(d1+4)(d2+4).
The 16 and 4 factors are additional fundamental character factors 2 per strand; denominators account for two additional pairs at shared node. Original signed adjoint product is exactly this four-term difference, no projection omission. In the full old pairing sum its ratio is a positive-weighted average of θ(R), weights proportional to external loop weights and Z00.

Exact finite checker check_r7_adjacent_adjoint_joint_outside_classes.js enumerates 15,18,24 classes respectively, each with at most 105³ distinct inside matchings. Critical: distinct stub positions must be paired before mapping to path labels; two stubs of a self-returning outside path have identical path label but distinct positions. This avoids deletion-by-value overcount/drop bug; corrected rerun gives the following exact maxima. For degrees 4,4,4, worst class (a,b,c)=(2,2,2) has Z00=288,Z10=Z01=10368,Z11=483840 ⇒ ratio7/4. For 4,4,6, worst (1,3,3) yields Z00=1728,Z10=58752,Z01=86400,Z11=3801600 ⇒15/8. For 4,6,6 worst (2,2,4), Z00=10368,Z10=Z01=483840,Z11=29721600 ⇒31/15. Every comparison uses integer cross multiplication; all corrected class minima were zero. This is an independently reproducible finite conditional two-adjoint surgery inequality for arbitrary unrestricted old multigraph with these local degrees.

## 3. New subset inequalities and former pentagon obstruction resolved
For absent adjoint edge subset T, R_B=J(H+adjoints B)/J_H≥0. Let I={e,f}⊂T be adjacent edge pair; evaluate d_u,d_v,d_w in unrestricted H+D_{T\I}. If they match allowed types above, obtain
  Σ_{B⊂T, B⊃I} R_B ≤ Λ_I(T) Σ_{B⊂T, B∩I=∅} R_B
by expanding D_j=1+A_j before integration. This is a genuinely new constraint, not implied by previous single-adjoint subset LP (as shown by previous feasible five-corner countermodels).
At a fixed T, summing all eligible pair inequalities and isolating R_T gives
  (#eligible I) R_T ≤ Σ_{B proper⊂T} [Σ_{I:B∩I=∅} Λ_I − #{I⊂B}]R_B.
Substitute upper bounds only for positive coefficients, drop negative by exact positivity; take min with earlier single-edge cyclic upper. This is explicit dual, no numerical LP required.

For the old dense c19 missing pentagon masks1769471,3668863, all five adjacent-pair constraints at full set have Λ=31/15. With already calibrated singleton ratios, their average plus existing subset upper bounds gives R5≈17.05 and17.23 or better, making local per-occupied-face envelopes ≈.9921 and .9920; numerical LP optimum improves further to ≈.9914. Thus new condition overcomes the previously established insufficiency of single-adjoint LP. Exact all-graph certification and broader scope is separate (see follow-up checker when completed).

## 4. Scope
This is fixed local moment control, not a full support or representation sum, no normalized connected source contraction or continuum claim. New pair inequalities can be used in higher-subset recursion but no arbitrary corner count claimed. Conditional outside path grouping relies only on matching graph topology, not frozen classical gauge holonomy fields. Exact finite checker and follow-up recurrence should be audited independently.