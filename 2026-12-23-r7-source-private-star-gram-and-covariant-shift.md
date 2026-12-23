# Source-paired private star: Gram-asymmetry cancellation and covariant derivative replacement

## Exact normalized Gram criterion
In exact conditional seven-link star described in companion note, fixed exterior fields h_1,...,h_6∈R4, density proportional exp β Σ<U+h_i,S_i>. Scalar source f=<U,S_i−S_j>. For h_i≠h_j define d=|h_i−h_j|, n=(h_i−h_j)/d, reflection R=I−2nn^T. Simultaneously reflect U and all six S variables and swap leaf labels i,j. This involution preserves Haar reference, central couplings <U,S_k> and flips f; f² fixed. Pushforward law has external fields h'_i=R h_j,h'_j=R h_i,h'_k=R h_k for other k. If |h_i|=|h_j| and (h_i−h_j)·h_k=0 for k≠i,j, then R exchanges h_i,h_j and fixes all other h_k. So h'=h and E_h f=0 exactly. If h_i=h_j direct leaf swap gives same. This is much stronger than equal vector fields: Gram matrix symmetric under pair exchange suffices. Conditional scalar forecast depends only on O4 Gram data (orthogonal orbit), not absolute quaternion orientation.

More generally h'_i−h_i=h'_j−h_j=−[n·(h_i+h_j)]n, h'_k−h_k=−2(n·h_k)n. Let
 D=2β[|n·(h_i+h_j)|+Σ_{k≠i,j}|n·h_k|].
Exact conditional density ratio between pushforward and original is exp βΣ(h'_k−h_k)·S_k, same normalizer by involution. Thus |log ratio|≤D. For mixture ̄μ=(μ_h+T_*μ_h)/2, define a=(dμ_h−d(T_*μ_h))/(dμ_h+d(T_*μ_h)), |a|≤tanh(D/2). E_̄μ f=0, E_̄μ f²=E_h f², E_h f=E_̄μ f a. Cauchy:
   |E_h f|² ≤ E_h f² tanh²(D/2).
This is exact source-relative conditional control by projected Gram row mismatch. Use min with direct swap D_direct=2βd (since fields differences ±(h_i−h_j) in pair), especially near d=0. It neither asserts actual Gram mismatch small nor a full-lattice source gap.

## Exact covariant derivative/commutator identity
For fixed μ link direction define covariant shifts of μ-link quaternion field U(x)=U_μ(x):
 (D_ν U)(x)=U_ν(x) U(x+ν) U_ν(x+μ)^−1
and D_−ν via inverses. For incident plaquettes ν,ρ, source w_p−w_q=<U(x),(D_ν−D_ρ)U(x)> after orientation. In private opposite-link star, transported external fields h_ν,h_ρ are sum of five neighboring shifted staples, omitting respective backtrack −ν,−ρ to central link. Since D_νD_−ν U=D_ρD_−ρ U=U, those exclusions cancel in difference:
 h_ν−h_ρ = Σ_{δ≠±μ}(D_ν D_δ−D_ρ D_δ)U
          = Σδ D_δ(D_ν−D_ρ)U + Σδ([D_ν,D_δ]−[D_ρ,D_δ])U.
Here shifts act linearly on bi-fundamental link fields using fixed transverse links. Exact common-diagonal term:
 D_νD_ρ U=P_{νρ}(x) D_ρD_ν U P_{νρ}(x+μ)^−1
where P transverse plaquette holonomies with corresponding orientation. Its difference from reversed path bounded by |P_x−I|+|P_{x+μ}−I|. Thus actual paired external mismatch decomposes covariant derivative transport plus curvature commutators; eliminates independent triangle counting of common diagonal. In Abelian theory still curvature-gradient term; nonabelian commutator present even if transverse curvatures same transported value. Private star conditional vMF replacement exact as prior. A useful next input would be source-weighted covariant shift propagation controlling derivative mode and curvature commutator, perhaps via adjoint Green; naive norm six shifts × β/4 still too large, no closure.

## Scalar response evenness / quadratic cancellation
With all h small, global sign reversal of all U,S and h leaves scalar f, so conditional forecast analytic even in total external fields. Put r=r(β), H=Σ h_k. Expand mβ(U+h) along U using |U+h|=1+u+(|h|²−u²)/2+O(h³), u=U·h. Then
 <U,mβ(U+h)>=r+βr' u+(βr'−r)(|h|²−u²)/2+β²r''u²/2+O(h³).
Central U marginal ∝∏ z0(β|U+h_k|) has first-order log tilt βr U·H. Haar E u=0, E u²=|h|²/4. Therefore
 E_h f = [3(βr'−r)/8 + β²r''/8](|h_i|²−|h_j|²)
       +(β² r r'/4)(h_i−h_j)·H + O(||h||⁴).
Odd terms absent by global sign symmetry. At any collinear common-axis exterior fields, rotational symmetry forces scalar gradient responses parallel that axis, hence transverse mismatches yield zero linear response (if pair equal at base, mean initially zero). This is normalized paired-source cancellation, not a statement actual field backgrounds small or collinear. It may be relevant to constructive charts where transverse curvature fluctuations dominate. No proof of uniform intermediate β or continuum decay.