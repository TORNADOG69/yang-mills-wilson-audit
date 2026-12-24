# Collective centered product trace: bypass generic pairwise mixed cube
24 December 2026. Exact finite sample-space inequality, numeric application pending. Motivation: current h3 upper fails at ~.00628 although 13-family core ~.003433, because generic cross of scalar products F410/F68 with older core. Need control whole scalar product cross collectively; no uniform mixing assumed.

Let μ be exact normalized finite spatial Wilson law and L²_0(μ) the mean-zero real Hilbert space. Let f_i,g_j weighted loop functions (include sqrt kinetic weights), a_i=E f_i, b_j=E g_j, f_i^c=f_i−a_i, g_j^c=g_j−b_j. Define frame operators A=Σ|f_i^c⟩⟨f_i^c|, B similarly. For any subset S of product pairs, actual centered product frame H_S=Σ_{(i,j)∈S}|Π(f_i g_j)⟩⟨Π(f_i g_j)| ≤ complete product frame H by Loewner order; this includes the legitimate independent scalar modes in edge-disjoint loop support classes, provided each mode is represented by its weighted loop product (no claim about connected recoupling modes).

For any centered v, E(vf_i g_j)=E(v f_i^c g_j)+a_i E(vg_j). Then
Σ_{ij}|E(v f_i^c g_j)|² ≤ η_A Σ_j ||Π(vg_j)||² ≤ η_A E[v² D_g(x)], where D_g(x)=Σ_j|g_j(x)|², η_A=||A||. Exact by Bessel frame inequality, no independent random fields assumption. For any PSD trace-class T on L²_0, choose eigensystem v_ℓ, weights τ_ℓ≥0 and apply Euclidean Minkowski to all (ℓ,i,j) with sqrt τ_ℓ. Gives
sqrt Tr(T H_S) ≤ sqrt(η_A Tr(T M_{D_g}))+||a||₂ sqrt Tr(T B)
≤ sqrt(η_A ||D_g||∞ Tr T)+||a||₂ sqrt Tr(T B).
Symmetric swapping A,B. Set T=K² where K is whole known correlated core: **direct collective mixed cube** Tr K² H_S. No pairwise family triangle required in T. If low T traces against B unknown, bound Tr(T B)≤η_B Tr T. For any T≥0 same inequality applicable to cross with later high blocks; rank-one T gives op bound. It gives not just pairwise covariance E(A,H) but exactly cubic-relevant Tr(A²H).

Fully centered variant follows f_i g_j decomposition:
Π(f_i g_j)=a_i g_j^c+b_j f_i^c+Π(f_i^c g_j^c).
Thus sqrt Tr(T H_S) ≤ ||a|| sqrt Tr(T B)+||b|| sqrt Tr(T A)+sqrt[ min(η_A Tr(T M_{D_gc}), η_B Tr(T M_{D_fc})) ].
This isolates the mean-linear component into known lower loop frames rather than bounding every product feature independently. Optional exact cross of the two mean-linear terms =2⟨Σ a_i f_i^c,T Σ b_j g_j^c⟩, so combine them before Minkowski when that cross is available. It can be negative, but cannot assume sign.

For actual center winding sector c, split all pairs by charges p,q with p⊕q=c. Different pair index classes are disjoint; sum their **squared** bounds, not their square roots. Mean vector vanishes unless corresponding charge zero. D_g bound for pure spin1/2 loop character ≤4 Σ_j kinetic weights; can improve by actual local norms but no pointwise assumption. To compute Tr K²H, use charge-matching K_c² and known E_K,c=Tr K_c², known η low simple loop sectors and mean squared sums. The estimate enters exact expansion Tr(K+H)³=Tr K³+3Tr K²H+3Tr KH²+Tr H³. Other terms separately controlled; e.g. Tr KH²≤η_K Tr H². Full product subset includes extra pairs (upper bound), and charge splitting preserves validity. This note claims no numeric h3 improvement until actual constants are inserted.
