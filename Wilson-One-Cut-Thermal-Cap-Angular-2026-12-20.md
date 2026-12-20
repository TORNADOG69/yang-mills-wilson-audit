# Fixed-period one-cut thermal-cap angular comparison and parallel update

20 December 2026. From [#250](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/250), [#254](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/254) and [#257](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/257). Actual one-cut forecast with a strictly positive physical guard at a fixed aligned period. No unconditioned two-cut extension.

## 1. Aligned pair comparison including arbitrary remaining cut

Fix a spatial cut link q and adjacent parallel off-cut v sharing exactly one temporal plaquette on a nondegenerate torus. Freeze the rest Z and absorb the shared orthogonal transport into v, giving density exp β(B·q+C·v+q·v), |B|,|C|≤5. Let rest be all other links of the SINGLE retained cut. Choose a reference quaternion n_ref from a fixed spatial staple of q in that cut using only rest; it is gauge-covariant and independent of v. Use a cap Q centered n_ref of radius A√(K0/β), fixed K0≥1, sufficiently large fixed A and β large relative to K0.

If all eleven incident pair plaquettes have d_p≤K0/β in a full sample, the five private staple terms around q are O(√(K0/β)) from q, those around v are close to v, and their shared face aligns q with transported v. The spatial reference aligns with q. Thus G={both exterior B,C within C√(K0/β) of 5 n_ref} is an exterior-measurable event and ordinary P(G^c)≤C exp(−cK0) by #36's finite-face MGF and union. Likewise P(q∉Q)≤C exp(−cK0) by the spatial reference face. No claim that these events are rare under arbitrary fixed cut data.

On G, the compressed pair angular kernel of #257 has uniform local minorization on Q×Q. For q,q′ in Q, a nonzero chord direction n has n·n_ref=O_K(β^-1/2). Thus the coarea latitude v·n=−B·n intersects an O_K(β^-1/2) cap near n_ref and the conditional v mode (C+q)/|C+q|. Its slice area is ≥c_K/β, and conditional density of v there is ≥c_Kβ^{3/2} relative Haar by thermal vMF normalization and bounded action variation. The total staple |B+v|≥c, and the latitude projection-density denominator g_lat(q·ŝ)≤C_K/√β. The chord length is at most C_K/√β. The coarea formula of #257 gives compressed angular transition density ≥c_Kβ^{3/2} on Q×Q, almost everywhere. The pair marginal π_Z density there also has a lower c_Kβ^{3/2}: its numerator e^{βB·q} Z_vMF(β|C+q|)≥c_Kβ^-3/2 e^{β(|B|+|C|+1)}; normalization ≤Cβ^-3 e^{β(|B|+|C|+1)} since |C|≈5 and integrate e^{βB·q}. For arbitrary exterior π_Z density ≤Cβ^{3/2}, by mixing the single-link q|v vMF densities (concentration ≤6β). Here c_K>0 may deteriorate with K0, not with cutoff once K0 is fixed.

Let ν_rest be the ordinary q conditional law given single-cut rest (mixture of pair marginals). It also has density ≤Cβ^{3/2}. The compressed angular pair form on good exterior, for any single-cut measureable m, dominates c_K times the cap-restricted independent-redraw form

    ν_rest(Q)^2 Var_{ν_rest(·|Q)}(m).

This follows by replacing both endpoint measures in the symmetric Dirichlet integral restricted to Q² by the smaller multiples of ν_rest. Zero cap mass means zero lower-bound term. Since m,Q and ν_rest depend only on rest,q, integration over pair exterior Z given rest multiplies this lower by P(G|rest). Neither conditioning on all good sites nor a product probability is needed.

## 2. Paying the omitted piece with the actual one-cut moment

Let D_cut,e=E Var(m|rest) for the ordinary marginal-cut conditional heatbath, and D_ang,e the original full Wilson angular redraw form (equivalently pair marginal compression integrated over Z for this cut-only test). Write d_e=m−E[m|rest], u(rest)=E[d_e²|rest], p_out(rest)=ν_rest(Q^c). The forms are unchanged by subtracting the rest-measurable mean. Two iid draws q,q′ give the exact difference between the cut-rest variance and the Q²-restricted form:

    Var_ν m−ν(Q)^2 Var_{ν(·|Q)}m
        = ½ ∫_{(Q×Q)^c}(m(q)−m(q′))²dν²
        ≤ C[∫_{Q^c}d_e²dν + u(rest)p_out(rest)].

Dropping rest with P(G|rest)<1/2 costs at most E[u 1_bad], with ordinary P(bad)≤2P(G^c). For any p>2, Hölder and conditional Jensen give total averaged omitted cost ≤C ||d_e||_p² exp(−c(1−2/p)K0), using E p_out=P(q∉Q). Hence the exact one-link comparison

    D_ang,e ≥ c_K [D_cut,e − C ||d_e||_p² exp(−c_p K0)].        (1)

For the actual one-cut forecast in #250 at the same fixed aligned period P and positive earlier separated anchor D0, ||d_e||p≤2||m||p≤C_P√D0 for some p>2, so (1) gives D_ang,e≥c_K[D_cut,e−C_P D0 exp(−c_P K0)]. If a separate estimate supplies D_cut,e≥ηD0 at fixed P one chooses K0 large enough depending on P,η first, then refines β, to get a positive β-independent fraction. No such source-relative lower is proved here, and constants need not be uniform as P grows. Summation over increasing numbers of links would require summable local innovation moment losses (or a different estimate); #250 alone does not pay one D0 error per link.

For a full **two-cut** forecast, rest also contains the far cut, and p_out(rest), bad rest and u(rest) may be genuinely joint-cut dependent. #251 percut tails do not bound the cross-copy term E[u p_out]. This is not an unconditional two-cut theorem.

## 3. Exact parallel cap update, without all-good product penalty

For noninteracting active pairs (no Wilson plaquette contains variables from two different pairs), condition a common exterior. Each pair compressed operator M_i is a positive reversible conditional projection compression. On good exterior let P_i be the cap-heatbath projection retaining the inside/outside flag, reaveraging inside its cap, and retaining the exact q outside it. For a bad exterior let P_i=I. Good cap marginal mass bounded below, so the preceding aligned coarea comparison implies I−M_i ≥ c_K(I−P_i) as quadratic forms. Thus 0≤M_i≤(1−c)I+cP_i. Tensor Loewner monotonicity and the product projection's eigenspace decomposition give

    I−⊗_i M_i ≥ c_K(I−⊗_i P_i).

No assumption all pairs simultaneously good, no product penalty. One parallel pass dominates the conditional variance lost by resampling jointly all eligible cap coordinates while retaining exact outside values and bad pairs. It neither shows the actual shear is sensitive to those coordinates nor identifies compressed cut iterations with physical time transfer.

Three independent checks audited geometry, aligned coarea, density ratios, one-cut tail algebra and tensor projection. **Neither the required normalized shear lower bound nor the continuum mass gap is proved.**
