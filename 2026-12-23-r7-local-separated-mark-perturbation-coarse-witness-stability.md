# Actual separated-mark conditional perturbation stability of a microscopic far-coarse witness

Status: conditional source-stability corollary of audited actual real-tilt mixed contact and far-coarse witness; independent audit requested. Not robust unmarked gap or arbitrary effective polymer perturbation.

Take same fixed concrete calibrated positive microscopic shear source P or its same translated smooth temporal difference, within the central pinned cube. Let O be exterior physical shell, V_far a coarse observation depending on exterior variables with independent normalized noise, so P,V_far conditionally independent given O. Let S_0 denote matched source variance scale and κ_P=S_0^(-1/2) (constant normalization factors as in the actual running Gram). Let Q be a second protected microscopic source cluster with bounded-density smooth four-volume mark normalization κ_Q; supports separated from P by cL, away from boundary by cL and all filter shifted copies fit. Fixed finite number of such marks allowed; actual uniform real tilted separated mixed-derivative proof applies on projected-good passive data G, L≤c β^(1/80) (stronger improved radius independently checked where shared assumptions fit).

For real |j|≤j0 small, modify the fine conditional interior kernel given O by
  dμ_{j,O}/dμ_{0,O}=exp(j κ_Q Q)/E_0[exp(j κ_Q Q)|O].
This normalized conditional kernel leaves the exterior law unchanged by definition. It is not automatically the globally reweighted Wilson law, since that would also reweight the exterior by the conditional partition factor. Keep V_far kernel fixed. Exact derivative
  ∂_j (κ_P m_j(O))=Cov_j(κ_P P, κ_Q Q|O),
m_j=E_j[P|O].
The independently checked real-tilt theorem gives uniformly ||1_G Cov_j||_{L²(old exterior)}≤C. Thus by integrating j and Minkowski,
  ||1_G κ_P(m_j−m_0)||₂ ≤C|j|.
On G^c, even under changed conditional interior law |m_j|≤||P||∞; normalized κ_P||P||∞ is polynomial in β,L and fixed source weight/stencil assumptions. Old exterior Pr(G^c) superpolynomially small (choose good threshold constants for any power), hence
  ||κ_P(m_j−m_0)||₂ ≤C|j|+o(1).
The residual can be made smaller than any desired fixed inverse β power, subject to asymptotic chart hypotheses; no claim uniform over j smaller than all those errors. For a finite separated perturbation cluster vector j, replace C|j| by CΣ|j_i| and use the joint real rectangle. This uses true normalized mixed contact, NOT ordinary raw source variance or an approximation of the conditional measure by total variation.

Let the baseline actual far coarse g have |Cov_0(P,g)|≥c√(S_0 Var_0 g) and Var_0(m_0)≤C_m S_0. With unchanged exterior/V_far law, Cov_j(P,g)=Cov(m_j,g) exactly, so lower relative covariance ≥(c−C|j|−o(1))√(S_0 Var_0 g). Thus Var_j(E_j[P|V_far])≥(c−C|j|−o(1))² S_0. If the actual global reweight ALSO changes local exterior+far output law, use the independently checked local density comparison in far-coarse-source-relative-exterior-perturbation-stability.md, with normalized |w−1|≤ε on relevant variables, conditional independence preserved, and m_j boundary-measurable. Then mean error under new law ≤√(1+ε) times old bound, covariance lower loses additionally (ε+ε²)√C_m and bounded density factors; choose ε,|j| small. A sufficient derivative budget for arbitrary actual polymer perturbation would have to reproduce these normalized separated mixed-contact and shell-marginal estimates, including touching source/contact terms and their histories. No claim that a uniform strip norm alone achieves this.

## Limits

The theorem handles separated bounded-density four-volume perturbation marks on a fixed microscopic block. It does not cover sharp coincident perturbations, arbitrary signed extensive polymer interactions, global reweighting without exterior density control, actual later effective density, RP or phase/sector comparison, growing number of stages, or the physical-size registered #64 smear. It supplies a source-relative local perturbation mechanism complementary to X1's unmarked restricted acceptance, not the H* gap. Physical mass gap remains unproved.
