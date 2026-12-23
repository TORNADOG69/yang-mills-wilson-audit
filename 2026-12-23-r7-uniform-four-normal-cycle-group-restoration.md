# Uniform horizontal group gain .253 via conditional four-normal cycle

## Conditional law
Let selected raw C horizontal edge connect two uniform base vertices (all incident cells have equal height at each endpoint, same level). Its nearest-transition group has exactly four omitted normal plaquettes z±,w± containing that sole C link. Fix original retained Wilson R+C+Q law, condition on all raw variables except FOUR outgoing normal links U_i (z+,z−,w+,w−) from one uniform endpoint v. The four in-plane x/y edges at v all lie C, so every plaquette coupling one outgoing normal link to x/y direction removed from R. Four mixed zw plaquettes at v have no C link (no C z links at uniform v, all w≠0 links outside C), all retained. Thus conditional density on U_i∈SU2 is precisely K_{2,2} four-cycle
 ∏_{i~j} exp(β ReTr(U_i A_ij U_j^−1)/2),
A_ij fixed unit quaternions from other two links. No unary terms and common simultaneous LEFT gauge invariance. Each U_i marginal Haar. The four corresponding outside-path quaternions in group sum B each use its outgoing U_i once, so B=Σ_i R_i U_i with fixed real orthogonal maps R_i (possibly inversion and left/right multiplication). No additional group terms at uniform edge: two in-plane C tops present, four normals omitted.

## Edge moments via conditional cycle convolution
Write w_e=ReTr(U_i A U_j^−1)/2, uniform base W(t)=e^{βw}/z0. Integrating other two cycle vertices gives pair density proportional W(g) (W*W*W)(A'g B') after relative variable and fixed endpoint translations. Indeed normalized central convolution commutes with left/right translations, tree path integration yields convolution path kernel with fixed twist. Z correction around cycle has |Z−1|≤δ4 by Peter-Weyl trace, and sup |W^{*3}−1|≤δ3. Here for τ=14/75, r=I2/I1<.267,
 δ_j = r^j Σ_{n≥2} n² τ^{j(n−2)},
since r_n≤r τ^(n−2), characters |χ_n|≤n. Sum explicit geometric moments. Exact rational δ3<.078, δ4<.021. Under single W, E w=r and E w²=1−3r/β<.288 (r>.266). Hence in conditional cycle
 E w_e ≤ (r+δ3 sqrt(.288))/(1−δ4)<.32,
 E|w_e|≤ sqrt[(1+δ3)*.288/(1−δ4)]<.565.
Uniform in frozen A_ij and original exterior fields. This is upper bound on signed mean for Bochner diagonal term; no favorable sign assumption.

## Bochner and covariance
Treat SU2 as unit S³ with real Euclidean quaternion coordinates. For scalar linear function f=Σ c_i·U_i, mean zero by common Haar invariance. Let P_i=I−U_i U_i^T tangent projection, |∇_i f|²=|P_i c_i|². Haar single-site gives E∥∇ f∥²=(3/4)Σ|c_i|², and E Hessian squared + Ricci term=(3/4+2·3/4)Σ=(9/4)Σ. Weighted compact-manifold Bochner identity for reversible L=Δ+∇ logρ·∇:
 E(Lf)²=E[∥Hess f∥²+Ric(∇f,∇f)−Hess(logρ)(∇f,∇f)].
This follows integrated ordinary Bochner and integration by parts against positive density ρ.

For edge potential β w_e=β U·R V (R orthogonal right multiplication commuting with common left gauge), negative Hess along tangents is β w_e(|∇_i f|²+|∇_j f|²)−2β⟨P_U c_i,R P_V c_j⟩. Under common left gauge Haar, edge w_e invariant, so conditional average of each grad norm² =.75|c|². Sum diagonal contributions ≤(3/2)β*.32 Σ (degree2 cycle). For cross term transform d=R c_j and V'=R V. Then P_U c·P_{V'}d = c·d−(c·U)(U·d)−(d·V')(c·V')+(c·U)(d·V')(U·V'). Conditional common Haar averages second and third terms each −c·d/4. Last term absolute average ≤|w_e| |c||d|/4 by Cauchy and uniform marginals under simultaneous left gauge. Thus cross magnitude ≤(.5+.25 E|w_e|)|c_i||c_j|≤(.5+.25*.565)|c_i||c_j|. Cycle sum ∑edges |c_i||c_j|≤Σ_i |c_i|². Therefore
 E(Lf)² ≤ D Σ|c_i|²,
 D=9/4+(3/2)β*.32+2β(.5+.25*.565)=4.224.
Integration by parts E[f(−Lf)]=E∥∇f∥² and Cauchy imply E f²≥ (9/16D) Σ|c_i|². For each of 4 output coordinates of B, coefficient c_i=R_i^T e_coord unit, so sum across coords and four vertices gives E|B|²≥9/D>2.130. Prior monotone log ratio log z0(β b)/b²≥log z0(4β)/16>.119 for b≤4. Thus E log z0(β|B|)>.119*2.130>.253.

Average original actual retained fields, gain uniform. Applies to all uniform horizontal groups (including shared endpoints in chains) without assuming favorable alignment or exterior independence beyond exact conditional Wilson cycle above. It does not apply to nonuniform endpoints (normal links may belong C). Under local class/polymer perturbations one would need conditional 4-link comparison; not claiming unchanged constants. Exact checker check_r7_uniform_four_normal_cycle_group_constants.js PASS δ3/δ4, edge moments and gain.

## Effect on entropy
Uniform forest horizontal coefficient improves .1115 E_uniform→.1265 E_uniform with same tiny cycle correction. Vertical forest gains unchanged. This is a genuine stronger local actual denominator bound; full unrestricted ternary Finner pressure still to test.