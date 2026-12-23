# Four-dimensional purity doubling finite-size criterion, robust positive near-Wilson seed
23 December 2026. Exact dimension-four extension of a finite-size purity mechanism in primary preprint Hexagon 2612.00919v2. Conditional on a single genuine finite-box partition defect. No verified seed near beta 1 or crossover, no continuum claim.

## 1. Actual periodic transfer assumptions and purity defect
For each integer side vector n=(n1,...,n4), all sides at least n0≥2, let Z(n)>0 be periodic partition function. Assume for every coordinate direction i at fixed transverse sizes S that Z(t,S)=Tr T_{i,S}^t with one positive self-adjoint trace-class transfer independent of t, including all physical sectors relevant to periodic trace. Wilson SU(2) has this property: temporal normalized class kernel e^(beta chi/2) has strictly positive character convolution eigenvalues on every label, spatial positive bounded multiplier sandwich and gauge projection preserve positivity, and periodic trace includes all gauge-invariant electric sectors. No twist, open boundary, or gauge-integrated hidden source substitution. For near-Wilson perturbation the positive transfer trace identity in EVERY coordinate direction must be preserved, not merely positive pointwise Boltzmann weights or formal analyticity. Single-plaquette strictly positive character coefficients are sufficient when exact transfer construction holds. Arbitrary multilayer polymers are not automatically in this admissible class. Coordinate permutation invariance is NOT needed below.

Let B(n)=log Z(n), D_i double coordinate i, d_i(n)=2B(n)−B(D_i n). Positive eigenvalues yield probability p_r=lambda_r^t/Z(t,S), purity P=Σ p_r²=e^(−d_i). Thus d_i≥0. Doubling that same time direction replaces p_r by p_r²/P: 1−P'=2Σ_{r<s}p_r²p_s²/P²≤(1−P)²/(2P²) since Σ_{r<s}p_r p_s=(1−P)/2 and Σ x²≤(Σ x)². Therefore
  d_i(D_i n)≤F(d_i(n)), F(u)=−log[1−(e^u−1)²/2], 0≤u<log(1+sqrt2).
For distinct i,j, commuting doublings gives exact
  d_i(D_j n)=2d_i(n)+d_j(D_i n)−2d_j(n)≤2d_i(n)+d_j(D_i n).
These are algebraic identities for the ACTUAL periodic partition values; no transfer factorization across different transverse sizes is assumed.

## 2. Exact dimension-four recurrence without axis symmetry
For cube side n define Delta(n)=16 B(n,n,n,n)−B(2n,2n,2n,2n). Telescoping any order of four doublings expresses Delta=8 d_{first}+4 d_{second}+2 d_{third}+d_{last}, all nonnegative. In particular for each i, z_i=d_i(shape with axis i=n and all others 2n)≤Delta(n), by taking i last. No axis symmetry needed.

At next cube define a_i=d_i(shape with axes j<i at 4n, axes j≥i at2n), i=1,2,3,4. To bound a_i, start at z_i shape (i=n, others2n) and double axes j<i sequentially before doubling axis i. Cross inequality at step j multiplies current d_i bound by2 and adds d_j of precisely a_j shape (because D_i sends i=n→2n). Hence
  a1≤F(x), a2≤F(2x+a1), a3≤F(4x+2a1+a2), a4≤F(8x+4a1+2a2+a3), x=Delta(n),
and Delta(2n)=8 a1+4 a2+2 a3+a4. Replace each a_j by its monotone upper recursively; call map H4(x).

For e=0.014=7/500, rational majorization uses exp u−1≤u+u²/[2(1−u/3)] for 0≤u<3 (factorial coefficients), then w=1/2 of its square, −log(1−w)≤w/(1−w). Exact outward bounds recursively:
 a1≤100/10^6,
 a2≤407/10^6 (argument 281/10000),
 a3≤1700/10^6 (argument 56607/10^6),
 a4≤7475/10^6 (argument 57457/500000).
For reproducibility rational majorants at these four arguments respectively
 443060401/4457654939599,
 286928399759521/706288240400240479,
 13060402376398214255289/7687883910911601785744711,
 30860759393649212308801/4130999854304350787691199.
All cross-multiplication checks strict. H4(e)≤13303/10^6<68 e²=13328/10^6. For theta∈[0,1], convexity of exp−1 and −log(1−w) both vanish at0 implies F(theta u)≤theta² F(u); induction through the recurrence gives H4(theta e)≤theta² H4(e). Thus for 0≤Delta(n)≤e,
  Delta(2n)≤68 Delta(n)^2.
If Delta(n0)≤e, 68e=.952<1, induction yields
  Delta(2^k n0)≤68^(−1)(68 Delta(n0))^(2^k).

## 3. Actual finite-volume gap for cubic and comparable rectangular slices
f(n)=B(n)/volume is nonincreasing in each coordinate separately by positive trace Schatten inequality Z(t2)≤Z(t1)^(t2/t1) for t2≥t1 (even if Z<1). Fix a 3-dimensional transverse slice S with every side lying in [n,2n] for some dyadic n=2^k n0. Then
  d_time(n,S)=2n|S|[f(n,S)−f(2n,S)]
       ≤2n|S|[f(n^4)−f((2n)^4)]
       ≤Delta(n).
In particular includes every cubic slice side M≥n0, and all comparable rectangular slices in a common window. Let lambda0 largest transfer eigenvalue. Purity P≤p0 because all p≤p0, hence p0≥P and p1/p0≤(1−P)/P=e^d−1. Even if top degeneracy initially possible, d<log2 excludes it. Thus
  (lambda1/lambda0)^n≤e^d−1≤2 Delta(n)≤(68 Delta(n0))^(2^k).
Therefore lattice log gap ≥n0^−1 log(1/[68 Delta(n0)]) uniformly S (strict when seed positive and estimates slack). If seed0, positive transfer only one nonzero eigen as purity one. More generally use e bound to get gap ≥n0^−1 log(1/.952)>0. This is a true finite-volume spectral assertion, not maximum correlation in an infinite-volume state. It does not cover arbitrary thin rectangular transverse slices without further interpolation, nor physical continuum limit (beta and lattice spacing fixed).

The same defects yield normalized trace excess nu_S(t)=Tr T^t/lambda0^t−1≤e^d−1 so at time n and these growing slices thermal trace excess goes doubly-exponentially small in dyadic k. This may aid M52 common-period thermal suppression in matched large boxes, but does not replace actual same-source retention or cross-period terminal calibration.

## 4. Robust positive near-Wilson seed under finite-action perturbation
Suppose an actual Wilson beta_B seed Delta_W(n0)≤e−eta with eta>0. For every admissible positive-transfer near-Wilson perturbation on the same periodic tori, assume total log Boltzmann difference bounded by c |n| volume, uniformly configurations (real action). Then |B_pert(n)−B_W(n)|≤c volume by integrating pointwise bounds, and
  |Delta_pert(n0)−Delta_W(n0)|≤32 c n0^4.
For per-plaquette log sup perturbation delta in 4D with 6 plaquettes/site, c=6delta, giving 192 delta n0^4. A summable local polymer sup norm per site adds its density directly to c, provided the exact transfer trace identity in all directions still holds on needed lengths. Thus c<eta/(32 n0^4) ensures the same fixed-beta_B volume-uniform gap for all such perturbed admissible laws. No isotropic axis symmetry needed. This is an open-neighborhood robust criterion, not an assertion arbitrary strip-analytic perturbations remain RP (previous explicit negative-character counterexample). Coordinate range grouping may alter allowed t and period, so requires separate trace proof. Finite seed continuity is completely elementary and bypasses all-order quasi-local log-transfer convergence, but obtaining a useful genuine Wilson seed is the hard numerical/analytic task.

## 5. Tiny actual nonabelian seed from Haar and explicit limits
A genuinely actual though very weak SU2 seed follows directly at n0=2 using raw-link independence under Haar. For each elementary plaquette with four distinct links, X_p=chi_p/2 has mean0 and Haar mgf z(t)=2I1(t)/t=Σ_{k≥0}(t²/4)^k/[k!(k+1)!]≤exp(t²/8), since (k+1)!≥2^k. The plaquette raw-edge dependence graph in four dimensions has degree≤4(6−1)=20, hence admits greedy 21-coloring. Within color disjoint raw links imply independent X_p. Hölder with exponent21 gives log Z_beta(n)≤(#plaquettes)21 beta²/8=6 n^4*21 beta²/8. Also Z_beta(2n)≥1 by Jensen and mean0. Consequently Delta(2)≤16*6*16*21 beta²/8=4032 beta². At beta≤0.0015, Delta(2)≤0.009072<0.014, with slack eta≥0.004928. This proves the actual volume-uniform gap and robust positive near-Wilson seed only in a very tiny strong-coupling interval, weaker than existing strong-coupling results. It is not the beta≈1 target. No claim of numerical seed beyond that range. Periodic side2 uses distinct positively oriented raw links in plaquette (parallel oriented edges between same vertices are independent lattice variables); if one's transfer conventions exclude that size, use n0≥3 with corresponding smaller beta threshold.

The doubling algebra is gauge-group independent and would apply to compact U(1) when an actual seed is proved. The SU2-specific mgf bound above is a modest improvement over U1 Haar (I0(t)≤exp(t²/4)); algebra alone is NOT a nonabelian-only mechanism. In any gapless Coulomb regime where actual periodic finite-volume transfer gaps approach zero along cubic sizes, such a seed is impossible by §3. No claim to independently prove U1 Coulomb behavior here. The decisive N input remains a verified SU2 finite-box defect at beta near crossover and the robust allowed action class; seed may require large n, but one proof would cover all subsequent dyadic scales.

## 6. Primary references and scope
Original preprint https://hexagonmath.org/pdf/2612.00919v2, version2, §§3–4, gives purity/F, cross identity, three-dimensional three-step recurrence and interpolation. It explicitly labels conditional arithmetic/implementation hypotheses H2–H5 etc, substantial language-model assistance, no human review; its claimed 3D beta≤1.80 transfer gap is not independently established here and not four-dimensional. This note independently derives four-step criterion, exact rational threshold and robustness, using the primary algebra but no claims/certificates from their seed. Their 3D seed cannot be transplanted to 4D: Z(n^4) and Z((2n)^4) entirely different connected supports and extensive cancellation. Primary small-coupling Shen et al, https://arxiv.org/abs/2204.12737, proves infinite-volume functional inequalities and exponential correlations for SU(N) with t'Hooft normalization |beta|<1/[16(d−1)]; Wilson SU2 beta_W=4 beta so in four dimensions beta_W<1/12, far below crossover. Park Junhu preprint https://doi.org/10.5281/zenodo.24363113 claims explicit fixed finite-volume transfer gap at tanh(beta_W)<1/14 with normalized plaquette beta_W (not independently audited here). Existing Osterwalder–Seiler strong-coupling results are rigorous but do not provide crossover seed. No new actual near-beta1 numerical partition seed, physical running path or continuum result.

## 7. Improved last-direction seed recurrence (refinement, exact audit)
Define z(n)=max_i d_i(shape axis i=n, all others2n)≤Delta(n). In §2 recurrence use x=z(n) rather than Delta. For each i chosen last in any order of four-axis doubling of cube (2n)^4, same bounds a1,a2,a3,a4 hold; the last a4 is exactly one of the four z(2n) defects. Therefore z(2n)≤D4(z(n)), where D4=last output F(8x+4A+2B+C). Also Delta(2n)≤H4(z(n)). No permutation hypothesis. The homogeneous scaling bound D4(theta x),H4(theta x)≤theta² of values at x holds by repeated F monotonicity/scaling as before.

At e=0.022, exact rational outward a_i bounds (248,1025,4405,20695)/10^6, arguments (11/500,5531/125000,89521/10^6,183447/10^6). The rational F majorants from §2 evaluate, respectively:
1097000641/4433144999359,
17462720135014325521/17045955024989985674479,
297177629893333569132481/67469926445634666430867519,
142968382510562589963609/6908561219097437410036391.
Exact cross-multiplication verifies D4(e)≤43 e² and H4(e)≤35589/10^6≤74 e². Thus C_z=43,C_H=74,q=C_z e=473/500.

A slightly larger threshold e=0.023 also works, albeit with tiny gap slack. Outward a_i=(271,1123,4845,22970)/10^6; arguments (23/1000,46271/10^6,18733/200000,7687/40000). Exact rational majorants:
19190283841/70881041716159,
78269577333424523604481/69717850466194575476395519,
521232884971668533521/107597591207508331466479,
3625101642853860961/157836785960346139039.
Hence D4(e)≤(869/20)e² and H4(e)≤983/25000≤75 e². Here C_z=869/20,C_H=75,q=19987/20000<1.

For either threshold, z(2^k n0)≤C_z^−1 q^(2^k) if z(n0)≤e. For k≥1,
  Delta(2^k n0)≤C_H C_z^−2 q^(2^k).
Since 2 C_H/C_z²<1 and these Delta<1, the interpolated d gives e^d−1≤2 Delta≤q^(2^k), hence spectral log gap ≥log(1/q)/n0 on all common-window rectangular slices with sides≥2n0. If Delta(n0)≤e then initial window n0≤sides≤2n0 also satisfies e^d−1≤2e<q, so same uniform gap already for sides≥n0. More generally only z(n0)≤e is needed for later scales; if additionally Delta(n0)<log2, initial window has gap lower ≥−log(e^Delta(n0)−1)/n0, take minimum. This improves the seed threshold and weakens the required seed observable. Robust continuity for each z_i under log-weight density c uses volumes 8n0^4 and16n0^4, thus |z_pert−z_W|≤32 c n0^4 as before; initial Delta control if desired separately. All numbers exact rational except explanatory logs; no actual beta≈1 seed demonstrated.

## 8. Exact semi-strong anisotropic 4D seed from independent matched planes
If only orientations 12 and 34 have nonzero Wilson couplings beta12,beta34 (finite arbitrary), raw link sets partition into independent two-dimensional torus layers: n² layers of directions12 indexed by transverse x3,x4, and n² layers of directions34 indexed by x1,x2. All strong plaquette factors stay within their own raw link layers. Exact two-dimensional periodic partition with normalized Haar satisfies
  Z_2D(n,n;beta)=z(beta)^(n²) Σ_{d≥0} r_d(beta)^(n²),
where z=2 I1(beta)/beta and r_d=I_(d+1)/I1. Proof by character expansion: each shared edge contracts two incident irrep characters by Schur, forcing one label on connected torus; representation dimension power is Euler characteristic 0 (equivalently gauge-fix spanning tree then integrate remaining handle commutator). All terms nonnegative and absolutely convergent. Hence true 4D partition factorizes as Z_12^(n²) Z_34^(n²), and bulk z factors cancel in Delta. Exact
  Delta(n)=Σ_{a∈{12,34}} [16 n² log Σ_d r_d(beta_a)^(n²)−4 n² log Σ_d r_d(beta_a)^(4n²)].
From r_d≤r_1^d by previous Bessel log-concavity, Delta(n)≤16n² Σ_a [−log(1−r_1(beta_a)^(n²))]→0 as n→∞ for any finite beta_a. Thus choose explicit n0 with slack eta in §2 or improved §7. Adding all other orientations with small positive couplings (or any admissible RP perturbation) gives full 4D robust periodic finite-volume gap by continuity: for four missing cross orientations each beta≤delta, c≤4delta and seed change≤128 delta n0^4. This is a genuine explicit anisotropic near-Wilson neighborhood at arbitrary finite matched in-plane couplings, but cross threshold shrinks with n0 and does NOT reach isotropic beta≈1. Algebra and 2D character gluing also have U1 analogues.

Primary contemporaneous Hao Shen arXiv:2611.39042, Anisotropic lattice Yang–Mills: mass gap at semi-strong couplings (abstract verified), treats arbitrary couplings in paired/matching orientations and small other couplings in dimensions≥3, by a different covariance/marking method. It does not cover isotropic near crossover; this note's elementary periodic defect argument gives a direct finite-volume transfer criterion with cross-smallness depending on n0 and beta_a, not claiming novelty or stronger semi-strong threshold than Shen.
