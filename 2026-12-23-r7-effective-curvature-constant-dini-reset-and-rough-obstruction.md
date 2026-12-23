# Effective relative Maxwell Hessian reset: fixed-small local regular perturbations, rough-local obstruction, and distributed source alternative

## Scope
Conditional Gaussian tangent Hessian on relative cubical 4D active box of side O(L), as in actual microscopic source comparison. These are sufficient mathematical ACCEPTANCE conditions for a future effective law, not estimates proved for actual RG coefficients. Parent's previous row-sum condition ||R||∞≤c/log L gave central curl bound without smoothness. Here fixed ε local constant-interior or macroscopic Dini regular coefficients suffice; arbitrary rough local small coefficients do not. A distributed smooth source can use averaged Hilbert-Schmidt instead of pointwise covariance, separately. No continuum claim.

Let d0,d1,d2 denote relative lattice coboundaries. Active links include normal edges into interior, tangent boundary links fixed, so standard tensor-product relative complex. Gauge quotient 1-form space C=(im d0)^⊥, Maxwell K=d1* d1 on C, relative Hodge floor K≥cL^-2 by product Dirichlet proof already audited. Consider effective Gaussian precision
K_R=d1* (I+R) d1 on C,
R self-adjoint curvature-space operator, ||R||₂≤ε0<1 globally. Define F=d1 K_R^† b for a coarse predictor raw row b (or bounded local test), pseudoinverse on gauge quotient; assume ||b||₂≤C L^-1 and central d1 b pointwise≤C L^-4 (true for straight averaged predictor weights). Then global energy
||F||₂²≤(1−ε0)^−2 ⟨b,K^† b⟩≤C
by relative form comparison and floor. In central interior, d2F=0 and d1 d1*(I+R)F=d1 b, since quotient projection removes gradients and d1 annihilates them. Boundary effects encoded in global F, no pointwise boundary regularity assumed.

## 1. Fixed finite-range translation-invariant coefficients on a central region

Assume R agrees on the interior rows of a central cube radius cL with a fixed-range translation-invariant matrix convolution R0 on plaquette-component lattice (all needed shifts contained with collar), with periodic Fourier symbol norm ≤ε0<1. Sufficient row-sum bound Σ_t||R0,t||≤ε0; coefficient derivative constants of symbol depend only fixed range and bound. Outside that central region actual R can be arbitrary subject to global self-adjoint relative positivity above. No reflection symmetry of R0 or boundary needed.

Define full-lattice constant-coefficient 2-form operator
A0=d1 d1*(I+R0)+d2* d2.
Its symbol is λ(p)I+d1(p)d1(p)^* R0(p), λ(p)=4Σ_ν sin²(pν/2), exact cubical Hodge identity. For p≠0, ||d1 d1* R0||≤ε0 λ(p), so A0 invertible with ||A0^-1||≤[(1−ε0)λ]^-1. It need not be self-adjoint on all 2-forms; this Neumann bound suffices. Finite range smooth symbols imply for |p| small, all derivative bounds ∂^α A0^-1=O_α(|p|^-2-|α|), uniform given fixed range and ε0<1; differentiate inverse recursively, A0(p)=O(|p|²), first derivative O(|p|), higher bounded. Smooth periodic away zero.

Let G0 be the whole infinite-lattice inverse kernel (dimension4, locally integrable p^-2). Standard dyadic Fourier estimate, included explicitly: partition frequencies into smooth annuli |p|~2^-j and high periodic part, derivatives scale 2^{(2+|α|)j}; integration by parts gives inverse coefficient ≤C_N 2^-2j(1+2^-j|z|)^-N. Sum j yields
||G0(z)||≤C(1+|z|)^-2.
For first/second finite differences, multiply symbol by corresponding (e^{ip_μ}−1) factors, gaining 2^-j each; summing gives ||∇G0(z)||≤C(1+|z|)^-3, ||∇²G0(z)||≤C(1+|z|)^-4. Constants independent L. The high smooth part decays faster. On finitely supported input A0 u, G0*A0 u=u (Fourier a.e.; single p=0 harmless). A0 finite stencil Σ_t A_t shift_t has Σ A_t=0 and Σ t_ν A_t=0 because symbol vanishes to order2 at zero. This remains true with orientation matrix shifts.

In interior A0 F=d1 b. Choose smooth discrete cutoff χ(y)=χ_0((y−x)/r), equals1 near central x, radius r=c' L well inside constant region, fixed collar larger than all stencil shifts. Extend χF by zero. Then
F(x)=G0*(χ d1 b)(x)+G0*[A0,χ]F(x).
Source term ≤C L^-4 Σ_{|z|≤r+C} (1+|z|)^-2 ≤C L^-2.
For commutator shift index to F(y):
kernel coefficient at y=Σ_t G0(x−y+t) A_t [χ(y)−χ(y−t)].
Split G0(x−y+t)=G0(x−y)+difference. On cutoff transition shell |x−y|~r, difference O_t(r^-3), χ diff O_t(r^-1), so first contribution O(r^-4). The fixed G0 term has Σ_t A_t [χ(y)−χ(y−t)]=O(r^-2), by smooth Taylor and zero first moments Σ tA_t=0; multiplied by G0 O(r^-2) gives same. No commutator contribution away transition shell plus fixed collar. Thus commutator norm ≤C r^-4 Σ_shell|F| ≤C r^-2||F||₂ (shell cardinality O(r⁴)). Global energy bound gives C L^-2. Therefore
**|F(x)|≤C L^-2**
uniformly central, for fixed finite-range translation-invariant interior R0 with ε0<1, arbitrary rough outer/boundary perturbation satisfying energy bound. Component/color constants finite. This is a fixed-ε acceptance theorem stronger than ε/log L row condition; no assumption of global reflection symmetry. It does not prove actual effective R0 constant.

## 2. Slowly varying local coefficients: small fixed Dini modulus, no logarithmic loss

Generalize central interior to finite stencil
(RF)(y)=Σ_t R_t(y) F(y+t),
uniform fixed range t, Σ_t||R_t(y)||≤ε0<1 there, and a macroscopic Dini modulus:
Σ_t||R_t(y)−R_t(x)||≤η ω(|x−y|/L),
where ω nondecreasing, ω(0)=0, Ω=ω(C)+∫_0^C ω(t)dt/t<∞ for relevant fixed C (e.g. ω(t)=t^α, α>0). Take η sufficiently small depending ε0,range,Ω, not L. Actual R global selfadjoint energy bound remains. Note η may be small variation around a nonzero constant anisotropy of size ε0; no need ε0 itself vanish.

Freeze coefficient matrices at each x, obtaining R_x convolution and constant A_x as §1. Frozen R_x need not be exactly self-adjoint across shifts; symbol norm≤ε0 by row sum, sufficient for inverse bounds. In central interior,
A_x F=d1 b−d1 d1* G_x,
G_x(y)=((R−R_x)F)(y).
Let D be an inner region with all its fixed collars within coefficient-regular region. At x∈D define d_x=distance to ∂D (lattice units), r=c d_x e.g. d_x/4 when d_x larger than fixed stencil radius. Localize χ supported radius r. As §1,
F(x)=G0,x*(χ db)+G0,x*[A_x,χ]F−G0,x*(χ d d* G_x).
First two ≤C(r² L^-4+r^-2||F||₂), by same source/commutator proof with r. For perturbation move finite differences d d* by summation by parts onto χ(y)G0,x(x−y) (matrix order transpose as appropriate, norm unaffected). Kernel bounded C(1+|y−x|)^-4 throughout cutoff support plus fixed collar: second Green differences have this rate, mixed derivative/cutoff terms on annulus have r^-4, and near center finite. Thus perturbation norm ≤
C η Σ_{|y−x|≤r+C} (1+|y−x|)^-4 ω(|y−x|/L) · sup_{|z−x|≤r+C'} |F(z)|.
Dyadic shells count O(2^{4j}), bound sum by C(ω(C)+∫ω(t)dt/t)≤CΩ uniformly L. At y=x coefficient diff exactly zero; first few lattice shells bounded by same Dini estimate. No log factor from zero modulus at origin.

Let N_F=max_{x∈D}(1+d_x)² |F(x)|. For points within fixed stencil distance boundary, N_F contribution≤C||F||₂≤C. Other x: r+collar≤d_x/2, so local sup≤C N_F/(1+d_x)². Multiply estimate by (1+d_x)²:
(1+d_x)² |F(x)|≤C[(1+d_x)^4L^-4+||F||₂]+C η Ω N_F≤C+CηΩ N_F.
If CηΩ<1/2, absorb at maximizer. Thus N_F≤C and central |F|≤CL^-2 uniformly L. This is a concrete fixed-small macroscopic Hölder/Dini acceptance condition (including e.g. η|x−y|^α/L^α), stronger than requiring ε/logL small. It is NOT arbitrary slowly varying at fixed lattice gradient scale; modulus must be controlled across growing block as stated. Nor is it established for actual RG coefficients; a local effective interaction norm without this modulus may permit rough interfaces.

## 3. Rough LOCAL diagonal small perturbation can break central scaling

Counterexample to inferring central L^-2 from fixed small relative/local coefficient norm alone, even finite-range diagonal in plaquette variables. This is a scalar-to-Maxwell mathematical model, not actual RG Wilson coefficients or a counterexample to a particular pinned predictor row.

Continuum 2D alternating conductivity near origin: let a=1+ε in sectors centered at angles 0,π of width π/2, b=1−ε in the complementary sectors centered π/2,3π/2, fixed 0<ε<1 arbitrary small. Define α=(4/π) arctan√(b/a)∈(0,1), x0=απ/4. On θ∈[0,π/4] set φ=cos(αθ); on [π/4,π/2] set φ=c sin(α(π/2−θ)), c=cot x0. Values match at interface; flux continuity a φ'_left=b φ'_right follows tan² x0=b/a. Extend even about0, odd aboutπ/2 and antiperiodic under θ→θ+π, matching conductivity symmetries. The function u(r,θ)=r^α φ(θ) solves −div(a(θ)∇u)=0 away origin/interfaces and weakly through both: u continuous, normal flux matches rays; flux integral at radius r bounded O(r^α) tends zero. H¹ locally since ∫r^{2α−1}dr finite. Gradient unbounded near origin (e.g. radial derivative α r^{α−1} at θ=0). This is a direct explicit solution, no elliptic folklore invoked.

Embed in relative 4D cube of fixed side, coordinates x1,x2,x3,x4. Choose smooth radial cutoff χ(r) supported well inside transverse x1,x2 square and equal1 central, smooth ψ(x4) compact away from x4 boundary equal1 central. Define potential only component3,
U_3(x)=χ(r) u(x1,x2) ψ(x4),
independent x3; all other components zero. Divergence free by independence x3, relative tangent boundary zero (component3 normal at x3 boundary, other boundary supports cut off). Curvature only 13,23,43. Set curvature coefficient a(θ) on 13,23, coefficient1 on 43 and all others. Then effective Maxwell equation d* A d U has only component3,
b_3=−ψ div_{12}(a ∇(χu))−χu ψ''.
Bounded forcing, identically zero on central open set where both cutoffs constant. The cutoff derivative terms supported at r>c; no interface delta arises since χ radial, interface normal angular, and original flux matched. The ψ'' term bounded even near origin. Energy finite, but central curvature gradient of U is unbounded.

Discretize on transverse 3D x1,x2,x4 grid mesh h=1/L with Dirichlet scalar vertices and nearest-neighbor edge conductivity a_h sampled on x1,x2 edges (any bounded choice on sector interface, coefficients converge a.e. off measure-zero interfaces), coefficient1 on x4. Let U_h solve discrete scalar uniformly elliptic divergence equation with cell-average bounded b_h (zero on sufficiently central nodes) and zero boundary. Standard variational convergence can be proved directly: energy testing and discrete Dirichlet Poincare give ∑h³|D_h U_h|²≤C, piecewise affine/multilinear interpolants bounded H¹ and compact in L²; weak discrete gradients identify weak derivatives by summation by parts. For smooth tests, sampled finite differences converge strongly, a_h→a strongly L^p for finite p by bounded a.e. convergence, so weak equation limit is unique U=χuψ. If all central discrete gradients were uniformly bounded, interpolation gradients in that region (finite convex combinations of edge differences on each cell) uniformly bounded, hence limit locally Lipschitz, contradict r^{α−1} singularity. Thus sup central discrete derivatives unbounded along a sequence. This proof needs no convergence rate or exact lattice singular profile.

Construct relative cubic RAW LATTICE 1-cochain potential v_h with only component3, value h U_h at each x3-oriented edge of given transverse coordinate, independent of x3, others zero. Relative gauge d0* v_h=0 exactly since incoming/outgoing x3 edges equal at interior vertices. Diagonal curvature coefficient on 13,23 faces from corresponding transverse a_h, 43 and others1, independent x3; exact discrete Maxwell Hessian action has only component3 force h³ b_h (other components cancel by x3 difference; tangential boundary absent), because d_lattice u=h D_h u and scalar equation scales h². Lattice curvature F_lat=h² D_h U_h, global ∑4D faces |F_lat|²=O(1) from n3~1/h and transverse energy h³ sum. Force sup≤C h³=CL^-3, and d b_lat zero central. Perturbation R diagonal finite range with |R|≤ε at every plaquette. Yet max central |F_lat|/(L^-2)=max central |D_h U_h| diverges. This refutes a general fixed-small rough-local bound even when global energy and central smooth forcing conditions of §1 hold. It is not a construction of actual Wilson RG Hessian, nor proof the particular block predictor row excites this singularity, but proves locality and uniform small relative norm alone cannot guarantee the needed pointwise estimate. Constant or Dini-type regularity, or an annealed/source-distributed alternative, is substantive.

## 4. Distributed smooth-source Gaussian alternative avoids pointwise Green entirely

For actual smooth full 4D normalized source smear in a central block, an upper bound on its ACTIVE residual can bypass the pointwise obstruction. Coordinate with distributed averaged Schur note: let H_w=d* M_w d be actual local curvature quadratic source summed with weights w_x. Because each local curvature feature has fixed support/coefficients, each plaquette occurs in only bounded translated supports. Cauchy gives ||M_w||op≤C||w||∞. For smooth signed stencil envelope at scale L, ||w||∞≤C L^-4 M_L(c) (finite-difference shift polynomial with sufficient smoothing; box convolution needs one untouched factor beyond derivative order for sup, or use sampled smooth bump). Additional aligned difference b≤L gives b/L. This is a pointwise WEIGHT envelope, stronger than ℓ1 one used for triangle.

Use common active Gaussian selected set I (possibly extensive within this block) with conditional precision S=(K_R)_{II}^-1 bounded C. For independent raw-link mask K_{II} diagonal6 and K_R≥(1−ε)K gives this bound even if effective curvature perturbation couples selected links; I must be genuine active coordinate subset in a gauge chart. Conditional Gaussian formula of prior active repair holds for any such S, product not essential. For finite coarse output rows B_T, ||B_{T,I}||op≤C L^-1 by full row ℓ², and ||d K_R^† B*||_F≤C from global relative energy (finite rows). Thus exact quadratic numerator
A=B_{T,I} S d_I* M_w d K_R^† B* + transpose − B_{T,I} S H_{w,II} S B_{T,I}*
has Frobenius norm ≤C L^-5 M_L plus O(L^-6 M_L). No individual central pointwise F needed, holds for rough R with bounded energy comparison. Linear mean source l_I=d_I* M_w g yields projected linear norm ≤C L^-5 M_L ||g||₂, need actual E||g||²≤C on central weighted support (averaged curvature mean). Original temporal bound gives this for L⁴ sites of local mean L^-2. For perturbed effective law it remains a separate premise. Fixed positive coarse noise floor then yields squared projected active residual ≤C β^-2 L^-10 M_L². This extends the Gaussian DISTRIBUTED upper under rough comparable Hessian if mean and mask structure preserved, even though single-anchor pointwise theorem can fail. Actual conditional density comparison and source Taylor/centered mask residual still required for non-Gaussian effective law.

One useful mean perturbation estimate: for fixed exterior, let unperturbed minimizing harmonic curvature g0 and perturbed g_R=g0+h with h in active curvature range. Orthogonality of g0 gives h=−(I+P_H R)^−1 P_H R g0, so ||h||₂≤(1−ε)^−1 ||R g0||₂. If both input/output support of R lie only in central region where actual E||g0||₂²≤C, then E||h||₂²≤C ε² and averaged central mean preserved. Arbitrary boundary-extended perturbation could act on large g0 there, so global relative norm alone gives no such mean bound.

For an actual effective-law reset, common global independent mask may cease to factor because induced polymers couple selected links. One must either preserve conditional projection structure (or approximate with controlled relative error), or choose a specified finite/local active group whose full conditional Gaussian precision is controlled and use THAT projection. The formula does not identify global E_I p with E_{I_x} p in an interacting effective law. Actual chart relative density, source localization/derivative calibration, signed coefficient mapping, and physical kernel compatibility also remain necessary. This is a concrete sufficient averaged acceptance direction complementary to pointwise Dini regularity, not a claim effective RG delivers either.


## 5. Averaged local-anchor variant: no common effective mask factorization needed for distributed source upper

One can bypass the pointwise rough obstruction even if actual chosen local masks I_x differ by anchor rather than one common global product mask. Use same central relative Gaussian block and finite coarse observation B_T for all anchors, arbitrary rough comparable K_R. For each central x, let p_x quadratic curvature Hessian H_x=d* M_x d fixed support, and choose a genuinely specified finite selected raw group I_x (constant cardinality; independent base plaquette columns give S_x=((K_R)_{I_x I_x})^-1≤C by energy comparison). Define the local Gaussian conditional residual f_x=p_x−E_{I_x}p_x. No claim of effective global E_I factorization; these are the actual local conditional masks one elects to use.

Global F_B=dK_R^† B* has Frobenius norm ≤C (finite coarse rows, each response energy bounded). For central selected links the effective predictor columns B_{T,I_x} still ≤CL^-3 by relative gauge projection calculation of previous note (depends gauge kernel d0, not rough curvature coefficients). With bounded overlap of translated local M_x supports,
Σ_{x central} ||H_{x,I_x,*} K_R^† B*||_F²
≤ C Σ_x ||F_B restricted to local curvature support x||_F² ≤C.
The exact Gaussian projected numerator for each f_x therefore satisfies summed squared bound
Σ_x ||A_x||_F²≤C L^-6 + C (#central anchors) L^-12 ≤C L^-6.
The last term is active-active correction; #anchors≤C L⁴. For linear terms from conditional curvature mean g,
Σ_x ||B_{T,I_x} S_x l_{x,I_x}||²≤C L^-6 ||g||²_core,
using local bounded overlap. If actual exterior averaged E||g||²_core≤C, final positive noise floor yields
Σ_x ||E[f_x|coarse]||² ≤ C β^-2 L^-6
where β^-1 source scaling included here. This is an RMS average β^-2 L^-10 for O(L⁴) central anchors, not a pointwise bound. For any deterministic weights w_x on those anchors, Cauchy plus triangle over SAME actual coarse observation gives
||E[Σ_x w_x f_x|coarse]||₂ ≤ C β^-1 L^-3 ||w||_2.
For normalized smooth 4D smear, ||w||₂=O(L^-2), hence desired β^-1 L^-5. Signed-shift envelope extends to ℓ²: ||Δ^α w_L||₂≤C L^-2-|α| (smooth sampled bump via support and pointwise derivative, or J-box conv with ≥|α| derivative factors in ℓ1 and one untouched ℓ2 factor). Finite shift binomial expansion and fixed-anchor moment interpolation give ||w_c||₂≤C L^-2 M_L(c) under those derivative assumptions, additional aligned diff b/L with one higher order. Thus distributed active residual upper with correct signed scale even though individual rough anchor can violate pointwise curl covariance. This route avoids requiring a common effective global active-mask projection; the retained source is explicitly sum of chosen local projected baselines, not E_I of entire smear unless actual mask factorization is separately proved.

If one had an actual uniform average over spatial blocking offsets together with translation covariance, average of fixed-anchor squared response across those phases could equal spatial RMS above (ensure central guards for all offsets). Do not assume registered phase averaging is that particular spatial offset average; it needs actual identification. Our local rough counterexample does not contradict an averaged phase theorem. Non-Gaussian genuine effective-law comparison still needs same conditional Gaussian/projector stability and mean/source premises.
